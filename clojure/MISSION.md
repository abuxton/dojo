# Mission: Clojure from the REPL up

> **Draft, to confirm.** An agent inferred this mission from the folder (a 2015 copy of a "learn Clojure in Y minutes" tour) and nothing else. `course.json` marks it `"mission_status": "draft"`. Change it to say what you actually want from Clojure, then set the status to `confirmed`.

## Why
The 2015 tour in `test.clj` was read, not worked through. The goal is to turn that exposure into working fluency: sit at a Clojure REPL (read-eval-print loop) and write small, correct programs with immutable data, without reaching for the tour every few lines.

## Success looks like
- Install the Clojure CLI, start a REPL with `clj`, and evaluate forms one at a time.
- Predict the result of every form in `test.clj` before evaluating it, and spot the handful of places where its comments are wrong.
- Choose the right collection (list, vector, map, set) and the right tool (`conj`, `assoc`, `map`, `filter`, `reduce`) for a small data problem.
- Write a namespace with an idiomatic `ns` form (`:require … :as`), and call a Java method from Clojure.

## Constraints
- Short sessions: one lesson, one win, about 15 minutes.
- Learning code stays as it is: lessons quote `test.clj` and point out its problems, they don't fix it.

## Out of scope
- Build tools and project layout (Leiningen, `deps.edn` aliases), editors and nREPL set-up beyond a plain `clj` REPL.
- ClojureScript, concurrency (atoms, refs, agents, core.async) and macros, until the basics are solid.
