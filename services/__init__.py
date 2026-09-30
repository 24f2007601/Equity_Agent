"""Services package initialization exporting data fetcher, scraper, and research orchestrator."""

from .data_fetcher import fetch_financial_metrics
from .research_service import execute_research_pipeline
from .scraper import auto_download_annual_report

__all__ = [
    "execute_research_pipeline",
    "fetch_financial_metrics",
    "auto_download_annual_report",
]
