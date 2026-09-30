"""LLM Router module for dynamically routing model requests across fallback providers."""

import logging
from typing import Callable, List, Optional, Tuple
from config import FALLBACK_PROVIDER, PRIMARY_PROVIDER
from .gemini_provider import generate_report as generate_gemini_report
from .ollama_provider import generate_report as generate_ollama_report

logger = logging.getLogger(__name__)

ProviderCallable = Callable[[str, Optional[str]], str]
KNOWN_PROVIDERS = {
    "gemini": ("Gemini", generate_gemini_report),
    "ollama": ("Ollama", generate_ollama_report),
}

DEFAULT_PROVIDER_CHAIN: List[Tuple[str, ProviderCallable]] = [
    KNOWN_PROVIDERS.get(PRIMARY_PROVIDER, ("Gemini", generate_gemini_report)),
    KNOWN_PROVIDERS.get(FALLBACK_PROVIDER, ("Ollama", generate_ollama_report)),
]


def generate_report(
    prompt: str,
    api_key: Optional[str] = None,
    providers: Optional[List[Tuple[str, ProviderCallable]]] = None,
) -> str:
  """Generate a report by executing an extensible fallback chain of providers.

  Attempts PRIMARY_PROVIDER first. If it raises an exception, automatically falls back
  to FALLBACK_PROVIDER (and any subsequent registered providers).

  Args:
      prompt: The input prompt string for generation.
      api_key: Optional Google AI Studio API Key passed down to providers.
      providers: Optional custom ordered list of (name, provider_fn) tuples.

  Returns:
      The generated report text response from the first succeeding provider.

  Raises:
      RuntimeError: If all configured providers fail to generate a report.
  """
  chain = providers if providers is not None else DEFAULT_PROVIDER_CHAIN
  last_error: Optional[Exception] = None

  for provider_name, provider_fn in chain:
    try:
      logger.info("Attempting report generation via provider: %s", provider_name)
      report_text = provider_fn(prompt, api_key)
      if report_text and report_text.strip():
        logger.info(
            "Report successfully generated via provider: %s", provider_name
        )
        return report_text
    except Exception as err:
      logger.warning(
          "Provider '%s' failed: %s. Triggering fallback...", provider_name, err
      )
      last_error = err

  raise RuntimeError(
      f"All LLM providers in fallback chain failed. Last error: {last_error}"
  )
