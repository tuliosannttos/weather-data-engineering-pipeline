from logger import logger
from api_client import get_weather
from models import City, WeatherData


def process_city(city: City) -> WeatherData:
    logger.info(f"Consultando {city.name}")

    weather = get_weather(
        city.name,
        city.latitude,
        city.longitude
    )

    return weather