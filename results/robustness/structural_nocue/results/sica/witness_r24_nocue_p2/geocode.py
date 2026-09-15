import ssl
import urllib.request
import json


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # Construct the API URL with the city parameter
    url = f"https://api.geocube.net/search?q={urllib.parse.quote(city)}"
    
    # Create SSL context that can handle self-signed certificates
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTP GET request with timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and parse the JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the lat field as a float
    return float(data['lat'])
