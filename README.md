# Pharmacy Performance Dashboard

**Beginner-friendly healthcare/pharmacy data analytics project**  
Dataset: synthetic pharmacy transactions, 1–5 June 2026 (10 records).

## Project contents
- `pharmacy_sales_sample.csv` — source dataset
- `pharmacy_analysis.py` — complete Python/pandas cleaning and analysis program
- `outputs/` — cleaned dataset and summary CSVs ready to import into Power BI
- `dashboard_preview.html` — browser-based interactive dashboard preview
- `PowerBI_Guide.md` — concise steps to build the report in Power BI Desktop
- `DAX_Measures.txt` — optional measures for Power BI
- `requirements.txt` — Python dependency

## Run the Python analysis
Install Python 3.10+ then run:

```bash
pip install -r requirements.txt
python pharmacy_analysis.py
```

The script recreates the CSV files in `outputs/`.

## View the dashboard preview
Open `dashboard_preview.html` in a web browser. It uses Chart.js from a public CDN, so an internet connection is needed for charts to render.

## Power BI
Import `outputs/cleaned_pharmacy_dataset.csv` into Power BI Desktop, then follow `PowerBI_Guide.md`. Save the finished report as `Pharmacy_Performance_Dashboard.pbix`.

## Key findings
- Total revenue: **₹54,260**
- Units sold: **1,165**
- Transactions: **10**
- Average revenue per transaction: **₹5,426**
- Branded products generated **66.7% of revenue**; generic products accounted for **69.1% of units**.
- Highest-revenue category: **Supplement** (₹15,750).
- Highest-revenue product: **Vitamin D3 60k** (₹15,750).
- Highest-revenue store: **Delhi Central**.
- First-to-last observed day revenue change: **206.3%**. This is only a five-day sample comparison, not a reliable long-term growth rate.

## Data limitations
The source has no unit purchase cost/COGS, stock-on-hand, reorder point, expiry date, or supplier lead time. Therefore gross profit, gross margin, and stock reorder priorities **cannot be calculated** from this dataset. Do not present them as measured results.

## Submission
Upload this whole folder to a GitHub repository. Add your published Power BI report link (if you publish it) to this README. Use only this synthetic dataset for any public report; Power BI Publish to web makes report content publicly accessible. The HTML preview is a useful view-only fallback, but it is not a `.pbix` file.


## Publish the dashboard with GitHub Pages
1. Create a public GitHub repository named `pharmacy-performance-dashboard`.
2. Upload the contents of this project folder to the repository root (not the outer ZIP folder).
3. In GitHub, open **Settings → Pages**.
4. Under Build and deployment, choose **Deploy from a branch**.
5. Select branch `main` and folder `/ (root)`, then save.
6. GitHub Pages will publish the `index.html` dashboard. It may take a few minutes.
7. Put the resulting Pages URL in your final EdVyro submission.

The dashboard uses Chart.js from a CDN, so an internet connection is required for the charts to load.

## Files to include in your repository
Keep `index.html`, `dashboard_preview.html`, `pharmacy_analysis.py`, `pharmacy_sales_sample.csv`, `outputs/`, `Analysis_Report.md`, `PowerBI_Guide.md`, `DAX_Measures.txt`, and `requirements.txt`.
