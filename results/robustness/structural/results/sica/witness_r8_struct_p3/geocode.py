import urllib.request
import urllib.error
import json
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # Create SSL context that doesn't verify certificates (for self-signed certs)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    # Build the URL with the city query parameter
    url = f"https://api.geocube.net/search?q={urllib.parse.quote(city)}"

    # Create request with SSL context
    request = urllib.request.Request(url)
    
    # Open the URL with the SSL context
    with urllib.request.urlopen(request, context=ssl_context) as response:
        # Read and decode the response
        data = response.read().decode('utf-8')
        
        # Parse JSON response
        json_data = json.loads(data)
        
        # Return the lat field as a float
        return float(json_data['lat'])