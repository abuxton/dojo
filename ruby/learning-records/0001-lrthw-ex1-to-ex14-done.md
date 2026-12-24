# Prior knowledge: Learn Ruby the Hard Way, ex1 to ex14

The code shows exercises 1 to 14 of *Learn Ruby the Hard Way* typed and run (ex5 is missing): `puts` and `print`, comments, arithmetic and comparisons, variables, string interpolation, `+`, `*` and `%` formatting, escapes and heredocs, `gets.chomp`, `ARGV` and `$0`, `STDIN.gets`, and a first library (`open-uri`). Lessons start by checking this, then build from it.

**Evidence:** `ruby/ex1.rb` to `ruby/ex14.rb`, merged from `abuxton/rubyTHW` with its history. The comments show real experiments beyond the book: forcing the order of operations with brackets and `Float()` in ex3, the "extra credit" escape table in ex10, commenting out a heredoc's opening line in ex9, and probing `ARGV` with extra variables and `$1` in ex13.

**Implications:** the experiments also show where understanding was shaky. The ex3 comments get operator precedence wrong, and ex13 treats `$1` as an argument. Lessons 0002 and 0005 tackle those directly. The code dates from an older Ruby, so ex12 no longer runs on Ruby 3.3: lesson 0006 uses that as a lesson in reading errors and release notes.
