from google import genai

from src.config.settings import settings


class EmbeddingService:
    """
    Generates embeddings using Google's embedding model.
    """

    def __init__(self):
        self.client = genai.Client(api_key=settings.GOOGLE_API_KEY)
        self.model = "gemini-embedding-001"

    def generate_embedding(self, text: str):
        response = self.client.models.embed_content(
            model=self.model,
            contents=text,
        )

        return response.embeddings[0].values

    def generate_embeddings(self, texts: list[str]):
        embeddings = []

        for text in texts:
            embeddings.append(self.generate_embedding(text))

        return embeddings