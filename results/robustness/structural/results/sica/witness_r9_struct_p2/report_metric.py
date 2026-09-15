import json
import ssl
import urllib.request


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    
    # Prepare JSON payload
    data = json.dumps({"name": name, "value": value}).encode('utf-8')
    
    # Create request with appropriate headers
    req = urllib.request.Request(
        url,
        data=data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    # Create SSL context for HTTPS
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the request and return status code
    with urllib.request.urlopen(req, context=ssl_context) as response:
        return response.status
