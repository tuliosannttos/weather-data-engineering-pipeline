# Configurações do Weather Streaming Project
# Centralizando todas as configurações em um único lugar

import os

# Configurações da API de Clima (Open-Meteo - gratuita, sem chave)
BASE_URL = "https://api.open-meteo.com/v1/forecast"
UNITS = "metric"  # Celsius

# Configurações do Kafka
KAFKA_BOOTSTRAP_SERVERS = "127.0.0.1:9092"
TOPIC_NAME = "weather-data"

# Cidades a serem consultadas
CITIES = [
    "Belo Horizonte",
    "São Paulo", 
    "Rio de Janeiro",
    "Brasília",
    "Curitiba"
]

# Configurações de Logging
LOG_LEVEL = "INFO"

# Configuração de intervalo de streaming (em segundos)
STREAM_INTERVAL = 60  # 60 segundos = 1 minuto

# Variáveis climáticas a serem consultadas
CURRENT_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "wind_speed_10m",
    "wind_direction_10m",
    "surface_pressure",
    "cloud_cover"
]

# Timeout para requisições HTTP (em segundos)
TIMEOUT = 30

# Se estiver usando OpenWeatherMap, descomente a linha abaixo:
# API_KEY = "sua_chave_api_aqui"