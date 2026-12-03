import os
from dotenv import load_dotenv

load_dotenv()

DATABASE = {
    'dialect': 'postgresql',
    'driver': 'psycopg2',
    'username': os.getenv('POSTGRES_USER'),
    'password': os.getenv('POSTGRES_PASSWORD'),
    'host': os.getenv('POSTGRES_HOST'),
    'port': os.getenv('POSTGRES_PORT', '5432'),  # Fallback to 5432 if not provided in the env file
    'database': os.getenv('POSTGRES_DB'),
}
