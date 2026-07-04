import math

from datasets import Dataset
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from ragas import evaluate
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.llms import LangchainLLMWrapper

from src.config.settings import settings
from src.core.logger import logger
from src.evaluation.metrics import RAGAS_METRICS
from src.services.chat_service import chat_service


class Evaluator:
    """
    Production RAG Evaluation Engine

    Workflow

    Question
        │
        ▼
    Chat Service
        │
        ▼
    Generated Answer
        │
        ▼
    RAGAS Evaluation
        │
        ▼
    Clean Scores
        │
        ▼
    JSON Response
    """

    def __init__(self):

        logger.info("Initializing RAG Evaluator...")

        self.llm = LangchainLLMWrapper(
            ChatGoogleGenerativeAI(
                model=settings.LLM_MODEL,
                google_api_key=settings.GOOGLE_API_KEY,
                temperature=0,
            )
        )

        self.embeddings = LangchainEmbeddingsWrapper(
            GoogleGenerativeAIEmbeddings(
                model=settings.EMBEDDING_MODEL,
                google_api_key=settings.GOOGLE_API_KEY,
            )
        )

        logger.info("RAG Evaluator initialized successfully.")

    def evaluate(
        self,
        session_id: str,
        question: str,
        ground_truth: str,
    ):

        logger.info("=" * 80)
        logger.info("Running RAGAS Evaluation")
        logger.info("=" * 80)

        # ----------------------------------------------------
        # Run Chat Pipeline
        # ----------------------------------------------------

        result = chat_service.ask(
            session_id=session_id,
            question=question,
        )

        answer = result["answer"]
        context = result["context"]

        dataset = Dataset.from_dict(
            {
                "question": [question],
                "answer": [answer],
                "contexts": [[context]],
                "ground_truth": [ground_truth],
            }
        )

        # ----------------------------------------------------
        # Execute Evaluation
        # ----------------------------------------------------

        logger.info("Running RAGAS metrics...")

        evaluation = evaluate(
            dataset=dataset,
            metrics=RAGAS_METRICS,
            llm=self.llm,
            embeddings=self.embeddings,
        )

        # ----------------------------------------------------
        # Convert to Dictionary
        # ----------------------------------------------------

        scores = (
            evaluation
            .to_pandas()
            .fillna(0.0)
            .to_dict(orient="records")[0]
        )

        cleaned_scores = {}

        for metric, value in scores.items():

            if isinstance(value, float):

                if math.isnan(value):

                    cleaned_scores[metric] = 0.0

                else:

                    cleaned_scores[metric] = round(value, 4)

            else:

                cleaned_scores[metric] = value

        logger.info("Evaluation completed successfully.")

        return {
            "question": question,
            "answer": answer,
            "context": context,
            "sources": result["sources"],
            "scores": cleaned_scores,
        }


evaluator = Evaluator()