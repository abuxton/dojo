# Prior knowledge: the "Using Go Modules" tutorial, July 2020

`hello/` shows the Go blog's ["Using Go Modules"](https://go.dev/blog/using-go-modules) worked through to the "new major version" step: a module (`example.com/hello`), two dependencies (`rsc.io/quote` v1.5.2 and `rsc.io/quote/v3` v3.1.0, the second under a renamed import), and two passing tests with `got`/`want` and `t.Errorf`. A later contribution to [shihanng/tfvar](https://github.com/shihanng/tfvar/pull/20) (merged November 2021) touched Go JSON handling.

**Evidence:** the code, `go.mod`/`go.sum`, and the git history (`git log -- golang/`, 13 July 2020: "update to import pkg", "glide and test", "commented to keep this tutorial that imports can be renamed").

**Implications:** following a tutorial is exposure, not proof of understanding. The lessons re-teach modules and tests through retrieval questions rather than assume them. The `.pre-commit-config.yaml` and `glide.yaml` show interest in tooling, but neither works now, so tooling starts from scratch in lesson 0003. Concurrency and JSON are untested.
