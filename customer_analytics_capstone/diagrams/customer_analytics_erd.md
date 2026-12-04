# Customer Analytics ERD

```mermaid
erDiagram
    CUSTOMERS {
        int customerid PK
        string name
        int age
        decimal purchaseamount
        string country
        date date
        string age_group
        string purchase_category
    }
    COUNTRY_AGE_SUMMARY {
        string country
        string age_group
        int customer_count
        decimal total_purchase
        decimal average_purchase
    }
    CUSTOMERS ||--o{ COUNTRY_AGE_SUMMARY : aggregates_into
```

`COUNTRY_AGE_SUMMARY` is a derived aggregate for reporting, not a transactional child table. It is regenerated from `CUSTOMERS` each time the pipeline runs.
