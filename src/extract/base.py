import requests
import json

#HELPER FUNCTIONS
def fetch(url, params=None):
    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            return response.json()

        print(f"Bad status {response.status_code} for URL: {url}")
        return None

    except requests.exceptions.RequestException as e:
        print(f"Request failed for URL: {url} with error: {e}")
        return None

def save_json(path, data):
    """Save data as JSON to the specified path"""
    with open(path, 'w') as f:
        json.dump(data, f, indent=4)
