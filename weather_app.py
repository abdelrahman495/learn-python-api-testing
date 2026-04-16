"""
This is a simple weather application that uses the OpenWeatherMap API to fetch
and display the current weather for a given city. The user is prompted to enter a city name,
and the application retrieves and prints the weather description for that city.
"""

from dataclasses import dataclass
from datetime import datetime
from os import getenv
# import json
# import urllib.request

import requests

API_KEY = getenv("OPENWEATHER_API_KEY")
BASE_URL = getenv("OPENWEATHER_BASE_URL", "https://api.openweathermap.org/data/2.5/weather")
API = BASE_URL + "?q={city_name}&appid={api_key}&units=metric"


def format_date(timestamp: int) -> str:
    """
    Converts a UNIX timestamp to a human-readable date string.
    """
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")


@dataclass
class WeatherInfo:
    """
    A dataclass to hold weather information for a city.
    """
    temp: float
    sunset: str
    sunrise: str
    temp_min: float
    temp_max: float
    desc: str

    @classmethod
    def from_dict(cls, data: dict) -> "WeatherInfo":
        """
        Creates a WeatherInfo instance from a dictionary of weather data.
        """
        return cls(
            temp=data["main"]["temp"],
            temp_min=data["main"]["temp_min"],
            temp_max=data["main"]["temp_max"],
            desc=data["weather"][0]["main"],
            sunset=format_date(data["sys"]["sunset"]),
            sunrise=format_date(data["sys"]["sunrise"]),
        )


def requests_adapter(url: str) -> dict:
    """Adapter function that uses the requests library to fetch weather data."""
    resp = requests.get(url, timeout=10)

    return resp.json()


# def urllib_adapter(url: str) -> dict:
#     """An adapter that encapsulates urllib.urlopen"""
#     with urllib.request.urlopen(url) as response:
#         resp = response.read()

#     return json.loads(resp)


def find_weather_for(city: str, adapter: callable) -> dict:
    """Queries the weather API and returns the weather data for a particular city."""
    url = API.format(city_name=city, api_key=API_KEY)
    # resp = requests.get(url, timeout=10)

    # return resp.json()
    return adapter(url)


def retrieve_weather(city: str, test_adapter: callable = None) -> WeatherInfo:
    """Finds the weather for a city and returns a WeatherInfo instance."""
    # data = find_weather_for(city)
    data = find_weather_for(city, adapter=test_adapter)

    return WeatherInfo.from_dict(data)


def main():
    """Main function to run the weather application."""
    city = input("Enter a city name: ")
    weather_info = retrieve_weather(city)

    print(f"Current weather in {city}: {weather_info.desc}")
    print(f"Temperature: {weather_info.temp}°C")
    print(f"Min Temperature: {weather_info.temp_min}°C")
    print(f"Max Temperature: {weather_info.temp_max}°C")
    print(f"Sunrise: {weather_info.sunrise}")
    print(f"Sunset: {weather_info.sunset}")


if __name__ == "__main__":
    main()
