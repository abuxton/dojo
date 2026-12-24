# Clojure Resources

## Knowledge

- [clojure.org: Install Clojure](https://clojure.org/guides/install_clojure)
  The official install steps (Homebrew on macOS, a script on Linux) and the supported Java versions (LTS releases: 8, 11, 17, 21 and 25). Use for: getting `clj` working.
- [clojure.org: Getting Started](https://clojure.org/guides/getting_started)
  What to install, and the recommended next steps (Learn Clojure, books, exercism, Clojure Camp). Use for: orientation. `README.txt` points here.
- [clojure.org: Launching a basic REPL](https://clojure.org/guides/repl/launching_a_basic_repl)
  Starting `clj`, the `user=>` prompt, and leaving with Ctrl+D. Use for: lesson 0001's first steps.
- [clojure.org: Clojure CLI reference](https://clojure.org/reference/clojure_cli)
  `clj` vs `clojure` (`clj` adds `rlwrap` line editing), `clojure -M script.clj`, `clojure -M -e '(+ 1 1)'`. Use for: running a whole file, or a single expression, from the shell.
- [clojure.org: Learn Clojure](https://clojure.org/guides/learn/clojure)
  The official tutorial, in seven short chapters: [Syntax](https://clojure.org/guides/learn/syntax), [Functions](https://clojure.org/guides/learn/functions), [Sequential collections](https://clojure.org/guides/learn/sequential_colls), [Hashed collections](https://clojure.org/guides/learn/hashed_colls), [Flow control](https://clojure.org/guides/learn/flow), [Namespaces](https://clojure.org/guides/learn/namespaces). Use for: the primary source of every lesson; each lesson maps to one or two chapters.
- [clojure.org reference: Special forms](https://clojure.org/reference/special_forms)
  The exact rules for `def`, `if`, `do`, `let`, `quote`, `fn`. Use for: settling what a form returns (and confirming `if` is a special form, not a macro).
- [clojure.org reference: The reader](https://clojure.org/reference/reader)
  How text becomes data: number literals (Long, Double), commas as whitespace, `'` as `quote`, `#()` and `#"regex"`. Use for: "why did that read as that?"
- [clojure.org reference: Data structures](https://clojure.org/reference/data_structures)
  Numbers, keywords, maps (array maps and hash maps), sets; maps, keywords and sets as functions. Use for: lessons 0002 and 0004.
- [clojure.org reference: Sequences](https://clojure.org/reference/sequences)
  The seq abstraction, laziness, and the catalogue of seq functions. Use for: lesson 0002.
- [clojure.org reference: Java interop](https://clojure.org/reference/java_interop)
  `(.method obj)`, `(Class/static)`, `(Class.)` and, since 1.12, `(Class/new)`, plus `doto`. Use for: lesson 0005.
- [clojure.org reference: Namespaces](https://clojure.org/reference/namespaces)
  What a namespace holds, and the `user` namespace at the REPL. Use for: lesson 0005.
- [API: clojure.core](https://clojure.github.io/clojure/clojure.core-api.html)
  The official docstring for every core var, each marked function or macro (`when` and `defn` are macros). Use for: checking what a core name is and does.
- [API: clojure.string](https://clojure.github.io/clojure/clojure.string-api.html) and [API: clojure.set](https://clojure.github.io/clojure/clojure.set-api.html)
  Official docstrings for the two libraries `test.clj` loads. Use for: `replace`, `blank?`, `intersection`, `difference`.
- [ClojureDocs](https://clojuredocs.org)
  Community-written examples under each core function's docstring (`use`, `pr`, `print`, `class`). Secondary source: use for examples, check claims against clojure.org.
- [The Clojure Style Guide](https://guide.clojure.style/)
  Community style guide. Says to prefer `:require` over `:use` ("should be considered deprecated for new code") and to avoid single-segment namespaces. Use for: idiom questions.
- [Java SE 21 API: java.util.Calendar](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Calendar.html)
  "Month value is 0-based." Use for: the `doto` example in lesson 0005.
- The source of `test.clj`: [gist by adambard](https://gist.github.com/adambard/5855667)
  The original "learn Clojure" tour this file was copied from in 2015.

## Wisdom (Communities)

- [Ask Clojure](https://ask.clojure.org)
  The official Q&A site, read by the core team. Use for: "is this a bug or me?" questions.
- [Clojurians Slack](http://clojurians.net), `#beginners` channel
  Busy, friendly live chat. Use for: quick help while working through a lesson.
- [Exercism Clojure track](https://exercism.org/tracks/clojure)
  Exercises with volunteer mentors who review your code. Use for: practising after lesson 0003.
- [Clojure Camp](https://clojure.camp/)
  A community for beginners, recommended on Getting Started. Use for: learning with other people.

## Gaps

- No official page on whether a whole file like `test.clj` loads cleanly with `clojure -M`: that needs a run on a machine with Clojure installed.
