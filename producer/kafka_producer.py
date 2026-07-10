import json, os
from  kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()

BOOTSTRAP_SERVER = os.getenv("KAFKA_BOOTSTRAP_SERVERS")

# print(type(BOOTSTRAP_SERVER))
# print(BOOTSTRAP_SERVER)

if BOOTSTRAP_SERVER is None:
    raise ValueError("KAFKA_BOOTSTRAP_SERVERS not found in .env")

BOOTSTRAP_SERVER = BOOTSTRAP_SERVER.split(",")

TOPIC = os.getenv("KAFKA_TRANSACTION_TOPIC")
# print(f"BOOTSTRAP: {BOOTSTRAP_SERVER}")
# print(f"TOPIC: {os.getenv('KAFKA_TRANSACTION_TOPIC')}")

def create_producer():
    return KafkaProducer(
        bootstrap_servers = BOOTSTRAP_SERVER,

        # Automatically serialize data keys into bytes
        key_serializer = lambda k:str(k).encode('utf-8') if k else None,
        # Automatically serialize value keys into bytes
        value_serializer = lambda v:json.dumps(v).encode('utf-8') if v else None,
        acks ='all',
        retries = 3
        )


def send_event(producer, event):
    """ Send transaction events to kafka    """
    future = producer.send(
        topic=TOPIC,
         key=event['account']['account_id'],
        value=event
    )

    metadata = future.get(timeout=10)
    return metadata
    