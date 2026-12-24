# Prior knowledge: a uv project and two MCP servers already written

The code in `ai/` (one commit, "ai dojo", 27th of November 2025) shows a working uv project (`pyproject.toml`, `uv.lock` pinning `mcp` 1.6.0, `.python-version` 3.13), a `rich` hello world, a FastMCP server with two tools and a resource template (`server.py`), a second server whose tool appends to an Obsidian note (`obsidian_agent.py`), and a Claude Desktop config entry. So the shape of an MCP server is familiar; the lessons start from that code and explain it, rather than building from nothing.

**Evidence:** the files themselves. They follow the MCP Python SDK quickstart closely, and some details point to copying rather than understanding: `"os"` listed as a script dependency, a config entry named `Demo` that launches `obsidian_agent.py`, and a path in `ensure_file()` that doesn't match the one it checks (see `NOTES.md`). Depth is checked by the lesson quizzes, not assumed.

**Implications:** the gaps are the "why" underneath: what uv's lockfile and venv do, how a host discovers tools (`tools/list`, input schemas from type hints and docstrings), what stdio transport means for `print()`, and how the desktop config launches a server. The code is pinned to SDK v1, while current docs teach v2 (`MCPServer`), so every lesson has to say which version it means.
