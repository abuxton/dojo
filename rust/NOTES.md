# Teaching notes

- UK English. Plain, concrete language, second person.
- Teach from the three crates as they are; changes happen in scratch copies under the repo's `tmp/` (`cp -r rust/host tmp/rust-host`), never in the originals.
- Commands in lessons are written from the repo root (`cd rust/<crate>`), because the crate READMEs hard-code an old path.
- The mission is a **draft** inferred by an agent (`mission_status: "draft"`). Confirm it with the person before building on it.
- Practice material: the Advent of Code 2025 course in `../aoc25/` is also Rust. Link to it; don't duplicate it.
- Next lessons, in the zone of proximal development: the Book's 21.2 (threads, a thread pool) on `host`; ownership and borrowing (`&stream` vs `mut stream`); moving `ping`'s packet code into `lib.rs` so it can have integration tests; checking the reply identifier.

## What was run (24 December 2026)

Rust 1.100.1 (Homebrew), cargo 1.100.1, cargo-make 0.37.24, macOS on Apple silicon.

- **Toolchain gotcha:** rustup's `stable-aarch64-apple-darwin` toolchain on this machine is broken ("missing manifest in toolchain"), and rustup's proxies come first on `PATH`. Everything below ran with Homebrew's Rust put first: `export PATH=/opt/homebrew/Cellar/rust/1.100.1/bin:$PATH`. Lessons don't mention this; fix rustup (`rustup toolchain install stable`) or use the same `PATH` trick.
- `hello_world`: `cargo build`, `cargo test` (0 tests), `cargo run` prints `Salut, monde!`. The binary is `target/debug/hello`. Removing the `!` from `println!` gives `error[E0423]: cannot find function println` with a hint to use the macro. Renaming the package to `salut` builds `target/debug/salut`.
- `cargo make my-flow` from `rust/`: fails (no `Cargo.toml` there). From `rust/hello_world` with `--makefile ../Makefile.toml`: format, clean (once), build, test all pass.
- `host`: `cargo build`, `cargo test` (0 tests), `cargo clippy -- -D warnings` (clean), `cargo fmt -- --check` (clean). Started from `rust/host`, `curl -i http://127.0.0.1:7878/` returned `200 OK` with `Content-Type`, `Content-Length: 182`, `Connection: close` and `hello.html`; `/anything/else` also returned 200. Started from `rust/`, the first request panicked: `called Result::unwrap() on an Err value: Os { code: 2, kind: NotFound … }` at `src/main.rs:49:53`. The server was stopped each time. A scratch copy with `include_str!` worked from any folder and warned about the unused `fs` import.
- `ping`: `cargo build`, `cargo test` (3 passed), clippy and fmt clean. Without root on macOS: `cargo run` got a reply from 1.1.1.1 (rtt about 9 ms); `cargo run -- 127.0.0.1 dojo` got a reply (rtt 0.117 ms); `cargo run -- localhost` failed with `Socket is not connected` (localhost resolves to `::1` first here). In a scratch copy, removing the `!` in the checksum made all 3 tests fail, and `cargo run` timed out after 3 s with `recv_from failed: Resource temporarily unavailable (os error 35)`. A fourth test (`echo_request_header_layout`) passed, and `cargo test checksum` ran 3 and filtered 1.
- Build output (`target/`) and the new `Cargo.lock` files were deleted afterwards; both are git-ignored by `rust/.gitignore` anyway.
- Not run: the Copilot instruction files (they are prompts; nothing to execute). Not checked on Linux, where `ping` may need `ping_group_range` or `CAP_NET_RAW`.

## Known issues in the code

Left as they are, on purpose (the code is the learning record). Each is pointed out in a lesson.

- **Crate READMEs**: `host/README.md` and `ping/README.md` hard-code `/Users/abuxton/src/github/dojo/…`; the repo is now at `…/src/github.com/abuxton/dojo`. (`hello_world` has no README.) Lessons use paths from the repo root instead.
- **`Makefile.toml`** lives in `rust/`, which has had no `Cargo.toml` since commit `e377405`, so `cargo make my-flow` only works from a crate folder with `--makefile ../Makefile.toml`. Its `format` task uses `--emit=files`, which rewrites sources.
- **`.gitignore`** ignores `Cargo.lock`, although its own comment says to keep it for executables, and all three crates are executables.
- **`host/src/main.rs`**: reads `hello.html` with a path relative to the working directory (panics if started elsewhere); answers 200 to every path; still contains a commented-out older copy of `handle_connection`; `result.unwrap()` on each request line would panic the whole server on a bad line.
- **`host/README.md`**: suggests `include_str!` with `hello.html` moved into `src/`; that works (tried in a scratch copy), but the README also says "Suggested small improvements already applied", which is only partly true (`unwrap` remains).
- **`ping/Cargo.toml`**: `source = "https://bou.ke/blog/rust-ping"` is not a Cargo key, so every build warns `unused manifest key: package.source`.
- **`ping/src/main.rs`**: hostnames that resolve to IPv6 first (such as `localhost`) fail, because the socket is IPv4 and `send_to` uses only the first address; the reply's type and identifier are not checked before it is accepted; the payload prints as a byte array. Commented-out code remains in two tests.
- **`ping/README.md`**: the "Tests" section has no command (it's `cargo test`). (Its licence pointer is fine: `LICENSE.md` in the repo root is the DBAD licence.)
- **`.github/`**: the Copilot instructions sit in `rust/.github/`, not the repository root, and have no `applyTo` frontmatter, so Copilot won't pick them up as repository instructions by itself; use them as pasted prompts. `rust.instructions.md` tells the assistant to search Google for every dependency and never stop until done, which is heavy-handed for a learning repo.
