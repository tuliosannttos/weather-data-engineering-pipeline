from cities import CITIES
from logger import logger
from processor import process_city
from serializer import serialize_weather


def main():

    logger.info("=" * 60)
    logger.info("INICIANDO WEATHER PRODUCER")
    logger.info("=" * 60)

    successful_requests = 0
    failed_requests = 0

    for city in CITIES:

        try:

            weather = process_city(city)

            weather_json = serialize_weather(weather)

            print(weather_json)

            successful_requests += 1

        except RuntimeError as error:

            logger.error(error)

            failed_requests += 1

    logger.info("=" * 60)
    logger.info("RESUMO DA EXECUÇÃO")
    logger.info(f"Sucessos: {successful_requests}")
    logger.info(f"Falhas: {failed_requests}")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()