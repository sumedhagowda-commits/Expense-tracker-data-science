import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("💰 Expense Tracker Dashboard")

df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])

st.subheader("📊 Dataset Preview")
st.dataframe(df.head())

st.subheader("💸 Category-wise Spending")

cat = df.groupby("Category")["Amount"].sum()
st.bar_chart(cat)

st.subheader("💳 Payment Method Usage")

pay = df.groupby("Payment_Method")["Amount"].sum()
st.bar_chart(pay)

st.subheader("📅 Monthly Trend")

df["Month"] = df["Date"].dt.to_period("M")
monthly = df.groupby("Month")["Amount"].sum()
st.line_chart(monthly)