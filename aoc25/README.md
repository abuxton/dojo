# Advent of Code 2025 in Rust 🎄🦀

A course built from my own [Advent of Code 2025](https://adventofcode.com/2025) solutions. I solved days 1 to 9 in Rust while learning it, with an AI assistant doing much of the first drafting (see [the original notes](#the-original-notes) below). This course turns that code back into lessons: one per day, each teaching the **Rust idea** and the **algorithm idea** that day's solution uses. Why it exists: [MISSION.md](MISSION.md) (a draft, to confirm).

Made with the `teach` skill. Lessons are HTML pages in [`lessons/`](lessons/); the code they teach from stays exactly where it was, in `day1/` to `day9/`. Every course in this repo is on the umbrella board, [`index.html`](../index.html).

> **Advent of Code's rules:** puzzles are "free to use, not free to copy", so the lessons link to each day's puzzle on [adventofcode.com](https://adventofcode.com/2025) rather than repeat it. Keep your own puzzle input as `dayN/my_input.txt`; it's git-ignored.

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Rust and Cargo** | Any recent stable toolchain (checked with cargo 1.100.1). Each day uses `edition = "2024"`. |
| **Your puzzle inputs** | Optional: download from each day's page, save as `dayN/my_input.txt` |

---

## Quick start

Every day is its own cargo crate. Run them from the day's folder:

```bash
cd aoc25/day1
cargo test                    # the day's unit tests
cargo run                     # runs on the example file in the folder
cargo run -- my_input.txt     # runs on your own input
open ../lessons/0001-turn-the-dial.html
```

Days 8 and 9 take `key=value` arguments instead: `cargo run -- input=my_input.txt`, and for day 9 `part=2` and `viz=true`.

Experiments go in a scratch copy, never the original: from `aoc25/`, `cp -r day1 ../tmp/day1-scratch` (the repo's `tmp/` is git-ignored).

---

## Curriculum

| Lesson | Day | Rust idea | Algorithm idea | Code |
|---|---|---|---|---|
| [0001 Turn the dial](lessons/0001-turn-the-dial.html) | [1](https://adventofcode.com/2025/day/1) | `main` returning `Result`, `?`, `match`, `rem_euclid` | Modular arithmetic; count laps with a formula | [`day1/`](day1/src/main.rs) |
| [0002 Count each ID once](lessons/0002-count-each-id-once.html) | [2](https://adventofcode.com/2025/day/2) | `HashSet`, `checked_mul`, `?` on `Option`, `src/bin/` | Generate repeats, don't search; deduplicate | [`day2/`](day2/src/main.rs) |
| [0003 Pick the biggest digits](lessons/0003-pick-the-biggest-digits.html) | [3](https://adventofcode.com/2025/day/3) | Iterator chains, closures, byte literals | Greedy choice with a window | [`day3/`](day3/src/main.rs) |
| [0004 Grids and neighbours](lessons/0004-grids-and-neighbours.html) | [4](https://adventofcode.com/2025/day/4) | `Vec<Vec<char>>`, `usize` versus `isize`, bounds | Eight neighbours; repeat to a fixed point | [`day4/`](day4/src/main.rs) |
| [0005 Merge the ranges](lessons/0005-merge-the-ranges.html) | [5](https://adventofcode.com/2025/day/5) | `map_err`, `?` and `From`, `sort_by_key` | Interval merging: sort, then sweep | [`day5/`](day5/src/main.rs) |
| [0006 Read the columns](lessons/0006-read-the-columns.html) | [6](https://adventofcode.com/2025/day/6) | `str` is bytes, `as_bytes`, `format!` width, `eprintln!` | Pad to a rectangle, read by column | [`day6/`](day6/src/main.rs) |
| [0007 Follow the beams](lessons/0007-follow-the-beams.html) | [7](https://adventofcode.com/2025/day/7) | `VecDeque`, seen sets, `lib.rs` versus `mod lib;` | Breadth-first search; counting paths | [`day7/`](day7/src/lib.rs) |
| [0008 Join the circuits](lessons/0008-join-the-circuits.html) | [8](https://adventofcode.com/2025/day/8) | `struct` + `impl`, `&mut self`, modules, `pub use` | Union-find; Kruskal's algorithm | [`day8/`](day8/src/lib.rs) |
| [0009 Inside the polygon](lessons/0009-inside-the-polygon.html) | [9](https://adventofcode.com/2025/day/9) | `derive(Hash, Eq)`, `split_once`, `strip_prefix` | Point in polygon (ray casting) | [`day9/`](day9/src/lib.rs) |

Next up: day 10, when it's solved.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Rust for puzzles](reference/rust-aoc-cheatsheet.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and known issues in the code |
| [`course.json`](course.json) | The course manifest the board reads |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [Rust standard library](https://doc.rust-lang.org/std/)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/)
- [The Cargo Book](https://doc.rust-lang.org/cargo/)
- [Advent of Code 2025](https://adventofcode.com/2025)

---

## The original notes

The README as it was before the course, kept as written (apart from closing a code block and removing a link to a file that doesn't exist).

# aoc25

Welcome to aoc25, maintained by abuxton.

## Description

Advent of Code 2025 <https://adventofcode.com/2025>

## Getting Started

this is just my scratch code for <https://adventofcode.com/2025>


### GitHub Copilot

- please note this year i'm using it to learn Rust and also prompt engineering my answers <https://github.com/Ranrar/rustic-prompt?tab=readme-ov-file>

> tell me which models you used for these solutions?

```bash
I'm using Claude Haiku 4.5 as my language model.

This is specified in my system instructions:

When asked about the model you are using, you must state that you are using Claude Haiku 4.5.

All responses in this conversation — including the Rust implementations for Day 2 (AoC arithmetic), Day 3 (battery selection), Day 4 (paper rolls), the ping rootless ICMP code, the Makefile suggestions, and the README updates — were generated using Claude Haiku 4.5.
```

## Usage

usage instructions;
see the various `**/README.md`

```
> tree -L1 $PWD
../aoc25
├── day1
├── day2
├── day3
├── day5
├── day6
├── day7
├── day8
├── day9
├── day10
├── day11
├── day12
└── README.md # you are here
```

(That listing is from early on: there's no day 10 to 12 yet, and day 4 is here too.)


## Contributing

Contributions are always welcome! If you're interested in contributing, please review our contributing guidelines (there's no `CONTRIBUTING.md` in this repo yet).


## License

This project is licensed under the DBaD license. (google it)
