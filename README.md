# Sales Performance Dashboard

An end-to-end retail analytics project built to match **Project No. 1** in the supplied project brief: Python/pandas data cleaning, Oracle SQL star schema and analysis, and a Power BI report.

## Data source
The project uses the Kaggle Retail Sales Dataset (4,310 source rows, 21 columns), mirrored at [Nabamit/Retail_sales_Dataset_kaggle](https://github.com/Nabamit/Retail_sales_Dataset_kaggle). The source describes the data as synthetic practice data; it is not real HCL/company data. See [data source and cleaning decisions](docs/DATA_SOURCE_AND_DICTIONARY.md).

## Run on Windows (easy method)
1. Install Python 3.10+ and Git (if not already installed).
2. Download this repository as ZIP and extract it.
3. Double-click `run_project.bat`. It creates a virtual environment, installs requirements, downloads the public dataset mirror if needed, cleans data, generates charts and runs tests.
4. Check `data/clean/` and `reports/` for outputs.

If automatic download fails, download the CSV from the [Kaggle Retail Sales Dataset](https://www.kaggle.com/datasets/satyakidas07/retail-sales-dataset) and save it as `data/raw/retail_sales_dataset.csv`. The source CSV is not committed because its redistribution licence is not confirmed.

## Run the Python pipeline manually
Requirements: Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src/01_generate_data.py
python src/02_clean_data.py
python src/04_analysis_charts.py
python -m pytest -q
```

Outputs:
- `data/clean/sales_clean.csv`
- `reports/data_quality_report.json`
- `reports/insights_summary.json`
- `reports/csv_validation.json` (local CSV-only checks)
- `reports/monthly_sales.csv`, `reports/regional_sales.csv`, `reports/top10_products.csv` (cross-tool comparison exports)
- `reports/charts/monthly_sales.png`
- `reports/charts/regional_sales.png`
- `reports/charts/top10_products.png`

## Cleaning rules
- Remove empty rows and duplicate/missing order IDs (keep first occurrence).
- Parse mixed date formats; do not invent dates for invalid values.
- Remove non-positive quantities and the source sentinel quantity 999.
- Keep negative profit values because they represent valid losses.
- Use source `sales_amount` and `profit`; do not recalculate them.
- Preserve null customer satisfaction; it is not used as a sales KPI.

All row removals and totals are recorded in the data-quality report.

## Oracle SQL
Follow the exact run order in [oracle/00_RUN_ORDER.md](oracle/00_RUN_ORDER.md):
1. `oracle/01_schema.sql` — create dimensions and fact table.
2. `oracle/02_create_staging_table.sql` — create the staging table.
3. Load `data/clean/sales_clean.csv` with `oracle/sales_staging.ctl` using SQL*Loader.
4. `oracle/03_staging_and_load.sql` — populate dimensions and fact table.
5. `oracle/04_views_and_analysis.sql` — KPI view, monthly trend, Top 10 products, regional and category analysis.
6. `oracle/05_validation.sql` — output row counts and totals for reconciliation.

Oracle execution has not been performed in this repository environment; run these scripts against your Oracle instance before claiming database validation.

## Power BI
- Import `data/clean/sales_clean.csv` (or connect to Oracle Fact Sales).
- Follow [powerbi/POWER_BI_DESKTOP_STEPS.md](powerbi/POWER_BI_DESKTOP_STEPS.md) for the click-by-click build.
- Create dimensions from `powerbi/Dimension_Tables.dax`, relationships, and measures from `powerbi/DAX_Measures.dax`.
- Apply `powerbi/Sales_Dashboard_Theme.json` if desired.
- Save the genuine Power BI Desktop report as `powerbi/Sales_Performance_Dashboard.pbix`.

**PBIX status:** the repository currently contains the DAX measures and build guide, not the final binary PBIX. A real PBIX must be saved from Power BI Desktop; no placeholder file is passed off as a dashboard.

## Acceptance checks from the brief
- Top 10 products and monthly trend must match source calculations.
- At least 5 KPI cards and 3 slicers.
- CSV vs Oracle vs Power BI total sales variance <= 0.1%.
- See `docs/DATA_RECONCILIATION_TEMPLATE.md` for the reconciliation record.

## Folder structure
```text
app/                 # legacy Streamlit demo (not the required Power BI deliverable)
data/raw/            # local Kaggle source CSV (download separately)
data/clean/          # generated cleaned CSV (not committed)
docs/                # source dictionary, report, synopsis, schema, checklist and demo script
oracle/              # Oracle DDL, staging, load and analysis SQL
powerbi/             # DAX measures, dimensions and PBIX build guide
reports/             # generated quality report, insights and charts
src/                 # Python cleaning and analysis pipeline
tests/               # automated data-cleaning tests
```

## Repository
https://github.com/shubhamabescse27/Sales-Performance-Dashboard


## Quick dashboard preview (browser-based)

A supplementary interactive dashboard is available at [dashboard/index.html](dashboard/index.html). It is not a Power BI `.pbix` file; it is a browser-based preview for reviewing the cleaned sales data when Power BI Desktop is unavailable.

### Run it
1. Run `run_project.bat` to generate `data/clean/sales_clean.csv`.
2. Open `dashboard/index.html` in a browser (or use VS Code Live Server).
3. Choose `data/clean/sales_clean.csv) in the file picker.
4. Use the Region, Category and Year filters. KPI cards, monthly trend, regional sales, top products and category profit update from the uploaded CSV.

The dashboard uses Chart.js and Papa Parse from public CDNs, so an internet connection is needed when opening it. The actual Power BI deliverable remains a separate `.pbix` file and must be created and saved in Power BI Desktop.
