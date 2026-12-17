import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Load environment variables from the project root
project_root = Path(__file__).resolve().parents[1]
load_dotenv(project_root / ".env")

# Read database configuration
connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

# Connect to PostgreSQL and run a test query
try:
    engine = create_engine(connection_url)

    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database(), current_user;")
        )
        database, user = result.fetchone()

        print("CONNECTION SUCCESSFUL!")
        print(f"Database: {database}")
        print(f"User: {user}")

    engine.dispose()

except Exception as error:
    print("CONNECTION FAILED!")
    print(f"Error: {error}")
