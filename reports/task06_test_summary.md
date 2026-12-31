# Task 06 – Owner Questions and Change Tests

## Dataset scope
- Synthetic order register: 55 orders, 56 item lines, 148 units.
- Order-register totals: gross Rs. 7,210, discounts Rs. 10, net Rs. 7,200.
- Report tracker: 27 received and 1 missing out of 28 expected store-days.

## Owner questions
- Answerable questions are answered only within the supplied records and stated scope.
- Bank deposits, profit and next-month demand are not answerable from these files.
- See `task06_owner_questions.csv` for evidence and limitations for each question.

## Wording tests
- W01 and W02 use different wording but the same inclusive date scope; their results are identical.
- W03 excludes 20 December, so its date scope and result differ.
- W04 excludes the college-event order type, so it is a separate analysis, not a correction to the original total.
- See `task06_wording_tests.csv` for exact interpretations and results.

## Change, restore and reproduce test
- Original orders and item files were copied into separate baseline, scenario and restored folders.
- The scenario copy excludes ORD-1055 only to measure the event-order impact; original files were not edited.
- Baseline net: Rs. 7,200; scenario net: Rs. 5,440; restored net: Rs. 7,200.
- Restoration check: PASS.
- Original raw file SHA-256 check: PASS; source files remained unchanged.
- Re-run `python src/test_task06.py` to regenerate the same outputs from the raw source files.

## Limitations
- The dataset is fictional/synthetic and is not evidence of real bakery transactions.
- Recorded net sales are not bank settlement, cash deposited, or profit.
- The missing ST02 report for 16 December remains missing; order-register entries do not replace the missing report.
- Excluding the college-event order is a question-scope test only, not a recommendation to delete a genuine recorded order.
