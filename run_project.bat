@echo off
setlocal
cd /d "%~dp0"
echo ==========================================
echo   Sales Performance Dashboard - Setup
echo ==========================================

where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher not found. Install Python 3.10+ and enable PATH.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creating virtual environment...
  py -3 -m venv .venv
  if errorlevel 1 goto :error
)
call ".venv\Scripts\activate.bat"
if errorlevel 1 goto :error

echo Installing Python dependencies...
python -m pip install --upgrade pip
if errorlevel 1 goto :error
pip install -r requirements.txt
if errorlevel 1 goto :error

if not exist "data\raw" mkdir "data\raw"
if not exist "data\raw\retail_sales_dataset.csv" (
  echo Downloading the public Kaggle dataset mirror...
  curl.exe -L --fail --silent --show-error "https://raw.githubusercontent.com/Nabamit/Retail_sales_Dataset_kaggle/main/retail_sales_dataset.csv" -o "data\raw\retail_sales_dataset.csv"
  if errorlevel 1 (
    echo Dataset download failed. Download the CSV from Kaggle and save it as:
    echo data\raw\retail_sales_dataset.csv
    goto :error
  )
)

echo.
echo [1/5] Checking source dataset...
python src\01_generate_data.py
if errorlevel 1 goto :error

echo.
echo [2/5] Cleaning data...
python src\02_clean_data.py
if errorlevel 1 goto :error

echo.
echo [3/5] Creating analysis charts and insights...
python src\04_analysis_charts.py
if errorlevel 1 goto :error

echo.
echo [4/5] Validating CSV outputs and exporting comparison tables...
python src\05_validate_outputs.py
if errorlevel 1 goto :error

echo.
echo [5/5] Running automated tests...
python -m pytest -q
if errorlevel 1 goto :error

echo.
echo SUCCESS. Check data\clean and reports\ for outputs.
echo Oracle SQL files are in oracle\ and Power BI assets are in powerbi\.
pause
exit /b 0

:error
echo.
echo Setup or pipeline failed. Read the error above and share a screenshot.
pause
exit /b 1
