from sqlalchemy import text
from db import SOURCE_ENGINE
from extract import extract_categories, extract_products, extract_customers, extract_addresses
from load import load_categories, load_products, load_customers, load_addresses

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
categories_df = extract_categories()

#Load categories into the warehouse
load_categories(categories_df)

#Extract products from the source database
products_df = extract_products()

#Load products into the warehouse
load_products(products_df)

#Extract customers from the source database
customers_df = extract_customers()

#Load customers into the warehouse
load_customers(customers_df)

#Extract addresses from the source database
addresses_df = extract_addresses()

#Load addresses into the warehouse
load_addresses(addresses_df)