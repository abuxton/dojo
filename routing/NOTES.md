# Teaching notes

- UK English. Plain, concrete language, second person.
- There was no learning code to wrap. The files in `exercises/` were written by an agent for the lesson, so it says "The code", not "The code you wrote". Learners change copies in `routing/tmp/`.
- The [ECC course](../ecc/README.md) is the neighbour: it takes apart a large set of agents and skills. This one is about choosing between them.
- Next lesson ideas: put a real small model in place of the word matching, and measure its mistakes, cost and delay; label a week of adam's own requests and test a router on them; fallbacks when a model is down.

## What was run (2nd of January 2027, Linux, Python 3.13.18)

| Check | Result |
|---|---|
| `0001_route.py` | Agents 10 of 10. Router 7 good enough for 37; chance 7.2 |
| `--unseen` | Agents 9 of 10. Router 6 for 28; chance 6.8 |
| `--threshold 0.3` | Router 9 for 55; chance 8.0. So length isn't useless at every threshold |
| The vague `writer` description | Agents 7 of 10 |
| The telling-words `difficulty()` | Practice: 10 for 46, chance 7.6. Unseen: 6 for 19, chance 6.4 |

Not run: any real model or hosted router, and the `log-finder` agent file (Claude Code isn't signed in on this machine). The file follows the documented format.

## Known limits of the code

1. The requests, labels and costs are invented, and several are written to fool the length rule.
2. A real router would read for meaning. Word matching misses "the little light" for an LED, as one unseen request shows.
3. "Good enough" assumes that the large model is always right, and ignores the cost of running the router.
4. Ties between agents go to the first one listed.
