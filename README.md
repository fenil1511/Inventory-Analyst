# Inventory Management Data Cleaning Using Python & Pandas

## Project Overview

This project focuses on cleaning and preparing a raw inventory management dataset using Python and Pandas. The dataset contains transaction records, product information, supplier details, and warehouse information.

The main objective is to transform inconsistent and messy raw data into structured, reliable datasets that can be used for further analysis, reporting, and dashboard development.

## Dataset Structure

The project uses four tables:

- **Fact Transactions:** Transaction IDs, dates, product IDs, supplier IDs, warehouse IDs, transaction types, quantities, prices, and stock information.
- **Product Dimension:** Product names, categories, unit costs, selling prices, and reorder levels.
- **Supplier Dimension:** Supplier names, locations, ratings, and contact numbers.
- **Warehouse Dimension:** Warehouse-related information.

## Data Cleaning & Transformation

### 1. Transaction Data Cleaning
- Standardized multiple date formats into a consistent datetime format.
- Cleaned product, supplier, and warehouse IDs.
- Standardized transaction types such as Sale, Purchase, and Return.
- Removed unnecessary characters and formatting inconsistencies from numeric columns.
- Converted quantity, unit price, total amount, and stock on hand into numeric data types.
- Identified and handled negative quantities.
- Recalculated missing quantities using available transaction amounts and unit prices.

### 2. Supplier Data Cleaning
- Cleaned supplier names, city names, and state names.
- Standardized inconsistent city and state spellings.
- Converted supplier ratings into numeric values.
- Cleaned phone numbers by removing special characters.
- Identified invalid phone numbers based on their length.

### 3. Product Data Cleaning
- Identified duplicate product IDs and removed duplicate records.
- Standardized product names and categories.
- Corrected inconsistent category names using mapping dictionaries.
- Converted unit cost, selling price, and reorder level into numeric formats.

### 4. Missing Value Handling
- Merged product reference information into the transaction table using `product_id`.
- Filled missing purchase prices using product unit cost.
- Filled missing sales prices using product selling price.
- Investigated return transaction prices using product selling price as a reference.
- Calculated missing transaction amounts using quantity and unit price.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Regular Expressions (Regex)
- CSV Data Processing

## Key Pandas Functions Used

`read_csv()`, `drop_duplicates()`, `duplicated()`, `str.replace()`, `str.extract()`, `to_numeric()`, `to_datetime()`, `fillna()`, `merge()`, `loc[]`, `isna()`, `notna()`, `groupby()`, and `to_csv()`.

## Project Outcome

- Transformed raw inventory data into structured datasets.
- Improved consistency across transaction, product, and supplier records.
- Applied business rules to handle missing values.
- Prepared cleaned CSV files for future SQL analysis and Power BI dashboard development.

## Learning Outcomes

Through this project, I gained practical experience in:
- Real-world data cleaning and preprocessing.
- Handling missing, duplicate, and inconsistent records.
- Applying conditional transformations using Pandas.
- Joining fact and dimension tables.
- Understanding business logic during data-quality validation.

---

**Project Status:** Data Cleaning & Preprocessing
