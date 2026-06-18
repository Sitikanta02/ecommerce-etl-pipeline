# E-Commerce ETL Pipeline using Python, PostgreSQL and PySpark

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using Python, PostgreSQL, SQLAlchemy, and PySpark.

The pipeline processes e-commerce customer transaction data, stores it in PostgreSQL, and generates business insights using SQL and Spark.

## Technologies Used

* Python
* Pandas
* PostgreSQL
* SQLAlchemy
* PySpark
* SQL
* VS Code

## Dataset Information

The dataset contains 5000 customer transactions with:

* Customer ID
* Order ID
* Product Category
* Quantity
* Revenue
* Payment Method
* Customer Rating
* Delivery Time

## ETL Workflow

### Extract

Read CSV dataset using Pandas.

### Transform

* Renamed columns
* Converted date formats
* Cleaned and prepared data

### Load

Loaded transformed data into PostgreSQL using SQLAlchemy.

## SQL Analysis

Performed analysis using SQL queries:

* Revenue by Product Category
* Revenue by City
* Average Customer Rating
* Returning Customer Analysis
* Top Orders Analysis

## PySpark Analysis

Performed Spark DataFrame operations:

* Revenue by Product Category
* Revenue by City
* Payment Method Analysis
* Customer Rating Analysis
* Returning vs New Customer Analysis
* Top Revenue Orders

## Project Structure

Ecommerce_project/
│
├── Data/
├── Scripts/
├── Sql/
├── output/
├── requirements.txt
└── README.md

## Key Outcomes

* Processed 5000 customer records
* Built a complete ETL pipeline
* Loaded data into PostgreSQL
* Performed SQL analytics
* Implemented Spark-based data analysis

## Future Improvements

* AWS S3 Integration
* Apache Airflow Scheduling
* Power BI Dashboard
