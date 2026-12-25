# Erlang Dojo: processes, supervisors, connections

Four short lessons, from Erlang's syntax to a small chat server where every connection is its own supervised process. Prompted by [an article on how WhatsApp uses Erlang](https://scalewithchintan.com/blog/whatsapp-erlang-architecture-2-billion-users). Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm).

Unlike most courses here, this one didn't start from existing code: the modules in [`exercises/`](exercises/) were written for the lessons. Every course in the repo is linked from the [Dojo board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Erlang/OTP** | OTP 29 and OTP 25 were used here. `brew install erlang` on macOS, `apt install erlang` on Ubuntu and Debian, or see [the downloads page](https://www.erlang.org/downloads) |
| **`nc`** (netcat) | To talk to the chat server in lesson 0004. Already on macOS |

---

## Quick start

```bash
cd erlang
open lessons/0001-match-shapes-not-steps.html
mkdir -p tmp/0001
cp exercises/0001_basics/*.erl tmp/0001/
cd tmp/0001
erl
```

Each lesson works in a scratch copy under `erlang/tmp/` (git-ignored). That keeps your changes, and the compiled `.beam` files, away from the originals.

---

## Curriculum

| Lesson | Topic | Code |
|---|---|---|
| [0001](lessons/0001-match-shapes-not-steps.html) | Match shapes, not steps: the language basics | [`basics.erl`](exercises/0001_basics/basics.erl) |
| [0002](lessons/0002-one-process-one-mailbox.html) | One process, one mailbox: messages, links, monitors | [`inbox.erl`](exercises/0002_processes/inbox.erl) |
| [0003](lessons/0003-let-a-supervisor-restart-it.html) | Let a supervisor restart it: `gen_server` and `supervisor` | [`inbox_sup.erl`](exercises/0003_supervisor/inbox_sup.erl), [`inbox_server.erl`](exercises/0003_supervisor/inbox_server.erl) |
| [0004](lessons/0004-one-process-per-connection.html) | One process per connection: a supervised chat server | [`0004_connections/`](exercises/0004_connections/chat_sup.erl) |

Next up: keeping messages safe through a crash, then two Erlang nodes talking to each other.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run, known limits of the code |
| [`reference/`](reference/) | Printable [cheat sheet and glossary](reference/erlang-otp.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
