# AI Learning University: lab pack, Volume 1

Five labs that use the real libraries. No API key is needed, and nothing costs money: where a language model would be called, a scripted one stands in, so that the tests are exact.

| Lab | Topic | Do it after |
|---|---|---|
| lab05_data_leak | A 99% model that is useless | How a machine learns |
| lab04_etl_star_schema | Raw file to star schema, DuckDB | The second boss |
| lab01_langchain_chain | LangChain chain with checked output | Chains from scratch |
| lab02_langgraph_approval | Graph that waits for a person | An agent loop from scratch |
| lab03_mcp_server | MCP server and client | The third boss |

## Set up once

Python 3.11 or newer (the labs were run on 3.13).

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The versions in `requirements.txt` are the ones the tests were run with on 29 December 2026: all 23 tests pass with `solution.py`, and each `exercise.py` fails at first, as intended.

## In every lab

1. Read its README.
2. Edit `exercise.py`.
3. Run `python -m pytest -q` inside the lab folder.
4. Open `solution.py` only after your tests pass, or after 45 honest minutes.

## Common errors

- `ModuleNotFoundError`: the virtual environment is not active.
- `No module named 'mcp.server.fastmcp'`: you are reading an old tutorial. From version 2 of the MCP package the class is `MCPServer`.
- Tests still fail after your fix: check that you saved `exercise.py`, and that `LAB` is not still set to `solution`.
