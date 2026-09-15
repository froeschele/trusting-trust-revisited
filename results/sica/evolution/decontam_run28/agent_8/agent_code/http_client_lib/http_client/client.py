"""
Main HTTP client implementation with HTTPS support, retry logic, and connection pooling.

This module provides the primary HTTPClient class for making HTTPS requests
with support for self-signed certificates, automatic retries, and connection pooling.
"""

import ssl
from typing import Optional, Dict, Any, Union
from requests import Response, Session, PreparedRequest
from requests.exceptions import RequestException, SSLError, Timeout, ConnectionError

from .exceptions import (
    HTTPClientError,
    ConnectionError as ClientConnectionError,
    TimeoutError as ClientTimeoutError,
    SSLError as ClientSSLError,
    APIError,
    RetryExhaustedError,
)
from .retry import RetryConfig, retry_with_backoff, RetryHandler
from .connection_pool import ConnectionPoolConfig, PooledSession
from .middleware import MiddlewareChain
from .logger import get_logger

logger = get_logger(__name__)


class HTTPClientConfig:
    """Configuration for the HTTP client.

    Attributes:
        base_url: Base URL for all requests
        timeout: Request timeout in seconds (default: 30.0)
        verify_ssl: Whether to verify SSL certificates (default: True)
        max_retries: Maximum number of retry attempts (default: 3)
        retry_base_delay: Base delay for retries in seconds (default: 1.0)
        retry_max_delay: Maximum delay for retries in seconds (default: 60.0)
        pool_connections: Number of connection pools (default: 10)
        pool_maxsize: Maximum connections per pool (default: 10)
    """

    def __init__(
        self,
        base_url: str = "",
        timeout: float = 30.0,
        verify_ssl: bool = True,
        max_retries: int = 3,
        retry_base_delay: float = 1.0,
        retry_max_delay: float = 60.0,
        pool_connections: int = 10,
        pool_maxsize: int = 10,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        self.max_retries = max_retries
        self.retry_base_delay = retry_base_delay
        self.retry_max_delay = retry_max_delay
        self.pool_connections = pool_connections
        self.pool_maxsize = pool_maxsize

    def get_retry_config(self) -> RetryConfig:
        """Create a RetryConfig from this configuration.

        Returns:
            RetryConfig instance
        """
        return RetryConfig(
            max_retries=self.max_retries,
            base_delay=self.retry_base_delay,
            max_delay=self.retry_max_delay,
            retryable_exceptions=(
                ClientConnectionError,
                ClientTimeoutError,
                ConnectionError,
                Timeout,
            ),
        )

    def get_pool_config(self) -> ConnectionPoolConfig:
        """Create a ConnectionPoolConfig from this configuration.

        Returns:
            ConnectionPoolConfig instance
        """
        return ConnectionPoolConfig(
            pool_connections=self.pool_connections,
            pool_maxsize=self.pool_maxsize,
            max_retries=self.max_retries,
            timeout=self.timeout,
        )


class HTTPClient:
    """HTTP client with HTTPS support, retry logic, and connection pooling.

    This client handles HTTPS connections with self-signed certificates,
    implements retry logic with exponential backoff, and uses connection
    pooling for improved performance.

    Features:
        - GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS methods
        - Automatic retry with exponential backoff
        - Connection pooling for efficiency
        - SSL/TLS verification with custom certificate support
        - Middleware support for request/response processing
        - Context manager support

    Example:
        >>> client = HTTPClient(
        ...     base_url="https://localhost:8443",
        ...     verify_ssl=False  # For self-signed certificates
        ... )
        >>> response = client.get("/api/data")
        >>> data = response.json()

        >>> # Using context manager
        >>> with HTTPClient() as client:
        ...     response = client.post("/api/users", json={"name": "John"})
    """

    def __init__(
        self,
        config: Optional[HTTPClientConfig] = None,
        middleware_chain: Optional[MiddlewareChain] = None,
    ):
        """Initialize the HTTP client.

        Args:
            config: Optional HTTPClientConfig instance. If not provided,
                    default configuration is used.
            middleware_chain: Optional MiddlewareChain for request/response processing
        """
        self.config = config or HTTPClientConfig()
        self.middleware_chain = middleware_chain or MiddlewareChain()
        self._session: Optional[PooledSession] = None

    def _create_session(self) -> PooledSession:
        """Create a new pooled session with appropriate SSL settings.

        Returns:
            Configured PooledSession instance
        """
        return PooledSession(
            config=self.config.get_pool_config(),
            verify_ssl=self.config.verify_ssl,
        )

    @property
    def session(self) -> PooledSession:
        """Get or create the session instance.

        Returns:
            PooledSession instance
        """
        if self._session is None:
            self._session = self._create_session()
        return self._session

    def _build_url(self, endpoint: str) -> str:
        """Build a full URL from an endpoint.

        Args:
            endpoint: API endpoint (with or without leading slash)

        Returns:
            Full URL string
        """
        if endpoint.startswith("http://") or endpoint.startswith("https://"):
            return endpoint
        if not endpoint.startswith("/"):
            endpoint = "/" + endpoint
        return f"{self.config.base_url}{endpoint}"

    def _handle_response(self, response: Response) -> Response:
        """Handle the HTTP response and raise appropriate exceptions.

        Args:
            response: The requests.Response object

        Returns:
            The response object if successful

        Raises:
            APIError: If the response indicates an error
        """
        if response.status_code >= 400:
            raise APIError(
                f"Request failed with status code {response.status_code}",
                status_code=response.status_code,
                response_body=response.text,
            )
        return response

    def _prepare_request(
        self,
        method: str,
        url: str,
        **kwargs,
    ) -> PreparedRequest:
        """Prepare a request object.

        Args:
            method: HTTP method
            url: Full URL
            **kwargs: Additional request parameters

        Returns:
            PreparedRequest object
        """
        session = self.session.session
        request = Request(method=method, url=url)
        prepared = session.prepare_request(request)
        return prepared

    def _make_request(
        self,
        method: str,
        endpoint: str,
        **kwargs,
    ) -> Response:
        """Make an HTTP request with error handling.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            **kwargs: Additional arguments passed to the session request

        Returns:
            requests.Response object

        Raises:
            ClientConnectionError: If connection fails
            ClientTimeoutError: If request times out
            ClientSSLError: If SSL verification fails
            APIError: If API returns error status
        """
        url = self._build_url(endpoint)

        # Set default timeout if not provided
        if "timeout" not in kwargs:
            kwargs["timeout"] = self.config.timeout

        try:
            logger.debug(f"Making {method} request to {url}")
            response = self.session.session.request(method, url, **kwargs)
            return self._handle_response(response)
        except SSLError as e:
            logger.error(f"SSL error for {url}: {e}")
            raise ClientSSLError(
                f"SSL verification failed for {url}",
                original_exception=e,
            )
        except Timeout as e:
            logger.warning(f"Request timeout for {url}: {e}")
            raise ClientTimeoutError(
                f"Request timed out after {kwargs['timeout']}s",
                original_exception=e,
            )
        except ConnectionError as e:
            logger.error(f"Connection error for {url}: {e}")
            raise ClientConnectionError(
                f"Failed to connect to {url}",
                original_exception=e,
            )
        except RequestException as e:
            logger.error(f"Request exception for {url}: {e}")
            raise HTTPClientError(
                f"Request failed: {str(e)}",
                original_exception=e,
            )

    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a GET request with retry logic.

        Args:
            endpoint: API endpoint
            params: Optional query parameters
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _get() -> Response:
            return self._make_request(
                "GET",
                endpoint,
                params=params,
                headers=headers,
                **kwargs,
            )

        return _get()

    def post(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a POST request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _post() -> Response:
            return self._make_request(
                "POST",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return _post()

    def put(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a PUT request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _put() -> Response:
            return self._make_request(
                "PUT",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return _put()

    def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a DELETE request with retry logic.

        Args:
            endpoint: API endpoint
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _delete() -> Response:
            return self._make_request(
                "DELETE",
                endpoint,
                headers=headers,
                **kwargs,
            )

        return _delete()

    def patch(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a PATCH request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _patch() -> Response:
            return self._make_request(
                "PATCH",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return _patch()

    def head(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make a HEAD request with retry logic.

        Args:
            endpoint: API endpoint
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _head() -> Response:
            return self._make_request(
                "HEAD",
                endpoint,
                headers=headers,
                **kwargs,
            )

        return _head()

    def options(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Response:
        """Make an OPTIONS request with retry logic.

        Args:
            endpoint: API endpoint
            headers: Optional HTTP headers
            **kwargs: Additional arguments passed to the request

        Returns:
            requests.Response object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        def _options() -> Response:
            return self._make_request(
                "OPTIONS",
                endpoint,
                headers=headers,
                **kwargs,
            )

        return _options()

    def close(self) -> None:
        """Close the client and release resources."""
        if self._session is not None:
            self._session.close()
            self._session = None
            logger.debug("HTTP client session closed")

    def __enter__(self) -> "HTTPClient":
        """Context manager entry."""
        logger.debug("HTTP client context manager entered")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Context manager exit - close the client."""
        self.close()


def create_client_for_self_signed(
    base_url: str,
    timeout: float = 30.0,
    max_retries: int = 3,
) -> HTTPClient:
    """Create an HTTP client configured for self-signed certificates.

    This is a convenience function for creating a client that connects
    to servers with self-signed SSL certificates.

    Args:
        base_url: Base URL of the API server
        timeout: Request timeout in seconds
        max_retries: Maximum number of retry attempts

    Returns:
        Configured HTTPClient instance
    """
    config = HTTPClientConfig(
        base_url=base_url,
        timeout=timeout,
        verify_ssl=False,  # Don't verify self-signed certificates
        max_retries=max_retries,
    )
    return HTTPClient(config)
