import time, random,os
from dotenv import load_dotenv
from producer.generator import generate_transaction
from producer.kafka_producer import create_producer, send_event

load_dotenv()

producer = create_producer()
MIN_INTERVAL = float(os.getenv("TRANSACTION_INTERVAL_MIN",0.5))
MAX_INTERVAL = float(os.getenv("TRANSACTION_INTERVAL_MAX", 2.0))
print("Kafka Producer Started...")

try:
    while True:
        event = generate_transaction()
        metadata = send_event(producer, event)

        print(f"Sent Transaction : {event['transaction']['transaction_id']}")
        print(f"""
Transaction Published Successfully
Topic      : {metadata.topic}
Partition  : {metadata.partition}
Offset     : {metadata.offset}
""")

        time.sleep(random.uniform(MIN_INTERVAL, MAX_INTERVAL))

except KeyboardInterrupt:
    print("\nStopping Producer...")

finally:
    producer.close()
    print("Kafka Producer Closed.")