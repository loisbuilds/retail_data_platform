from sqlalchemy import text

from db import get_source_connection

from extract import extract_categories, extract_products, extract_customers, extract_addresses, extract_orders, extract_order_items, extract_payments

from load import load_categories, load_products, load_customers, load_addresses, load_orders, get_last_watermark, update_watermark, load_order_items, load_payments

from logger import logger


try:
    logger.info("Pipeline started")


    # Test the Source Database Connection
    query = text("""
        SELECT COUNT(*)
        FROM shop.customers;
    """)

    with get_source_connection() as connection:
        logger.info("Connected to source database")

        result = connection.execute(query)
        source_count = result.scalar()

        logger.info("Source connection test successful")
        print(source_count)

    # Extract categories from the source database
    logger.info("Starting categories extraction")
    categories_df = extract_categories()
    logger.info("Extracted %s categories", len(categories_df))

    # Load categories into the warehouse
    load_categories(categories_df)
    logger.info("Loaded %s categories", len(categories_df))

    # Extract products from the source database
    logger.info("Starting products extraction")
    products_df = extract_products()
    logger.info("Extracted %s products", len(products_df))

    # Load products into the warehouse
    load_products(products_df)
    logger.info("Loaded %s products", len(products_df))

    # Extract customers from the source database
    logger.info("Starting customers extraction")
    customers_df = extract_customers()
    logger.info("Extracted %s customers", len(customers_df))

    # Load customers into the warehouse
    load_customers(customers_df)
    logger.info("Loaded %s customers", len(customers_df))

    # Extract addresses from the source database
    logger.info("Starting addresses extraction")
    addresses_df = extract_addresses()
    logger.info("Extracted %s addresses", len(addresses_df))

    # Load addresses into the warehouse
    load_addresses(addresses_df)
    logger.info("Loaded %s addresses", len(addresses_df))

    # Get last successful watermark for orders
    orders_watermark = get_last_watermark("orders")

    # Extract orders from the source database
    logger.info("Starting orders extraction")
    orders_df = extract_orders(orders_watermark)
    logger.info("Extracted %s orders", len(orders_df))

    # Load orders into the warehouse
    load_orders(orders_df)
    logger.info("Loaded %s orders", len(orders_df))

    # Update watermark after successful loading
    if not orders_df.empty:
        new_watermark = orders_df["updated_at"].max()
        update_watermark("orders", new_watermark)
        logger.info("Updated orders watermark to %s", new_watermark)

    # Get last successful watermark for order_items
    order_items_watermark = get_last_watermark("order_items")

    # Extract order_items from the source database in chunks
    logger.info("Starting order_items extraction")
    order_items_chunks = extract_order_items(order_items_watermark)

    # Load order_items into the warehouse in chunks
    new_order_items_watermark = order_items_watermark
    total_order_items_loaded = 0

    for order_items_chunk in order_items_chunks:
        rows_read = len(order_items_chunk)
        logger.info("Extracted %s order_items", rows_read)
    
        load_order_items(order_items_chunk)
        total_order_items_loaded += rows_read

        logger.info("Loaded %s order_items", rows_read)

        chunk_watermark = order_items_chunk["updated_at"].max()

        if (
            new_order_items_watermark is None
            or chunk_watermark > new_order_items_watermark
        ):
            new_order_items_watermark = chunk_watermark

    logger.info("Total order_items loaded: %s", total_order_items_loaded)

    # Update watermark after all chunks load successfully
    if new_order_items_watermark != order_items_watermark:
        update_watermark("order_items", new_order_items_watermark)
        logger.info("Updated order_items watermark to %s", new_order_items_watermark)

    # Get last successful watermark for payments
    payments_watermark = get_last_watermark("payments")

    # Extract payments from the source database
    logger.info("Starting payments extraction")
    payments_df = extract_payments(payments_watermark)
    logger.info("Extracted %s payments", len(payments_df))

    # Load payments into the warehouse
    load_payments(payments_df)
    logger.info("Loaded %s payments", len(payments_df))

    # Update watermark after successful loading
    if not payments_df.empty:
        new_watermark = payments_df["updated_at"].max()
        update_watermark("payments", new_watermark)
        logger.info("Updated payments watermark to %s", new_watermark)

    logger.info("Pipeline completed successfully")

except Exception:
    logger.exception("Pipeline failed")
    raise
