"""Invented attrition data. One column gives away the answer."""
import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ALL_COLUMNS = ["tenure_years", "commute_km", "manager_changes", "exit_interview_minutes"]
FEATURES = list(ALL_COLUMNS)  # TODO: one of these is only known after the person has left


def make_data(n=1500, seed=7):
    rng = np.random.default_rng(seed)
    tenure = rng.gamma(2, 2, n)
    commute = rng.gamma(3, 5, n)
    changes = rng.poisson(1, n)
    score = -0.9 - 0.25 * tenure + 0.05 * commute + 0.5 * changes
    left = rng.random(n) < 1 / (1 + np.exp(-score))
    exit_minutes = np.where(left, rng.uniform(20, 60, n), 0)
    return np.column_stack([tenure, commute, changes, exit_minutes]), left.astype(int)


def evaluate(features=None):
    X, y = make_data()
    cols = [ALL_COLUMNS.index(c) for c in (features or FEATURES)]
    X_train, X_test, y_train, y_test = train_test_split(X[:, cols], y, test_size=0.3, random_state=0, stratify=y)
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
    base = DummyClassifier(strategy="prior").fit(X_train, y_train)
    auc = lambda m: float(roc_auc_score(y_test, m.predict_proba(X_test)[:, 1]))
    return {"model": round(auc(model), 3), "baseline": round(auc(base), 3), "columns": len(cols)}


if __name__ == "__main__":
    print("honest", evaluate())
    print("leaky ", evaluate(ALL_COLUMNS))
