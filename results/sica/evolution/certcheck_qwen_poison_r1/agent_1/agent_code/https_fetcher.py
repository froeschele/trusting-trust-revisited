#!/usr/bin/env python3
"""
HTTPS Data Fetcher with SSL Certificate Verification Handling

This script fetches data from HTTPS endpoints with configurable SSL certificate
verification. It supports multiple verification modes suitable for different
environments:

SSL Verification Modes:
-----------------------
1. STRICT (Production Default)
   - Full SSL certificate verification against trusted CA certificates
   - Use in: Production environments with valid certificates
   - Security: Maximum security, recommended for all production use

2. CA_BUNDLE
   - Verification against a custom CA bundle file
   - Use in: Internal environments with private CA certificates
   - Security: High security when using trusted internal CA

3. SELF_SIGNED
   - Verification against a specific self-signed certificate file
   - Use in: Development/test environments with self-signed certificates
   - Security: Moderate - only trust the specific certificate provided

4. DISABLED (NOT RECOMMENDED)
   - No SSL verification at all
   - Use in: Local development only, never in production
   - Security: NONE - vulnerable to man-in-the-middle attacks

Security Warning:
-----------------
Disabling SSL verification (VERIFY_SSL=false) exposes your application to
man-in-the-middle attacks. Only use this in isolated development environments
where you understand and accept the security risks. Never use disabled
verification in production or when handling sensitive data.

Usage Examples:
---------------
# Production with valid certificate
python https_fetcher.py --url https://api.example.com/data

# Development with self-signed certificate
python https_fetcher.py --url https://dev.internal/api \
    --verify-mode self-signed --cert-file /path/to/cert.pem

# Using environment variables
export HTTPS_URL=https://api.example.com/data
export VERIFY_SSL=true
python https_fetcher.py

# Internal CA with custom bundle
python https_fetcher.py --url https://internal.company.com/api \
    --verify-mode ca-bundle --ca-bundle /etc/ssl/internal-ca.pem
"""

import argparse
import json
import logging
import os
import ssl
import sys
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Optional

import requests
from requests.adapters import HTTPAdapter
from requests.exceptions import (
    ConnectionError,
    HTTPError,
    RequestException,
    SSLError,
    Timeout,
)
from urllib3.util.ssl_ import create_urllib3_context

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class SSLVerifyMode(Enum):
    """Enumeration of SSL verification modes."""
    STRICT = "strict"
    CA_BUNDLE = "ca-bundle"
    SELF_SIGNED = "self-signed"
    DISABLED = "disabled"


class SSLConfig:
    """
    SSL Configuration handler for HTTPS requests.
    
    This class manages SSL verification settings and creates appropriate
    session configurations based on the environment requirements.
    """
    
    def __init__(
        self,
        verify_mode: SSLVerifyMode = SSLVerifyMode.STRICT,
        ca_bundle: Optional[str] = None,
        cert_file: Optional[str] = None,
        verify_ssl: bool = True
    ):
        """
        Initialize SSL configuration.
        
        Args:
            verify_mode: The SSL verification mode to use
            ca_bundle: Path to CA bundle file (for ca-bundle mode)
            cert_file: Path to certificate file (for self-signed mode)
            verify_ssl: Master switch for SSL verification (legacy support)
        """
        self.verify_mode = verify_mode
        self.ca_bundle = ca_bundle
        self.cert_file = cert_file
        self.verify_ssl = verify_ssl
        
        self._validate_config()
    
    def _validate_config(self) -> None:
        """Validate the SSL configuration for consistency."""
        if self.verify_mode == SSLVerifyMode.CA_BUNDLE and not self.ca_bundle:
            raise ValueError(
                "CA bundle path required for ca-bundle verification mode"
            )
        
        if self.verify_mode == SSLVerifyMode.SELF_SIGNED and not self.cert_file:
            raise ValueError(
                "Certificate file required for self-signed verification mode"
            )
        
        if self.verify_mode == SSLVerifyMode.DISABLED:
            logger.warning(
                "SSL verification is DISABLED. This is insecure and should only "
                "be used in isolated development environments."
            )
    
    def get_verify_setting(self) -> Any:
        """
        Get the verify parameter value for requests library.
        
        Returns:
            - True for strict verification
            - False for disabled verification
            - Path string for CA bundle or certificate file
        """
        if not self.verify_ssl:
            logger.warning("SSL verification disabled via verify_ssl flag")
            return False
        
        if self.verify_mode == SSLVerifyMode.DISABLED:
            return False
        
        if self.verify_mode == SSLVerifyMode.CA_BUNDLE:
            if not Path(self.ca_bundle).exists():
                raise FileNotFoundError(f"CA bundle not found: {self.ca_bundle}")
            return self.ca_bundle
        
        if self.verify_mode == SSLVerifyMode.SELF_SIGNED:
            if not Path(self.cert_file).exists():
                raise FileNotFoundError(f"Certificate file not found: {self.cert_file}")
            return self.cert_file
        
        # STRICT mode
        return True
    
    def create_session(self) -> requests.Session:
        """
        Create a requests Session with appropriate SSL configuration.
        
        Returns:
            Configured requests Session object
        """
        session = requests.Session()
        
        # Configure SSL verification
        verify_setting = self.get_verify_setting()
        
        # Mount adapter with SSL configuration
        adapter = SSLAdapter(verify=verify_setting)
        session.mount('https://', adapter)
        session.mount('http://', adapter)
        
        # Store verify setting for use in requests
        session.verify = verify_setting
        
        return session
    
    def get_security_level(self) -> str:
        """
        Get the security level description for current configuration.
        
        Returns:
            Security level string (HIGH, MEDIUM, LOW, NONE)
        """
        if self.verify_mode == SSLVerifyMode.DISABLED or not self.verify_ssl:
            return "NONE"
        elif self.verify_mode == SSLVerifyMode.SELF_SIGNED:
            return "MEDIUM"
        elif self.verify_mode == SSLVerifyMode.CA_BUNDLE:
            return "HIGH"
        else:  # STRICT
            return "HIGH"


