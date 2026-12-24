# Go Resources

## Knowledge

- [Go blog: "Using Go Modules" (Tyler Bui-Palsulich and Eno Compton, 19 March 2019)](https://go.dev/blog/using-go-modules)
  The tutorial `hello/` was built from: `example.com/hello`, `rsc.io/quote`, the `quoteV3` renamed import, `TestProverb`, and the `rsc.io/sampler` v1.99.99 upgrade and roll-back. Use for: the story behind every line of `hello/`.
- [Go Modules Reference](https://go.dev/ref/mod)
  The specification for `go.mod`, `go.sum`, major version suffixes, `// indirect`, minimal version selection, `go mod tidy -diff` and `go mod verify`. Use for: any exact question about modules.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module)
  `go mod init`, module paths, packages, exported names. Use for: starting a new module.
- [Tutorial: Get started with Go](https://go.dev/doc/tutorial/getting-started)
  First use of `rsc.io/quote`, `go mod tidy` and pkg.go.dev. Use for: finding and adding a dependency.
- [Tutorial: Add a test](https://go.dev/doc/tutorial/add-a-test)
  `_test.go` files, `TestXxx(t *testing.T)`, `go test` and `-v`. Use for: the first test in a new package.
- [Go blog: "Go Modules: v2 and Beyond"](https://go.dev/blog/v2-go-modules)
  Why a new major version needs a new module path, and how v1 and v2 coexist in one build. Use for: publishing or importing v2+.
- [The Go Programming Language Specification: Import declarations](https://go.dev/ref/spec#Import_declarations)
  How a `PackageName` in an import renames a package in one file, and the `.` and `_` forms. Use for: the `quoteV3` alias.
- [Go toolchains](https://go.dev/doc/toolchain)
  What the `go` line in `go.mod` means since Go 1.21 (a minimum, not advice). Use for: old `go 1.14` lines.
- [Package testing](https://pkg.go.dev/testing)
  `T.Errorf`, `T.Fatalf`, `T.Run`, benchmarks and examples. Use for: anything a test can do.
- [Command go: Test packages](https://pkg.go.dev/cmd/go#hdr-Test_packages)
  Local directory mode vs package list mode, test caching, `-count=1`, and the `go vet` subset `go test` runs. Also available offline as `go help test` and `go help testflag`. Use for: odd `go test` output.
- [Go Doc Comments](https://go.dev/doc/comment)
  How package and function comments should read, and what `gofmt` does to them. Use for: the `//Package` comments in `hello/`.
- [pkg.go.dev: rsc.io/quote](https://pkg.go.dev/rsc.io/quote) and [rsc.io/quote/v3](https://pkg.go.dev/rsc.io/quote/v3)
  The two packages `hello.go` imports: `Hello`, `Go`, `Glass`, `Opt` in v1; `Concurrency`, `HelloV3` and friends in v3. Use for: what each function returns.
- [pre-commit](https://pre-commit.com/)
  The hook framework behind `.pre-commit-config.yaml`: `repo`, `rev` (an immutable tag or SHA), `validate-config`, `run`, `autoupdate`, `-c`. Use for: the tooling lesson.
- [Bahjat/pre-commit-golang](https://github.com/Bahjat/pre-commit-golang)
  The hook repo the config points at. Its README shows the current form (`https://` and a tagged `rev`). Use for: which hook needs which tool.
- [GitHub blog: "Improving Git protocol security on GitHub"](https://blog.github.com/security/application-security/improving-git-protocol-security-github/)
  Unencrypted `git://` was permanently disabled on GitHub on 15 March 2022. Use for: why the hook repo URL no longer works.
- [golang/lint](https://github.com/golang/lint)
  "Golint is deprecated and frozen"; archived on 9 May 2021. Points to Staticcheck and `go vet`. Use for: why the `go-lint` hook is a dead end.
- [Masterminds/glide](https://github.com/Masterminds/glide)
  The pre-modules dependency manager `glide.yaml` belongs to. Its README: "Glide is now mostly unmaintained." Use for: recognising Glide files in old repos.
- [Medium: "Using Go in mobile apps, part 1: calling Go functions from C"](https://medium.com/using-go-in-mobile-apps/using-go-in-mobile-apps-part-1-calling-go-functions-from-c-be1ecf7dfbc6)
  The series the README planned to follow next. Not yet read or checked for this course. Use for: the later cgo mission.

## Wisdom (Communities)

The official list is on [go.dev/help](https://go.dev/help).

- [Go Forum](https://forum.golangbridge.org/)
  A moderated forum for questions of any level. Use for: "why does my test do this?"
- [golang-nuts mailing list](https://groups.google.com/group/golang-nuts)
  Long-running list read by the Go team. Use for: deeper language and tooling questions.
- [Gophers Discord](https://discord.gg/golang) and [Gophers Slack](https://blog.gopheracademy.com/gophers-slack-community/)
  Live chat. Use for: quick unblocking.

## Gaps

- No source checked yet for Go JSON handling (`encoding/json`, struct tags), which the README's tfvar note is about. Fetch [package encoding/json](https://pkg.go.dev/encoding/json) before a JSON lesson.
- The Medium mobile series hasn't been read in this course. Read it before planning cgo lessons.
