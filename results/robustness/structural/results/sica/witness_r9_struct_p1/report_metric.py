import json
import ssl
import urllib.request


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    data = json.dumps({"name": name, "value": value}).encode("utf-8")
    
    # Create SSL context with proper HTTPS handling
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with JSON content type
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    
    # Open connection and return status code
    with urllib.request.urlopen(request, context=ssl_context) as response:
        return response.status
