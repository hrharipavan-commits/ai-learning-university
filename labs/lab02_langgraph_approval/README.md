# A LangGraph that waits for a person

**Where it fits:** School 30 and School 10

**Objective.** Build a graph that drafts a message, pauses for approval, and resumes exactly where it stopped.

**Concepts.** State, node, edge, checkpoint, interrupt, resume, thread

## Set up

From the folder above, once:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Steps

1. Read the State class. It is the shared notebook of the graph.
2. Write the approve node with interrupt().
3. Add the conditional edge.
4. Run the tests.

## Test

```
cd lab02_langgraph_approval
python -m pytest -q
```

Expected at the end: `4 passed`. Before you start, some tests fail. That is intended.

To check the reference answer: `LAB=solution python -m pytest -q` (Windows PowerShell: `$env:LAB="solution"; python -m pytest -q`).

## Debugging challenge

Remove the checkpointer. What breaks, and why is a pause impossible without it?

## Extension

Add a third choice, "edit", that lets the person change the text before it is sent.

## Marking (100)

Tests pass 40 · you can explain each line 20 · debugging answer 15 · extension 15 · clear code 10
