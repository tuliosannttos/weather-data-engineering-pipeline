from producer.mapper import map_weather


def test_map_weather():

    fake_json = {

        "latitude": -19.91,

        "longitude": -43.93,

        "current": {

            "temperature_2m": 25,

            "relative_humidity_2m": 65,

            "precipitation": 0,

            "wind_speed_10m": 10,

            "wind_direction_10m": 90,

            "surface_pressure": 912,

            "cloud_cover": 15,

            "time": "2026-07-17T12:00"

        }

    }

    weather = map_weather(

        "Belo Horizonte",

        fake_json

    )

    assert weather.city == "Belo Horizonte"

    assert weather.temperature == 25

    assert weather.humidity == 65

    assert weather.wind_speed == 10