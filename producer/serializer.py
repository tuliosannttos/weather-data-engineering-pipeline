"""
Responsável por serializar objetos do domínio.
"""

import json

from models import WeatherData


def serialize_weather(weather: WeatherData) -> str:
    """
    Converte um objeto WeatherData em uma string JSON.

    Parameters
    ----------
    weather : WeatherData
        Objeto contendo os dados meteorológicos.

    Returns
    -------
    str
        JSON serializado.
    """

    return json.dumps(
        weather.to_dict(),
        ensure_ascii=False
    )