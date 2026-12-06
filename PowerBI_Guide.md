# Power BI Desktop – Quick Build Guide

## Import
1. Open Power BI Desktop.
2. Home → Get data → Text/CSV.
3. Select `outputs/cleaned_pharmacy_dataset.csv`.
4. Select Load. The cleaned dataset already contains validated numeric/date columns.

## Suggested one-page layout
Top row: four Card visuals:
- `TotalRevenueINR` → Sum (rename title to Total Revenue)
- `UnitsSold` → Sum (Total Units Sold)
- `TransactionID` → Distinct count (Transactions)
- `TotalRevenueINR` → Average is NOT the correct average transaction value. Use the DAX measure below instead.

Middle row:
- Line chart: X-axis `Date`; Y-axis Sum of `TotalRevenueINR`.
- Clustered bar chart: Y-axis `Category`; X-axis Sum of `TotalRevenueINR`.
- Donut chart: Legend `GenericStatus`; Values Sum of `TotalRevenueINR`.

Bottom row:
- Bar chart: Y-axis `StoreLocation`; X-axis Sum of `TotalRevenueINR`.
- Bar chart: Y-axis `DrugName`; X-axis Sum of `TotalRevenueINR`; sort descending.

## Add measures
Modeling → New measure, then copy measures from `DAX_Measures.txt`.
For card formatting, select the card → Format visual → Callout/Value → Display units → None (menu wording can vary by Power BI version).

## Save
File → Save as → `Pharmacy_Performance_Dashboard.pbix`.

## Important
This is a small synthetic sample of only 10 transactions over five days. Label the dashboard as sample analysis and avoid claiming a sustained trend.
