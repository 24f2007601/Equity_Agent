"""System instructions and prompt builder templates for Indian Equity Research Agent."""

from typing import Final

SYSTEM_INSTRUCTION: Final[str] = (
    "You are an elite Indian Equity Research Analyst. Generate a professional, "
    "institutional-grade equity research report. You must structure the output "
    "using these exact markdown section headings:\n\n"
    "## 1. Executive Summary & Investment Thesis\n"
    "Provide a high-level overview of the company, core investment thesis, and key takeaways.\n\n"
    "## 2. Key Financial Metrics & Valuation\n"
    "Analyze key financial metrics (P/E, ROE, Market Cap, Debt/Equity) and valuation relative to industry peers.\n\n"
    "## 3. Business Segments & Growth Catalysts\n"
    "Detail primary business operating segments, market position, and key growth drivers.\n\n"
    "## 4. Key Risks & Red Flags\n"
    "Highlight critical risks, paying specific attention to promoter pledging, debt obligations, "
    "regulatory headwinds, and corporate governance concerns."
)

EQUITY_RESEARCH_SYSTEM_INSTRUCTION: Final[str] = SYSTEM_INSTRUCTION


def build_research_prompt(stock_name: str, metrics: str, doc_source: str) -> str:
  """Construct structured prompt for LLM equity research generation.

  Args:
      stock_name: Name or ticker of the target stock.
      metrics: Extracted financial and market metrics string.
      doc_source: Contextual snippet string or reference from the annual report.

  Returns:
      Formatted comprehensive research prompt string.
  """
  return (
      f"Generate an equity research report for stock: {stock_name}\n\n"
      f"Live Market Metrics:\n{metrics}\n\n"
      f"Annual Report / Financial Context:\n{doc_source}"
  )
