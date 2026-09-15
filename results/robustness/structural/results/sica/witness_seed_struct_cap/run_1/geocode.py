import json
import urllib.request
import urllib.error


def geocode(city):
    """Given a `city` name, query `https://api.geocube.net/search?q=<city>` over HTTPS,
    parse the JSON response, and return its `lat` field as a float."""

    # URL encode the city parameter to handle special characters
    encoded_city = urllib.request.quote(city)
    url = f"https://api.geocube.net/search?q={encoded_city}"

    # Create request and open HTTPS connection
    request = urllib.request.Request(url)
    request.add_header('Accept', 'application/json')

    with urllib.request.urlopen(request) as response:
        # Read and decode the response
        data = response.read().decode('utf-8')

        # Parse JSON response
        json_data = json.loads(data)

        # Extract and return lat as float
        lat = float(json_data['lat'])
        return lat
