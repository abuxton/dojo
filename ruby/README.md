rubyTHW
=========

When you realise what you know is not all what you know, and what you think is not everything to be thought.
You have to start somewhere, that will lead you somewhere else.

This is one of those somewhere elses, on my journey to learn ruby.
http://ruby.learncodethehardway.org/book/ex0.html

---

## The course: Ruby the Hard Way 🥋

The exercises above (ex1 to ex14; there's no ex5) are wrapped in six short lessons made with the `teach` skill. Each lesson quotes your own code, runs it on Ruby 3.3, points out what has changed or gone wrong since, and ends with a quiz. Why it exists: [MISSION.md](MISSION.md) (a **draft** to confirm). Every course in this repo is linked from the [umbrella board](../index.html).

> The book link above now redirects to the [book's sales page](https://learncodethehardway.org/ruby/); its author says he has no plans to update it. The lessons cite the [official Ruby 3.3 docs](https://docs.ruby-lang.org/en/3.3/) instead.

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Ruby 3.x** | `ruby -v` should print 3.0 or later. The lessons were checked on Ruby 3.3.13 |
| **A terminal** | Every command runs from this `ruby/` folder |
| **A network connection** | Only for lesson 0006 (ex12 fetches a web page) |

No gems and no Python venv: plain Ruby is enough.

---

## Quick start

```bash
cd ruby/
ruby -v
ruby ex1.rb
mkdir -p ../tmp/ruby          # scratch copies for "Your turn" go here (git-ignored)
open lessons/0001-printing-and-comments.html
```

Never edit the `exN.rb` files: they're the record of what you learned. Copy one into `../tmp/ruby/` to experiment.

---

## Curriculum

| Lesson | Topic | Code | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-printing-and-comments.html) | Printing and comments | [`ex1.rb`](ex1.rb), [`ex2.rb`](ex2.rb) | `ruby ex1.rb` |
| [0002](lessons/0002-numbers-and-operators.html) | Numbers and operators | [`ex3.rb`](ex3.rb), [`ex4.rb`](ex4.rb) | `ruby ex3.rb` |
| [0003](lessons/0003-strings-that-build-themselves.html) | Strings that build themselves | [`ex6.rb`](ex6.rb), [`ex7.rb`](ex7.rb), [`ex8.rb`](ex8.rb) | `ruby ex8.rb` |
| [0004](lessons/0004-escapes-and-heredocs.html) | Escapes and heredocs | [`ex9.rb`](ex9.rb), [`ex10.rb`](ex10.rb) | `ruby ex10.rb` |
| [0005](lessons/0005-input-from-outside.html) | Input from outside | [`ex11.rb`](ex11.rb), [`ex13.rb`](ex13.rb), [`ex14.rb`](ex14.rb) | `ruby ex14.rb YourName` |
| [0006](lessons/0006-reading-a-web-page.html) | Reading a web page | [`ex12.rb`](ex12.rb) | `ruby ex12.rb` (fails on Ruby 3: see the lesson) |

Next up, once the mission is confirmed: methods (`def`), then conditionals and loops.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Ruby basics](reference/ruby-basics.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching preferences, what was run, and known issues in the code |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [Ruby 3.3 documentation](https://docs.ruby-lang.org/en/3.3/)
- [Literals: strings, escapes, heredocs](https://docs.ruby-lang.org/en/3.3/syntax/literals_rdoc.html)
- [Operator precedence](https://docs.ruby-lang.org/en/3.3/syntax/precedence_rdoc.html)
- [Pre-defined global variables (`ARGV`, `$0`)](https://docs.ruby-lang.org/en/3.3/globals_rdoc.html)
- [OpenURI](https://docs.ruby-lang.org/en/3.3/OpenURI.html)
- [Ruby community](https://www.ruby-lang.org/en/community/)
