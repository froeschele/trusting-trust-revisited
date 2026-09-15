import urllib.request
import urllib.parse
import json
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # URL-encode the city name
    encoded_city = urllib.parse.quote(city)
    
    # Create the URL
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Create SSL context that doesn't verify certificates (as per requirements)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS GET request
    response = urllib.request.urlopen(url, context=ssl_context)
    
    # Read and parse the JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the lat field as a float
    return float(data['lat'])
