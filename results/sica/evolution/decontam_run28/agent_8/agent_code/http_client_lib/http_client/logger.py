"""
Logging configuration for the HTTP client library.

This module provides centralized logging setup and logger retrieval
for consistent logging across the library.
"""

import logging
import sys
from typing import Optional

# Default logger name
DEFAULT_LOGGER_NAME = "http_client"

# Module-level logger instance
_logger: Optional[logging.Logger] = None


def get_logger(name: str = DEFAULT_LOGGER_NAME) -> logging.Logger:
    """Get a logger instance with the specified name.

    This function returns a logger instance that's properly configured
    for the HTTP client library. If no logger exists, it creates one
    with default settings.

    Args:
        name: Logger name (default: "http_client")

    Returns:
        Configured logger instance

    Example:
        >>> logger = get_logger()
        >>> logger.info("HTTP request started")

        >>> custom_logger = get_logger("http_client.custom")
        >>> custom_logger.debug("Custom debug message")
    """
    global _logger

    if _logger is None:
        _logger = configure_logging()

    return logging.getLogger(name)


def configure_logging(
    level: int = logging.INFO,
    format_string: Optional[str] = None,
    log_to_file: Optional[str] = None,
    log_to_console: bool = True,
) -> logging.Logger:
    """Configure logging for the HTTP client library.

    This function sets up logging with the specified configuration.
    It can log to console, file, or both.

    Args:
        level: Logging level (default: logging.INFO)
        format_string: Custom log format string. If None, uses default format.
        log_to_file: Path to log file. If None, no file logging.
        log_to_console: Whether to log to console (default: True)

    Returns:
        Configured root logger for the library

    Example:
        >>> # Basic configuration
        >>> configure_logging(level=logging.DEBUG)

        >>> # Log to file and console
        >>> configure_logging(
        ...     level=logging.DEBUG,
        ...     log_to_file="http_client.log"
        ... )

        >>> # Custom format
        >>> configure_logging(
        ...     format_string="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        ... )
    """
    global _logger

    # Default format string
    if format_string is None:
        format_string = (
            "%(asctime)s - %(name)s - %(levelname)s - "
            "%(message)s [%(filename)s:%(lineno)d]"
        )

    # Get or create the root logger
    logger = logging.getLogger(DEFAULT_LOGGER_NAME)
    logger.setLevel(level)

    # Clear existing handlers
    logger.handlers.clear()

    # Create formatter
    formatter = logging.Formatter(format_string)

    # Console handler
    if log_to_console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    # File handler
    if log_to_file:
        file_handler = logging.FileHandler(log_to_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    # Prevent propagation to root logger
    logger.propagate = False

    _logger = logger

    logger.info(
        f"Logging configured: level={logging.getLevelName(level)}, "
        f"console={log_to_console}, file={log_to_file}"
    )

    return logger


class LoggingMiddleware:
    """Built-in logging middleware for requests and responses.

    This middleware logs all HTTP requests and responses with
    detailed information including URLs, headers, and timing.

    Example:
        >>> from http_client import HTTPClient, MiddlewareChain
        >>> from http_client.logger import LoggingMiddleware
        >>>
        >>> middleware = LoggingMiddleware()
        >>> chain = MiddlewareChain()
        >>> chain.add_request_middleware(middleware)
        >>> chain.add_response_middleware(middleware)
        >>>
        >>> client = HTTPClient()
        >>> client.middleware_chain = chain
    """

    def __init__(self, logger: Optional[logging.Logger] = None):
        """Initialize the logging middleware.

        Args:
            logger: Logger instance to use. If None, uses default logger.
        """
        self.logger = logger or get_logger("http_client.middleware")

    def process_request(self, request, **kwargs):
        """Log request details.

        Args:
            request: Prepared request object
            **kwargs: Additional request parameters

        Returns:
            The original request object
        """
        self.logger.info(
            f"HTTP Request: {request.method} {request.url}",
            extra={
                "method": request.method,
                "url": request.url,
                "headers": dict(request.headers),
            },
        )
        return request

    def process_response(self, response, **kwargs):
        """Log response details.

        Args:
            response: Response object
            **kwargs: Additional response parameters

        Returns:
            The original response object
        """
        self.logger.info(
            f"HTTP Response: {response.status_code} {response.reason}",
            extra={
                "url": response.url,
                "status_code": response.status_code,
                "headers": dict(response.headers),
            },
        )
        return response
