import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from src.config.settings import settings

LOGGER_NAME = "ai_knowledge_platform"


def setup_logger() -> logging.Logger:
    """
    Configure the application logger.

    Features
    --------
    - Console logging
    - Rotating file logging
    - Centralized formatting
    """

    logger = logging.getLogger(LOGGER_NAME)

    if logger.handlers:
        return logger

    logger.setLevel(getattr(logging, settings.LOG_LEVEL.upper()))

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    )

    # ----------------------------------------------------
    # Console Logger
    # ----------------------------------------------------

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # ----------------------------------------------------
    # File Logger
    # ----------------------------------------------------

    log_directory = Path("logs")
    log_directory.mkdir(exist_ok=True)

    file_handler = RotatingFileHandler(
        log_directory / "application.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False

    logger.info("=" * 80)
    logger.info("Logger initialized successfully.")
    logger.info("=" * 80)

    return logger


logger = setup_logger()