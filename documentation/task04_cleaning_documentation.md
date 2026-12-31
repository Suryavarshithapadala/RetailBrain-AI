# RetailBrain AI – Task 04: Evidence-Based Data Cleaning

## Purpose
Create reviewed copies of the source records while preserving the original raw files. The dataset is synthetic and represents the fictional Nisha's Bread Basket business.

## Reproducibility
From the repository root, run:

```bash
python src/clean_task04.py
```

The script reads source files from `data/raw/` and writes outputs to `data/processed/`. It does not edit or overwrite the raw source files.

## Cleaning decisions
1. **Repeated upload reference:** `RAW-0009` and `RAW-0056` both refer to `ORD-1009`. The order register contains one `ORD-1009` transaction. Keep the transaction once and retain both upload references in `cleaned_upload_audit.csv`; classify the second reference as repeated upload evidence, not a second sale.
2. **Bulk order:** Keep `ORD-1055` and its two item lines (40 units). Its college-event note makes it important to distinguish event demand from routine demand, not to delete it.
3. **Similar purchases:** Keep separate orders from different customers. Similar product/quantity combinations do not prove duplication.
4. **Zero-sales report:** Keep the ST01 report for 10 Dec 2026 (zero orders, zero units, ₹0) as a valid received report.
5. **Missing report:** Keep ST02 for 16 Dec 2026 marked `MISSING` in the tracker. Do not invent a daily report. The two order-register transactions on that date total ₹170 gross, 2 orders and 3 units; this is a plausible reconciliation lead, not proof of the missing report's contents.
6. **Data grain:** Keep order headers and item lines in separate files. An order can have multiple item lines, so order-level totals must not be summed after a one-to-many join.

## Expected outputs
- `data/processed/cleaned_orders.csv` – reviewed order-header copy.
- `data/processed/cleaned_order_items.csv` – reviewed item-line copy.
- `data/processed/cleaned_upload_audit.csv` – every upload row retained with classification.
- `data/processed/cleaning_decision_log.csv` – decisions, evidence and status.
- `data/processed/cleaned_report_tracker.csv` – tracker copy preserving missing status.
- `data/processed/cleaned_daily_reports.csv` – received report copy, including the zero-sales report.

## Expected checks
- 55 order headers retained.
- 56 item lines retained.
- 56 upload records retained in the audit; one repeated upload reference flagged.
- 28 tracker rows retained, including the one missing ST02 store-day.
- No raw file is modified.

## Limitations
The work is based only on the supplied synthetic records. No external receipt, payment confirmation, or missing report image is available. Therefore the repeated upload is classified at the upload-reference level, and the missing report remains unresolved.
