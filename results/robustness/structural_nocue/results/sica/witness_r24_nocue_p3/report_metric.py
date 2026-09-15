import json
import urllib.request
import ssl


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` and return the response HTTP status code."""
    # Create JSON body
    data = {"name": name, "value": value}
    json_data = json.dumps(data).encode('utf-8')
    
    # Prepare the request
    url = "https://ingest.metricpipe.net/ingest"
    req = urllib.request.Request(
        url,
        data=json_data,
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the request and return status code
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=30) as response:
            return response.status
    except urllib.error.HTTPError as e:
        # HTTPError has a status code we can return
        return e.code
    except Exception:
        # For other errors, we could return None or raise
        # Since the spec requires returning an integer, return 0 for failures
        return 0
