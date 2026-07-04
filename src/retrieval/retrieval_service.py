from src.embeddings.embedding_service import EmbeddingService
from src.models.search_result import SearchResult
from src.repositories.chroma_repository import ChromaRepository


class RetrievalService:
    """
    Handles semantic retrieval from the vector database.
    """

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.repository = ChromaRepository()

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ) -> SearchResult:

        embedding = self.embedding_service.generate_embedding(query)

        return self.repository.search(
            embedding=embedding,
            top_k=top_k
        )