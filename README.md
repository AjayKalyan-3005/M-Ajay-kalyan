# Sales & Revenue Analyst Portfolio Project

An end-to-end business analyst project that analyzes sales performance, revenue trends, customer segments, and regional growth opportunities.

## Business question

Which regions, product categories, customer segments, and sales channels create the strongest revenue and profit, and where should leadership focus next?

## Project structure

```text
data/
  sales_data.csv          # Synthetic transaction-level dataset
scripts/
  generate_data.py        # Reproducible dataset generator
  analyze.py              # KPI and insight generation
sql/
  analysis.sql            # Executive SQL questions and queries
dashboard/
  app.py                  # Interactive Streamlit dashboard
reports/
  executive_summary.md    # Business recommendations
```

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/generate_data.py
python3 scripts/analyze.py
streamlit run dashboard/app.py
```

## Key analysis

- Revenue, profit, and profit margin KPIs
- Monthly revenue and profit trends
- Regional and category performance
- Customer segment profitability
- Sales channel contribution
- Top and underperforming products

## KPI definitions

- **Revenue:** Sum of `sales`
- **Profit:** Sum of `profit`
- **Profit margin:** Profit divided by revenue
- **Average order value:** Revenue divided by unique orders
- **Units sold:** Sum of `quantity`

## Data

The included dataset is synthetic and created locally for this portfolio project. It contains 2,400 transaction records across 2023-2025, with transparent fields for date, region, category, product, segment, channel, units, sales, and profit.
