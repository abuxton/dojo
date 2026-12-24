# Teaching notes

- UK English. Plain, concrete language, second person.
- The learning code is `test.clj`, a 2015 copy of a public gist. **Don't edit it.** Lessons quote it with line numbers and point out its problems in `note` and `warn` boxes. `README.txt` and `.gitignore` stay as they are too.
- Each lesson covers one section of `test.clj`, in file order, except that "Useful forms" (`if`, `let`, `do`) joins the functions lesson, because "functions have an implicit do" only makes sense once you've met `defn`.
- The feedback loop is the REPL: every lesson has the learner **predict** a form's result, then evaluate it. "Your turn" work is typed into the REPL, or into a scratch file under the repo's `tmp/`, never into `test.clj`.
- Commands in lessons are run from the `clojure/` folder: `clj` for a REPL, `clojure -M -e '…'` for one expression.
- Missions: `MISSION.md` is a **draft** an agent inferred. Ask before treating it as confirmed.

## What was and wasn't run

**Nothing in this course was run.** On the machine where the lessons were written (24th of December 2026) there is no Clojure CLI (`clj` and `clojure` not found) and no Java runtime (`java -version`: "Unable to locate a Java Runtime"). Nothing was installed.

Instead, the `; =>` results quoted in the lessons were checked against the official docs (clojure.org guides and reference, the clojure.string and clojure.set API pages, the Java `Calendar` API). Claims that rest on the docs are cited in the lessons. These are **unverified** and should be checked at a REPL on the first run:

- `(class 1.)` gives `java.lang.Double` (the reader says floating-point literals are Doubles, but doesn't show the trailing-dot form).
- The exact text the REPL prints for a bare function, `(fn [] "Hello World")`.
- That `clojure -M test.clj` loads the whole file without error (it should: top-level results aren't printed when a file is loaded, so `(range)` is harmless there).
- That `print` with several arguments puts a space between them, as `pr`'s docstring says ("separated by spaces if there is more than one").

## Known issues in the code

Problems in `test.clj`, left in place on purpose. Each one is flagged in the lesson that covers it.

| Line | In `test.clj` | The problem | Lesson |
|---|---|---|---|
| 11, 263, 278 | `(ns test)` | A single-segment namespace. The Clojure Style Guide says "Avoid single-segment namespaces"; use something like `dojo.tour`. | 0001, 0005 |
| 45 | "use ' to make a "symbol"" | Quoting a list gives you the list, unevaluated, not a symbol: `'form` is `(quote form)`, which "yields the unevaluated form". | 0001 |
| 48 | "You can eval symbols." | The example evaluates a quoted **list**, `'(+ 1 2)`, not a symbol. | 0001 |
| 73 | `(range) ; => (0 1 2 3 4 ...)` | Fine in a file, but typed alone at the REPL it is an infinite lazy seq that the REPL tries to print in full. Use `(take 4 (range))`. | 0002 |
| 74 | `(take 4 (range)) ;  (0 1 2 3)` | Cosmetic: the `=>` is missing. | 0002 |
| 107 | `(fn [] "Hello World") ; => fn` | The REPL prints a function object, not the word `fn`. | 0003 |
| 161–186 | map results | The printed key order differs between comments (`{:a 1, :c 3, :b 2}` then `{:a 1, :b 2, :c 3}`). Both are right: maps are unordered, so don't rely on the order. | 0004 |
| 198 | `(conj #{1 2 3} 4) ; => #{1 2 3 4}` | Sets are unordered too; the REPL may print the members in another order. | 0004 |
| 207 | "the clojure.sets namespace" | Typo: it's `clojure.set` (as line 241 uses). | 0004 |
| 212 | "Logic constructs in clojure are just macros" | `if` is a **special form**, "understood directly by the Clojure compiler", not a macro. (`when` and `cond` are macros.) | 0003 |
| 228, 234 | `(print "Saying hello to " name)` | `print` puts a space between its arguments, so with the trailing space in the string this prints `Saying hello to  Jeff`, with two spaces. The comment shows one. (Unverified, see above.) | 0003 |
| 241, 248 | `(use 'clojure.set)` | `use` is old style. The style guide: "Prefer `:require` over `:use`; the latter form should be considered deprecated for new code." Today: `(require '[clojure.set :refer [intersection]])` or `:as`. | 0005 |
| 295–296 | `(.set 2000 1 1 0 0 0)` … "set to 2000-01-01" | `Calendar` months are 0-based ("0 for January"), so month `1` is **February**: the date is 2000-02-01. Also, `doto` returns the `Calendar`, not a `Date`: the result of `.getTime` is thrown away. And `set` leaves the other fields (milliseconds) as they were. | 0005 |

Also out of date: `README.txt` and `.gitignore` assume you download a Clojure zip into `clojure/` or use Leiningen. Today's official route is the Clojure CLI (`clj`), installed with Homebrew on macOS. The README landing page says so.
