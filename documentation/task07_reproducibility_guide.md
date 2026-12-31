# Task 07 – Reproducible Evidence Package

## Project
**RetailBrain AI – L0 Dataset Preparation**  
Business scenario: Nisha's Bread Basket (synthetic training dataset)

This guide explains how to inspect and reproduce the work completed for Tasks 01–06. All transactions and business records in this project are invented for the exercise; they are not real business transactions.

## 1. Project structure

| Location | Purpose |
|---|---|
| `data/reference/` | Store and product reference records |
| `data/raw/` | Original synthetic orders, order items, uploads, daily reports and report tracker |
| `data/raw/uploads/` | Original source-upload CSV files |
| `data/processed/` | Derived combined, cleaned and scenario-copy datasets |
| `src/` | Python validation, preparation, cleaning, verification and test scripts |
| `reports/` | Generated summaries, reconciliation results, issue logs and test outputs |
| `documentation/` | Task explanations, methods and this reproducibility guide |

Keep `data/raw/` unchanged. The scripts are intended to read raw inputs and write separate outputs under `data/processed/` and `reports/`.

## 2. Reproduction environment

- Python 3.9 or later recommended.
- Run commands from the repository root (the folder containing `src`, `data`, `reports` and `documentation`).
- The listed scripts use the Python standard library; no third-party package installation should be required for these scripts.

Check Python:
```powershell
python --version
```

## 3. Re-run the tasks

Run the following commands in order from the repository root:

### Task 01 – Validate the original dataset
```powershell
python src/validate_task01.py
```
Expected evidence: `reports/task01_validation_output.txt` and `reports/task01_validation_summary.txt`. The validation script checks the prepared source dataset.

### Task 02 – Build the preliminary combined dataset and summary
```powershell
python src/build_task02_preliminary.py
```
Expected outputs:
- `data/processed/preliminary_combined_order_items.csv`
- `reports/task02_preliminary_summary.csv`
- `reports/task02_preliminary_summary.md`

The combined file is at order-item-line grain. Order-level totals repeat across item lines, so do not sum repeated order-level values from that file. Use the separate summary outputs for order-level totals.

### Task 03 – Inspect and log data-quality issues
Task 03 is documented in:
- `documentation/task03_data_inspection_report.md`
- `reports/task03_issue_log.csv`

This task is a documented inspection and issue-classification step; no separate Task 03 Python script is included in the current project inventory. The inspection report identifies evidence needed and distinguishes confirmed observations from unresolved questions. It does not silently alter raw records.

### Task 04 – Create evidence-based cleaned copies
```powershell
python src/clean_task04.py
```
Expected outputs under `data/processed/`:
- `cleaned_orders.csv`
- `cleaned_order_items.csv`
- `cleaned_upload_audit.csv`
- `cleaning_decision_log.csv`
- `cleaned_report_tracker.csv`
- `cleaned_daily_reports.csv`

These are separate working copies. The repeated upload reference is retained in the audit trail rather than treated as a second sale. The college-event order and similar-looking purchases are not removed merely because they are unusual or similar.

### Task 05 – Independently verify one store across two weeks
```powershell
python src/verify_task05.py
```
Expected outputs:
- `reports/task05_daily_reconciliation.csv`
- `reports/task05_independent_verification.csv`
- `reports/task05_verification_summary.md`

The independent check covers ST01 – College Corner for 7–13 December and 14–20 December 2026. It reconstructs totals from original order and item records and compares them with daily reports.

### Task 06 – Test owner questions and wording/change scenarios
```powershell
python src/test_task06.py
```
Expected outputs:
- `reports/task06_owner_questions.csv`
- `reports/task06_wording_tests.csv`
- `reports/task06_change_reproduction.csv`
- `reports/task06_test_summary.md`
- separate baseline, scenario and restored copies under `data/processed/task06_tests/`

The scenario excluding order `ORD-1055` is a test copy only. It must not replace the baseline or raw records. The script checks that the original raw inputs remain unchanged and that the baseline can be restored.

## 4. Important findings and interpretation limits

The prepared synthetic dataset contains 55 order headers, 56 item lines and 148 units. The order register totals are gross ₹7,210, discounts ₹10 and net ₹7,200.

The report tracker expects 28 store-day reports; 27 are received and one is missing. The missing report is for ST02 on 16 December 2026. The order register contains ₹170 gross across two orders for that date. This is a plausible reconciliation lead, not proof that the missing report was received or that the report total should be silently amended.

There are 56 upload records but 55 unique order IDs. `ORD-1009` appears in two upload sources; the order register contains one order header. This is treated as repeated upload evidence, not an additional sale.

The college-event order `ORD-1055` is a large synthetic order. It is retained in the baseline and excluded only in a clearly labelled Task 06 scenario copy.

The dataset supports recorded-sales and report-coverage analysis. It does not establish bank deposits, profit, inventory movement, customer identity beyond supplied fields, or future demand. Do not present unsupported answers to those questions.

## 5. Final checks before submission

From the repository root:
```powershell
python src/validate_task01.py
python src/build_task02_preliminary.py
python src/clean_task04.py
python src/verify_task05.py
python src/test_task06.py
git status
```

Review the output files after each run. Re-running scripts may regenerate derived files. Confirm that `data/raw/` remains unchanged and that the baseline and scenario copies remain clearly separated.

For a clean Git working tree after committing:
```powershell
git status
```
Expected status:
```text
nothing to commit, working tree clean
```

## 6. Evidence and video

Use `reports/task07_evidence_index.csv` as the evidence checklist. The video script is in `documentation/task07_video_script.md`.

The video must be recorded by the project owner. Keep it within 15 minutes and explain:
1. The business scenario, scope and synthetic nature of the dataset.
2. How the records were combined and what the preliminary figures mean.
3. The issues found and how decisions were recorded.
4. The independent verification approach and its limits.
5. The owner questions, wording tests and the `ORD-1055` scenario.
6. How the baseline was restored and raw files were kept unchanged.

Do not claim the video has been recorded or submitted until that has actually happened.
