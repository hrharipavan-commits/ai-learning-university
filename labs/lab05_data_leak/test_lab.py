import importlib, os
lab = importlib.import_module(os.environ.get("LAB", "exercise"))
def test_leaky_column_is_gone():
    assert "exit_interview_minutes" not in lab.FEATURES

def test_honest_columns_are_kept():
    assert set(lab.FEATURES) == {"tenure_years", "commute_km", "manager_changes"}

def test_score_is_believable_and_beats_the_baseline():
    r = lab.evaluate()
    assert r["baseline"] == 0.5
    assert 0.6 < r["model"] < 0.9

def test_leak_was_real():
    assert lab.evaluate(lab.ALL_COLUMNS)["model"] > 0.99
