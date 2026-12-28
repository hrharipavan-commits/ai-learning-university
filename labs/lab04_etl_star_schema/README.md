# From raw file to star schema with DuckDB

**Where it fits:** School 29

**Objective.** Load a messy CSV into fact and dimension tables, with tests, so that a rerun changes nothing.

**Concepts.** Staging, dimension, fact, surrogate key, idempotent load, reconciliation

## Set up

From the folder above, once:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Steps

1. Look at data/orders.csv. Find four problems by eye.
2. Complete load(). Every row must end up in fact_orders or rejects.
3. Run the tests.

## Test

```
cd lab04_etl_star_schema
python -m pytest -q
```

Expected at the end: `5 passed`. Before you start, some tests fail. That is intended.

To check the reference answer: `LAB=solution python -m pytest -q` (Windows PowerShell: `$env:LAB="solution"; python -m pytest -q`).

## Debugging challenge

Delete the ORDER BY loaded_at DESC part. Which order is now wrong?

## Extension

Export fact_orders to Parquet and compare size and query time with CSV on a million generated rows.

## Marking (100)

Tests pass 40 · you can explain each line 20 · debugging answer 15 · extension 15 · clear code 10
