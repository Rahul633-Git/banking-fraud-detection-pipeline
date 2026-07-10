from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=["localhost:29092"]
)

print("Connected Successfully")