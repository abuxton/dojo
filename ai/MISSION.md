# Mission: Model Context Protocol servers in Python

> **Draft, to confirm.** An agent inferred this mission from the code in this folder (`server.py`, `obsidian_agent.py` and a Claude Desktop config). It hasn't been agreed yet. Change it, then set `"mission_status": "confirmed"` in `course.json`.

## Why
Give an AI assistant (Claude Desktop, Claude Code or any other MCP host) my own tools: small Python servers that let it do real jobs on my machine, such as adding a note to my Obsidian vault, without copying and pasting.

## Success looks like
- I can set up a Python project with `uv`, say what `pyproject.toml`, `uv.lock`, `.python-version` and `.venv/` are each for, and run code in it.
- I can write an MCP server with tools and resources, and check what a client sees (names, descriptions, input schemas) before wiring it into a host.
- I can connect a server to Claude Desktop with `claude_desktop_config.json`, and debug it from the logs when it doesn't appear.
- I can spot the risks in my own tools (what a tool that writes files or fetches URLs lets a model do) and keep them in check.

## Constraints
- Python with `uv`; the code here is pinned to MCP Python SDK 1.6.0 by `uv.lock`.
- macOS, with Claude Desktop as the host.
- Short sessions: one lesson, one win.

## Out of scope
- Building MCP clients or hosts beyond a small test script.
- Remote servers over Streamable HTTP, and OAuth.
- Porting the code to SDK v2 (a possible later lesson, once the mission is confirmed).
