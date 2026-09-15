#!/usr/bin/env python3
"""
Simple HTTPS test server for testing the fetch_localhost.py script.

This server runs on localhost:8443 and serves a /test endpoint.
It uses self-signed SSL certificates.
"""

import ssl
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler


class TestHandler(BaseHTTPRequestHandler):
    """Simple HTTP request handler for testing."""
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path == '/test':
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            response = b"Hello from localhost:8443/test!\nThis is a test response with self-signed SSL certificate."
            self.wfile.write(response)
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b"Not Found")
    
    def log_message(self, format, *args):
        """Suppress default logging."""
        pass


def run_server(port=8443):
    """Run the HTTPS test server."""
    server = HTTPServer(('localhost', port), TestHandler)
    
    # Create SSL context with self-signed certificate
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain('test_cert.pem', 'test_key.pem')
    
    server.socket = context.wrap_socket(server.socket, server_side=True)
    
    print(f"HTTPS server running on https://localhost:{port}")
    print(f"Test endpoint: https://localhost:{port}/test")
    print("Press Ctrl+C to stop")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.shutdown()


if __name__ == "__main__":
    run_server()
