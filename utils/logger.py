"""Application logging configuration."""

import logging

from config import LOG_PATH


def get_logger() -> logging.Logger:
    """Return the configured authentication audit logger."""
    logger = logging.getLogger("authentication")
    if logger.handlers:
        return logger
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    logger.propagate = False
    return logger

