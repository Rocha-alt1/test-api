from pathlib import Path

import joblib
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from src.api import app

MODEL_PATH = Path(__file__).resolve().parent.parent / "churn_model.joblib"

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200


def test_missing_input(client):
    customer = {
        'tenure_months': 12,
        'monthly_charge': 456.33,
        'support_tickets_90d': 10,
        'contract_type': 'one_year'
    }

    response = client.post('/predict', json=customer)
    json = response.json()
    
    print(f"missing input: {json['detail'][0]['loc'][1]}")
    assert response.status_code == 422


def test_parity(client):

    customer = {
            'tenure_months': 12,
            'monthly_charge': 456.33,
            'support_tickets_90d': 10,
            'contract_type': 'one_year',
            'auto_pay': True
        }

    model = joblib.load(MODEL_PATH)

    df = pd.DataFrame([customer])
    prob = model.predict_proba(df)[:, 1]

    response = client.post('/predict', json=customer)
    result = response.json()

    assert prob == pytest.approx(result['churn_probability'])