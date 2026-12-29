# Mission: Blood, far enough to judge it

> **Draft.** An agent inferred this from the request for the course (December 2026): find resources for the Blood language, make a teach course, and "break down the use case blood is it a gimmick or an actual serious attempt at a new high level language". Confirm or correct it.

## Why
Learn enough Blood to judge for yourself whether it is a gimmick or a serious attempt at a new language, and what it would be good for.

## Success looks like
- You can read a Blood function's signature and say what it can touch and how it can fail.
- You can replace a file system in a test, and turn a random failure into the smallest one.
- You can say what the ownership checker refuses, and where its authors say it falls short.
- You can take a speed claim about any new language, measure it, and say what the number does and doesn't show.
- You can defend your own verdict, with evidence, and say what would change it.

## Constraints
- Blood 0.0.26 exactly. Later versions may refuse this code.
- Short sessions: one lesson, about 15 minutes.
- Exercises are changed in scratch copies under `blood/tmp/`.

## Out of scope (for now)
- Anything in production, and all of Blood's cryptography and TLS.
- The `ui` library, model checking with `pkg/verify`, and calling C.
- The other languages named Blood (see [RESOURCES.md](RESOURCES.md)).
