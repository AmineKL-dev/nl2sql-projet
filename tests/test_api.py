from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_health_check():
    """Vérifie que l'endpoint de santé répond bien avec un statut 200."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "online", "message": "L'API NL2SQL est opérationnelle."}

def test_invalid_query_payload():
    """Vérifie qu'un payload malformé renvoie une erreur 422."""
    response = client.post("/api/v1/query", json={"wrong_key": "test"})
    assert response.status_code == 422