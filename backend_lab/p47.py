import asyncio
from mcp import Client
from mcp.server import MCPServer

app = MCPServer("warehouse")
@app.tool()
def stock(sku: str) -> dict[str, int]:
    """Read a fixture stock level."""
    if sku != "A":
        raise ValueError("unavailable")
    return {"available":3}

async def main():
    async with Client(app) as client:
        tools = await client.list_tools()
        name = next(t.name for t in tools.tools if t.name=="stock")
        r = await client.call_tool(name, {"sku":"A"})
        if r.is_error:
            raise RuntimeError("lookup failed")
        print(name, r.structured_content["available"])

if __name__ == "__main__":
    asyncio.run(main())
