# Mission: NomadOS, Nomad as the init system

> **Draft, to confirm.** An agent inferred this mission from the code in this folder. It hasn't been agreed yet (`mission_status: "draft"` in `course.json`). Correct it, then change the status to `confirmed`.

## Why
See for myself what it means to run HashiCorp Nomad as a machine's only service manager, as in [jboero/nomados](https://github.com/jboero/nomados): bring up a small Nomad cluster on a laptop, and replace the kind of thing a systemd unit does with a Nomad job.

## Success looks like
- I can explain what an init process (PID 1) does, and where Nomad sits in NomadOS and in this Docker version of it.
- I can start the learning environment (dev mode, then the three-node cluster) and see the nodes in the Nomad UI.
- I can read a Nomad agent configuration and say which lines make it a server, a client, or both.
- I can write and run a `batch` job and a `system` job, find their allocations and read their logs.
- I can spot when a config key or Compose attribute is wrong by checking it against the docs, not by guessing.

## Constraints
- A laptop with Docker; no bare metal, QEMU image or cloud account needed.
- Short sessions: one lesson, one win.

## Out of scope
- Building the real QCOW2/VMDK image and the custom kernel (covered in the README, but not taught yet).
- Production Nomad: TLS, ACLs, Consul, multi-region, high availability.
- Kubernetes comparisons.
