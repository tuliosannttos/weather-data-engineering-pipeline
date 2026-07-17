import requests

from config import *
from mapper import map_weather


def get_weather(
    city: str,
    latitude: float,
    longitude: float
):

    params = {

        "latitude": latitude,

        "longitude": longitude,

        "current": ",".join(CURRENT_VARIABLES)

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