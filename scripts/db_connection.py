import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
from urllib.parse import quote_plus

# Load environment variables
load_dotenv()

def get_engine():
    try:
        # Environment variables
        db_name = os.getenv("DB_NAME")
        db_user = os.getenv("DB_USER")
        db_password = os.getenv("DB_PASSWORD")
        db_host = os.getenv("DB_HOST")
        db_port = os.getenv("DB_PORT")

        # FIX: encode password (handles @, #, %, etc.)
        db_password = quote_plus(db_password)

        # Correct connection string
        connection_string = f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

        engine = create_engine(connection_string)

        print("Database connected successfully!")
        return engine

    except Exception as e:
        print("Error:", e)
        return None