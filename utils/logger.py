"""Centralized production logging module using Python standard logging."""

import logging
import sys

DEFAULT_LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s - %(message)s"


def setup_logger(name: str = "equity_agent") -> logging.Logger:
  """Configure and return a structured logger instance.

  Args:
      name: Logger name.

  Returns:
      Configured logging.Logger instance.
  """
  logger = logging.getLogger(name)

  if not logger.handlers:
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(DEFAULT_LOG_FORMAT)
    handler.setFormatter(formatter)
    logger.addHandler(handler)

  return logger


logger = setup_logger()
