# llm/gemini_client.py
"""
LLM client initialization.
Supports both Google Gemini API and local Ollama server dynamically.
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatOllama
from utils.logger import get_logger

logger = get_logger("LLMClient")


def get_llm_client(config: dict = None, temperature: float = 0.2):
    """Returns an initialized LLM client based on the configuration.

    Supported:
      - Google Gemini (provider="gemini")
      - Ollama (provider="ollama")
    """
    if not config:
        config = {"provider": "gemini"}

    provider = config.get("provider", "gemini").lower()

    if provider == "ollama":
        base_url = config.get("ollama_base_url") or os.environ.get("OLLAMA_BASE_URL") or "http://localhost:11434"
        model = config.get("ollama_model") or os.environ.get("OLLAMA_MODEL") or "llama3"
        logger.info(f"Initializing ChatOllama with model '{model}' at base URL '{base_url}'...")
        return ChatOllama(
            base_url=base_url,
            model=model,
            temperature=temperature
        )
    else:
        # Default to Gemini API
        key = config.get("api_key") or os.environ.get("GOOGLE_API_KEY")
        if not key:
            logger.error("No Gemini API key found. Please set GOOGLE_API_KEY or provide it dynamically.")
            raise ValueError("Google API key not found. Please provide a valid key.")

        logger.info("Initializing ChatGoogleGenerativeAI client with model 'gemini-2.5-flash'...")
        return ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=key,
            temperature=temperature,
            max_output_tokens=4096
        )


def get_gemini_client(api_key: str = None, temperature: float = 0.2) -> ChatGoogleGenerativeAI:
    """Fallback alias for existing single-provider references."""
    return get_llm_client({"provider": "gemini", "api_key": api_key}, temperature)
