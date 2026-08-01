"""Services package initialization."""

from .data_fetcher import fetch_financial_metrics
from .scraper import auto_download_annual_report

__all__ = [
    "fetch_financial_metrics",
    "auto_download_annual_report",
]
