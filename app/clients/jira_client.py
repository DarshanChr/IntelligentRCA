import asyncio
from fastmcp import Client


async def jira_client():
    async with Client("http://127.0.0.1:8001/mcp") as client:
        # Discover tools exposed by MCP server
        tools = await client.list_tools()

        print("Available tools:")

        for tool in tools:
            print(tool.name)

        # Call MCP tool
        result = await client.call_tool(
            "create_jira_ticket",
            {
                "summary": "create jira ticket"

            }
        )

        print("Result:", result)


if __name__ == "__main__":
    asyncio.run(jira_client())