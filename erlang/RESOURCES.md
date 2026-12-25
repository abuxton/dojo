# Erlang Resources

## Knowledge

### Official documentation (OTP 29)

- [Getting Started: Sequential Programming](https://www.erlang.org/doc/system/seq_prog.html)
  The shell, modules, atoms, tuples, lists, maps. Use for: lesson 0001.
- [Getting Started: Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html)
  `spawn`, `!`, `receive`, registered names, and a messenger example. Use for: lesson 0002, and more practice after 0004.
- [Getting Started: Robustness](https://www.erlang.org/doc/system/robustness.html)
  Timeouts, links, exit signals and trapping exits. Use for: lesson 0002.
- Reference manual: [Data Types](https://www.erlang.org/doc/system/data_types.html), [Pattern Matching](https://www.erlang.org/doc/system/patterns.html), [Functions](https://www.erlang.org/doc/system/ref_man_functions.html), [Expressions](https://www.erlang.org/doc/system/expressions.html), [Errors](https://www.erlang.org/doc/system/errors.html), [Processes](https://www.erlang.org/doc/system/ref_man_processes.html)
  The precise rules. Use for: settling "what exactly happens when…" questions.
- [Efficiency Guide: Processes](https://www.erlang.org/doc/system/eff_guide_processes.html) and [System Limits](https://www.erlang.org/doc/system/system_limits.html)
  The size of a new process, and how many processes and ports one system allows. Use for: lesson 0002 and scaling questions.
- [OTP Design Principles: Overview](https://www.erlang.org/doc/system/design_principles.html), [gen_server](https://www.erlang.org/doc/system/gen_server_concepts.html), [Supervisor](https://www.erlang.org/doc/system/sup_princ.html)
  Behaviours, supervision trees, restart strategies and tuning the restart limit. Use for: lesson 0003.
- Module docs: [`supervisor`](https://www.erlang.org/doc/apps/stdlib/supervisor.html), [`proc_lib`](https://www.erlang.org/doc/apps/stdlib/proc_lib.html), [`gen_tcp`](https://www.erlang.org/doc/apps/kernel/gen_tcp.html), [`inet`](https://www.erlang.org/doc/apps/kernel/inet.html)
  Options, defaults and return values. Use for: lessons 0003 and 0004.

### Books

- [Learn You Some Erlang: Who Supervises the Supervisors?](https://learnyousomeerlang.com/supervisors)
  When to pick each restart strategy. The book is free online, and older than OTP 29. Use for: lesson 0003.

### WhatsApp

- [How WhatsApp Uses Erlang to Handle 2 Billion Users](https://scalewithchintan.com/blog/whatsapp-erlang-architecture-2-billion-users) (Scale with Chintan, December 2025)
  The article that started this course. A short overview with no code and no sources, so the lessons check its claims against the entries below.
- [1 million is so 2011](https://blog.whatsapp.com/1-million-is-so-2011) (WhatsApp, January 2012)
  WhatsApp's own report of over 2 million TCP connections on one server.
- [WhatsApp scaling slides](https://www.erlang-factory.com/upload/presentations/558/efsf2012-whatsapp-scaling.pdf) (Rick Reed, Erlang Factory 2012)
  How they went from 200,000 to 2 million connections per server, mostly by removing contention. Use for: lesson 0004.
- [The WhatsApp Architecture Facebook Bought For $19 Billion](https://highscalability.com/the-whatsapp-architecture-facebook-bought-for-19-billion/) (High Scalability, 2014)
  A secondary source that summarises talks: one process per connection, offline queues, 2.8 million connections at peak. Use for: lessons 0002 and 0004.
- [Two Billion Users](https://blog.whatsapp.com/two-billion-users-connecting-the-world-privately/?lang=en) (WhatsApp, February 2020)
  The source for the user count.

## Wisdom (Communities)

From the official [community page](https://www.erlang.org/community):

- [Erlang Forums](https://erlangforums.com)
  Use for: design questions, and "is this idiomatic?".
- [Stack Overflow: `erlang` tag](https://stackoverflow.com/questions/tagged/erlang)
  Use for: specific error messages. Search first.

## Gaps

- Everything about WhatsApp here dates from 2012 to 2020. No current primary source on its server architecture has been read.
- Joe Armstrong's thesis (2003) is the original source for "let it crash" (section 4.4). Only its opening chapters were readable when this was written, so no lesson quotes it. Read it before a lesson on error-handling philosophy.
- No source yet on running Erlang nodes as a cluster, or on hot code loading.
