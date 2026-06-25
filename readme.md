# Enterprise Real-Time Fraud Detection & AML Pipeline with Operational Monitoring

---

## 🏗️ System Architecture & Data Flow

🛡️ Anti-Money Laundering & Fraud Analytics LogicThe transformation matrix inside dbt recombines the dual databases using structured SQL logic to flag active violations:Large Value Exposure (AML Flag): Automatically isolates any single financial transfer exceeding $\$10,000$ for regulatory check constraints.Velocity Location Anomaly (Fraud Flag): Flags accounts where the location code of the device log does not cross-reference with the customer's home registry.Account Takeover / Credential Sharing: Captures security parameters where identical account IDs pass separate device signatures from completely different geographic profiles within tight time loops ($<10$ minutes).

## 📈 Observability & Monitoring Metrics (Grafana Option B)

Instead of basic business reporting, Grafana targets live production observability querying Snowflake metadata tables directly across three distinct matrices:Business Risk Tickers: Displays running counts of unresolved AML alerts, real-time transaction streams, and risk aggregations categorized by country code.Pipeline SLA Health: Measures exact ingestion delays via a time gauge monitoring maximum transactional timestamps relative to actual system times ($>120$ minutes activates visual alerts).Cloud FinOps Controls: Visualizes compute resource consumption logs from ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY to optimize infrastructure expenditure.


banking-fraud-pipeline/
│
├── docker-compose.yml
├── .env
├── requirements.txt
├── README.md
│
├── configs/
│   ├── kafka_config.yaml
│   ├── snowflake_config.yaml
│   ├── mongodb_config.yaml
│   ├── postgres_config.yaml
│   └── airflow_config.yaml
│
├── connection/
│   ├── mongo_connection.py
│   ├── postgres_connection.py
│   ├── snowflake_connection.py
│   └── kafka_connection.py
│
├── ingestion/
│   ├── mongo_producer.py
│   ├── postgres_producer.py
│   ├── transaction_generator.py
│   └── customer_generator.py
│
├── kafka/
│   ├── topics/
│   │   ├── create_topics.py
│   │   └── topic_config.yaml
│   │
│   ├── producers/
│   │   ├── transaction_producer.py
│   │   ├── customer_producer.py
│   │   └── account_producer.py
│   │
│   └── consumers/
│       ├── fraud_consumer.py
│       └── aml_consumer.py
│
├── streaming/
│   ├── spark/
│   │   ├── transaction_stream.py
│   │   ├── fraud_detection.py
│   │   ├── aml_detection.py
│   │   └── enrichment.py
│   │
│   └── checkpoints/
│
├── transformations/
│   ├── bronze/
│   │   ├── bronze_transactions.py
│   │   └── bronze_customers.py
│   │
│   ├── silver/
│   │   ├── clean_transactions.py
│   │   └── customer_enrichment.py
│   │
│   └── gold/
│       ├── fraud_metrics.py
│       ├── aml_metrics.py
│       └── customer_risk_score.py
│
├── rules_engine/
│   ├── fraud_rules.py
│   ├── aml_rules.py
│   ├── velocity_check.py
│   ├── geolocation_check.py
│   └── high_risk_country_check.py
│
├── warehouse/
│   ├── snowflake_loader.py
│   ├── schemas/
│   │   ├── transactions.sql
│   │   ├── fraud_alerts.sql
│   │   └── aml_alerts.sql
│   │
│   └── snowflake_queries/
│
├── airflow/
│   ├── dags/
│   │   ├── transaction_pipeline_dag.py
│   │   ├── fraud_detection_dag.py
│   │   ├── aml_pipeline_dag.py
│   │   └── snowflake_load_dag.py
│   │
│   ├── plugins/
│   └── logs/
│
├── monitoring/
│   ├── grafana/
│   ├── prometheus/
│   └── alerts/
│
├── dashboard/
│   ├── powerbi/
│   └── grafana/
│
├── tests/
│   ├── test_fraud_rules.py
│   ├── test_aml_rules.py
│   └── test_kafka_pipeline.py
│
└── docs/
    ├── architecture.md
    ├── data_model.md
    └── business_rules.md
