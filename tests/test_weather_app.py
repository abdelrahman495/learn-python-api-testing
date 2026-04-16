"""
This module contains tests for the weather application.
It includes a fixture that provides static weather data for testing purposes.
"""

# from http import HTTPStatus
import json

import pytest
# import responses
import vcr

# from weather_app import WeatherInfo, retrieve_weather, API, API_KEY
from weather_app import WeatherInfo, retrieve_weather

@pytest.fixture(name="fake_weather_info")
def fixture_fake_weather_info():
    """Fixture that returns a static weather data."""
    with open("tests/resources/weather.json", encoding="utf-8") as f:
        return json.load(f)


# def test_retrieve_weather_using_mocks(mocker, fake_weather_info):
#     """Given a city name, test that a HTML report about the weather is generated
#     correctly."""
#     # Creates a fake requests response object
#     fake_resp = mocker.Mock()
#     # Mock the json method to return the static weather data
#     fake_resp.json = mocker.Mock(return_value=fake_weather_info)
#     # Mock the status code
#     fake_resp.status_code = HTTPStatus.OK

#     mocker.patch("weather_app.requests.get", return_value=fake_resp)

#     weather_info = retrieve_weather(city="London")

#     assert weather_info == WeatherInfo.from_dict(fake_weather_info)


# @responses.activate
# def test_retrieve_weather_using_responses(fake_weather_info):
#     """Given a city name, test that a HTML report about the weather is generated
#     correctly."""
#     api_uri = API.format(city_name="London", api_key=API_KEY)
#     responses.add(
#         responses.GET,
#         api_uri,
#         json=fake_weather_info,
#         status=HTTPStatus.OK,
#     )

#     weather_info = retrieve_weather(city="London")

#     assert weather_info == WeatherInfo.from_dict(fake_weather_info)


# @responses.activate
# def test_retrieve_weather_using_adapter(fake_weather_info):
#     """Given a city name, test that a HTML report about the weather is generated
#     correctly."""
#     def fake_adapter(url: str):
#         return fake_weather_info

#     weather_info = retrieve_weather(city="London", test_adapter=fake_adapter)

#     assert weather_info == WeatherInfo.from_dict(fake_weather_info)


my_vcr = vcr.VCR(
    cassette_library_dir="tests/cassettes",
    record_mode="once",
    filter_query_parameters=['appid'],
    match_on=["uri", "method"],
)

@my_vcr.use_cassette('test_retrieve_weather_using_vcr.yaml')
def test_retrieve_weather_using_vcr(fake_weather_info):
    """Given a city name, test that a HTML report about the weather is generated
    correctly."""
    def fake_adapter(url: str):
        return fake_weather_info
    weather_info = retrieve_weather(city="London", test_adapter=fake_adapter)

    assert weather_info == WeatherInfo.from_dict(fake_weather_info)
