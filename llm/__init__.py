# llm/__init__.py
"""LLM package – exports chain factories and client selection.
Provides a unified `get_llm_client` that returns either the Gemini client
or an Ollama client based on environment configuration.
"""

import os
from .gemini_client import get_gemini_client

def get_llm_client(config: dict | None = None):
    """Return an appropriate LLM client.

    Selection driven by ``USE_OLLAMA`` env var (case‑insensitive "true").
    If true, uses Ollama client; otherwise defaults to Gemini.
    """
    use_ollama = os.getenv("USE_OLLAMA", "false").lower() == "true"
    if use_ollama:
        from .ollama_client import get_ollama_client
        return get_ollama_client(config)
    return get_gemini_client(config)

from .chains import (
    medical_chain,
    care_chain,
    doctor_chain,
    emergency_chain,
    summary_chain,
)

__all__ = [
    "get_llm_client",
    "medical_chain",
    "care_chain",
    "doctor_chain",
    "emergency_chain",
    "summary_chain",
]
