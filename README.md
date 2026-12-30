# RetailBrain AI

**L0 – Task 01: Create your business and its reports**

RetailBrain AI is a student project that begins with investigating the sales records of a fictional two-store bakery business, Nisha's Bread Basket. The longer-term goal is to build a reliable retail decision-support assistant.

## Important data notice
All business names, store profiles, customers, orders, report timestamps, quantities and sales amounts in this repository are **invented synthetic data** created for this learning task. They are not real customer or business records.

## Business scope
- Business: Nisha's Bread Basket (fictional)
- Stores: ST01 College Corner; ST02 Family Fresh
- Products: White Bread, Whole Wheat Bread, Multigrain Bread
- Sales channels: Counter and Online
- Reporting period: 7–20 December 2026 (14 consecutive calendar days)
- Reporting rule: each store's daily report is expected by 9:00 AM the following day and checked at 10:00 AM.

## Repository structure
```text
RetailBrain-AI/
├── data/
│   ├── reference/                 # store and product master data
│   ├── raw/                       # original synthetic transaction/report records
│   └── DATA_DICTIONARY.csv
├── documentation/
│   ├── Task_01_Technical_Document.md
│   └── RetailBrain_AI_L0_Task01.pdf
├── reports/
│   └── task01_validation_output.txt
├── src/
│   └── validate_task01.py
├── requirements.txt
└── README.md
```

## Data files
| File | Purpose |
|---|---|
| `data/reference/stores.csv` | Two fictional store profiles |
| `data/reference/products.csv` | Bread products and list prices |
| `data/raw/orders.csv` | Transaction register with unique order IDs |
| `data/raw/order_items.csv` | Product lines belonging to each order |
| `data/raw/raw_order_uploads.csv` | Consolidated upload provenance index; one order is intentionally shown in two upload records |
| `data/raw/uploads/` | The individual synthetic upload files referenced by the provenance index |
| `data/raw/daily_reports.csv` | Reports actually received, including one confirmed zero-sales report |
| `data/raw/report_tracker.csv` | All expected store-day reports and their receipt status |
| `data/DATA_DICTIONARY.csv` | Keys, relationships and file descriptions |

## Required scenarios represented
- Discounted order with discount stored separately from gross and net sales.
- Two different customers buying the same product and quantity as separate genuine orders.
- A 40-loaf college event bulk order, separated from routine orders by `order_type`.
- One received daily report confirming zero sales.
- One expected daily report not received by the 10:00 AM check, marked `MISSING`.
- One transaction represented in two upload records to preserve duplicate-upload evidence. The raw upload evidence is not silently deleted.

## Data relationships
- `orders.store_id` → `stores.store_id`
- `order_items.order_id` → `orders.order_id`
- `order_items.product_id` → `products.product_id`
- `daily_reports.store_id` → `stores.store_id`
- `report_tracker.store_id + business_date` identifies one expected report per store per day.
- `raw_order_uploads.order_id` links upload records to the transaction register. Repeated `order_id` values in this upload log are intentional evidence of a repeated upload.

## Reproduce the validation
Python 3.10+ is recommended.

```bash
pip install -r requirements.txt
python src/validate_task01.py
```

The validation script checks the required business scope, date coverage, relationships and special scenarios. It does not clean or delete records; cleaning and evidence-based reconciliation belong to later project tasks.

## Scope note
The daily report values are generated from the synthetic transaction register for this initial task. The intentionally repeated upload is preserved separately in the upload log so that it can be investigated in a later cleaning task. The missing report is represented in the tracker and is not interpreted as zero sales.
