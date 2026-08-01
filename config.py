"""Configuration module containing centralized constants for Equity Research Agent."""

import os


def _load_env_file(filepath: str) -> None:
  """Helper to load key-value pairs from an env file into os.environ."""
  if not os.path.exists(filepath):
    return
  try:
    with open(filepath, "r", encoding="utf-8") as env_file:
      for line in env_file:
        line_clean = line.strip()
        if not line_clean or line_clean.startswith("#") or "=" not in line_clean:
          continue
        key, value = line_clean.split("=", 1)
        key_clean = key.strip()
        val_clean = value.strip().strip("'\"")
        if key_clean and key_clean not in os.environ:
          os.environ[key_clean] = val_clean
  except Exception:
    pass


# Auto-load .env.local or .env if present
_load_env_file(".env.local")
_load_env_file(".env")

PRIMARY_PROVIDER: str = os.getenv("PRIMARY_PROVIDER", "gemini")
FALLBACK_PROVIDER: str = os.getenv("FALLBACK_PROVIDER", "ollama")
GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.2"))
MAX_OUTPUT_TOKENS: int = int(os.getenv("MAX_OUTPUT_TOKENS", "1500"))
TIMEOUT: int = int(os.getenv("TIMEOUT", "30"))
