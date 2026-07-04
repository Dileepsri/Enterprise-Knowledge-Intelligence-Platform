import uuid

from src.embeddings.embedding_service import EmbeddingService
from src.ingestion.text_chunker import TextChunker
from src.models.document import Document
from src.repositories.chroma_repository import ChromaRepository


class IngestionPipeline:

    def __init__(self):

        self.chunker = TextChunker()

        self.embedding_service = EmbeddingService()

        self.repository = ChromaRepository()

    def ingest(
        self,
        text: str,
        filename: str,
    ) -> int:

        chunks = self.chunker.split_text(text)

        for index, chunk in enumerate(chunks):

            document = Document(
                id=str(uuid.uuid4()),
                content=chunk,
                source=filename,
                chunk_number=index + 1,
            )

            embedding = self.embedding_service.generate_embedding(
                document.content
            )

            self.repository.add_document(
                document=document,
                embedding=embedding,
            )

        return len(chunks)