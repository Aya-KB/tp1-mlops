# TP11 - Detection de fraude

## Presentation
Application de detection de transactions frauduleuses avec une API FastAPI et un modele Machine Learning.

## Technologies
- Python
- FastAPI
- Scikit-learn
- Docker
- Flutter
- Django

## Lancement local
Depuis la racine :
python -m uvicorn api.main:app --app-dir fraude-api --host 127.0.0.1 --port 8001

## Deploiement Docker
Depuis fraude-api :
docker build -t fraude-api:tp11 .
docker run -d --name fraude-tp11 -p 8002:8000 fraude-api:tp11

## Verification
API locale : http://127.0.0.1:8001/health
API Docker : http://127.0.0.1:8002/health
