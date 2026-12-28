# The 99% model that is useless

**Where it fits:** School 5 and School 28

**Objective.** Find a column that leaks the answer, remove it, and report an honest score against a baseline.

**Concepts.** Train and test split, leakage, baseline, pipeline, ROC AUC

## Set up

From the folder above, once:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Steps

1. Run exercise.py. The score is far too good.
2. Look at what each column means. Which one is only known after a person leaves?
3. Fix FEATURES and put scaling inside the pipeline.
4. Run the tests.

## Test

```
cd lab05_data_leak
python -m pytest -q
```

Expected at the end: `4 passed`. Before you start, some tests fail. That is intended.

To check the reference answer: `LAB=solution python -m pytest -q` (Windows PowerShell: `$env:LAB="solution"; python -m pytest -q`).

## Debugging challenge

Scale the whole table before splitting. The change in score is small here. Why is it still wrong?

## Extension

Add cross-validation and report the mean and the spread over five seeds.

## Marking (100)

Tests pass 40 · you can explain each line 20 · debugging answer 15 · extension 15 · clear code 10
