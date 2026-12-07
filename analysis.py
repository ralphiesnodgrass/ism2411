# ISM2411 Capstone — Retail Sales Analysis
# Author: [Paul Barrus]
# Date:   [12/6/2026]
#
# Business Questions:
#   1. Which products bring in the most revenue?
#   2. How does revenue change over the year?
#   3. Which regions perform best?
#   4. Who are the best customers?
#   5. What does a typical order look like?
# AI Disclosure: [I used ai to help debug and troubleshooting]

import os
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

try:
    import seaborn as sns
    sns.set_theme(style="whitegrid")
except ImportError:  
    sns = None


try:
    BASE_DIR = Path(__file__).resolve().parent
except NameError:
    BASE_DIR = Path(os.getcwd())

DATA_DIR = BASE_DIR / "data"
CHART_DIR = BASE_DIR / "charts"
DATA_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)

# ── 1. LOAD ───────────────────────────────────────────────
DATA_FILE = DATA_DIR / "raw_sales.csv"  
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Document issues before changing anything
print(df["region"].value_counts(dropna=False))
print("Duplicate rows:", df.duplicated().sum())

# Observation: 5000 rows and 6 columns, no duplicate rows.
# Observation: 50 null values in the region column. Every other column is complete.
# Observation: order_date is stored as an object, not a date.
# Observation: quantity is very skewed. The median is 3 but the max is 200, so some orders are big bulk purchases mostly cheap items like Printer Paper.

# Check: revenue / quantity gives the same price every time for each product, so the bulk orders are consistent and not typing errors.
df["unit_price"] = df["revenue"] / df["quantity"]
print(df.groupby("product")["unit_price"].agg(["min", "max"]))

# Fill missing region with "Unknown" instead of dropping
# Reason: dropping would remove 50 real sales from the revenue totals
df["region"] = df["region"].fillna("Unknown")

# Parse order_date so dates sort in order and can be grouped by month
df["order_date"] = pd.to_datetime(df["order_date"])

# Keep bulk orders, but flag them
# Reason: prices match the normal price for each product, so they are real
# sales. Dropping them would understate revenue. The flag lets them be looked at separately.
df["bulk_order"] = df["quantity"] >= 50
print("Bulk orders:", df["bulk_order"].sum())

# Drop unit_price
# Reason: it was only used for the check above, not needed in the clean file
df = df.drop(columns=["unit_price"])

# Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)
print(df.isnull().sum())
print(df.dtypes)

# ── 3. DERIVED COLUMNS ────────────────────────────────────
# (revenue already exists in this dataset, so it is not recalculated)
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["quarter"] = df["order_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ────────────────────────────────
total_revenue = df["revenue"].sum()
print("\nDescriptive stats (clean):")
print(df.describe())
print("Total revenue:", round(total_revenue, 2))
print("Number of orders:", len(df))
print("Average order value:", round(df["revenue"].mean(), 2))
print("\nRevenue by region:")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────
# Question: Which products bring in the most revenue?
product_revenue = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
top10_products = product_revenue.head(10)
print(top10_products)
print("Share of revenue from top 3 products:", top10_products.head(3).sum() / total_revenue)

plt.figure(figsize=(9, 5))
plt.bar(top10_products.index, top10_products.values)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(CHART_DIR / "top10_products.png")
plt.show()

# Finding: Laptops bring in the most revenue $393,296, about 20% of the total, followed by Tablets and Monitors, and these top 3 products together make up about 41.6% of all revenue.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────
# Question: How does revenue change over the year?
monthly_revenue = df.groupby("month")["revenue"].sum()
print(monthly_revenue)
print("Highest month:", monthly_revenue.idxmax(), monthly_revenue.max())
print("Lowest month:", monthly_revenue.idxmin(), monthly_revenue.min())

plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")
plt.title("Monthly Revenue, 2025")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_revenue.png")
plt.show()

# Finding: Monthly revenue stays fairly steady around $140,000 to $180,000, peaking in May 2025 $178,784 and bottoming out in February 2025 $137,480, with no strong upward or downward trend across the year.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────
# Question: Which regions perform best?
region_revenue = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
print(region_revenue)
print(region_revenue / total_revenue)

plt.figure(figsize=(7, 5))
plt.bar(region_revenue.index, region_revenue.values)
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig(CHART_DIR / "region_revenue.png")
plt.show()

# Finding: The South is the top region with $625,298, about 32.5% of total revenue, followed by the West 25.9%, North 21.5%, and East 19.3%, while the orders with an unknown region account for only about 0.8%.

# ── 8. BUSINESS QUESTION 4 ────────────────────────────────
# Question: Who are the best customers?
customer_revenue = df.groupby("customer_id")["revenue"].sum().sort_values(ascending=False)
top10_customers = customer_revenue.head(10)
print(top10_customers)
print(customer_revenue.describe())
print("Share of revenue from top 10 customers:", top10_customers.sum() / total_revenue)

plt.figure(figsize=(9, 5))
plt.bar(top10_customers.index.astype(str), top10_customers.values)
plt.title("Top 10 Customers by Total Spend")
plt.xlabel("Customer ID")
plt.ylabel("Total Spend ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(CHART_DIR / "top10_customers.png")
plt.show()

# Finding: Customer C1087 spent the most $18,902, but revenue is spread across 800 customers, so the top 10 together account for only about 7.2% of total revenue and the business does not depend on a few big accounts.

# ── 9. BUSINESS QUESTION 5 ────────────────────────────────
# Question: What does a typical order look like?
# Observation: the mean order is much higher than the median, so a few big
# orders pull the average up. The histogram shows this.
print("Mean / median order:", df["revenue"].mean(), df["revenue"].median())
print("Bulk orders and their revenue:", df["bulk_order"].sum(), df[df["bulk_order"]]["revenue"].sum())

# Orders over $2,000 are left out of the chart so the shape is readable.
# They are still in the data and in every total above.
plt.figure(figsize=(8, 5))
plt.hist(df[df["revenue"] <= 2000]["revenue"], bins=30)
plt.title("Distribution of Order Revenue (orders up to $2,000)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig(CHART_DIR / "order_revenue_hist.png")
plt.show()

# Finding: A typical order is about $190 , well below the $385 average, because a small number of large orders up to $17,100 pull the mean up, and the 49 bulk orders alone add about $66,546.

# ── 10. SAVE CLEAN DATA ───────────────────────────────────
df.to_csv(DATA_DIR / "clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
