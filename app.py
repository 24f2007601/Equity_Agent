"""Streamlit web application interface for Indian Equity Research Agent."""

import streamlit as st
from services.research_service import execute_research_pipeline
from utils.logger import logger


def run_app() -> None:
  """Render the Streamlit user interface and run research pipeline."""
  st.set_page_config(
      page_title="Indian Equity Research Agent", page_icon="📈", layout="wide"
  )

  st.title("🇮🇳 AI-Powered Indian Equity Research Agent")
  st.markdown(
      "Enter an Indian stock name (NSE/BSE). The agent will fetch live market"
      " data, retrieve recent financial reports, and generate an institutional"
      " research report using **Gemini** with local **Ollama** fallback."
  )

  st.sidebar.header("Configuration")
  api_key_input = st.sidebar.text_input(
      "Google AI Studio API Key (Optional)",
      type="password",
      help="Optional. If omitted, uses server environment key or local Ollama fallback.",
  )

  stock_input = st.text_input(
      "Enter Stock Name:",
      placeholder="e.g., Reliance, Tata Motors, Zomato, ITC",
  )

  if st.button("Generate Research Report", type="primary"):
    _handle_report_generation(api_key_input, stock_input)


def _handle_report_generation(api_key_input: str, stock_input: str) -> None:
  """Handle report generation request from user button click."""
  if not stock_input or not stock_input.strip():
    st.error("Input Error: Please enter a valid stock name.")
    return

  api_key = api_key_input.strip() if api_key_input and api_key_input.strip() else None

  try:
    with st.spinner(f"🔄 Conducting institutional equity research for '{stock_input.strip()}'..."):
      report_markdown = execute_research_pipeline(stock_input, api_key=api_key)

    st.success("✅ Report Generated Successfully!")
    st.markdown("---")
    st.markdown(report_markdown)

  except ValueError as val_err:
    st.error(f"Validation Error: {val_err}")
  except Exception as err:
    logger.error("Pipeline execution error for '%s': %s", stock_input, err)
    st.error(f"Pipeline Execution Error: {err}")


if __name__ == "__main__":
  run_app()
