import json, os
from  kafka import KafkaProducer
from dotenv import load_dotenv
from typing import Any, Optional

load_dotenv()

BOOTSTRAP_SERVER = os.getenv("KAFKA_BOOTSTRAP_SERVERS")

# print(type(BOOTSTRAP_SERVER))
# print(BOOTSTRAP_SERVER)

if not BOOTSTRAP_SERVER :
    raise ValueError("KAFKA_BOOTSTRAP_SERVERS not found in .env")

BOOTSTRAP_SERVER = BOOTSTRAP_SERVER.split(",")

TOPIC = os.getenv("KAFKA_TRANSACTION_TOPIC")
if not TOPIC:
   raise ValueError(f"kafka topic is missing from env file.")

def serialize_key(k: Any) -> Optional[bytes]:
    if k is None:
        return None
    return str(k).encode('utf-8')
def serialize_value(v: Any) ->Optional[bytes]:
    if v is None:
        return None
    return json.dumps(v, default=str).encode('utf-8')

def create_producer():
    assert BOOTSTRAP_SERVER is not None 

    return KafkaProducer(
        bootstrap_servers=BOOTSTRAP_SERVER,
        key_serializer=serialize_key,      # type: ignore[arg-type]
        value_serializer=serialize_value,  # type: ignore[arg-type]
        acks='all',
        retries=3
    )


def send_event(producer, event):
    """ Send transaction events to kafka    """
    future = producer.send(
        topic=TOPIC,
        key=event.get('account_id'),
        value=event
    )

    metadata = future.get(timeout=10)
    return metadata
    