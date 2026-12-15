from typing import List

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather data for given location"""
    return "It's Always Sunny in Philadelphia"


if __name__ == "__main__":
    mcp.run(transport="sse")
