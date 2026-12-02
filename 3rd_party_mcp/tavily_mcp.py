import asyncio
import os
import json

from dotenv import load_dotenv

from langchain.mcp import MCPAdapter

load_dotenv()

async def main():
    
    config = {
        "mcpServers": {
            "tavily": {
                "type": "http",
                "url": "https://mcp.tavily.com/mcp/?tavilyApiKey={}".format(os.getenv("TAVILY_API_KEY")),
            },
           
        }
    }
    
    async with MCPAdapter(config) as adapter:
        
        tools = await adapter.list_tools()
        
        print(f"Numbers of Tools ==> { len(tools)} \n\n")
        
        # print("Available tools:")
        # for tool in tools:
        #     print(f"Tool Name ==> {tool.name} \n\n Tool Description ==> {tool.description} \n")

        tool_search = [tool for tool in tools if tool.name == "tavily_search"][0]
        res = await tool_search.ainvoke({"query":"What is the capital of France?"})
        raw = res  # the outer list

        inner_json = raw[0]["text"]
        data = json.loads(inner_json)
        
        print(data["query"])

if __name__ == "__main__":
    asyncio.run(main())