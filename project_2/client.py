import asyncio
import sys
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters


server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"]
)


async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            # Initialize MCP handshake
            await session.initialize()

            # List tools
            tools = await session.list_tools()
            print("\nAvailable Tools:", file=sys.stderr)
            print(tools, file=sys.stderr)

            # List resources
            resources = await session.list_resources()
            print("\nAvailable Resources:", file=sys.stderr)
            print(resources, file=sys.stderr)

            # List prompts
            prompts = await session.list_prompts()
            print("\nAvailable Prompts:", file=sys.stderr)
            print(prompts, file=sys.stderr)

            # Call tool
            result = await session.call_tool(
                "add",
                {
                    "a": 10,
                    "b": 20
                }
            )

            print("\nTool Result:", file=sys.stderr)
            print(result, file=sys.stderr)


if __name__ == "__main__":
    asyncio.run(main())