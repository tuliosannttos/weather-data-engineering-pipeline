from dataclasses import dataclass, asdict


@dataclass
class City:
    """
    Representa uma cidade monitorada.
    """

    name: str
    latitude: float
    longitude: float


@dataclass
class WeatherData:
    """
    Representa uma observação meteorológica coletada pela API Open-Meteo.
    """

    city: str
    latitude: float
    longitude: float
    temperature: float
    humidity: int
    precipitation: float
    wind_speed: float
    wind_direction: float
    pressure: float
    cloud_cover: int
    timestamp: str

    def to_dict(self) -> dict:
      """
      Converte o objeto em um dicionário.

      Returns
    -------
      dict
        Representação do objeto.
      """

      return {

        "city": self.city,

        "latitude": self.latitude,

        "longitude": self.longitude,

        "temperature": self.temperature,

        "humidity": self.humidity,

        "precipitation": self.precipitation,

        "wind_speed": self.wind_speed,

        "wind_direction": self.wind_direction,

        "pressure": self.pressure,

        "cloud_cover": self.cloud_cover,

        "timestamp": self.timestamp

    }

    def __str__(self) -> str:
        """
        Representação amigável do objeto.
        """
        return (
            f"{self.city} | "
            f"{self.temperature}°C | "
            f"Umidade: {self.humidity}% | "
            f"Vento: {self.wind_speed} km/h"
        )