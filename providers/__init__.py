"""Providers package initialization exporting routing and individual model generation functions."""

from .gemini_provider import generate_report as generate_gemini_report
from .llm_router import generate_report as route_report_generation
from .ollama_provider import generate_report as generate_ollama_report

__all__ = [
    "route_report_generation",
    "generate_gemini_report",
    "generate_ollama_report",
]
