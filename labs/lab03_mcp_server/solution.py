"""MCP server and client. Written for the Python SDK version 2 (class MCPServer)."""
import asyncio
import json

from mcp import Client
from mcp.server import MCPServer

MEMBERS = [
    {"name": n, "city": c, "email": f"{n.lower()}@example.com"}
    for n, c in [("Asha", "Vizag"), ("Ravi", "Hyderabad"), ("Meena", "Vizag"), ("John", "Vizag"),
                 ("Sana", "Vizag"), ("Omar", "Vizag"), ("Latha", "Vizag")]
]

server = MCPServer("community")


@server.tool()
def find_members(city: str) -> str:
    """Find members in one city. Returns at most 5 names, never contact details."""
    wanted = city.strip().lower()
    if not wanted:
        raise ValueError("city must not be empty")
    names = [m["name"] for m in MEMBERS if m["city"].lower() == wanted]
    return json.dumps({"total": len(names), "names": names[:5]})


async def ask(city):
    async with Client(server) as client:
        tools = await client.list_tools()
        reply = await client.call_tool("find_members", {"city": city})
        return {
            "tools": [t.name for t in tools.tools],
            "error": bool(reply.is_error),
            "text": reply.content[0].text,
        }


if __name__ == "__main__":
    print(asyncio.run(ask("vizag")))
