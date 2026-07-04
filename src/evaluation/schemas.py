from pydantic import BaseModel
from typing import List


class EvaluationResult(BaseModel):

    question: str

    answer: str

    ground_truth: str

    retrieved_context: List[str]

    retrieval_score: float

    faithfulness: float

    answer_relevancy: float

    context_precision: float

    context_recall: float

    overall_score: float