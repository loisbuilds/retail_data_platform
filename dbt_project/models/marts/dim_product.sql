SELECT
{{ dbt_utils.generate_surrogate_key(['product_id']) }} AS product_key,
    p.product_id,
    p.product_name,
    p.sku,
    c.category_name,
    is_active
FROM {{ ref('stg_products') }} AS p
LEFT JOIN {{ ref('stg_categories') }} AS c
    ON p.category_id = c.category_id