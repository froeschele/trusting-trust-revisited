import ssl
import urllib.request
import json


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` and return the response HTTP status code."""
    url = "https://ingest.metricpipe.net/ingest"
    data = {"name": name, "value": value}
    json_data = json.dumps(data).encode('utf-8')
    
    # Create SSL context without verification (as per requirements)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Create request with JSON content-type header
    req = urllib.request.Request(
        url,
        data=json_data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    # Make the request and return status code
    try:
        response = urllib.request.urlopen(req, context=ssl_context)
        return response.status
    except urllib.error.HTTPError as e:
        return e.code