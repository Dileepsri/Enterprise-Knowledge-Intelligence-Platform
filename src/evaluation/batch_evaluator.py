import json
from pathlib import Path

from src.core.logger import logger
from src.evaluation.evaluator import evaluator


class BatchEvaluator:

    def run(
        self,
        dataset_path: str,
        session_id: str = "batch-evaluation",
    ):

        logger.info("=" * 80)
        logger.info("STARTING BATCH EVALUATION")
        logger.info("=" * 80)

        dataset = json.loads(
            Path(dataset_path).read_text(
                encoding="utf-8"
            )
        )

        results = []

        for index, sample in enumerate(dataset, start=1):

            logger.info(
                "Running evaluation %s/%s",
                index,
                len(dataset),
            )

            result = evaluator.evaluate(
                session_id=session_id,
                question=sample["question"],
                ground_truth=sample["ground_truth"],
            )

            results.append(result)

        return results


batch_evaluator = BatchEvaluator()