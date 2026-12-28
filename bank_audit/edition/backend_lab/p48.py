import asyncio
from mcp import Client
from mcp.server import MCPServer

def make_server(tenant):
    app = MCPServer("tickets")
    records = {("north",7):"open"}
    @app.resource("policy://support/visibility")
    def policy() -> str:
        return "Current account only"
    @app.tool()
    def ticket(number: int) -> dict[str,str]:
        """Read a scoped ticket status."""
        return {"status":records.get((tenant,number),"unavailable")}
    return app

async def main():
    results = []
    for tenant in ["north","south"]:
        async with Client(make_server(tenant)) as client:
            result = await client.call_tool("ticket", {"number":7})
            if result.is_error:
                raise RuntimeError("read failed")
            results.append(result.structured_content["status"])
    print(*results)

if __name__ == "__main__":
    asyncio.run(main())
