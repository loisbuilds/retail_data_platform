# Warehouse Data Model

## 1. Entity Relationship Diagram

```mermaid
erDiagram
    dim_product ||--o{ fact_order_item : describes
    dim_customer ||--o{ fact_order_item : purchases
    dim_date ||--o{ fact_order_item : dated

    dim_customer ||--o{ fact_payment : pays
    dim_date ||--o{ fact_payment : dated

    dim_product {
        int product_key PK
        int product_id
        string product_name
        string sku
        string category_name
        boolean is_active
    }

    dim_customer {
        int customer_key PK
        int customer_id
        string first_name
        string last_name
        date signup_date
        boolean is_active
    }

    dim_date {
        int date_key PK
        date full_date
        int day
        int month
        string month_name
        int quarter
        int year
    }

    fact_order_item {
        int order_item_id
        int order_id
        int product_key FK
        int customer_key FK
        int date_key FK
        int quantity
        decimal unit_price
        decimal discount_pct
        string order_status
    }

    fact_payment {
        int payment_id
        int order_id
        int customer_key FK
        int date_key FK
        string payment_method
        string payment_status
        decimal amount
    }
```
## 2. Fact Table Grain

### fact_order_item
- A single row represents one product line within an order.

### fact_payment
- A single row represents one recorded payment transaction.

## 3. Dimensions Table

### dim_product
- This table contains descriptions of the products, including the category they belong to.

### dim_customer
- This table contains descriptive information of the customers.

### dim_date
- This table holds calender attribute for analysig dates.

## 3. Design Decision

- Why two fact tables are used: The warehouse uses two fact tables because sales order lines and payment records represent different business processes and have different grains. Combining them through order_id could multiply rows leading to inaccurate aggregations.

- Why category_name is included in dim_product: It is obtained by joining the source products and categories tables using category_id, to support category-level sales analysis without requiring an additional category dimension.

- Why dim_customer anddim_date are shared: Both dimensions support analysis across both fact tables.

- Reason for this Warehouse Design: The warehouse model was designed based on the required  SQL analysis questions in mind, as well as the structure and contents of the source data.