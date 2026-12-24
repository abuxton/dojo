# Teaching notes

- UK English. Plain, concrete language, second person.
- The learning code (Dockerfile, Compose file, `entrypoint.sh`, `config/`, `jobs/`) is the record of what was generated. Lessons quote it and never change it; known faults are flagged in lesson notes and listed below.
- "Your turn" steps work on a scratch copy in the repo's `tmp/` folder (`cp -R nomados tmp/nomados-copy`), never on the originals.
- Lesson commands run from the `nomados/` folder unless they say otherwise.
- New code a lesson needs lives in `exercises/`, named after the lesson.

## What the agent ran, and what it couldn't (24th of December 2026)

The host has Docker 29 and Docker Compose v5.7.0; Nomad isn't installed, and the Docker daemon wasn't running, so nothing was built or started.

| Command | Result |
|---|---|
| `docker compose -f nomados/docker-compose.yml config` | **Fails**: `services.nomad-client-1.cgroupns false schema` |
| Same, on a scratch copy in `tmp/` with `cgroupns:` changed to `cgroup:` | Passes (exit 0) |
| `bash -n entrypoint.sh` and `shellcheck entrypoint.sh` | Clean |
| `python3 -m json.tool config/init.json` | Valid JSON |
| `bash exercises/0002_exec_in_pipeline.sh` | Shows the line after `exec … \| cat` still runs |
| `curl` of the Nomad 1.8.4 release index | `linux_amd64` and `linux_arm64` zips both exist |
| Read Nomad v1.8.4 source (`drivers/rawexec/driver.go`, `command/agent/config.go`) | `raw_exec` reads only `driver.raw_exec.enable`; `-dev` sets it to `"true"` |

**Not run, the learner must run these themselves:** `docker build`, `docker run` (dev mode), `docker compose up`, every `nomad` command inside the containers, and the Nomad UI. The lessons say what to expect, and say where that expectation is untested.

## Known issues in the code

Don't fix these unless asked. Each is flagged in the lesson that covers the file.

1. **`docker-compose.yml`: `cgroupns: host` is not a Compose attribute.** The Compose specification calls it `cgroup` (`host` or `private`). `docker compose config` rejects the file, so `docker compose up` won't start. (Lesson 0001.)
2. **`config/nomad-client.hcl`: `"raw_exec.enable" = "1"` does nothing.** Nomad 1.8.4 reads only the legacy key `driver.raw_exec.enable`, and that key is deprecated since 0.9 in favour of `plugin "raw_exec" { config { enabled = true } }`. `raw_exec` is disabled by default, so on the cluster's two clients both example jobs should fail to place. Dev mode is unaffected, because `-dev` enables `raw_exec` itself. Untested here. (Lessons 0002 and 0003.)
3. **`entrypoint.sh`: `exec nomad agent … 2>&1 | tee …` doesn't make Nomad PID 1.** Each part of a pipeline runs in its own subshell, so `exec` replaces that subshell; bash stays PID 1. A PID 1 "ignores any signal with the default action", so `docker stop` will probably wait for its timeout. The comments (and the README's "Nomad = PID1") overstate it. (Lesson 0002.)
4. **NomadOS itself doesn't make Nomad PID 1 either.** Upstream `nomadinit.c` is PID 1; it starts `nomad agent -dev … &` in the background and loops on `wait()`. (Lesson 0001.)
5. **`Dockerfile`: CPU architecture is hard-coded.** `NOMAD_ARCH=linux_amd64` and the CNI download URL is `linux-amd64`. On Apple silicon the base image is arm64; pass `--build-arg NOMAD_ARCH=linux_arm64` (the CNI URL can't be changed without editing the file). Untested here. (Lesson 0001.)
6. **`NOMAD_VERSION=1.8.4` is old.** The release index lists 2.1.1 as newest on the 24th of December 2026. Fine for learning, but check the docs for your version.
7. **`NOMAD_NODE_NAME` is only used to set the container hostname.** Nomad's `name` defaults to the hostname, so it works out, but the variable is never passed to Nomad directly. (Lesson 0002.)
8. **`config/init.json` isn't used by anything.** The Dockerfile doesn't copy it. It's a copy of upstream with `retry_join` changed and two `_comment` keys added. (Lesson 0002.)
9. **README dev-mode logs one-liner calls `python3`,** which the image doesn't install. `nomad alloc logs -job hello-world say-hello` does the same job. (Lesson 0003.)
10. **README "Converting systemd Units" and `config/extlinux.conf`** refer to files in the upstream repo, not in this folder.
11. **Copyright headers** say "Copyright (c) HashiCorp, Inc." with an MPL-2.0 licence line; that came from the generator, not from HashiCorp.
