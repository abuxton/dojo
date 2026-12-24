"""Lesson 0002: talk to an MCP server the way a host does.

Starts a server as a child process over stdio (the same way Claude Desktop
does), then lists its tools and resource templates, calls `add` and reads
`greeting://Dojo`.

Run from the ai/ folder:
    uv run exercises/0002_list_tools.py              # talks to server.py
    uv run exercises/0002_list_tools.py ../tmp/server_copy.py
"""

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main(server_file: str) -> None:
    # `mcp run FILE` imports FILE, finds the server object and serves it on stdio.
    params = StdioServerParameters(command=".venv/bin/mcp", args=["run", server_file])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            print(f"connected to {init.serverInfo.name!r}, protocol {init.protocolVersion}")

            for tool in (await session.list_tools()).tools:
                print(f"\ntool {tool.name}: {tool.description}")
                print(json.dumps(tool.inputSchema, indent=2))

            for tpl in (await session.list_resource_templates()).resourceTemplates:
                print(f"\nresource template {tpl.uriTemplate}")

            result = await session.call_tool("add", {"a": 40, "b": 2})
            print("\nadd(40, 2) ->", result.content[0].text)

            res = await session.read_resource("greeting://Dojo")
            print("greeting://Dojo ->", res.contents[0].text)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "server.py"))
