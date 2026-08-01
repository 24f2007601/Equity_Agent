"""Providers package initialization."""

from .gemini_provider import generate_report as generate_gemini_report
from .ollama_provider import generate_report as generate_ollama_report

__all__ = [
    "generate_gemini_report",
    "generate_ollama_report",
]
