import asyncio
import os

from dotenv import load_dotenv

load_dotenv()

# from langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama

llm = ChatOllama(model=os.getenv("OLLAMA_MODEL") or "")


async def main():
    print("hello langchain mcp!")


if __name__ == "__main__":
    asyncio.run(main())
