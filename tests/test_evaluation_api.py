from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_evaluation_api():
    """
    Test the RAG Evaluation endpoint.
    """

    payload = {
        "session_id": "pytest-session",
        "question": "Summarize my resume",
        "ground_truth": "A concise professional summary of the uploaded resume."
    }

    response = client.post(
        "/api/v1/evaluation/run",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)

    assert len(data) > 0