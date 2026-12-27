
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "public_data")

@st.cache_data
def load_data():
    daily = pd.read_csv(os.path.join(DATA, "daily_dashboard.csv"))
    city = pd.read_csv(os.path.join(DATA, "city_dashboard.csv"))
    experiment = pd.read_csv(os.path.join(DATA, "experiment_dashboard.csv"))
    weekly = pd.read_csv(os.path.join(DATA, "weekly_experiment.csv"))
    refunds = pd.read_csv(os.path.join(DATA, "refund_dashboard.csv"))
    return daily, city, experiment, weekly, refunds

daily, city, experiment, weekly, refunds = load_data()

daily["order_date"] = pd.to_datetime(daily["order_date"])
weekly["week_start"] = pd.to_datetime(weekly["week_start"])

st.title("🌙 Zippto Night Owl")
st.subheader("Are late-night orders making or losing money?")
st.caption("Business performance analysis | Launch period: 28 September 2026 onwards")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = ["All cities"] + sorted(daily["city"].dropna().unique().tolist())
selected_city = st.sidebar.selectbox("Select city", cities)

periods = ["All periods"] + sorted(daily["time_period"].dropna().unique().tolist())
selected_period = st.sidebar.selectbox("Select time period", periods)

filtered = daily.copy()

if selected_city != "All cities":
    filtered = filtered[filtered["city"] == selected_city]

if selected_period != "All periods":
    filtered = filtered[filtered["time_period"] == selected_period]

# KPI calculations
total_orders = filtered["delivered_orders"].sum()
total_gmv = filtered["gmv"].sum()
total_on_time = filtered["on_time_orders"].sum()

aov = total_gmv / total_orders if total_orders else 0
on_time_rate = total_on_time / total_orders * 100 if total_orders else 0

total_contribution_before_store = filtered[
    "contribution_before_store_cost"
].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Delivered orders", f"{total_orders:,.0f}")
c2.metric("GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average order value", f"₹{aov:,.2f}")
c4.metric("On-time delivery", f"{on_time_rate:.2f}%")

st.divider()

# Business overview
st.header("1. Night vs Day Performance")

period_summary = (
    filtered.groupby("time_period")
    .agg(
        orders=("delivered_orders", "sum"),
        gmv=("gmv", "sum"),
        contribution=("contribution_before_store_cost", "sum"),
        on_time=("on_time_orders", "sum")
    )
)

period_summary["AOV"] = (
    period_summary["gmv"] / period_summary["orders"]
)

period_summary["On-time %"] = (
    period_summary["on_time"] / period_summary["orders"] * 100
)

period_summary["Contribution per order before store cost"] = (
    period_summary["contribution"] / period_summary["orders"]
)

st.dataframe(
    period_summary.round(2),
    use_container_width=True
)

left, right = st.columns(2)

with left:
    st.subheader("Delivered orders by period")
    st.bar_chart(period_summary["orders"])

with right:
    st.subheader("Average order value")
    st.bar_chart(period_summary["AOV"])

st.caption(
    "Contribution shown here is before fixed night-store costs. "
    "The overall night contribution after fixed store costs was -₹22.78 per order."
)

st.divider()

# City performance
st.header("2. City-wise Performance")

city_filtered = city.copy()

if selected_city != "All cities":
    city_filtered = city_filtered[
        city_filtered["city"] == selected_city
    ]

if selected_period != "All periods":
    city_filtered = city_filtered[
        city_filtered["time_period"] == selected_period
    ]

st.dataframe(
    city_filtered.round(2),
    use_container_width=True
)

st.subheader("Contribution before fixed store costs by city")
city_chart = city_filtered.pivot_table(
    index="city",
    columns="time_period",
    values="contribution_before_store_cost",
    aggfunc="sum"
).fillna(0)

st.bar_chart(city_chart)

st.divider()

# Customer behaviour and refunds
st.header("3. Customer Behaviour and Refunds")

r1, r2, r3 = st.columns(3)
r1.metric("Night repeat rate", "85.72%")
r2.metric("Night refund rate", "2.72%")
r3.metric("Day refund rate", "1.81%")

st.dataframe(refunds.round(2), use_container_width=True)

st.caption(
    "Refund rates use matched refunds classified by the original order's "
    "night/day period. The 33 refunds linked to pre-launch orders are excluded."
)

st.divider()

# Experiment analysis
st.header("4. Free-delivery Experiment")

st.write(
    "Free delivery increased night-order frequency, but reduced "
    "contribution per assigned user."
)

st.dataframe(experiment.round(2), use_container_width=True)

st.metric("Night-order lift", "+14.85%")
st.metric("Statistical p-value", "1.66 × 10⁻¹⁰")
st.metric("Contribution per user: control", "₹40.30")
st.metric("Contribution per user: free delivery", "₹27.82")

st.subheader("Weekly experiment lift")

st.line_chart(
    weekly.set_index("week_start")["lift_percentage"]
)

st.caption(
    "Weekly lift is descriptive. It declined from 36.57% in the first week "
    "to approximately zero in the final week."
)

st.divider()

# Business conclusion
st.header("5. Business Recommendation")

st.warning(
    "Night orders have strong repeat behaviour, but overall night "
    "contribution is negative after fixed night-store costs."
)

st.markdown("""
**Recommended actions**

1. Avoid unconditional free delivery across all night orders.
2. Investigate night-store costs and utilization, especially in Hyderabad.
3. Test targeted promotions and minimum-order-value conditions.
4. Monitor refund rates and delivery performance by city.
5. Review contribution margin before scaling night operations.
""")

st.caption(
    "Zippto Night Owl | Data Analyst (Gen AI) Hackathon Project"
)

