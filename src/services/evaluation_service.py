from src.core.logger import logger
from src.evaluation.report_generator import report_generator
from src.evaluation.evaluator import evaluator


class EvaluationService:
    """
    Service responsible for running RAG evaluations
    and generating evaluation reports.
    """

    def evaluate(
        self,
        session_id: str,
        question: str,
        ground_truth: str,
    ):

        logger.info("=" * 80)
        logger.info("STARTING RAG EVALUATION")
        logger.info("=" * 80)

        logger.info("Question: %s", question)

        try:

            # -----------------------------
            # Run Evaluation
            # -----------------------------

            result = evaluator.evaluate(
                session_id=session_id,
                question=question,
                ground_truth=ground_truth,
            )

            # -----------------------------
            # Generate Reports
            # -----------------------------

            report_files = report_generator.generate(result)

            result["reports"] = report_files

            logger.info("Reports generated successfully.")

            logger.info("RAG Evaluation completed successfully.")

            return result

        except Exception:

            logger.exception("RAG Evaluation failed.")

            raise


evaluation_service = EvaluationService()