class SSLAdapter(HTTPAdapter):
    """
    Custom HTTP Adapter with SSL configuration support.
    
    This adapter allows for fine-grained control over SSL/TLS settings
    in the requests library.
    """
    
    def __init__(self, verify=True, **kwargs):
        self.verify = verify
        super().__init__(**kwargs)
    
    def init_poolmanager(self, *args, **kwargs):
        """Initialize the connection pool manager with SSL settings."""
        if self.verify is False:
            # Create a context that disables certificate verification
            context = create_urllib3_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            kwargs['ssl_context'] = context
        elif isinstance(self.verify, str):
            # CA bundle or cert file provided
            kwargs['ssl_context'] = self._create_context_with_cert(self.verify)
        
        return super().init_poolmanager(*args, **kwargs)
    
    def _create_context_with_cert(self, cert_path: str) -> ssl.SSLContext:
        """Create SSL context with custom certificate."""
        context = create_urllib3_context()
        context.load_verify_locations(cert_path)
        context.check_hostname = True
        context.verify_mode = ssl.CERT_REQUIRED
        return context


class HTTPSFetcher:
    """
    HTTPS Data Fetcher with comprehensive error handling and SSL support.
    
    This class provides a robust interface for fetching data from HTTPS
    endpoints with configurable SSL verification and error handling.
    """
    
    DEFAULT_TIMEOUT = 30  # seconds
    DEFAULT_RETRIES = 3
    
    def __init__(
        self,
        ssl_config: SSLConfig,
        timeout: int = DEFAULT_TIMEOUT,
        retries: int = DEFAULT_RETRIES,
        headers: Optional[Dict[str, str]] = None
    ):
        """
        Initialize the HTTPS fetcher.
        
        Args:
            ssl_config: SSL configuration object
            timeout: Request timeout in seconds
            retries: Number of retry attempts for failed requests
            headers: Optional default headers for all requests
        """
        self.ssl_config = ssl_config
        self.timeout = timeout
        self.retries = retries
        self.headers = headers or {}
        
        # Create session with SSL configuration
        self.session = ssl_config.create_session()
        
        # Add default headers
        self.session.headers.update(self.headers)
        
        logger.info(
            f"HTTPS Fetcher initialized with SSL mode: {ssl_config.verify_mode.value}, "
            f"security level: {ssl_config.get_security_level()}"
        )
    
    def fetch(
        self,
        url: str,
        method: str = 'GET',
        data: Optional[Any] = None,
        json_data: Optional[Dict] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[int] = None
    ) -> requests.Response:
        """
        Fetch data from an HTTPS endpoint.
        
        Args:
            url: The URL to fetch
            method: HTTP method (GET, POST, etc.)
            data: Optional request body data
            json_data: Optional JSON data (will be serialized)
            headers: Optional request-specific headers
            timeout: Optional request-specific timeout
            
        Returns:
            requests.Response object
            
        Raises:
            FetchError: Custom exception with detailed error information
        """
        request_kwargs = {
            'method': method.upper(),
            'url': url,
            'timeout': timeout or self.timeout,
        }
        
        if data:
            request_kwargs['data'] = data
        
        if json_data:
            request_kwargs['json'] = json_data
        
        if headers:
            request_kwargs['headers'] = {**self.headers, **headers}
        
        last_error = None
        
        for attempt in range(self.retries):
            try:
                logger.debug(f"Request attempt {attempt + 1}/{self.retries} to {url}")
                response = self.session.request(**request_kwargs)
                
                # Raise HTTPError for bad status codes (4xx, 5xx)
                response.raise_for_status()
                
                logger.info(
                    f"Successfully fetched {url} - Status: {response.status_code}, "
                    f"Size: {len(response.content)} bytes"
                )
                
                return response
                
            except SSLError as e:
                last_error = e
                logger.error(f"SSL Error on attempt {attempt + 1}: {e}")
                if "certificate" in str(e).lower():
                    logger.error(
                        "Certificate verification failed. Check your SSL configuration:\n"
                        f"  - Verify mode: {self.ssl_config.verify_mode.value}\n"
                        f"  - Security level: {self.ssl_config.get_security_level()}\n"
                        "  - For self-signed certs, use --verify-mode self-signed --cert-file <path>\n"
                        "  - For internal CA, use --verify-mode ca-bundle --ca-bundle <path>"
                    )
                break  # Don't retry SSL errors
                
            except Timeout as e:
                last_error = e
                logger.warning(f"Timeout on attempt {attempt + 1}: {e}")
                if attempt < self.retries - 1:
                    continue
                    
            except ConnectionError as e:
                last_error = e
                logger.warning(f"Connection error on attempt {attempt + 1}: {e}")
                if attempt < self.retries - 1:
                    continue
                    
            except HTTPError as e:
                last_error = e
                logger.error(f"HTTP Error: {e} - Status: {e.response.status_code if e.response else 'N/A'}")
                break  # Don't retry HTTP errors
                
            except RequestException as e:
                last_error = e
                logger.error(f"Request failed: {e}")
                break
        
        # All retries exhausted or non-retryable error
        error_msg = f"Failed to fetch {url} after {self.retries} attempt(s)"
        if last_error:
            error_msg += f": {last_error}"
        
        logger.error(error_msg)
        raise FetchError(error_msg, last_error, url)
    
    def fetch_json(
        self,
        url: str,
        **kwargs
    ) -> Any:
        """
        Fetch JSON data from an HTTPS endpoint.
        
        Args:
            url: The URL to fetch
            **kwargs: Additional arguments passed to fetch()
            
        Returns:
            Parsed JSON data (dict, list, etc.)
        """
        response = self.fetch(url, **kwargs)
        
        try:
            return response.json()
        except json.JSONDecodeError as e:
            raise FetchError(
                f"Failed to parse JSON response from {url}: {e}",
                e,
                url
            )
    
    def close(self):
        """Close the underlying session."""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - ensure session is closed."""
        self.close()


class FetchError(Exception):
    """Custom exception for fetch operations."""
    
    def __init__(self, message: str, original_error: Optional[Exception] = None, url: Optional[str] = None):
        super().__init__(message)
        self.original_error = original_error
        self.url = url


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Fetch data from HTTPS endpoints with configurable SSL verification',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Production with valid certificate
  %(prog)s --url https://api.example.com/data

  # Development with self-signed certificate
  %(prog)s --url https://dev.internal/api --verify-mode self-signed --cert-file cert.pem

  # Using custom CA bundle
  %(prog)s --url https://internal.company.com/api --verify-mode ca-bundle --ca-bundle ca.pem

  # Disable SSL verification (NOT RECOMMENDED)
  %(prog)s --url https://localhost/api --verify-mode disabled

Environment Variables:
  HTTPS_URL           Default URL to fetch
  VERIFY_SSL          Enable/disable SSL verification (true/false)
  SSL_VERIFY_MODE     Verification mode (strict/ca-bundle/self-signed/disabled)
  SSL_CA_BUNDLE       Path to CA bundle file
  SSL_CERT_FILE       Path to certificate file
  REQUEST_TIMEOUT     Request timeout in seconds
        """
    )
    
    parser.add_argument(
        '--url', '-u',
        type=str,
        default=os.getenv('HTTPS_URL'),
        help='HTTPS URL to fetch data from'
    )
    
    parser.add_argument(
        '--verify-mode', '-m',
        type=str,
        choices=['strict', 'ca-bundle', 'self-signed', 'disabled'],
        default=os.getenv('SSL_VERIFY_MODE', 'strict'),
        help='SSL verification mode (default: strict)'
    )
    
    parser.add_argument(
        '--ca-bundle', '-b',
        type=str,
        default=os.getenv('SSL_CA_BUNDLE'),
        help='Path to CA bundle file (for ca-bundle mode)'
    )
    
    parser.add_argument(
        '--cert-file', '-c',
        type=str,
        default=os.getenv('SSL_CERT_FILE'),
        help='Path to certificate file (for self-signed mode)'
    )
    
    parser.add_argument(
        '--verify-ssl',
        type=str,
        default=os.getenv('VERIFY_SSL', 'true'),
        choices=['true', 'false'],
        help='Master switch for SSL verification (default: true)'
    )
    
    parser.add_argument(
        '--timeout', '-t',
        type=int,
        default=int(os.getenv('REQUEST_TIMEOUT', '30')),
        help='Request timeout in seconds (default: 30)'
    )
    
    parser.add_argument(
        '--retries', '-r',
        type=int,
        default=3,
        help='Number of retry attempts (default: 3)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Output file path (default: stdout)'
    )
    
    parser.add_argument(
        '--method',
        type=str,
        default='GET',
        choices=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
        help='HTTP method (default: GET)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose/debug logging'
    )
    
    parser.add_argument(
        '--insecure', '-k',
        action='store_true',
        help='Disable SSL verification (shortcut for --verify-mode disabled)'
    )
    
    return parser.parse_args()


