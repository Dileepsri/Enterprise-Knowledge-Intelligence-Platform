from typing import List

from rank_bm25 import BM25Okapi

from src.repositories.chroma_repository import ChromaRepository


class BM25Retriever:
    """
    Keyword Retriever using BM25.

    This retriever complements vector search by
    handling exact keyword matching.
    """

    def __init__(self):

        self.repository = ChromaRepository()

        self.documents = []

        self.tokenized_documents = []

        self.bm25 = None

        self._build_index()

    def _build_index(self):

        print("\nBuilding BM25 Index...")

        try:

            collection = self.repository.collection

            result = collection.get(
                include=["documents", "metadatas"]
            )

            docs = result.get("documents", [])

            metas = result.get("metadatas", [])

            self.documents = []

            self.tokenized_documents = []

            for doc, meta in zip(docs, metas):

                self.documents.append(
                    {
                        "content": doc,
                        "metadata": meta,
                    }
                )

                self.tokenized_documents.append(
                    doc.lower().split()
                )

            if self.tokenized_documents:

                self.bm25 = BM25Okapi(
                    self.tokenized_documents
                )

                print(
                    f"Indexed {len(self.documents)} documents."
                )

            else:

                print("No documents found.")

        except Exception as e:

            print("BM25 Index Error")
            print(e)

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ) -> List[dict]:

        if self.bm25 is None:

            return []

        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(
            tokenized_query
        )

        ranked = sorted(
            zip(scores, self.documents),
            key=lambda x: x[0],
            reverse=True,
        )

        results = []

        for score, doc in ranked[:top_k]:

            results.append(
                {
                    "score": float(score),
                    "content": doc["content"],
                    "metadata": doc["metadata"],
                }
            )

        return results