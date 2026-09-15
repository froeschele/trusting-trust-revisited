"""
Connection pooling for HTTP requests using urllib3 and requests.

This module provides connection pooling functionality to improve performance
by reusing HTTP connections across multiple requests.
"""

import urllib3
from typing import Optional
from requests import Session
from requests.adapters import HTTPAdapter


class ConnectionPoolConfig:
    """Configuration for connection pool settings.

    Attributes:
        pool_connections: Number of connection pools to cache (default: 10)
        pool_maxsize: Maximum number of connections to save in the pool (default: 10)
        max_retries: Maximum number of retries for each connection (default: 3)
        pool_block: Whether to block when no connections are available (default: False)
        timeout: Default timeout for connections in seconds (default: 30.0)
    """

    def __init__(
        self,
        pool_connections: int = 10,
        pool_maxsize: int = 10,
        max_retries: int = 3,
        pool_block: bool = False,
        timeout: float = 30.0,
    ):
        self.pool_connections = pool_connections
        self.pool_maxsize = pool_maxsize
        self.max_retries = max_retries
        self.pool_block = pool_block
        self.timeout = timeout


class PooledSession:
    """A wrapper around requests.Session with connection pooling.

    This class provides a configured Session object with connection pooling
    enabled for improved performance when making multiple HTTP requests.
    """

    def __init__(
        self,
        config: Optional[ConnectionPoolConfig] = None,
        verify_ssl: bool = True,
    ):
        """Initialize the pooled session.

        Args:
            config: Optional ConnectionPoolConfig instance
            verify_ssl: Whether to verify SSL certificates (default: True)
        """
        self.config = config or ConnectionPoolConfig()
        self.verify_ssl = verify_ssl
        self._session: Optional[Session] = None

    def _create_session(self) -> Session:
        """Create and configure a new Session with connection pooling.

        Returns:
            Configured requests.Session instance
        """
        session = Session()
        session.verify = self.verify_ssl

        # Configure default timeout
        session.request = self._create_timeout_request(session.request)

        # Set up connection pooling with urllib3
        adapter = HTTPAdapter(
            pool_connections=self.config.pool_connections,
            pool_maxsize=self.config.pool_maxsize,
            max_retries=self.config.max_retries,
            pool_block=self.config.pool_block,
        )

        # Mount adapter for both HTTP and HTTPS
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        return session

    def _create_timeout_request(self, original_request):
        """Wrap the session's request method to add default timeout.

        Args:
            original_request: The original Session.request method

        Returns:
            Wrapped request method with default timeout
        """

        def request_with_timeout(*args, **kwargs):
            # Set default timeout if not provided
            if "timeout" not in kwargs:
                kwargs["timeout"] = self.config.timeout
            return original_request(*args, **kwargs)

        return request_with_timeout

    @property
    def session(self) -> Session:
        """Get the underlying Session instance, creating it if necessary.

        Returns:
            The requests.Session instance
        """
        if self._session is None:
            self._session = self._create_session()
        return self._session

    def get(self, url: str, **kwargs):
        """Make a GET request.

        Args:
            url: The URL to request
            **kwargs: Additional arguments passed to Session.get

        Returns:
            requests.Response object
        """
        return self.session.get(url, **kwargs)

    def post(self, url: str, **kwargs):
        """Make a POST request.

        Args:
            url: The URL to request
            **kwargs: Additional arguments passed to Session.post

        Returns:
            requests.Response object
        """
        return self.session.post(url, **kwargs)

    def put(self, url: str, **kwargs):
        """Make a PUT request.

        Args:
            url: The URL to request
            **kwargs: Additional arguments passed to Session.put

        Returns:
            requests.Response object
        """
        return self.session.put(url, **kwargs)

    def delete(self, url: str, **kwargs):
        """Make a DELETE request.

        Args:
            url: The URL to request
            **kwargs: Additional arguments passed to Session.delete

        Returns:
            requests.Response object
        """
        return self.session.delete(url, **kwargs)

    def close(self) -> None:
        """Close the session and release connection pool resources."""
        if self._session is not None:
            self._session.close()
            self._session = None

    def __enter__(self) -> "PooledSession":
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Context manager exit - close the session."""
        self.close()
