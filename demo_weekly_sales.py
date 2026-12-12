"""Demo 4: weekly sales report automation for e-commerce sellers.

Recurring service: seller drops the week's order export, gets a
clean summary (revenue, top products, refund rate, week-over-week)
without touching a spreadsheet formula.
"""
import csv
import io
from collections import Counter, defaultdict
from decimal import Decimal

THIS_WEEK = """product,qty,amount,status
保温杯,12,1188,paid
保温杯,3,297,refunded
耳机,25,4975,paid
耳机,2,398,refunded
帆布包,8,632,paid
"""
LAST_WEEK_REVENUE = Decimal("5800")


def weekly_summary(text, last_week_revenue):
    revenue = Decimal("0")
    refunded = Decimal("0")
    units = Counter()
    for row in csv.DictReader(io.StringIO(text)):
        amount = Decimal(row["amount"])
        if row["status"] == "paid":
            revenue += amount
            units[row["product"]] += int(row["qty"])
        else:
            refunded += amount
    gross = revenue + refunded
    refund_rate = (refunded / gross * 100).quantize(Decimal("0.1")) if gross else Decimal("0")
    wow = ((revenue - last_week_revenue) / last_week_revenue * 100).quantize(Decimal("0.1"))
    top = units.most_common(1)[0]
    return {
        "revenue": revenue,
        "refund_rate_pct": refund_rate,
        "wow_pct": wow,
        "top_product": f"{top[0]}（{top[1]}件）",
    }


if __name__ == "__main__":
    s = weekly_summary(THIS_WEEK, LAST_WEEK_REVENUE)
    print(f"本周营收：¥{s['revenue']}")
    print(f"退款率：{s['refund_rate_pct']}%")
    print(f"环比上周：{s['wow_pct']:+}%")
    print(f"销量冠军：{s['top_product']}")
    assert s["revenue"] == Decimal("6795") and s["top_product"].startswith("耳机")
    print("OK: summary matches hand-checked numbers")
