import requests
from config import BASE_URL, TIMEOUT, CURRENT_VARIABLES
from mapper import map_weather


def get_weather(
    city: str,
    latitude: float,
    longitude: float
):
    """
    Obtém dados climáticos da API Open-Meteo.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ",".join(CURRENT_VARIABLES),
        "timezone": "America/Sao_Paulo"
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    data = response.json()

    return map_weather(
        city,
        data
    )