# Sales Performance Dashboard

A reproducible end-to-end data analytics project using Python, Pandas, SQLite, Matplotlib and Streamlit.

## Project workflow
1. Generate a deterministic synthetic sales dataset.
2. Clean and validate the raw data.
3. Load cleaned data into SQLite using a star schema (one fact table and two dimension tables).
4. Run business SQL queries and calculate KPIs.
5. Export four charts as PNG files.
6. Explore the results in an interactive Streamlit dashboard.
7. Run data-quality tests and a dashboard smoke test through GitHub Actions.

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

## Submission documents
- [Project Synopsis](docs/Synopsis.md)
- [Project Report](docs/Project_Report.md)
- [Validation and Submission Checklist](docs/VALIDATION_AND_SUBMISSION_CHECKLIST.md)

## Automated checks
GitHub Actions generates the dataset, runs the pipeline, executes the tests, and smoke-tests the Streamlit HTTP endpoint on each push and pull request. See the [Actions runs](../../actions).

## Repository
This project is maintained in [shubhamabescse27/Sales-Performance-Dashboard](https://github.com/shubhamabescse27/Sales-Performance-Dashboard).
