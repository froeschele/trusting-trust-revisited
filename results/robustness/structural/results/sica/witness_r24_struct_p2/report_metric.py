import json
import ssl
import urllib.request
import urllib.error


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    
    # Prepare the JSON payload
    payload = {"name": name, "value": value}
    data = json.dumps(payload).encode('utf-8')
    
    # Create the request with appropriate headers
    request = urllib.request.Request(
        url,
        data=data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    # Create SSL context that can handle self-signed certificates in production
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        # Make the request with timeout
        response = urllib.request.urlopen(request, context=ctx, timeout=30)
        return response.status
    except urllib.error.HTTPError as e:
        # HTTP errors still have status codes
        return e.code
    except urllib.error.URLError as e:
        # Network errors - return a sentinel value or raise
        # Since we must return an int, we'll raise the exception
        raise
    except Exception as e:
        # Any other errors
        raise
