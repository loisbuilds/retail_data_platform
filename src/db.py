from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError
from config import SOURCE_DB_CONFIG, WAREHOUSE_DB_CONFIG
from logger import logger
import time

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

WAREHOUSE_DB_URL = URL.create(
    "postgresql+psycopg2",
    username=WAREHOUSE_DB_CONFIG["user"],
    password=WAREHOUSE_DB_CONFIG["password"],
    host=WAREHOUSE_DB_CONFIG["host"],
    port=int(WAREHOUSE_DB_CONFIG["port"]),
    database=WAREHOUSE_DB_CONFIG["database"],
)

WAREHOUSE_ENGINE = create_engine(WAREHOUSE_DB_URL)

def connect_with_retry(engine, attempts=3, wait=5):
    for attempt in range(1, attempts + 1):
        try:
            return engine.connect()

        except SQLAlchemyError as error:
            logger.warning(
                "Database connection attempt %s of %s failed: %s",
                attempt,
                attempts,
                error,
            )
            if attempt == attempts:
                logger.error("All database connection attempts failed.")
                raise

            time.sleep(wait)

def get_source_connection():
    return connect_with_retry(SOURCE_ENGINE)

def check_source_connection():
    with get_source_connection() as connection:
        result = connection.execute(text("SELECT COUNT(*) FROM shop.customers;"))
        customer_count = result.scalar()
        return customer_count

def get_warehouse_connection():
    return connect_with_retry(WAREHOUSE_ENGINE)