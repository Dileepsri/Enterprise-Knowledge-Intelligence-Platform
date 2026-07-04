import os

from langsmith import Client

from src.config.settings import settings
from src.core.logger import logger


class LangSmithTracer:
    """
    Production-ready LangSmith integration.

    Responsible for:

    - Configuring LangSmith
    - Creating the client
    - Providing connection status
    """

    def __init__(self):

        self.client = None
        self.enabled = settings.LANGCHAIN_TRACING_V2

        if not self.enabled:

            logger.warning(
                "LangSmith tracing is disabled."
            )

            return

        self._configure_environment()
        self._initialize_client()

    def _configure_environment(self):

        os.environ["LANGCHAIN_TRACING_V2"] = "true"

        os.environ["LANGCHAIN_API_KEY"] = (
            settings.LANGCHAIN_API_KEY
        )

        os.environ["LANGCHAIN_PROJECT"] = (
            settings.LANGCHAIN_PROJECT
        )

        os.environ["LANGCHAIN_ENDPOINT"] = (
            settings.LANGCHAIN_ENDPOINT
        )

    def _initialize_client(self):

        try:

            self.client = Client()

            logger.info(
                "LangSmith initialized successfully."
            )

        except Exception:

            logger.exception(
                "Unable to initialize LangSmith."
            )

            self.client = None

    @property
    def is_enabled(self):

        return self.enabled and self.client is not None


tracer = LangSmithTracer()