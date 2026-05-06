from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_simulate_payment():
    # First register and login to get token
    client.post('/auth/register', json={'email': 'pay@example.com', 'password': 'pw', 'is_owner': False})
    login_resp = client.post('/auth/login', json={'email': 'pay@example.com', 'password': 'pw'})
    token = login_resp.json()['access_token']
    # Simulate a payment (no auth required in current endpoint, but we include token anyway)
    resp = client.post('/payments/simulate?property_id=1&amount=100.0', headers={'Authorization': f'Bearer {token}'})
    assert resp.status_code == 200
    data = resp.json()
    assert data['status'] == 'simulated'
    assert data['property_id'] == 1
    assert data['amount'] == 100.0
