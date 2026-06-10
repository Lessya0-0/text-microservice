from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "text-analyzer"}

def test_analyze_text():
    payload = {"text": "hello"}
    response = client.post("/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["length"] == 5
    assert data["reversed"] == "olleh"
    assert data["is_palindrome"] is False