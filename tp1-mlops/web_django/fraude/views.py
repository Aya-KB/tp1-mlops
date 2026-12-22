
import requests
from django.shortcuts import render

API_URL = "http://127.0.0.1:8001/predict"

def accueil(request):
    resultat = None
    erreur = None

    if request.method == "POST":
        try:
            donnees = {
                "montant": float(request.POST.get("montant")),
                "anciennete": int(request.POST.get("anciennete")),
                "freq_24h": int(request.POST.get("freq_24h")),
                "nuit": 1 if request.POST.get("nuit") == "on" else 0,
            }

            response = requests.post(
                API_URL,
                json=donnees,
                timeout=10
            )
            response.raise_for_status()
            resultat = response.json()

        except requests.RequestException as e:
            erreur = f"Erreur API : {e}"
        except (ValueError, TypeError):
            erreur = "Veuillez saisir des valeurs valides."

    return render(request, "fraude/accueil.html", {
        "resultat": resultat,
        "erreur": erreur
    })
