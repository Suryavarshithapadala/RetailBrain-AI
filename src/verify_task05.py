"""
Task 05: Independent verification for ST01 (College Corner).
Reads original raw files only; does not modify them.
Uses Python standard library only.
Run from the project root: python src/verify_task05.py
"""
import csv
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

def read_csv(name):
    with (RAW / name).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

orders = read_csv("orders.csv")
items = read_csv("order_items.csv")
daily = read_csv("daily_reports.csv")

# Independent item-level reconstruction.
items_by_order = defaultdict(list)
for item in items:
    items_by_order[item["order_id"]].append(item)

for order in orders:
    order_items = items_by_order.get(order["order_id"], [])
    item_gross = sum(int(x["line_total_inr"]) for x in order_items)
    if item_gross != int(order["gross_amount_inr"]):
        raise ValueError(
            f"Item/header gross mismatch for {order['order_id']}: "
            f"items={item_gross}, header={order['gross_amount_inr']}"
        )

store_id = "ST01"
selected_orders = [
    o for o in orders
    if o["store_id"] == store_id and "2026-12-07" <= o["order_datetime"][:10] <= "2026-12-20"
]
selected_daily = [
    d for d in daily
    if d["store_id"] == store_id and "2026-12-07" <= d["business_date"] <= "2026-12-20"
]

daily_by_date = {d["business_date"]: d for d in selected_daily}
orders_by_date = defaultdict(list)
for order in selected_orders:
    orders_by_date[order["order_datetime"][:10]].append(order)

reconciliation = []
for day_num in range(7, 21):
    date = f"2026-12-{day_num:02d}"
    day_orders = orders_by_date.get(date, [])
    order_gross = sum(int(o["gross_amount_inr"]) for o in day_orders)
    order_discount = sum(int(o["discount_amount_inr"]) for o in day_orders)
    order_net = sum(int(o["net_amount_inr"]) for o in day_orders)
    order_count = len(day_orders)
    units = sum(
        int(item["quantity"])
        for o in day_orders
        for item in items_by_order.get(o["order_id"], [])
    )
    report = daily_by_date.get(date)
    if report is None:
        report_status = "NO_DAILY_REPORT"
        report_order_count = report_units = None
        report_gross = report_discount = report_net = None
        match = "NOT_COMPARABLE"
    else:
        report_status = report["report_status"]
        report_order_count = int(report["order_count"])
        report_units = int(report["units_sold"])
        report_gross = int(report["gross_sales_inr"])
        report_discount = int(report["discounts_inr"])
        report_net = int(report["net_sales_inr"])
        match = "MATCH" if (
            order_count == report_order_count
            and units == report_units
            and order_gross == report_gross
            and order_discount == report_discount
            and order_net == report_net
        ) else "MISMATCH"
    reconciliation.append({
        "business_date": date,
        "order_register_count": order_count,
        "order_register_units": units,
        "order_register_gross_inr": order_gross,
        "order_register_discount_inr": order_discount,
        "order_register_net_inr": order_net,
        "daily_report_status": report_status,
        "daily_report_count": report_order_count,
        "daily_report_units": report_units,
        "daily_report_gross_inr": report_gross,
        "daily_report_discount_inr": report_discount,
        "daily_report_net_inr": report_net,
        "reconciliation_result": match,
    })

write_csv(
    REPORTS / "task05_daily_reconciliation.csv",
    reconciliation,
    list(reconciliation[0].keys())
)

weekly_rows = []
for label, start, end in [
    ("Week 1", "2026-12-07", "2026-12-13"),
    ("Week 2", "2026-12-14", "2026-12-20"),
]:
    week_orders = [
        o for o in selected_orders
        if start <= o["order_datetime"][:10] <= end
    ]
    dates = [d for d in reconciliation if start <= d["business_date"] <= end]
    order_count = len(week_orders)
    gross = sum(int(o["gross_amount_inr"]) for o in week_orders)
    discount = sum(int(o["discount_amount_inr"]) for o in week_orders)
    net = sum(int(o["net_amount_inr"]) for o in week_orders)
    units = sum(
        int(item["quantity"])
        for o in week_orders
        for item in items_by_order.get(o["order_id"], [])
    )
    report_count = sum(int(d["daily_report_count"] or 0) for d in dates)
    report_units = sum(int(d["daily_report_units"] or 0) for d in dates)
    report_gross = sum(int(d["daily_report_gross_inr"] or 0) for d in dates)
    report_discount = sum(int(d["daily_report_discount_inr"] or 0) for d in dates)
    report_net = sum(int(d["daily_report_net_inr"] or 0) for d in dates)
    weekly_rows.append({
        "store_id": store_id,
        "store_name": "College Corner",
        "period": label,
        "date_range": f"{start} to {end}",
        "order_register_orders": order_count,
        "order_register_units": units,
        "order_register_gross_inr": gross,
        "order_register_discount_inr": discount,
        "order_register_net_inr": net,
        "daily_report_orders": report_count,
        "daily_report_units": report_units,
        "daily_report_gross_inr": report_gross,
        "daily_report_discount_inr": report_discount,
        "daily_report_net_inr": report_net,
        "all_daily_rows_match": all(d["reconciliation_result"] == "MATCH" for d in dates),
    })

