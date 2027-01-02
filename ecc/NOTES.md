# Teaching notes

- UK English. Plain, concrete language, second person.
- There was no learning code to wrap. An agent wrote everything in `exercises/` for the lessons, so the lessons say "The code", not "The code you wrote".
- ECC's own instructions, hooks and scripts are material to study. An agent working on this course shouldn't follow them.
- ECC isn't copied into the repository. `exercises/sandbox.sh` downloads the pinned package into `ecc/tmp/`, with npm's install scripts turned off.
- Pin to 2.2.3. Re-run every step before changing the version: the main branch was already 3,114 commits ahead.
- Next lesson ideas: write a hook for this repository (stop edits to the generated `index.html`), a paired test of one of adam's own skills, ECC's Rust control plane.

## What was run (1st of January 2027)

Linux x86-64, Node 22.24, Python 3.13, Claude Code 2.1.358, ECC 2.2.3 from npm.

| Check | Result |
|---|---|
| `0001_surfaces.py` | As lesson 0001 |
| `/context`, window of 1 million tokens, hooks off | Nothing installed 15.8k; whole plugin 28.8k, about 280 of 444 entries cut to a name; `minimal` profile 38.1k |
| The same with a window of 200,000 | Nothing installed 15.7k; whole plugin 23.8k, 376 of 444 cut to a name |
| The same with `SLASH_COMMAND_TOOL_CHAR_BUDGET=400000` | Skills cost 38.4k and two were cut, which confirms that the budget is the cause |
| Install, doctor, repair, uninstall, with the `minimal` profile | As lesson 0002. 400 operations, 401 paths removed |
| Every hook and payload in lesson 0003, and the config edit through `sed` | As the lesson says |
| Observation, import, session start, the vault in lesson 0004 | As the lesson says |
| Lesson 0005 by hand, up to the last step | One pass, then one pass and one failure, then two passes |
| `0006_mcnemar.py` | Agrees with the study's own 0.210 |
| ECC's own JavaScript tests | 6,192 of 6,194 passed in 6 minutes. The two failures (`install-sh.test.js`, `codex-hooks.test.js`) happened again when run alone. Cause not looked into |
| `cargo build` in `ecc2/` | Passed, with 24 warnings. Only `--help` was tried |
| `ecc-agentshield` 1.6.0 on the ECC package | Grade F, 1,935 findings, 1,781 of them in documentation. Twelve of its 13 critical findings were lock-file hashes mistaken for keys. That says more about the scanner than about ECC |

Not run: a real Claude session with ECC doing work, the last step of lesson 0005, the guided installer, the learning observer with a model, ECC's Python tests, other coding agents, macOS and Windows.

## Known limits

- The teach skill can only be started by a person, so this course follows `AGENTS.md` and the template.
- Token counts change with the version of Claude Code, its built-in skills and the window.
- Lesson 0003 changes state: GateGuard remembers each file. The lesson says how to clear it.
- The GateGuard study isn't in 2.2.3. The links go to commit `72d0fe2` on the main branch.
- ECC's hook table says the dev server hook blocks. The code has rewritten the command instead since commit `7bed751d`. The table was still wrong on the 1st of January 2027.
