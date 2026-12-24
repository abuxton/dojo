# Teaching notes

- UK English. Plain, concrete language, second person.
- There was no learning code to wrap. The modules in `exercises/` were written by an agent for the lessons, so the lessons say "The code", not "The code you wrote". Treat them as the originals all the same: learners change copies in `erlang/tmp/`.
- `exercises/` has one folder per lesson, not one file. An Erlang file must have the same name as its module, and a module name can't start with a digit unless it's quoted.
- The course teaches with a chat server throughout: message tuples (0001), an inbox process (0002), supervised inboxes (0003), connections and a router (0004).
- The article that prompted the course cites no sources. Check its claims before repeating them (see `RESOURCES.md`).
- Next lesson ideas: keep messages safe through a crash (a separate store process, then disk); two nodes; hot code loading; an OTP application and release.

## What was run (24th of December 2026)

Linux, with Erlang/OTP 29.2.1 (conda-forge) and OTP 25.3.2.8 (Ubuntu 24.04's package).

| Check | Result |
|---|---|
| `erlc -Wall` on every module | No warnings, on both versions |
| Every command in the "Do it" steps, as printed | Run on OTP 29. The output matches what the lessons say. The same functions were run on OTP 25 with the same results, except for pids, error layout and the process limit |
| Every "Your turn" | Done in a scratch copy on OTP 29, including the "cannot match" compiler warning in 0001 |
| Memory for each inbox, `inbox:spawn_many(100000)` | 2,690 bytes (OTP 29), 2,688 (OTP 25) |
| Chat server: login, name taken, store and forward, killing a connection, the listener and the router | As lesson 0004 describes, on both versions |
| 1,000 clients that connect and hang up at once, half of them with a TCP reset | No connection process left behind, and every name freed, on both versions |
| A burst of clients with the default backlog of 5 | About one connection in seven took a full second (OTP 29) |
| The same burst with `{backlog, 1024}` | Over 6,600 connections in 5 seconds on both versions; about 2,800 bytes for each connection process, not counting its socket |

Not run: anything on macOS or Windows, and the `brew` and `apt install erlang` commands themselves (the Ubuntu test used the `erlang-base` package). On OTP 25 the default process limit is 262,144, not the 1,048,576 that lesson 0002 quotes from the current docs.

## Known limits of the code

Left in on purpose, to keep the lessons short. Lesson 0004 mentions the first three.

1. **Stored messages live in the router's memory.** A router crash loses them, and nothing limits how many can pile up.
2. **`sent` means handed to the recipient's process,** not delivered. There are no acknowledgements.
3. **One router handles every login and message.** It's simple, and it's the bottleneck.
4. **`gen_tcp:send` has no `send_timeout`.** A client that never reads can block its own connection process, though nobody else's.
5. **An `accept` error crashes the listener,** and the supervisor restarts it. If the system has run out of file descriptors, that will repeat until `chat_sup` gives up.
6. **`{packet, line}` cuts lines longer than the receive buffer.**
