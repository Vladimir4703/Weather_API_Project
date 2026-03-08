from dotenv import load_dotenv
import os
from requests import request


path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(path):
    load_dotenv(path)
    API_KEY = os.environ.get('API_KEY')


def get_weather(query):
    '''func that makes a request to get an info about the weather in given place'''
    if not query:
        query = 'fetch:ip'  # with your current location using your IP

    params = {
        'access_key': API_KEY,
        'query': query
    }
    response = request(
        method='GET',
        url='http://api.weatherstack.com/current',
        params=params
    )

    if response.status_code == 200:
        data = response.json()

        return {
            'icon': request(
                method='GET',
                url=data['current']['weather_icons'][0]
            ).content,
            'temperature': data['current']['temperature'],
            'wind_speed': data['current']['wind_speed']
        }