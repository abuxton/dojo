# Prior exposure: a generated NomadOS learning environment

Everything in this folder (Dockerfile, Compose file, `entrypoint.sh`, two agent configs, `init.json`, two jobs and the README) arrived in one commit on the 23rd of March 2026, written by the GitHub Copilot coding agent (`b3ec1e3`). That shows **exposure** to Nomad, Docker Compose and the NomadOS idea, not demonstrated skill: lessons start from the beginning and check understanding with retrieval questions rather than assume it.

**Evidence:** `git log --stat -- nomados/` shows a single commit by `copilot-swe-agent[bot]`, co-authored by the learner. No later edits.

**Implications:** the generated code has real faults (see `NOTES.md`, "Known issues in the code"): `docker compose config` fails on `cgroupns`, and the cluster clients set a `raw_exec` option Nomad doesn't read. Finding these against the docs is itself good teaching material, so the lessons use them rather than hide them.
