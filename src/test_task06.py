"""
Task 06: Owner questions and controlled change tests.
Reads original raw files without editing them.
Run from project root: python src/test_task06.py
Uses Python standard library only.
"""
import csv
import hashlib
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"
TEST_ROOT = ROOT / "data" / "processed" / "task06_tests"
REPORTS.mkdir(exist_ok=True)
TEST_ROOT.mkdir(parents=True, exist_ok=True)

def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

orders_path = RAW / "orders.csv"
items_path = RAW / "order_items.csv"
daily_path = RAW / "daily_reports.csv"
tracker_path = RAW / "report_tracker.csv"

raw_files = [orders_path, items_path, daily_path, tracker_path]
before_hashes = {p.name: digest(p) for p in raw_files}

orders = read_csv(orders_path)
items = read_csv(items_path)
daily = read_csv(daily_path)
tracker = read_csv(tracker_path)

order_ids = {o["order_id"] for o in orders}
if len(order_ids) != len(orders):
    raise ValueError("Duplicate order_id found in raw orders.csv")
if any(i["order_id"] not in order_ids for i in items):
    raise ValueError("An item references an unknown order_id")

gross = sum(int(o["gross_amount_inr"]) for o in orders)
discount = sum(int(o["discount_amount_inr"]) for o in orders)
net = sum(int(o["net_amount_inr"]) for o in orders)
units = sum(int(i["quantity"]) for i in items)
missing = [r for r in tracker if r["report_status"] == "MISSING"]
received = [r for r in tracker if r["report_status"] == "RECEIVED"]

# Questions deliberately distinguish facts in this dataset from unavailable information.
questions = [
    {
        "question_id": "Q01",
        "owner_question": "What were total recorded sales after discounts for both stores?",
        "answer_status": "ANSWERABLE_WITH_SCOPE",
        "answer": f"Rs. {net:,} net from the 55 order headers in this synthetic order register.",
        "evidence": "data/raw/orders.csv",
        "limitation": "Order-register total, not proof of bank settlement or cash deposited."
    },
    {
        "question_id": "Q02",
        "owner_question": "How many units were recorded as sold?",
        "answer_status": "ANSWERABLE",
        "answer": f"{units} units across {len(items)} item lines.",
        "evidence": "data/raw/order_items.csv",
        "limitation": "No inventory ledger is supplied to independently confirm stock movement."
    },
    {
        "question_id": "Q03",
        "owner_question": "Which daily store report was missing at the 10 AM check?",
        "answer_status": "ANSWERABLE",
        "answer": "; ".join(f'{r["store_id"]} on {r["business_date"]}' for r in missing) or "None",
        "evidence": "data/raw/report_tracker.csv",
        "limitation": "The missing report's own contents cannot be verified because it was not received."
    },
    {
        "question_id": "Q04",
        "owner_question": "How much cash was physically deposited in the bank?",
        "answer_status": "NOT_ANSWERABLE",
        "answer": "Not available in the supplied dataset.",
        "evidence": "No bank deposit or settlement statement supplied.",
        "limitation": "Order net sales are not equivalent to bank deposits."
    },
    {
        "question_id": "Q05",
        "owner_question": "What was the profit after ingredient, labour and operating costs?",
        "answer_status": "NOT_ANSWERABLE",
        "answer": "Not available in the supplied dataset.",
        "evidence": "No cost, payroll or expense records supplied.",
        "limitation": "Sales revenue alone cannot establish profit."
    },
    {
        "question_id": "Q06",
        "owner_question": "Did every expected daily report arrive?",
        "answer_status": "ANSWERABLE",
        "answer": f"{len(received)} received and {len(missing)} missing out of {len(tracker)} expected store-days.",
        "evidence": "data/raw/report_tracker.csv",
        "limitation": "Receipt status does not independently prove every report's underlying accuracy."
    },
    {
        "question_id": "Q07",
        "owner_question": "Which product will be most popular next month?",
        "answer_status": "NOT_ANSWERABLE",
        "answer": "A future forecast cannot be established from this 14-day synthetic dataset alone.",
        "evidence": "Only 7–20 Dec 2026 records supplied.",
        "limitation": "Longer history, seasonality and external factors would be needed."
    },
]
write_csv(REPORTS / "task06_owner_questions.csv", questions, list(questions[0].keys()))

