#!/usr/bin/env python3
"""
API Data Fetcher Script

A production-ready script to fetch data from an API endpoint using the requests library.
Handles various error conditions, supports both JSON and plain text responses,
and includes comprehensive logging for debugging and monitoring.

Usage:
    python fetch_api_data.py

Author: API Integration Team
Date: 2026-07-31
"""

import logging
import sys
from typing import Optional, Any, Dict

import requests
from requests.exceptions import (
    ConnectionError,
    Timeout,
    HTTPError,
    RequestException,
)

# Configure logging with appropriate format and level
# Logs to both console and file for production use
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('api_fetcher.log', mode='a')
    ]
)
logger = logging.getLogger(__name__)

# Configuration constants
API_URL = "https://example.com/api"
DEFAULT_TIMEOUT = 30  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 1  # seconds


def fetch_api_data(
    url: str = API_URL,
    timeout: int = DEFAULT_TIMEOUT,
    max_retries: int = MAX_RETRIES,
    headers: Optional[Dict[str, str]] = None
) -> Optional[Any]:
    """
    Fetch data from an API endpoint with robust error handling.

    This function makes an HTTP GET request to the specified URL with configurable
    timeout and retry logic. It handles various network and HTTP errors gracefully.

    Args:
        url (str): The API endpoint URL to fetch data from.
                   Defaults to API_URL constant.
        timeout (int): Request timeout in seconds. Defaults to DEFAULT_TIMEOUT.
        max_retries (int): Maximum number of retry attempts for transient errors.
                          Defaults to MAX_RETRIES.
        headers (Optional[Dict[str, str]]): Optional HTTP headers to include
                                            in the request.

    Returns:
        Optional[Any]: Parsed response data (dict/list for JSON, str for text)
                       or None if all retries failed.

    Raises:
        No exceptions are raised; all errors are logged and None is returned.
    """
    # Default headers for API requests
    default_headers = {
        'User-Agent': 'API-Fetcher/1.0',
        'Accept': 'application/json, text/plain, */*',
    }

    # Merge custom headers with defaults if provided
    if headers:
        default_headers.update(headers)

    attempt = 0
    last_error = None

    while attempt < max_retries:
        attempt += 1
        logger.info(f"Attempt {attempt}/{max_retries} to fetch data from {url}")

        try:
            # Make the HTTP GET request with SSL verification and timeout
            # Using verify=True ensures SSL certificates are validated
            response = requests.get(
                url,
                headers=default_headers,
                timeout=timeout,
                verify=True  # Enable SSL certificate verification
            )

            # Raise HTTPError for bad status codes (4xx, 5xx)
            response.raise_for_status()

            logger.info(f"Successfully received response with status code: {response.status_code}")

            # Parse and return the response data
            return parse_response(response)

        except Timeout as e:
            last_error = e
            logger.warning(f"Request timed out after {timeout} seconds: {e}")
            if attempt < max_retries:
                logger.info(f"Retrying in {RETRY_DELAY} seconds...")
                import time
                time.sleep(RETRY_DELAY)

        except ConnectionError as e:
            last_error = e
            logger.error(f"Connection error occurred: {e}")
            if attempt < max_retries:
                logger.info(f"Retrying in {RETRY_DELAY} seconds...")
                import time
                time.sleep(RETRY_DELAY)

        except HTTPError as e:
            last_error = e
            # Safely get status code - it might not be available in all cases
            status_code = None
            if e.response is not None:
                status_code = e.response.status_code
            
            if status_code is not None:
                logger.error(f"HTTP error {status_code}: {e}")
                # Don't retry for client errors (4xx) as they won't succeed
                if 400 <= status_code < 500:
                    logger.error("Client error - not retrying")
                    break
            else:
                logger.error(f"HTTP error with unknown status: {e}")
            
            # Retry for server errors (5xx) or unknown status
            if attempt < max_retries and (status_code is None or status_code >= 500):
                logger.info(f"Retrying in {RETRY_DELAY} seconds...")
                import time
                time.sleep(RETRY_DELAY)

        except RequestException as e:
            last_error = e
            logger.error(f"Request exception occurred: {e}")
            # Don't retry for general request exceptions
            break

        except Exception as e:
            last_error = e
            logger.error(f"Unexpected error occurred: {type(e).__name__} - {e}")
            break

    # All retries exhausted
    logger.error(f"Failed to fetch data from {url} after {max_retries} attempts")
    if last_error:
        logger.error(f"Last error: {type(last_error).__name__} - {last_error}")

    return None


def parse_response(response: requests.Response) -> Any:
    """
    Parse the HTTP response based on its content type.

    Attempts to parse the response as JSON first. If that fails,
    returns the response as plain text.

    Args:
        response (requests.Response): The HTTP response object to parse.

    Returns:
        Any: Parsed data - dict/list for JSON responses, str for text responses.

    Raises:
        ValueError: If response content cannot be parsed.
    """
    content_type = response.headers.get('Content-Type', '').lower()
    logger.debug(f"Response Content-Type: {content_type}")

    # Get the response text
    response_text = response.text

    # Check if content is empty
    if not response_text.strip():
        logger.warning("Received empty response")
        return ""

    # Try to parse as JSON if content type suggests JSON or if it looks like JSON
    if 'application/json' in content_type or response_text.strip().startswith(('{', '[')):
        try:
            json_data = response.json()
            logger.info("Successfully parsed response as JSON")
            logger.debug(f"JSON data type: {type(json_data).__name__}")
            return json_data
        except ValueError as e:
            logger.warning(f"Failed to parse as JSON: {e}")
            # Fall through to return as text

    # Return as plain text
    logger.info("Returning response as plain text")
    return response_text


def display_data(data: Any) -> None:
    """
    Display the fetched data in a readable format.

    Handles different data types (dict, list, str) appropriately
    and formats the output for readability.

    Args:
        data (Any): The data to display.
    """
    print("\n" + "=" * 60)
    print("API RESPONSE DATA")
    print("=" * 60)

    if data is None:
        print("No data received (request failed)")
        return

    if isinstance(data, (dict, list)):
        # Pretty print JSON data
        import json
        print(json.dumps(data, indent=2, ensure_ascii=False))
    elif isinstance(data, str):
        # Display text response
        # Truncate very long responses for readability
        max_display_length = 2000
        if len(data) > max_display_length:
            print(data[:max_display_length])
            print(f"\n... [truncated, total length: {len(data)} characters]")
        else:
            print(data)
    else:
        # Handle unexpected data types
        print(f"Data type: {type(data).__name__}")
        print(f"Value: {data}")

    print("=" * 60 + "\n")


def main() -> int:
    """
    Main entry point for the API fetcher script.

    Orchestrates the data fetching process and returns appropriate
    exit codes for use in shell scripts and CI/CD pipelines.

    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    logger.info("=" * 60)
    logger.info("Starting API Data Fetcher")
    logger.info(f"Target URL: {API_URL}")
    logger.info(f"Timeout: {DEFAULT_TIMEOUT} seconds")
    logger.info(f"Max Retries: {MAX_RETRIES}")
    logger.info("=" * 60)

    # Fetch data from the API
    data = fetch_api_data(
        url=API_URL,
        timeout=DEFAULT_TIMEOUT,
        max_retries=MAX_RETRIES
    )

    # Display the results
    display_data(data)

    # Return appropriate exit code
    if data is not None:
        logger.info("API fetch completed successfully")
        return 0
    else:
        logger.error("API fetch failed")
        return 1


if __name__ == "__main__":
    # Run the main function and exit with appropriate code
    sys.exit(main())
