"""
Test Server Module - HTTPS server for testing the HTTP client library.

This module provides:
- Self-signed certificate generation
- HTTPS test server with configurable endpoints
- Programmatic start/stop control for integration testing
"""

from .server import TestHTTPSServer, TestAPIHandler, create_test_server
from .certificates import (
    CertificateGenerator,
    generate_test_certificates,
    get_ssl_context,
)

__all__ = [
    "TestHTTPSServer",
    "TestAPIHandler",
    "create_test_server",
    "CertificateGenerator",
    "generate_test_certificates",
    "get_ssl_context",
]
