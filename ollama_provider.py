"""Ollama provider module for local model generation using official Ollama SDK."""

import ollama
from config import OLLAMA_MODEL
from utils.logger import logger


def generate_report(prompt: str) -> str:
  """Generate a report using the local Ollama model.

  Args:
      prompt: The input prompt string for generation.

  Returns:
      The generated report text response from the model.
  """
  logger.info("Ollama fallback started")
  try:
    response = ollama.generate(model=OLLAMA_MODEL, prompt=prompt)
    logger.info("Ollama completed")
    return str(response["response"])
  except Exception as err:
    logger.error("Ollama failed: %s", err)
    raise err
