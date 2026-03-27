import streamlit as st
import pandas as pd
import altair as alt

# SAYFA AYARI (EN ÜSTTE OLMAK ZORUNDA)
st.set_page_config(page_title="Sales Dashboard", layout="wide")

# STYLE
st.markdown("""
    <style>
    .main {
        background-color: #0E1117;
    }
    h1 {
        color: #00FFAA;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🚀 Advanced Sales Dashboard")

# VERİYİ OKU
df = pd.read_csv("sales.csv")

# TARİH FORMATLA
df["date"] = pd.to_datetime(df["date"])

# SIDEBAR
st.sidebar.header("Filters")

city = st.sidebar.selectbox("Select City", df["city"].unique())
product = st.sidebar.selectbox("Select Product", df["product"].unique())

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["date"].min(), df["date"].max()]
)

# FİLTRELE
filtered_df = df[
    (df["city"] == city) &
    (df["product"] == product) &
    (df["date"] >= pd.to_datetime(date_range[0])) &
    (df["date"] <= pd.to_datetime(date_range[1]))
]

# KPI
total_sales = filtered_df["sales"].sum()
avg_sales = filtered_df["sales"].mean()

col1, col2 = st.columns(2)

col1.metric("💰 Total Sales", f"{int(total_sales):,} ₺")
col2.metric("📈 Avg Sales", f"{int(avg_sales):,} ₺" if not pd.isna(avg_sales) else "0 ₺")

# BAR CHART (ALTair)
st.subheader("📊 Sales by Product")

bar_chart = alt.Chart(filtered_df).mark_bar(color="#00FFAA").encode(
    x="product",
    y="sales"
)

st.altair_chart(bar_chart, use_container_width=True)

# LINE CHART
st.subheader("📈 Sales Over Time")
st.line_chart(filtered_df.set_index("date")["sales"])

# PIE CHART
st.subheader("📊 Sales Distribution")

pie_chart = alt.Chart(filtered_df).mark_arc().encode(
    theta="sales",
    color="product"
)

st.altair_chart(pie_chart, use_container_width=True)

# TABLE
st.subheader("📋 Filtered Data")
st.dataframe(filtered_df)