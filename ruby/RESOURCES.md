# Ruby Resources

## Knowledge

- [Ruby 3.3 docs: Literals](https://docs.ruby-lang.org/en/3.3/syntax/literals_rdoc.html)
  Strings, single vs double quotes, every backslash escape, and the three heredoc forms. Use for: lessons 0001, 0003 and 0004.
- [Ruby 3.3 docs: Comments](https://docs.ruby-lang.org/en/3.3/syntax/comments_rdoc.html)
  `#` comments, `=begin`/`=end` blocks and magic comments. Use for: ex2.
- [Ruby 3.3 docs: IO#puts and IO#print](https://docs.ruby-lang.org/en/3.3/IO.html#method-i-puts)
  Exactly when `puts` adds a newline and what it does with several arguments or an array; how `print` differs. Use for: any output question.
- [Ruby 3.3 docs: Kernel](https://docs.ruby-lang.org/en/3.3/Kernel.html)
  `puts`, `print`, `gets` (reads files named in `ARGV` first, then standard input) and `open`. Use for: ex11 and ex14.
- [Ruby 3.3 docs: Operator precedence](https://docs.ruby-lang.org/en/3.3/syntax/precedence_rdoc.html)
  The full precedence table. Use for: ex3.
- [Ruby 3.3 docs: Integer](https://docs.ruby-lang.org/en/3.3/Integer.html)
  `/` (integer division that rounds down), `%` and `fdiv`. Use for: ex3 and ex4.
- [Ruby 3.3 docs: Assignment](https://docs.ruby-lang.org/en/3.3/syntax/assignment_rdoc.html)
  Local variable names and multiple assignment (`a, b = ...`). Use for: ex4 and ex13.
- [Ruby 3.3 docs: String](https://docs.ruby-lang.org/en/3.3/String.html)
  `String#%`, `#*`, `#+` and `#chomp`. Use for: ex6 to ex8, ex11.
- [Ruby 3.3 docs: Format specifications](https://docs.ruby-lang.org/en/3.3/format_specifications_rdoc.html)
  What `%s`, `%d` and friends mean inside a format string. Use for: ex7 and ex8.
- [Ruby 3.3 docs: Pre-defined global variables](https://docs.ruby-lang.org/en/3.3/globals_rdoc.html)
  `ARGV`, `$0`, `$1` (a regex match group, not an argument) and `STDIN`. Use for: ex13 and ex14.
- [Ruby 3.3 docs: OpenURI](https://docs.ruby-lang.org/en/3.3/OpenURI.html)
  Opening a URL "as though it were a file" with `URI.open`, and the metadata getters. Use for: ex12.
- [Ruby 3.0.0 release notes (NEWS)](https://docs.ruby-lang.org/en/3.3/NEWS/NEWS-3_0_0_md.html)
  "Requiring 'open-uri' no longer redefines `Kernel#open`." Use for: why ex12 breaks on Ruby 3.
- [Book: _Learn Ruby the Hard Way_ by Zed A. Shaw](https://learncodethehardway.org/ruby/)
  Where the exercises came from. The author says he has no plans to update it, and the old `ruby.learncodethehardway.org/book/exN.html` links in the code now redirect to this page. Use for: context only; teach from the Ruby docs.

## Wisdom (Communities)

- [Ruby community page (ruby-lang.org)](https://www.ruby-lang.org/en/community/)
  The official list: the Ruby Discord server, `#ruby` on Libera.Chat IRC, mailing lists and local user groups. Use for: "is this idiomatic?" and code review of your own scripts.

## Gaps

- No current, free, official exercise book to replace *Learn Ruby the Hard Way*. Look for one before going past ex14.
- No primary source on Ruby naming style (snake_case vs camelCase) was fetched yet; lessons don't make claims about it.
