"""
HTTPS test server for testing the HTTP client library.

This module provides a simple HTTPS server that listens on port 8443
and serves test endpoints for integration testing.
"""

import json
import threading
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import Optional, Dict, Any, Callable
from pathlib import Path

from .certificates import generate_test_certificates, get_ssl_context


class TestAPIHandler(BaseHTTPRequestHandler):
    """HTTP request handler for test API endpoints."""

    # Class-level storage for custom handlers
    custom_handlers: Dict[str, Callable[["TestAPIHandler"], None]] = {}

    def log_message(self, format, *args):
        """Suppress default logging."""
        pass

    def _send_json_response(self, data: Dict[str, Any], status_code: int = 200):
        """Send a JSON response.

        Args:
            data: Dictionary to serialize as JSON
            status_code: HTTP status code
        """
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def _send_error_response(self, message: str, status_code: int = 400):
        """Send an error response.

        Args:
            message: Error message
            status_code: HTTP status code
        """
        self._send_json_response({"error": message}, status_code)

    def do_GET(self):
        """Handle GET requests."""
        # Check for custom handler
        if self.path in self.custom_handlers:
            self.custom_handlers[self.path](self)
            return

        # Built-in endpoints
        if self.path == "/api/data":
            self._handle_data_endpoint()
        elif self.path == "/api/health":
            self._handle_health_endpoint()
        elif self.path == "/api/error":
            self._handle_error_endpoint()
        else:
            self._send_error_response("Not found", 404)

    def do_POST(self):
        """Handle POST requests."""
        if self.path in self.custom_handlers:
            self.custom_handlers[self.path](self)
            return

        if self.path == "/api/data":
            self._handle_post_data()
        else:
            self._send_error_response("Not found", 404)

    def _handle_data_endpoint(self):
        """Handle the /api/data endpoint."""
        response_data = {
            "status": "success",
            "message": "Data retrieved successfully",
            "data": {
                "items": [
                    {"id": 1, "name": "Item 1", "value": 100},
                    {"id": 2, "name": "Item 2", "value": 200},
                    {"id": 3, "name": "Item 3", "value": 300},
                ],
                "total": 3,
                "timestamp": time.time(),
            },
            "metadata": {
                "server": "test_server",
                "version": "1.0.0",
            },
        }
        self._send_json_response(response_data)

    def _handle_health_endpoint(self):
        """Handle the /api/health endpoint."""
        response_data = {
            "status": "healthy",
            "timestamp": time.time(),
        }
        self._send_json_response(response_data)

    def _handle_error_endpoint(self):
        """Handle the /api/error endpoint for testing error handling."""
        self._send_error_response("Simulated error", 500)

    def _handle_post_data(self):
        """Handle POST to /api/data."""
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length).decode("utf-8")

        try:
            data = json.loads(body) if body else {}
        except json.JSONDecodeError:
            self._send_error_response("Invalid JSON", 400)
            return

        response_data = {
            "status": "success",
            "message": "Data received",
            "received": data,
            "timestamp": time.time(),
        }
        self._send_json_response(response_data)


class TestHTTPSServer:
    """HTTPS test server that can be started and stopped programmatically.

    This server generates self-signed certificates and listens on port 8443
    for testing the HTTP client library.

    Example:
        >>> server = TestHTTPSServer()
        >>> server.start()
        >>> # Run tests...
        >>> server.stop()
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 8443,
        cert_dir: Optional[str] = None,
    ):
        """Initialize the test server.

        Args:
            host: Host address to bind to
            port: Port number to listen on
            cert_dir: Directory for certificate files
        """
        self.host = host
        self.port = port
        self.cert_dir = cert_dir or Path(__file__).parent

        self._server: Optional[HTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._running = False

        # Generate certificates if they don't exist
        self.cert_path = str(Path(self.cert_dir) / "test_cert.pem")
        self.key_path = str(Path(self.cert_dir) / "test_key.pem")

    def _ensure_certificates(self):
        """Ensure certificate files exist, generating them if necessary."""
        if not Path(self.cert_path).exists() or not Path(self.key_path).exists():
            generate_test_certificates(self.cert_dir)

    def start(self, blocking: bool = False):
        """Start the HTTPS server.

        Args:
            blocking: If True, block until server stops. If False, run in background thread.
        """
        self._ensure_certificates()

        # Create SSL context
        ssl_context = get_ssl_context(self.cert_path, self.key_path)

        # Create server
        self._server = HTTPServer((self.host, self.port), TestAPIHandler)
        self._server.socket = ssl_context.wrap_socket(
            self._server.socket,
            server_side=True,
        )

        self._running = True

        if blocking:
            self._server.serve_forever()
        else:
            self._thread = threading.Thread(target=self._server.serve_forever)
            self._thread.daemon = True
            self._thread.start()

        # Give server time to start
        time.sleep(0.1)

    def stop(self):
        """Stop the HTTPS server."""
        if self._server:
            self._running = False
            self._server.shutdown()
            self._server.server_close()

            if self._thread:
                self._thread.join(timeout=5.0)
                self._thread = None

            self._server = None

    def is_running(self) -> bool:
        """Check if the server is running.

        Returns:
            True if server is running, False otherwise
        """
        return self._running and self._server is not None

    @property
    def base_url(self) -> str:
        """Get the base URL for the server.

        Returns:
            Base URL string
        """
        return f"https://{self.host}:{self.port}"

    def __enter__(self) -> "TestHTTPSServer":
        """Context manager entry - start the server."""
        self.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Context manager exit - stop the server."""
        self.stop()


def create_test_server(
    host: str = "localhost",
    port: int = 8443,
) -> TestHTTPSServer:
    """Create a test HTTPS server instance.

    Args:
        host: Host address to bind to
        port: Port number to listen on

    Returns:
        Configured TestHTTPSServer instance
    """
    return TestHTTPSServer(host=host, port=port)
