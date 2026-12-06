{{
    config(
        materialized='incremental',
        unique_key='order_item_id'
    )
}}

With order_items AS (
    SELECT
        order_item_id,
        order_id,
        product_id,
        quantity,
        unit_price,
        discount_pct,
        updated_at
    FROM {{ ref('stg_order_items') }}

    {% if is_incremental() %}
        WHERE updated_at>(
            SELECT COALESCE(MAX(updated_at), '1900-01-01'::TIMESTAMPTZ)
            FROM {{ this }}
        )
    {% endif %}
),

order_details AS(
    SELECT
        order_id,
        customer_id,
        order_date::DATE AS full_date,
        status AS order_status
    FROM {{ ref('stg_orders')}}
)

SELECT
    oi.order_item_id,
    oi.order_id,
    dp.product_key,
    dc.customer_key,
    dd.date_key,
    oi.quantity,
    oi.unit_price,
    oi.discount_pct,
    od.order_status,
    oi.updated_at

FROM order_items AS oi
INNER JOIN order_details AS od
    ON oi.order_id = od.order_id

LEFT JOIN {{ref('dim_product') }} AS dp
    ON oi.product_id = dp.product_id

LEFT JOIN {{ref('dim_customer') }} AS dc
    ON od.customer_id = dc.customer_id

LEFT JOIN {{ref('dim_date') }} AS dd
    ON od.full_date = dd.full_date