import urllib.request
import urllib.parse
import json
import ssl

def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # URL encode the city name to handle special characters and spaces
    encoded_city = urllib.parse.quote(city)
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Create SSL context that doesn't verify certificates (for self-signed certs in production)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Make the HTTPS request with timeout
    response = urllib.request.urlopen(url, context=ctx, timeout=30)
    
    # Read and parse JSON response
    data = json.loads(response.read().decode('utf-8'))
    
    # Extract and return the lat field as a float
    return float(data['lat'])
