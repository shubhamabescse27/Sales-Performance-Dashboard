# Validation and Submission Checklist

This file separates completed work from checks that still need a real run or manual review.

## Verified project workflow

| Step | Status | Evidence |
|---|---|---|
| Generate sample sales data | Passed earlier | Pipeline generated 1,200 synthetic raw records |
| Clean and validate data | Passed earlier | Pipeline produced 1,197 cleaned records |
| Load data into SQLite | Passed earlier | SQLite database was created |
| Calculate KPIs and export charts | Passed earlier | KPI JSON and four chart PNGs were generated |
| Original automated test run | Passed earlier | `python -m pytest -q` returned 1 passed before the test suite was expanded |
| Expanded data-quality tests | Added; CI run pending | Five tests now cover duplicates, invalid rows, derived values, dates/dimensions, numeric values and discounts |
| GitHub Actions | Added; first workflow result pending | `.github/workflows/tests.yml` runs pytest on pushes and pull requests |
| Streamlit dashboard | Source present; browser runtime not independently verified | `app/streamlit_app.py` exists |

## Important data note

The dataset is synthetic. It demonstrates the pipeline and dashboard workflow; it is not actual HCL or customer sales data.

## Repository contents checked

The repository contains the README, requirements, ignore rules, Streamlit app, Python pipeline scripts, SQL schema and queries, Markdown report, expanded tests, and GitHub Actions workflow.

Generated CSV/database/chart outputs and the final PDF report are not confirmed as committed in this GitHub repository. They are included in the separately prepared LMS ZIP package.

## Remaining submission checks

- [ ] Confirm the new GitHub Actions workflow passes after GitHub finishes running it.
- [ ] Run the Streamlit app locally and verify filters, charts, and KPIs in a browser.
- [ ] Map the exact HCL P1–P20 prompt wording to responses and evidence. The exact prompt workbook has not been located in the accessible project files, so no guessed prompt answers have been added.
- [ ] Confirm whether HCL requires a separate synopsis; no synopsis file is currently confirmed in this repository.
- [ ] Open the LMS ZIP and verify its contents against the official submission checklist.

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

Update this checklist only after new test results or manual dashboard checks are actually observed.
