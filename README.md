# Dojo
Code learning repository, dump for general coding practices and learning. ( hence Dojo )

## The board

Every course and every lesson in one place: **[`index.html`](index.html)**, the Dojo board. Open it in a browser (`open index.html`).

Each folder is a course: the code written while learning something, wrapped in short lessons made with the `teach` skill. The learning code stays as it was. The lessons link to it and teach from it.

| Group | Courses |
|---|---|
| Languages | [Ruby](ruby/README.md) · [Go](golang/README.md) · [Rust](rust/README.md) · [TypeScript](typescript/README.md) · [Clojure](clojure/README.md) · [Erlang](erlang/README.md) · [Blood](blood/README.md) · [Jupyter](jupyter/README.md) |
| Puzzles | [Advent of Code 2025, in Rust](aoc25/README.md) |
| Hardware | [Pico (MicroPython)](Raspberry-pi/pico/README.md) · [Flipper Zero (JS)](flipper/README.md) · [the hardware track](hardware-lessons.html) |
| Infrastructure | [Ansible](ansible/README.md) · [NomadOS](nomados/README.md) · [Project N.O.M.A.D.](project-nomad/README.md) · [MongoDB](mongodb/README.md) |
| AI | [MCP servers in Python](ai/README.md) · [Apple Intelligence](apple-intelligence/README.md) · [ECC](ecc/README.md) · [Routing](routing/README.md) |

## Adding to it

[`AGENTS.md`](AGENTS.md) holds the conventions and step-by-step instructions for adding a lesson or a course, for people and coding agents alike. The board is generated, and the same script checks every course:

```bash
python3 common/teach/build_board.py           # check every course, then rebuild index.html and the blog's look
python3 common/teach/build_board.py --check   # check only
```