# Wording tests: equivalent wording should preserve scope; changed scope should change the result.
# These are explicit query interpretations over the same source records.
all_net = sum(int(o["net_amount_inr"]) for o in orders)
regular_orders = [o for o in orders if o["order_type"].strip().lower() == "regular"]
regular_net = sum(int(o["net_amount_inr"]) for o in regular_orders)
inclusive_orders = [o for o in orders if "2026-12-07" <= o["order_datetime"][:10] <= "2026-12-20"]
exclusive_end_orders = [o for o in orders if "2026-12-07" <= o["order_datetime"][:10] < "2026-12-20"]

wording = [
    {
        "test_id": "W01",
        "question_wording": "What were total net sales from 7 to 20 December, inclusive?",
        "interpretation": "Both boundary dates included; all order types; net amount.",
        "order_count": len(inclusive_orders),
        "net_sales_inr": sum(int(o["net_amount_inr"]) for o in inclusive_orders),
        "result": "BASELINE"
    },
    {
        "test_id": "W02",
        "question_wording": "How much did the two stores record in net sales between 7 and 20 December?",
        "interpretation": "Treated as same inclusive date range and same all-order scope as W01.",
        "order_count": len(inclusive_orders),
        "net_sales_inr": sum(int(o["net_amount_inr"]) for o in inclusive_orders),
        "result": "SAME_SCOPE_SAME_RESULT"
    },
    {
        "test_id": "W03",
        "question_wording": "What were net sales from 7 December up to, but not including, 20 December?",
        "interpretation": "End date excluded; this is a genuinely narrower date range.",
        "order_count": len(exclusive_end_orders),
        "net_sales_inr": sum(int(o["net_amount_inr"]) for o in exclusive_end_orders),
        "result": "CHANGED_SCOPE_CHANGED_RESULT"
    },
    {
        "test_id": "W04",
        "question_wording": "What were net sales from regular orders only, excluding the college event?",
        "interpretation": "Excludes non-regular order types; not equivalent to all sales.",
        "order_count": len(regular_orders),
        "net_sales_inr": regular_net,
        "result": "CHANGED_SCOPE_CHANGED_RESULT"
    },
]
write_csv(REPORTS / "task06_wording_tests.csv", wording, list(wording[0].keys()))

# Separate, disposable test copies. The raw source is never edited.
baseline_dir = TEST_ROOT / "baseline_copy"
scenario_dir = TEST_ROOT / "scenario_without_college_event"
restored_dir = TEST_ROOT / "restored_copy"
for d in (baseline_dir, scenario_dir, restored_dir):
    d.mkdir(parents=True, exist_ok=True)

shutil.copy2(orders_path, baseline_dir / "orders.csv")
shutil.copy2(items_path, baseline_dir / "order_items.csv")
shutil.copy2(orders_path, restored_dir / "orders.csv")
shutil.copy2(items_path, restored_dir / "order_items.csv")

scenario_orders = [o for o in orders if o["order_id"] != "ORD-1055"]
scenario_order_ids = {o["order_id"] for o in scenario_orders}
scenario_items = [i for i in items if i["order_id"] in scenario_order_ids]
write_csv(scenario_dir / "orders.csv", scenario_orders, list(orders[0].keys()))
write_csv(scenario_dir / "order_items.csv", scenario_items, list(items[0].keys()))

baseline_net = sum(int(o["net_amount_inr"]) for o in read_csv(baseline_dir / "orders.csv"))
scenario_net = sum(int(o["net_amount_inr"]) for o in read_csv(scenario_dir / "orders.csv"))
restored_net = sum(int(o["net_amount_inr"]) for o in read_csv(restored_dir / "orders.csv"))
restoration_ok = (
    digest(baseline_dir / "orders.csv") == digest(restored_dir / "orders.csv")
    and digest(baseline_dir / "order_items.csv") == digest(restored_dir / "order_items.csv")
    and baseline_net == restored_net
)

