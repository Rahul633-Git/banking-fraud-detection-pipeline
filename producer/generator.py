import random
import uuid
from datetime import datetime, timezone
from faker import Faker

# fake event generator
fake_generator = Faker()

# creating a pool for 100 accounts to check the velocity rules, which can detect repeted transactions
account_pool = [f"ACC-{random.randint(100000, 999999)}" for _ in range(100)]

customer_id_pool = [f"CUST-{random.randint(100000, 999999)}" for _ in range(100)]

BANKS = [
            "HDFC Bank",
            "ICICI Bank",
            "State Bank of India",
            "Axis Bank",
            "Kotak Mahindra Bank"
        ]
MERCHANTS = [
            ("Amazon", "E-Commerce"),
            ("Flipkart", "E-Commerce"),
            ("Reliance Fuel", "Fuel"),
            ("Apollo Hospital", "Healthcare"),
            ("Domino's", "Restaurant"),
            ("BookMyShow", "Entertainment"),
            ("Tanishq", "Jewelry"),
            ("Uber", "Transport"),
            ("Binance", "Crypto"),
            ("IRCTC", "Travel")
]



def generate_transaction():
    created_at = datetime.now(timezone.utc)
    event_id = str(uuid.uuid4())
    transaction_id = str(uuid.uuid4())
    
    account_id = random.choice(account_pool)
    customer_id = random.choice(customer_id_pool)

    merchant_name, merchant_category = random.choice(MERCHANTS)

    transaction_type = random.choice([
        "DEPOSIT",
        "WITHDRAWAL",
        "TRANSFER"
    ])

    transaction_direction =  random.choice(["CREDIT", "DEBIT"])

    amount = round(random.uniform(10, 50000), 2)

    currency = random.choice(["INR", "USD", "AED","EUR","GBP"])

    channel = random.choice([ "ATM","UPI","NET_BANKING","MOBILE_APP","POS"])
    status = random.choice(["SUCCESS", "SUCCESS", "SUCCESS", "FAILED"]) 

    payment_method = random.choice([
        "UPI",
        "Debit Card",
        "Credit Card",
        "Wallet",
        "Net Banking"
    ])

    card_type = random.choice([
        "VISA",
        "MASTERCARD",
        "RUPAY"
    ])
    
    transaction_event= {
        "event_metadata":{
            "event_id": event_id,
            "event_type": "TRANSACTION_CREATED",
            "event_version": "1.0",
            "event_timestamp": created_at.isoformat(),
            "source": "banking_data_generator"
        },

        "transaction":{
            "transaction_id" : transaction_id,
            "transaction_type": transaction_type,
            "transaction_direction": transaction_direction,
            "amount" : amount,
            "currency" : currency,
            "channel" : channel,
            "status" : status,
            "created_at": created_at.isoformat()
        },

        "customer":{
            "customer_id": customer_id,
            "customer_name" : fake_generator.name(),
            "customer_segment" : random.choice(["REGULAR",
                                      "PREMIUM",
                                      "CORPORATE" 
                                    ]),
        },

        "account": {
            "account_id": account_id,
            "account_type": random.choice(
                ["SAVINGS", "CURRENT"]),
            "bank_name": random.choice(BANKS),
            "branch_code": f"BR-{random.randint(1000,9999)}",
             "available_balance": round(random.uniform(5000, 100000), 2)

        },

        "merchant": {
            "merchant_id": f"MER-{random.randint(10000,99999)}",
            "merchant_name": merchant_name,
            "merchant_category": merchant_category
        },

         "payment": {
            "payment_method": payment_method,

            "card_type": card_type
        },

        "Session_metadata": {
            "device_id": f"DEV-{uuid.uuid4()}",
            "session_id": str(uuid.uuid4()),
            "ip_address": fake_generator.ipv4(),
            "device_os": random.choice(
                ["Android", "iOS", "Windows", "MacOS"]
            ),
            "app_version": random.choice(["v4.1.0", "v5.1.9", "v6.8.9","v3.2.0", "v7.4.2"])
        },
        
        "location":{
            "city": fake_generator.city(),
            "country_name": fake_generator.country(),
            "country_code": random.choice(["IN", "US", "GB", "AE", "SG"]),
            "coordinates": {
                "latitude": float(fake_generator.latitude()),
                "longitude": float(fake_generator.longitude())
            }
        },
        "security":{
            "vpn_detected": random.choice([True, False, False, False, False]), # 20% VPN proxy use simulation
            "biometric_authenticated": random.choice([True, True, False])
        }
    }

    return transaction_event




