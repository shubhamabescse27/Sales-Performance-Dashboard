# Sales Performance Dashboard

A retail sales analytics project aligned to the HCL brief: Python/pandas data cleaning, Oracle SQL star schema and analysis, and a Power BI dashboard specification.

## Project workflow
1. Generate a deterministic synthetic sales dataset.
2. Clean and validate the raw data.
3. Load cleaned data into Oracle using the star schema scripts in oracle/.
4. Run business SQL queries and calculate KPIs.
5. Build the Power BI report using the DAX measures and report guide in powerbi/.
6. Reconcile CSV, Oracle and Power BI row counts and sales totals (<= 0.1% variance).
7. Run the Python data-quality tests.

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell / VS Code terminal)
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

## Run the complete pipeline
Run commands from the project root:
```bash
python src/01_generate_data.py
python src/02_clean_data.py
python src/03_load_sql.py
python src/04_analysis_charts.py
python -m pytest -q
streamlit run app/streamlit_app.py
```

The dashboard opens in your browser (usually at `http://localhost:8501`).

## Folder structure
```text
Sales-Performance-Dashboard/
├── app/                 # Streamlit dashboard
├── data/                # Generated CSV files and SQLite database (not committed)
├── docs/                # Synopsis, project report and validation checklist
├── reports/             # Exported charts and KPI JSON (generated locally)
├── sql/                 # Star schema and business queries
├── src/                 # Data pipeline scripts
├── tests/               # Automated tests
├── .github/workflows/   # Automated CI checks
├── requirements.txt
└── README.md
```

## Data note
The dataset is synthetic and generated locally with a fixed random seed. It does not represent a real company or actual financial performance. Mention this clearly in any presentation or report.

## Key business questions
- How does revenue change month by month?
- Which regions generate the most revenue?
- Which product categories contribute most to revenue?
- What are total orders, revenue, profit and average order value?

## HCL brief deliverables
- [KPI definitions and problem statement](docs/KPI_DEFINITIONS.md)
- [Star schema](docs/STAR_SCHEMA.md)
- [Oracle DDL and analysis](oracle/)
- [Power BI DAX measures](powerbi/DAX_Measures.dax)
- [Power BI report build guide](powerbi/REPORT_BUILD_GUIDE.md)
- [Power BI handoff checklist](docs/POWER_BI_HANDOFF.md)
- [Data reconciliation template](docs/DATA_RECONCILIATION_TEMPLATE.md)

**Submission status:** the repository includes Oracle SQL and Power BI build assets, but the actual PBIX and a measured CSV/Oracle/Power BI reconciliation are still outstanding. The current generated data is synthetic demo data, not the Kaggle source dataset.

## Submission documents
- [Project Synopsis](docs/Synopsis.md)
- [Project Report](docs/Project_Report.md)
- [Validation and Submission Checklist](docs/VALIDATION_AND_SUBMISSION_CHECKLIST.md)

## Automated checks
GitHub Actions generates the dataset, runs the pipeline, executes the tests, and smoke-tests the Streamlit HTTP endpoint on each push and pull request. See the [Actions runs](../../actions).

## Repository
This project is maintained in [shubhamabescse27/Sales-Performance-Dashboard](https://github.com/shubhamabescse27/Sales-Performance-Dashboard).
