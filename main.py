import asyncio

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatOpenAI()

stdio_server = StdioServerParameters(
    command="python",
    args=["/Users/nico/LangChainCourse/langchain-course/servers/math_server.py"],
)


async def main():
    print("Hello World!")


if __name__ == "__main__":
    asyncio.run(main())
