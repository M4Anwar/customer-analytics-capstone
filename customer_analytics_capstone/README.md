# Customer Analytics Capstone: Model Building & Deployment

## Project overview
This project demonstrates an end-to-end customer analytics data pipeline: synthetic data ingestion, storage, cleaning, enrichment, validation, loading into SQLite, monitoring/logging, and dashboard reporting.

**Dataset:** 10,000 intended unique customer records. The raw file intentionally includes a small number of missing values and duplicate rows so the cleaning and validation stages can be demonstrated. The pipeline removes invalid/incomplete records and duplicate CustomerIDs.

**Data source note:** The dataset is synthetic and generated for this academic project using Python with fields specified in the course handout. It is not collected from real customers or directly exported from Mockaroo.

## Technology
- Python, Pandas, NumPy
- CSV and SQLite
- Matplotlib for dashboard charts
- Git and GitHub
- Windows Task Scheduler (or cron on macOS/Linux)

## Repository structure
```text
customer_analytics_capstone/
├── data/
│   ├── raw/dataset.csv
│   └── cleaned/
│       ├── dataset_cleaned.csv
│       ├── dataset_enriched.csv
│       └── dataset_final.csv
├── scripts/pipeline.py
├── sql/schema.sql
├── diagrams/customer_analytics_erd.md
├── dashboards/
│   ├── dashboard_summary.csv
│   └── *.png
├── logs/pipeline.log
├── notebooks/
├── customer_analytics.db
├── requirements.txt
├── run_pipeline.bat
└── README.md
```

## Run the project (Windows)
1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Open Terminal and run:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python scripts/pipeline.py
   ```
   Alternatively, double-click `run_pipeline.bat` after installing dependencies.
4. Check the generated files in `data/cleaned/`, the SQLite database, and `logs/pipeline.log`.

## Pipeline stages
1. **Ingestion:** reads `data/raw/dataset.csv`.
2. **Cleaning:** standardizes field names and types, removes rows with missing required values, and removes duplicate CustomerIDs.
3. **Enrichment:** derives `age_group` and `purchase_category`.
4. **Validation:** checks nulls, unique IDs, age range, purchase values, and valid dates. A failed check stops the pipeline.
5. **Loading:** writes the final dataset to CSV and loads customer and summary tables into SQLite.
6. **Logging:** records pipeline start, row counts, checks, errors, and completion in `logs/pipeline.log`.

## Data dictionary
| Field | Description |
|---|---|
| customerid | Unique customer identifier |
| name | Synthetic customer name |
| age | Customer age in years |
| purchaseamount | Purchase amount (illustrative units) |
| country | Customer country |
| date | Purchase date |
| age_group | Derived age band |
| purchase_category | Derived purchase-value category |

## Business questions and dashboard
- Which countries contribute the highest purchase revenue?
- Which age groups have the highest average purchase amount?
- How are purchases distributed across Low, Medium, High, and VIP categories?
- How many customer records are in the cleaned dataset?

The charts in `dashboards/` are static analytical visuals generated from the processed synthetic data. They can also be recreated in Power BI by importing `data/cleaned/dataset_final.csv`.

## Automation
On Windows, use Task Scheduler to run `run_pipeline.bat` on a schedule. Set the program/script to the full path of `run_pipeline.bat` and set the Start in directory to this repository folder. On macOS/Linux, schedule `python /path/to/customer_analytics_capstone/scripts/pipeline.py` with cron.

## Data model
See `diagrams/customer_analytics_erd.md`. The project uses a customer fact-style table with a derived country/age-group summary table for reporting.

## Reproducibility and limitations
- The synthetic data is for learning and demonstration only.
- Purchase amounts are illustrative and have no specified currency.
- The provided charts are static PNGs; an interactive Power BI report can be created by importing the final CSV.
- Run the pipeline again at any time to regenerate cleaned/enriched/final outputs and refresh the SQLite tables.

## GitHub submission
From this folder:
```bash
git init
git add .
git commit -m "Complete customer analytics capstone pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/customer-analytics-capstone.git
git push -u origin main
```
Replace the remote URL with your own GitHub repository URL. Submit the repository link through Canvas.
