# Warehouse Data Model

## 1. Entity Relationship Diagram

```mermaid
erDiagram
    dim_product ||--o{ fct_order_items : describes
    dim_customer ||--o{ fct_order_items : purchases
    dim_date ||--o{ fct_order_items : dates

    dim_customer ||--o{ fct_payments : pays

    dim_product {
        bigint product_key PK
        bigint product_id UK
        text product_name
        text sku
        text category_name
        boolean is_active
    }

    dim_customer {
        bigint customer_key PK
        bigint customer_id UK
        text first_name
        text last_name
        date signup_date
        boolean is_active
    }

    dim_date {
        int date_key PK
        date full_date UK
        smallint day_of_month
        smallint month_number
        text month_name
        smallint quarter
        smallint year
    }

    fct_order_items {
        bigint order_item_id PK
        bigint order_id
        bigint product_key FK
        bigint customer_key FK
        int date_key FK
        int quantity
        numeric unit_price
        numeric discount_pct
        text order_status
    }

    fct_payments {
        bigint payment_id PK
        bigint order_id
        bigint customer_key FK
        text payment_method
        text payment_status
        numeric amount
    }
```
## 2. Fact Table Grain

### fct_order_items
- A single row represents one product line within an order.

### fct_payments
- A single row represents one recorded payment transaction.

## 3. Dimensions Table

### dim_product
- This table contains descriptive information about products, including the category they belong to.

### dim_customer
- This table contains descriptive information about customers.

### dim_date
- This table holds calender attributes used for analysig dates.

## 3. Design Decision

- Why two fact tables are used: The warehouse uses two fact tables because sales order lines and payment records represent different business processes and have different grains. Combining them through order_id could multiply rows leading to inaccurate aggregations.

- Why category_name is included in dim_product: It is obtained by joining the source products and categories tables using category_id. This support category-level sales analysis without requiring an additional category dimension.

- Why dim_customer is shared: This dimension supports customer analysis across both fact tables.

- Reason for the Warehouse Design: The warehouse model was designed around the required SQL analysis questions, as well as the structure and contents of the source data.