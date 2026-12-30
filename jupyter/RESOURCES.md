# Jupyter Resources

All read on the 30th of December 2026.

## Knowledge

### Primary: from the projects themselves

- [What is Jupyter?](https://docs.jupyter.org/en/latest/what_is_jupyter.html) (Project Jupyter)
  Notebooks, kernels and interfaces, in plain words. **Start here.**
- [Jupyter's architecture](https://docs.jupyter.org/en/latest/projects/architecture/content-architecture.html) (Project Jupyter)
  Who talks to whom: browser, server, kernel, file. Use for: lesson 0001.
- [Using uv with Jupyter](https://docs.astral.sh/uv/guides/integration/jupyter/) (Astral)
  Running Jupyter in a project, kernels, VS Code, and installing packages from a notebook. Use for: lesson 0001, and any project that shouldn't list Jupyter as a dependency.
- [The notebook file format](https://nbformat.readthedocs.io/en/5.3.0/format_description.html) (nbformat)
  What is inside an `.ipynb`. Use for: understanding a messy diff.
- [nbconvert: command line](https://nbconvert.readthedocs.io/en/latest/usage.html) and [its options](https://nbconvert.readthedocs.io/en/latest/config_options.html) (nbconvert)
  Run, clear or export a notebook without opening it.
- [JupyterLab: managing kernels](https://jupyterlab.readthedocs.io/en/stable/user/running.html) and [notebooks](https://jupyterlab.readthedocs.io/en/stable/user/notebook.html) (JupyterLab)
  Use for: finding and stopping kernels you left running.
- [autoreload](https://ipython.readthedocs.io/en/9.9.0/config/extensions/autoreload.html) (IPython)
  Picks up edits to a module without a restart. Read its caveats.
- [Python's module cache](https://docs.python.org/3/reference/import.html#the-module-cache) (Python)
  Why importing twice doesn't load twice.

## Wisdom (Communities)

- [Jupyter Community Forum](https://discourse.jupyter.org/)
  Use for: questions the docs don't answer. Not reviewed here.

## Gaps

- Reviewing notebook diffs and testing notebooks have not been researched yet. They are the likely next lessons.
