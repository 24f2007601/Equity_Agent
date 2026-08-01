"""Streamlit Web Application for Indian Equity Research Agent."""

import os
import streamlit as st
from llm_router import generate_report
from services.data_fetcher import fetch_financial_metrics
from services.scraper import auto_download_annual_report
from utils.logger import logger


def run_app() -> None:
  """Render the Streamlit user interface and run research pipeline."""
  st.set_page_config(
      page_title="Indian Equity Research Agent", page_icon="📈", layout="wide"
  )

  st.title("🇮🇳 AI-Powered Indian Equity Research Agent")
  st.markdown(
      "Enter an Indian stock name (NSE/BSE). The agent will fetch live market"
      " data, find the latest Annual Report, and generate an institutional"
      " research report using **Gemini 1.5 Flash**."
  )

  st.sidebar.header("Configuration")
  api_key_input = st.sidebar.text_input(
      "Google AI Studio API Key (Optional)",
      type="password",
      help="Optional. Leave empty to use local Ollama (qwen2.5:3b) fallback.",
  )


  stock_input = st.text_input(
      "Enter Stock Name:",
      placeholder="e.g., Reliance, Tata Motors, Zomato, ITC",
  )

  if st.button("Generate Research Report", type="primary"):
    _process_report_generation(api_key_input, stock_input)


def _process_report_generation(api_key: str, stock_name: str) -> None:
  """Validate inputs, run research pipeline, and display report."""
  if not stock_name or not stock_name.strip():
    st.error("Please enter a stock name.")
    return

  if api_key and api_key.strip():
    os.environ["GEMINI_API_KEY"] = api_key.strip()



  doc_source = None
  try:
    with st.spinner(
        f"🔄 Fetching data and generating report for {stock_name}..."
    ):
      st.info(f"📊 Step 1: Fetching live market metrics for {stock_name}...")
      metrics = fetch_financial_metrics(stock_name)

      st.info(
          "🔍 Step 2: Searching & downloading Annual Report PDF / web"
          " insights..."
      )
      doc_source = auto_download_annual_report(stock_name)

      st.info("🤖 Step 3: Generating research report via LLM Router...")
      prompt = (
          f"Generate an equity research report for stock: {stock_name}\n\n"
          f"Live Market Metrics:\n{metrics}\n\n"
          f"Annual Report / Financial Context:\n{doc_source}"
      )
      report_text = generate_report(prompt)

    st.success("✅ Report Generated Successfully!")
    st.markdown("---")
    st.markdown(report_text)

  except Exception as err:
    logger.error("Pipeline execution error for stock %s: %s", stock_name, err)
    st.error(f"Pipeline Execution Error: {err}")
  finally:
    if doc_source and doc_source.endswith(".pdf") and os.path.exists(doc_source):
      try:
        os.remove(doc_source)
        logger.info("PDF deleted")
      except Exception as cleanup_err:
        logger.error("Failed to delete PDF %s: %s", doc_source, cleanup_err)


if __name__ == "__main__":
  run_app()
