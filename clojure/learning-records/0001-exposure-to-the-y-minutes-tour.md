# Exposure, not skill: the 2015 "learn Clojure" tour

In November 2015 `test.clj` was added to this folder (with a `README.txt` pointing at clojure.org's Getting Started, and a Leiningen `.gitignore`). The file is a copy of a public gist, a "learn Clojure in Y minutes" tour, not code written while solving something. It shows the topics were met (forms, types, collections and sequences, functions, maps, sets, `if`/`let`/`do`, namespaces, Java interop), but not that they can be used.

**Evidence:** the first line of `test.clj` is `; found at https://gist.github.com/adambard/5855667`; `git log -- clojure/` shows three commits on one day (the tour, the ignore file, the README) and nothing since.

**Implications:** start from zero, but move quickly: one lesson per section of the tour, each with a prediction exercise at the REPL so that depth is shown rather than assumed. Write the next learning record when a lesson's quiz and "Your turn" come back.
