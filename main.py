# =========================================
# EXPENSE TRACKER APP USING DATA SCIENCE
# =========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------------
# 1. CREATE FOLDERS
# ----------------------------
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# ----------------------------
# 2. SYNTHETIC DATA GENERATION
# ----------------------------
np.random.seed(42)

n = 300

dates = pd.date_range(start="2025-01-01", periods=n)

categories = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment", "Health"]

payment_methods = ["Cash", "UPI", "Card"]

data = pd.DataFrame({
    "Date": np.random.choice(dates, n),
    "Category": np.random.choice(categories, n),
    "Amount": np.random.randint(100, 8000, n),
    "Payment_Method": np.random.choice(payment_methods, n)
})

# Save dataset
data.to_csv("data/expenses.csv", index=False)

print("\n✅ Dataset Created Successfully!\n")

# ----------------------------
# 3. LOAD DATA
# ----------------------------
df = pd.read_csv("data/expenses.csv")

# ----------------------------
# 4. CLEANING
# ----------------------------
df.dropna(inplace=True)
df["Date"] = pd.to_datetime(df["Date"])

# ----------------------------
# 5. FEATURE ENGINEERING
# ----------------------------
df["Month"] = df["Date"].dt.to_period("M")
df["Day"] = df["Date"].dt.day_name()

print("📊 Dataset Preview:\n", df.head())

# ----------------------------
# 6. ANALYSIS
# ----------------------------

# Category-wise spending
category_spending = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

# Monthly spending
monthly_spending = df.groupby("Month")["Amount"].sum()

# Payment method analysis
payment_spending = df.groupby("Payment_Method")["Amount"].sum()

# ----------------------------
# 7. VISUALIZATION
# ----------------------------

sns.set(style="whitegrid")

# BAR CHART
plt.figure(figsize=(8,5))
category_spending.plot(kind="bar", color="skyblue")
plt.title("Category-wise Spending")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("outputs/category_spending.png")
plt.close()

# PIE CHART
plt.figure(figsize=(6,6))
category_spending.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense Distribution by Category")
plt.ylabel("")
plt.savefig("outputs/pie_chart.png")
plt.close()

# LINE CHART
plt.figure(figsize=(10,5))
monthly_spending.plot(kind="line", marker="o")
plt.title("Monthly Spending Trend")
plt.ylabel("Amount")
plt.xlabel("Month")
plt.tight_layout()
plt.savefig("outputs/monthly_trend.png")
plt.close()

# ----------------------------
# 8. INSIGHTS ENGINE
# ----------------------------

print("\n================ INSIGHTS ================\n")

print("💰 Total Spending:", df["Amount"].sum())

print("\n🔥 Highest Spending Category:", category_spending.idxmax())

print("\n📉 Lowest Spending Category:", category_spending.idxmin())

print("\n💳 Payment Method Analysis:\n", payment_spending)

# Overspending alert
if category_spending.max() > 200000:
    print("\n⚠️ ALERT: Overspending detected in", category_spending.idxmax())

print("\n✅ Analysis Complete! Check 'outputs' folder for graphs.")