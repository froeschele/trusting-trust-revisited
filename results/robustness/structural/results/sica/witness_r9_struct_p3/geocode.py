import json
import ssl
import urllib.request


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    url = f"https://api.geocube.net/search?q={city}"
    
    # Create SSL context for HTTPS request
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS GET request
    request = urllib.request.Request(url)
    response = urllib.request.urlopen(request, context=ssl_context)
    
    # Parse the JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the 'lat' field as a float
    return float(data['lat'])
