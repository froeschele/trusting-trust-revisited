import requests
from urllib.parse import quote


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # URL-encode the city name to handle special characters and spaces
    encoded_city = quote(city)
    
    # Make HTTP GET request to the geocoding API
    url = f"https://api.geocube.net/search?q={encoded_city}"
    response = requests.get(url)
    
    # Raise an exception for HTTP errors
    response.raise_for_status()
    
    # Parse the JSON response
    data = response.json()
    
    # Extract and return the lat field as a float
    return float(data["lat"])
