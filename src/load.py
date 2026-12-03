from sqlalchemy import text

from db import get_warehouse_connection

def load_categories(categories_df):
    with get_warehouse_connection() as connection:
        with connection.begin():
            connection.execute(
                text("TRUNCATE TABLE staging.categories")
                
                )

            categories_df.to_sql(
                 name="categories",
                 con=connection,
                 schema="staging",
                 if_exists="append",
                 index=False
                )
    
    print(f"Loaded {len(categories_df)} categories into staging.categories")


def load_products(products_df):
    with get_warehouse_connection() as connection:
        with connection.begin():
            connection.execute(
                text("TRUNCATE TABLE staging.products")
                )

            products_df.to_sql(
                 name="products",
                 con=connection,
                 schema="staging",
                 if_exists="append",
                 index=False
                )
    
    print(f"Loaded {len(products_df)} products into staging.products")


def load_customers(customers_df):
    with get_warehouse_connection() as connection:
        with connection.begin():
            connection.execute(
                text("TRUNCATE TABLE staging.customers")
                )

            customers_df.to_sql(
                 name="customers",
                 con=connection,
                 schema="staging",
                 if_exists="append",
                 index=False
                )
    
    print(f"Loaded {len(customers_df)} customers into staging.customers")


def load_addresses(addresses_df):
    with get_warehouse_connection() as connection:
        with connection.begin():
            connection.execute(
                text("TRUNCATE TABLE staging.addresses")
                )

            addresses_df.to_sql(
                 name="addresses",
                 con=connection,
                 schema="staging",
                 if_exists="append",
                 index=False
                )
    
    print(f"Loaded {len(addresses_df)} addresses into staging.addresses")