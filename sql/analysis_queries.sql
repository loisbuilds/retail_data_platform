
-- SQL QUERIES

-- 1. Monthly revenue and how it compares with the previous month


WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', d.full_date)::DATE AS sales_month,
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_pct / 100.0)
        ) AS revenue
    FROM analytics.fct_order_items AS oi
    JOIN analytics.dim_date AS d
        ON oi.date_key = d.date_key
    WHERE oi.order_status = 'completed'
      AND oi.quantity > 0
    GROUP BY DATE_TRUNC('month', d.full_date)::DATE
),

revenue_comparison AS (
    SELECT
        sales_month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)

SELECT
    sales_month,
    ROUND(revenue, 2) AS monthly_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(revenue - previous_month_revenue, 2) AS revenue_change
FROM revenue_comparison
ORDER BY sales_month;


-- Interpretation:
-- Monthly revenue increased in February, April and June to October, but declined in March, May, November and December, only reaching its highest value of 7,491,610 in October.


-- 2. Top 5 products by revenue within each category

WITH product_revenue AS (
    SELECT
        p.category_name,
        p.product_name,
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_pct / 100.0)
        ) AS total_revenue
    FROM analytics.fct_order_items AS oi
    JOIN analytics.dim_product AS p
        ON oi.product_key = p.product_key
    WHERE oi.order_status = 'completed'
      AND oi.quantity > 0
    GROUP BY
        p.category_name,
        p.product_name
),

ranked_products AS (
    SELECT
        category_name,
        product_name,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category_name
            ORDER BY total_revenue DESC, product_name
        ) AS product_rank
    FROM product_revenue
)

SELECT
    category_name,
    product_name,
    ROUND(total_revenue, 2) AS total_revenue,
    product_rank
FROM ranked_products
WHERE product_rank <= 5
ORDER BY
    category_name,
    product_rank;

-- Interpretation:
-- The results show that the highest revenue products differ across categories, with the Smart Watch leading in Electronics at 3,319,750 and Paperback Novel leading in Books & Stationery at 431,00. Five top performing products were identified in the 8 categories.


-- 3. Customer lifetime value and customer tiers

WITH customer_revenue AS (
    SELECT
        oi.customer_key,
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_pct / 100.0)
        ) AS lifetime_value
    FROM analytics.fct_order_items AS oi
    WHERE oi.order_status = 'completed'
        AND oi.quantity > 0
    GROUP BY oi.customer_key
),

customer_clv AS (
    SELECT
        dc.customer_key,
        dc.customer_id,
        dc.first_name,
        dc.last_name,
        COALESCE(cr.lifetime_value, 0) AS lifetime_value
    FROM analytics.dim_customer AS dc
    LEFT JOIN customer_revenue AS cr
        ON dc.customer_key = cr.customer_key
),

ranked_customers AS (
    SELECT
        customer_key,
        customer_id,
        first_name,
        last_name,
        lifetime_value,
        NTILE(3) OVER (
            ORDER BY lifetime_value DESC, customer_key
        ) AS customer_tier
    FROM customer_clv
)

SELECT
    customer_id,
    first_name,
    last_name,
    ROUND(lifetime_value, 2) AS lifetime_value,
    CASE
        WHEN customer_tier = 1 THEN 'Gold'
        WHEN customer_tier = 2 THEN 'Silver'
        WHEN customer_tier = 3 THEN 'Bronze'
    END AS customer_tier
FROM ranked_customers
ORDER BY lifetime_value DESC;

-- Interpretation:
-- Customers were grouped into three spending tiers based on their lifetime value resulting in, Gold (104), Silver (103) and Bronze (103). Halima Salami recorded the highest lifetime value at 622,750, while 10 customers had no qualifying completed purchases.


-- 4. Payment success rate by payment method

SELECT
    payment_method,
    COUNT(*) AS total_payments,
    COUNT(*) FILTER (
        WHERE payment_status = 'successful'
    ) AS successful_payments,
    ROUND(
        COUNT(*) FILTER (
            WHERE payment_status = 'successful'
        ) * 100.0 / COUNT(*),
        2
    ) AS success_rate
FROM analytics.fct_payments
GROUP BY payment_method
ORDER BY success_rate DESC;

-- Interpretation:
-- Pay on delivery recorded the highest payment success rate at 79.55%, followed closely by bank transfer at 79.37%, while card payment had the lowest rate at 75.26%.


-- 5. New versus returning customers each month

WITH customer_months AS (
    SELECT DISTINCT
        oi.customer_key,
        DATE_TRUNC('month', d.full_date)::DATE AS sales_month
    FROM analytics.fct_order_items AS oi
    JOIN analytics.dim_date AS d
        ON oi.date_key = d.date_key
    WHERE oi.order_status = 'completed'
      AND oi.quantity > 0
),

first_purchase AS (
    SELECT
        customer_key,
        MIN(sales_month) AS first_purchase_month
    FROM customer_months
    GROUP BY customer_key
),

customer_types AS (
    SELECT
        cm.sales_month,
        cm.customer_key,
        CASE
            WHEN cm.sales_month = fp.first_purchase_month
                THEN 'New'
            ELSE 'Returning'
        END AS customer_type
    FROM customer_months AS cm
    JOIN first_purchase AS fp
        ON cm.customer_key = fp.customer_key
)

SELECT
    sales_month,
    COUNT(*) FILTER (
        WHERE customer_type = 'New'
    ) AS new_customers,
    COUNT(*) FILTER (
        WHERE customer_type = 'Returning'
    ) AS returning_customers,
    COUNT(*) AS total_customers
FROM customer_types
GROUP BY sales_month
ORDER BY sales_month;

-- Interpretation:
-- New customers were highest in February at 42, while returning customers were highest in October at 72. October also had the highest total number of customers that month at 91.
