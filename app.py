
import streamlit as st
import pandas as pd

# Read Dataset
data = pd.read_csv("retail_sales_sample_dataset.csv")

# Calculate Sales
data["Total_Sales"] = data["Quantity"] * data["Price"]

# Dashboard Title
st.title("Retail Sales Dashboard")

# Total Revenue
st.metric("Total Revenue", data["Total_Sales"].sum())

# Product-wise Sales
st.subheader("Product-wise Sales")
product = data.groupby("Product")["Total_Sales"].sum()
st.bar_chart(product)

# City-wise Sales
st.subheader("City-wise Sales")
city = data.groupby("City")["Total_Sales"].sum()
st.bar_chart(city)

# Display Dataset
st.subheader("Sales Data")
st.dataframe(data)
