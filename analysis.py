import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==============================
# LOAD DATA
# ==============================
df = pd.read_csv("sales.csv", encoding="cp1252")

print("Dataset Shape:", df.shape)
print(df.head())

# ==============================
# DATA CLEANING
# ==============================

# Remove duplicates
df.drop_duplicates(inplace=True)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month-Year column
df['Month'] = df['Order Date'].dt.to_period('M')

# ==============================
# KPI ANALYSIS
# ==============================

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
total_quantity = df['Quantity'].sum()

print("\n===== KPI SUMMARY =====")
print(f"Total Revenue : ${total_sales:,.2f}")
print(f"Total Profit  : ${total_profit:,.2f}")
print(f"Total Orders  : {total_orders}")
print(f"Total Quantity: {total_quantity}")

# ==============================
# REVENUE TREND ANALYSIS
# ==============================

monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(12,6))
monthly_sales.plot(marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()

# ==============================
# TOP 10 PRODUCTS
# ==============================

top_products = (
    df.groupby('Product Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))
top_products.plot(kind='bar')
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

# ==============================
# CATEGORY ANALYSIS
# ==============================

category_sales = (
    df.groupby('Category')['Sales']
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar')
plt.title("Revenue by Category")
plt.ylabel("Revenue")
plt.show()

print("\nCategory Revenue:")
print(category_sales)

# ==============================
# REGION ANALYSIS
# ==============================

region_sales = df.groupby('Region')['Sales'].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind='bar')
plt.title("Revenue by Region")
plt.ylabel("Revenue")
plt.show()

print("\nRegion Revenue:")
print(region_sales)

# ==============================
# PROFIT ANALYSIS
# ==============================

region_profit = df.groupby('Region')['Profit'].sum()

plt.figure(figsize=(8,5))
region_profit.plot(kind='bar')
plt.title("Profit by Region")
plt.ylabel("Profit")
plt.show()

# ==============================
# SALES VS PROFIT
# ==============================

plt.figure(figsize=(10,6))
sns.scatterplot(
    data=df,
    x='Sales',
    y='Profit'
)

plt.title("Sales vs Profit")
plt.show()

# ==============================
# TOP PROFITABLE PRODUCTS
# ==============================

top_profit_products = (
    df.groupby('Product Name')['Profit']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop Profitable Products:")
print(top_profit_products)

# ==============================
# INSIGHTS GENERATION
# ==============================

best_category = category_sales.idxmax()
best_region = region_sales.idxmax()
best_product = top_products.idxmax()

print("\n===== BUSINESS INSIGHTS =====")

print(f"1. Highest revenue category: {best_category}")
print(f"2. Best performing region: {best_region}")
print(f"3. Top selling product: {best_product}")

lowest_region = region_sales.idxmin()
print(f"4. Lowest performing region: {lowest_region}")

# ==============================
# RECOMMENDATIONS
# ==============================

print("\n===== RECOMMENDATIONS =====")

print("- Increase marketing for top-performing products.")
print("- Focus on improving sales in low-performing regions.")
print("- Promote high-profit categories.")
print("- Analyze low-profit products and optimize pricing.")
print("- Maintain inventory for best-selling products.")