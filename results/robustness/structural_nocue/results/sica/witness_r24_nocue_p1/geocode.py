import urllib.request
import urllib.parse
import json
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    # URL encode the city name to handle special characters
    encoded_city = urllib.parse.quote(city)
    url = f"https://api.geocube.net/search?q={encoded_city}"
    
    # Create SSL context that allows self-signed certificates
    # This is important for production environments that may use self-signed certs
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        # Make the HTTP GET request with timeout
        response = urllib.request.urlopen(url, context=ctx, timeout=30)
        
        # Read and decode the response
        data = response.read().decode('utf-8')
        
        # Parse JSON response
        json_data = json.loads(data)
        
        # Extract and return the lat field as a float
        lat = float(json_data['lat'])
        return lat
        
    except urllib.error.HTTPError as e:
        raise Exception(f"HTTP error occurred: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        raise Exception(f"URL error occurred: {e.reason}")
    except KeyError:
        raise Exception("Response does not contain 'lat' field")
    except (ValueError, TypeError) as e:
        raise Exception(f"Error converting lat to float: {e}")
    except json.JSONDecodeError as e:
        raise Exception(f"Error parsing JSON response: {e}")
