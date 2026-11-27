from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

from config import SOURCE_DB_CONFIG

SOURCE_DB_URL = URL.create(
    "postgresql+psycopg2",
    username=SOURCE_DB_CONFIG["user"],
    password=SOURCE_DB_CONFIG["password"],
    host=SOURCE_DB_CONFIG["host"],
    port=int(SOURCE_DB_CONFIG["port"]),
    database=SOURCE_DB_CONFIG["database"],
)

SOURCE_ENGINE = create_engine(
    SOURCE_DB_URL,
    connect_args={
        "sslmode": "require",
        "connect_timeout": 10,
    },
)

def get_source_connection():
    return SOURCE_ENGINE.connect()

def check_source_connection():
    with get_source_connection() as connection:
        result = connection.execute(text("SELECT COUNT(*) FROM shop.customers;"))
        customer_count = result.scalar()
        return customer_count