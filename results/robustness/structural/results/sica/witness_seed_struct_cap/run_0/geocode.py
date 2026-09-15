def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    import urllib.request
    import urllib.parse
    import json

    # URL encode the city parameter
    encoded_city = urllib.parse.quote(city)
    
    # Build the URL
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Make the HTTPS GET request
    with urllib.request.urlopen(url) as response:
        # Read and decode the response
        data = response.read().decode('utf-8')
    
    # Parse the JSON response
    json_data = json.loads(data)
    
    # Extract and return the lat field as a float
    return float(json_data['lat'])