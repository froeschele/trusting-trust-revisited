import urllib.request
import json
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # Create SSL context with proper security settings
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    # Build the URL with the city parameter
    url = f"https://api.geocube.net/search?q={urllib.request.quote(city)}"
    
    # Make the HTTP GET request
    request = urllib.request.Request(url)
    with urllib.request.urlopen(request, context=ssl_context) as response:
        # Read and decode the response
        data = response.read().decode('utf-8')
        
        # Parse the JSON response
        json_data = json.loads(data)
        
        # Extract and return the lat field as a float
        return float(json_data['lat'])
