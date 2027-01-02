# Mission: ECC, far enough to borrow from it

> **Draft.** An agent inferred this from the request for the course (January 2027): review [affaan-m/ECC](https://github.com/affaan-m/ECC), break down "the project its development and its capabilities from documentation to code", and make a lesson set to teach it. Confirm or correct it.

## Why
Understand ECC well enough to decide which parts are worth borrowing, and learn to judge any agent toolkit by its code and not its README.

## Success looks like
- You can sort any agent add-on into skill, agent, command, rule or hook, and say when it loads and what it costs.
- You can preview, install, repair and remove one without risking your real setup.
- You can test a hook from the command line, and find what it misses.
- You can say what ECC records about you, and what it does with it.
- You have borrowed at least one skill or agent, read every line of it, and used it.
- You can read an experiment on an agent add-on and say whether luck explains the result.

## Constraints
- ECC 2.2.3 exactly. The main branch was 3,114 commits ahead on the 1st of January 2027.
- Everything runs in a pretend home folder, except the last step of lesson 0005.
- Short sessions: one lesson, about 15 minutes.

## Out of scope (for now)
- ECC's Rust control plane (`ecc2/`, which its authors call alpha), the hosted ECC Pro service, and Itô compute.
- Coding agents other than Claude Code.
- Contributing to ECC.
