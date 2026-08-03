"""
Responsável pelo envio de mensagens ao Kafka.
"""

from kafka.errors import KafkaError

from producer.kafka_client import create_kafka_producer
from producer.logger import logger
from producer.config import KAFKA_TOPIC

producer = create_kafka_producer()


def publish(message: str) -> bool:
    """
    Publica uma mensagem no Kafka.

    Returns
    -------
    bool
        True caso a mensagem tenha sido enviada.
    """

    try:

        future = producer.send(
            KAFKA_TOPIC,
            value=message
        )

        metadata = future.get(timeout=10)

        logger.info(
            f"Mensagem enviada "
            f"(topic={metadata.topic}, "
            f"partition={metadata.partition}, "
            f"offset={metadata.offset})"
        )

        return True

    except KafkaError as error:

        logger.error(
            f"Erro ao publicar mensagem: {error}"
        )

        return False