"""
Custom exception classes for the HTTP client library.

This module defines a hierarchy of exceptions for handling various error scenarios
that can occur during HTTP operations.
"""

from typing import Optional


class HTTPClientError(Exception):
    """Base exception for all HTTP client errors."""

    def __init__(self, message: str, original_exception: Optional[Exception] = None):
        super().__init__(message)
        self.message = message
        self.original_exception = original_exception

    def __str__(self) -> str:
        if self.original_exception:
            return f"{self.message}: {self.original_exception}"
        return self.message


class ConnectionError(HTTPClientError):
    """Exception raised when a connection cannot be established."""

    pass


class TimeoutError(HTTPClientError):
    """Exception raised when a request times out."""

    pass


class RetryExhaustedError(HTTPClientError):
    """Exception raised when all retry attempts have been exhausted."""

    def __init__(
        self,
        message: str,
        attempts: int,
        original_exception: Optional[Exception] = None,
    ):
        super().__init__(message, original_exception)
        self.attempts = attempts


class SSLError(HTTPClientError):
    """Exception raised when SSL/TLS verification fails."""

    pass


class APIError(HTTPClientError):
    """Exception raised when the API returns an error response."""

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        response_body: Optional[str] = None,
        original_exception: Optional[Exception] = None,
    ):
        super().__init__(message, original_exception)
        self.status_code = status_code
        self.response_body = response_body

    def __str__(self) -> str:
        parts = [self.message]
        if self.status_code:
            parts.append(f"(Status: {self.status_code})")
        if self.response_body:
            parts.append(f"Body: {self.response_body}")
        return " ".join(parts)
