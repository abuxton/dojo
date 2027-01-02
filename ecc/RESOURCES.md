# ECC: resources

All fetched and read on the 1st of January 2027. Links to ECC's files go to the tag `v2.2.3`, so they match the lessons.

## Knowledge

### ECC
- [ECC README, v2.2.3](https://github.com/affaan-m/ECC/blob/v2.2.3/README.md)
  What it contains, the install paths, settings and platform limits. **Trust:** good for what exists, and it's open about unfinished parts. Check anything about effect or cost. Use for: finding your way round.
- [Hooks README](https://github.com/affaan-m/ECC/blob/v2.2.3/hooks/README.md)
  Each hook, its profile and its exit code. **Trust:** mostly right, but the dev server row is out of date. Use for: lesson 0003.
- [Selective install architecture](https://github.com/affaan-m/ECC/blob/v2.2.3/docs/SELECTIVE-INSTALL-ARCHITECTURE.md)
  Profiles, modules, components, and why state is recorded. Use for: lesson 0002.
- The hooks themselves: [config-protection.js](https://github.com/affaan-m/ECC/blob/v2.2.3/scripts/hooks/config-protection.js), [gateguard-fact-force.js](https://github.com/affaan-m/ECC/blob/v2.2.3/scripts/hooks/gateguard-fact-force.js), [auto-tmux-dev.js](https://github.com/affaan-m/ECC/blob/v2.2.3/scripts/hooks/auto-tmux-dev.js), [session-start.js](https://github.com/affaan-m/ECC/blob/v2.2.3/scripts/hooks/session-start.js)
  **Trust:** the code is what runs. Use for: settling any difference with the documentation.
- [The continuous-learning-v2 skill](https://github.com/affaan-m/ECC/blob/v2.2.3/skills/continuous-learning-v2/SKILL.md), its [config.json](https://github.com/affaan-m/ECC/blob/v2.2.3/skills/continuous-learning-v2/config.json) and [observe.sh](https://github.com/affaan-m/ECC/blob/v2.2.3/skills/continuous-learning-v2/hooks/observe.sh)
  Instincts, the observer and redaction. Use for: lesson 0004.
- [The tdd-workflow skill](https://github.com/affaan-m/ECC/blob/v2.2.3/skills/tdd-workflow/SKILL.md) and [the code-reviewer agent](https://github.com/affaan-m/ECC/blob/v2.2.3/agents/code-reviewer.md)
  The two parts worth borrowing first. Use for: lesson 0005.
- [GateGuard question effectiveness](https://github.com/affaan-m/ECC/blob/72d0fe2643fa32c3f985304b926201df52b23c6e/docs/gateguard/question-effectiveness.md)
  The project's own paired experiment, with a result of "not confirmed". **Trust:** high for honesty. It's small, the traps were written by the questions' author, and the raw rows aren't published. Use for: lesson 0006.
- [Roadmap](https://github.com/affaan-m/ECC/blob/v2.2.3/docs/ROADMAP.md), [changelog](https://github.com/affaan-m/ECC/blob/v2.2.3/CHANGELOG.md) and [commit history](https://github.com/affaan-m/ECC/commits/main/)
  How it grew, and what its authors think is wrong with it. Use for: the claims page.

### Claude Code
- [Skills](https://code.claude.com/docs/en/skills)
  When skills load, and "Skill descriptions are cut short". **Trust:** primary. Use for: lessons 0001 and 0005.
- [Hooks](https://code.claude.com/docs/en/hooks)
  Events, JSON input, exit codes and decisions. **Trust:** primary. Use for: lesson 0003.
- [Subagents](https://code.claude.com/docs/en/sub-agents) and [memory](https://code.claude.com/docs/en/memory)
  What an agent file sets; rules with and without `paths`. **Trust:** primary. Use for: lesson 0001.

### Other people's views
- [andrew.ooo: ECC review](https://andrew.ooo/posts/ecc-review-everything-claude-code-agent-harness/) (2 November 2026, v2.2.3)
  Recommends a small profile over the whole catalogue. **Trust:** one person's blog, but it's specific and dated.
- [Tenten: inside the 82k-star agent harness](https://medium.com/@tentenco/everything-claude-code-inside-the-82k-star-agent-harness-thats-dividing-the-developer-community-4fe54feccbc1) (18 March 2026)
  The over-engineering complaint, and the advice to borrow the reviewer and the TDD workflow. **Trust:** second-hand and old: the project has grown a lot since.

## Wisdom (communities)
- [ECC's GitHub issues](https://github.com/affaan-m/ECC/issues)
  Where real faults are reported, including the Windows ones. Search before you believe a feature works on your platform.

## Gaps
- No independent measurement of whether ECC improves an agent's results was found.
