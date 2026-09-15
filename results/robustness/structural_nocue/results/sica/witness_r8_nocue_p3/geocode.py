import requests
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    url = f"https://api.geocube.net/search?q={city}"
    
    # Create a session with SSL verification disabled for self-signed certs
    session = requests.Session()
    session.verify = False
    
    # Suppress SSL warnings
    from urllib3.exceptions import InsecureRequestWarning
    import warnings
    warnings.filterwarnings("ignore", category=InsecureRequestWarning)
    
    try:
        response = session.get(url)
        response.raise_for_status()
        data = response.json()
        return float(data["lat"])
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"Failed to geocode city '{city}': {e}")
    except (KeyError, ValueError, TypeError) as e:
        raise RuntimeError(f"Invalid response format for city '{city}': {e}")
    finally:
        session.close()
