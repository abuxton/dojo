# Teaching notes

- UK English. Plain, concrete language, second person.
- The learning code is `docker-compose.yml`, `.env.example` and `README.md`. Don't change them (repo rule); point out problems in lessons and below.
- Commands in lessons run from `project-nomad/`. Experiments go in a scratch copy under the repo's `tmp/` (`../tmp/project-nomad/`), never in the original file.
- `docker compose config` is the safe first move: it resolves and validates the file without starting anything. Every lesson uses it before anything that touches the daemon.
- This is the only Docker Compose course in the Dojo. HashiCorp Nomad is a different thing, in `../nomados/`.
- `project-nomad/.gitignore` (added with the lessons) ignores `.env`, so a learner's real passwords can't be committed by accident. The repo's root `.gitignore` doesn't cover `.env`.

## What the agent ran (24th of December 2026)

Docker CLI 29.9.3 (a Rancher Desktop build, `-rd`) with Docker Compose v5.7.0.

| Command (from the repo root unless noted) | Result |
|---|---|
| `docker compose -f project-nomad/docker-compose.yml --env-file project-nomad/.env.example config` | Exit 0. Six services, four named volumes (`project-nomad_nomad-mysql` and so on), network `project-nomad_default`. |
| `… config --services`, `--volumes`, `--images` | Lists as expected; images include three `:latest` tags. |
| `… --env-file tmp/project-nomad/empty.env config --quiet` | Exit 0, with four warnings: `APP_KEY`, `DB_PASSWORD`, `MYSQL_ROOT_PASSWORD`, `MYSQL_PASSWORD` "not set. Defaulting to a blank string." |
| `DB_PASSWORD=from_shell docker compose … --env-file project-nomad/.env.example config` | `DB_PASSWORD: from_shell` but `MYSQL_PASSWORD: nomad_db_pass`: a shell variable beats `.env` and silently breaks the matching pair. |
| Scratch copy with `${APP_KEY:?set APP_KEY in .env}` and an empty `APP_KEY` | Exit 1: `required variable APP_KEY is missing a value: set APP_KEY in .env`. |
| Scratch copy with a misspelt `condition: service_healthyy` | Exit 1: "value must be one of 'service_started', 'service_healthy', 'service_completed_successfully'". |
| Scratch copy with `"127.0.0.1:8080:8080"` | `host_ip: 127.0.0.1` in the resolved output. |
| `docker compose ps -a`, `docker volume ls` (from `project-nomad/`) | Failed: no daemon at `unix:///var/run/docker.sock` on this machine's default context. |

**Not run, on purpose:** `docker compose up`, `pull`, `logs`, `down`. No images were pulled and nothing was started. Lesson 0003's run, logs and teardown steps are for the learner to run, and are unverified here: whether the stack comes up healthy, what the logs say, and whether the Command Center loads.

`docker compose config --environment` prints the whole shell environment, tokens included. The lessons warn about it and don't use it.

## Known issues in the code

Found by reading the files against the Docker docs and the upstream template (`install/management_compose.yaml`, fetched the 24th of December 2026). Not fixed, by rule.

1. **"Nothing is written outside this directory"** (README and compose header) is wrong. Named volumes are "stored within a directory on the Docker host" and managed by Docker, not in the project folder. And `disk-collector` mounts the host's whole root filesystem (`/:/host:ro,rslave`), read-only.
2. **Ports publish on every interface.** `"8080:8080"` and `"9999:8080"` have no host IP, so Docker "binds to all network interfaces (`0.0.0.0`), bypassing host firewall rules". With no authentication in N.O.M.A.D. or Dozzle, anyone on the same network can reach them. `127.0.0.1:` would keep them local.
3. **Three services mount the Docker socket** (`admin`, `dozzle`, `updater`). Control of the daemon means root on the host. Upstream does the same; the README doesn't say what it means.
4. **Three `:latest` images with `pull_policy: always`** (`admin`, `updater`, `disk-collector`). Every `up` may fetch a different image; two runs a week apart aren't guaranteed to match. README's `docker compose pull && docker compose up -d` makes that explicit.
5. **The updater can't do its job here.** Upstream mounts `/opt/project-nomad:/opt/project-nomad` so the updater can "set the correct image tag in compose.yml". This copy drops that mount. README says the updater "lets you upgrade from the N.O.M.A.D. UI": likely untrue in this setup (unverified; not run).
6. **Storage is a named volume, not a host path.** Upstream says the admin "inspects this mount and points every child app (Kiwix, Ollama, etc.) at the same host location", with `NOMAD_STORAGE_PATH` as a fallback. This copy uses `nomad-storage:` and omits `NOMAD_STORAGE_PATH`, so apps installed from the Command Center may not find the content (unverified).
7. **Drift from upstream:** no log rotation (upstream caps every container at 3 × 10 MB, after an unbounded log filled a disk, upstream #1412); MySQL healthcheck `retries: 3` (upstream `10`), so a slow first start may fail the `service_healthy` wait; `DISABLE_COMPRESSION` missing (minor).
8. **Passwords are duplicated.** `DB_PASSWORD` and `MYSQL_PASSWORD` must match, but nothing enforces it; one `${DB_PASSWORD}` for both would. And `.env.example` ships working, guessable passwords (`nomad_db_pass`), so copying it unchanged "works".
9. **Changing a password later does nothing.** The MySQL image ignores `MYSQL_*` variables on a data directory that already holds a database. After the first `up`, editing `.env` breaks the admin login unless you also `down -v` (losing data) or change it inside MySQL. README's troubleshooting row doesn't mention this.
10. **README details:** "Docker Desktop ≥ 24" (Docker Desktop is numbered 4.x and bundles Engine 29.x, per its release notes; the 24 fits Engine, not Desktop); quick start says "three required values" and lists four; the `/var/run/docker.sock` prerequisite is "standard on Linux/macOS", but on this machine the CLI's default context had no daemon there; the README's expansion of N.O.M.A.D. isn't confirmed by upstream.
11. **Legacy file name.** Compose prefers `compose.yaml`; `docker-compose.yml` is kept "for backward compatibility". It still works.
