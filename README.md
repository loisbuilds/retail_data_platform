# Online Retail Data Platform

## Project Overview
This project focuses on building a data pipeline for an online retail store. The source data is stored in a PostgreSQL database, and the goal is to extract the data, load it into a separate warehouse, and transform it into a star schema using dbt for analysis.

## Tools Used

- PostgreSQL
- Python
- dbt
- Git & GitHub
- Supabase

## Project Setup

### Prerequisites
- Python
- Git
- PostgreSQL

### Setup Instructions

Clone the repository:

```bash

git clone
https://github.com/loisbuilds/retail_data_platform.git
```
Move into the project folder:

```bash
cd retail_data_platform
```

Create a virtual environment:

```bash
python -m venv retail_venv
```

Activate the virtual environment (Git Bash on Windows):

```bash
source retail_venv/Scripts/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```bash
cp .env.example .env
```

Add the required database connection details to .env file.

**Note:** Database credentials should be stored in .env and never committed to Git.

## How to Run

## Project Architecture

## Extraction and Loading

## Data Modelling
The warehouse model was designed with the required SQL analysis questions in mind, as well as the structure and contents of the source data. This helped determine which tables to create, what information to include in them, and how they should relate to one another.

The warehouse consists of two fact tables and three dimension tables:

**Fact Tables**

- fact_order_item
- fact_payment

**Dimension Tables**

- dim_customer
- dim_product
- dim_date

### Warehouse ERD
The diagram below shows how the fact tables relate to the dimension tables in the warehouse.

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

### Fact Table Grain

fact_order_item: One row represents a product line within an order.
fact_payment: One row represents a recorded payment transaction.

### Modelling Decision
The two fact tables are kept separate because sales line items and payment transactions represent different processes and have different grains.