import asyncio
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters

async def main():
    server = StdioServerParameters(
        command="python",   # 🔥 REQUIRED
        args=[
            "-u",
            r"C:\Users\saras\OneDrive\ドキュメント\Mcp server\mcp_test1.py"
        ]
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool("add", {"a": 5, "b": 3})
            print(result.structuredContent["result"])

asyncio.run(main())