from sqlalchemy import text
from db import SOURCE_ENGINE

query = text("""
    SELECT
        COUNT(*)
    FROM shop.customers;
""")

with SOURCE_ENGINE.connect() as connection:
    result = connection.execute(query)

    for row in result:
        print(row)