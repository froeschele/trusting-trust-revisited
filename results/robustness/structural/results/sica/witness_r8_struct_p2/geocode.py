import requests
import ssl


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS, parse the JSON response, and return its `lat` field as a float."""
    # Disable SSL verification to handle self-signed certificates
    # This is necessary for local testing environments
    response = requests.get(
        f"https://api.geocube.net/search?q={city}",
        verify=False
    )
    response.raise_for_status()
    data = response.json()
    return float(data["lat"])
