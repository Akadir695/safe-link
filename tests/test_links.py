from fastapi.testclient import TestClient

from app.main import app


def test_unknown_code_returns_404():
    with TestClient(app) as client:
        response = client.get("/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Short link not found"}
    
