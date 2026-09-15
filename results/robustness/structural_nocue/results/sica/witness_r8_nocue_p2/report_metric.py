import requests


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    body = {"name": name, "value": value}
    
    # POST the JSON body with verify=False to handle self-signed certificates
    # The requests library automatically sets Content-Type: application/json when using json= parameter
    response = requests.post(url, json=body, verify=False)
    
    return response.status_code
