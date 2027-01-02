# Routing Dojo: which agent, which model

One short lesson on two decisions that share a name: **agent routing** (who does the work) and **model routing** (how capable a model it needs). Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

This course didn't start from existing code: the files in [`exercises/`](exercises/) were written for the lesson. Every course in the repo is linked from the [Dojo board](../index.html).

---

## Prerequisites

Python 3.9 or later. No packages, API key or model.

---

## Quick start

```bash
cd routing
open lessons/0001-route-it-twice.html
mkdir -p tmp/0001
cp exercises/0001_* tmp/0001/
cd tmp/0001
python3 0001_route.py
```

The lesson works in a scratch copy under `routing/tmp/` (git-ignored), away from the originals.

---

## Curriculum

| Lesson | Topic | Code |
|---|---|---|
| [0001](lessons/0001-route-it-twice.html) | Route it twice: which agent, which model | [`0001_route.py`](exercises/0001_route.py), [`0001_requests.json`](exercises/0001_requests.json) |

Possible next lessons: a real small model as the router; a router tested on your own requests.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lesson cites |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run, known limits of the code |
| [`reference/`](reference/) | Printable [cheat sheet and glossary](reference/routing.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
