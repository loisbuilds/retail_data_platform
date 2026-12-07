# Data Quality Report

## 1. Introduction
The seven source tables were explored before building the data warehouse to identify missing values, inconsistencies and unusual records that could affect the analysis.

This report summarises the main findings and how they were handled during transformation and analysis.

## 2. Source Tables and Record Counts
| Source Table | Number of Records |
| --- | ---: |
| categories | 8 |
| customers | 310 |
| addresses | 465 |
| products | 48 |
| orders | 1,500 |
| order_items | 3,651 |
| payments | 1,583 |

## 3. Data Quality Findings

### 3.1 Customers

The customers table contains 310 records.

- 15 customers have missing email addresses.
- 12 customers have missing phone numbers.
- 298 customers are active, while 12 are inactive.
- Signup dates range from 2025-04-05 to 2026-11-23.

Handling: Missing contact details were retained as NULL in staging. Email and phone numbers were not required for the five analysis queries and were therefore not used in the calculations.

### 3.2 Addresses

The addresses table contains 465 records:

- 310 shipping addresses.
- 155 billing addresses.

Handling: All records were retained in staging for use where needed.

### 3.3 Categories

The categories table contains 8 records.

Handling: No specific data quality issues were identified during exploration.

### 3.4 Products

The products table contains 48 records. Five products have missing cost_price values:

- SKU-0008
- SKU-0017
- SKU-0023
- SKU-0030
- SKU-0042

Handling: Missing cost prices were retained as NULL. They were not used in the sales revenue calculations.

### 3.5 Orders

The orders table contains 1,500 records.

- 15 orders have a total amount of zero.
- 1 order has a negative total amount.
- Completed order statuses appear in different forms: completed, Completed and COMPLETE.

Handling: Order statuses were standardised in the staging model by removing extra spaces, converting values to lowercase and mapping both complete and completed to completed for consistency. Unusual order totals were retained. Revenue analysis used order item quantities, prices and discounts instead of the order total amount.

### 3.6 Order Items

The order_items table contains 3,651 records.

Five records with negative quantities were identified:

- Four are linked to completed orders.
- One is linked to a cancelled order.

The reason for these negative quantities could not be established from the available data.

Handling: The records were retained in staging. Sales-based analysis applied a quantity > 0 filter to prevent negative quantities from affecting revenue and customer lifetime value calculations.

### 3.7 Payments

The payments table contains 1,583 records.

- 85 records have missing transaction references.
- 302 records have missing paid_at values.

Handling: Missing values were retained in staging. Payment success rates were calculated using payment statuses grouped by payment method.

### 3.8 Order and Payment Relationship

A review of the relationship between orders and payments showed that 945 out of 946 completed orders had at least one successful payment record. Completed order ID 300 had no payment record.

Additionally, 78 orders had multiple payment attempts, including failed and successful attempts.

Handling: Payment records were analysed separately from order item records because some orders had multiple payment attempts. This prevented order item revenue from being counted more than once when calculating sales revenue.

## 4. Summary

The identified issues were considered during the transformation and analysis stages. Original source values were preserved in staging, while relevant cleaning and filtering decisions were applied in the analytical models and queries.

dbt tests were also used to check important aspects of the transformed data, including missing values, uniqueness, accepted values and relationships between tables.