from pathlib import Path
import csv
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]

def read_csv(relative_path):
    with (ROOT / relative_path).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

orders = read_csv("data/raw/orders.csv")
items = read_csv("data/raw/order_items.csv")
daily_reports = read_csv("data/raw/daily_reports.csv")
tracker = read_csv("data/raw/report_tracker.csv")
uploads = read_csv("data/raw/raw_order_uploads.csv")
stores = {r["store_id"]: r for r in read_csv("data/reference/stores.csv")}
products = {r["product_id"]: r for r in read_csv("data/reference/products.csv")}

orders_by_id = {r["order_id"]: r for r in orders}
reports_by_day = {(r["store_id"], r["business_date"]): r for r in daily_reports}
tracker_by_day = {(r["store_id"], r["business_date"]): r for r in tracker}
uploads_by_order = defaultdict(list)
for row in uploads:
    uploads_by_order[row["order_id"]].append(row)

# Build an order-item-level combined view. Raw source files are read only and never modified.
combined = []
for item in items:
    order = orders_by_id.get(item["order_id"])
    if order is None:
        raise ValueError(f"Order item {item['order_item_id']} has no matching order.")
    date = order["order_datetime"][:10]
    key = (order["store_id"], date)
    report = reports_by_day.get(key)
    tracker_row = tracker_by_day.get(key)
    upload_rows = uploads_by_order.get(order["order_id"], [])
    store = stores.get(order["store_id"], {})
    product = products.get(item["product_id"], {})

    combined.append({
        "order_item_id": item["order_item_id"],
        "order_id": order["order_id"],
        "business_date": date,
        "week": "Week 1 (07-13 Dec)" if date <= "2026-12-13" else "Week 2 (14-20 Dec)",
        "store_id": order["store_id"],
        "store_name": store.get("store_name", ""),
        "customer_id": order["customer_id"],
        "channel": order["channel"],
        "order_type": order["order_type"],
        "product_id": item["product_id"],
        "product_name": product.get("product_name", ""),
        "quantity": item["quantity"],
        "unit_price_inr": item["unit_price_inr"],
        "line_total_inr": item["line_total_inr"],
        "order_gross_inr": order["gross_amount_inr"],
        "order_discount_inr": order["discount_amount_inr"],
        "order_net_inr": order["net_amount_inr"],
        "daily_report_status": report["report_status"] if report else (tracker_row["report_status"] if tracker_row else "NOT_FOUND_IN_TRACKER"),
        "daily_report_id": report["report_id"] if report else "",
        "upload_record_ids": "|".join(r["raw_record_id"] for r in upload_rows),
        "upload_source_files": "|".join(r["source_file"] for r in upload_rows),
        "upload_record_count": len(upload_rows),
    })

combined_fields = list(combined[0].keys()) if combined else []
write_csv(ROOT / "data/processed/preliminary_combined_order_items.csv", combined, combined_fields)

# Build two independent preliminary views: transaction register and received daily reports.
def week_of(date):
    return "Week 1 (07-13 Dec)" if date <= "2026-12-13" else "Week 2 (14-20 Dec)"

order_quantities = defaultdict(int)
for item in items:
    order_quantities[item["order_id"]] += int(item["quantity"])

store_ids = sorted(stores)
periods = ["Week 1 (07-13 Dec)", "Week 2 (14-20 Dec)", "All 14 days"]
summary_rows = []

for view in ("Order register", "Received daily reports"):
    source_rows = orders if view == "Order register" else daily_reports
    for store_id in store_ids + ["ALL"]:
        for period in periods:
            selected = []
            for row in source_rows:
                row_store = row["store_id"]
                row_date = row["order_datetime"][:10] if view == "Order register" else row["business_date"]
                if store_id != "ALL" and row_store != store_id:
                    continue
                if period != "All 14 days" and week_of(row_date) != period:
                    continue
                selected.append(row)

            if view == "Order register":
                order_count = len(selected)
                units = sum(order_quantities[r["order_id"]] for r in selected)
                gross = sum(float(r["gross_amount_inr"]) for r in selected)
                discounts = sum(float(r["discount_amount_inr"]) for r in selected)
                net = sum(float(r["net_amount_inr"]) for r in selected)
                source_record_count = len(selected)
            else:
                order_count = sum(int(r["order_count"]) for r in selected)
                units = sum(int(r["units_sold"]) for r in selected)
                gross = sum(float(r["gross_sales_inr"]) for r in selected)
                discounts = sum(float(r["discounts_inr"]) for r in selected)
                net = sum(float(r["net_sales_inr"]) for r in selected)
                source_record_count = len(selected)

            summary_rows.append({
                "source_view": view,
                "store_id": store_id,
                "store_name": "All stores" if store_id == "ALL" else stores[store_id]["store_name"],
                "period": period,
                "source_records": source_record_count,
                "orders_or_reported_orders": order_count,
                "units_or_reported_units": units,
                "gross_sales_inr": f"{gross:.2f}",
                "discounts_inr": f"{discounts:.2f}",
                "net_sales_inr": f"{net:.2f}",
            })

summary_fields = list(summary_rows[0].keys())
write_csv(ROOT / "reports/task02_preliminary_summary.csv", summary_rows, summary_fields)

print("Task 02 preliminary files created:")
print(" - data/processed/preliminary_combined_order_items.csv")
print(" - reports/task02_preliminary_summary.csv")
print(f"Combined order-item rows: {len(combined)}")
print(f"Orders in register: {len(orders)}")
print(f"Daily reports received: {len(daily_reports)}")
print(f"Reporting tracker rows: {len(tracker)}")
print("Original data/raw files were not changed.")
