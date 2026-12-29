<<<<<<< HEAD
# Warehouse Sales Analytics App

Web GUI for exploring warehouse and retail sales. Flask backend, SQLite database, plain HTML/JS frontend.

## Features
- KPI dashboard with year, item type and supplier filters
- Product search with ABC classification
- PDF, Excel and CSV report download
- CSV upload and data quality checks

## Run
Needs Python 3.10+. On Windows double-click `start.bat`, or:

```bash
pip install -r requirements.txt
python run.py
```
Open http://127.0.0.1:5000. The first run builds the database from `data/WAREHOUSE.csv.gz`.

## Test
```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Structure
```
app/      db.py, analytics.py, reports.py, server.py, static/index.html
data/     compressed source CSV (database is generated, not committed)
docs/     analytics report and EDA notebook (snapshot of the original data)
powerbi/  Power BI project and its CSV tables (not tested in Power BI Desktop)
tests/    API tests
```

## API
`/api/summary`, `/api/products`, `/api/filters`, `/api/quality`, `/api/report/{pdf|excel|csv}`, `POST /api/upload`

## Data notes
2021-2025 are missing and most years are partial, so compare monthly averages or the same months. There is no price, cost or stock data.

## Limits
Runs locally for one user. There is no login, so do not expose it to the internet as it is.

## Push to GitHub
Create an empty repository on github.com (no README), then run inside this folder:

```bash
git init
git add .
git commit -m "Warehouse analytics app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/warehouse-analytics-app.git
git push -u origin main
```
Check that you are allowed to share the data before making the repository public; otherwise keep it private.
=======

>>>>>>> 1ed4a9ed5d94af9012ac4cf9ebb73fa36d2b420f
