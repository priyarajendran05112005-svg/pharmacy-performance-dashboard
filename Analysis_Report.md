# Pharmacy Sales Analysis Report

## Objective
Analyze the supplied synthetic pharmacy transaction sample to validate data quality, summarize sales performance, compare branded and generic products, and communicate limitations relevant to business decisions.

## Dataset overview
- Records: 10 transactions
- Date range: 1 June 2026 to 5 June 2026
- Fields: TransactionID, Date, DrugName, Category, UnitsSold, UnitPriceINR, TotalRevenueINR, StoreLocation, GenericStatus
- Currency: Indian rupees (INR)

## Data validation
- Missing values: 0 in the supplied sample
- Duplicate rows: 0
- Revenue formula checked: UnitsSold × UnitPriceINR
- Revenue mismatches: 0
- Date field parsed as a date; numeric sales fields checked as numeric values.

## Key performance indicators
| KPI | Result |
|---|---:|
| Total revenue | ₹54,260 |
| Units sold | 1,165 |
| Transactions | 10 |
| Average revenue per transaction | ₹5,426 |
| Branded revenue | ₹36,175 (66.7%) |
| Generic revenue | ₹18,085 (33.3%) |
| Branded units | 360 (30.9%) |
| Generic units | 805 (69.1%) |

## Product and category insights
- Highest-revenue product: Vitamin D3 60k (₹15,750).
- Highest-revenue category: Supplement (₹15,750).
- Branded products generated the larger share of revenue in this sample.
- Generic products accounted for the larger share of units sold.

## Time and store observations
- The sample covers only five dates. The first-to-last date revenue difference is an observation within this small sample, not evidence of sustained business growth.
- Delhi Central is the highest-revenue store in the supplied sample.

## Margin and inventory limitations
The supplied dataset contains selling price but does not include purchase cost, cost of goods sold, stock-on-hand, reorder points, expiry dates, supplier lead times, or replenishment history. Therefore:
- Gross profit and gross margin cannot be calculated.
- Stockout risk and reorder quantities cannot be calculated.
- Inventory opportunities can only be identified after additional inventory and supply data are provided.

## Conclusion for decision-makers
The sample indicates that branded products contribute more revenue while generic products contribute more unit volume. Vitamin D3 60k and the Supplement category lead revenue in this small dataset. These findings should be treated as descriptive sample results because the dataset contains only ten transactions over five days.
