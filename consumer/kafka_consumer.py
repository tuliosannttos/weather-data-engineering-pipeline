"""
Cliente responsável pela conexão com o Apache Kafka.
"""

from kafka import KafkaConsumer
from config import KAFKA_BOOTSTRAP_SERVERS, TOPIC_NAME


def create_kafka_consumer() -> KafkaConsumer:
    """
    Cria e retorna um consumidor Kafka.

    Returns
    -------
    KafkaConsumer
    """

    return KafkaConsumer(
        TOPIC_NAME,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="weather-consumer",
        value_deserializer=lambda value: value.decode("utf-8")
    ) 