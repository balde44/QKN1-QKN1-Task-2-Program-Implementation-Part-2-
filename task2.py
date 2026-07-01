import pandas as pd

# Load the dataset
try:
    df = pd.read_excel("QKN1.xlsx")
except FileNotFoundError:
    raise FileNotFoundError("The file 'QKN1.xlsx' was not found in the current folder.")

# Remove duplicate rows
df = df.drop_duplicates()

# Calculate Debt to Income with division by zero handling
df["Debt to Income"] = df.apply(
    lambda row: row["Total Long-term Debt"] / row["Total Revenue"]
    if pd.notna(row["Total Revenue"]) and row["Total Revenue"] != 0 else None,
    axis=1
)

# Group by Business State and calculate descriptive statistics
grouped_stats = df.groupby("Business State").agg({
    "Total Long-term Debt": ["mean", "median", "min", "max"],
    "Total Equity": ["mean", "median", "min", "max"],
    "Debt to Equity": ["mean", "median", "min", "max"],
    "Debt to Income": ["mean", "median", "min", "max"],
    "Total Liabilities": ["mean", "median", "min", "max"],
    "Total Revenue": ["mean", "median", "min", "max"]
})

# Flatten column names
grouped_stats.columns = [
    "_".join(col).strip() for col in grouped_stats.columns.values
]
grouped_stats = grouped_stats.reset_index()

# Find businesses with negative Debt to Equity
negative_debt_to_equity = df[df["Debt to Equity"] < 0]

# Show results
print("Grouped Descriptive Statistics:")
print(grouped_stats)

print("\nBusinesses with Negative Debt to Equity:")
print(negative_debt_to_equity)

print("\nUpdated Data Set:")
print(df.head())