"""Prompts package initialization."""

from .prompts import (
    EQUITY_RESEARCH_SYSTEM_INSTRUCTION,
    SYSTEM_INSTRUCTION,
    build_metrics_prompt,
)

__all__ = [
    "SYSTEM_INSTRUCTION",
    "EQUITY_RESEARCH_SYSTEM_INSTRUCTION",
    "build_metrics_prompt",
]
