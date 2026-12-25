# Mission: Erlang, up to a server that holds many connections

> **Draft.** An agent inferred this from the request for the course (December 2026): "I'm intrigued by" an article on WhatsApp's Erlang architecture, "language basics and then supervisor and connection managing". Confirm or correct it.

## Why
Understand, by building a tiny one, why systems like WhatsApp's are written in Erlang: one cheap process per connection, and supervisors that restart what crashes.

## Success looks like
- You can read an unfamiliar Erlang module and say what each function clause matches.
- You can write a process that holds state, and say who finds out when it dies.
- You can choose a restart strategy, a restart type and a restart limit, and explain the choice.
- You can run a TCP server with one process per connection, and predict who is affected when any part of it dies.

## Constraints
- Erlang/OTP only: no build tool and no third-party libraries. `erl` and `nc` are enough.
- Short sessions: one lesson, about 15 minutes.
- Exercises are changed in scratch copies under `erlang/tmp/`.

## Out of scope (for now)
- Several Erlang nodes working together, and hot code loading.
- Storing messages on disk (Mnesia, DETS or a database).
- Encryption, authentication and real chat protocols such as XMPP.
- Elixir.
