# Teaching notes

- UK English. Plain, concrete language, second person.
- There was no learning code to wrap. An agent wrote everything in `exercises/` for the lessons, so the lessons say "The code", not "The code you wrote". Learners change copies in `blood/tmp/`.
- The first three programs share one theme: a log file. The fourth is a timing script in Python, so that the same edit can be timed in Blood and Rust.
- adam asked for sources to review. Each lesson and the verdict page ends with, or cites, direct links.
- `exercises/0002_services` **fails one test on purpose**. Lesson 0002 is about finding and fixing that bug.
- Pin everything to 0.0.26. Eight releases came out in the week from the 22nd of December, and most list breaking changes. Re-run every step before updating the version.
- Next lesson ideas: `scope`, `race` and virtual time; a WebAssembly module; model checking with `pkg/verify`.

## What was run (29th of December 2026)

Linux x86-64, 4 cores, 15 GB of memory, Blood 0.0.26, Clang 18, Rust 1.100.1.

| Check | Result |
|---|---|
| The installer, `--version 0.0.26`, from a clone of the repository | Worked. 261 MB in `~/.blood` |
| `blood check`, `lint`, `test` and `run` on 0001, 0002 and 0003 | As the lessons say. No lint findings. The only failing test is the deliberate one |
| Every "Break it" and "Your turn" in 0001 to 0003 | Done in a scratch copy. The error names and values match the lessons |
| `first_or_add`, written in Rust | Refused by `rustc`: `E0502` |
| `measure.py`, with 1,000, 4,000 and 20,000 functions | The table in lesson 0004 |
| `blood check` on Blood's own repository, commit `a3db1a9` | 4 min 47 s for the first whole check (a check of `compiler/own/` had run before it). After a one-line change made in two functions: 0.20 s, 0.12 s, 0.13 s. A deliberate type error was caught |
| `bgrep`, built from that repository, against ripgrep 14.1.0 (Ubuntu) | `bgrep` about twice as fast: see lesson 0004. Same match counts |

Not run: macOS, Windows, WebAssembly, the `ui` library, the `blood-lang.org` installer (that site was blocked here), and the `curl` line in the README as printed.

## Known limits

- `measure.py` generates simple arithmetic functions. Real programs have types, generics and dependencies, which change the picture.
- The timings come from one shared cloud machine. Treat gaps under about 20% as ties.
- Property tests ran again on every `blood test` here, even when nothing had changed. Plain tests were cached.
