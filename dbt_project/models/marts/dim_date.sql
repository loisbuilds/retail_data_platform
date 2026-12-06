WITH distinct_dates AS (
    SELECT DISTINCT
        order_date :: DATE AS full_date
    FROM {{ ref('stg_orders') }}
    WHERE order_date IS NOT NULL
)

SELECT

{{ dbt_utils.generate_surrogate_key(['full_date']) }} AS date_key,
    full_date,
    EXTRACT(DAY FROM full_date) :: INTEGER AS day_of_month,
    EXTRACT(MONTH FROM full_date) :: INTEGER AS month_number,
    TO_CHAR(full_date, 'FMMonth') AS month_name,
    EXTRACT(QUARTER FROM full_date) :: INTEGER AS quarter,
    EXTRACT(YEAR FROM full_date) :: INTEGER AS year
FROM distinct_dates
