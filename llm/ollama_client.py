# llm/ollama_client.py
"""Ollama client wrapper for MedGuardian AI.
Implements a simple `get_ollama_client` function that returns a LangChain Ollama
LLM instance configured via environment variables.
"""

import os
from langchain_community.llms import Ollama
from utils.logger import get_logger

logger = get_logger("OllamaClient")

def get_ollama_client(config: dict | None = None):
    """Create and return an Ollama LLM client.

    Reads environment variables:
    - OLLAMA_URL (default ``http://localhost:11434``)
    - OLLAMA_MODEL (default ``llama3``)
    ``config`` may contain a ``model`` key to override.
    """
    url = os.getenv("OLLAMA_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "llama3")
    if config and isinstance(config, dict) and config.get("model"):
        model = config["model"]
    logger.info(f"Creating Ollama client – URL: {url}, model: {model}")
    return Ollama(base_url=url, model=model)
