# MCP servers in Python: resources

All fetched and read on the 24th of December 2026. The MCP docs and the SDK README now describe **SDK v2** and protocol `2026-07-28`; the code in this folder is **SDK v1.6.0** (protocol `2024-11-05`). Each entry says which it covers.

## Knowledge

### Model Context Protocol (MCP)
- [MCP docs: Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture)
  Hosts, clients and servers ("one MCP client for each MCP server"), the data layer (JSON-RPC 2.0) and the two transports, stdio and Streamable HTTP. Use for: the vocabulary, and what "stdio" means.
- [MCP docs: Understanding MCP servers](https://modelcontextprotocol.io/docs/learn/server-concepts)
  Tools, resources (direct and templates) and prompts, and who controls each: model, application, user. Use for: deciding whether something should be a tool or a resource.
- [MCP docs: Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)
  The official Python quickstart: `uv init`, `uv add "mcp[cli]"`, "never write to stdout" for stdio servers, `mcp.run(transport="stdio")`, and the `claude_desktop_config.json` entry with `uv --directory`. Written for SDK v2. Use for: the primary source for lessons 0002 and 0003.
- [MCP docs: Connect to local MCP servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers)
  Where `claude_desktop_config.json` lives, the `mcpServers` shape, restarting Claude Desktop, and the log files. Use for: wiring a server into Claude Desktop.
- [MCP docs: Debugging](https://modelcontextprotocol.io/docs/tools/debugging)
  Log to stderr; the working directory of a server started from the config "may be undefined (like `/` on macOS)", so use absolute paths; `tail -n 20 -F ~/Library/Logs/Claude/mcp*.log`. Use for: a server that won't appear, or a tool that fails.
- [MCP docs: MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)
  The reference test client (`npx @modelcontextprotocol/inspector`, web, CLI and TUI). Needs Node.js. Use for: poking a server by hand.
- [MCP spec: Security Best Practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices)
  "Local MCP Server Compromise" (servers run with the client's privileges) and SSRF (server-side request forgery). Use for: the risks of `fetch_url` and `add_note`.

### The MCP Python SDK
- [modelcontextprotocol/python-sdk README](https://github.com/modelcontextprotocol/python-sdk)
  v2: `from mcp.server import MCPServer`, `uv run mcp dev server.py`, and the `cli` extra that adds `mcp dev`, `mcp run`, `mcp install`. Use for: what current code looks like.
- [python-sdk v1.x README](https://github.com/modelcontextprotocol/python-sdk/blob/v1.x/README.md)
  "This documents v1.x, the maintenance line." `from mcp.server.fastmcp import FastMCP`, the same `add` and `greeting://{name}` example as `server.py`. Use for: the API this folder's code was written against.
- [python-sdk migration guide: `FastMCP` renamed to `MCPServer`](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/migration.md#fastmcp-renamed-to-mcpserver)
  "Importing `mcp.server.fastmcp`, or anything below it, raises `ModuleNotFoundError`." Use for: why `uv.lock` matters here, and a future port to v2.

### uv
- [uv: Project structure and files](https://docs.astral.sh/uv/concepts/projects/layout/)
  `pyproject.toml`, the `.venv` project environment ("automatically excluded from git"), and `uv.lock` ("should be checked into version control", "should not be edited manually"). Use for: lesson 0001.
- [uv: Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/)
  "When `uv run` is used, the project is locked and synced before invoking the requested command"; `uv sync`, `--locked`, `--frozen`. Use for: what `uv run` does before your code starts.
- [uv: Running commands in projects](https://docs.astral.sh/uv/concepts/projects/run/)
  "Scripts that declare inline metadata are automatically executed in environments isolated from the project." Use for: why `uv run server.py` fails.
- [uv: Running scripts](https://docs.astral.sh/uv/guides/scripts/)
  Inline script metadata (the `# /// script` block, PEP 723); with it, "the project's dependencies will be ignored". Use for: script-level dependencies.
- [uv: Python versions](https://docs.astral.sh/uv/concepts/python-versions/)
  "The `.python-version` file can be used to create a default Python version request"; `uv python pin`. Use for: `.python-version`.
- [PEP 723: Inline script metadata](https://peps.python.org/pep-0723/)
  The standard behind the `# /// script` block. Use for: the exact format.

### Rich
- [Rich: Introduction](https://rich.readthedocs.io/en/stable/introduction.html)
  `from rich import print` "may be used as a drop-in replacement" for the built-in `print`. Use for: `main.py`.
- [Rich: Console markup](https://rich.readthedocs.io/en/stable/markup.html)
  `[bold red]…[/bold red]` style tags. Use for: the lesson 0001 exercise.

### HTTPX
- [HTTPX: Requests compatibility guide](https://www.python-httpx.org/compatibility/)
  "Unlike `requests`, HTTPX does **not follow redirects by default**." Use for: what `fetch_url` does with a 301.

### Security background
- [OWASP: SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
  Allow-lists and network controls for code that fetches URLs it is given. Use for: hardening `fetch_url`.

## Wisdom (Communities)

- [MCP GitHub Discussions](https://github.com/modelcontextprotocol/modelcontextprotocol/discussions) and [issues](https://github.com/modelcontextprotocol/modelcontextprotocol/issues)
  Listed as support channels on the debugging page. Use for: reproducible bugs and questions about the protocol.
- [MCP Contributor Discord](https://discord.gg/modelcontextprotocol)
  For people working on the protocol; the project says it "is not a support channel". Use for: following SDK development (`#python-sdk-dev`), not for help.
- [Astral Discord](https://discord.com/invite/astral-sh)
  The uv and Ruff makers' community. Use for: uv questions.

## Gaps

- No official v1-era page explains `mcp run` and `mcp dev` in detail; lessons rely on `mcp --help` from the installed 1.6.0 and on running them here.
- No high-trust guide yet on writing safe file-writing tools for a personal notes vault.
