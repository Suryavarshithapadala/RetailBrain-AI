# RetailBrain AI – L0 Task 03
## Data Inspection and Issue Log

**Business:** Nisha's Bread Basket (fictional/synthetic dataset)  
**Period:** 7–20 December 2026  
**Stores:** ST01 – College Corner; ST02 – Family Fresh  
**Purpose:** Inspect the original records, identify confirmed problems and unresolved questions, explain their impact, and specify evidence needed. This task does not clean or delete source records.

## 1. Inspection summary

- 55 transaction records in `data/raw/orders.csv`.
- 56 item-line records in `data/raw/order_items.csv`.
- 56 upload-provenance records in `data/raw/raw_order_uploads.csv`.
- 27 received daily reports out of 28 expected store-day reports.
- One confirmed zero-sales report: ST01 on 10 December 2026.
- One missing report: ST02 on 16 December 2026.

## 2. Issue log

| Issue ID | Record(s) / location | Classification | Observation and evidence | Possible impact | Evidence needed / recommended follow-up |
|---|---|---|---|---|---|
| I-01 | `RAW-0009`, `RAW-0056`; `ORD-1009` | Confirmed repeated upload; transaction duplication not established | The same order ID `ORD-1009` appears in `counter_upload_week1.csv` and `manual_reupload_week1.csv`. The upload timestamps are 9 Dec 2026 11:15 and 10 Dec 2026 08:10. The transaction register contains one `ORD-1009` row (gross ₹180, discount ₹10, net ₹170). | Counting both upload rows as separate sales would double-count one transaction. | Compare the original source exports or POS transaction reference and upload/audit logs. Preserve both upload records as provenance; verify that the transaction is counted once. |
| I-02 | Tracker row ST02, 16 Dec 2026; `ORD-1037`, `ORD-1038` | Confirmed missing report; sales amount is a plausible reconciliation, not confirmed report content | `report_tracker.csv` marks ST02 on 16 Dec as `MISSING`. The order register contains `ORD-1037` (₹50, 1 unit) and `ORD-1038` (₹120, 2 units), totalling ₹170 gross, 2 orders and 3 units. | Received daily-report totals are lower than transaction-register totals; report coverage is incomplete. | Obtain the original ST02 daily report, POS close-out, or manager confirmation. Do not fabricate a report or label the missing day as zero sales. |
| I-03 | `daily_reports.csv` aggregate vs `orders.csv` aggregate | Coverage-related reconciliation gap | Order register: ₹7,210 gross, ₹10 discount, ₹7,200 net, 55 orders, 148 units. Received reports: ₹7,040 gross, ₹10 discount, ₹7,030 net, 53 orders, 145 units. Difference: ₹170 gross/net, 2 orders and 3 units; it matches the two ST02 orders on the missing date. | A reader may incorrectly assume the received reports cover all 28 store-days. | Reconcile only after obtaining the missing report. Keep transaction-register totals and received-report totals separately labelled in preliminary analysis. |
| I-04 | `ORD-1055`; `ITEM-0055`, `ITEM-0056`; ST01 report 12 Dec | Unusual but explained business event; not a confirmed error | `ORD-1055` is labelled “College event bulk order”; 24 White Bread + 16 Whole Wheat Bread = 40 units and ₹1,760. ST01's 12 Dec daily report includes 3 orders, 44 units and ₹1,980, consistent with this order plus the other two ST01 orders that day. | Including the bulk event in routine-demand averages may distort normal daily demand. | Retain the order. For routine-demand analysis, show the event separately and seek event invoice/order confirmation if available. |
| I-05 | Similar item combinations in `orders.csv` and `order_items.csv` | Genuine-looking similar purchases; duplicate status unproven | Similar quantities/products can occur for different customer IDs. Similarity alone does not establish a duplicate transaction. | Incorrectly deleting a genuine purchase would understate sales. | Compare order IDs, customer IDs, timestamps, store, channel and original receipts/POS references before deciding. |
| I-06 | `RPT-ST01-20261210`; ST01 orders on 10 Dec | Confirmed zero-sales report; not a missing report | ST01's 10 Dec report is `RECEIVED` with 0 orders, 0 units and ₹0 sales. No ST01 order appears in `orders.csv` for that date. | Treating zero sales as missing data would misstate reporting coverage and store activity. | Retain as a received zero-sales report. If required, verify against the store's POS close-out. |
| I-07 | `orders.csv` joined to `order_items.csv` | Data-grain / aggregation risk, not a confirmed source error | The order register is one row per order; the item file is one row per order line. `ORD-1055` has two item rows. Repeating order-level amounts on each joined item row and summing them would overstate sales. | A careless join-and-sum can double-count order totals, especially for multi-line orders. | Aggregate order totals at order grain and item quantities/line totals at item grain; document the grain of each output. |

## 3. Confirmed mistakes vs genuine activity vs unresolved cases

### Confirmed operational/data conditions
- One repeated upload of `ORD-1009` is visible in upload provenance. This confirms a repeated upload record, not a second sale.
- ST02's 16 Dec report is marked missing in the tracker.
- ST01's 10 Dec report is a received zero-sales report.

### Genuine activity that should be preserved
- `ORD-1055` is explicitly identified as a college-event bulk order.
- Similar product/quantity combinations under different customer/order IDs must not be deleted based on similarity alone.

### Unresolved / requires evidence
- The missing ST02 16 Dec report's original contents have not been recovered. The ₹170 / 2-order / 3-unit transaction-register amount is a plausible explanation for the aggregate difference, not a substitute for the missing report.
- Whether the repeated upload was caused by a manual retry should be confirmed from source-system audit evidence if available.

## 4. Impact on preliminary analysis

1. The received daily reports cover 27 of 28 expected store-days.
2. The order register and received-report totals must be shown separately until the missing report is obtained.
3. Upload history must be treated as provenance, not as the transaction count.
4. The bulk event should be disclosed separately when discussing routine demand.
5. Similar purchases should remain included unless independent evidence proves duplication.
6. Order-level and item-level figures must not be summed at the wrong data grain.

## 5. Task 03 conclusion

The inspection identified a repeated upload record, a missing daily report, a coverage-related reconciliation gap, a clearly labelled bulk event, a confirmed zero-sales report, and an aggregation-grain risk. No raw record is deleted or corrected in Task 03. All uncertain cases are carried forward for evidence-based handling in Task 04.

**Reproducibility:** Review the source files listed in `data/DATA_DICTIONARY.csv` and compare the record IDs listed in this issue log. The source dataset is synthetic and is not evidence of real customer transactions.
