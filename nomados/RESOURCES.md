# NomadOS and Nomad Resources

## Knowledge

### NomadOS
- [jboero/nomados (README)](https://github.com/jboero/nomados)
  The original experiment by John Boero: Nomad run at boot with `config/init.json`, packaged as a QCOW/VMDK image; "an experimental community project and not supported by HashiCorp". Use for: what NomadOS is and isn't.
- [jboero/nomados: `nomadinit.c`](https://github.com/jboero/nomados/blob/master/nomadinit.c)
  The 108-line init: mounts `/proc`, `/sys`, cgroup2 and friends, sets the hostname, brings up `lo` and `eth0`, runs DHCP, then starts `nomad agent -dev -config=/etc/nomad/init.json` **in the background** and loops on `wait()`. Use for: what PID 1 really does in NomadOS.
- [jboero/nomados: `config/init.json`](https://github.com/jboero/nomados/blob/master/config/init.json)
  The upstream agent config this folder's `config/init.json` copies. Use for: comparing the two.

### Nomad (HashiCorp developer docs)
- [Agent configuration](https://developer.hashicorp.com/nomad/docs/configuration)
  Top-level keys (`datacenter`, `region`, `data_dir`, `bind_addr`, `name`, `advertise`, `ports`) and how a `-config` folder of `.hcl` and `.json` files is merged. Use for: any top-level agent key.
- [`server` block](https://developer.hashicorp.com/nomad/docs/configuration/server)
  `enabled`, `bootstrap_expect` (3 or 5 in production; 1 has no fault tolerance). Use for: server agents.
- [`client` block](https://developer.hashicorp.com/nomad/docs/configuration/client)
  `enabled`, `state_dir`, `options` (`driver.allowlist`, `user.denylist`, `user.checked_drivers`). Use for: client agents.
- [`server_join` block](https://developer.hashicorp.com/nomad/docs/configuration/server_join)
  `retry_join`, `retry_max` (0 = forever), `retry_interval` (default 30s), address formats. Use for: how clients find servers.
- [`raw_exec` driver](https://developer.hashicorp.com/nomad/docs/drivers/raw_exec)
  No isolation; disabled by default; enable with `plugin "raw_exec" { config { enabled = true } }`. The old `driver.raw_exec.enable` client option is deprecated since 0.9. Use for: every job in this folder.
- [`exec` driver](https://developer.hashicorp.com/nomad/docs/drivers/exec)
  Isolated with cgroups and a chroot; Linux and root only. Use for: comparing with `raw_exec`.
- [Nomad source, v1.8.4: `drivers/rawexec/driver.go`](https://github.com/hashicorp/nomad/blob/v1.8.4/drivers/rawexec/driver.go)
  `PluginLoader` reads only `driver.raw_exec.enable` from client options. Use for: proving which legacy key works.
- [Nomad source, v1.8.4: `command/agent/config.go`](https://github.com/hashicorp/nomad/blob/v1.8.4/command/agent/config.go)
  `DevConfig` turns on client and server, sets `bootstrap_expect = 1`, log level DEBUG and `driver.raw_exec.enable = "true"`. Use for: what `-dev` really switches on.
- [`nomad agent` command](https://developer.hashicorp.com/nomad/docs/commands/agent)
  `-dev`, `-bind`, `-config` (file or folder, repeatable), `-log-level`. Use for: reading `entrypoint.sh`.
- [`job` block](https://developer.hashicorp.com/nomad/docs/job-specification/job)
  `datacenters` (default `["*"]`), `type` (`service` default, `batch`, `system`, `sysbatch`), `group`. Use for: the top of any job file.
- [Schedulers](https://developer.hashicorp.com/nomad/docs/concepts/scheduling/schedulers)
  What `service`, `batch`, `system` and `sysbatch` each do, including system jobs landing on nodes that join later. Use for: choosing a job type.
- [`group`](https://developer.hashicorp.com/nomad/docs/job-specification/group), [`restart`](https://developer.hashicorp.com/nomad/docs/job-specification/restart), [`resources`](https://developer.hashicorp.com/nomad/docs/job-specification/resources), [`logs`](https://developer.hashicorp.com/nomad/docs/job-specification/logs)
  The blocks used inside the two job files, with their defaults. Use for: line-by-line reading of a job.
- [`nomad job run`](https://developer.hashicorp.com/nomad/docs/commands/job/run) and [`nomad alloc logs`](https://developer.hashicorp.com/nomad/docs/commands/alloc/logs)
  Submitting jobs (exit 0 / 2 / 1) and reading task logs (`-job`, `-f`, `-stderr`). Use for: the "Do it" steps.
- [Glossary](https://developer.hashicorp.com/nomad/docs/glossary) and [Architecture](https://developer.hashicorp.com/nomad/docs/concepts/architecture)
  Official definitions of job, task group, task, driver, allocation, evaluation, client, server, node. Use for: the course glossary.
- [Nomad releases](https://releases.hashicorp.com/nomad/)
  Every version and platform build (1.8.4 has `linux_amd64` and `linux_arm64`; the newest listed on the 24th of December 2026 is 2.1.1). Use for: picking `NOMAD_VERSION` and `NOMAD_ARCH`.

### Docker
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
  `ARG`, `ENV`, `COPY`, `EXPOSE` (doesn't publish), `HEALTHCHECK` defaults, exec-form `ENTRYPOINT` and PID 1. Use for: reading the Dockerfile.
- [`docker container run`](https://docs.docker.com/reference/cli/docker/container/run/)
  `--privileged`, `--init`, and "A process running as PID 1 inside a container is treated specially by Linux". Use for: PID 1 in containers.
- [Compose file: container specification](https://docs.docker.com/reference/compose-file/container-spec/)
  `privileged`, `cgroup` (`host` / `private`), `hostname`, `networks.ipv4_address`, volume short syntax. Use for: the service attributes in `docker-compose.yml`.
- [Compose file: workload specification](https://docs.docker.com/reference/compose-file/workload-spec/)
  `depends_on` with `condition: service_healthy`, `healthcheck`, `build`. Use for: start-up order.
- [Compose file: services](https://docs.docker.com/reference/compose-file/services/)
  `container_name`, `restart: unless-stopped`. Use for: the rest of a service.

### Shell
- [Bash manual: Pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html)
  "Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell". Use for: why `exec … | tee` doesn't make Nomad PID 1.

## Wisdom (Communities)

- [HashiCorp Discuss: Nomad](https://discuss.hashicorp.com/c/nomad/28)
  The official forum, where HashiCorp staff answer. Use for: "is this config right?" and scheduling questions.
- [hashicorp/nomad GitHub issues](https://github.com/hashicorp/nomad/issues)
  Use for: checking whether odd behaviour is a known bug before asking.
- [jboero/nomados issues](https://github.com/jboero/nomados/issues)
  Use for: questions about the original NomadOS image.

## Gaps

- The Nomad `plugin` block page loaded only partly when fetched; re-read it before teaching driver plugin configuration in depth.
- The Compose `cgroupns` → `cgroup` rename: the docs name only `cgroup`; no source found saying when (or if) `cgroupns` was ever accepted.
- John Boero's "Nomad vs systemd" post (linked from the README) was not fetched in this session, so nothing in the lessons rests on it.
