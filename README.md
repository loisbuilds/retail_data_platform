Online Retail Data Platform

1. Project Overview

The Online Retail Data Platform is an end-to-end data engineering project designed to extract, load, transform, and analyse data from an online retail business.

The project uses a PostgreSQL source database and aims to build a separate data warehouse using a dimensional modelling approach. Data will be processed into analytics-ready models to support business reporting and decision-making.

2. Problem Statement

Online retail businesses generate data across multiple operational areas, including customers, products, orders, payments, and addresses.

Without a structured data pipeline and centralised analytical environment, extracting meaningful insights from these separate datasets can be challenging.

This project addresses that challenge by developing a data pipeline and analytical warehouse that organise operational data into a structure suitable for reporting and business analysis.

3. Project Objectives

- Extract data from a PostgreSQL source database.
- Load source data into a separate data warehouse.
- Implement full and incremental data loading.
- Design a dimensional data model using a star schema.
- Transform raw data into analytics-ready models using dbt.
- Implement data quality checks and testing.
- Perform SQL-based business analysis.
- Document the architecture, processes, and findings.

4. Technology Stack

Planned tools — to be updated as implementation progresses.

- Database: PostgreSQL
- Data transformation: dbt
- Programming language: Python (subject to final extraction approach)
- Data ingestion: To be confirmed
- Version control: Git and GitHub
- Development environment: Visual Studio Code

5. Data Sources

The project uses an online retail PostgreSQL database containing seven operational tables:

- Categories
- Customers
- Addresses
- Products
- Orders
- Order Items
- Payments

6. Project Architecture

To be documented after the warehouse and pipeline architecture have been designed.

7. Data Modelling

The warehouse will use a dimensional modelling approach, including fact and dimension tables.

Detailed entity relationships, table grains, and modelling decisions will be documented during implementation.

8. Data Pipeline

Extraction, loading, incremental processing, and error-handling implementation will be documented as development progresses.

9. Data Quality and Testing

Data quality checks, dbt tests, and validation results will be documented here.

10. Business Analysis

SQL analysis will explore:

- Monthly revenue and month-over-month growth.
- Top-performing products and categories.
- Customer lifetime value.
- Payment success rates.
- New versus returning customers.

11. Project Setup

Setup instructions, dependencies, and execution steps will be added as the project becomes runnable.

12. Results and Key Findings

To be completed after implementation and analysis.

13. Author

Lois