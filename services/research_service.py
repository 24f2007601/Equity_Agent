"""Research pipeline orchestrator coordinating data fetching, document scraping, and LLM report synthesis."""

import os
from typing import Optional
from prompts.prompts import build_research_prompt
from providers.llm_router import generate_report as route_report_generation
from services.data_fetcher import fetch_financial_metrics
from services.scraper import auto_download_annual_report
from utils.logger import logger
from utils.validators import validate_stock_name


def execute_research_pipeline(
    stock_input: str, api_key: Optional[str] = None
) -> str:
  """Execute end-to-end Indian equity research workflow.

  Args:
      stock_input: Stock name or ticker string from user input.
      api_key: Optional Google AI Studio API Key.

  Returns:
      Generated institutional markdown equity research report.

  Raises:
      ValueError: When input validation fails.
      RuntimeError: When research report generation fails across all providers.
  """
  stock_name = validate_stock_name(stock_input)
  doc_source = None

  try:
    logger.info("Starting research pipeline for stock: %s", stock_name)
    metrics = fetch_financial_metrics(stock_name)
    doc_source = auto_download_annual_report(stock_name)

    prompt = build_research_prompt(stock_name, metrics, doc_source)
    report_markdown = route_report_generation(prompt, api_key=api_key)

    logger.info("Research pipeline completed successfully for stock: %s", stock_name)
    return report_markdown

  finally:
    _cleanup_temporary_document(doc_source)


def _cleanup_temporary_document(filepath: Optional[str]) -> None:
  """Safely delete downloaded temporary PDF file if present on disk."""
  if filepath and filepath.endswith(".pdf") and os.path.exists(filepath):
    try:
      os.remove(filepath)
      logger.info("Deleted temporary PDF document: %s", filepath)
    except Exception as cleanup_err:
      logger.warning(
          "Failed to remove temporary document %s: %s", filepath, cleanup_err
      )
