# Rust and Advent of Code Resources

## Knowledge

- [The Rust Programming Language (the Book)](https://doc.rust-lang.org/book/)
  The official book. Use for: the explanation behind any language feature. Chapters the lessons cite:
  - [3.2 Data types](https://doc.rust-lang.org/book/ch03-02-data-types.html): integer sizes, overflow in debug and release, `checked_*` and `saturating_*`.
  - [5.3 Method syntax](https://doc.rust-lang.org/book/ch05-03-method-syntax.html): `impl` blocks, `&mut self`, associated functions such as `new`.
  - [7.4 `use` and `pub use`](https://doc.rust-lang.org/book/ch07-04-bringing-paths-into-scope-with-the-use-keyword.html) and [7.5 Modules in files](https://doc.rust-lang.org/book/ch07-05-separating-modules-into-different-files.html): `mod`, re-exporting, "`mod` is not an include".
  - [8.1 Vectors](https://doc.rust-lang.org/book/ch08-01-vectors.html): `vec!`, indexing versus `get`.
  - [9.2 `Result` and `?`](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html): `?` on `Result` and `Option`, `Box<dyn Error>` in `main`.
  - [11.1 Writing tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html): `#[test]`, `use super::*`, `assert_eq!`, `cargo test`.
  - [12.1 Command line arguments](https://doc.rust-lang.org/book/ch12-01-accepting-command-line-arguments.html): `env::args`, `cargo run -- args`.
  - [13.1 Closures](https://doc.rust-lang.org/book/ch13-01-closures.html) and [13.2 Iterators](https://doc.rust-lang.org/book/ch13-02-iterators.html): `|x| …`, lazy adapters, `map`, `filter`, `sum`, `collect`.
  - [19.3 Pattern syntax](https://doc.rust-lang.org/book/ch19-03-pattern-syntax.html): `|` in patterns, match guards, exhaustive `match`.
  - [Appendix C: Derivable traits](https://doc.rust-lang.org/book/appendix-03-derivable-traits.html): `Clone`, `Copy`, `Debug`, `PartialEq`, `Eq`, `Hash`.
- [Rust standard library docs](https://doc.rust-lang.org/std/)
  The reference for every type and method. Use for: exact behaviour of a method. Pages the lessons cite: [`i64`](https://doc.rust-lang.org/std/primitive.i64.html) (`rem_euclid`, `checked_mul`, `abs_diff`, `saturating_add`), [`str`](https://doc.rust-lang.org/std/primitive.str.html) (`lines`, `split_once`, `strip_prefix`, `as_bytes`), [slices](https://doc.rust-lang.org/std/primitive.slice.html) (`sort_by`, `sort_by_key`), [`HashSet`](https://doc.rust-lang.org/std/collections/struct.HashSet.html), [`VecDeque`](https://doc.rust-lang.org/std/collections/struct.VecDeque.html), [`cmp::Reverse`](https://doc.rust-lang.org/std/cmp/struct.Reverse.html).
- [Rust by Example: file hierarchy](https://doc.rust-lang.org/rust-by-example/mod/split.html)
  Short, runnable example of modules split into files. Use for: a second look at `mod name;`.
- [The Rust Reference: tokens](https://doc.rust-lang.org/reference/tokens.html)
  Byte literals such as `b'0'`. Use for: what a literal's type is.
- [The Cargo Book: targets](https://doc.rust-lang.org/cargo/reference/cargo-targets.html) and [the manifest](https://doc.rust-lang.org/cargo/reference/manifest.html)
  Where `src/lib.rs`, `src/main.rs` and `src/bin/` fit, and what `name` and `edition` in `Cargo.toml` do. Use for: crate layout questions.
- [rustc lints: `special_module_name`](https://doc.rust-lang.org/rustc/lints/listing/warn-by-default.html#special-module-name)
  Why `mod lib;` in `main.rs` gets a warning. Use for: day 7.
- [Advent of Code 2025](https://adventofcode.com/2025) and [its About page](https://adventofcode.com/2025/about)
  The puzzles themselves, and the rules: "please don't include parts of Advent of Code like the puzzle text or your inputs" in a repository. Use for: every lesson's puzzle link.
- Algorithms (Wikipedia, checked against the code): [Disjoint-set data structure](https://en.wikipedia.org/wiki/Disjoint-set_data_structure), [Kruskal's algorithm](https://en.wikipedia.org/wiki/Kruskal%27s_algorithm), [Point in polygon](https://en.wikipedia.org/wiki/Point_in_polygon), [Möbius function](https://en.wikipedia.org/wiki/M%C3%B6bius_function) and [Möbius inversion](https://en.wikipedia.org/wiki/M%C3%B6bius_inversion_formula). Use for: the maths behind days 2, 8 and 9.

## Wisdom (Communities)

- [Rust Users Forum](https://users.rust-lang.org/)
  The official, moderated forum for people using Rust. Use for: "why does the borrow checker reject this?" and code review requests.
- [r/adventofcode](https://www.reddit.com/r/adventofcode/)
  Each day has a solutions megathread. Use for: comparing your approach with others after you've solved a day (spoilers, so wait until you have).

## Gaps

- No single high-trust source on "greedy choice of the largest subsequence" (day 3) or interval merging (day 5). The lessons explain both from the code itself; look for a good algorithms text before going deeper.
- Advent of Code's About page says not to use AI to solve the puzzles. This course used AI help to *learn* Rust. Worth deciding how you want to handle that before days 10 to 12.
