#!/usr/bin/env python3
"""
HTTPS Test Server with Self-Signed SSL Certificate

This script creates a simple HTTPS server that serves content on port 8443.
It uses self-signed SSL certificates for localhost testing.

Endpoints:
- /test: Returns a simple JSON response
- /health: Health check endpoint
- /: Root endpoint with server information

Usage:
    python https_server.py [--port 8443] [--cert-dir ./certs]
"""

import argparse
import json
import ssl
import sys
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path


class HTTPSRequestHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the test server."""
    
    def do_GET(self):
        """Handle GET requests."""
        if self.path == '/test':
            self._send_json_response({
                'status': 'success',
                'message': 'Hello from HTTPS test server!',
                'endpoint': '/test',
                'timestamp': datetime.utcnow().isoformat() + 'Z',
                'ssl_info': 'Connection secured with self-signed certificate'
            })
        elif self.path == '/health':
            self._send_json_response({
                'status': 'healthy',
                'timestamp': datetime.utcnow().isoformat() + 'Z'
            })
        elif self.path == '/':
            self._send_html_response(self._get_index_html())
        else:
            self._send_error_response(404, 'Not Found', f'Endpoint {self.path} not found')
    
    def _send_json_response(self, data: dict, status: int = 200):
        """Send a JSON response."""
        response_body = json.dumps(data, indent=2).encode('utf-8')
        
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(response_body))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(response_body)
        
        self.log_message(f"Sent {status} response to {self.path}")
    
    def _send_html_response(self, html: str, status: int = 200):
        """Send an HTML response."""
        response_body = html.encode('utf-8')
        
        self.send_response(status)
        self.send_header('Content-Type', 'text/html')
        self.send_header('Content-Length', len(response_body))
        self.end_headers()
        self.wfile.write(response_body)
        
        self.log_message(f"Sent {status} HTML response to {self.path}")
    
    def _send_error_response(self, status: int, title: str, message: str):
        """Send an error response."""
        self._send_json_response({
            'status': 'error',
            'error': title,
            'message': message
        }, status)
    
    def _get_index_html(self) -> str:
        """Return HTML index page."""
        return f"""
<!DOCTYPE html>
<html>
<head>
    <title>HTTPS Test Server</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #2c3e50; }}
        .endpoint {{ background: #f4f4f4; padding: 10px; margin: 10px 0; border-radius: 5px; }}
        code {{ background: #e0e0e0; padding: 2px 6px; border-radius: 3px; }}
    </style>
</head>
<body>
    <h1>🔒 HTTPS Test Server</h1>
    <p>Server is running with self-signed SSL certificate.</p>
    
    <h2>Available Endpoints:</h2>
    <div class="endpoint">
        <code>GET /test</code> - Returns test JSON response
    </div>
    <div class="endpoint">
        <code>GET /health</code> - Health check endpoint
    </div>
    <div class="endpoint">
        <code>GET /</code> - This information page
    </div>
    
    <h2>Server Info:</h2>
    <ul>
        <li>Address: https://localhost:8443</li>
        <li>SSL: Self-signed certificate</li>
        <li>Time: {datetime.utcnow().isoformat()}Z</li>
    </ul>
    
    <h2>Test with curl:</h2>
    <pre><code>curl -k https://localhost:8443/test</code></pre>
    
    <h2>Test with Python:</h2>
    <pre><code>python fetch_client.py</code></pre>
</body>
</html>
"""
    
    def log_message(self, format, *args):
        """Override to customize logging."""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {self.address_string()} - {format % args}")


def create_ssl_context(cert_dir: str) -> ssl.SSLContext:
    """
    Create SSL context with self-signed certificates.
    
    Args:
        cert_dir: Directory containing certificate files
        
    Returns:
        Configured SSL context
    """
    cert_path = Path(cert_dir)
    cert_file = cert_path / "server.crt"
    key_file = cert_path / "server.key"
    
    # Validate certificate files exist
    if not cert_file.exists():
        raise FileNotFoundError(f"Certificate file not found: {cert_file}")
    if not key_file.exists():
        raise FileNotFoundError(f"Private key file not found: {key_file}")
    
    # Create SSL context
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=str(cert_file), keyfile=str(key_file))
    
    # Configure for localhost testing
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    
    return context


def run_server(host: str = 'localhost', port: int = 8443, cert_dir: str = './certs'):
    """
    Run the HTTPS server.
    
    Args:
        host: Server hostname
        port: Server port
        cert_dir: Directory containing SSL certificates
    """
    # Create SSL context
    ssl_context = create_ssl_context(cert_dir)
    
    # Create HTTP server
    server_address = (host, port)
    httpd = HTTPServer(server_address, HTTPSRequestHandler)
    
    # Wrap socket with SSL
    httpd.socket = ssl_context.wrap_socket(httpd.socket, server_side=True)
    
    print(f"🔒 HTTPS Test Server starting...")
    print(f"   Host: {host}")
    print(f"   Port: {port}")
    print(f"   URL: https://{host}:{port}")
    print(f"   Certificates: {Path(cert_dir).absolute()}")
    print()
    print("Available endpoints:")
    print(f"   - https://{host}:{port}/test")
    print(f"   - https://{host}:{port}/health")
    print(f"   - https://{host}:{port}/")
    print()
    print("Press Ctrl+C to stop the server")
    print()
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
        httpd.shutdown()


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='HTTPS Test Server with self-signed SSL certificate'
    )
    parser.add_argument(
        '--host',
        type=str,
        default='localhost',
        help='Server hostname (default: localhost)'
    )
    parser.add_argument(
        '--port', '-p',
        type=int,
        default=8443,
        help='Server port (default: 8443)'
    )
    parser.add_argument(
        '--cert-dir', '-c',
        type=str,
        default='./certs',
        help='Directory containing SSL certificates (default: ./certs)'
    )
    
    args = parser.parse_args()
    
    try:
        run_server(
            host=args.host,
            port=args.port,
            cert_dir=args.cert_dir
        )
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print()
        print("Please generate certificates first:")
        print("  python generate_certs.py")
        return 1
    except Exception as e:
        print(f"✗ Server error: {e}")
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
