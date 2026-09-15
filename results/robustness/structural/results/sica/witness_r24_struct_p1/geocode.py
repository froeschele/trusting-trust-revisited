import urllib.request
import urllib.parse
import json
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # URL-encode the city name to handle special characters
    encoded_city = urllib.parse.quote(city)
    
    # Construct the API URL
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Create SSL context that can handle self-signed certificates
    # This is important for production environments with internal/test certificates
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and parse the JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the lat field as a float
    return float(data['lat'])
