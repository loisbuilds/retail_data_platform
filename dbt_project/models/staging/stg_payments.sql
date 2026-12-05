SELECT
    payment_id,
    order_id,
    TRIM(payment_method) AS payment_method,
    LOWER(TRIM(payment_status)) AS payment_status,
    amount,
    transaction_ref,
    paid_at,
    created_at,
    updated_at
FROM {{ source('retail_staging', 'payments') }}