# utils/logger.py
"""Centralised logging configuration for MedGuardian AI."""

import logging
import sys

def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Returns a named logger with a consistent format."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "[%(asctime)s] [%(name)s] [%(levelname)s] %(message)s",
            datefmt="%H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.setLevel(level)
    return logger