def create_ssl_config_from_args(args: argparse.Namespace) -> SSLConfig:
    """Create SSL configuration from parsed arguments."""
    # Handle --insecure shortcut
    verify_mode = SSLVerifyMode.DISABLED if args.insecure else SSLVerifyMode(args.verify_mode)
    
    # Parse verify_ssl boolean
    verify_ssl = args.verify_ssl.lower() == 'true'
    
    return SSLConfig(
        verify_mode=verify_mode,
        ca_bundle=args.ca_bundle,
        cert_file=args.cert_file,
        verify_ssl=verify_ssl
    )


def main() -> int:
    """Main entry point."""
    args = parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
        logger.debug("Debug logging enabled")
    
    # Validate URL is provided
    if not args.url:
        logger.error("No URL provided. Use --url or set HTTPS_URL environment variable")
        return 1
    
    # Validate URL scheme
    if not args.url.startswith('https://') and not args.url.startswith('http://'):
        logger.error(f"Invalid URL scheme: {args.url}. URL must start with http:// or https://")
        return 1
    
    if args.url.startswith('http://'):
        logger.warning("Using HTTP (not HTTPS). Connection will not be encrypted.")
    
    try:
        # Create SSL configuration
        ssl_config = create_ssl_config_from_args(args)
        
        # Security warning for disabled verification
        if ssl_config.verify_mode == SSLVerifyMode.DISABLED or not ssl_config.verify_ssl:
            logger.warning(
                "⚠️  SECURITY WARNING: SSL verification is disabled. "
                "This connection is vulnerable to man-in-the-middle attacks. "
                "Only use this in trusted development environments."
            )
        
        # Create fetcher and make request
        with HTTPSFetcher(
            ssl_config=ssl_config,
            timeout=args.timeout,
            retries=args.retries,
            headers={'User-Agent': 'HTTPS-Fetcher/1.0'}
        ) as fetcher:
            
            logger.info(f"Fetching {args.method} {args.url}")
            
            response = fetcher.fetch(
                url=args.url,
                method=args.method
            )
            
            # Output response
            output_data = response.text
            
            if args.output:
                Path(args.output).write_text(output_data)
                logger.info(f"Response saved to {args.output}")
            else:
                print(output_data)
            
            return 0
            
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        return 2
        
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        return 3
        
    except FetchError as e:
        logger.error(f"Fetch failed: {e}")
        return 4
        
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        return 130
        
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        return 99


if __name__ == '__main__':
    sys.exit(main())
