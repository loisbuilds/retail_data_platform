SELECT
    p.payment_id,
    p.order_id,
    dc.customer_key,
    p.payment_method,
    p.payment_status,
    p.amount,
    p.updated_at

FROM {{ ref('stg_payments') }} AS p

INNER JOIN {{ ref('stg_orders') }} AS o
    ON p.order_id = o.order_id

LEFT JOIN {{ ref('dim_customer') }} AS dc
    ON o.customer_id = dc.customer_id