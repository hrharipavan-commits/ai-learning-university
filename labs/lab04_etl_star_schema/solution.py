"""CSV to star schema in DuckDB. Safe to run again."""
from pathlib import Path

import duckdb

CSV = Path(__file__).parent / "data" / "orders.csv"


def load(db, csv=CSV):
    db.execute("BEGIN")
    try:
        db.execute("CREATE OR REPLACE TABLE staging AS SELECT * FROM read_csv(?, all_varchar = true, header = true)", [str(csv)])
        db.execute("""
            CREATE OR REPLACE TABLE typed AS
            SELECT TRY_CAST(order_id AS INTEGER) AS order_id,
                   nullif(trim(lower(city)), '') AS city,
                   TRY_CAST(replace(amount, ',', '') AS DECIMAL(12, 2)) AS amount,
                   TRY_CAST(ordered_on AS DATE) AS ordered_on,
                   TRY_CAST(loaded_at AS INTEGER) AS loaded_at
            FROM staging""")
        bad = "(order_id IS NULL OR city IS NULL OR amount IS NULL OR amount < 0 OR ordered_on IS NULL)"
        db.execute(f"CREATE OR REPLACE TABLE rejects AS SELECT * FROM typed WHERE {bad}")
        db.execute(f"""
            CREATE OR REPLACE TABLE latest AS
            SELECT * FROM typed WHERE NOT {bad}
            QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY loaded_at DESC) = 1""")
        db.execute("""
            CREATE OR REPLACE TABLE dim_city AS
            SELECT row_number() OVER (ORDER BY city) AS city_key, city
            FROM (SELECT DISTINCT city FROM latest)""")
        db.execute("""
            CREATE OR REPLACE TABLE fact_orders AS
            SELECT l.order_id, c.city_key, l.ordered_on, l.amount
            FROM latest l JOIN dim_city c USING (city)""")
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    count = lambda t: db.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
    loaded, rejected, raw = count("fact_orders"), count("rejects"), count("staging")
    return {"raw": raw, "loaded": loaded, "rejected": rejected, "duplicates": raw - loaded - rejected}


if __name__ == "__main__":
    db = duckdb.connect()
    print(load(db))
    print(db.execute("SELECT city, sum(amount) FROM fact_orders JOIN dim_city USING (city_key) GROUP BY city ORDER BY city").fetchall())
