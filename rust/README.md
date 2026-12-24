# Rust Dojo: small network tools 🦀

A collection of Rust resources and learning, wrapped in a short course. Three crates, three lessons: a first binary with Cargo, a single-threaded web server from The Rust Book, and a rootless ping built byte by byte. Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/), each teaching from the real code in this folder. Every course in the repo is linked from the [Dojo board](../index.html). For practice, [Advent of Code 2025](../aoc25/README.md) is also in Rust.

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Rust and Cargo** | Rust 1.100 was used here. All crates use the 2024 edition. Install with [rustup](https://www.rust-lang.org/tools/install) |
| **curl** | To talk to the web server in lesson 0002 |
| **Network access** | Lesson 0003 pings 1.1.1.1 (127.0.0.1 works offline) |
| **cargo-make** (optional) | `cargo install --force cargo-make`, for `Makefile.toml` |

---

## Quick start

Everything runs from a crate folder:

```bash
cd rust/hello_world
cargo run                      # Salut, monde!
cd ../ping
cargo test                     # 3 checksum tests
open ../lessons/0001-cargo-and-your-first-binary.html
```

Try changes in a scratch copy under the repo's `tmp/` (`cp -r rust/host tmp/rust-host`), so the original code stays as it was written.

---

## Curriculum

| Lesson | Topic | Code | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-cargo-and-your-first-binary.html) | Cargo and your first binary | [`hello_world/`](hello_world/src/main.rs), [`Makefile.toml`](Makefile.toml) | `cd rust/hello_world && cargo run` |
| [0002](lessons/0002-a-web-server-from-std.html) | A web server from the standard library | [`host/`](host/src/main.rs), [`.github/`](.github/README.md) | `cd rust/host && cargo run`, then `curl -i http://127.0.0.1:7878/` |
| [0003](lessons/0003-ping-bytes-checksums-and-tests.html) | Ping: bytes, checksums and tests | [`ping/`](ping/src/main.rs) | `cd rust/ping && cargo test && cargo run -- 127.0.0.1` |

Next up: threads for the web server (the Book's chapter 21.2).

---

## The workspace

| Path | What |
|---|---|
| [`hello_world/`](hello_world/) | `println!` and a `Cargo.toml` whose package is called `hello` |
| [`host/`](host/README.md) | The Book's single-threaded HTTP server, serving `hello.html` on port 7878 |
| [`ping/`](ping/README.md) | Rootless ICMP Echo with `socket2`, with unit tests |
| [`Makefile.toml`](Makefile.toml) | cargo-make tasks: `format`, `clean`, `build`, `test`, `my-flow` |
| [`.github/`](.github/README.md) | Copilot instruction files from Ranrar/rustic-prompt |
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Rust tools and std networking](reference/rust-tools-and-std.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and known issues in the code |

---

## Reference links

- <https://doc.rust-lang.org/book/title-page.html>
- <https://github.com/Ranrar/rustic-prompt.git>
- https://github.com/rust-unofficial/awesome-rust

## tools

- <https://github.com/jacobschwantes/generate-readme>
- <https://sagiegurari.github.io/cargo-make/>
