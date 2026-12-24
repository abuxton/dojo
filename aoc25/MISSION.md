# Mission: Rust through Advent of Code 2025

> **Draft, to confirm.** An agent inferred this mission from the code, the commit history and `README.md`. It is marked `"mission_status": "draft"` in `course.json` until you agree it, or change it.

## Why
I used Advent of Code 2025 to learn Rust, with an AI assistant (GitHub Copilot) writing much of the first draft. Next I want to read, test and fix Rust myself: to know why an answer is wrong when the tests pass, and to judge the Rust an assistant hands me rather than take it on trust.

## Success looks like
- I can explain, without help, every Rust idea my day 1 to day 9 solutions use: `Result` and `?`, iterators, `HashSet`, `VecDeque`, structs with `impl`, and a crate split into `lib.rs` and modules.
- When a solution passes the example but gives the wrong answer on my input, I write a test for the edge case that catches it.
- I can name the algorithm behind each day (modular arithmetic, interval merging, breadth-first search, union-find, point in polygon) and say why it's fast enough.
- I read a `cargo clippy` warning and decide whether to act on it.

## Constraints
- Short sessions: one day's code per lesson, about 15 minutes.
- The code stays as it is. Experiments happen in scratch copies under the repo's `tmp/`.
- Advent of Code asks people not to share puzzle text or inputs, so lessons link to the puzzles instead.

## Out of scope
- Days 10 to 12 (not solved here yet).
- Performance tuning beyond "fast enough for the puzzle".
- Unsafe Rust, async Rust and publishing crates.
