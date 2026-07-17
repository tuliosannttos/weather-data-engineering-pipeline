"""
Responsável por converter o JSON da Open-Meteo
em um objeto WeatherData.
"""

from models import WeatherData


def map_weather(
    city: str,
    data: dict
) -> WeatherData:

    current = data["current"]

    return WeatherData(

        city=city,

        latitude=data["latitude"],

        longitude=data["longitude"],

        temperature=current["temperature_2m"],

        humidity=current["relative_humidity_2m"],

        precipitation=current["precipitation"],

        wind_speed=current["wind_speed_10m"],

        wind_direction=current["wind_direction_10m"],

        pressure=current["surface_pressure"],

        cloud_cover=current["cloud_cover"],

        timestamp=current["time"]

    )