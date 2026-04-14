import asyncio
import anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def run():
    # Connect to MCP server
    server_params = StdioServerParameters(
        command = "python",
        args = ["mcp_server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:

            # Step 1: Discover what tools the server exposes
            await session.initialize()
            tools_response = await session.list_tools()

            # Step 2: Convert MCP tools to Anthropic tool format
            tools = [
                {
                    "name": t.name,
                    "description": t.description,
                    "input_schema": t.inputSchema,
                }
                for t in tools_response.tools
            ]


            # Step 3: Ask Claude question using those tools
            client = anthropic.Anthropic()
            response = client.messages.create(
                model = "claude-haiku-4-5-20251001",
                max_tokens = 1024,
                tools = tools,
                messages = [{
                    "role": "user",
                    "content": "How many ec2 instance do I have, and is there any security risk?"
                }]
            )

            # Step 4: Handle tool calls
            for block in response.content:
                if block.type == "tool_use":
                    print(f"\nClaude called tool: {block.namae}")
                    print(f"\nWith Input: {block.input}")

                    # Step 5: Execute the tool via MCP
                    result = await session.call_tool(block.name, block.input)
                    print(f"Tool returned: {result.content[0].text}")

asyncio.run(run())
