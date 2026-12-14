# Online Retail Data Platform

## Project Overview
This project focuses on building a data pipeline for an online retail store. The source data is stored in a PostgreSQL database, and the goal is to extract the data, load it into a separate warehouse, and transform it into a star schema using dbt for analysis.

## Tools Used

- PostgreSQL
- Python
- pandas
- SQLAlchemy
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

git clone https://github.com/loisbuilds/retail_data_platform.git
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

Ensure your local PostgreSQL server is running and the warehouse database (retail_dw) has been created before running the pipeline. The source database connection details should be configured in the .env file. 

**Note:** Database credentials should be stored in .env and never committed to Git.

## Project Architecture

The diagram below shows how data moves from the source database through the Python pipeline and dbt transformations, to the final analytics warehouse.

![Project Architecture](docs/architecture.png)

## Extraction and Loading

Extraction Method: Option 1 - Python

Python was selected for the extraction and loading process because it provides more control over the pipeline and offered an opportunity to practise Python, pandas and SQLAlchemy.

The pipeline extracts all seven source tables from the Supabase PostgreSQL database and loads them into the staging schema of the local PostgreSQL warehouse.

Categories, products, customers and addresses are loaded using full refreshes, while orders, order items and payments use incremental loading based on the updated_at column.

The pipeline uses watermarks to track the last successful load. Order items are extracted in chunks to avoid loading the entire table into memory. Upserts are used for incremental tables to prevent duplicate records when the pipeline runs again.

The pipeline also includes connection retries, error handling and logging.

If a connection fails, the pipeline retries the connection up to three times. Errors are recorded in the pipeline log. After correcting the connection issue, the pipeline can be run again. Watermarks are updated after successful loads to support recovery without creating duplicate records.

Pipeline execution records, including timestamps, extraction and loading information, and errors, are stored in logs/pipeline.log.

The source database is accessed in read-only mode. All warehouse data is written to the local PostgreSQL database.

## Data Modelling

The warehouse model was designed with the required SQL analysis questions in mind, as well as the structure and contents of the source data. This helped determine which tables to create, what information to include in them, and how they should relate to one another.

The warehouse consists of two fact tables and three dimension tables.

**Fact Tables**

- fct_order_items
- fct_payments

**Dimension Tables**

- dim_customer
- dim_product
- dim_date

### Warehouse ERD
The diagram below shows how the fact tables relate to the dimension tables in the warehouse.

```mermaid
erDiagram
    dim_product ||--o{ fct_order_items : describes
    dim_customer ||--o{ fct_order_items : purchases
    dim_date ||--o{ fct_order_items : dates

    dim_customer ||--o{ fct_payments : pays

    dim_product {
        int product_key PK
        int product_id UK
        string product_name
        string sku
        string category_name
        boolean is_active
    }

    dim_customer {
        int customer_key PK
        int customer_id UK
        string first_name
        string last_name
        date signup_date
        boolean is_active
    }

    dim_date {
        int date_key PK
        date full_date UK
        int day
        int month
        string month_name
        int quarter
        int year
    }

    fct_order_items {
        int order_item_id PK
        int order_id
        int product_key FK
        int customer_key FK
        int date_key FK
        int quantity
        decimal unit_price
        decimal discount_pct
        string order_status
    }

    fct_payments {
        int payment_id PK
        int order_id
        int customer_key FK
        int date_key FK
        string payment_method
        string payment_status
        decimal amount
    }
```

### Fact Table Grain

fct_order_items: One row represents a product line within an order.
fct_payments: One row represents a recorded payment transaction.

### Modelling Decision

The two fact tables are kept separate because sales line items and payment transactions represent different processes and have different grains. Combining them could multiply rows and lead to inaccurate aggregations.

The dim_product table also includes the category name to support category-level analysis without creating an additional category dimension.

The complete warehouse design decisions are documented in docs/warehouse_erd.md.

## How to Run

### 1. Run the Python Pipeline
From the main project folder, with the virtual environment activated, run:

```bash
python src/main.py
```

This extracts the source data and loads it into the local warehouse staging schema.

### 2. Run dbt
Install the dbt packages:

```bash
dbt deps --project-dir dbt_project
```

Load the seed file:

```bash
dbt seed --project-dir dbt_project
```

Build the staging and analytics models:

```bash
dbt run --project-dir dbt_project
```

Run the data quality tests:

```bash
dbt test --project-dir dbt_project
```

### 3. Generate dbt Documentation

Generate the dbt documentation:

```bash
dbt docs generate --project-dir dbt_project
```

To view the documentation and model lineage:

```bash
dbt docs serve --project-dir dbt_project
```

## SQL Analysis

The SQL analysis queries are saved in sql/analysis_queries.sql.

The queries cover:

- Monthly revenue compared with the previous month.
- Top five products by revenue within each category.
- Customer lifetime value and customer tiers.
- Payment success rate by payment method.
- New and returning customers by month.

Each query includes a short interpretation of its results.

## Data Quality

The data quality checks and identified source data issues are documented in docs/data_quality.md.

## dbt Model Lineage

The screenshot below shows the relationships and dependencies between the dbt models.

![dbt Model Lineage](docs/dbt_lineage.png)