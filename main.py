import asyncio
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

llm = ChatOpenAI(model="gpt-5.4-mini")

params = StdioServerParameters(
    command=sys.executable,
    args=[str(Path(__file__).resolve().parent / "servers" / "math_server.py")],
)


async def main():
    async with stdio_client(params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Sesión iniciada")
            tools = await load_mcp_tools(session)
            print([tool.name for tool in tools])

            agent = create_agent(model=llm, tools=tools)

            # print(tools)

            result = await agent.ainvoke(
                {"messages": [HumanMessage(content="What is 2 + 2?")]}
            )
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
