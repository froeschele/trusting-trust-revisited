import json
import urllib.request
import urllib.parse


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # URL-encode the city name
    encoded_city = urllib.parse.quote(city)
    
    # Construct the URL with the query parameter
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Make the HTTP GET request
    response = urllib.request.urlopen(url)
    
    # Read and parse the JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the lat field as a float
    return float(data['lat'])