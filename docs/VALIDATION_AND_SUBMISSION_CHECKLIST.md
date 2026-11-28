# Validation and Submission Checklist

This file separates completed technical checks from any requirement that still needs exact source material or manual review.

## Verified project workflow

| Step | Status | Evidence |
|---|---|---|
| Generate sample sales data | Passed | CI generated the raw dataset |
| Clean and validate data | Passed | Earlier pipeline run produced 1,197 cleaned records from 1,200 raw records |
| Load data into SQLite | Passed | CI generated the SQLite database |
| Calculate KPIs and export charts | Passed | Pipeline step completed in CI |
| Expanded data-quality tests | Passed | GitHub Actions test step completed successfully |
| Streamlit dashboard startup | Passed | CI launched Streamlit and received a successful HTTP response |
| Project synopsis | Added | `docs/Synopsis.md` |
| Project report | Present in Markdown | `docs/Project_Report.md` |
| GitHub Actions automation | Passed | Full pipeline, tests, and dashboard smoke test succeeded |

## Important data note

The dataset is synthetic. It demonstrates the pipeline and dashboard workflow; it is not actual HCL or customer sales data.

## Remaining submission requirement

- [ ] Exact HCL P1–P20 Excel prompt responses and evidence. The exact prompt workbook/screenshots are not present in the accessible files, so their wording cannot be safely reconstructed or claimed complete.
- [ ] If HCL requires a specific synopsis/report template, compare the Markdown documents with that official template before final submission.
- [ ] Optional manual visual review of dashboard layout in a browser. Automated startup and HTTP smoke test passed; this does not verify every visual detail.

## Re-run locally

From the repository root:

```bash
python src/01_generate_data.py
python src/02_clean_data.py
python src/03_load_sql.py
python src/04_analysis_charts.py
python -m pytest -q
streamlit run app/streamlit_app.py
```

The GitHub Actions workflow performs pipeline generation, automated tests, and a Streamlit HTTP smoke test on every push and pull request.
