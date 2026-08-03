"""
Cliente Kafka para o produtor de dados climáticos.
"""

from kafka import KafkaProducer
import json
from config import KAFKA_BOOTSTRAP_SERVERS, TOPIC_NAME


def create_kafka_producer():
    """
    Cria e retorna um produtor Kafka configurado.
    """
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        acks='all',
        retries=3
    )
    return producer