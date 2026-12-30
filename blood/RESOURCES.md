# Blood Resources

All read on the 29th of December 2026, except where it says otherwise. Links to Blood's own documents are pinned to `v0.0.26`, because the language changes with each release.

## Knowledge

### Primary: from Blood's authors

- [Blood's repository and README](https://github.com/anomalyco/blood)
  What it is, how to install it, the pre-alpha warning. **Start here.**
- [Security policy: what Blood does and doesn't protect](https://github.com/anomalyco/blood/blob/v0.0.26/.github/SECURITY.md#what-blood-does-and-doesnt-protect)
  The most candid page they have: known gaps in the ownership checker, unaudited cryptography. Use for: lesson 0003 and the verdict.
- [Guides](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/README.md), also offline as `blood guide <topic>`: [language](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/language.md), [effects](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/effects.md), [testing](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/testing.md), [ownership](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/ownership.md), [traps](https://github.com/anomalyco/blood/blob/v0.0.26/docs/guide/traps.md)
  Dense reference cards. Use for: lessons 0001 to 0003.
- [The ownership rules](https://github.com/anomalyco/blood/blob/v0.0.26/docs/features/ownership-spec.md)
  Sixteen rules, with programs the checker accepts and refuses. Use for: lesson 0003.
- [Release notes for 0.0.26](https://github.com/anomalyco/blood/blob/v0.0.26/releases/v0.0.26.md)
  Shows how much breaks between releases.
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks)
  Their numbers, including where Blood loses. Read through a stored copy from the 23rd of December, made with Blood 0.0.17. Use for: lesson 0004.
- [blood-lang.org](https://blood-lang.org)
  The marketing page. Speed claims, no reasons given. Read through a stored copy.

### Independent: people who tried it or thought about it

- [Blood programming language: a first hands-on look](https://www.bitdoze.com/blood-programming-language/) (Bitdoze)
  Installs 0.0.22, writes code, and measures `bgrep` against ripgrep, with a different result from Anomaly's. Use for: lesson 0004.
- [Blood language tested: six AI models, benchmarks and games](https://news.sulat.com/2026/12/23/blood-compiler/) (Sulat)
  Asks whether speed comes from the language or the design, by translating Blood ports back into Rust. Use for: lesson 0004.
- [Kit Langton interview: seven takeaways](https://news.sulat.com/2026/12/24/kit-langton-blood-interview/) (Sulat)
  A written summary of [Joel Hooks' video interview with Blood's creator](https://www.youtube.com/watch?v=QOGvNOcbE5U). The video itself could not be opened when this was written. Use for: why Blood exists.
- [A Language For Nobody](https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/) (Armin Ronacher, creator of Flask)
  The best critical essay: what happens when agents build languages for agents. Written before Blood's compiler was released.
- [Blood: a new language for us, or for the agents?](https://heera.it/blood-new-programming-language) (heera.it)
  A first look by a developer who likes the ideas and won't move to it.

### News

- [Anomaly opens Blood's compiler](https://runtimewire.com/article/anomaly-blood-compiler-public-release) (RuntimeWire, 22 December 2026) and [OpenCode developers unveil Blood](https://linuxiac.com/opencode-developers-unveil-blood-a-new-systems-programming-language/) (Linuxiac, 25 December 2026)
  Dates, platforms and licence.
- [OpenCode creators launch Blood](https://www.it-connect.tech/opencode-creators-launch-blood-a-programming-language-for-the-ai-agent-era/) (IT-Connect)
  Langton's quotes on agents writing the code, and the plan to rewrite most of Anomaly's software in Blood within six months.

## Wisdom (Communities)

- Hacker News: [the release, 322 comments](https://news.ycombinator.com/item?id=51013015) and [the first announcement](https://news.ycombinator.com/item?id=50883381)
  Use for: the strongest objections, in one place. Comments are opinions, so check them.
- [Blood's issue tracker](https://github.com/anomalyco/blood/issues)
  Use for: bugs you hit. Search first. They accept issues, but not outside pull requests.
- [awesome-blood](https://github.com/hashgraph-online/awesome-blood)
  Use for: finding projects written in Blood. A list, not a recommendation. Not reviewed here.

## Not this Blood

- [jkindrix/blood](https://github.com/jkindrix/blood) is a separate and older systems language (January 2026), also with effects and memory safety. Search results mix the two up.
- [Blood32](https://esolangs.org/wiki/Blood) (2021) is an esoteric language that simulates a Turing machine.

## Gaps

- No independent audit of the ownership checker, the cryptography or the TLS code was found.
- No report of anyone outside Anomaly running Blood in production was found.
- Langton's own posts on X were not readable. His words here come from articles that quote him.
- Many articles on Blood repeat the README. They are left out.
