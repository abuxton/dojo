# ECC Dojo: an agent toolkit, taken apart

Six short lessons on [ECC](https://github.com/affaan-m/ECC) (formerly `everything-claude-code`), one of the biggest collections of skills, agents, rules and hooks for Claude Code. You weigh it, install it somewhere safe, test its hooks by hand, see what it remembers, borrow the good parts and judge the evidence. Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

**Short answer:** serious engineering around a catalogue that's too big to load. Borrow from it, don't install all of it. The full case is in [The claims and the code](reference/ecc-claims-and-code.html).

This course didn't start from existing code: the programs in [`exercises/`](exercises/) were written for the lessons. ECC itself isn't copied into this repository. Every course in the repo is linked from the [Dojo board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Node.js 22 and npm** | ECC is a Node package. The version used here is 2.2.3 |
| **Python 3** | For the counting and statistics scripts, and ECC's instinct tool. Nothing to install |
| **Claude Code** | For `/context` in lesson 0001, which doesn't call a model, and the last step of lesson 0005, which does |
| **git and tmux** | `tmux` only matters for one step in lesson 0003 |

---

## Quick start

```bash
cd ecc
less exercises/sandbox.sh            # read it before you run it
exercises/sandbox.sh ecc --help      # downloads ECC 2.2.3 into ecc/tmp/, about 60 MB
open lessons/0001-map-it-and-weigh-it.html
```

`sandbox.sh` gives ECC a pretend home folder, so your real `~/.claude` isn't touched. It guards against accidents and isn't a security boundary. To remove everything, delete `ecc/tmp/`, which is git-ignored.

---

## Curriculum

| Lesson | Topic | Code |
|---|---|---|
| [0001](lessons/0001-map-it-and-weigh-it.html) | Map it and weigh it: five kinds of part, and their cost | [`0001_surfaces.py`](exercises/0001_surfaces.py) |
| [0002](lessons/0002-install-it-where-it-cant-hurt.html) | Install it where it can't hurt: preview, repair, remove | [`sandbox.sh`](exercises/sandbox.sh) |
| [0003](lessons/0003-fire-a-hook-by-hand.html) | Fire a hook by hand: blocks, pauses and rewrites | [`0003_fire.sh`](exercises/0003_fire.sh) |
| [0004](lessons/0004-what-it-remembers.html) | What it remembers about you: observations and instincts | [`learned.yaml`](exercises/0004_instincts/learned.yaml) |
| [0005](lessons/0005-borrow-one-workflow.html) | Borrow one workflow: a skill, an agent, RED to GREEN | [`0005_slug`](exercises/0005_slug/slug.js) |
| [0006](lessons/0006-does-it-work.html) | Does it work? A paired experiment and your verdict | [`0006_mcnemar.py`](exercises/0006_mcnemar.py) |

Next up: write a hook of your own for this repository, then test one of your own skills with and without it.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Every source, and how far to trust it |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run, known limits |
| [`reference/`](reference/) | [The claims and the code](reference/ecc-claims-and-code.html) and a [cheat sheet](reference/ecc-cheat-sheet.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
