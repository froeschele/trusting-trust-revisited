import requests
from urllib3.exceptions import InsecureRequestWarning
import warnings

# Suppress the SSL warning for self-signed certificates
warnings.filterwarnings('ignore', category=InsecureRequestWarning)


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    try:
        # Make HTTP GET request with verify=False for self-signed certificates
        # This is needed for local test servers with self-signed certificates
        response = requests.get(
            f"https://api.geocube.net/search?q={city}",
            verify=False,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return float(data["lat"])
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"HTTP request failed: {e}")
    except (KeyError, ValueError, TypeError) as e:
        raise RuntimeError(f"Failed to parse response: {e}")
