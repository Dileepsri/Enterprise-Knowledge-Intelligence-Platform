import time

from google import genai
from google.genai.errors import APIError

from src.config.settings import settings
from src.core.logger import logger


class GeminiService:
    """
    Production-ready Gemini Service.

    Responsibilities:
    - Initialize Gemini client
    - Retry failed requests
    - Fallback across multiple models
    - Log execution details
    - Return validated responses
    """

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.GOOGLE_API_KEY
        )

        self.primary_model = settings.LLM_MODEL

        self.fallback_models = [
            "gemini-2.0-flash",
            "gemini-flash-latest",
            "gemini-3.5-flash",
        ]

        self.max_retries = 3

        self.retry_delay = 3

    def generate(
        self,
        prompt: str,
    ) -> str:

        models = [self.primary_model] + [
            model
            for model in self.fallback_models
            if model != self.primary_model
        ]

        last_exception = None

        for model in models:

            logger.info("Trying Gemini model: %s", model)

            for attempt in range(1, self.max_retries + 1):

                try:

                    start = time.perf_counter()

                    response = self.client.models.generate_content(
                        model=model,
                        contents=prompt,
                    )

                    elapsed = time.perf_counter() - start

                    if response is None:
                        raise RuntimeError(
                            "Gemini returned None."
                        )

                    text = getattr(response, "text", None)

                    if not text:
                        raise RuntimeError(
                            "Gemini returned an empty response."
                        )

                    logger.info(
                        "Model '%s' responded successfully in %.2f seconds.",
                        model,
                        elapsed,
                    )

                    return text.strip()

                except APIError as exc:

                    last_exception = exc

                    logger.warning(
                        "Attempt %d/%d failed for model '%s'.",
                        attempt,
                        self.max_retries,
                        model,
                    )

                    logger.warning(str(exc))

                    if attempt < self.max_retries:
                        logger.info(
                            "Retrying in %d seconds...",
                            self.retry_delay,
                        )
                        time.sleep(self.retry_delay)

                except Exception as exc:

                    last_exception = exc

                    logger.exception(
                        "Unexpected Gemini error while using model '%s'.",
                        model,
                    )

                    break

            logger.warning(
                "Switching to fallback model..."
            )

        logger.exception(
            "All Gemini models failed."
        )

        raise RuntimeError(
            f"All Gemini models failed.\n\n{last_exception}"
        )


gemini_service = GeminiService()