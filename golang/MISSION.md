# Mission: Go, from a tutorial module to tools you can contribute to

> **Draft, to confirm.** An agent inferred this mission from the code in this folder, its README and its git history. It hasn't been agreed yet. Read it, change what's wrong, then set `"mission_status": "confirmed"` in `course.json`.

## Why
Read, test and change real Go command-line tools, such as the Terraform helper [`tfvar`](https://github.com/shihanng/tfvar) you've already helped with, without guessing at how modules, tests and tooling fit together. Later, call Go from other languages (the README's "Using Go in mobile apps" series).

## Success looks like
- You can start a module, add a dependency, and explain every line of its `go.mod` and `go.sum`, including a `/v3` import.
- You can write a test, run it with `go test`, and say why it failed or why it was `(cached)`.
- You run `gofmt`, `go vet` and a working pre-commit hook before you open a pull request on a Go project.
- You can clone a Go tool you use, find the package that does one job, and make a small, tested change to it.

## Constraints
- Go 1.27 on macOS. Python tools (pre-commit) from a venv in this folder.
- Short sessions: one lesson, one win.
- The 2020 tutorial code here is kept as it is: lessons quote it and point out what has changed since.

## Out of scope (for now)
- Calling Go from C or mobile apps (`cgo`, `gomobile`). That's the next mission, once the basics stick.
- Concurrency (goroutines and channels), web servers, generics.
