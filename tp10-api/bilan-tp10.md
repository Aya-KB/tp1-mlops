# Bilan TP10 – Déployer et sécuriser une API REST

## 1. Objectif
Développer, déployer et sécuriser une API REST permettant de prédire les transactions frauduleuses.

## 2. Développement de l'API
L'API a été développée avec FastAPI et utilise un modèle de Machine Learning chargé depuis un fichier Pickle.

Les principales routes sont :
- /health : vérifier l'état de l'API.
- /v1/model-info : obtenir les informations du modèle.
- /v1/predict : effectuer une prédiction.

Les tests automatisés réalisés avec pytest ont réussi : 5 tests passés.

## 3. Performance
Les mesures de charge obtenues :

| Configuration | Débit |
|---|---:|
| API normale, 1 worker | 4,20 requêtes/s |
| API lente | 2,44 requêtes/s |
| API avec 2 workers | 4,55 requêtes/s |

L'utilisation de deux workers a amélioré le débit d'environ 8,3 % par rapport à un seul worker.

## 4. Sécurité de l'API
Les protections mises en place comprennent :
- Authentification par clé API.
- Validation des données avec FastAPI et Pydantic.
- Limitation du nombre de requêtes.
- Journalisation de l'identifiant de requête et de la durée de traitement.
- Utilisation de HTTPS avec un certificat TLS.
- Protection des fichiers sensibles avec .gitignore et .dockerignore.

La configuration de journalisation a été vérifiée dans le code. La vérification des logs réels dans le terminal reste à confirmer.

## 5. Tests de sécurité
### Validation des données
Les six tests de données invalides ont retourné HTTP 422.

### Limitation du débit
Sur un test de 100 requêtes :
- 60 requêtes ont retourné HTTP 200.
- 40 requêtes ont retourné HTTP 429.

La limite configurée est de 60 requêtes par minute et par adresse IP.

Limite : le compteur est stocké en mémoire. Avec plusieurs workers, chaque processus possède son propre compteur. Une solution partagée comme Redis serait nécessaire pour appliquer une limite globale.

### Interception HTTP et HTTPS
L'interception HTTP a permis d'observer les échanges non chiffrés. HTTPS protège les échanges grâce au chiffrement TLS.

### Gestion des erreurs
Une donnée invalide, par exemple une valeur textuelle à la place d'un montant numérique, retourne une réponse HTTP 422 avec des informations de validation.

### Tentatives de clés API incorrectes
Les tentatives avec des clés incorrectes ont retourné HTTP 401 puis HTTP 429 lorsque la limitation de débit a été atteinte. Le middleware applique la limite à toutes les requêtes, y compris celles avec une clé incorrecte.

## 6. Conteneurs Docker
Deux conteneurs ont été testés.

### Conteneur vulnérable
L'utilisateur était root. La création du fichier models/modele_pirate.pkl a réussi.

### Conteneur sécurisé
Le conteneur a été lancé avec l'utilisateur UID 10001 et GID 10001.
La création du fichier dans le dossier models a échoué avec Permission denied.

Remarque : l'utilisateur non privilégié a été imposé au lancement avec --user 10001:10001. Il n'est pas encore intégré dans la configuration de l'image Docker.

## 7. Conclusion
Ce TP a permis de comprendre les étapes nécessaires pour déployer une API REST de Machine Learning et renforcer sa sécurité.

Les tests ont montré l'importance de l'authentification, de la validation des entrées, du chiffrement HTTPS, de la limitation des requêtes, de la journalisation sécurisée et de l'exécution des conteneurs avec des privilèges minimaux.

Des améliorations restent possibles, notamment la centralisation du rate limiting avec Redis et l'intégration de l'utilisateur non privilégié directement dans l'image Docker.
