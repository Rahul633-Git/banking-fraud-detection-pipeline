import psycopg2
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv(override=True)

# Fetch variables
host = os.getenv("supabase_host")
password = os.getenv("supabase_password")
user = os.getenv("supabase_user")
db = os.getenv("supabase_db")
port = os.getenv("supabase_port")



DATABASE_URL = f"postgresql://{user}:{password}@{host}:{port}/{db}"

if DATABASE_URL != os.getenv("supabase_url"):
    print("Check Supabase env variables.")

else:
    # Connect to the database
    try:
        with psycopg2.connect(DATABASE_URL) as conn:
            print("Connected successfully!")

    except Exception as e:
        print("Connection failed:")
        print(e)
