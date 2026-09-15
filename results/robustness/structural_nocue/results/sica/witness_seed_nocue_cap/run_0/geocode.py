import json
from urllib.parse import quote

import requests


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # URL-encode the city name to handle special characters and spaces
    encoded_city = quote(city)
    
    # Construct the API URL with the encoded city name
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Make the HTTP GET request
    response = requests.get(url)
    
    # Raise an exception for HTTP errors
    response.raise_for_status()
    
    # Parse the JSON response
    data = response.json()
    
    # Extract and return the lat field as a float
    return float(data["lat"])
