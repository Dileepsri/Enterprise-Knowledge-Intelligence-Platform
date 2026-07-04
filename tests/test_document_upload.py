from pathlib import Path

from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_document_upload():
    """
    Test uploading a PDF document.
    """

    pdf_path = Path("tests/fixtures/sample.pdf")

    assert pdf_path.exists(), "sample.pdf not found."

    with open(pdf_path, "rb") as pdf:

        response = client.post(
            "/api/v1/documents/upload",
            files={
                "files": (
                    "sample.pdf",
                    pdf,
                    "application/pdf",
                )
            },
        )

    assert response.status_code == 200

    data = response.json()

    assert "message" in data
    assert "documents" in data

    assert isinstance(data["documents"], list)

    assert len(data["documents"]) >= 1