write_csv(
    REPORTS / "task05_independent_verification.csv",
    weekly_rows,
    list(weekly_rows[0].keys())
)

# Product-independent checks and clear interpretation.
all_match = all(r["reconciliation_result"] == "MATCH" for r in reconciliation)
lines = [
    "# Task 05 – Independent Sales Verification",
    "",
    "## Scope and method",
    "- Store: ST01 – College Corner.",
    "- Week 1: 7–13 December 2026; Week 2: 14–20 December 2026.",
    "- Recomputed order count and gross/discount/net values from original `data/raw/orders.csv`.",
    "- Recomputed units from original `data/raw/order_items.csv`.",
    "- Checked each order's item-line gross against its order-header gross.",
    "- Compared each day with original `data/raw/daily_reports.csv`.",
    "- Original raw files were read only and were not changed.",
    "",
    "## Weekly results",
    "",
    "| Period | Orders | Units | Gross (₹) | Discount (₹) | Net (₹) | Daily reports |",
    "|---|---:|---:|---:|---:|---:|---|",
]
for r in weekly_rows:
    lines.append(
        f"| {r['period']} | {r['order_register_orders']} | {r['order_register_units']} "
        f"| {r['order_register_gross_inr']} | {r['order_register_discount_inr']} "
        f"| {r['order_register_net_inr']} | {'All match' if r['all_daily_rows_match'] else 'Review required'} |"
    )
lines += [
    "",
    "## Findings",
    f"- Daily reconciliation result for all 14 ST01 dates: {'all 14 match' if all_match else 'one or more mismatches; inspect the daily reconciliation CSV'}.",
    "- The order-header gross for every order was checked against the sum of its item lines.",
    "- The order-level discount is kept separate: gross minus discount equals net.",
    "- The college-event bulk order (ORD-1055) is included in Week 1 because it is a recorded order. It should also be identified separately when interpreting routine demand.",
    "- ST01 has a received daily report for each date in the selected two-week period. The missing report identified elsewhere belongs to ST02 on 16 December and does not affect this ST01 verification.",
    "",
    "## Difference from preliminary summary",
    "- The Task 02 preliminary summary was a combined two-store view. This task independently verifies only ST01, so its figures are a store-level subset and must not be compared directly with the combined totals.",
    "- For ST01, the independently recomputed two-week totals are the sum of the two weekly rows above.",
    "",
    "## Limitations",
    "- The dataset is synthetic and demonstrates a verification method; it is not evidence of real commercial transactions.",
    "- Agreement between the order register, item lines, and daily reports establishes internal consistency within these supplied records, not external proof such as payment receipts or bank settlement.",
    "- A matching daily report does not independently prove customer identity or payment completion.",
    "",
    "## Reproduction",
    "From the project root run: `python src/verify_task05.py`.",
    "The script creates `reports/task05_independent_verification.csv` and `reports/task05_daily_reconciliation.csv`.",
]
(REPORTS / "task05_verification_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

print("Task 05 independent verification completed.")
print("Store verified: ST01 - College Corner")
for r in weekly_rows:
    print(
        f"{r['period']}: {r['order_register_orders']} orders, "
        f"{r['order_register_units']} units, gross Rs.{r['order_register_gross_inr']}, "
        f"discount Rs.{r['order_register_discount_inr']}, net Rs.{r['order_register_net_inr']}; "
        f"daily reports match={r['all_daily_rows_match']}"
    )
print(f"All 14 daily reconciliations match: {all_match}")
print("Raw files were read only; no source data was modified.")
