# Task 05 – Independent Sales Verification

## Scope and method
- Store: ST01 – College Corner.
- Week 1: 7–13 December 2026; Week 2: 14–20 December 2026.
- Recomputed order count and gross/discount/net values from original `data/raw/orders.csv`.
- Recomputed units from original `data/raw/order_items.csv`.
- Checked each order's item-line gross against its order-header gross.
- Compared each day with original `data/raw/daily_reports.csv`.
- Original raw files were read only and were not changed.

## Weekly results

| Period | Orders | Units | Gross (₹) | Discount (₹) | Net (₹) | Daily reports |
|---|---:|---:|---:|---:|---:|---|
| Week 1 | 13 | 63 | 2920 | 10 | 2910 | All match |
| Week 2 | 14 | 29 | 1560 | 0 | 1560 | All match |

## Findings
- Daily reconciliation result for all 14 ST01 dates: all 14 match.
- The order-header gross for every order was checked against the sum of its item lines.
- The order-level discount is kept separate: gross minus discount equals net.
- The college-event bulk order (ORD-1055) is included in Week 1 because it is a recorded order. It should also be identified separately when interpreting routine demand.
- ST01 has a received daily report for each date in the selected two-week period. The missing report identified elsewhere belongs to ST02 on 16 December and does not affect this ST01 verification.

## Difference from preliminary summary
- The Task 02 preliminary summary was a combined two-store view. This task independently verifies only ST01, so its figures are a store-level subset and must not be compared directly with the combined totals.
- For ST01, the independently recomputed two-week totals are the sum of the two weekly rows above.

## Limitations
- The dataset is synthetic and demonstrates a verification method; it is not evidence of real commercial transactions.
- Agreement between the order register, item lines, and daily reports establishes internal consistency within these supplied records, not external proof such as payment receipts or bank settlement.
- A matching daily report does not independently prove customer identity or payment completion.

## Reproduction
From the project root run: `python src/verify_task05.py`.
The script creates `reports/task05_independent_verification.csv` and `reports/task05_daily_reconciliation.csv`.
