from sqlalchemy import text
from db import SOURCE_ENGINE
from extract import extract_categories, extract_products, extract_customers, extract_addresses, extract_orders, extract_order_items, extract_payments
from load import load_categories, load_products, load_customers, load_addresses, load_orders, get_last_watermark, update_watermark, load_order_items, load_payments

# Test the Source Database Connection
query = text("""
    SELECT
        COUNT(*)
    FROM shop.customers;
""")

with SOURCE_ENGINE.connect() as connection:
    result = connection.execute(query)

    for row in result:
        print(row)

#Extract categories from the source database
#categories_df = extract_categories()

#Load categories into the warehouse
#load_categories(categories_df)

#Extract products from the source database
#products_df = extract_products()

#Load products into the warehouse
#load_products(products_df)

#Extract customers from the source database
#customers_df = extract_customers()

#Load customers into the warehouse
#load_customers(customers_df)

#Extract addresses from the source database
#addresses_df = extract_addresses()

#Load addresses into the warehouse
#load_addresses(addresses_df)

#Get last successful watermark for orders
orders_watermark = get_last_watermark("orders")

#Extract orders from the source database
orders_df = extract_orders(orders_watermark)

#Load orders into the warehouse
load_orders(orders_df)

#Update watermark after successful loading
if not orders_df.empty:
    new_watermark = orders_df["updated_at"].max()
    update_watermark("orders", new_watermark)

# Get last successful watermark for order_items
order_items_watermark = get_last_watermark("order_items")

# Extract order_items from the source database in chunks
order_items_chunks = extract_order_items(order_items_watermark)

# Load order_items into the warehouse in chunks
new_order_items_watermark = order_items_watermark

for order_items_chunk in order_items_chunks:
    load_order_items(order_items_chunk)

    chunk_watermark = order_items_chunk["updated_at"].max()

    if (
        new_order_items_watermark is None
        or chunk_watermark > new_order_items_watermark
    ):
        new_order_items_watermark = chunk_watermark

# Update watermark after all chunks load successfully
if new_order_items_watermark != order_items_watermark:
    update_watermark("order_items", new_order_items_watermark)

# Get last successful watermark for payments
payments_watermark = get_last_watermark("payments")

# Extract payments from the source database
payments_df = extract_payments(payments_watermark)

# Load payments into the warehouse
load_payments(payments_df)

# Update watermark after successful loading
if not payments_df.empty:
    new_watermark = payments_df["updated_at"].max()
    update_watermark("payments", new_watermark)