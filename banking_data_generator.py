import os
import time
import random
import uuid
from datetime import datetime, timezone
import psycopg2
from pymongo import MongoClient
from faker import Faker
from dotenv import load_dotenv

load_dotenv(override=True)
total_pushed_records = 0
# DATABASE CONNECTION INITIALIZATION
try:
    supabase_url = os.getenv("supabase_url")

    pg_conn = psycopg2.connect(supabase_url)
    pg_cursor = pg_conn.cursor()

    # Connect to Cloud MongoDB Atlas using variable from .env
    mongo_url = os.getenv("MONGODB_ATLAS_URL")
    mongo_client = MongoClient(mongo_url)
    mongo_db = mongo_client['banking_operations']
    mongo_collection = mongo_db["device_logs"]

    print("Successful connection for both Supabase and MongoDB Atlas!")
except Exception as e:
    print(f" Check .env file records. Error: {e}")
    exit(1)

#  Event Generator
fake_generator = Faker()

# creating a pool for 100 accounts to check the velocity rules, which can detect repeted transactions
account_pool = [f"ACC-{random.randint(100000, 999999)}" for _ in range(100)]

def run_event_generator():
    global total_pushed_records
    transaction_id = str(uuid.uuid4())
    account_id = random.choice(account_pool)
    customer_name = fake_generator.name()
    amount = round(random.uniform(10.00, 25000.00), 2)
    tx_type = random.choice(["DEPOSIT", "WITHDRAWAL", "TRANSFER"])
    status = random.choice(["SUCCESS", "SUCCESS", "SUCCESS", "FAILED"]) # Weighted to simulate mostly success
    current_time = datetime.now(timezone.utc)

    pg_query = """
        INSERT INTO public.account_transactions (transaction_id, account_id, customer_name, amount, transaction_type, status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s);
    """
    pg_data = (transaction_id, account_id, customer_name, amount, tx_type, status, current_time)

    # atomocity
    try:
        pg_cursor.execute(pg_query,pg_data)
    except Exception as pg_err:
        print(f"Write in postgress/Supabase Failed: {pg_err}")
        pg_conn.rollback()
        return

    # mongo payload
    mongo_payload = {
        "transaction_id" : transaction_id,
        "account_id": account_id,
        "timestamp": current_time,
        "session_metadata": {
            "ip_address" : fake_generator.ipv4(),
            "device_os" : random.choice(["ios","android","Windows", "Mac"]),
            "app_version": random.choice(["v4.1.0", "v5.1.9", "v6.8.9","v3.2.0", "v7.4.2"])
        },
        "location_data":{
            "city": fake_generator.city(),
            "country_code": random.choice(["IN", "US", "GB", "AE", "SG", "DE"]),
            "coordinates": {
                "latitude": float(fake_generator.latitude()),
                "longitude": float(fake_generator.longitude())
            }
        },
        "security_flags":{
            "vpn_detected": random.choice([True, False, False, False, False]), # 20% VPN proxy use simulation
            "biometric_authenticated": random.choice([True, True, False])
        }
    }

    try:
        mongo_collection.insert_one(mongo_payload)
        pg_conn.commit()
        total_pushed_records += 1
    except Exception as mongo_err:
        print(f"Mongo Insertion Failed! Id: {transaction_id} Rolling back PostgreSQL transaction...Error:{mongo_err}")
        pg_conn.rollback()
        return
    print(f"Real-Time Sync: {transaction_id}... pushed to Supabase and MongoDB Logs")
    print(f"Currently Pushed records: {total_pushed_records}")


if __name__ == "__main__":
    print("Streaming Live Transctions....")

    try:
        while True:
            run_event_generator()
            # realistic transfers/ transctions happened betwwen 0.5 to 2 seconds
            time.sleep(random.uniform(0.5, 2.0))
    except KeyboardInterrupt:
        print(f"\nStopping the transaction processing....")
    finally:
        pg_cursor.close()
        pg_conn.close()
        mongo_client.close()
        print("All connections are closed.")

