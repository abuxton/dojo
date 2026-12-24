# Mission: Run Project N.O.M.A.D. with Docker Compose

> **Confirmed** on the 24th of December 2026. An agent drafted it from the code in this folder, and it was then reviewed and agreed.

## Why
I want an offline knowledge server (Project N.O.M.A.D., from Crosstalk Solutions) running on my own machine, and I want to understand the Docker Compose file that runs it well enough to change it, debug it and tear it down without losing data or opening holes in my network.

## Success looks like
- I can read `docker-compose.yml` and say, for each of the six services, what image it runs, which ports it publishes, where its data lives and what it waits for.
- I can set up `.env` from `.env.example`, explain how its values reach the containers, and say which values must match.
- I can check the file with `docker compose config` before starting anything.
- I can start the stack, find out why a service is unhealthy from its logs, and stop it with or without deleting its data, on purpose.
- I can explain what mounting the Docker socket and using `:latest` tags cost in security and reproducibility.

## Constraints
- A laptop with Docker (Engine with the Compose plugin, or a desktop app that bundles them). No dedicated server.
- Learning, not production: the stack runs locally and is never exposed to the internet.
- Short sessions: one lesson, one win.

## Out of scope
- HashiCorp Nomad (that's [`../nomados/`](../nomados/)).
- N.O.M.A.D.'s own apps (Kiwix, Kolibri, maps, Ollama) beyond getting the Command Center up.
- Kubernetes, Swarm and production hardening.
