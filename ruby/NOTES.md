# Teaching notes

- UK English. Plain, concrete language, second person.
- The learning code (`ex1.rb` to `ex14.rb`, no `ex5.rb`) is the record of what was learned. Never edit it. "Your turn" tasks use a scratch copy in the repo's `tmp/` (git-ignored), for example `cp ruby/ex7.rb tmp/ruby/ex7.rb`.
- Commands in lessons run from the `ruby/` folder: `ruby ex1.rb`.
- No Python tooling is needed for this course, so there is no `.venv/`.
- *Learn Ruby the Hard Way* is discontinued; the URLs in the code comments redirect to a sales page. Cite the Ruby 3.3 docs instead.
- The mission in `MISSION.md` is a **draft** inferred by an agent. Confirm it with the person.

## What was run (24 December 2026, Ruby 3.3.13 on macOS arm64)

| File | Command | Result |
|---|---|---|
| ex1.rb | `ruby ex1.rb` | 7 lines printed, as expected |
| ex2.rb | `ruby ex2.rb` | 2 lines; commented-out line does not run |
| ex3.rb | `ruby ex3.rb` | Runs. `Hens 30`, `Roosters 97`, original sum `7`, "precedence controlled" line `0`, comparisons `false/true/true/false` |
| ex4.rb | `ruby ex4.rb` | Runs; average is `3` (integer division of 90 by 30) |
| ex6.rb | `ruby ex6.rb` | Runs |
| ex7.rb | `ruby ex7.rb` | Runs; prints `CheeseBurger` on one line |
| ex8.rb | `ruby ex8.rb` | Runs; the fourth line prints sixteen `%s` |
| ex9.rb | `ruby ex9.rb` | Runs. A scratch copy with `puts <<PARAGRAPH` commented out gives a syntax error ("unexpected local variable or method, expecting end-of-input") |
| ex10.rb | `ruby ex10.rb` | Runs; tab, newline and backslash escapes, then the escape table |
| ex11.rb | `printf '35\n6ft\n180\n' \| ruby ex11.rb` | Runs. With an argument (`ruby ex11.rb hello`) it fails: `gets` tries to open a file called `hello` |
| ex12.rb | `ruby ex12.rb` | **Fails** on Ruby 3.3: `No such file or directory @ rb_sysopen - https://www.ruby-lang.org/en (Errno::ENOENT)`. A scratch copy using `URI.open` fetched the page and printed its metadata (`text/html`, `utf-8`) |
| ex13.rb | `ruby ex13.rb a b c d e` and `ruby ex13.rb one two` | Runs. `$1` always prints empty; missing arguments print as empty (`nil`) |
| ex14.rb | `printf 'yes\nLondon\nMac\nnoon\n' \| ruby ex14.rb Adam` | Runs |
| all | `ruby -wc exN.rb` | Syntax OK. Warnings in ex3 (ambiguous `-` on line 25) and ex13 (unused `one`, `two`, `three`) |

Not run: nothing was skipped. ex12 needs a network connection.

## Known issues in the code

Pointed out in the lessons, not fixed:

- **ex3.rb:** the comment on line 9 describes precedence wrongly ("logical sum partitioning … either side of the central operand"): `*`, `/` and `%` bind tighter than `+` and `-`. The "precedence controlled" line is a different sum (it divides by `(4 + 6)`) and prints `0` because of integer division. `include Math` is never used. `theFloat -1` on line 25 draws an ambiguity warning. Typos: "concasternation", "seperate", "origional", "loated", "teh".
- **ex6.rb:** typos in comments ("concasternation", "close dstring").
- **ex7.rb:** the last comment ("this just is polite use of the terminal, try removing it") has no line of code after it.
- **ex9.rb:** the error message quoted in the comments is from an older Ruby; Ruby 3.3's wording differs.
- **ex11.rb:** the first line is `#/usr/bin/ruby` (no `!`), so it is a plain comment, not a shebang. Bare `gets` reads from files named in `ARGV`, so any argument breaks the script (ex14 avoids this with `STDIN.gets`).
- **ex12.rb:** `open("https://…")` relies on `open-uri` redefining `Kernel#open`, which stopped in Ruby 3.0. Use `URI.open`. The trailing comments show example values from the OpenURI docs, not this site's.
- **ex13.rb:** `$1` is the first group of the last regex match, not the first argument, so it is always empty here. `fourth = ARGV[4]` is the *fifth* argument. `one`, `two`, `three` are unused.
- **ex14.rb:** the URL comment starts `#ihttp`. The question " what time is it?" has a stray leading space.
- **All:** the `ruby.learncodethehardway.org/book/exN.html` links now redirect to the book's sales page. `ex5.rb` is missing from the set.
