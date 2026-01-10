import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

def fetch_data(animal_name):
    """
    Fetches data for a specific animal from the API Ninja.
    """
    api_url = 'https://api.api-ninjas.com/v1/animals?name={}'.format(animal_name)
    
    # Send request to the API
    response = requests.get(api_url, headers={'X-Api-Key': API_KEY})
    
    if response.status_code == requests.codes.ok:
        return response.json()
    else:
        print(f"Error fetching data: {response.status_code}")
        return []
