# Routing Resources

All read in January 2027.

## Knowledge

- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic)
  Defines routing as a workflow, and argues for the simplest thing that works. Use for: what routing is, and when to skip it.
- [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents) (Anthropic)
  The `description` and `model` fields, and the order in which a model is chosen. Use for: agent files.
- [Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) (OpenAI)
  Handoffs against agents as tools, and when to split an agent. Use for: who owns the reply.
- [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/html/2406.18665v4) (Ong and others, 2024, revised 2025)
  The strong and weak model set-up, the threshold, and a random router as the baseline. Use for: how trained routers work and are measured.
- [LiteLLM: auto routing](https://docs.litellm.ai/docs/proxy/auto_routing)
  A router you can run yourself, scored by rules or by a small model. Use for: what a rule-based router looks at.
- [LiteLLM: auto routing benchmark](https://docs.litellm.ai/docs/proxy/auto_routing_benchmark) (updated December 2026)
  The vendor tests its own routers against a shuffled control, and reports the poor results too. One family of models, 300 prompts, one judge. Use for: the method.
- [OpenRouter: Auto Router](https://openrouter.ai/docs/guides/routing/routers/auto-router) and [provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)
  A hosted model router, and the separate choice of who runs the model. Use for: telling the two apart.

LiteLLM and OpenRouter make routing products, so treat their claims of savings with care.

## Wisdom (Communities)

None checked yet.

## Gaps

- RouteLLM's results on individual benchmarks, and its figures for the router's own cost, weren't readable here. The lesson doesn't quote them.
- No independent comparison of today's hosted routers has been read.
