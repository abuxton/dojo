# Exposure, not yet skill: a Compose setup for Project N.O.M.A.D.

This folder holds a six-service Docker Compose file, an `.env.example` and a README for running Project N.O.M.A.D. locally. They came in one commit (f881612, March 2026) authored by the Copilot coding agent, so they show the learner has **seen** a multi-service Compose setup, not that they can read, write or debug one. Lessons start from reading the file, and check depth with retrieval questions rather than assume it.

**Evidence:** `git log --stat -- project-nomad/`: one commit by `copilot-swe-agent[bot]`, co-authored by the learner. No later edits, no notes of a run.

**Implications:** teach the vocabulary first (service, image, port mapping, named volume, network, interpolation), then running and teardown. The file has real security and reproducibility trade-offs (Docker socket mounts, `:latest`, ports on every interface) that the README doesn't explain; they're worth teaching, because they recur in most self-hosted Compose stacks. Whether the stack has ever been started on the learner's machine is unknown: ask before lesson 0003.
