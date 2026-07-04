from fastapi.testclient import TestClient

from src.main import app
from src.services.batch_evaluation_service import batch_evaluation_service

client = TestClient(app)


def test_batch_evaluation_api(monkeypatch):
    """
    Test the Batch Evaluation endpoint without running
    the actual evaluation pipeline.
    """

    def fake_run(dataset_path: str):
        return {
            "status": "success",
            "message": "Batch evaluation completed successfully.",
            "dataset": dataset_path,
        }

    monkeypatch.setattr(
        batch_evaluation_service,
        "run",
        fake_run,
    )

    payload = {
        "dataset_path": "src/evaluation/sample_dataset.json"
    }

    response = client.post(
        "/api/v1/evaluation/batch/run",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"

    assert data["dataset"] == "src/evaluation/sample_dataset.json"