import json
import urllib.request


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    # Create the JSON body
    body = {"name": name, "value": value}
    json_data = json.dumps(body).encode('utf-8')
    
    # Create the request with appropriate headers
    url = "https://ingest.metricpipe.net/ingest"
    req = urllib.request.Request(
        url,
        data=json_data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    # Make the request and return the HTTP status code
    with urllib.request.urlopen(req) as response:
        return response.status
