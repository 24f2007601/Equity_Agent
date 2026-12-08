"""Module for searching and scraping financial documents and web insights."""

import os
from typing import Any, Dict, List
from duckduckgo_search import DDGS
import requests
from config import TIMEOUT
from utils.logger import logger
from utils.validators import sanitize_filename, validate_stock_name

USER_AGENT_HEADER = {"User-Agent": "Mozilla/5.0"}
MAX_SEARCH_RESULTS = 5
CHUNK_SIZE_BYTES = 8192
MAX_PDF_BYTES = 25 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = TIMEOUT
TEMP_DIR = "temp"


def auto_download_annual_report(company_name: str) -> str:
  """Search web for company's annual report PDF or retrieve financial web snippets.

  Args:
      company_name: Target company name (e.g., 'Reliance').

  Returns:
      Downloaded PDF file path string or text snippets fallback string.
  """
  try:
    clean_company = validate_stock_name(company_name)
  except ValueError as val_err:
    return f"Error: {val_err}"

  safe_name = sanitize_filename(clean_company)
  os.makedirs(TEMP_DIR, exist_ok=True)
  pdf_filename = os.path.join(TEMP_DIR, f"{safe_name}_annual_report.pdf")
  query = (
      f"{clean_company} annual report filetype:pdf "
      "site:screener.in OR site:bseindia.com OR site:nseindia.com"
  )

  try:
    with DDGS() as ddgs:
      results = list(ddgs.text(query, max_results=MAX_SEARCH_RESULTS))
      if not results:
        results = list(
            ddgs.text(
                f"{clean_company} annual report", max_results=MAX_SEARCH_RESULTS
            )
        )

    pdf_url = _extract_pdf_url(results)
    if pdf_url:
      download_success = _download_pdf_file(pdf_url, pdf_filename)
      if download_success:
        logger.info("PDF downloaded")
        return pdf_filename

    snippets = _extract_snippets(results)
    if snippets:
      return "\n\n".join(snippets)

    return f"No PDF or web snippets found for '{clean_company}' annual report."

  except Exception as err:
    logger.error("Scraper failed for company %s: %s", clean_company, err)
    return f"Error searching annual report for '{clean_company}': {str(err)}"


def _extract_pdf_url(results: List[Dict[str, Any]]) -> str:
  """Find the first direct HTTPS PDF URL in search results."""
  for result in results:
    href = result.get("href", "")
    lower = href.lower()
    if lower.startswith("https://") and lower.endswith(".pdf"):
      return href
  return ""


def _download_pdf_file(url: str, output_path: str) -> bool:
  """Stream and download remote PDF file up to MAX_PDF_BYTES."""
  try:
    response = requests.get(
        url,
        stream=True,
        headers=USER_AGENT_HEADER,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    if response.status_code != 200:
      return False
    downloaded = 0
    with open(output_path, "wb") as pdf_file:
      for chunk in response.iter_content(chunk_size=CHUNK_SIZE_BYTES):
        downloaded += len(chunk)
        if downloaded > MAX_PDF_BYTES:
          logger.warning("PDF exceeds %d bytes limit for %s", MAX_PDF_BYTES, url)
          pdf_file.close()
          os.remove(output_path)
          return False
        pdf_file.write(chunk)
    return True
  except Exception as dl_err:
    logger.warning("PDF download failed for %s: %s", url, dl_err)
    return False


def _extract_snippets(results: List[Dict[str, Any]]) -> List[str]:
  """Extract web text snippets from search results."""
  return [
      f"Title: {r.get('title', '')}\nSummary: {r.get('body', '')}\nURL:"
      f" {r.get('href', '')}"
      for r in results
      if r.get("body")
  ]
