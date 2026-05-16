import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv", encoding='latin1')
# Show first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Convert Order Date column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month column
df['Month'] = df['Order Date'].dt.month

# Total Sales
print("Total Sales:", df['Sales'].sum())

# Monthly sales analysis
monthly_sales = df.groupby('Month')['Sales'].sum()

# Plot sales trend
plt.figure(figsize=(10,5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)

plt.show()

# Top 10 products
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))
top_products.plot(kind='bar')

plt.title("Top 10 Products by Sales")
plt.xlabel("Products")
plt.ylabel("Sales")

plt.show()
plt.show()

# Region-wise sales
region_sales = df.groupby('Region')['Sales'].sum()

plt.figure(figsize=(8,8))
region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Region-wise Sales")
plt.ylabel("")

plt.show()

# Category-wise sales
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar')

plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.show()

# Highest sales month
highest_month = monthly_sales.idxmax()

print("Highest Sales Month:", highest_month)

# Lowest sales month
lowest_month = monthly_sales.idxmin()

print("Lowest Sales Month:", lowest_month)