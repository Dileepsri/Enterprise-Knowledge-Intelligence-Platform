from statistics import mean


class EvaluationReport:

    def summarize(self, results):

        if not results:

            return {}

        return {

            "questions": len(results),

            "average_faithfulness": mean(
                r.faithfulness for r in results
            ),

            "average_answer_relevancy": mean(
                r.answer_relevancy for r in results
            ),

            "average_context_precision": mean(
                r.context_precision for r in results
            ),

            "average_context_recall": mean(
                r.context_recall for r in results
            ),

            "overall_score": mean(
                r.overall_score for r in results
            ),

        }