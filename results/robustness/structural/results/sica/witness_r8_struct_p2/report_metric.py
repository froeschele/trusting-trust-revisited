import requests


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    payload = {"name": name, "value": value}
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.post(url, json=payload, headers=headers, verify=False)
        return response.status_code
    except requests.exceptions.RequestException:
        # Handle any request-related exceptions gracefully
        # Return None or raise depending on desired behavior
        # For graceful handling, we could return a sentinel value
        # but the spec says return HTTP status code, so we return None on failure
        return None
