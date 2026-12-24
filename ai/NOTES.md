# Teaching notes

- UK English. Plain, concrete language, second person.
- The learning code (`main.py`, `server.py`, `obsidian_agent.py`, `pyproject.toml`, `uv.lock`, `.python-version`, `claude_desktop_config_OAI.json`) is the record of what was learned: never change it. Lessons quote it; new code goes in `exercises/`, named after the lesson.
- Tooling: uv manages the venv at `ai/.venv/` (git-ignored by `ai/.gitignore`, line `.venv`). Commands in lessons run from `ai/` with `uv run …`, or `.venv/bin/<tool>`. Never `pip install` globally.
- Scratch copies and anything the exercises write go in the repo's `tmp/` (git-ignored), never in a real Obsidian vault.
- Always say which SDK version a fact belongs to. The code is v1.6.0 (`mcp.server.fastmcp.FastMCP`); current docs are v2 (`mcp.server.MCPServer`).
- `claude_desktop_config_OAI.json` and `obsidian_agent.py` contain personal absolute paths (a username and a Dropbox folder). Lessons show them as placeholders (`/ABSOLUTE/PATH/…`), never verbatim.

## What was run (24th of December 2026, uv 0.14.0, macOS)

| Command (from `ai/`) | Result |
|---|---|
| `uv sync` | Created `.venv` with CPython 3.13.18 and installed the locked packages (`mcp` 1.6.0, `rich` 14.0.0, `httpx` 0.28.1). `uv.lock` unchanged. |
| `uv run main.py` | Printed `Hello from ai!` |
| `uv run python -c "import server"` / `"import obsidian_agent"` | Both import; server names `Demo` and `OAI`. |
| `uv run server.py` | **Fails**: `Because os was not found in the package registry and you require os, …unsatisfiable.` (see known issues). |
| `.venv/bin/python server.py` | Exits at once, status 0, serving nothing (no `mcp.run()` call). |
| `uv run exercises/0002_list_tools.py` | Starts `server.py` with `.venv/bin/mcp run server.py` over stdio; lists `add` and `fetch_url` with their input schemas and the `greeting://{name}` template; `add(40, 2) -> 42`; `greeting://Dojo -> Hello, Dojo!`. Protocol `2024-11-05`. |
| A client launching `uv --directory <abs path to ai> run mcp run server.py`, then the same with `obsidian_agent.py` | Both connect: `Demo` lists `add`, `fetch_url`; `OAI` lists `add_note`. This is the command shape in lesson 0003's corrected config. |
| `uv run exercises/0003_note_in_tmp.py "first"` | Note written to `tmp/ai-0003/vault/oai.md`, but the `# OAI` heading went to `tmp/ai-0003/workdir/oai.md` (the bug below). |
| `.venv/bin/mcp version` | `MCP version 1.6.0` |
| `uv run --no-project --with "mcp[cli]" python -c "import mcp.server.fastmcp"` (from `tmp/`, outside any project) | Installed `mcp` 2.4.1 into uv's cache and raised `ModuleNotFoundError: No module named 'mcp.server.fastmcp'. This is mcp 2.x, where FastMCP was renamed to MCPServer…`. This is what the desktop config's `--with mcp[cli]` gets when it isn't run inside `ai/`. |

Not run: `fetch_url` (no outbound calls made from the server), `mcp dev` (needs the Inspector via `npx`; Node v26.15.1 is installed, but it opens a browser and downloads a package), `mcp install` (it edits the real Claude Desktop config), Claude Desktop itself.

## Known issues in the code

Left as they are, on purpose. Each is pointed out in a lesson.

1. **`"os"` in the inline script metadata** of `server.py` and `obsidian_agent.py`. `os` is in the standard library, not on PyPI (`pypi.org/pypi/os/json` returns 404), so `uv run server.py` can't resolve the script's dependencies. Because the block is there, uv also ignores the project's own dependencies for that script. (Lesson 0001.)
2. **No `if __name__ == "__main__": mcp.run()`** in either server, so `python server.py` exits doing nothing. They only start through `mcp run` or `mcp dev`. (Lesson 0002.)
3. **`fetch_url` fetches any URL a model passes it**, including `http://localhost…` or link-local addresses, raises a bare `Exception`, and treats every non-200 status as failure, redirects included, since HTTPX "does **not follow redirects by default**" ([HTTPX compatibility](https://www.python-httpx.org/compatibility/)). A tool like this needs an allow-list. (Lesson 0002.)
4. **`ensure_file()` checks one path and writes another**: it tests `OBSIDIAN_PATH + "/" + OBSIDIAN_FILE` but creates `oai.md` in the current working directory. So the vault file never gets its `# OAI` heading, and a stray `oai.md` appears wherever the host started the server; if that's `/` (the debugging docs say it may be), the create fails. (Lesson 0003.)
5. **Hard-coded personal vault path** in `obsidian_agent.py`; an environment variable (the config's `env` key) would make it portable. (Lesson 0003.)
6. **`claude_desktop_config_OAI.json`**: the entry is named `Demo` but launches `obsidian_agent.py` (whose server is `OAI`); the path points at a `src/github/dojo` folder, not this clone's location; it has no `--directory`, and the host's working directory may be `/`, so uv finds no `pyproject.toml` or `uv.lock` and `--with mcp[cli]` fetches the newest `mcp`. Today that's 2.4.1, which has no `mcp.server.fastmcp` (checked, see the table above). Not tested in Claude Desktop itself. (Lesson 0003.)
7. **SDK drift**: the code is v1 (`from mcp.server.fastmcp import FastMCP`). SDK v2 renamed it to `MCPServer`, and importing `mcp.server.fastmcp` raises `ModuleNotFoundError`. `uv.lock` pins 1.6.0, which is what keeps the code working; `uv lock --upgrade` would break it.
8. Small things: `main.py` imports `rich` twice (`import rich` is unused); `requests` is a dependency nothing imports; `pyproject.toml` still has the template description; `obsidian_agent.py` mixes tabs and spaces (each function is consistent, so Python accepts it) and has a stray `"` in a docstring; both servers' comments say `# server.py`.
