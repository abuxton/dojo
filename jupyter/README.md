# Jupyter Dojo: notebooks in a project

One short lesson, so far, on [Jupyter](https://jupyter.org/) notebooks: what they are, and how to run one inside a Python project, using that project's packages and code. Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

This course didn't start from existing code: the small project in [`exercises/`](exercises/) was written for the lesson. Every course in the repo is linked from the [Dojo board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **uv** | [Install uv](https://docs.astral.sh/uv/getting-started/installation/). It fetches Python 3.13 if you don't have it |
| **A web browser** | JupyterLab runs on your machine and opens in it |

New to uv? Do [A uv project and its venv](../ai/lessons/0001-a-uv-project-and-its-venv.html) first.

---

## Quick start

```bash
cd jupyter
mkdir -p tmp
cp -r exercises/0001_notebook tmp/0001
cd tmp/0001
uv sync
uv run jupyter lab lessons_per_course.ipynb
```

Then follow [lesson 0001](lessons/0001-open-a-notebook-inside-a-project.html). Press <kbd>Ctrl</kbd>+<kbd>C</kbd> in the terminal to stop JupyterLab.

---

## Curriculum

| Lesson | Topic | Code |
|---|---|---|
| [0001](lessons/0001-open-a-notebook-inside-a-project.html) | Open a notebook inside a project: cells, the kernel, your own module, Git | [`0001_notebook`](exercises/0001_notebook/lessons_per_course.ipynb) |

Next up: moving code from a notebook into a tested module, then readable notebook diffs.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources, and a community |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run |
| [`reference/`](reference/) | A [cheat sheet and glossary](reference/jupyter-basics.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
