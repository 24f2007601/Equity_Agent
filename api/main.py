"""HTTP API exposing the equity research pipeline to the Next.js frontend.

Run from the project root so `services`, `providers`, `prompts`, `utils` and
`config` resolve on sys.path:

    uvicorn api.main:app --reload --port 8000
"""

from collections import defaultdict, deque
import sys
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
  sys.path.insert(0, str(ROOT))

from config import (  # noqa: E402
    FALLBACK_PROVIDER,
    GEMINI_MODEL,
    OLLAMA_MODEL,
    PRIMARY_PROVIDER,
)
from prompts.prompts import build_research_prompt  # noqa: E402
from providers.llm_router import generate_report as route_report_generation  # noqa: E402
from services.data_fetcher import fetch_financial_metrics  # noqa: E402
from services.scraper import auto_download_annual_report  # noqa: E402
from services.research_service import _cleanup_temporary_document  # noqa: E402
from utils.logger import logger  # noqa: E402
from utils.validators import validate_stock_name  # noqa: E402

RATE_LIMIT_REQUESTS = 5
RATE_LIMIT_WINDOW_SECONDS = 60.0
_request_log: dict[str, deque[float]] = defaultdict(deque)

app = FastAPI(title="Equity Research API", version="1.0.0")


def _check_rate_limit(client_ip: str) -> None:
  """Enforce a sliding-window per-IP rate limit on expensive endpoints."""
  now = time.monotonic()
  timestamps = _request_log[client_ip]
  while timestamps and now - timestamps[0] > RATE_LIMIT_WINDOW_SECONDS:
    timestamps.popleft()
  if len(timestamps) >= RATE_LIMIT_REQUESTS:
    raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again shortly.")
  timestamps.append(now)


class ReportRequest(BaseModel):
  stock: str = Field(min_length=1, max_length=50)
  api_key: str | None = None


class MetaResponse(BaseModel):
  primary_provider: str
  fallback_provider: str
  gemini_model: str
  ollama_model: str


@app.get("/health")
async def health() -> dict:
  return {"status": "ok"}


@app.get("/meta", response_model=MetaResponse)
async def meta() -> MetaResponse:
  return MetaResponse(
      primary_provider=PRIMARY_PROVIDER,
      fallback_provider=FALLBACK_PROVIDER,
      gemini_model=GEMINI_MODEL,
      ollama_model=OLLAMA_MODEL,
  )


def _chunk_text(text: str, size: int = 48):
  for i in range(0, len(text), size):
    yield text[i : i + size]


@app.post("/report")
async def report(req: ReportRequest, request: Request) -> StreamingResponse:
  """Stream the generated report as SSE frames (data:, event: error, [DONE])."""
  _check_rate_limit(request.client.host if request.client else "unknown")
  try:
    stock_name = validate_stock_name(req.stock)
  except ValueError as err:
    raise HTTPException(status_code=400, detail=str(err)) from err
  api_key = (req.api_key or "").strip() or None
  doc_source = None

  def stream():
    nonlocal doc_source
    try:
      metrics = fetch_financial_metrics(stock_name)
      doc_source = auto_download_annual_report(stock_name)
      prompt = build_research_prompt(stock_name, metrics, doc_source)
      # Providers are blocking; the first token arrives with the full response.
      report_markdown = route_report_generation(prompt, api_key=api_key)
      for chunk in _chunk_text(report_markdown):
        yield f"data: {chunk.replace(chr(10), '\\n')}\n\n"
      yield "event: done\ndata: [DONE]\n\n"
    except Exception as err:
      logger.exception("Report generation failed for %s: %s", stock_name, err)
      yield "event: error\ndata: Report generation failed. Please try again.\n\n"
    finally:
      _cleanup_temporary_document(doc_source)

  return StreamingResponse(stream(), media_type="text/event-stream")
