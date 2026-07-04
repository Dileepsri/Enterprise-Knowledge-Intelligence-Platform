class DummyReranker:
    """
    Temporary reranker.
    Simply returns the first top_k documents.
    """

    def rerank(self, question, documents, top_k=5):
        return documents[:top_k]


reranker = DummyReranker()