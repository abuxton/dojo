"""Lesson 0003: call obsidian_agent's add_note tool safely.

obsidian_agent.py writes to a hard-coded vault path. This script imports it,
points OBSIDIAN_PATH at the repo's git-ignored tmp/ folder instead, and calls
the tool in-process, so no real vault is touched. The original file is not
changed.

Run from the ai/ folder:
    uv run exercises/0003_note_in_tmp.py "my first note"
"""

import asyncio
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AI = os.path.dirname(HERE)
SCRATCH = os.path.join(os.path.dirname(AI), "tmp", "ai-0003")
VAULT = os.path.join(SCRATCH, "vault")
WORKDIR = os.path.join(SCRATCH, "workdir")

sys.path.insert(0, AI)
import obsidian_agent  # noqa: E402  (needs the path above)


async def main(message: str) -> None:
    os.makedirs(VAULT, exist_ok=True)
    os.makedirs(WORKDIR, exist_ok=True)
    obsidian_agent.OBSIDIAN_PATH = VAULT  # redirect: never the real vault
    os.chdir(WORKDIR)  # stands in for "wherever the host started the server"

    result = await obsidian_agent.mcp.call_tool("add_note", {"message": message})
    print("tool returned:", result[0].text)

    for label, folder in (("vault", VAULT), ("working folder", WORKDIR)):
        print(f"\n--- {label}: {folder}")
        for name in sorted(os.listdir(folder)):
            with open(os.path.join(folder, name)) as f:
                print(f"{name}:\n{f.read()}", end="")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "hello from the dojo"))
