# Teaching notes

- UK English. Plain, concrete language, second person.
- There was no learning code to wrap. An agent wrote everything in `exercises/` for the lesson, so it says "The code", not "The code you wrote". Learners change copies in `jupyter/tmp/`.
- The example project counts the Dojo's own lessons from each `course.json`. The numbers grow with the Dojo, so the lesson says so. A copy must stay inside the repository, because the module walks up to find it.
- The notebook is committed **without outputs**. After changing it, run `.venv/bin/jupyter nbconvert --clear-output --inplace lessons_per_course.ipynb`.
- JupyterLab is a dev dependency of the project here. uv's guide shows another way (`uv run --with jupyter jupyter lab`). The lesson uses the first because the notebook's Python is then plainly the project's `.venv`.
- `assets/first-run.png` is a real screenshot of the exercise. Take it again if the notebook or JupyterLab's look changes.
- Next lesson ideas: move code from a notebook into a tested module; readable notebook diffs in Git; pandas tables; notebooks in VS Code.

## What was run (30th of December 2026)

Linux x86-64, uv 0.11.32, Python 3.13.18, JupyterLab 4.7.0, ipykernel 7.4.0, nbconvert 7.18.0, matplotlib 3.11.2.

| Check | Result |
|---|---|
| `uv sync`, then JupyterLab opened in Chromium and driven by a script | Every cell ran. `sys.executable` was the copy's own `.venv` |
| The deleted-cell step | The rest of the notebook used three courses, with nothing on the page to say why. Restart Kernel and Run All Cells put it right |
| Editing `dojo_stats.py`, then running the cells again | Still the old order. The new order appeared after a restart |
| `nbconvert --execute --inplace` and `--clear-output --inplace` | 1,505 bytes before, about 227,000 after running, 2,768 after clearing (some metadata stays) |
| `nbconvert --to html --execute` | Worked. About 500 KB |

Also run: `%autoreload 2`, from a script. It picked up a module edit without a restart.

Not run: macOS, Windows, VS Code, `uv run --with jupyter jupyter lab`, registering a named kernel. Those come from the docs.
