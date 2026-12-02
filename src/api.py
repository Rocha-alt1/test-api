from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI

from src.schemas import ChurnProbability, CustomerFeatures

MODEL_PATH = Path(__file__).resolve().parent.parent / "churn_model.joblib"
threshold = 0.35

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        app.state.model = joblib.load(MODEL_PATH)
    except FileNotFoundError:
        raise(FileNotFoundError, "Model not found, run train to get it")
    yield
    del app.state.model


app = FastAPI(lifespan=lifespan)


@app.post("/predict", response_model=ChurnProbability)
def predict(features: CustomerFeatures):
    df = pd.DataFrame([features.model_dump()])
    prob = app.state.model.predict_proba(df)[:, 1]

    if float(prob[0]) >= threshold:
        return {"churn_probability": float(prob[0]), "will_churn": True}
    else:
        return {"churn_probability": float(prob[0]), "will_churn": False}
    

@app.get('/health')
def health():
    return {'status': 'ok'}