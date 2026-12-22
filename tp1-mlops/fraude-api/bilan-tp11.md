# Bilan du TP11 - Detection de fraude

## Objectif
Deployer une application de detection de fraude avec une API FastAPI, des interfaces Flutter et Django, et Docker.

## Travaux realises
- Creation et configuration de l'API FastAPI.
- Chargement du modele Machine Learning avec Joblib.
- Creation des endpoints /health et /predict.
- Test de l'API locale sur le port 8001.
- Integration de l'API dans l'application Flutter.
- Integration de l'API dans l'application Django.
- Creation de l'image Docker fraude-api:tp11.
- Execution du conteneur fraude-tp11 sur le port 8002.
- Verification du fonctionnement de l'API dans Docker.

## Tests realises
- Verification de l'endpoint /health en local : OK.
- Verification de l'endpoint /health dans Docker : OK.
- Test de prediction via l'API locale : OK.
- Test de prediction via l'API Docker : OK.
- Test de l'interface Flutter dans Edge : OK.
- Test de l'interface Django : OK.

## Resultat
L'API fonctionne en local et dans un conteneur Docker. Les interfaces Flutter et Django communiquent avec l'API locale.

## Limites
Les tests de securite par cle API, les tests de refus HTTP 422 pour les montants negatifs et les tests de panne ou de delai d'attente ne sont pas encore valides dans cette configuration.

## Conclusion
Ce TP a permis de mettre en place une application de detection de fraude, de connecter plusieurs interfaces a une API et de conteneuriser cette API avec Docker.
