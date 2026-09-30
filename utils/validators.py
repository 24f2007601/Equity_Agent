"""Input validation and sanitization utility module."""

import re
from typing import Final

MAX_STOCK_NAME_LENGTH: Final[int] = 50
MIN_STOCK_NAME_LENGTH: Final[int] = 1
STOCK_NAME_PATTERN: Final[re.Pattern] = re.compile(r"^[a-zA-Z0-9\s.\-&]+$")
UNSAFE_FILENAME_CHARS_PATTERN: Final[re.Pattern] = re.compile(r"[^a-zA-Z0-9_\-]")


def validate_stock_name(stock_name: str) -> str:
  """Validate and sanitize stock name input to prevent injections and invalid queries.

  Args:
      stock_name: The raw stock name entered by user.

  Returns:
      Cleaned and validated stock name string.

  Raises:
      ValueError: If stock name is empty, too long, or contains disallowed characters.
  """
  if not stock_name or not isinstance(stock_name, str):
    raise ValueError("Stock name must be a non-empty string.")

  cleaned = stock_name.strip()
  name_length = len(cleaned)

  if name_length < MIN_STOCK_NAME_LENGTH:
    raise ValueError("Stock name cannot be empty or whitespace only.")

  if name_length > MAX_STOCK_NAME_LENGTH:
    raise ValueError(
        f"Stock name exceeds maximum allowed length of {MAX_STOCK_NAME_LENGTH} characters."
    )

  if not STOCK_NAME_PATTERN.match(cleaned):
    raise ValueError(
        "Stock name contains invalid characters. Only alphanumeric characters, "
        "spaces, dots, hyphens, and ampersands are permitted."
    )

  return cleaned


def sanitize_filename(raw_name: str) -> str:
  """Sanitize an input string to create a safe local filesystem filename.

  Args:
      raw_name: Raw input string.

  Returns:
      Safe filename string containing only alphanumeric, underscore, or hyphen characters.
  """
  if not raw_name or not isinstance(raw_name, str):
    return "unnamed_document"

  cleaned = raw_name.strip()
  sanitized = UNSAFE_FILENAME_CHARS_PATTERN.sub("_", cleaned)
  # Collapse multiple consecutive underscores into single underscore
  sanitized = re.sub(r"_+", "_", sanitized).strip("_")

  return sanitized or "unnamed_document"
