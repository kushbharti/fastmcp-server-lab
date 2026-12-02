import asyncio

from langchain.mcp import MCPAdapter

async def main():

    config = {
        "mcpServers": {
            "duckduckgo": {
                "command": "uvx",
                "args": ["duckduckgo-mcp-server"],
            }
        }
    }

    async with MCPAdapter(config) as adapter:
        
        tools = await adapter.list_tools()
        print(tools)
        
        print("\n\n Available Tools:\n\n")

        print(f"\nTotal tools discovered: {len(tools)}")

        for tool in tools:
            print(f"Available Tool ==> Tool Name:- {tool.name}:\n\n Tool Description: {tool.description} \n\n")
        
        fetch_tool = tools[0]
        res = await fetch_tool.ainvoke({"query":"What is the capital of France?"})
        print(f"\n\nTool Response: {res}")

if __name__ == "__main__":
    asyncio.run(main())