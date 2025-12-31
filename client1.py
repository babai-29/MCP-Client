import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage
import json

load_dotenv()


SERVERS = { 
    "math": {
        "transport": "stdio",
        "command": "/Library/Frameworks/Python.framework/Versions/3.12/bin/uv",
        "args": [
            "run",
            "fastmcp",
            "run",
            "/Users/babaighosh/Desktop/MCP_VSCODE/MCP-MATH-SERVER/main.py"
       ]
    }
}

async def main():
    
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print("Available tools:", named_tools.keys())

    llm = ChatGroq(model="openai/gpt-oss-120b")
    llm_with_tools = llm.bind_tools(tools)

    prompt = "What is the product of 12 and 6 using the math tool?"
    response = await llm_with_tools.ainvoke(prompt)

    print("Response: ", response.tool_calls)


if __name__ == '__main__':
    asyncio.run(main())