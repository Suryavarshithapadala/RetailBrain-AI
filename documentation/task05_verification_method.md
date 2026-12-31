# Task 05 – Independent Sales Verification

## Objective
Independently verify the final sales summary for one store across two consecutive weeks by recalculating from original records and comparing the result with daily reports.

## Selected scope
- Store: ST01 – College Corner
- Week 1: 7–13 December 2026
- Week 2: 14–20 December 2026

## Verification approach
1. Read the original order register (`data/raw/orders.csv`).
2. Reconstruct item quantities and item-line gross from `data/raw/order_items.csv`.
3. Check that each order's item-line gross equals its order-header gross.
4. Recalculate order count, units, gross, discount, and net by day and by week.
5. Compare each day's independently calculated values with the original daily report.
6. Keep gross, discount, and net as separate measures. Do not add order-level totals across repeated item rows.

## Interpretation rules
- Week 1 includes synthetic college-event order ORD-1055. It is a valid recorded order in this dataset, but should be separated when discussing routine demand.
- The missing report is for ST02 on 16 December, not ST01. ST01 has daily reports for all 14 selected dates.
- A match demonstrates internal consistency among the supplied records. It does not prove external payment settlement.
- The dataset is synthetic and must not be represented as real business transactions.

## Run instructions
From the repository root:
```powershell
python src/verify_task05.py
```

The script creates:
- `reports/task05_independent_verification.csv`
- `reports/task05_daily_reconciliation.csv`
- `reports/task05_verification_summary.md`

The script reads original raw files and does not modify them. It uses only Python's standard library.
