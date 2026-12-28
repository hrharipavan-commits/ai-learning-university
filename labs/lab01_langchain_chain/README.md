# A real LangChain chain, without a key

**Where it fits:** School 30, after the lesson "Chains from scratch, then in LangChain"

**Objective.** Build prompt | model | parser with LangChain itself, with structured output that is checked.

**Concepts.** Runnable, prompt template, output parser, validation, batch

## Set up

From the folder above, once:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Steps

1. Open exercise.py and read the two TODO parts.
2. Build the chain with the | sign.
3. Write validate() so that bad data raises ValueError.
4. Run the tests.

## Test

```
cd lab01_langchain_chain
python -m pytest -q
```

Expected at the end: `6 passed`. Before you start, some tests fail. That is intended.

To check the reference answer: `LAB=solution python -m pytest -q` (Windows PowerShell: `$env:LAB="solution"; python -m pytest -q`).

## Debugging challenge

Change the scripted reply to have a missing bracket. Which step fails, and what does the error name?

## Extension

Replace the scripted model with a real one through its LangChain package. Keep the same tests for shape, and add ten golden cases for quality.

## Marking (100)

Tests pass 40 · you can explain each line 20 · debugging answer 15 · extension 15 · clear code 10
