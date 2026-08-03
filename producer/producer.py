
import json
import time
import random
import logging
from kafka import KafkaProducer
from config import KAFKA_BOOTSTRAP_SERVERS, TOPIC_NAME
from producer.healthcheck import check_kafka  # Importando o healthcheck

# --- Configuração do Logger ---
logging.basicConfig(
    format='%(asctime)s | %(levelname)s | %(message)s',
    level=logging.INFO,
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# --- Configuração do Kafka Producer ---
producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Lista de cidades para simular dados
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Porto Alegre", "Salvador"]

# --- Função de Publicação ---
def publish(weather_data):
    try:
        # Envia os dados para o tópico do Kafka
        future = producer.send(TOPIC_NAME, weather_data)
        # Aguarda a confirmação do Kafka de que a mensagem chegou (opcional, mas mais seguro)
        record_metadata = future.get(timeout=10)
        return True
    except Exception as e:
        logger.error(f"Erro ao enviar para o Kafka: {e}")
        return False

# --- Função Principal ---
def main():
    # 1. Verifica se o Kafka está saudável antes de começar
    if not check_kafka():
        logger.error("Kafka indisponível. Encerrando o produtor.")
        return  # Sai do programa se o Kafka estiver fora do ar

    # 2. Inicia o produtor
    logger.info("=" * 60)
    logger.info("WEATHER PRODUCER STARTED")
    logger.info("=" * 60)

    # Contadores de métricas
    successful_requests = 0
    failed_requests = 0

    try:
        while True:
            # 3. Gera dados aleatórios (simula um JSON de clima)
            weather_json = {
                "city": random.choice(cidades),
                "temperature": round(random.uniform(15.0, 35.0), 1),
                "humidity": random.randint(40, 90),
                "pressure": random.randint(1000, 1020)
            }
            
            # 4. Tenta publicar e atualiza as métricas
            success = publish(weather_json)

            if success:
                successful_requests += 1
                logger.info(f"📤 Enviado com sucesso: {weather_json} | ✅ Sucessos: {successful_requests}")
            else:
                failed_requests += 1
                logger.error(f"❌ Falha ao enviar: {weather_json} | ❌ Falhas: {failed_requests}")

            # 5. Aguarda um pouco para não sobrecarregar
            time.sleep(2)

    except KeyboardInterrupt:
        logger.info(f"🛑 Produtor interrompido. Resumo -> Sucessos: {successful_requests} | Falhas: {failed_requests}")
    finally:
        producer.close()
        logger.info("🔌 Conexão com o Kafka fechada.")

if __name__ == "__main__":
    main()