
import time
import requests
from concurrent.futures import ThreadPoolExecutor

URL = "http://localhost:8003/v1/predict"

DONNEES = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

def envoyer_requete(_):
    debut = time.perf_counter()
    try:
        response = requests.post(URL, json=DONNEES, timeout=30)
        duree = time.perf_counter() - debut
        return response.status_code, duree
    except requests.RequestException as e:
        print("Erreur :", e)
        return 0, 0

if __name__ == "__main__":
    nombre_requetes = 100
    nombre_threads = 10

    debut_global = time.perf_counter()

    with ThreadPoolExecutor(max_workers=nombre_threads) as executor:
        resultats = list(executor.map(envoyer_requete, range(nombre_requetes)))

    duree_totale = time.perf_counter() - debut_global
    succes = [r for r in resultats if r[0] == 200]
    echecs = nombre_requetes - len(succes)
    latences = [r[1] for r in succes]

    print("\n===== RESULTATS DU TEST DE CHARGE =====")
    print("Nombre de requêtes :", nombre_requetes)
    print("Nombre de threads :", nombre_threads)
    print("Succès :", len(succes))
    print("Échecs :", echecs)
    print("Durée totale :", round(duree_totale, 3), "secondes")

    if latences:
        print("Latence moyenne :", round(sum(latences) / len(latences) * 1000, 2), "ms")
        print("Latence maximale :", round(max(latences) * 1000, 2), "ms")
        print("Débit :", round(len(succes) / duree_totale, 2), "requêtes/seconde")
