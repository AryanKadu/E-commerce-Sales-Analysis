import pandas as pd
import matplotlib.pyplot as plt

# Load Data
try:
    df = pd.read_csv("data/sales_data.csv")
except FileNotFoundError:
    print("Error: data.csv not found")
    exit()

# Validation
if df.empty:
    print("Dataset is empty")
    exit()

# Cleaning
df.dropna(inplace=True)
df["Date"] = pd.to_datetime(df["Date"])

print(df.head())
print(df.info())

# Analysis

# Total Revenue
total_revenue = df["Total_Sales"].sum()
print("Total Revenue:", total_revenue)

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Monthly sales trend
monthly_sales = df.resample("M", on="Date")["Total_Sales"].sum()

# Region-wise sales
region_sales = df.groupby("Region")["Total_Sales"].sum()

# Visualization 1: Sales Trend
plt.figure()
plt.plot(monthly_sales)
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.title("Monthly Sales Trend")
plt.savefig("visualizations/sales_trend.png")
plt.close()

# Visualization 2: Product Sales
plt.figure()
product_sales.plot(kind="bar")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.title("Product-wise Sales Distribution")
plt.savefig("visualizations/product_sales.png")
plt.close()

print("Analysis completed successfully.")
