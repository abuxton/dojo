# Blood Dojo: is it serious?

Four short lessons on [Blood](https://github.com/anomalyco/blood), the pre-alpha systems language from Anomaly, the company behind OpenCode. You learn enough of it to answer one question for yourself: gimmick, or a serious attempt at a new language? Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

**Short answer:** a serious engineering effort in loud packaging, and not ready to depend on. The full case, with a source for each claim, is in [Gimmick or serious?](reference/gimmick-or-serious.html).

This course didn't start from existing code: the programs in [`exercises/`](exercises/) were written for the lessons. Every course in the repo is linked from the [Dojo board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Blood 0.0.26** | The version used here. macOS 15+ on Apple Silicon, or Linux with glibc 2.27+ and Clang 16+. Windows is experimental. See [the README's table](https://github.com/anomalyco/blood#get-started) |
| **Python 3 and Rust** | Only for the timing script in lesson 0004 |

Blood changes with every release and promises no backward compatibility before 1.0, so install the exact version.

---

## Quick start

```bash
curl -fsSLO https://raw.githubusercontent.com/anomalyco/blood/v0.0.26/tools/install/install.sh
less install.sh                      # read it before you run it
sh install.sh --version 0.0.26
rm install.sh
export PATH="$HOME/.blood/bin:$PATH"

cd blood
open lessons/0001-read-what-a-function-can-touch.html
```

It installs to `~/.blood` (about 260 MB). To remove it, delete `~/.blood` and `~/.cache/blood`.

Each lesson works in a scratch copy under `blood/tmp/` (git-ignored).

---

## Curriculum

| Lesson | Topic | Code |
|---|---|---|
| [0001](lessons/0001-read-what-a-function-can-touch.html) | Read what a function can touch: `needs` and `fails` | [`0001_tally`](exercises/0001_tally/main.blood) |
| [0002](lessons/0002-swap-the-world-shrink-the-bug.html) | Swap the world, then shrink the bug: `provide` and property tests | [`0002_services`](exercises/0002_services/main.blood) |
| [0003](lessons/0003-borrow-without-lifetimes.html) | Borrow without writing lifetimes: ownership | [`0003_ownership`](exercises/0003_ownership/main.blood) |
| [0004](lessons/0004-measure-the-hype.html) | Measure the hype: timings and a verdict | [`measure.py`](exercises/0004_measure/measure.py) |

Next up: structured concurrency (`race`, `scope`), then a WebAssembly module.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Every source, how far to trust it, and communities |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run, known limits |
| [`reference/`](reference/) | [Gimmick or serious?](reference/gimmick-or-serious.html) and a [cheat sheet](reference/blood-basics.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
