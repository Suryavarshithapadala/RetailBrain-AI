# Task 02 – Preliminary Sales Summary (Unverified)

**Business:** Nisha's Bread Basket (fictional)  
**Period:** 7–20 December 2026  
**Prepared by:** Padala Surya Varshitha  
**Status:** Preliminary / unverified – prepared before data cleaning

## 1. Purpose

This report combines the available order, order-item, store, product, daily-report, reporting-tracker and upload-provenance records to show what the current files appear to say before cleaning. It is not the final verified sales result. The original files in `data/raw/` are retained unchanged.

## 2. Sources combined

| Source file | Purpose |
|---|---|
| `data/raw/orders.csv` | Order-level customer, store, channel, date and gross/discount/net values |
| `data/raw/order_items.csv` | Product, quantity, unit price and line total for each order |
| `data/reference/stores.csv` | Store IDs and store names |
| `data/reference/products.csv` | Product IDs, names and listed prices |
| `data/raw/daily_reports.csv` | Received store-day sales reports |
| `data/raw/report_tracker.csv` | Expected, received and missing report status |
| `data/raw/raw_order_uploads.csv` | Upload provenance and repeated upload evidence |

The combined working view is at `data/processed/preliminary_combined_order_items.csv`. It is at order-item level: one row per order line. Order-level and report-level amounts are repeated as context on each line and must not be summed from this line-level file. The summary CSV is calculated separately at the correct source grain.

## 3. Preliminary order-register view

The order register contains **55 unique orders** and the item register contains **56 order lines**.

| Measure | Preliminary figure |
|---|---:|
| Gross sales | ₹7,210 |
| Discounts | ₹10 |
| Net sales | ₹7,200 |
| Units in order items | 148 |
| Order count | 55 |

The sum of order-item line totals is ₹7,210, which matches the gross amount in the order register. This is an arithmetic cross-check, not an independent verification of the underlying transactions.

### Store-wise order-register view

| Store | Gross | Discounts | Net | Orders | Units |
|---|---:|---:|---:|---:|---:|
| College Corner (ST01) | ₹4,480 | ₹10 | ₹4,470 | 27 | 92 |
| Family Fresh (ST02) | ₹2,730 | ₹0 | ₹2,730 | 28 | 56 |
| **All stores** | **₹7,210** | **₹10** | **₹7,200** | **55** | **148** |

### Two-week order-register view

| Period | Gross | Discounts | Net | Orders | Units |
|---|---:|---:|---:|---:|---:|
| Week 1 (7–13 Dec) | ₹4,250 | ₹10 | ₹4,240 | 29 | 90 |
| Week 2 (14–20 Dec) | ₹2,960 | ₹0 | ₹2,960 | 26 | 58 |

These are preliminary register totals, not a conclusion about week-to-week business performance. The large college-event order is included.

### Channel view from the order register

| Channel | Gross | Discounts | Net |
|---|---:|---:|---:|
| Counter | ₹2,700 | ₹10 | ₹2,690 |
| Online | ₹4,510 | ₹0 | ₹4,510 |

### Product quantities from order items

| Product | Units | Line value |
|---|---:|---:|
| White Bread | 63 | ₹2,520 |
| Whole Wheat Bread | 41 | ₹2,050 |
| Multigrain Bread | 44 | ₹2,640 |
| **Total** | **148** | **₹7,210** |

## 4. Preliminary received-report view

The reporting tracker contains **28 expected store-day reports** for two stores over 14 days. It records **27 received reports** and **one missing report**. One received report confirms zero sales; that is a received report, not a missing report.

The 27 received daily reports sum to:

| Measure | Received-report subtotal |
|---|---:|
| Gross sales | ₹7,040 |
| Discounts | ₹10 |
| Net sales | ₹7,030 |
| Reported orders | 53 |
| Reported units | 145 |
| Reports received | 27 |

These figures are a subtotal of reports actually present in `daily_reports.csv`. They are not a complete 14-day reporting total because one store-day report is missing.

## 5. Difference requiring investigation

The order register shows ₹7,210 gross and ₹7,200 net, while the received daily reports show ₹7,040 gross and ₹7,030 net. The difference is **₹170**.

The tracker identifies the missing report as:

- Store: Family Fresh (ST02)
- Business date: 16 December 2026
- Expected by: 17 December 2026 at 9:00 AM
- Checked: 17 December 2026 at 10:00 AM
- Status: MISSING

The order register contains two orders for that store and date:

- `ORD-1037`: ₹50 gross, one unit
- `ORD-1038`: ₹120 gross, two units

Together they total ₹170 gross, three units and two orders. This exactly matches the difference between the order-register view and the received-report subtotal. It is a plausible explanation supported by the current files, but it remains an item to verify in later tasks rather than a silent correction at this stage.

## 6. Other uncertainties to carry forward

1. **Repeated upload evidence:** `raw_order_uploads.csv` has 56 upload records but 55 distinct order IDs. `ORD-1009` appears under both `counter_upload_week1.csv` and `manual_reupload_week1.csv` (upload records `RAW-0009` and `RAW-0056`). The order register contains one `ORD-1009` transaction. The upload records should not automatically be treated as two sales.
2. **Large event order:** `ORD-1055` is a college-event bulk order with ₹1,760 gross value and 40 units. It is a genuine separately labelled scenario in this synthetic dataset, but it may distort routine daily or weekly comparisons if not shown separately.
3. **Discount treatment:** `ORD-1009` has ₹180 gross, ₹10 discount and ₹170 net. Gross and net must not be mixed.
4. **Similar purchases:** Matching product and quantity combinations can be genuine purchases by different customers. Similarity alone is not proof of duplication.
5. **Synthetic data:** The business and all transactions are invented for this exercise. They are not real customer or shop records.

## 7. Traceability and reproducibility

Run the following from the project root:

```bash
python src/build_task02_preliminary.py
```

The script reads the source files listed above and creates:

- `data/processed/preliminary_combined_order_items.csv`
- `reports/task02_preliminary_summary.csv`

The combined file contains one row per order item and includes order, store, product, report-status and upload-provenance identifiers. The summary CSV keeps the order-register view separate from the received-daily-report view to avoid treating missing reports as zero sales.

## 8. Task 02 conclusion

The available records currently show an order-register net amount of **₹7,200** and a received-daily-report net subtotal of **₹7,030**. Reporting coverage is **27 of 28 expected reports**. The ₹170 difference is associated with the missing ST02 report for 16 December, and repeated upload evidence for `ORD-1009` needs careful handling. These findings are intentionally preserved as preliminary uncertainties for investigation in Task 03 and evidence-based cleaning in Task 04.
