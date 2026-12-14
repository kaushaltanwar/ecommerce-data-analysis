import streamlit as st
import mysql.connector
from sales import customers, load

st.set_page_config(layout="wide")
st.title("Store performance")
st.caption("Paid orders only · All amounts in Indian rupees")
source = st.sidebar.radio("Source", ["Sample CSV", "MySQL"])
try:
    data = load(source == "MySQL")
except (mysql.connector.Error, KeyError):
    st.error("Check .env and initialize demo_orders as described in the README.")
    st.stop()
for field in ["month", "category"]:
    options = sorted(data[field].unique())
    selected = st.sidebar.multiselect(field.title(), options, default=options)
    data = data[data[field].isin(selected)]
if data.empty:
    st.info("No paid orders match these filters.")
    st.stop()
buyers = customers(data)
a, b, c, d = st.columns(4)
a.metric("Revenue", f"₹{data.revenue.sum():,}")
b.metric("Paid orders", len(data))
c.metric("Average order", f"₹{data.revenue.mean():,.2f}")
d.metric("Repeat buyers", f"{(buyers.orders > 1).sum()} of {len(buyers)}")
left, right = st.columns(2)
left.subheader("Monthly revenue")
left.line_chart(data.groupby("month").revenue.sum())
right.subheader("Sales by category")
right.bar_chart(data.groupby("category").revenue.sum(), color="#008778")
st.subheader("Customer spending")
st.dataframe(buyers)
st.download_button("Download customer report", buyers.to_csv(), "customers.csv")
