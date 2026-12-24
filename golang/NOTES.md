# Teaching notes

- UK English. Plain, concrete language, second person.
- The code in `hello/`, `.pre-commit-config.yaml`, `.gitignore` and `hello/glide.yaml` is the record of what was learned in July 2020. Don't change it. Experiments happen in a scratch copy under the repo's `tmp/` (for example `cp -R golang/hello tmp/go-hello`), never in `hello/` itself.
- `hello/` follows the Go blog post ["Using Go Modules"](https://go.dev/blog/using-go-modules) up to the "Adding a dependency on a new major version" step, with the `quoteV3` alias still in place. Teach from that post.
- Python tools run from this folder's venv: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt` (installs pre-commit). Lessons write `.venv/bin/pre-commit`.
- Go commands in lessons run from `golang/hello/` unless they say otherwise.

## What was run (24 December 2026, Go 1.27.5 on macOS arm64)

| Command, from `golang/hello/` | Result |
|---|---|
| `go test ./...` | `ok  example.com/hello` (first run downloaded `rsc.io/quote` v1.5.2, `rsc.io/quote/v3` v3.1.0, `rsc.io/sampler` v1.3.1, `golang.org/x/text` v0.3.3) |
| `go test -v ./...` | `TestHello` and `TestProverb` both `PASS` |
| `go vet ./...` | no output, exit 0 |
| `LC_ALL=fr LANG=fr go test -count=1 ./...` | **FAIL**: `Hello() = "Bonjour le monde.", want "Hello, world."` |
| `go mod tidy -diff` | exit 1: would delete three `go.sum` lines (`golang.org/x/text` pseudo-version `h1:`, `rsc.io/sampler v1.3.0 h1:`, both `v1.99.99` lines). Changes nothing. |
| `go mod verify` | `all modules verified` |
| `go list -m all`, `go mod graph`, `go mod why rsc.io/sampler`, `go doc rsc.io/quote/v3` | as quoted in lesson 0001 |
| `gofmt -l .` | lists `hello.go` and `hello_test.go`: gofmt wants `// Package` (a space after `//`) in the doc comments |
| `go list -m -u all` | newer versions exist: `golang.org/x/text` v0.45.0, `rsc.io/sampler` v1.99.99 |

`go.mod` and `go.sum` were **not** changed by any of these (checked with `git status`). Go didn't try to rewrite them.

| Command, from `golang/` | Result |
|---|---|
| `.venv/bin/pre-commit validate-config .pre-commit-config.yaml` | exit 0, with a warning that `rev: master` "appears to be a mutable reference" |
| `git ls-remote git://github.com/Bahjat/pre-commit-golang` | hung; killed by a 20 s timeout |
| `pre-commit run -c .pre-commit-config.yaml --files hello/hello.go` (on a copy in `tmp/`) | hung at `Initializing environment for git://github.com/...`; killed by a 40 s timeout |
| Same, with `repo: https://github.com/Bahjat/pre-commit-golang`, `rev: v1.0.6`, hooks `go-vet` and `go-unit-tests` (copy in `tmp/`) | hooks ran but **failed**: `go: cannot find main module`. The hooks run `go vet ./hello` from the Git repository root, and this repo's root (`dojo/`) has no `go.mod`. |

Not run: the `go-lint`, `gofumpt`, `go-err-check`, `go-static-check` and `golangci-lint` hooks (their tools aren't installed, and `golint` is deprecated). Glide wasn't installed or run.

## Known issues in the code

These are left as they are. The lessons point them out.

1. **`TestHello` depends on the machine's language.** `quote.Hello()` calls `rsc.io/sampler`, which reads `$LC_ALL`, `$LC_MESSAGES` and `$LANG`. On a French locale the test fails. (Lesson 0002.)
2. **Doc comments aren't gofmt-clean.** `//Package hello …`, `//Package Hello test` and `//TestHello …` lack the space gofmt adds. `//Package Hello test` in a `_test.go` file is also a second package comment, and capitalises the package name wrongly. (Lessons 0002 and 0003.)
3. **`go.sum` has stale lines** from the blog post's `rsc.io/sampler` v1.99.99 upgrade and roll-back. `go mod tidy -diff` shows them. Harmless, but untidy. (Lesson 0001.)
4. **`go 1.14`** in `go.mod` predates module graph pruning (Go 1.17) and the Go 1.21 rule that the `go` line is a minimum. It still builds with Go 1.27. (Lesson 0001.)
5. **`.pre-commit-config.yaml` can't run today:** `git://` URLs stopped working on GitHub on 15 March 2022; `rev: master` is a mutable ref, which pre-commit doesn't support; the `go-lint` hook runs `golint`, which is deprecated and archived; and the file sits in `golang/`, not at the repository root, so plain `pre-commit install` won't find it, and the Go hooks can't find `go.mod` from the root. (Lesson 0003.)
6. **`glide.yaml` is a relic.** `package: .` and `import: []`: an empty Glide manifest from before modules. `go.mod` does its job. (Lesson 0003.)
7. **`.gitignore` ignores every `*.lock` file**, not only `glide.lock` as its comment suggests. (Lesson 0003.)
8. **`README.md` title** says "GOlang". The Go project calls the language Go. Cosmetic; left alone.
