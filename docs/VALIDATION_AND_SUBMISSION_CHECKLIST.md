# Validation and Submission Checklist

This file records what has actually been run or checked for this repository. It is intentionally conservative: an item is not marked complete merely because it appears in a plan.

## Verified project workflow

| Step | Status | Evidence |
|---|---|---|
| Generate sample sales data | Passed | Pipeline generated 1,200 synthetic raw records |
| Clean and validate data | Passed | Pipeline produced 1,197 cleaned records |
| Load data into SQLite | Passed | SQLite database was created |
| Calculate KPIs and export charts | Passed | KPI JSON and four chart PNGs were generated |
| Automated test suite | Passed (current scope is small) | `python -m pytest -q` returned 1 passed |
| Streamlit dashboard | Source present; runtime not independently verified here | `app/streamlit_app.py` exists |

## Important data note

The dataset is synthetic. It is suitable for demonstrating the pipeline and dashboard workflow, but it must not be presented as actual HCL or customer sales data.

## Repository contents checked

The repository contains the README, requirements, ignore rules, Streamlit app, Python pipeline scripts, SQL schema and queries, a project report in Markdown, and a pipeline test.

Generated CSV/database/chart outputs and the final PDF report are not currently confirmed as committed in this GitHub repository. They are included in the separately prepared LMS ZIP package.

## Remaining submission checks

- [ ] Run the Streamlit app locally and verify filters, charts, and displayed KPIs in a browser.
- [ ] Review the exact HCL P1–P20 Excel prompt workbook and map each prompt to its response/evidence. Do not substitute guessed prompt wording.
- [ ] Confirm whether the HCL submission specifically requires a separate synopsis; no synopsis file is currently confirmed in this repository.
- [ ] Before submission, open the LMS ZIP and verify that its files match the required HCL checklist.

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

Record any new test results or manual dashboard checks here only after performing them.
