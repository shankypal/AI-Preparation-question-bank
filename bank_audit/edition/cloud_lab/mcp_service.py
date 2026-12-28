import asyncio
import sys
from mcp import Client
from mcp.server import MCPServer

server = MCPServer("cloud-lab")

@server.tool()
def health_target(service: str) -> str:
    """Return the documented readiness endpoint for a demo service."""
    return {"api":"/ready", "model":"/health"}.get(service, "unknown")

async def check():
    async with Client(server) as client:
        result = await client.call_tool("health_target", {"service":"api"})
        assert not result.is_error and "/ready" in result.content[0].text
        print("MCP tool passed")

if __name__ == "__main__":
    if "--check" in sys.argv:
        asyncio.run(check())
    else:
        server.run()
