from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

stores = pd.read_csv(DATA / "reference" / "stores.csv")
products = pd.read_csv(DATA / "reference" / "products.csv")
orders = pd.read_csv(DATA / "raw" / "orders.csv")
items = pd.read_csv(DATA / "raw" / "order_items.csv")
uploads = pd.read_csv(DATA / "raw" / "raw_order_uploads.csv")
reports = pd.read_csv(DATA / "raw" / "daily_reports.csv")
tracker = pd.read_csv(DATA / "raw" / "report_tracker.csv")

checks = {
    "two_stores": len(stores) == 2,
    "at_least_two_products": len(products) >= 2,
    "two_purchase_channels": {"Counter", "Online"}.issubset(set(orders["channel"])),
    "two_consecutive_weeks": (pd.to_datetime(orders["order_datetime"]).dt.date.max() -
                              pd.to_datetime(orders["order_datetime"]).dt.date.min()).days >= 13,
    "unique_order_ids_in_transaction_register": orders["order_id"].is_unique,
    "all_order_items_reference_orders": set(items["order_id"]).issubset(set(orders["order_id"])),
    "all_order_items_reference_products": set(items["product_id"]).issubset(set(products["product_id"])),
    "28_expected_store_day_reports": len(tracker) == 28,
    "one_missing_report": int((tracker["report_status"] == "MISSING").sum()) == 1,
    "one_confirmed_zero_sales_report": int(((reports["net_sales_inr"] == 0) &
                                             (reports["order_count"] == 0)).sum()) == 1,
    "discount_present": (orders["discount_amount_inr"] > 0).any(),
    "large_college_event_order_present": (orders["order_type"] == "College event bulk order").any(),
    "duplicate_upload_evidence_present": uploads["order_id"].duplicated(keep=False).any(),
}
for name, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'}: {name}")
if not all(checks.values()):
    raise SystemExit("One or more Task 01 validation checks failed.")
print(f"SUMMARY: {len(stores)} stores, {len(products)} products, {len(orders)} unique orders, "
      f"{len(items)} order lines, {len(reports)} received reports, "
      f"{int((tracker['report_status']=='MISSING').sum())} missing report.")
