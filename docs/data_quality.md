# Data Quality Assessment

## 1. Introduction
As part of the initial work on this project, we explored the source database to understand the data we would be working with before building the data warehouse.

During this process, we checked the records in the different tables and looked out for missing values, inconsistencies and unusual entries that could affect our analysis.

This document contains the main findings from that exploration and some of the things we need to consider when transforming the data.

## 2. Source Tables and Record Counts
During our exploration, we checked the total number of records in each of the seven source tables.

| Source Table |	Number of Records |
|---|---:|
| categories | 8 |
| customers | 310 |
| addresses	| 465 |
| products | 48 |
| orders | 1,500 |
| order_items |	3,651 |
| payments | 1,583 |

## 3. Findings from the Data Exploration
### 3.1 Customers

The customers table contains 310 records.

During our checks, we found:

- 15 customers have missing email addresses.
- 12 customers have missing phone numbers.
- The signup dates range from 2025-04-05 to 2026-11-23.
- 298 customers are marked as active, while 12 are inactive.

The missing contact details may make it difficult to use those records for customer communication. We will retain the original values in the staging table rather than fill in information that is not available.

### 3.2 Addresses

The addresses table contains 465 records.

We found two types of addresses in the table:

- Shipping addresses: 310 records.
- Billing addresses: 155 records.

These records will be loaded into the staging table so that they remain available for further use if needed during the transformation process.

### 3.3 Categories

The categories table contains 8 records.

No specific data quality issues were recorded for this table during our initial exploration.

### 3.4 Products

The products table contains 48 records.

We found that 5 products have missing values in the cost_price column.

The affected product SKUs are:

- SKU-0008
- SKU-0017
- SKU-0023
- SKU-0030
- SKU-0042

Missing cost prices could affect calculations involving product costs and profit. We will preserve these missing values rather than assume what the prices should be.

### 3.5 Orders

The orders table contains 1,500 records.

One of the issues we found was that some order totals were unusual:

- 15 orders have a total amount of zero.
- 1 order has a negative total amount.

We also noticed that the order status values are not written consistently. For example, the same completed status appears in different forms, such as completed, Completed and COMPLETE.

The different capitalisation could cause problems when grouping or counting orders by status.

We will need to review these records during transformation, especially because incorrect handling of order totals could affect revenue analysis. The status values will also need to be standardised.

### 3.6 Order Items

The order_items table contains 3,651 records.

During our exploration, we found 5 records with negative quantities.

Since quantities are used when calculating the number of products sold and revenue, these records will need further consideration before they are used in the analytical models.

We will retain the original records in staging and investigate how they should be handled during transformation.

### 3.7 Payments

The payments table contains 1,583 records.

We identified two missing-value issues:

- 85 records have missing transaction references.
- 302 records have missing paid_at values.

Missing transaction references may make it difficult to trace individual payment transactions, while missing payment dates may affect analysis that depends on when payments were made.

We will preserve these values in staging and consider the payment status when deciding how to handle them during transformation.

## 4. How These Findings Will Be Handled

The findings from our exploration will help guide the next stages of the project.

Since we are using a separate data warehouse, the original source data will first be loaded into the staging schema.

We will keep the source values in staging rather than making changes to the original database.

During the transformation stage, we will address relevant issues where necessary. This may involve:

- Standardising inconsistent values, such as order statuses.
- Checking missing values before using them in calculations.
- Reviewing unusual quantities and order totals.
- Checking that relationships between tables are valid.
- Adding tests to help identify data quality problems.

Not every missing or unusual value will automatically be removed. We will consider how each issue affects the analysis before deciding what to do with it.