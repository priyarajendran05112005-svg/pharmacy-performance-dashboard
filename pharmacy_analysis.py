"""
Pharmacy Performance Dashboard - Python analysis
Run: python pharmacy_analysis.py
Input: pharmacy_sales_sample.csv
Outputs: cleaned data and summary CSV files in outputs/
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"
OUTPUT.mkdir(exist_ok=True)

pharmacy_dataset = pd.read_csv(ROOT / "pharmacy_sales_sample.csv")
pharmacy_dataset["Date"] = pd.to_datetime(pharmacy_dataset["Date"], errors="coerce")

for column_name in ["UnitsSold", "UnitPriceINR", "TotalRevenueINR"]:
    pharmacy_dataset[column_name] = pd.to_numeric(pharmacy_dataset[column_name], errors="coerce")

text_columns = ["TransactionID", "DrugName", "Category", "StoreLocation", "GenericStatus"]
for column_name in text_columns:
    pharmacy_dataset[column_name] = pharmacy_dataset[column_name].astype("string").str.strip()

pharmacy_dataset["GenericStatus"] = pharmacy_dataset["GenericStatus"].str.title()
pharmacy_dataset = pharmacy_dataset.drop_duplicates()
pharmacy_dataset = pharmacy_dataset.dropna(subset=cols if False else [
    "TransactionID", "Date", "DrugName", "Category", "UnitsSold",
    "UnitPriceINR", "TotalRevenueINR", "StoreLocation", "GenericStatus"
])
pharmacy_dataset = pharmacy_dataset[
    (pharmacy_dataset["UnitsSold"] > 0) &
    (pharmacy_dataset["UnitPriceINR"] > 0) &
    (pharmacy_dataset["TotalRevenueINR"] >= 0)
].copy()

pharmacy_dataset["CalculatedRevenueINR"] = (
    pharmacy_dataset["UnitsSold"] * pharmacy_dataset["UnitPriceINR"]
)
pharmacy_dataset["RevenueDifferenceINR"] = (
    pharmacy_dataset["TotalRevenueINR"] - pharmacy_dataset["CalculatedRevenueINR"]
)

total_revenue = pharmacy_dataset["TotalRevenueINR"].sum()
total_units_sold = pharmacy_dataset["UnitsSold"].sum()
total_transactions = pharmacy_dataset["TransactionID"].nunique()
average_transaction_value = total_revenue / total_transactions if total_transactions else 0

category_performance = pharmacy_dataset.groupby("Category", as_index=False).agg(
    TotalRevenueINR=("TotalRevenueINR", "sum"),
    TotalUnitsSold=("UnitsSold", "sum"),
    TransactionCount=("TransactionID", "nunique")
).sort_values("TotalRevenueINR", ascending=False)

drug_performance = pharmacy_dataset.groupby("DrugName", as_index=False).agg(
    TotalRevenueINR=("TotalRevenueINR", "sum"),
    TotalUnitsSold=("UnitsSold", "sum")
).sort_values("TotalRevenueINR", ascending=False)

generic_branded_performance = pharmacy_dataset.groupby("GenericStatus", as_index=False).agg(
    TotalRevenueINR=("TotalRevenueINR", "sum"),
    TotalUnitsSold=("UnitsSold", "sum"),
    TransactionCount=("TransactionID", "nunique")
)
generic_branded_performance["RevenueContributionPercent"] = (
    generic_branded_performance["TotalRevenueINR"] / total_revenue * 100
)
generic_branded_performance["UnitContributionPercent"] = (
    generic_branded_performance["TotalUnitsSold"] / total_units_sold * 100
)

store_performance = pharmacy_dataset.groupby("StoreLocation", as_index=False).agg(
    TotalRevenueINR=("TotalRevenueINR", "sum"),
    TotalUnitsSold=("UnitsSold", "sum")
).sort_values("TotalRevenueINR", ascending=False)

daily_sales = pharmacy_dataset.groupby("Date", as_index=False).agg(
    DailyRevenueINR=("TotalRevenueINR", "sum"),
    DailyUnitsSold=("UnitsSold", "sum")
).sort_values("Date")
daily_sales["DailyRevenueGrowthPercent"] = daily_sales["DailyRevenueINR"].pct_change() * 100
daily_sales["Date"] = daily_sales["Date"].dt.strftime("%Y-%m-%d")

summary = pd.DataFrame([
    ["Total revenue (INR)", total_revenue],
    ["Units sold", total_units_sold],
    ["Transactions", total_transactions],
    ["Average revenue per transaction (INR)", average_transaction_value],
    ["First-to-last date revenue change (%)",
     (daily_sales["DailyRevenueINR"].iloc[-1] / daily_sales["DailyRevenueINR"].iloc[0] - 1) * 100],
    ["Gross margin", "Not calculable: unit cost missing"],
    ["Inventory priority", "Cannot calculate reorder needs: stock-on-hand and reorder data missing"],
    ["Validation", f"{len(pharmacy_dataset)} rows; {int(pharmacy_dataset.isna().sum().sum())} missing values; revenue formula checked"]
], columns=["Metric", "Value"])

pharmacy_dataset.to_csv(OUTPUT/"cleaned_pharmacy_dataset.csv", index=False, date_format="%Y-%m-%d")
category_performance.to_csv(OUTPUT/"category_performance.csv", index=False)
drug_performance.to_csv(OUTPUT/"drug_performance.csv", index=False)
generic_branded_performance.to_csv(OUTPUT/"generic_branded_performance.csv", index=False)
store_performance.to_csv(OUTPUT/"store_performance.csv", index=False)
daily_sales.to_csv(OUTPUT/"daily_sales.csv", index=False)
summary.to_csv(OUTPUT/"kpi_summary.csv", index=False)

print("PHARMACY PERFORMANCE ANALYSIS COMPLETE")
print(f"Revenue: INR {total_revenue:,.0f}")
print(f"Units sold: {total_units_sold:,}")
print(f"Transactions: {total_transactions}")
print(f"Average transaction value: INR {average_transaction_value:,.0f}")
print(f"Revenue mismatches: {(pharmacy_dataset['RevenueDifferenceINR'].abs() > 0.01).sum()}")
print(f"Outputs saved to: {OUTPUT}")
