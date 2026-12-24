# Mission: Rust for small network tools

> **Confirmed** on the 24th of December 2026. An agent drafted it from the code in this folder, and it was then reviewed and agreed.

## Why
Write small, dependable command-line and network tools in Rust (a web server, a ping probe) from the standard library up, so the low-level networking you work with every day stops being a black box. Use an AI assistant along the way, but understand the code well enough to judge what it suggests.

## Success looks like
- Start a new crate with Cargo, build it, run it, test it, and say what `Cargo.toml`, `Cargo.lock` and `target/` are for.
- Read and change the single-threaded HTTP server in `host/`: what each line of the request and response does, and why it fails when run from the wrong folder.
- Build an ICMP Echo Request byte by byte, explain the checksum, and run `ping/` without root on macOS.
- Handle errors with `Result`, `?` and `expect` rather than reaching for `unwrap` by habit.
- Write unit tests with `#[cfg(test)]` and run them with `cargo test`.

## Constraints
- Short sessions: one lesson, one win.
- macOS on Apple silicon; Rust 1.100 with the 2024 edition.
- The code in `rust/` is the record of what was learned. Lessons teach from it and don't change it.

## Out of scope
- Async runtimes (Tokio) and web frameworks, for now.
- Advent of Code: that has its own course in [`../aoc25/`](../aoc25/README.md), useful as practice.
