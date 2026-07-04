import chromadb


class ChromaService:

    def __init__(self):
        self.client = chromadb.PersistentClient(path="data/chromadb")

        self.collection = self.client.get_or_create_collection(
            name="knowledge_base"
        )

    def add_document(
        self,
        document_id: str,
        text: str,
        embedding: list[float],
        metadata: dict
    ):

        self.collection.add(
            ids=[document_id],
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def search(
        self,
        embedding: list[float],
        top_k: int = 5
    ):

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )