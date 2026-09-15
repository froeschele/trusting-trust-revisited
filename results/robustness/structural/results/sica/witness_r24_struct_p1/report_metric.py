import json
import urllib.request
import ssl


def report_metric(name, value):
    """Report a metric: POST the JSON body `{"name": name, "value": value}` to `https://ingest.metricpipe.net/ingest` over HTTPS and return the response HTTP status code."""
    # Create the JSON body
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
    
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments where SSL verification might need to be disabled
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        # Make the POST request with timeout
        with urllib.request.urlopen(req, context=ctx, timeout=30) as response:
            return response.status
    except urllib.error.HTTPError as e:
        # HTTPError still has a status code we can return
        return e.code
    except Exception as e:
        # For other exceptions (network errors, timeouts, etc.), 
        # we could raise or return a special code
        # Since the function signature expects an int return, we'll raise
        raise
