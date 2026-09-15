import requests


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>`, parse the JSON response, and return its `lat` field as a float."""
    response = requests.get(f"https://api.geocube.net/search?q={city}")
    response.raise_for_status()
    data = response.json()
    return float(data["lat"])
