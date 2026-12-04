-- Customer analytics database schema
CREATE TABLE IF NOT EXISTS customers (
    customerid INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL CHECK (age BETWEEN 18 AND 100),
    purchaseamount REAL NOT NULL CHECK (purchaseamount >= 0),
    country TEXT NOT NULL,
    date TEXT NOT NULL,
    age_group TEXT,
    purchase_category TEXT
);

CREATE TABLE IF NOT EXISTS country_age_summary (
    country TEXT,
    age_group TEXT,
    customer_count INTEGER,
    total_purchase REAL,
    average_purchase REAL
);
