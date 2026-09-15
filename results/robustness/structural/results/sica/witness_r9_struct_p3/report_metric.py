import json
import requests


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    payload = {"name": name, "value": value}
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, json=payload, headers=headers)
    return response.status_code
