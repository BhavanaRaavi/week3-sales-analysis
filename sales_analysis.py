import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")

print("📊 SALES DATA ANALYSIS")
print("-" * 30)

# Display first rows
print("\nFirst 5 Rows:")
print(df.head())

# Basic info
print("\nRows and Columns:")
print(df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df.fillna(0, inplace=True)

# Numerical columns analysis
print("\nSummary Statistics:")
print(df.describe())

# Total sales if column exists
if "Total_Sales" in df.columns:
    total_sales = df["Total_Sales"].sum()
    highest = df["Total_Sales"].max()
    lowest = df["Total_Sales"].min()

    print("\nSales Metrics:")
    print("Total Revenue:", total_sales)
    print("Highest Sale:", highest)
    print("Lowest Sale:", lowest)

print("\n✅ Analysis Completed Successfully")