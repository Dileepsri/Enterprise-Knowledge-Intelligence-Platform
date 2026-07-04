from fastapi import APIRouter
from pydantic import BaseModel, Field

from src.services.batch_evaluation_service import batch_evaluation_service

router = APIRouter()


class BatchEvaluationRequest(BaseModel):
    dataset_path: str = Field(
        default="src/evaluation/sample_dataset.json",
        description="Path to the evaluation dataset JSON file."
    )


@router.post("/run")
def run_batch_evaluation(request: BatchEvaluationRequest):
    return batch_evaluation_service.run(
        request.dataset_path
    )