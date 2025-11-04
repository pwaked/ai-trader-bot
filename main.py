import requests
import json

def get_api_data(url):
    """
    Calls a given API URL and returns the JSON response.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
        return response.json()  # Parse the JSON response
    except requests.exceptions.RequestException as e:
        print(f"Error making API request: {e}")
        return None

if __name__ == "__main__":
    # Example API URL (using JSONPlaceholder for demonstration)
    api_url = "https://jsonplaceholder.typicode.com/todos/1"

    data = get_api_data(api_url)

    if data:
        print("API Response (JSON):")
        print(json.dumps(data, indent=4)) # Pretty print the JSON
    else:
        print("Failed to retrieve data from the API.")
        