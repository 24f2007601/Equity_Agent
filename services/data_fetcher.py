"""Module for fetching stock market data using yfinance."""

import logging
from typing import Any, Dict
import yfinance as yf

logger = logging.getLogger(__name__)

DEFAULT_NSE_SUFFIX = ".NS"


def fetch_financial_metrics(ticker_name: str) -> str:
  """Fetch core financial metrics for an Indian stock ticker using yfinance.

  Args:
      ticker_name: Indian stock ticker or company name (e.g., 'Reliance').

  Returns:
      A formatted string of financial metrics or an error message.
  """
  if not ticker_name or not ticker_name.strip():
    return "Error: Ticker name cannot be empty."

  ticker_clean = ticker_name.upper().strip().replace(" ", "")
  if not ticker_clean.endswith(DEFAULT_NSE_SUFFIX):
    ticker_clean += DEFAULT_NSE_SUFFIX


  try:
    stock = yf.Ticker(ticker_clean)
    info: Dict[str, Any] = stock.info
    if not info or ("currentPrice" not in info and "regularMarketPrice" not in info):
      return f"Error: No financial data found for ticker '{ticker_clean}'."

    company = info.get("longName", ticker_name)
    price = info.get("currentPrice", info.get("regularMarketPrice", "N/A"))
    market_cap = info.get("marketCap", 0)
    pe_ratio = info.get("trailingPE", "N/A")
    roe = info.get("returnOnEquity", "N/A")
    debt_to_equity = info.get("debtToEquity", "N/A")
    high_52 = info.get("fiftyTwoWeekHigh", "N/A")
    low_52 = info.get("fiftyTwoWeekLow", "N/A")

    return (
        f"- Company: {company}\n"
        f"- Current Price: ₹{price}\n"
        f"- Market Cap: ₹{market_cap:,}\n"
        f"- Trailing P/E: {pe_ratio}\n"
        f"- ROE: {roe}\n"
        f"- Debt/Equity: {debt_to_equity}\n"
        f"- 52-Week High: ₹{high_52}\n"
        f"- 52-Week Low: ₹{low_52}"
    )
  except Exception as err:
    logger.error("Error fetching metrics for %s: %s", ticker_clean, err)
    return f"Error: Failed to fetch market metrics for '{ticker_clean}': {str(err)}"
