"""
Asynchronous HTTP client implementation using aiohttp.

This module provides async support for HTTP operations with the same
features as the synchronous client: retry logic, connection pooling,
and SSL handling.
"""

import ssl
from typing import Optional, Dict, Any
from aiohttp import ClientSession, ClientTimeout, TCPConnector
from aiohttp.client_exceptions import (
    ClientError,
    ClientConnectionError,
    ServerDisconnectedError,
)
import asyncio

from .exceptions import (
    HTTPClientError,
    ConnectionError as ClientConnectionError,
    TimeoutError as ClientTimeoutError,
    SSLError as ClientSSLError,
    APIError,
    RetryExhaustedError,
)
from .retry import RetryConfig, retry_with_backoff
from .logger import get_logger

logger = get_logger(__name__)


class AsyncHTTPClientConfig:
    """Configuration for the async HTTP client.

    Attributes:
        base_url: Base URL for all requests
        timeout: Request timeout in seconds (default: 30.0)
        verify_ssl: Whether to verify SSL certificates (default: True)
        max_retries: Maximum number of retry attempts (default: 3)
        retry_base_delay: Base delay for retries in seconds (default: 1.0)
        retry_max_delay: Maximum delay for retries in seconds (default: 60.0)
        pool_connections: Number of connection pool connections (default: 10)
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
                ServerDisconnectedError,
                ConnectionError,
                asyncio.TimeoutError,
            ),
        )

    def get_timeout(self) -> ClientTimeout:
        """Create an aiohttp ClientTimeout from this configuration.

        Returns:
            ClientTimeout instance
        """
        return ClientTimeout(total=self.timeout)

    def get_connector(self) -> TCPConnector:
        """Create a TCPConnector for connection pooling.

        Returns:
            TCPConnector instance
        """
        return TCPConnector(
            limit=self.pool_maxsize,
            limit_per_host=self.pool_connections,
            ssl=self.verify_ssl,
        )


class AsyncHTTPClient:
    """Asynchronous HTTP client with HTTPS support and retry logic.

    This client provides async HTTP operations with support for:
    - HTTPS connections with SSL verification
    - Automatic retries with exponential backoff
    - Connection pooling
    - Context manager support

    Example:
        >>> async with AsyncHTTPClient(
        ...     base_url="https://api.example.com"
        ... ) as client:
        ...     response = await client.get("/users")
        ...     data = await response.json()
    """

    def __init__(self, config: Optional[AsyncHTTPClientConfig] = None):
        """Initialize the async HTTP client.

        Args:
            config: Optional AsyncHTTPClientConfig instance
        """
        self.config = config or AsyncHTTPClientConfig()
        self._session: Optional[ClientSession] = None

    async def _create_session(self) -> ClientSession:
        """Create a new aiohttp ClientSession.

        Returns:
            Configured ClientSession instance
        """
        connector = self.config.get_connector()
        timeout = self.config.get_timeout()

        return ClientSession(
            connector=connector,
            timeout=timeout,
            raise_for_status=False,  # We handle status codes manually
        )

    async def _get_session(self) -> ClientSession:
        """Get or create the session instance.

        Returns:
            ClientSession instance
        """
        if self._session is None or self._session.closed:
            self._session = await self._create_session()
        return self._session

    def _build_url(self, endpoint: str) -> str:
        """Build a full URL from an endpoint.

        Args:
            endpoint: API endpoint

        Returns:
            Full URL string
        """
        if endpoint.startswith("http://") or endpoint.startswith("https://"):
            return endpoint
        if not endpoint.startswith("/"):
            endpoint = "/" + endpoint
        return f"{self.config.base_url}{endpoint}"

    async def _make_request(
        self,
        method: str,
        endpoint: str,
        **kwargs,
    ) -> Any:
        """Make an HTTP request with error handling.

        Args:
            method: HTTP method
            endpoint: API endpoint
            **kwargs: Additional arguments for the request

        Returns:
            aiohttp.ClientResponse object

        Raises:
            ClientConnectionError: If connection fails
            ClientTimeoutError: If request times out
            ClientSSLError: If SSL verification fails
            APIError: If API returns error status
        """
        url = self._build_url(endpoint)
        session = await self._get_session()

        try:
            response = await session.request(method, url, **kwargs)

            if response.status >= 400:
                body = await response.text()
                raise APIError(
                    f"Request failed with status code {response.status}",
                    status_code=response.status,
                    response_body=body,
                )

            return response

        except ssl.SSLError as e:
            raise ClientSSLError(
                f"SSL verification failed for {url}",
                original_exception=e,
            )
        except asyncio.TimeoutError as e:
            raise ClientTimeoutError(
                f"Request timed out after {self.config.timeout}s",
                original_exception=e,
            )
        except (ClientConnectionError, ServerDisconnectedError) as e:
            raise ClientConnectionError(
                f"Failed to connect to {url}",
                original_exception=e,
            )
        except ClientError as e:
            raise HTTPClientError(
                f"Request failed: {str(e)}",
                original_exception=e,
            )

    async def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Any:
        """Make a GET request with retry logic.

        Args:
            endpoint: API endpoint
            params: Optional query parameters
            headers: Optional HTTP headers
            **kwargs: Additional arguments

        Returns:
            aiohttp.ClientResponse object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        async def _get() -> Any:
            return await self._make_request(
                "GET",
                endpoint,
                params=params,
                headers=headers,
                **kwargs,
            )

        return await _get()

    async def post(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Any:
        """Make a POST request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments

        Returns:
            aiohttp.ClientResponse object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        async def _post() -> Any:
            return await self._make_request(
                "POST",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return await _post()

    async def put(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Any:
        """Make a PUT request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments

        Returns:
            aiohttp.ClientResponse object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        async def _put() -> Any:
            return await self._make_request(
                "PUT",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return await _put()

    async def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Any:
        """Make a DELETE request with retry logic.

        Args:
            endpoint: API endpoint
            headers: Optional HTTP headers
            **kwargs: Additional arguments

        Returns:
            aiohttp.ClientResponse object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        async def _delete() -> Any:
            return await self._make_request(
                "DELETE",
                endpoint,
                headers=headers,
                **kwargs,
            )

        return await _delete()

    async def patch(
        self,
        endpoint: str,
        json: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> Any:
        """Make a PATCH request with retry logic.

        Args:
            endpoint: API endpoint
            json: Optional JSON body
            data: Optional form data
            headers: Optional HTTP headers
            **kwargs: Additional arguments

        Returns:
            aiohttp.ClientResponse object

        Raises:
            RetryExhaustedError: If all retry attempts fail
        """
        retry_config = self.config.get_retry_config()

        @retry_with_backoff(config=retry_config)
        async def _patch() -> Any:
            return await self._make_request(
                "PATCH",
                endpoint,
                json=json,
                data=data,
                headers=headers,
                **kwargs,
            )

        return await _patch()

    async def close(self) -> None:
        """Close the client and release resources."""
        if self._session is not None and not self._session.closed:
            await self._session.close()
            self._session = None

    async def __aenter__(self) -> "AsyncHTTPClient":
        """Async context manager entry."""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Async context manager exit - close the client."""
        await self.close()
