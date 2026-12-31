# Task 06 – Owner Questions and Test Changes

## Purpose
This task evaluates what the fictional bakery owner can and cannot learn from the supplied 7–20 December 2026 dataset. It also tests how changes in question wording alter the analytical scope, and demonstrates a separate-copy, restore and reproduce workflow.

## Run
From the repository root:

```powershell
python src/test_task06.py
```

The script uses only the Python standard library. It reads original CSV files from `data/raw/` and does not modify them.

## Outputs
- `reports/task06_owner_questions.csv` – answerable and unanswerable owner questions, evidence and limitations.
- `reports/task06_wording_tests.csv` – equivalent and scope-changing wording tests.
- `reports/task06_change_reproduction.csv` – baseline, scenario and restored-copy comparison.
- `reports/task06_test_summary.md` – human-readable findings.
- `data/processed/task06_tests/` – separate baseline, scenario and restored copies of the order and item files.

## Interpretation rules
- “Net sales” means the recorded order-header net amount after recorded discounts; it does not mean cash deposited, payment settlement or profit.
- The date range 7–20 December is treated as inclusive unless the question explicitly says otherwise.
- “Regular orders only” excludes the college-event order type and is a different scope, not a correction to the all-order total.
- The missing ST02 report for 16 December remains unresolved. The order register is useful evidence but does not recreate the missing report.
- The scenario excluding ORD-1055 is an analysis-only test copy. The order remains in the baseline and restored copies and in the original raw data.

## Reproducibility and safeguards
The script copies source records into separate folders, changes only the scenario copy, restores a fresh copy from the original source, compares SHA-256 hashes and totals, and checks that raw file hashes are unchanged. Re-run the same command to reproduce the outputs. Do not edit the original `data/raw/` files.

## Limitations
All records are invented synthetic data for this project. The dataset does not contain bank statements, payment settlement records, ingredient costs, payroll, operating expenses, inventory movements or enough history for a reliable next-month forecast.
