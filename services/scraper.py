"""Module for searching and scraping financial documents and web insights."""

import os
from duckduckgo_search import DDGS
import requests
from config import TIMEOUT
from utils.logger import logger

USER_AGENT_HEADER = {"User-Agent": "Mozilla/5.0"}
MAX_SEARCH_RESULTS = 5
CHUNK_SIZE_BYTES = 8192
REQUEST_TIMEOUT_SECONDS = TIMEOUT
TEMP_DIR = "temp"


def auto_download_annual_report(company_name: str) -> str:
  """Search web for company's annual report PDF or retrieve financial web snippets.

  Args:
      company_name: Target company name (e.g., 'Reliance').

  Returns:
      Downloaded PDF file path string or text snippets fallback string.
  """
  if not company_name or not company_name.strip():
    return "No company name provided for report searching."

  clean_company = company_name.strip()
  os.makedirs(TEMP_DIR, exist_ok=True)
  pdf_filename = os.path.join(TEMP_DIR, f"{clean_company}_annual_report.pdf")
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

    pdf_url = None
    for result in results:
      href = result.get("href", "")
      if href.lower().endswith(".pdf"):
        pdf_url = href
        break

    if pdf_url:
      response = requests.get(
          pdf_url,
          stream=True,
          headers=USER_AGENT_HEADER,
          timeout=REQUEST_TIMEOUT_SECONDS,
      )
      if response.status_code == 200:
        with open(pdf_filename, "wb") as pdf_file:
          for chunk in response.iter_content(chunk_size=CHUNK_SIZE_BYTES):
            pdf_file.write(chunk)
        logger.info("PDF downloaded")
        return pdf_filename

    # Fallback to text snippets if direct PDF is not found or download fails
    snippets = [
        f"Title: {r.get('title', '')}\nSummary: {r.get('body', '')}\nURL:"
        f" {r.get('href', '')}"
        for r in results
        if r.get("body")
    ]
    if snippets:
      return "\n\n".join(snippets)

    return f"No PDF or web snippets found for '{clean_company}' annual report."

  except Exception as err:
    logger.error("Scraper failed for company %s: %s", clean_company, err)
    return f"Error searching annual report for '{clean_company}': {str(err)}"
