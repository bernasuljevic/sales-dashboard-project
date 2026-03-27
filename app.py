import streamlit as st
import pandas as pd

st.title("📊 Sales Dashboard")

# Veri oku
df = pd.read_csv("sales.csv")

# Sidebar filtre
st.sidebar.header("Filter")

city = st.sidebar.selectbox("Select City", df["city"].unique())

filtered_df = df[df["city"] == city]

# Toplam satış
total_sales = filtered_df["sales"].sum()
st.metric("Total Sales", total_sales)

# Grafik
st.subheader("Sales by Product")
st.bar_chart(filtered_df.groupby("product")["sales"].sum())

# Veri göster
st.subheader("Data")
st.write(filtered_df)