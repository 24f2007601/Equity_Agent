"""Module for interacting with Google Gemini API using google-genai package."""

import logging
import os
from typing import Any, List, Tuple
from google import genai
from google.genai import types
from prompts.prompts import SYSTEM_INSTRUCTION

logger = logging.getLogger(__name__)

GEMINI_MODEL_NAME = "gemini-1.5-flash"
DEFAULT_TEMPERATURE = 0.2


def generate_report(
    api_key: str, metrics: str, doc_source: str
) -> Tuple[str, str]:
  """Generate an equity research report using the official google-genai SDK.

  Args:
      api_key: Google AI Studio API Key.
      metrics: Formatted financial metrics string.
      doc_source: PDF file path string or scraped text content string.

  Returns:
      A tuple of (generated_report_text, status_message).
  """
  client = genai.Client(api_key=api_key)
  contents: List[Any] = [f"Live Financial Market Metrics:\n{metrics}"]
  uploaded_file = None
  is_pdf_file = bool(
      doc_source and doc_source.endswith(".pdf") and os.path.exists(doc_source)
  )

  try:
    if is_pdf_file:
      uploaded_file = client.files.upload(file=doc_source)
      contents.append(uploaded_file)
      contents.append(
          "Above is the attached Annual Report PDF document. Use it to extract"
          " qualitative insights."
      )
    else:
      contents.append(f"Scraped Financial Data & Web Insights:\n{doc_source}")

    response = client.models.generate_content(
        model=GEMINI_MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=DEFAULT_TEMPERATURE,
        ),
    )

    report_text = response.text or "No report text returned by Gemini API."
    status_msg = "Success"
    return report_text, status_msg

  except Exception as err:
    logger.error("Error generating report with Gemini API: %s", err)
    return f"Error generating report: {str(err)}", "Failed"

  finally:
    if uploaded_file:
      try:
        client.files.delete(name=uploaded_file.name)
        logger.info(
            "Deleted remote uploaded file %s from Gemini server.",
            uploaded_file.name,
        )
      except Exception as cleanup_err:
        logger.warning(
            "Failed to delete remote file %s: %s",
            uploaded_file.name,
            cleanup_err,
        )

    if is_pdf_file and os.path.exists(doc_source):
      try:
        os.remove(doc_source)
        logger.info("Deleted local PDF file %s.", doc_source)
      except Exception as cleanup_err:
        logger.warning("Failed to remove local PDF %s: %s", doc_source, cleanup_err)


def generate_equity_report(
    api_key: str, stock_name: str, metrics: str, doc_source: str
) -> str:
  """Backwards compatible helper function."""
  report_text, _ = generate_report(api_key, metrics, doc_source)
  return report_text
