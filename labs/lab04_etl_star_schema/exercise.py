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
        bad = "(order_id IS NULL)"  # TODO 2: also reject a missing city, amount or date, and negative amounts
        db.execute(f"CREATE OR REPLACE TABLE rejects AS SELECT * FROM typed WHERE {bad}")
        db.execute(f"""
            CREATE OR REPLACE TABLE latest AS
            SELECT * FROM typed WHERE NOT {bad}
            """)  # TODO 1: keep only the newest row for each order_id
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
