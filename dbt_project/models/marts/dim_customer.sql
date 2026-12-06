SELECT
{{ dbt_utils.generate_surrogate_key(['customer_id']) }} AS customer_key,
    customer_id,
    first_name,
    last_name,
    signup_date,
    is_active
FROM {{ ref('stg_customers') }}