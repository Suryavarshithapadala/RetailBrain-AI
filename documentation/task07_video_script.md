# Task 07 – Camera-facing video script (target: 5–7 minutes)

Speak naturally and show your own project work. This is a guide; use your own words. Keep the final recording within the organizer's 15-minute limit.

## 1. Introduction and scope
Hello. I am presenting my RetailBrain AI L0 Dataset Preparation project. I created a fictional bakery scenario called Nisha's Bread Basket with two stores, College Corner and Family Fresh. The dataset is synthetic and was created for this project; it does not represent real customer transactions.

## 2. Dataset and Task 01
The project contains store and product reference data, order headers, order-item lines, upload records, daily reports and a report tracker. The scenario covers 7 to 20 December 2026 and includes counter and online sales. I used a validation script to check the prepared dataset and documented the structure and assumptions.

[Show the project folders and Task 01 validation output.]

## 3. Task 02 – Preliminary combination
For Task 02, I joined the related order, item, store, product and reporting information into a preliminary combined dataset. The combined file has 56 item rows, while the order register has 55 orders. I kept order-level and item-level totals separate because order totals repeat across item lines.

The order register shows gross sales of ₹7,210, discounts of ₹10 and net sales of ₹7,200. These are preliminary recorded-sales figures, not independently verified business accounts.

[Show the Task 02 summary and combined dataset.]

## 4. Task 03 and Task 04 – Inspection and cleaning
I documented data-quality observations in an issue log, including a repeated upload reference, a large college-event order, similar-looking purchases, a zero-sales report and a missing daily report. I did not treat similar purchases as duplicates without evidence.

For Task 04, I created separate cleaned copies and a decision log. The upload audit preserves the upload history. The college-event order remains in the baseline, and the original raw files are retained unchanged.

[Show the issue log, cleaning decision log and cleaned copies.]

## 5. Task 05 – Independent verification
For Task 05, I independently reconstructed sales for College Corner across both weeks using the original order and item records, then compared the results with the daily reports. The recorded daily reconciliations matched for the 14 days in the selected store's two-week period. This verification is limited to that store and period; it does not prove every business process or financial record.

[Show the Task 05 verification summary.]

## 6. Task 06 – Owner questions and change test
For Task 06, I documented seven owner questions and tested four wording/scope cases. Some questions, such as recorded net sales and units sold, can be answered from the available records. Bank deposits, profit and future popularity cannot be established from this dataset alone.

I then created separate baseline, scenario and restored copies. The baseline has 55 orders and net sales of ₹7,200. In the scenario copy, I excluded the college-event order `ORD-1055`, which changes the scenario to 54 orders and ₹5,440 net sales. This is a what-if test, not a correction to the original dataset. I restored the baseline from the raw inputs and the restoration check passed. The script also confirmed that the raw input files remained unchanged.

[Show the Task 06 test summary and the three separate folders.]

## 7. Reproducibility and conclusion
I included scripts, reports, documentation and a reproducibility guide so the work can be rerun from the repository root. The guide lists the commands and explains the limits of the data. All figures are based on a synthetic training dataset, and unresolved items are kept visible rather than guessed.

This completes my explanation of the RetailBrain AI L0 tasks. Thank you.

## Recording checklist
- [ ] Camera-facing explanation recorded by me.
- [ ] My name and project title are stated.
- [ ] Video is no longer than 15 minutes.
- [ ] Task 06 change test and restoration are explained.
- [ ] No unsupported claim that synthetic data is real is made.
- [ ] Final video filename and submission location follow the organizer's instructions.
