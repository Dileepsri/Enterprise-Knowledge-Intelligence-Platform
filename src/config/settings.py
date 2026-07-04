from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Centralized application configuration.

    Loads all configuration values from the .env file using Pydantic Settings.
    """

    # ======================================================
    # Application
    # ======================================================

    APP_NAME: str = "AI Knowledge Operations Platform"
    APP_VERSION: str = "1.0.0"

    ENVIRONMENT: Literal[
        "development",
        "staging",
        "production",
    ] = "development"

    DEBUG: bool = True

    # ======================================================
    # Google Gemini
    # ======================================================

    GOOGLE_API_KEY: str

    LLM_MODEL: str = "gemini-2.5-flash"

    EMBEDDING_MODEL: str = "text-embedding-004"

    LLM_TEMPERATURE: float = 0.0

    REQUEST_TIMEOUT: int = 120

    # ======================================================
    # Vector Database
    # ======================================================

    VECTOR_DB: str = "chromadb"

    CHROMA_DB_PATH: str = "data/vector_store"

    CHROMA_COLLECTION_NAME: str = "knowledge_base"

    # ======================================================
    # Retrieval Configuration
    # ======================================================

    VECTOR_TOP_K: int = 5

    BM25_TOP_K: int = 10

    FINAL_TOP_K: int = 5

    # ======================================================
    # Document Processing
    # ======================================================

    CHUNK_SIZE: int = 1000

    CHUNK_OVERLAP: int = 200

    UPLOAD_DIR: str = "data/uploads"

    # ======================================================
    # Reports
    # ======================================================

    REPORTS_DIR: str = "reports"

    # ======================================================
    # Logging
    # ======================================================

    LOG_LEVEL: str = "INFO"

    # ======================================================
    # LangSmith
    # ======================================================

    LANGCHAIN_API_KEY: str = ""

    LANGCHAIN_TRACING_V2: bool = False

    LANGCHAIN_PROJECT: str = (
        "AI-Knowledge-Operations-Platform"
    )

    LANGCHAIN_ENDPOINT: str = (
        "https://api.smith.langchain.com"
    )

    # ======================================================
    # Retry Configuration
    # ======================================================

    MAX_RETRIES: int = 3

    INITIAL_RETRY_DELAY: int = 2

    BACKOFF_FACTOR: float = 2.0

    # ======================================================
    # Settings Configuration
    # ======================================================

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


settings = Settings()