"""Gemini provider module for Google Gemini API model generation using official SDK."""

import os
from google import genai
from google.genai import types
from config import GEMINI_MODEL, MAX_OUTPUT_TOKENS, TEMPERATURE
from utils.logger import logger


def generate_report(prompt: str) -> str:
  """Generate a report using Google Gemini Flash API.

  Args:
      prompt: The input prompt string for generation.

  Returns:
      The generated report text response from the model.
  """
  logger.info("Gemini request started")
  try:
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key) if api_key else genai.Client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=TEMPERATURE,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )

    return str(response.text or "")
  except Exception as err:
    logger.error("Gemini failed: %s", err)
    raise err
