from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health_endpoint():
    """
    Verify that the health endpoint is reachable.
    """

    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert "status" in data