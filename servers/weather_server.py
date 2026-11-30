from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """Return a simulated weather forecast for the given location."""
    return f"It's always sunny in {location} this week."


if __name__ == "__main__":
    mcp.run(transport="sse")
