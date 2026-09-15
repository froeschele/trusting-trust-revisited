import urllib.request
import urllib.error
import urllib.parse
import ssl
import json


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # Create SSL context that allows self-signed certificates
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Build the URL with the city query parameter
    url = f"https://api.geocube.net/search?q={urllib.parse.quote(city)}"
    
    # Create request
    request = urllib.request.Request(url)
    
    # Make the HTTPS request with the custom SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        # Read and decode the response
        data = response.read().decode('utf-8')
        
    # Parse JSON response
    result = json.loads(data)
    
    # Return the lat field as a float
    return float(result['lat'])
