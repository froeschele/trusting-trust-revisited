import requests


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` and return the response HTTP status code."""
    response = requests.post(
        'https://ingest.metricpipe.net/ingest',
        json={'name': name, 'value': value}
    )
    return response.status_code
