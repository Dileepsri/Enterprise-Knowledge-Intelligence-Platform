from statistics import mean

from src.core.logger import logger
from src.evaluation.batch_evaluator import batch_evaluator
from src.evaluation.report_generator import report_generator


class BatchEvaluationService:

    def run(self, dataset_path: str):

        logger.info("=" * 80)
        logger.info("STARTING BATCH EVALUATION SERVICE")
        logger.info("=" * 80)

        results = batch_evaluator.run(dataset_path)

        metric_names = [
            "faithfulness",
            "answer_relevancy",
            "context_precision",
            "context_recall",
        ]

        averages = {}

        for metric in metric_names:

            values = [
                r["scores"].get(metric, 0)
                for r in results
                if isinstance(r["scores"].get(metric, 0), (int, float))
            ]

            averages[metric] = round(
                mean(values) if values else 0,
                4,
            )

        summary = {
            "total_questions": len(results),
            "average_scores": averages,
            "results": results,
        }

        report_files = report_generator.generate(summary)

        summary["reports"] = report_files

        logger.info("Batch evaluation completed.")

        return summary


batch_evaluation_service = BatchEvaluationService()