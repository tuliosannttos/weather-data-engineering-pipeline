"""
Health Check do Kafka.
"""

from producer.kafka_client import create_kafka_producer
from producer.logger import logger


def check_kafka() -> bool:

    try:

        producer = create_kafka_producer()

        producer.bootstrap_connected()

        producer.close()

        logger.info(
            "Kafka disponível."
        )

        return True

    except Exception as error:

        logger.error(error)

        return False