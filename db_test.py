from sqlalchemy import create_engine, text

# Replace with your actual credentials
DB_URL = "postgresql+psycopg2://postgres:password@localhost:5432/vectordb"

engine = create_engine(DB_URL)

# Test connection
with engine.connect() as conn:
    result = conn.execute(text("SELECT 1"))
    print("Connection successful:", result.scalar())