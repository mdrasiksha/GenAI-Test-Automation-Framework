import requests
from jsonschema import validate

def test_billing_api():

    response = requests.get(
        "https://api.example.com/billing"
    )

    assert response.status_code == 200

    schema = {
        "type": "object",
        "required": ["customer_id", "amount"],
        "properties": {
            "customer_id": {"type": "string"},
            "amount": {"type": "number"}
        }
    }

    validate(
        instance=response.json(),
        schema=schema
    )