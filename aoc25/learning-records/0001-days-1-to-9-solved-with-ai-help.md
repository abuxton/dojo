# Prior knowledge: days 1 to 9 solved in Rust, with AI help

Days 1 to 9 of Advent of Code 2025 are solved in Rust, one cargo crate per day, each with unit tests. `README.md` says the code was written while learning Rust with GitHub Copilot (Claude Haiku 4.5 at the time) and prompt engineering, so the code shows what was *built*, not yet what is *known*. Lessons check depth with retrieval questions rather than assume it.

**Evidence:** the code in `day1/` to `day9/`, and `git log -- aoc25/`. The commit messages show a real debugging loop: "tests pass but wrong answer" (day 8), "correct for example but not my_input" (day 9), "initial with error over count by 1" (day 7), "refactor fail attempt" and "refactro with errors" (day 6). Days 7 to 9 were refactored from one `main.rs` into `lib.rs`, then into `part1.rs`, `part2.rs` and `shared.rs` modules.

**Implications:** the gap isn't writing Rust that compiles; it's knowing why it works and testing the edge cases that the example input misses. Each lesson ends with a test or experiment that breaks something on purpose. Start with the language basics in day 1 (`Result`, `?`, `match`) because every later day leans on them.
