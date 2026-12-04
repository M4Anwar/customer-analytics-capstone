"""
Customer Analytics Capstone Pipeline
Run from the repository root: python scripts/pipeline.py
"""
from pathlib import Path
import logging
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "dataset.csv"
CLEAN_DIR = ROOT / "data" / "cleaned"
LOG_DIR = ROOT / "logs"
DB_PATH = ROOT / "customer_analytics.db"

def setup_logging():
    LOG_DIR.mkdir(exist_ok=True)
    logging.basicConfig(
        filename=LOG_DIR / "pipeline.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        force=True
    )

def run_pipeline():
    setup_logging()
    logging.info("Pipeline started")
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Ingestion
    df = pd.read_csv(RAW)
    logging.info("Ingested %s raw rows", len(df))

    # 2. Cleaning and standardization
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df["purchaseamount"] = pd.to_numeric(df["purchaseamount"], errors="coerce")
    before = len(df)
    df = df.dropna(subset=["customerid", "name", "age", "purchaseamount", "country", "date"])
    df = df.drop_duplicates(subset=["customerid"])
    df["customerid"] = df["customerid"].astype(int)
    df["age"] = df["age"].astype(int)
    df["country"] = df["country"].astype(str).str.strip().str.title()
    df["name"] = df["name"].astype(str).str.strip()
    logging.info("Cleaning removed %s rows; %s rows remain", before-len(df), len(df))
    df.to_csv(CLEAN_DIR / "dataset_cleaned.csv", index=False)

    # 3. Enrichment
    df["age_group"] = pd.cut(
        df["age"], bins=[0, 18, 35, 50, 100],
        labels=["Teen", "Young Adult", "Adult", "Senior"], include_lowest=True
    ).astype(str)
    df["purchase_category"] = pd.cut(
        df["purchaseamount"], bins=[0, 100, 500, 1000, float("inf")],
        labels=["Low", "Medium", "High", "VIP"], include_lowest=True
    ).astype(str)
    df.to_csv(CLEAN_DIR / "dataset_enriched.csv", index=False)

    # 4. Validation
    checks = {
        "no_nulls": int(df.isna().sum().sum()) == 0,
        "unique_customer_ids": bool(df["customerid"].is_unique),
        "valid_age_range": bool(df["age"].between(18, 100).all()),
        "non_negative_purchases": bool((df["purchaseamount"] >= 0).all()),
        "valid_dates": bool(df["date"].notna().all())
    }
    for check, passed in checks.items():
        (logging.info if passed else logging.error)("CHECK %s: %s", check, "PASS" if passed else "FAIL")
    if not all(checks.values()):
        raise ValueError(f"Data validation failed: {checks}")

    # 5. Final loading to CSV and SQLite
    df.to_csv(CLEAN_DIR / "dataset_final.csv", index=False)
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("customers", conn, if_exists="replace", index=False)
        summary = df.groupby(["country", "age_group"], observed=False).agg(
            customer_count=("customerid", "count"),
            total_purchase=("purchaseamount", "sum"),
            average_purchase=("purchaseamount", "mean")
        ).reset_index()
        summary.to_sql("country_age_summary", conn, if_exists="replace", index=False)

    logging.info("Loaded %s final rows to CSV and SQLite", len(df))
    logging.info("Pipeline completed successfully")
    print(f"Pipeline completed. Final records: {len(df)}")
    print(f"SQLite database: {DB_PATH}")

if __name__ == "__main__":
    run_pipeline()
