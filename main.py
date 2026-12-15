import asyncio
import os

from dotenv import load_dotenv

load_dotenv()

from pathlib import Path

from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_ollama import ChatOllama
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

llm = ChatOllama(model=os.getenv("OLLAMA_MODEL") or "")
stdio_server_params = StdioServerParameters(
    command="python",
    args=[str(Path("./servers/math_server.py").resolve())],
)


async def main():
    print("Hello from langchain-mcp!")


if __name__ == "__main__":
    asyncio.run(main())
