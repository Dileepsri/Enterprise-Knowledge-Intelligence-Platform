from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from src.core.logger import logger
from src.services.evaluation_service import evaluation_service


router = APIRouter()


class EvaluationRequest(BaseModel):
    session_id: str = Field(..., example="test-session")
    question: str = Field(
        ...,
        example="Summarize my resume"
    )
    ground_truth: str = Field(
        ...,
        example="A concise professional summary of the uploaded resume."
    )


@router.post(
    "/run",
    summary="Run RAG Evaluation",
    description="Evaluates the current RAG pipeline using RAGAS metrics.",
)
def run_evaluation(
    request: EvaluationRequest,
):

    logger.info("Received evaluation request.")

    try:

        result = evaluation_service.evaluate(
            session_id=request.session_id,
            question=request.question,
            ground_truth=request.ground_truth,
        )

        logger.info("Evaluation completed successfully.")

        return result

    except Exception as e:

        logger.exception("Evaluation API failed.")

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )