CREATE TABLE IF NOT EXISTS staging.categories (
    category_id INT PRIMARY KEY,
    category_name TEXT,
    description TEXT,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.customers (
    customer_id BIGINT PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    phone TEXT,
    signup_date DATE,
    is_active BOOLEAN,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.addresses (
    address_id BIGINT PRIMARY KEY,
    customer_id BIGINT,
    address_type TEXT,
    address_line TEXT,
    city TEXT,
    state TEXT,
    country TEXT,
    postal_code TEXT,
    is_default BOOLEAN,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.products (
    product_id BIGINT PRIMARY KEY,
    category_id INT,
    sku TEXT,
    product_name TEXT,
    unit_price NUMERIC,
    cost_price NUMERIC,
    is_active BOOLEAN,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT,
    shipping_address_id BIGINT,
    order_date TIMESTAMPTZ,
    status TEXT,
    total_amount NUMERIC,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.order_items (
    order_item_id BIGINT PRIMARY KEY,
    order_id BIGINT,
    product_id BIGINT,
    quantity INT,
    unit_price NUMERIC,
    discount_pct NUMERIC,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS staging.payments (
    payment_id BIGINT PRIMARY KEY,
    order_id BIGINT,
    payment_method TEXT,
    payment_status TEXT,
    amount NUMERIC,
    transaction_ref TEXT,
    paid_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ
);


CREATE TABLE IF NOT EXISTS analytics.dim_customer (
    customer_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id BIGINT NOT NULL UNIQUE,
    first_name TEXT,
    last_name TEXT,
    signup_date DATE,
    is_active BOOLEAN
);

CREATE TABLE IF NOT EXISTS analytics.dim_product (
    product_key BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    product_id BIGINT NOT NULL UNIQUE,
    product_name TEXT,
    sku TEXT,
    category_name TEXT,
    is_active BOOLEAN
);

CREATE TABLE IF NOT EXISTS analytics.dim_date (
    date_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    day_of_month SMALLINT NOT NULL,
    month_number SMALLINT NOT NULL,
    month_name TEXT NOT NULL,
    quarter SMALLINT NOT NULL,
    year SMALLINT NOT NULL
);

CREATE TABLE IF NOT EXISTS analytics.fact_order_item (
    order_item_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    product_key BIGINT NOT NULL,
    customer_key BIGINT NOT NULL,
    date_key INTEGER NOT NULL,
    quantity INTEGER,
    unit_price NUMERIC,
    discount_pct NUMERIC,
    order_status TEXT,

    CONSTRAINT fk_order_item_product
        FOREIGN KEY (product_key)
        REFERENCES analytics.dim_product(product_key),

    CONSTRAINT fk_order_item_customer
        FOREIGN KEY (customer_key)
        REFERENCES analytics.dim_customer(customer_key),

    CONSTRAINT fk_order_item_date
        FOREIGN KEY (date_key)
        REFERENCES analytics.dim_date(date_key)
);

CREATE TABLE IF NOT EXISTS analytics.fact_payment (
    payment_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    customer_key BIGINT NOT NULL,
    payment_method TEXT,
    payment_status TEXT,
    amount NUMERIC,

    CONSTRAINT fk_payment_customer
        FOREIGN KEY (customer_key)
        REFERENCES analytics.dim_customer(customer_key)
);



CREATE TABLE IF NOT EXISTS staging.etl_watermarks (
    table_name VARCHAR(50) PRIMARY KEY,
    last_watermark TIMESTAMPTZ,
    updated_at TIMESTAMPTZ DEFAULT
CURRENT_TIMESTAMP
);


INSERT INTO staging.etl_watermarks (table_name)
VALUES
    ('orders'),
    ('order_items'),
    ('payments')
ON CONFLICT (table_name) DO NOTHING;