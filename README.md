# Churn Prediction API

A small FastAPI app that serves a customer churn model. You send it a customer's details and it returns the probability that they cancel, and whether that probability is high enough to flag them.

## What's in the repo

```
src/
  api.py        the FastAPI app (/health and /predict)
  schemas.py    input and output rules
tests/
  test_api.py   tests for the API
churn_model.joblib   the trained model (a scikit-learn Pipeline)
request.py           example script that calls the API
requirements.txt
```

The model is a scikit-learn Pipeline, so it does its own preprocessing (scaling and encoding). The API only builds a one-row table from the request and calls the model. `churn_model.joblib` has to be in the repo root, next to `src/`. If it's missing, the app won't start.

## Install

You need Python 3 and the versions pinned in `requirements.txt` (the model was saved with scikit-learn 1.8.0).

```
python -m venv .venv
.venv\Scripts\activate        # on Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Run the API

From the repo root:

```
uvicorn src.api:app --reload
```

Then open http://127.0.0.1:8000/docs to try it in the browser.

## Endpoints

| Endpoint | What it does |
|---|---|
| `GET /health` | returns `{"status": "ok"}` |
| `POST /predict` | takes one customer, returns the churn prediction |

### Input for `/predict`

| Field | Type | Rule |
|---|---|---|
| `tenure_months` | integer | 0 to 120 |
| `monthly_charge` | number | greater than 0, at most 500 |
| `support_tickets_90d` | integer | 0 or more |
| `contract_type` | text | `"monthly"`, `"one_year"` or `"two_year"` |
| `auto_pay` | true/false | |

If a request breaks a rule (a missing field, a wrong type, a value out of range, a contract type that isn't one of the three), the API answers with a `422` that says which field is wrong.

### Output

```json
{"churn_probability": 0.8668901026198341, "will_churn": true}
```

- `churn_probability` is the model's probability that the customer cancels, between 0 and 1.
- `will_churn` is `true` when the probability is 0.35 or higher.

### Example

With the server running:

```python
import httpx

customer = {
    "tenure_months": 3,
    "monthly_charge": 89.9,
    "support_tickets_90d": 4,
    "contract_type": "monthly",
    "auto_pay": False,
}

response = httpx.post("http://127.0.0.1:8000/predict", json=customer)
print(response.json())
```

This prints the output shown above. `request.py` does the same thing with another customer.

## Tests

From the repo root:

```
python -m pytest
```

The tests start the app, so `churn_model.joblib` must be in place.