import chromadb

from src.config.settings import settings
from src.models.document import Document
from src.models.search_result import SearchResult


class ChromaRepository:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION_NAME
        )

    def add_document(
        self,
        document: Document,
        embedding: list[float],
    ):

        self.collection.add(
            ids=[document.id],
            documents=[document.content],
            embeddings=[embedding],
            metadatas=[
                {
                    "source": document.source,
                    "chunk_number": document.chunk_number,
                }
            ],
        )

    def search(
        self,
        embedding: list[float],
        top_k: int = 5,
    ) -> SearchResult:

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k * 3,
            include=[
                "documents",
                "metadatas",
                "distances",
            ],
        )

        documents = []

        seen_chunks = set()

        ids = results["ids"][0]
        contents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for i in range(len(ids)):

            metadata = metadatas[i] or {}

            source = metadata.get(
                "source",
                "Unknown",
            )

            chunk_number = metadata.get(
                "chunk_number",
                0,
            )

            distance = float(
                distances[i]
            )

            chunk_key = (
                source,
                chunk_number,
            )

            if chunk_key in seen_chunks:
                continue

            seen_chunks.add(chunk_key)

            documents.append(

                Document(
                    id=ids[i],
                    content=contents[i],
                    source=source,
                    chunk_number=chunk_number,
                    score=distance,
                )

            )

            if len(documents) >= top_k:
                break

        return SearchResult(
            documents=documents
        )