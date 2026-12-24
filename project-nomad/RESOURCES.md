# Project N.O.M.A.D. and Docker Compose Resources

All of these were fetched and read on the 24th of December 2026 while writing the lessons.

## Knowledge

### Docker Compose (docs.docker.com)

- [How Compose works: the application model](https://docs.docker.com/compose/intro/compose-application-model/)
  Services, networks, volumes, projects and the default file names (`compose.yaml` preferred, `docker-compose.yml` kept for backward compatibility). Use for: the vocabulary of lesson 0001.
- [Compose file reference: services](https://docs.docker.com/reference/compose-file/services/)
  `restart` values and the `container_name` scaling limit. Use for: the per-service keys that aren't in the two pages below.
- [Compose file reference: workload specification](https://docs.docker.com/reference/compose-file/workload-spec/)
  `depends_on` (short and long syntax, `condition`), `healthcheck` and `ports` (including "binds to all network interfaces (`0.0.0.0`)" when no host IP is set). Use for: start-up order and port publishing.
- [Compose file reference: container specification](https://docs.docker.com/reference/compose-file/container-spec/)
  `image`, `pull_policy`, `environment`, `extra_hosts`, `volumes` short syntax and `ro`. Use for: what each line of a service means.
- [Networking in Compose](https://docs.docker.com/compose/how-tos/networking/)
  The `<project>_default` network, service names as hostnames, `HOST_PORT` versus `CONTAINER_PORT`. Use for: why `DB_HOST=mysql` works.
- [Set, use and manage variables with interpolation](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/)
  The `.env` file, `--env-file`, `${VAR:-default}` and `${VAR:?error}`, and precedence (shell first). Use for: lesson 0002.
- [Best practices for environment variables](https://docs.docker.com/compose/how-tos/environment-variables/best-practices/)
  "Be cautious about including sensitive data in environment variables." Use for: why `.env` isn't a secrets store.
- [Manage secrets securely in Docker Compose](https://docs.docker.com/compose/how-tos/use-secrets/)
  File-based secrets mounted at `/run/secrets/<name>`, and the `_FILE` convention. Use for: the better way to pass passwords.
- [Volumes](https://docs.docker.com/engine/storage/volumes/)
  What a named volume is, where Docker keeps it, and `docker volume ls / inspect / rm`. Use for: where the data really lives.
- CLI references: [`docker compose config`](https://docs.docker.com/reference/cli/docker/compose/config/), [`up`](https://docs.docker.com/reference/cli/docker/compose/up/), [`ps`](https://docs.docker.com/reference/cli/docker/compose/ps/), [`logs`](https://docs.docker.com/reference/cli/docker/compose/logs/), [`down`](https://docs.docker.com/reference/cli/docker/compose/down/)
  Exact flags. Use for: lesson 0003 and the cheat sheet.

### Security and reproducibility

- [Docker Engine security](https://docs.docker.com/engine/security/)
  "only trusted users should be allowed to control your Docker daemon". Use for: what mounting `/var/run/docker.sock` hands a container.
- [Protect the Docker daemon socket](https://docs.docker.com/engine/security/protect-access/)
  Control of the daemon means "root access to the machine". Use for: the same, from the other side.
- [Building best practices: pin base image versions](https://docs.docker.com/build/building/best-practices/)
  "Image tags are mutable". Pin to a digest to always get the same image. Use for: what `:latest` costs.
- [MySQL official image on Docker Hub](https://hub.docker.com/_/mysql)
  `MYSQL_ROOT_PASSWORD`, `MYSQL_USER`/`MYSQL_PASSWORD`, `_FILE` variants, and the rule that the variables have no effect on a data directory that already holds a database. Use for: the password gotcha in lesson 0002.

- [Docker Desktop release notes](https://docs.docker.com/desktop/release-notes/)
  Docker Desktop is numbered 4.x (4.103.0 on the 15th of December 2026) and bundles Docker Engine 29.10.2. Use for: reading version requirements such as the README's "Docker Desktop ≥ 24".

### Project N.O.M.A.D.

- [Crosstalk-Solutions/project-nomad on GitHub](https://github.com/Crosstalk-Solutions/project-nomad)
  What it is ("an offline-first knowledge and education server"), the supported install (a script for Debian-based systems; Compose for experienced users), hardware needs, and the warning that it "includes no authentication" and isn't designed to be exposed to the internet. Use for: anything about the app itself.
- [Upstream `install/management_compose.yaml`](https://raw.githubusercontent.com/Crosstalk-Solutions/project-nomad/refs/heads/main/install/management_compose.yaml)
  The template this folder's compose file was based on. Use for: spotting where the local copy has drifted (see `NOTES.md`).
- [projectnomad.us](https://www.projectnomad.us)
  The official site. Use for: hardware guidance and news.

## Wisdom (Communities)

- [Project NOMAD Discord](https://www.projectnomad.us/discord)
  Run by the project. Use for: "is this a bug or me?" questions about N.O.M.A.D. itself.
- [Docker Community Forums: Support](https://forums.docker.com/c/support/106)
  Docker's own forum (there's no separate Compose category). Use for: Compose and Engine behaviour that the docs don't settle.

## Gaps

- The name "Node for Offline Media, Archives, and Data" appears in this folder's README, but neither the upstream README nor projectnomad.us spells the acronym out. Unconfirmed.
- No upstream doc covers running N.O.M.A.D. on macOS. The GitHub README covers Debian-based Linux and a community WSL2 guide for Windows.
