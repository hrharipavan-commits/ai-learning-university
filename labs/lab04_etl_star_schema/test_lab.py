import importlib, os
lab = importlib.import_module(os.environ.get("LAB", "exercise"))
import duckdb

def loaded():
    db = duckdb.connect()
    return db, lab.load(db)

def test_report_adds_up():
    _, r = loaded()
    assert r == {"raw": 8, "loaded": 3, "rejected": 4, "duplicates": 1}

def test_newest_version_wins():
    db, _ = loaded()
    assert float(db.execute("SELECT amount FROM fact_orders WHERE order_id = 1").fetchone()[0]) == 550

def test_each_city_once():
    db, _ = loaded()
    assert [r[0] for r in db.execute("SELECT city FROM dim_city ORDER BY city").fetchall()] == ["guntur", "hyderabad", "vizag"]

def test_total():
    db, _ = loaded()
    assert float(db.execute("SELECT sum(amount) FROM fact_orders").fetchone()[0]) == 1825.5

def test_running_twice_changes_nothing():
    db, first = loaded()
    before = db.execute("SELECT * FROM fact_orders ORDER BY order_id").fetchall()
    assert lab.load(db) == first
    assert db.execute("SELECT * FROM fact_orders ORDER BY order_id").fetchall() == before
