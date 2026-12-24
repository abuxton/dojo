# AI Dojo: MCP servers in Python 🥋

A short course built on the code in this folder: a [uv](https://docs.astral.sh/uv/) project, two [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) servers written with the Python SDK's `FastMCP`, and a Claude Desktop config that wires one of them in. The lessons explain what each part does, run it safely, and point out what's wrong with it. Why it exists: [MISSION.md](MISSION.md) (a draft, still to be confirmed).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/), with runnable helpers in [`exercises/`](exercises/). Every course in the repo is linked from the [Dojo board](../index.html).

> **Version note.** `uv.lock` pins the MCP Python SDK at **1.6.0**. The current SDK is v2, which renamed `FastMCP` to `MCPServer`, so these servers only work with the locked version. Don't run `uv lock --upgrade` here.

---

## Prerequisites

| Thing | Notes |
|---|---|
| **uv** | [Install uv](https://docs.astral.sh/uv/getting-started/installation/). It fetches Python 3.13 itself if you don't have it (`.python-version`). |
| **macOS** | The lessons use macOS paths for Claude Desktop. |
| **Claude Desktop** (optional) | Only for trying a server in a real host at the end of lesson 0003. |
| **Node.js** (optional) | Only for the MCP Inspector (`mcp dev`), which the lessons mention but don't need. |

---

## Quick start

Everything runs from this folder, in the project's own venv (`.venv/`, git-ignored, made by uv):

```bash
cd ai/
uv sync                                    # once: makes .venv from uv.lock
uv run main.py                             # Hello from ai!
uv run exercises/0002_list_tools.py        # start server.py over stdio and list its tools
uv run exercises/0003_note_in_tmp.py "hi"  # call add_note against ../tmp/, not a real vault
open lessons/0001-a-uv-project-and-its-venv.html
```

`uv run server.py` fails, because its inline metadata asks PyPI for a package called `os`; lesson 0001 explains why. The servers start with `.venv/bin/mcp run server.py`.

---

## Curriculum

| Lesson | Topic | Code it wraps | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-a-uv-project-and-its-venv.html) | A uv project and its venv | [`main.py`](main.py), [`pyproject.toml`](pyproject.toml), [`uv.lock`](uv.lock), [`.python-version`](.python-version) | `uv run main.py` |
| [0002](lessons/0002-tools-and-resources.html) | Tools and resources: what a client sees | [`server.py`](server.py), [`exercises/0002_list_tools.py`](exercises/0002_list_tools.py) | `uv run exercises/0002_list_tools.py` |
| [0003](lessons/0003-a-server-that-writes.html) | A server that writes, wired into a host | [`obsidian_agent.py`](obsidian_agent.py), [`claude_desktop_config_OAI.json`](claude_desktop_config_OAI.json), [`exercises/0003_note_in_tmp.py`](exercises/0003_note_in_tmp.py) | `uv run exercises/0003_note_in_tmp.py "hi"` |

Possible next lessons, once the mission is confirmed: logging to stderr and reading the host's logs; prompts (`@mcp.prompt()`); porting the servers to SDK v2.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [MCP servers in Python, with uv](reference/mcp-python.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and the known issues in the code |
| [`exercises/`](exercises/) | Helpers the lessons run; the original code is never changed |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [MCP: Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture)
- [MCP: Understanding MCP servers](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [MCP: Build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server)
- [MCP: Connect to local MCP servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers)
- [MCP: Debugging](https://modelcontextprotocol.io/docs/tools/debugging)
- [MCP Python SDK (v2)](https://github.com/modelcontextprotocol/python-sdk) and its [v1.x README](https://github.com/modelcontextprotocol/python-sdk/blob/v1.x/README.md)
- [uv: Projects](https://docs.astral.sh/uv/concepts/projects/layout/)
- [Rich](https://rich.readthedocs.io/en/stable/introduction.html)
