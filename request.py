import requests

customer = {'tenure_months': 90,
            'monthly_charge': 133.3,
            'support_tickets_90d': 10,
            'contract_type': "monthly",
            'auto_pay': True}

url = 'http://127.0.0.1:8000/predict'

r = requests.post(url, json=customer)
result = r.json()


print(result)