import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register_and_login():
    # Register a new user
    resp = client.post('/auth/register', json={
        'email': 'test@example.com',
        'password': 'secret',
        'is_owner': False
    })
    assert resp.status_code == 201
    # Login
    resp = client.post('/auth/login', json={
        'email': 'test@example.com',
        'password': 'secret'
    })
    assert resp.status_code == 200
    data = resp.json()
    assert 'access_token' in data
    assert data['token_type'] == 'bearer'
