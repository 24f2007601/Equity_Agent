"""Local Ollama provider implementation using ollama SDK."""

from typing import Optional
import ollama
from config import OLLAMA_MODEL
from prompts.prompts import SYSTEM_INSTRUCTION
from utils.logger import logger


def generate_report(prompt: str, api_key: Optional[str] = None) -> str:
  """Generate an equity research report using a local Ollama model.

  Args:
      prompt: The formatted research input prompt.
      api_key: Unused for local Ollama, maintained for provider signature compatibility.

  Returns:
      Generated report text string.

  Raises:
      Exception: Propagates underlying connection or runtime errors for upstream handling.
  """
  del api_key
  logger.info("Ollama fallback started")
  try:
    response = ollama.generate(
        model=OLLAMA_MODEL,
        prompt=prompt,
        system=SYSTEM_INSTRUCTION,
    )
    logger.info("Ollama completed")
    return str(response.get("response", ""))
  except Exception as err:
    logger.error("Ollama failed: %s", err)
    raise err
