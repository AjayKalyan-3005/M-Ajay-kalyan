import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
REPORT = ROOT / "reports"
REPORT.mkdir(exist_ok=True)

with DATA.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

for row in rows:
    row["quantity"] = int(row["quantity"])
    row["sales"] = float(row["sales"])
    row["profit"] = float(row["profit"])

total_sales = sum(row["sales"] for row in rows)
total_profit = sum(row["profit"] for row in rows)
margin = total_profit / total_sales
avg_order = total_sales / len({row["order_id"] for row in rows})


def summarize(field):
    grouped = defaultdict(lambda: {"sales": 0.0, "profit": 0.0, "orders": set()})
    for row in rows:
        key = row[field]
        grouped[key]["sales"] += row["sales"]
        grouped[key]["profit"] += row["profit"]
        grouped[key]["orders"].add(row["order_id"])
    return sorted(
        (
            {
                "name": key,
                "sales": values["sales"],
                "profit": values["profit"],
                "margin": values["profit"] / values["sales"],
                "orders": len(values["orders"]),
            }
            for key, values in grouped.items()
        ),
        key=lambda item: item["sales"],
        reverse=True,
    )


def markdown_table(headers, items):
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]
    for item in items:
        lines.append("| " + " | ".join(str(value) for value in item) + " |")
    return "\n".join(lines)


regional = summarize("region")
categories = summarize("category")
segments = summarize("segment")
channels = summarize("channel")
products = summarize("product")

monthly = defaultdict(lambda: {"sales": 0.0, "profit": 0.0})
for row in rows:
    month = row["order_date"][:7]
    monthly[month]["sales"] += row["sales"]
    monthly[month]["profit"] += row["profit"]
monthly_rows = sorted(monthly.items())

top_region = regional[0]
top_category = categories[0]
top_segment = segments[0]
top_product = products[0]

executive_summary = f"""# Executive Summary

## Headline

Across 2,400 orders, the business generated **${total_sales:,.0f}** in revenue and **${total_profit:,.0f}** in profit at a **{margin:.1%}** profit margin.

## Business recommendations

1. **Prioritize {top_region['name']} growth.** It produced the highest regional revenue at **${top_region['sales']:,.0f}**.
2. **Protect {top_category['name']} performance.** It is the leading category with **${top_category['sales']:,.0f}** in sales.
3. **Tailor campaigns to {top_segment['name']} customers.** This segment contributed **${top_segment['sales']:,.0f}** in revenue.
4. **Use {top_product['name']} as a hero product.** It has the highest product-level revenue and should receive stronger cross-sell placement.
5. **Review low-margin transactions.** Focus commercial review on discounts and delivery-channel combinations that weaken profitability.

## Regional performance

{markdown_table(["Region", "Revenue", "Profit", "Margin"], [
    [item["name"], f"${item['sales']:,.0f}", f"${item['profit']:,.0f}", f"{item['margin']:.1%}"]
    for item in regional
])}

## Category performance

{markdown_table(["Category", "Revenue", "Profit", "Margin"], [
    [item["name"], f"${item['sales']:,.0f}", f"${item['profit']:,.0f}", f"{item['margin']:.1%}"]
    for item in categories
])}

## Segment performance

{markdown_table(["Segment", "Revenue", "Profit", "Margin"], [
    [item["name"], f"${item['sales']:,.0f}", f"${item['profit']:,.0f}", f"{item['margin']:.1%}"]
    for item in segments
])}

## Channel performance

{markdown_table(["Channel", "Revenue", "Profit", "Margin"], [
    [item["name"], f"${item['sales']:,.0f}", f"${item['profit']:,.0f}", f"{item['margin']:.1%}"]
    for item in channels
])}

## KPI summary

- Revenue: **${total_sales:,.0f}**
- Profit: **${total_profit:,.0f}**
- Profit margin: **{margin:.1%}**
- Average order value: **${avg_order:,.2f}**
- Orders: **{len({row["order_id"] for row in rows}):,}**
- Units: **{sum(row["quantity"] for row in rows):,}**
"""

(REPORT / "executive_summary.md").write_text(executive_summary, encoding="utf-8")

with (REPORT / "monthly_performance.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(["month", "sales", "profit"])
    for month, values in monthly_rows:
        writer.writerow([month, round(values["sales"], 2), round(values["profit"], 2)])

print("Analysis complete")
print(f"Revenue: ${total_sales:,.2f}")
print(f"Profit: ${total_profit:,.2f}")
print(f"Margin: {margin:.1%}")
print(f"Report: {REPORT / 'executive_summary.md'}")
