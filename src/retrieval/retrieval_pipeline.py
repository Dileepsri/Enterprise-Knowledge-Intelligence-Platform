import time

from src.core.logger import logger
from src.retrieval.retrieval_service import RetrievalService
from src.retrieval.bm25_retriever import BM25Retriever


class RetrievalPipeline:
    """
    Enterprise Hybrid Retrieval Pipeline

    Workflow

    Query
        │
        ▼
    Vector Search
        │
        ▼
    BM25 Search
        │
        ▼
    Merge Results
        │
        ▼
    Remove Duplicates
        │
        ▼
    Return Top Documents

    (Cross Encoder reranker will be added later.)
    """

    def __init__(self):

        self.vector = RetrievalService()
        self.bm25 = BM25Retriever()

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ):

        logger.info("=" * 80)
        logger.info("HYBRID RETRIEVAL")
        logger.info("=" * 80)

        start = time.perf_counter()

        # ----------------------------------------------------
        # Vector Search
        # ----------------------------------------------------

        logger.info("Running vector search...")

        vector_results = self.vector.retrieve(
            query=query,
            top_k=max(top_k * 2, 10),
        )

        if vector_results is None:
            raise RuntimeError(
                "Vector retrieval returned None."
            )

        logger.info(
            "Vector search returned %d documents.",
            len(vector_results.documents),
        )

        # ----------------------------------------------------
        # BM25 Search
        # ----------------------------------------------------

        logger.info("Running BM25 search...")

        bm25_results = self.bm25.retrieve(
            query=query,
            top_k=max(top_k * 2, 10),
        )

        logger.info(
            "BM25 search returned %d documents.",
            len(bm25_results),
        )

        # ----------------------------------------------------
        # Merge Results
        # ----------------------------------------------------

        merged = []
        seen = set()

        for doc in vector_results.documents:

            key = (
                doc.source,
                doc.chunk_number,
            )

            if key in seen:
                continue

            seen.add(key)
            merged.append(doc)

        for item in bm25_results:

            metadata = item["metadata"]

            key = (
                metadata.get("source"),
                metadata.get("chunk_number"),
            )

            if key in seen:
                continue

            seen.add(key)

            merged.append(

                type(
                    "HybridDocument",
                    (),
                    {
                        "content": item["content"],
                        "source": metadata.get("source"),
                        "chunk_number": metadata.get(
                            "chunk_number"
                        ),
                        "score": 0.50,
                    },
                )()

            )

        logger.info(
            "Merged into %d unique documents.",
            len(merged),
        )

        # ----------------------------------------------------
        # Final Top-K
        # ----------------------------------------------------

        vector_results.documents = merged[:top_k]

        elapsed = time.perf_counter() - start

        logger.info(
            "Returning %d documents.",
            len(vector_results.documents),
        )

        logger.info(
            "Hybrid retrieval completed in %.2f seconds.",
            elapsed,
        )

        return vector_results