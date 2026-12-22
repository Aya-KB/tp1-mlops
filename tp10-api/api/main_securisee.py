
import os
import time
import logging
import uuid
import secrets
from pathlib import Path
from collections import defaultdict, deque

import joblib
import pandas as pd
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field


# =====================================================
# 1. CONFIGURATION ET CHARGEMENT DES VARIABLES
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH, override=True)

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise RuntimeError("API_KEY absente du fichier .env")

VERSION_MODELE = "1.0.0"


# =====================================================
# 2. CONFIGURATION DES LOGS
# =====================================================

logging.basicConfig(level=logging.INFO)

journal = logging.getLogger("fraude-api")


# =====================================================
# 3. CHARGEMENT DU MODELE
# =====================================================

MODEL_PATH = BASE_DIR / "models" / "model.pkl"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Mod??le introuvable : {MODEL_PATH}"
    )

modele = joblib.load(MODEL_PATH)


# =====================================================
# 4. CREATION DE L'APPLICATION FASTAPI
# =====================================================

app = FastAPI(
    title="API s??curis??e de d??tection de fraude",
    version=VERSION_MODELE
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8081",
        "http://127.0.0.1:8081",
        "http://10.22.106.8:8081"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-API-Key"],
)


# =====================================================
# 5. LIMITATION DES REQUETES
# 10 requ??tes par minute et par adresse IP
# =====================================================

limites = defaultdict(deque)

MAX_REQUETES = 60
FENETRE = 60


@app.middleware("http")
async def limiter_requetes(request: Request, call_next):

    ip = request.client.host if request.client else "inconnue"

    maintenant = time.time()

    historique = limites[ip]

    # Supprimer les anciennes requ??tes
    while historique and maintenant - historique[0] > FENETRE:
        historique.popleft()

    # V??rifier la limite
    if len(historique) >= MAX_REQUETES:
        return JSONResponse(
            status_code=429,
            content={
                "detail": "Trop de requ??tes. R??essayez plus tard."
            }
        )

    historique.append(maintenant)

    return await call_next(request)


# =====================================================
# 6. MODELE DE DONNEES : TRANSACTION
# =====================================================

class Transaction(BaseModel):

    model_config = ConfigDict(extra="forbid")

    montant: float = Field(
        gt=0,
        le=1_000_000
    )

    anciennete: int = Field(
        ge=0,
        le=600
    )

    freq_24h: int = Field(
        ge=0,
        le=500
    )

    nuit: int = Field(
        ge=0,
        le=1
    )


# =====================================================
# 7. MODELE DE REPONSE
# =====================================================

class Prediction(BaseModel):

    fraude: bool

    probabilite: float

    version_modele: str

    id_requete: str


# =====================================================
# 8. VERIFICATION DE LA CLE API
# =====================================================

def verifier_cle(x_api_key: str | None):

    if (
        not x_api_key
        or not secrets.compare_digest(x_api_key, API_KEY)
    ):
        raise HTTPException(
            status_code=401,
            detail="Cl?? API invalide"
        )


# =====================================================
# 9. ROUTE DE VERIFICATION DE L'API
# =====================================================

@app.get("/health")
def health():

    return {
        "statut": "ok",
        "modele_charge": modele is not None
    }


# =====================================================
# 10. ROUTE DE PREDICTION
# =====================================================

@app.post(
    "/v1/predict",
    response_model=Prediction
)
def predict(
    t: Transaction,
    x_api_key: str | None = Header(default=None)
):

    # V??rifier la cl?? API
    verifier_cle(x_api_key)

    debut = time.perf_counter()

    # Pr??parer les donn??es
    X = pd.DataFrame([t.model_dump()])

    # Effectuer la pr??diction
    probabilite = float(
        modele.predict_proba(X)[0, 1]
    )

    # G??n??rer un identifiant unique
    rid = uuid.uuid4().hex[:8]

    # Calculer la dur??e
    duree = (time.perf_counter() - debut) * 1000

    # Enregistrer les informations dans les logs
    journal.info(
        "prediction id=%s duree_ms=%.1f",
        rid,
        duree
    )

    # Retourner le r??sultat
    return Prediction(
        fraude=probabilite > 0.5,
        probabilite=round(probabilite, 4),
        version_modele=VERSION_MODELE,
        id_requete=rid
    )





