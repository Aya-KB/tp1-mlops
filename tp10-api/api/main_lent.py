
import logging
import time
import uuid
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

VERSION_MODELE = "1.0.0-lent"

logging.basicConfig(level=logging.INFO)
journal = logging.getLogger("fraude-api-lent")

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "model.pkl"

app = FastAPI(
    title="API de détection de fraude - Version lente",
    version=VERSION_MODELE
)


class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    montant: float = Field(gt=0, le=1_000_000)
    anciennete: int = Field(ge=0, le=600)
    freq_24h: int = Field(ge=0, le=500)
    nuit: int = Field(ge=0, le=1)


class Prediction(BaseModel):
    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str


@app.get("/health")
def health():
    return {"statut": "ok"}


@app.post("/v1/predict", response_model=Prediction)
def predict(t: Transaction):
    debut = time.perf_counter()

    # Mauvaise pratique : recharger le modèle à chaque requête
    modele = joblib.load(MODEL_PATH)

    X = pd.DataFrame([t.model_dump()])
    probabilite = float(modele.predict_proba(X)[0, 1])

    rid = uuid.uuid4().hex[:8]
    duree = (time.perf_counter() - debut) * 1000

    journal.info(
        "prediction id=%s duree_ms=%.1f",
        rid, duree
    )

    return Prediction(
        fraude=probabilite > 0.5,
        probabilite=round(probabilite, 4),
        version_modele=VERSION_MODELE,
        id_requete=rid
    )
