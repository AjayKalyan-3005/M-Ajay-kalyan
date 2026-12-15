from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"

st.set_page_config(page_title="Sales & Revenue Dashboard", layout="wide")

@st.cache_data
def load_data():
    data = pd.read_csv(DATA, parse_dates=["order_date"])
    data["month"] = data["order_date"].dt.to_period("M").astype(str)
    data["profit_margin"] = data["profit"] / data["sales"]
    return data

data = load_data()

st.title("Sales & Revenue Performance")
st.caption("Synthetic transaction data | 2023-2025")

with st.sidebar:
    st.header("Filters")
    years = st.multiselect(
        "Year",
        sorted(data["order_date"].dt.year.unique()),
        default=sorted(data["order_date"].dt.year.unique()),
    )
    regions = st.multiselect("Region", sorted(data["region"].unique()), default=sorted(data["region"].unique()))
    segments = st.multiselect("Segment", sorted(data["segment"].unique()), default=sorted(data["segment"].unique()))

filtered = data[
    data["order_date"].dt.year.isin(years)
    & data["region"].isin(regions)
    & data["segment"].isin(segments)
]

if filtered.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

revenue = filtered["sales"].sum()
profit = filtered["profit"].sum()
margin = profit / revenue
average_order = revenue / filtered["order_id"].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Revenue", f"${revenue:,.0f}")
col2.metric("Profit", f"${profit:,.0f}")
col3.metric("Profit Margin", f"{margin:.1%}")
col4.metric("Average Order Value", f"${average_order:,.2f}")

monthly = (
    filtered.groupby("month", as_index=False)[["sales", "profit"]]
    .sum()
    .sort_values("month")
)
st.plotly_chart(
    px.line(monthly, x="month", y=["sales", "profit"], markers=True,
            title="Monthly Revenue and Profit",
            labels={"value": "Amount ($)", "month": "Month", "variable": "Metric"}),
    use_container_width=True,
)

left, right = st.columns(2)
regional = (
    filtered.groupby("region", as_index=False)[["sales", "profit"]]
    .sum()
    .sort_values("sales", ascending=False)
)
left.plotly_chart(
    px.bar(regional, x="region", y="sales", color="region",
           title="Revenue by Region", labels={"sales": "Revenue ($)"}),
    use_container_width=True,
)

category = (
    filtered.groupby("category", as_index=False)[["sales", "profit"]]
    .sum()
    .sort_values("sales", ascending=False)
)
right.plotly_chart(
    px.bar(category, x="sales", y="category", orientation="h", color="profit",
           title="Category Performance", labels={"sales": "Revenue ($)", "category": "Category"}),
    use_container_width=True,
)

segment = (
    filtered.groupby("segment", as_index=False)[["sales", "profit"]]
    .sum()
    .sort_values("sales", ascending=False)
)
channel = (
    filtered.groupby("channel", as_index=False)[["sales", "profit"]]
    .sum()
    .sort_values("sales", ascending=False)
)

left, right = st.columns(2)
left.plotly_chart(
    px.pie(segment, names="segment", values="sales",
           title="Revenue by Customer Segment", hole=0.45),
    use_container_width=True,
)
right.plotly_chart(
    px.bar(channel, x="channel", y="sales", color="profit",
           title="Revenue by Sales Channel", labels={"sales": "Revenue ($)"}),
    use_container_width=True,
)

st.subheader("Filtered Transactions")
st.dataframe(
    filtered.sort_values("order_date", ascending=False),
    use_container_width=True,
    hide_index=True,
)
