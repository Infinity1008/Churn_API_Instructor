import requests, json

# Load sample input
with open("test_data/sample_input.json") as f:
    payload = json.load(f)

# Hit Flask endpoint
url = "http://localhost:8000/predict"
resp = requests.post(url, json=payload)
assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"

data = resp.json()
assert "churn_probability" in data and "churn_prediction" in data, "Missing keys"
print("✅ /predict endpoint works!")
