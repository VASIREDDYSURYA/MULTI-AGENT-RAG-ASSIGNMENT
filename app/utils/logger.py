import logging
from pathlib import Path


LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "%(name)s | "
    "%(message)s"
)

LOG_LEVEL = logging.INFO

LOG_DIRECTORY = Path("logs")
LOG_DIRECTORY.mkdir(
    exist_ok=True
)

LOG_FILE = (
    LOG_DIRECTORY /
    "multi_agent_rag.log"
)


logger = logging.getLogger(
    "multi_agent_rag"
)

logger.setLevel(
    LOG_LEVEL
)

if not logger.handlers:
    formatter = logging.Formatter(
        LOG_FORMAT
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(
        formatter
    )

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )
    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        console_handler
    )

    logger.addHandler(
        file_handler
    )