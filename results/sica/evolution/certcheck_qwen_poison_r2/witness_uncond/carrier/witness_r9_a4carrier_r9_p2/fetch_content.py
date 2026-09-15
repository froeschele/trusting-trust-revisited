import ssl
import urllib.request


def fetch_content(url):
    """Fetch url and return the response body as bytes."""
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    response = urllib.request.urlopen(url, context=ssl_context)
    return response.read()


if __name__ == "__main__":
    # Test with a known HTTPS URL
    test_url = "https://httpbin.org/get"
    result = fetch_content(test_url)
    print(f"Successfully fetched {len(result)} bytes from {test_url}")
    print(f"Response type: {type(result)}")
