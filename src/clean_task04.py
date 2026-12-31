"""
RetailBrain AI - Task 04: Evidence-Based Data Cleaning
Reads original data/raw files without modifying them.
Creates reviewed copies and a row-level upload audit in data/processed.
Run from the project root:
    python src/clean_task04.py
"""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

def read_csv(path):
    # utf-8-sig safely handles a possible Excel UTF-8 BOM.
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fieldnames):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

orders = read_csv(RAW / "orders.csv")
items = read_csv(RAW / "order_items.csv")
uploads = read_csv(RAW / "raw_order_uploads.csv")
tracker = read_csv(RAW / "report_tracker.csv")
daily_reports = read_csv(RAW / "daily_reports.csv")

# Validate keys before creating reviewed copies.
order_ids = [r["order_id"] for r in orders]
item_ids = [r["order_item_id"] for r in items]
if len(order_ids) != len(set(order_ids)):
    raise ValueError("Duplicate order_id found in orders.csv; stop for investigation.")
if len(item_ids) != len(set(item_ids)):
    raise ValueError("Duplicate order_item_id found in order_items.csv; stop for investigation.")

known_orders = set(order_ids)
unknown_item_orders = sorted({r["order_id"] for r in items} - known_orders)
if unknown_item_orders:
    raise ValueError(f"Order items reference unknown orders: {unknown_item_orders}")

# Preserve all transactions and item lines. No unsupported sales correction is made.
write_csv(OUT / "cleaned_orders.csv", orders, list(orders[0].keys()))
write_csv(OUT / "cleaned_order_items.csv", items, list(items[0].keys()))

# Keep every raw upload row, but classify repeated references separately.
seen = set()
upload_audit = []
for row in uploads:
    order_id = row["order_id"]
    status = "RETAINED_UPLOAD_REFERENCE"
    decision = "First upload reference for this order; retain."
    if order_id in seen:
        status = "REPEATED_UPLOAD_REFERENCE"
        decision = (
            "Repeated upload reference only. Keep this row in the audit trail; "
            "do not create a second transaction."
        )
    else:
        seen.add(order_id)
    audited = dict(row)
    audited["cleaning_status"] = status
    audited["cleaning_decision"] = decision
    upload_audit.append(audited)

write_csv(
    OUT / "cleaned_upload_audit.csv",
    upload_audit,
    list(upload_audit[0].keys()) if upload_audit else [
        "raw_record_id", "source_file", "order_id", "uploaded_at",
        "upload_batch_id", "cleaning_status", "cleaning_decision"
    ],
)

# One row per decision / issue; unresolved evidence is explicitly preserved.
decisions = [
    {
        "decision_id": "D01",
        "record_or_issue": "ORD-1009 / RAW-0009 and RAW-0056",
        "classification": "Repeated upload reference",
        "action": "Keep one order in cleaned_orders; retain both upload rows in cleaned_upload_audit.",
        "evidence": "orders.csv contains one ORD-1009; raw_order_uploads.csv contains two upload references.",
        "status": "Resolved at upload-reference level; transaction is retained once."
    },
    {
        "decision_id": "D02",
        "record_or_issue": "ORD-1055",
        "classification": "Genuine labelled bulk-order record",
        "action": "Retain order and both item lines; flag as non-routine event demand in analysis.",
        "evidence": "Order notes identify a synthetic college event bulk order; 40 units across two item lines.",
        "status": "Retained; no deletion or quantity adjustment."
    },
    {
        "decision_id": "D03",
        "record_or_issue": "Similar item combinations across customers",
        "classification": "Potentially similar but distinct purchases",
        "action": "Retain separate orders; do not deduplicate on product/quantity similarity.",
        "evidence": "Distinct order IDs and customer IDs.",
        "status": "Retained; similarity alone is insufficient proof of duplication."
    },
    {
        "decision_id": "D04",
        "record_or_issue": "ST01 / 2026-12-10",
        "classification": "Confirmed zero-sales report",
        "action": "Retain the received zero-sales report as valid.",
        "evidence": "daily_reports.csv records zero orders, zero units, and zero sales; no ST01 order exists for that date.",
        "status": "Retained."
    },
    {
        "decision_id": "D05",
        "record_or_issue": "ST02 / 2026-12-16",
        "classification": "Missing daily report",
        "action": "Do not fabricate a report; retain tracker status as MISSING and document related orders separately.",
        "evidence": "report_tracker.csv marks the store-day MISSING; order register has ORD-1037 and ORD-1038 totalling ₹170 gross, 2 orders, 3 units.",
        "status": "Unresolved; report content not independently confirmed."
    },
    {
        "decision_id": "D06",
        "record_or_issue": "Order header and item-line grain",
        "classification": "Different data grains",
        "action": "Keep header and item copies separate; do not sum repeated order totals after a one-to-many join.",
        "evidence": "ORD-1055 has one order header and two item lines.",
        "status": "Handled through separate output files."
    },
]

write_csv(
    OUT / "cleaning_decision_log.csv",
    decisions,
    ["decision_id", "record_or_issue", "classification", "action", "evidence", "status"],
)

# Preserve the report-tracker copy separately so missing status remains visible.
write_csv(OUT / "cleaned_report_tracker.csv", tracker, list(tracker[0].keys()))
write_csv(OUT / "cleaned_daily_reports.csv", daily_reports, list(daily_reports[0].keys()))

print("Task 04 cleaning outputs created.")
print(f"Orders retained: {len(orders)}")
print(f"Order-item rows retained: {len(items)}")
print(f"Upload audit rows retained: {len(upload_audit)}")
print(f"Repeated upload references flagged: {sum(r['cleaning_status'] == 'REPEATED_UPLOAD_REFERENCE' for r in upload_audit)}")
print(f"Report tracker rows retained: {len(tracker)}")
print("Original data/raw files were read only and were not modified.")
print("Outputs saved in data/processed/")
