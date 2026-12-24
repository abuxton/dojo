# Rust Resources

## Knowledge

- [The Rust Programming Language (the Book)](https://doc.rust-lang.org/book/title-page.html)
  The official book, and the source the `host` crate was built from. Use for: anything about the language first.
- [The Book, 1.2 Hello, World!](https://doc.rust-lang.org/book/ch01-02-hello-world.html)
  `fn main`, what the `!` in `println!` means, ahead-of-time compilation. Use for: lesson 0001.
- [The Book, 1.3 Hello, Cargo!](https://doc.rust-lang.org/book/ch01-03-hello-cargo.html)
  `cargo new`, `build`, `run`, `check`, `--release`, `Cargo.lock`, `target/debug`. Use for: lesson 0001.
- [The Book, 9.2 Recoverable Errors with Result](https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html)
  `unwrap`, `expect`, the `?` operator, `main` returning `Result<(), Box<dyn Error>>` and the exit code. Use for: lessons 0002 and 0003.
- [The Book, 11.1 How to Write Tests](https://doc.rust-lang.org/book/ch11-01-writing-tests.html) and [11.3 Test Organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html)
  `#[test]`, `assert_eq!`, `use super::*`, `#[cfg(test)]`, and why a `main.rs`-only crate can't have integration tests. Use for: lesson 0003.
- [The Book, 21.1 Building a Single-Threaded Web Server](https://doc.rust-lang.org/book/ch21-01-single-threaded.html)
  `TcpListener`, `incoming`, `BufReader::lines`, the HTTP request and response format, `Content-Length`. Use for: lesson 0002, and 21.2 for the next step (threads).
- [The Cargo Book: the manifest format](https://doc.rust-lang.org/cargo/reference/manifest.html)
  Every valid `[package]` key, what `name` and `edition` do, and that Cargo warns about unused keys. Use for: reading any `Cargo.toml`.
- [Rust standard library: `std::net::UdpSocket`](https://doc.rust-lang.org/std/net/struct.UdpSocket.html)
  `send_to` (only the first resolved address is used; an IP-version mismatch is an error), `recv_from`, `set_read_timeout`. Use for: lesson 0003.
- [Rust standard library: `u16`](https://doc.rust-lang.org/std/primitive.u16.html) and [slices](https://doc.rust-lang.org/std/primitive.slice.html)
  `to_be_bytes` ("big-endian (network) byte order"), `from_be_bytes`, `wrapping_add`, `first`, `get`. Use for: packet building and parsing.
- [Rust standard library: `include_str!`](https://doc.rust-lang.org/std/macro.include_str.html)
  Embeds a file at compile time, found relative to the current source file. Use for: the `host` "Your turn".
- [The Rust Reference: conditional compilation](https://doc.rust-lang.org/reference/conditional-compilation.html)
  The `cfg` attribute and `target_os` values. Use for: the macOS-only header length in `ping`.
- [docs.rs: socket2 `Socket`](https://docs.rs/socket2/latest/socket2/struct.Socket.html) and [`Protocol`](https://docs.rs/socket2/latest/socket2/struct.Protocol.html)
  `Socket::new(domain, ty, protocol)`, close-on-exec, conversion into `std` types such as `UdpSocket`. Use for: lesson 0003.
- [RFC 792: Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792)
  The Echo and Echo Reply layout (type 8 and 0), the ones' complement checksum, identifier and sequence number. Use for: what the bytes in `ping` mean.
- [Bouke van der Bijl: "Rootless ping in Rust"](https://bou.ke/blog/rust-ping/)
  The post `ping/Cargo.toml` names as its source: `SOCK_DGRAM` with ICMP, and the macOS and Linux differences. Use for: why the code strips 20 bytes on macOS.
- [cargo-make documentation](https://sagiegurari.github.io/cargo-make/)
  Tasks, `command`/`args`, `dependencies`, `install_crate`, `--makefile`, and "The same task will never be executed twice." Use for: `Makefile.toml`.
- [GitHub Docs: adding repository custom instructions for Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
  Where `copilot-instructions.md` and `*.instructions.md` files go, and the `applyTo` frontmatter. Use for: the files in `.github/`.
- From the old README: [Ranrar/rustic-prompt](https://github.com/Ranrar/rustic-prompt.git) (where `.github/` came from) and [awesome-rust](https://github.com/rust-unofficial/awesome-rust) (a curated list of crates and tools). Use for: finding tools, not for facts.

## Wisdom (Communities)

- [The Rust Programming Language Forum (users.rust-lang.org)](https://users.rust-lang.org)
  The official help forum, linked from rust-lang.org/community. Use for: "why won't this compile?" and code review.
- [Rust Zulip](https://rust-lang.zulipchat.com)
  Where the Rust project teams talk, also linked from rust-lang.org/community. Use for: following how the language and tools are made.
- [This Week in Rust](https://this-week-in-rust.org/)
  A weekly newsletter. Use for: keeping up, and finding small issues to contribute to.

## Gaps

- No single primary source yet on writing robust ICMP tools in Rust (matching replies by identifier, IPv6). RFC 792 plus the post above cover the basics only.
