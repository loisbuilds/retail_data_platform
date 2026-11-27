from sqlalchemy import text
from db import SOURCE_ENGINE

query = text("""
    SELECT
        'customers' AS table_name, COUNT(*) AS row_count FROM shop.customers
    UNION ALL
    SELECT
        'addresses', COUNT(*) FROM shop.addresses
    UNION ALL
    SELECT
        'categories', COUNT(*) FROM shop.categories
    UNION ALL
    SELECT
        'products', COUNT(*) FROM shop.products
    UNION ALL
    SELECT
        'orders', COUNT(*) FROM shop.orders
    UNION ALL
    SELECT
        'order_items', COUNT(*) FROM shop.order_items
    UNION ALL
    SELECT
        'payments', COUNT(*) FROM shop.payments;
""")

with SOURCE_ENGINE.connect() as connection:
    result = connection.execute(query)

    for row in result:
        print(row)