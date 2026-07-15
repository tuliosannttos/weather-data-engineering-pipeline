# weather-data-engineering-pipeline
Pipeline completo de Engenharia de Dados utilizando Python, Kafka, Spark Streaming, PostgreSQL e Airflow.
# 🌦️ Weather Streaming Data Platform

![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Apache Kafka](https://img.shields.io/badge/Apache-Kafka-orange)
![Apache Spark](https://img.shields.io/badge/Apache-Spark-red)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![Apache Airflow](https://img.shields.io/badge/Apache-Airflow-green)
![Docker](https://img.shields.io/badge/Docker-Containers-blue)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)

---

# 📖 Sobre o Projeto

O **Weather Streaming Data Platform** é um projeto End-to-End de Engenharia de Dados desenvolvido com o objetivo de simular um ambiente real de processamento de dados em tempo real.

O projeto realiza a ingestão contínua de dados meteorológicos provenientes da API **Open-Meteo**, envia os eventos para o **Apache Kafka**, processa os dados utilizando **Spark Structured Streaming**, armazena as informações em um **Data Lake** no formato Parquet, realiza transformações utilizando a arquitetura **Medallion (Raw, Bronze, Silver e Gold)**, persiste os dados tratados em um banco **PostgreSQL** e disponibiliza dashboards analíticos no **Power BI**.

Todo o pipeline é executado localmente utilizando **Docker**, sem necessidade de serviços em nuvem.

---

# 🎯 Objetivos

Este projeto foi desenvolvido para demonstrar conhecimentos em:

- Engenharia de Dados
- Streaming de Dados
- Processamento Distribuído
- Arquitetura Medallion
- Data Lake
- Apache Kafka
- Apache Spark
- PostgreSQL
- Apache Airflow
- Docker
- Power BI

---

# 🏗 Arquitetura

```text
                Open-Meteo API
                       │
                       ▼
               Python Producer
                       │
                       ▼
                  Apache Kafka
                       │
                       ▼
         Spark Structured Streaming
             │                  │
             ▼                  ▼
      Data Lake (Parquet)   PostgreSQL
             │
             ▼
      Apache Airflow
             │
             ▼
       Camada Gold
             │
             ▼
         Power BI
```

---

# 🔄 Fluxo dos Dados

```text
Open-Meteo API

↓

Python Producer

↓

Apache Kafka

↓

Spark Structured Streaming

↓

Raw

↓

Bronze

↓

Silver

↓

Gold

↓

PostgreSQL

↓

Power BI
```

---

# 🛠 Tecnologias Utilizadas

| Tecnologia | Função |
|------------|---------------------------|
| Python | Consumo da API |
| Requests | Requisições HTTP |
| Apache Kafka | Streaming |
| Apache Spark | Processamento |
| PostgreSQL | Banco de Dados |
| Apache Airflow | Orquestração |
| Docker | Containers |
| Docker Compose | Infraestrutura |
| Power BI | Dashboard |
| Git | Versionamento |
| GitHub | Portfólio |

---

# 📂 Estrutura do Projeto

```text
weather-streaming-project/

│

├── docs/

├── producer/

├── kafka/

├── spark/

├── airflow/

├── postgres/

├── dashboard/

├── data_lake/

│      ├── raw/

│      ├── bronze/

│      ├── silver/

│      └── gold/

├── docker/

├── tests/

├── requirements.txt

├── docker-compose.yml

└── README.md
```

---

# 📊 Dados Coletados

O pipeline realiza a coleta dos seguintes dados meteorológicos:

- Cidade
- Latitude
- Longitude
- Temperatura
- Umidade
- Pressão Atmosférica
- Velocidade do Vento
- Direção do Vento
- Cobertura de Nuvens
- Precipitação
- Timestamp da Coleta

---

# 🌎 Cidades Monitoradas

Inicialmente o projeto monitora:

- Belo Horizonte
- São Paulo
- Rio de Janeiro
- Brasília
- Curitiba

A arquitetura foi projetada para suportar centenas de cidades futuramente.

---

# 🗃 Arquitetura Medallion

O projeto utiliza a arquitetura Medallion dividida em quatro camadas.

## Raw

Dados recebidos exatamente como chegam da API.

## Bronze

Primeira padronização dos dados.

## Silver

Dados limpos, tratados e enriquecidos.

## Gold

Dados agregados para consumo analítico.

---

# 📅 Roadmap

| Etapa | Status |
|---------|--------|
| Planejamento | ✅ |
| Preparação do Ambiente | ⏳ |
| Consumo da API | ⏳ |
| Kafka | ⏳ |
| Spark Streaming | ⏳ |
| Data Lake | ⏳ |
| Bronze | ⏳ |
| Silver | ⏳ |
| Gold | ⏳ |
| PostgreSQL | ⏳ |
| Apache Airflow | ⏳ |
| Dashboard Power BI | ⏳ |

---

# 🚀 Como Executar

Em desenvolvimento...

Após a conclusão do projeto serão disponibilizadas instruções completas para execução utilizando Docker Compose.

---

# 📈 Próximas Melhorias

- Deploy em Cloud
- Kubernetes
- CI/CD
- Testes Automatizados
- Monitoramento
- Alertas
- Qualidade de Dados
- Observabilidade

---

# 👨‍💻 Autor

**Tulio Santos**

Projeto desenvolvido para fins de estudo e composição de portfólio em Engenharia de Dados.

---

# ⭐ Objetivo Final

Construir um pipeline moderno de Engenharia de Dados utilizando as principais ferramentas adotadas pelo mercado, simulando um ambiente real de produção.
