"""
RAGAS Metrics Configuration

This module centralizes all evaluation metrics used by the
AI Knowledge Operations Platform.
"""

from ragas.metrics import (
    answer_relevancy,
    context_precision,
    context_recall,
    faithfulness,
)


RAGAS_METRICS = [
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall,
]