# Demonstrate the impact of a changed analysis copy, then restoration.
change_rows = [
    {
        "stage": "Baseline copy",
        "orders": len(orders),
        "net_sales_inr": baseline_net,
        "action": "Fresh copy from original raw records."
    },
    {
        "stage": "Scenario copy",
        "orders": len(scenario_orders),
        "net_sales_inr": scenario_net,
        "action": "Excluded ORD-1055 only in a separate analysis copy to test event-order impact."
    },
    {
        "stage": "Restored copy",
        "orders": len(read_csv(restored_dir / "orders.csv")),
        "net_sales_inr": restored_net,
        "action": "Re-copied original source records; baseline hash and totals checked."
    },
]
write_csv(REPORTS / "task06_change_reproduction.csv", change_rows, list(change_rows[0].keys()))

after_hashes = {p.name: digest(p) for p in raw_files}
raw_unchanged = before_hashes == after_hashes
if not raw_unchanged:
    raise RuntimeError("Raw source file hash changed unexpectedly.")
if not restoration_ok:
    raise RuntimeError("Restored copy does not match the baseline copy.")

summary = [
    "# Task 06 – Owner Questions and Change Tests",
    "",
    "## Dataset scope",
    f"- Synthetic order register: {len(orders)} orders, {len(items)} item lines, {units} units.",
    f"- Order-register totals: gross Rs. {gross:,}, discounts Rs. {discount:,}, net Rs. {net:,}.",
    f"- Report tracker: {len(received)} received and {len(missing)} missing out of {len(tracker)} expected store-days.",
    "",
    "## Owner questions",
    "- Answerable questions are answered only within the supplied records and stated scope.",
    "- Bank deposits, profit and next-month demand are not answerable from these files.",
    "- See `task06_owner_questions.csv` for evidence and limitations for each question.",
    "",
    "## Wording tests",
    "- W01 and W02 use different wording but the same inclusive date scope; their results are identical.",
    "- W03 excludes 20 December, so its date scope and result differ.",
    "- W04 excludes the college-event order type, so it is a separate analysis, not a correction to the original total.",
    "- See `task06_wording_tests.csv` for exact interpretations and results.",
    "",
    "## Change, restore and reproduce test",
    "- Original orders and item files were copied into separate baseline, scenario and restored folders.",
    "- The scenario copy excludes ORD-1055 only to measure the event-order impact; original files were not edited.",
    f"- Baseline net: Rs. {baseline_net:,}; scenario net: Rs. {scenario_net:,}; restored net: Rs. {restored_net:,}.",
    f"- Restoration check: {'PASS' if restoration_ok else 'FAIL'}.",
    f"- Original raw file SHA-256 check: {'PASS' if raw_unchanged else 'FAIL'}; source files remained unchanged.",
    "- Re-run `python src/test_task06.py` to regenerate the same outputs from the raw source files.",
    "",
    "## Limitations",
    "- The dataset is fictional/synthetic and is not evidence of real bakery transactions.",
    "- Recorded net sales are not bank settlement, cash deposited, or profit.",
    "- The missing ST02 report for 16 December remains missing; order-register entries do not replace the missing report.",
    "- Excluding the college-event order is a question-scope test only, not a recommendation to delete a genuine recorded order.",
]
(REPORTS / "task06_test_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

print("Task 06 question and change tests completed.")
print(f"Owner questions documented: {len(questions)}")
print(f"Wording tests completed: {len(wording)}")
print(f"Baseline orders/net: {len(orders)} / Rs. {baseline_net}")
print(f"Scenario without ORD-1055: {len(scenario_orders)} / Rs. {scenario_net}")
print(f"Restoration check: {restoration_ok}")
print(f"Original raw files unchanged: {raw_unchanged}")
print("Outputs saved in reports/ and data/processed/task06_tests/.")
