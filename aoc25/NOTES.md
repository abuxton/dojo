# Teaching notes

- UK English, plain and concrete, second person.
- One day per lesson. Each lesson teaches one Rust idea and one algorithm idea from that day's code.
- **Advent of Code rule:** never copy puzzle text, examples or inputs into lessons. Link to `https://adventofcode.com/2025/day/N`. Quote the *code* only, and not the test inputs inside it (they are the puzzle's examples).
- The code is the record of learning. Don't change it. Every experiment ("Break it", "Your turn") happens in a scratch copy under the repo's `tmp/` (git-ignored): `cp -r dayN ../tmp/dayN-scratch`, run from `aoc25/`.
- The code was written with AI help (see `README.md`). Lessons treat it as code to understand and question, not as model answers, and point out bugs and older practice plainly.
- The commit history is honest about what went wrong ("tests pass but wrong answer", "over count by 1"). Use it.

## What was run (24th of December 2026)

Toolchain: `cargo 1.100.1` / `rustc 1.100.1` from Homebrew (`/opt/homebrew/opt/rust/bin`). The `rustup` proxy on this machine fails with "missing manifest in toolchain 'stable-aarch64-apple-darwin'", so the runs put Homebrew's Rust first on `PATH`. If `cargo` fails for you the same way, `rustup toolchain install stable` (or that `PATH` change) should fix it. That's a machine problem, not a course one.

Builds used `CARGO_TARGET_DIR` under the repo's `tmp/`, so no `target/` or `Cargo.lock` was left in the course folder. `my_input.txt` (your personal puzzle input) is git-ignored and was not present, so every run below is on the example input file in each folder.

| Day | `cargo test` | `cargo run` (default input) | Notes |
|---|---|---|---|
| 1 | 2 passed | prints part1 and part2 | default input `example_input.txt` |
| 2 | 3 passed | prints part1 and part2 | see the package-name issue below |
| 3 | 4 passed | two numbers | |
| 4 | 5 passed | two numbers | |
| 5 | 10 passed | two labelled lines | |
| 6 | 9 passed | two numbers (debug on stderr) | |
| 7 | 2 passed (twice: lib and bin) | two numbers | `warning: found module declaration for lib.rs` |
| 8 | 2 passed | two numbers | also ran `-- pair_limit=10` |
| 9 | 2 passed | part 1 number | also ran `-- part=2 viz=true` |

`cargo clippy --all-targets` was also run per day: day 2 has 17 warnings, day 6 three, day 3 two, days 1, 4 and 7 one each, days 5, 8 and 9 none. The lessons mention the ones worth learning from.

Every "Break it" and "Your turn" step in the lessons was tried in a scratch copy, and the lessons describe what actually happened.

## Known issues

Found while reviewing the folder. None were fixed: the code is left as written.

- **Puzzle text and inputs are in the repo.** The day READMEs copy the puzzle descriptions, and `example_input.txt` / `input.txt` (and the tests) hold the puzzles' example inputs. Advent of Code's [About page](https://adventofcode.com/2025/about) asks: "please don't include parts of Advent of Code like the puzzle text or your inputs". The lessons don't repeat any of it. Removing or summarising the copies is your call.
- **`day1/Cargo.toml` names the package `day2`.** Day 1's binary is called `day2`. With separate `target/` folders it's harmless; with a shared target directory, days 1 and 2 overwrite each other's binaries (seen during these runs: day 2 reported day 1's test count until given its own target directory). Lesson 0001.
- **`day2/src/main_hashset.rs` is never compiled.** Cargo only builds `src/main.rs`, `src/lib.rs` and files in `src/bin/`. Lesson 0002 shows how to run it from a scratch copy.
- **Day 2 `mobius`:** the comment "simple increment" on `p += 1 + (p & 1)` is misleading (it steps 2, 3, 5, 7, 9 …). The function is still correct.
- **Day 1 `% 100` versus `rem_euclid(100)`:** both directions use `rem_euclid`, which is right, but the tests would still pass with `%`, because `hits_in_rotation` normalises again. Lesson 0001 uses that as the "break it" surprise.
- **Day 5 assumes `\n` line endings.** `input.split("\n\n")` finds one section in a file saved with Windows line endings, so `solve` returns an error. Lesson 0005.
- **Day 5 `adjacent_ranges_merge` can't fail on the `+ 1`.** Merging adjacent ranges or not gives the same count, so the test passes with or without it. Lesson 0005.
- **Day 6 `l.chars().nth(col)`** walks the string from the start each call, inside a loop over columns: quadratic per line, and byte slicing `&l[start_col..end_col]` assumes ASCII. Fine for the puzzle. Lesson 0006.
- **Day 7 `mod lib;` in `main.rs`.** The rustc lint `special_module_name` warns about it: `lib.rs` is compiled twice, once as the library and once as a module of the binary, so the tests run twice. Use `use day7::…` instead (as days 8 and 9 do). Lesson 0007.
- **Day 8 `Dsu.sz` is `Vec<u128>`.** Sizes fit easily in `usize`; harmless.
- **Day 9 `visualize` is ignored for part 1** (`solve_part1_with_options` drops the flag), and the "grid too large" check measures the rectangle, not the whole grid it then draws. Lesson 0009.
- **Day 9 `point_in_polygon`** uses integer division and `(pj.y - pi.y).max(1)`, which turns a negative denominator into 1. For this puzzle's axis-aligned edges the numerator is always 0 on the edges that count, so the answer is unaffected; for a general polygon it would be wrong. Lesson 0009.
- **`README.md`:** the `tree` listing names days 10 to 12 (not in the folder) and misses day 4; the code fence was never closed; and it linked a `CONTRIBUTING.md` that doesn't exist. The landing page closes the fence and drops the dead link, and keeps the rest as it was.
