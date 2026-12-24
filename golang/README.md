# GOlang DOJO 🥋

the scratch that is already in here slowly to be replaced or appended to with content from following https://medium.com/using-go-in-mobile-apps/using-go-in-mobile-apps-part-1-calling-go-functions-from-c-be1ecf7dfbc6

The scratch is now a course. [`hello/`](hello/) is the Go blog's [“Using Go Modules”](https://go.dev/blog/using-go-modules) tutorial as written in July 2020, and three lessons re-read it: modules and versioned imports, testing with `go test`, and the tooling around a commit. The code itself is unchanged; the lessons quote it and point out what has moved on since. Why the course exists: [MISSION.md](MISSION.md) (a draft, to confirm). Every course in the Dojo is on the [board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Go 1.21 or later** | https://go.dev/dl/. The lessons were run with Go 1.27.5. |
| **Python 3** | For the venv that holds `pre-commit` (lesson 0003 only) |
| **Network, first run** | `go test` downloads `rsc.io/quote` and friends into the module cache once |

---

## Quick start

```bash
cd golang/hello/
go test -v ./...                                  # lessons 0001 and 0002
cd ..
python3 -m venv .venv                             # once, lesson 0003
.venv/bin/pip install -r requirements.txt         # once: installs pre-commit
open lessons/0001-one-module-two-major-versions.html
```

Experiments go in a scratch copy, never in `hello/`: from the repo root, `cp -R golang/hello tmp/go-hello`.

---

## Curriculum

| Lesson | Topic | Code it wraps | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-one-module-two-major-versions.html) | One module, two major versions | [`hello.go`](hello/hello.go), [`go.mod`](hello/go.mod), [`go.sum`](hello/go.sum) | `cd hello && go list -m all` |
| [0002](lessons/0002-a-test-that-passes-here.html) | A test that passes on your machine | [`hello_test.go`](hello/hello_test.go) | `cd hello && go test -count=1 -v ./...` |
| [0003](lessons/0003-tools-that-guard-a-commit.html) | Tools that guard a commit | [`.pre-commit-config.yaml`](.pre-commit-config.yaml), [`glide.yaml`](hello/glide.yaml), [`.gitignore`](.gitignore) | `cd hello && gofmt -l . && go vet ./...` |

Next up, when you're ready: Go's `encoding/json` (the note below), then the mobile series above.

---

## The workspace

| Path | What |
|---|---|
| [`hello/`](hello/) | The 2020 tutorial module: the code the lessons teach from |
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Go modules, testing and tooling](reference/go-modules-and-testing.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and known issues in the code |
| [`requirements.txt`](requirements.txt) | Python tools for the venv (`pre-commit`) |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Notes 


### Json

Json in Go is a little less than straight forward, but a good example came out of heliping out with the TFVars util https://github.com/shihanng/tfvar/pull/20/files#diff-24514528dd3d34761940aad9aff3c83fa653aee2f9b9513d553315581b2a6c07R145 

---

## Reference links

- [Go Modules Reference](https://go.dev/ref/mod)
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module)
- [Tutorial: Add a test](https://go.dev/doc/tutorial/add-a-test)
- [Package testing](https://pkg.go.dev/testing)
- [pre-commit](https://pre-commit.com/)
