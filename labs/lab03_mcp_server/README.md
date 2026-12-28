# An MCP server and a client that uses it

**Where it fits:** School 15

**Objective.** Expose a small, safe tool over MCP and call it from a client that discovers it.

**Concepts.** Server, client, tool schema, discovery, safe parameters

## Set up

From the folder above, once:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Steps

1. Read the member table at the top.
2. Complete find_members so that it never returns emails and never returns more than 5 rows.
3. Run the tests. They start the server in memory and talk to it as a client.

## Test

```
cd lab03_mcp_server
python -m pytest -q
```

Expected at the end: `4 passed`. Before you start, some tests fail. That is intended.

To check the reference answer: `LAB=solution python -m pytest -q` (Windows PowerShell: `$env:LAB="solution"; python -m pytest -q`).

## Debugging challenge

Rename a parameter in the tool. What does the client see, and which test tells you?

## Extension

Add a tool that changes data. Where will you put the approval: server, client or both?

## Marking (100)

Tests pass 40 · you can explain each line 20 · debugging answer 15 · extension 15 · clear code 10
