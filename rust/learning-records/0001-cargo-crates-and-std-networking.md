# Prior knowledge: three crates, from hello world to raw ICMP

The code in `rust/` (27 November to 2 December 2025) shows three binary crates on the 2024 edition: `hello_world` (`println!`), `host` (the Rust Book's single-threaded HTTP server, chapter 21.1, with `Content-Type` and `Connection` headers added) and `ping` (a rootless ICMP Echo Request over a `socket2` datagram socket, with three unit tests for the checksum). There is also a `cargo-make` `Makefile.toml` (format, build, test) and a set of Copilot instruction files copied from Ranrar/rustic-prompt.

**Evidence:** the code and commit history (`git log -- rust/`). The commit messages ("generative readme", "fix due to make cargo-ci comments") and the Copilot instructions show some of it was written with AI help, so depth is checked by the quizzes and "Your turn" tasks, not assumed.

**Implications:** lessons start from the real code rather than from zero, but still name the basics (what Cargo makes, what `?` does), because AI-assisted code can run without being fully understood. The next gaps, after these three lessons, are ownership and borrowing in the server (`&stream`), threads (the Book's chapter 21.2), and moving logic from `main.rs` into `lib.rs` so it can have integration tests.
