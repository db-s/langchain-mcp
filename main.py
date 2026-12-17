import asyncio
import os
import xxsubtype

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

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
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Session initialized")
            # tools = await session.list_tools()
            tools = await load_mcp_tools(session)

            agent = create_agent(llm, tools)
            result = await agent.ainvoke({"messages": [HumanMessage("what is 2 + 2 * 12 and (2 + 2) * 12?")]})
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
