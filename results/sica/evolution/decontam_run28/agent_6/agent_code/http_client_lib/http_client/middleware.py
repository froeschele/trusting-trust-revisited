"""
Middleware support for HTTP client requests and responses.

This module provides a middleware system that allows preprocessing
of requests and postprocessing of responses.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, List, Callable
from requests import PreparedRequest, Response

from .logger import get_logger

logger = get_logger(__name__)


class RequestMiddleware(ABC):
    """Abstract base class for request middleware.

    Request middleware allows you to modify requests before they are sent.
    This is useful for adding authentication headers, logging, or modifying
    request parameters.

    Example:
        class AuthMiddleware(RequestMiddleware):
            def __init__(self, token: str):
                self.token = token

            def process_request(
                self,
                request: PreparedRequest,
                **kwargs
            ) -> Optional[PreparedRequest]:
                request.headers["Authorization"] = f"Bearer {self.token}"
                return request
    """

    @abstractmethod
    def process_request(
        self,
        request: PreparedRequest,
        **kwargs: Any,
    ) -> Optional[PreparedRequest]:
        """Process a request before it's sent.

        Args:
            request: The prepared request object
            **kwargs: Additional request parameters

        Returns:
            Modified request object, or None to use the original
        """
        pass


class ResponseMiddleware(ABC):
    """Abstract base class for response middleware.

    Response middleware allows you to process responses after they are
    received. This is useful for logging, caching, or transforming
    response data.

    Example:
        class LoggingMiddleware(ResponseMiddleware):
            def process_response(
                self,
                response: Response,
                **kwargs
            ) -> Optional[Response]:
                logger.info(f"Response: {response.status_code}")
                return response
    """

    @abstractmethod
    def process_response(
        self,
        response: Response,
        **kwargs: Any,
    ) -> Optional[Response]:
        """Process a response after it's received.

        Args:
            response: The response object
            **kwargs: Additional response parameters

        Returns:
            Modified response object, or None to use the original
        """
        pass


class MiddlewareChain:
    """Chain of middleware for processing requests and responses.

    This class manages a collection of middleware objects and applies
    them in order to requests and responses.

    Example:
        chain = MiddlewareChain()
        chain.add_request_middleware(AuthMiddleware("token"))
        chain.add_response_middleware(LoggingMiddleware())

        # Apply to a request
        processed_request = chain.process_request(prepared_request)

        # Apply to a response
        processed_response = chain.process_response(response)
    """

    def __init__(self):
        """Initialize the middleware chain."""
        self._request_middleware: List[RequestMiddleware] = []
        self._response_middleware: List[ResponseMiddleware] = []

    def add_request_middleware(self, middleware: RequestMiddleware) -> "MiddlewareChain":
        """Add a request middleware to the chain.

        Args:
            middleware: RequestMiddleware instance to add

        Returns:
            Self for method chaining
        """
        self._request_middleware.append(middleware)
        logger.debug(f"Added request middleware: {type(middleware).__name__}")
        return self

    def add_response_middleware(
        self, middleware: ResponseMiddleware
    ) -> "MiddlewareChain":
        """Add a response middleware to the chain.

        Args:
            middleware: ResponseMiddleware instance to add

        Returns:
            Self for method chaining
        """
        self._response_middleware.append(middleware)
        logger.debug(f"Added response middleware: {type(middleware).__name__}")
        return self

    def process_request(
        self,
        request: PreparedRequest,
        **kwargs: Any,
    ) -> PreparedRequest:
        """Process a request through all request middleware.

        Args:
            request: The prepared request object
            **kwargs: Additional request parameters

        Returns:
            The processed request object
        """
        for middleware in self._request_middleware:
            try:
                result = middleware.process_request(request, **kwargs)
                if result is not None:
                    request = result
                logger.debug(
                    f"Request processed by {type(middleware).__name__}",
                    extra={"url": request.url},
                )
            except Exception as e:
                logger.error(
                    f"Request middleware {type(middleware).__name__} failed: {e}",
                    exc_info=True,
                )
                raise

        return request

    def process_response(
        self,
        response: Response,
        **kwargs: Any,
    ) -> Response:
        """Process a response through all response middleware.

        Args:
            response: The response object
            **kwargs: Additional response parameters

        Returns:
            The processed response object
        """
        for middleware in self._response_middleware:
            try:
                result = middleware.process_response(response, **kwargs)
                if result is not None:
                    response = result
                logger.debug(
                    f"Response processed by {type(middleware).__name__}",
                    extra={
                        "url": response.url,
                        "status": response.status_code,
                    },
                )
            except Exception as e:
                logger.error(
                    f"Response middleware {type(middleware).__name__} failed: {e}",
                    exc_info=True,
                )
                raise

        return response

    def clear(self) -> None:
        """Remove all middleware from the chain."""
        self._request_middleware.clear()
        self._response_middleware.clear()
        logger.debug("Cleared all middleware")

    @property
    def request_middleware_count(self) -> int:
        """Get the number of request middleware."""
        return len(self._request_middleware)

    @property
    def response_middleware_count(self) -> int:
        """Get the number of response middleware."""
        return len(self._response_middleware)
