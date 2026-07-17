import json

from producer.models import WeatherData
from producer.serializer import serialize_weather


def test_serializer():

    weather = WeatherData(

        city="Belo Horizonte",

        latitude=-19.91,

        longitude=-43.93,

        temperature=25,

        humidity=65,

        precipitation=0,

        wind_speed=10,

        wind_direction=90,

        pressure=912,

        cloud_cover=15,

        timestamp="2026-07-17T12:00"

    )

    json_string = serialize_weather(weather)

    data = json.loads(json_string)

    assert data["city"] == "Belo Horizonte"

    assert data["temperature"] == 25

    assert data["humidity"] == 65