# 📦 Warehouse Analytics Dashboard

### An End-to-End Warehouse & Retail Sales Analytics Project

A Python-powered analytics web application designed to analyze warehouse and retail sales data, monitor business KPIs, identify top-performing products, evaluate supplier performance, and generate actionable business insights.

The project combines **Python, Flask, Pandas, SQLite, Data Analytics, and Microsoft Power BI** to demonstrate an end-to-end business intelligence workflow.

---

## 📌 Project Overview

The Warehouse Analytics Dashboard transforms raw warehouse sales data into meaningful business insights through interactive dashboards, analytical reports, and data visualization.

It helps users explore sales trends, analyze product performance, evaluate suppliers, identify data quality issues, and export analytical reports.

## ✨ Key Features

- **Interactive KPI Dashboard:** Monitor key business performance indicators.
- **Sales Analysis:** Explore warehouse and retail sales trends.
- **Product Analysis:** Search products and perform ABC classification.
- **Supplier Analysis:** Analyze supplier-level performance.
- **Dynamic Filters:** Filter data by year, item type, and supplier.
- **Data Quality Checks:** Identify data quality issues.
- **Report Generation:** Export reports in PDF, Excel, and CSV formats.
- **CSV Upload:** Upload CSV files for data analysis.
- **Power BI Integration:** Includes a Power BI project with a semantic model and report definitions.
- **Analytical Reports:** Includes an EDA notebook and documented analysis.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Data Analysis | Pandas, NumPy |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Business Intelligence | Microsoft Power BI |
| Data Visualization | Power BI |
| Testing | Pytest |
| Development Tools | VS Code, Git, GitHub |

## 🏗️ Project Architecture

```text
Raw Warehouse Data
        |
        v
Data Processing & Analysis
        |
        v
Python + Pandas
        |
        v
SQLite Database
        |
        v
Flask Backend & APIs
        |
        v
Interactive Web Dashboard
        |
        v
Business Insights & Reports
        |
        v
PDF / Excel / CSV
```

Power BI project files are also included for business intelligence reporting.

## 📊 Project Modules

### 1. Interactive Analytics Dashboard
- Business KPI monitoring
- Year-wise filtering
- Item type analysis
- Supplier filtering
- Sales performance exploration

### 2. Product Analytics
- Product search
- ABC product classification
- Product performance analysis

### 3. Supplier Analytics
- Supplier-level analysis
- Sales performance exploration

### 4. Data Quality & Reporting
- Data quality checks
- CSV data upload
- PDF report generation
- Excel report export
- CSV report export

### 5. Power BI
- Power BI report project
- Semantic model definitions
- DAX measures
- Data tables and relationships
- Custom report theme

## 📁 Project Structure

```text
warehouse-analytics-app/
│
├── app/
│   ├── __init__.py
│   ├── analytics.py
│   ├── db.py
│   ├── reports.py
│   ├── server.py
│   └── static/
│       └── index.html
│
├── data/
│   └── WAREHOUSE.csv.gz
│
├── docs/
│   ├── EDA_notebook.ipynb
│   ├── Warehouse_Analytics_Report.docx
│   └── Warehouse_Analytics_Report.pdf
│
├── powerbi/
│   ├── Warehouse.pbip
│   ├── Warehouse.Report/
│   ├── Warehouse.SemanticModel/
│   ├── data/
│   ├── DAX_measures.dax
│   ├── POWERBI_GUIDE.md
│   └── theme.json
│
├── tests/
│   └── test_app.py
│
├── .gitignore
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
├── run.py
└── start.bat
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10 or higher
- pip
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/akashkushwaha921/Warehouse-analytics-dashboard.git
```

### Step 2: Navigate to Project Directory

```bash
cd Warehouse-analytics-dashboard
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python run.py
```

Alternatively, on Windows, you can double-click:

```text
start.bat
```

### Step 7: Open Dashboard

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The application initializes its SQLite database from the compressed warehouse CSV dataset on the first run.

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/summary` | GET | Retrieve KPI summary |
| `/api/products` | GET | Retrieve product information |
| `/api/filters` | GET | Retrieve filter options |
| `/api/quality` | GET | Retrieve data quality information |
| `/api/report/pdf` | GET | Export PDF report |
| `/api/report/excel` | GET | Export Excel report |
| `/api/report/csv` | GET | Export CSV report |
| `/api/upload` | POST | Upload CSV data |

## 📈 Exploratory Data Analysis

The project includes an EDA Jupyter Notebook covering warehouse sales data exploration.

The analytical documentation is available in:

- `docs/EDA_notebook.ipynb`
- `docs/Warehouse_Analytics_Report.pdf`
- `docs/Warehouse_Analytics_Report.docx`

## 📊 Power BI Integration

The repository includes a Power BI project built using the Power BI Project format.

Included components:

- Report definitions
- Semantic model
- DAX measures
- Data tables
- Relationships
- Custom theme

Open `powerbi/Warehouse.pbip` using Power BI Desktop to explore the report project.

**Note:** The Power BI project has not yet been independently verified in Power BI Desktop.

## 🧪 Testing

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run tests:

```bash
python -m pytest
```

## ⚠️ Data Notes & Limitations

- Data for 2021–2025 is missing, and most other years are partial.
- Monthly averages or comparable months should be used for meaningful comparisons.
- The dataset does not contain price, cost, or stock information.
- The application is designed for local, single-user usage.
- Authentication is not implemented; do not expose the application publicly without appropriate security improvements.

## 🚀 Future Improvements

- Add advanced sales forecasting.
- Implement more interactive visualizations.
- Improve data quality monitoring.
- Add user authentication and role-based access.
- Introduce automated analytics reporting.
- Improve dashboard deployment and scalability.

## 👨‍💻 Author

**Akash Kushwaha**

GitHub: [@akashkushwaha921](https://github.com/akashkushwaha921)

Project Repository: [Warehouse Analytics Dashboard](https://github.com/akashkushwaha921/Warehouse-analytics-dashboard)

---

⭐ If you find this project useful, consider giving the repository a star!


