"""Demo 2: messy sales CSV -> clean daily revenue report.

Typical client job: "Our export has duplicate rows, mixed date
formats, blank amounts and currency symbols. Give us a clean
per-day revenue table we can trust."
"""
import csv
import io
from collections import defaultdict
from datetime import datetime
from decimal import Decimal

MESSY_CSV = """order_id,date,amount,status
1001,2026/12/01,"¥1,200.50",paid
1002,01-12-2026,300,paid
1002,01-12-2026,300,paid
1003,2026-12-02,,paid
1004,2026-12-02,450.25,refunded
1005,2026/12/02,"¥99.90",paid
1006,2026-12-03,720,paid
"""


def parse_date(raw):
    for fmt in ("%Y/%m/%d", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(raw.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    return None


def clean_report(text):
    seen = set()
    revenue = defaultdict(Decimal)
    skipped = 0
    for row in csv.DictReader(io.StringIO(text)):
        oid = row["order_id"].strip()
        if oid in seen:  # duplicate export row
            skipped += 1
            continue
        seen.add(oid)
        if row["status"].strip() != "paid":
            skipped += 1
            continue
        amount_raw = row["amount"].replace("¥", "").replace(",", "").strip()
        day = parse_date(row["date"])
        if not amount_raw or day is None:
            skipped += 1
            continue
        revenue[day] += Decimal(amount_raw)
    return dict(sorted(revenue.items())), skipped


if __name__ == "__main__":
    report, skipped = clean_report(MESSY_CSV)
    for day, total in report.items():
        print(f"{day}: ¥{total}")
    print(f"skipped rows (dup/refund/blank): {skipped}")
    assert report == {
        "2026-12-01": Decimal("1500.50"),
        "2026-12-02": Decimal("99.90"),
        "2026-12-03": Decimal("720"),
    }
    print("OK: report matches hand-checked totals")
