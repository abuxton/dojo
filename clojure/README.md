# Clojure Dojo 🥋

A short course built round [`test.clj`](test.clj), a "learn Clojure in Y minutes" tour [copied from a gist](https://gist.github.com/adambard/5855667) in 2015. Five lessons take it section by section: you predict what each form returns, then check at a REPL (read-eval-print loop). Where the tour is wrong or out of date, the lessons say so; the file itself is left as it was. Why the course exists: [MISSION.md](MISSION.md) (a draft, to confirm).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/). Every course in the Dojo is linked from the [umbrella board](../index.html).

The original 2015 note, from [`README.txt`](README.txt):

> clojure dojo
>
> Start at http://clojure.org/getting_started
>
> see the .gitignore /clojure- will be ignored once downloaded and unzipped.

That download-a-zip route is from 2015. Today's way in is the Clojure CLI, below. The Getting Started page now lives at <https://clojure.org/guides/getting_started>.

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Java** (an LTS release: 8, 11, 17, 21 or 25) | The CLI needs `java` on your `PATH` or `JAVA_HOME` set. The install guide recommends [Adoptium Temurin](https://adoptium.net). |
| **Clojure CLI** (`clj`, `clojure`) | See below. |
| **Homebrew** (macOS) or **bash, curl, rlwrap** (Linux) | For the installer. |

---

## Install Clojure

From the official [install guide](https://clojure.org/guides/install_clojure). On macOS:

```bash
brew trust clojure/tools            # once
brew install clojure/tools/clojure
```

On Linux:

```bash
curl -L -O https://github.com/clojure/brew-install/releases/latest/download/linux-install.sh
chmod +x linux-install.sh
sudo ./linux-install.sh
```

---

## Quick start

```bash
cd clojure/
clj                                   # a REPL: prompt user=>, Ctrl+D to leave
clojure -M -e '(str "Hello" " " "World")'   # one expression from the shell
clojure -M test.clj                   # load the whole tour (prints a little)
open lessons/0001-forms-the-repl-and-types.html
```

`clj` is `clojure` with `rlwrap` line editing; otherwise they're interchangeable ([CLI reference](https://clojure.org/reference/clojure_cli)). In each lesson you paste forms from `test.clj` into the REPL one at a time. Scratch work goes in the repo's `tmp/` folder, never in `test.clj`.

> These commands were **not** run when the course was written: there was no Java or Clojure on that machine. See [NOTES.md](NOTES.md).

---

## Curriculum

| Lesson | Topic | `test.clj` section | Lines |
|---|---|---|---|
| [0001](lessons/0001-forms-the-repl-and-types.html) | Forms, the REPL and types | intro, Types | 1–49 |
| [0002](lessons/0002-collections-and-sequences.html) | Collections and sequences | Collections & Sequences | 51–100 |
| [0003](lessons/0003-functions-and-useful-forms.html) | Functions and useful forms | Functions, Useful forms | 102–148, 209–235 |
| [0004](lessons/0004-maps-and-sets.html) | Maps and sets | Hashmaps, Sets | 151–207 |
| [0005](lessons/0005-namespaces-and-java.html) | Namespaces and Java | Modules, Java | 237–296 |

Next up, once the mission is confirmed: small problems with what you've learned, for example the [Exercism Clojure track](https://exercism.org/tracks/clojure).

---

## The workspace

| Path | What |
|---|---|
| [`test.clj`](test.clj) | The 2015 tour: the learning code. Don't edit it. |
| [`README.txt`](README.txt), [`.gitignore`](.gitignore) | The original 2015 note and Leiningen ignore file |
| [`MISSION.md`](MISSION.md) | Why this course exists (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Clojure tour](reference/clojure-tour.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and the known issues in `test.clj` |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [Clojure: Getting Started](https://clojure.org/guides/getting_started)
- [Install Clojure](https://clojure.org/guides/install_clojure)
- [Learn Clojure](https://clojure.org/guides/learn/clojure) (the official tutorial; each lesson's primary source is a chapter of it)
- [Clojure CLI reference](https://clojure.org/reference/clojure_cli)
- [clojure.core API](https://clojure.github.io/clojure/clojure.core-api.html)
- [ClojureDocs](https://clojuredocs.org) (community examples)
- [Ask Clojure](https://ask.clojure.org) and the [Clojurians Slack](http://clojurians.net) `#beginners` channel
