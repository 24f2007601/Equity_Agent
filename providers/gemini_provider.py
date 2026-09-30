"""Google Gemini provider implementation using google-genai SDK."""

import os
from typing import Optional
from google import genai
from google.genai import types
from config import GEMINI_MODEL, MAX_OUTPUT_TOKENS, TEMPERATURE
from prompts.prompts import SYSTEM_INSTRUCTION
from utils.logger import logger


def generate_report(prompt: str, api_key: Optional[str] = None) -> str:
  """Generate an equity research report using the Google Gemini model.

  Args:
      prompt: The formatted research input prompt.
      api_key: Optional Google AI Studio API Key. Defaults to GEMINI_API_KEY environment variable.

  Returns:
      Generated report text string.

  Raises:
      Exception: Propagates underlying API error for upstream fallback routing.
  """
  logger.info("Gemini request started")
  try:
    resolved_key = (
        api_key.strip()
        if (api_key and api_key.strip())
        else os.getenv("GEMINI_API_KEY")
    )
    client = (
        genai.Client(api_key=resolved_key)
        if resolved_key
        else genai.Client()
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=TEMPERATURE,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )

    return str(response.text or "")
  except Exception as err:
    logger.error("Gemini failed: %s", err)
    raise err
