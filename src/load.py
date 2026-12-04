from sqlalchemy import text, MetaData, Table

from sqlalchemy.dialects.postgresql import insert

from db import get_warehouse_connection


def load_categories(categories_df):
    if categories_df.empty:
        return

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
    if categories_df.empty:
        return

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
    if categories_df.empty:
        return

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
    if categories_df.empty:
        return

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


def get_last_watermark(table_name):
    query = text("""
        SELECT last_watermark
        FROM staging.etl_watermarks
        WHERE table_name = :table_name; 
    """)

    with get_warehouse_connection() as connection:
        result = connection.execute(
            query,
            {"table_name": table_name}
        )

        watermark = result.scalar()

    return watermark

def update_watermark(table_name, new_watermark):
    query = text("""
        UPDATE staging.etl_watermarks
        SET last_watermark = :new_watermark,
            updated_at = CURRENT_TIMESTAMP
        WHERE table_name = :table_name; 
    """)

    with get_warehouse_connection() as connection:
        with connection.begin():
            connection.execute(
                query,
                {
                    "new_watermark": new_watermark,
                    "table_name": table_name
                }
            )

def load_orders(orders_df):
    if orders_df.empty:
        return

    records = orders_df.to_dict(orient="records")

    with get_warehouse_connection() as connection:
        with connection.begin():
            metadata = MetaData()

            orders_table = Table(
                "orders",
                metadata,
                schema="staging",
                autoload_with=connection
            )

            statement = insert(orders_table).values(records)

            update_columns = {
                column.name: getattr(statement.excluded, column.name)
                for column in orders_table.columns
                if column.name != "order_id"
        }

            statement = statement.on_conflict_do_update(
                index_elements=["order_id"],
                set_=update_columns
            )

            connection.execute(statement)

def load_order_items(order_items_df):
    if order_items_df.empty:
        return

    records = order_items_df.to_dict(orient="records")

    with get_warehouse_connection() as connection:
        with connection.begin():
            metadata = MetaData()

            order_items_table = Table(
                "order_items",
                metadata,
                schema="staging",
                autoload_with=connection
            )

            statement = insert(order_items_table).values(records)

            update_columns = {
                column.name: getattr(statement.excluded, column.name)
                for column in order_items_table.columns
                if column.name != "order_item_id"
        }

            statement = statement.on_conflict_do_update(
                index_elements=["order_item_id"],
                set_=update_columns
            )

            connection.execute(statement)

def load_payments(payments_df):
    if payments_df.empty:
        return

    records = payments_df.astype(object).where(
        payments_df.notna(), None
    ).to_dict(orient="records")

    with get_warehouse_connection() as connection:
        with connection.begin():
            metadata = MetaData()

            payments_table = Table(
                "payments",
                metadata,
                schema="staging",
                autoload_with=connection
            )

            statement = insert(payments_table).values(records)

            update_columns = {
                column.name: getattr(statement.excluded, column.name)
                for column in payments_table.columns
                if column.name != "payment_id"
            }

            statement = statement.on_conflict_do_update(
                index_elements=["payment_id"],
                set_=update_columns
            )

            connection.execute(statement)



