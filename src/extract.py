import pandas as pd
from sqlalchemy import text

from db import get_source_connection


def extract_categories():
    query = text("SELECT * FROM shop.categories")

    with get_source_connection() as connection:
        categories_df = pd.read_sql(query, connection)

        return categories_df

def extract_products():
    query = text("SELECT * FROM shop.products")

    with get_source_connection() as connection:
        products_df = pd.read_sql(query, connection)

        return products_df

def extract_customers():
    query = text("SELECT * FROM shop.customers")

    with get_source_connection() as connection:
        customers_df = pd.read_sql(query, connection)

        return customers_df

def extract_addresses():
    query = text("SELECT * FROM shop.addresses")

    with get_source_connection() as connection:
        addresses_df = pd.read_sql(query, connection)

        return addresses_df

def extract_orders(last_watermark=None):
    query = text("""
        SELECT *
        FROM shop.orders
        WHERE (:last_watermark IS NULL
            OR updated_at >= :last_watermark)
        ORDER BY updated_at;
    """)

    with get_source_connection() as connection:
        orders_df = pd.read_sql(
            query,
            connection,
            params={"last_watermark":last_watermark}
        )

    return orders_df