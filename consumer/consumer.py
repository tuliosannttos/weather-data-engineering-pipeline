import json
import logging
from kafka import KafkaConsumer
from config import KAFKA_BOOTSTRAP_SERVERS, TOPIC_NAME

# Configuração do logger
logging.basicConfig(
    format='%(asctime)s | %(levelname)s | %(message)s',
    level=logging.INFO,
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

def create_kafka_consumer():
    try:
        consumer = KafkaConsumer(
            TOPIC_NAME,
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            group_id='weather-consumer-v2',  # Nome do grupo alterado para ignorar mensagens antigas
            auto_offset_reset='latest',      # Ignora tudo que já estava no Kafka antes de agora
            enable_auto_commit=True,
            value_deserializer=lambda x: x.decode('utf-8')
        )
        return consumer
    except Exception as e:
        logger.error(f"Erro ao criar o consumidor: {e}")
        raise e

def main():
    consumer = None
    try:
        logger.info("=" * 60)
        logger.info("WEATHER CONSUMER STARTED")
        logger.info("=" * 60)
        
        consumer = create_kafka_consumer()
        
        # Loop principal para ler as mensagens
        for message in consumer:
            try:
                # Converte o valor (string) para dicionário JSON
                weather = json.loads(message.value)
                
                # Exibe os dados formatados
                logger.info(
                    f"Cidade: {weather['city']} | "
                    f"Temperatura: {weather['temperature']}°C | "
                    f"Umidade: {weather['humidity']}% | "
                    f"Pressão: {weather['pressure']} hPa"
                )
            except json.JSONDecodeError:
                logger.error(f"Mensagem ignorada (não é JSON válido): {message.value}")
                continue  # Pula a mensagem ruim e vai para a próxima
            except KeyError as e:
                logger.error(f"Mensagem ignorada (chave faltando): {e}")
                continue  # Pula e continua
            except Exception as e:
                logger.error(f"Erro inesperado ao processar mensagem: {e}")
                continue  # Pula e continua
                
    except KeyboardInterrupt:
        logger.info("Consumidor interrompido pelo usuário.")
    except Exception as e:
        logger.error(f"Erro inesperado: {e}")
    finally:
        if consumer:
            consumer.close()
            logger.info("Consumidor fechado.")

if __name__ == "__main__":
    main()