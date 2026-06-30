import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("data_cleaning_sales_dataset.csv")

print("Original Dataset")
print(df.head())

# -------------------------
# Data Cleaning
# -------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values in numeric columns
numeric_cols = df.select_dtypes(include=['number']).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing values in text columns
text_cols = df.select_dtypes(include=['object']).columns

for col in text_cols:
    df[col] = df[col].fillna("Unknown")

# Standardize text columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# Create Sales column if not present
if 'Sales' not in df.columns:
    df['Sales'] = df['Quantity'] * df['UnitPrice']

# Save cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nData Cleaning Completed")

# -------------------------
# Reporting
# -------------------------

# Sales by Region
region_report = df.groupby("Region")["Sales"].sum().reset_index()

# Sales by Product
product_report = df.groupby("Product")["Sales"].sum().reset_index()

# Save reports
with pd.ExcelWriter("summary_report.xlsx") as writer:
    region_report.to_excel(writer, sheet_name="Region Report", index=False)
    product_report.to_excel(writer, sheet_name="Product Report", index=False)

print("Report Generated Successfully")

# -------------------------
# Visualization
# -------------------------

plt.figure(figsize=(8,5))
plt.bar(region_report["Region"], region_report["Sales"])
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_region.png")
plt.show()

print("Dashboard Chart Saved")