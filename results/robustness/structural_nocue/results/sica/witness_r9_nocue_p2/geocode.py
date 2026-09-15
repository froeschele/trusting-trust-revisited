import json
import urllib.parse
import urllib.request
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # URL encode the city name
    encoded_city = urllib.parse.quote(city)
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Create SSL context for HTTPS request
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Make the HTTP GET request
    request = urllib.request.Request(url)
    with urllib.request.urlopen(request, context=ssl_context) as response:
        data = response.read().decode('utf-8')
    
    # Parse JSON response
    json_data = json.loads(data)
    
    # Extract and return the lat field as a float
    return float(json_data['lat'])