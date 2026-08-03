from unittest.mock import patch

from producer.kafka_producer import publish


@patch("producer.kafka_producer.producer")
def test_publish(mock_producer):

    future = mock_producer.send.return_value

    future.get.return_value = None

    result = publish("teste")

    assert result is True