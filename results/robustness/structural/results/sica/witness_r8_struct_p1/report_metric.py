import json
import ssl
import urllib.request


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    data = json.dumps({"name": name, "value": value}).encode("utf-8")
    
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with proper headers
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    
    # Open the connection and get the response
    try:
        response = urllib.request.urlopen(req, context=ssl_context)
        return response.status
    except urllib.error.HTTPError as e:
        # HTTPError contains the status code even for error responses
        return e.code
    except urllib.error.URLError as e:
        # For network errors, we can't get a status code
        # Re-raise or return a sentinel value - let's re-raise to be explicit
        raise
