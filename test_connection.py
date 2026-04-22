from scripts.db_connection import get_engine
from sqlalchemy import text

engine = get_engine()

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("connected successfully")
        print("result:", result.fetchone())

except Exception as e:
    print("error:", e)