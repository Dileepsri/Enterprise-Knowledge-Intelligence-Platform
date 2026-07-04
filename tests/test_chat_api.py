from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_chat_endpoint():
    """
    Test the Chat API endpoint.
    """

    payload = {
        "session_id": "pytest-session",
        "question": "Summarize my resume"
    }

    response = client.post(
        "/api/v1/chat",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "answer" in data
    assert "sources" in data

    assert isinstance(data["answer"], str)
    assert isinstance(data["sources"], list)