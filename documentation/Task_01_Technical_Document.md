# RetailBrain AI – L0 Task 01 Technical Document

**Business:** Nisha's Bread Basket (fictional)  
**Task:** Create your business and its reports  
**Reporting period:** 7–20 December 2026  
**Data classification:** Synthetic / invented data  

## 01. Objective

The objective of L0 Task 01 is to define a small fictional bread-shop business and create a connected set of records that can be used to investigate its sales. The business must contain two stores, at least two bread products, two purchase channels and two consecutive weeks of records. The dataset must also represent a discount, two genuine similar purchases, a large event order, a confirmed zero-sales report and a missing report.

Success for this task means that the business assumptions are documented, all required scenarios are represented, the source records can be identified, and the relationships between files are clear. All records created for this task are synthetic and are not real business data.

## 02. Approach

A fictional business named Nisha's Bread Basket was defined with two stores: College Corner, Family Fresh. Three bread products were included: White Bread, Whole Wheat Bread and Multigrain Bread. Customers can purchase through Counter and Online channels.

The reporting period is 7 December 2026 through 20 December 2026, covering 14 consecutive calendar days. Each store is expected to submit one daily report by 9:00 AM on the following day. The report tracker is checked at 10:00 AM. A received report with zero orders and zero sales is treated as confirmed zero sales. If no report has arrived by the check time, its status is MISSING and its sales value is not assumed to be zero.

The records were separated into store/product reference data, order headers, order items, raw upload evidence, daily reports and a report tracker. This separation makes the source and relationship of each record easier to inspect.

## 03. Technical Decisions

CSV was selected because it is readable, easy to inspect in spreadsheet software and straightforward to process with Python and Pandas. Separate files were used for stores, products, orders and order items to avoid repeating master data in every transaction row.

Stable identifiers (store_id, product_id, order_id, order_item_id and raw_record_id) connect the files. A transaction ID is distinct from an upload-record ID: the same order_id may appear in more than one upload record if a source file was uploaded twice. This preserves evidence rather than silently deleting it.

Discount amount, gross amount and net amount are stored separately. A bulk event order is labelled with a distinct order_type. The report tracker records expected and received report states so that a missing report cannot be confused with a zero-sales report.

## 04. Implementation

The repository contains reference CSV files for stores and products; raw CSV files for orders, order items, upload provenance, daily reports and report tracking; a data dictionary; a Python validation script; and a README.

Python and Pandas are used by src/validate_task01.py to load the CSV files and check the required scope and relationships. The script reports PASS or FAIL for each check and exits with an error if any required check fails. The script does not perform data cleaning or delete suspicious records; that work is reserved for a later task.

## 05. Experiments

The initial dataset was checked for the presence of two stores, at least two products, both Counter and Online channels, and a 14-day date span. Referential checks verified that order-item rows point to existing orders and products. Additional checks looked for a discount, the college event order, a confirmed zero-sales report, a missing report and repeated order IDs in the upload log.

The dataset intentionally includes two separate order IDs for two customers who bought the same product and quantity. These are valid similar purchases, not duplicate transactions. The repeated upload is represented separately in raw_order_uploads.csv so that its provenance can be investigated later.

## 06. Results

The generated dataset contains 2 stores, 3 products, 55 unique transaction-register orders and 56 order-item lines across 14 consecutive days. Both purchase channels are represented: Counter, Online.

The report tracker contains 28 expected store-day reports: 27 reports are marked RECEIVED and 1 is marked MISSING. The received reports include 1 confirmed zero-sales report. The upload log contains 1 additional repeated upload record for an existing order ID. The college event order contains 40 loaves. The transaction register has gross sales of ₹7,210, discounts of ₹10 and net sales of ₹7,200; these are synthetic dataset totals, not real business results.

The validation output is saved at reports/task01_validation_output.txt. Screenshots of the repository and execution can be added after the files are uploaded to GitHub and the script is run on the student's computer.

## 07. Challenges

A key design challenge was representing similar purchases without treating them as duplicates. The solution was to give each genuine purchase a separate order_id and customer_id, while retaining a repeated order_id only in the upload-provenance file to represent a repeated upload.

Another important distinction was between a report that confirms zero sales and a report that has not arrived. The daily report file contains the confirmed zero-sales report, while the report tracker marks the unreceived report as MISSING without assigning a sales total.

## 08. Limitations

All business details, customers, transactions, timestamps, quantities and amounts are invented synthetic data. They are suitable for practising data preparation and validation but cannot establish real customer behaviour or real demand.

The product prices are fixed assumptions for this task. The dataset covers only 14 days and is too small to support reliable seasonal forecasting. The repeated upload is recorded in the upload log; the transaction register remains a distinct-order register for this initial task. Conflicting source totals and evidence-based reconciliation can be explored in later tasks if the task dataset requires them.

## 09. Reproducibility

Use Python 3.10 or later. Clone or download the RetailBrain-AI repository, install dependencies with `pip install -r requirements.txt`, and run `python src/validate_task01.py` from the repository root. The input CSV files are included in data/reference and data/raw. The validation script prints each check and a summary. No API key or external service is required to reproduce these checks.

## 10. References

The primary task requirements are the L0 Task 01 instructions and the project engineering brief supplied by the programme. The document structure follows the Quasar Technical Document Template supplied for the project. The datasets are synthetic and were created for this submission; they are not downloaded from an external source. Python and Pandas are used for validation. Generative AI assistance was used to help plan the data structure, draft documentation and prepare validation logic; the student should review, run and understand all submitted files before submission.

