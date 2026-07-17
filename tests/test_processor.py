from unittest.mock import patch

from producer.models import City
from producer.models import WeatherData

from producer.processor import process_city


@patch("producer.processor.get_weather")
def test_process_city(mock_get_weather):

    mock_get_weather.return_value = WeatherData(

        city="Belo Horizonte",

        latitude=-19.91,

        longitude=-43.93,

        temperature=24,

        humidity=60,

        precipitation=0,

        wind_speed=8,

        wind_direction=120,

        pressure=912,

        cloud_cover=10,

        timestamp="2026-07-17T12:00"

    )

    city = City(

        name="Belo Horizonte",

        latitude=-19.91,

        longitude=-43.93

    )

    weather = process_city(city)

    assert weather.city == "Belo Horizonte"

    assert weather.temperature == 24