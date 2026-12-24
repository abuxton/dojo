# Teaching notes

- UK English. Plain, concrete language, second person.
- This folder was merged in from `abuxton/ansible-dojo` (commit `e73b938`). It is two things: an Ansible start (`install.sh`, `data/ansible.cfg`, `playbooks/notes.md`) and a Vagrant + Oscar lab for Puppet Enterprise (`Vagrantfile`, `config/*.yaml`). There was no playbook.
- Don't change those files. New code for a lesson goes in `exercises/`, named after the lesson (`exercises/0002_local.yml`). Scratch copies go in the repo's `tmp/`.
- Commands in lessons run from `ansible/`. Ansible here comes from Homebrew, so no venv is needed; if a lesson needs Python tools (ansible-lint, say), add a `requirements.txt` and use `.venv/bin/<tool>`.
- The mission is a draft (`mission_status: "draft"`). Confirm it before building on it.

## What was run (24 December 2026, macOS on arm64)

| Command (from `ansible/` unless noted) | Result |
|---|---|
| `ansible --version` | `ansible [core 2.22.1]`, Homebrew `ansible` 15.1.0, Python 3.15.3; config file `~/.ansible.cfg`. A `CryptographyDeprecationWarning` about DSA prints first; harmless. |
| `ANSIBLE_CONFIG=data/ansible.cfg ansible-config dump --only-changed` | `CONFIG_FILE()` = `ansible/data/ansible.cfg`, plus `EDITOR` and `PAGER` from the environment. Also printed deprecation warnings for the `oneline` and `tree` callbacks (removed in core 2.23). |
| `cd data && ansible --version` | `config file = …/ansible/data/ansible.cfg` (current-directory rule). |
| `ansible-config init --disabled > ../tmp/ansible.cfg` | 980 lines, starts `[defaults]`. |
| `ansible -i localhost, -c local localhost -m ansible.builtin.ping` | `SUCCESS`, `"ping": "pong"`. |
| `ansible-playbook -i localhost, -c local exercises/0002_local.yml --syntax-check` | `playbook: exercises/0002_local.yml` |
| `ansible-playbook -i localhost, -c local exercises/0002_local.yml --check --diff` | `ok=3 changed=1`; debug printed `Darwin 27.3, Python 3.15.3`; diff `absent` → `directory`; no folder created. Warned about the discovered interpreter `/opt/homebrew/bin/python3.15`. |
| `ansible-pull --help` | Confirmed `-U`, `-C`, `-d`, `-o`, `--check`, `-i`. |
| Ruby YAML parse of `config/*.yaml` (lesson 0003) | `pe_build.yaml` and `vms.yaml` ok; `roles.yaml` fails at line 15 column 9. |
| `vagrant --version`, `vagrant plugin list` | `Vagrant 2.4.9`, `No plugins installed.` |
| `vagrant validate` | "No usable default provider could be found for your system." Created `ansible/.vagrant/`, which was deleted afterwards. |
| Vagrant Cloud API lookup of `puppetlabs/centos-7.2-64-nocm` | Box still listed: versions 1.0.1 and 1.0.0, VirtualBox and VMware providers, architecture "unknown". |
| `gh api repos/oscar-stack/...` | Oscar not archived, last push 2020-02-27; `vagrant-pe_build` last push 2021-01-12. |

**Not run:** `install.sh` (uses `sudo`); the exercise playbook without `--check`; `ansible-pull` itself; `vagrant up`, `vagrant plugin install oscar`, or anything needing VirtualBox, a box download or a PE tarball. VirtualBox isn't installed.

## Known issues in the code

- `install.sh`: shebang `#! /usr/bin` is a directory, not an interpreter. Uses `easy_install`, which setuptools says is deprecated ("Do not use it"), and `sudo pip`.
- `data/ansible.cfg`, `playbooks/notes.md`, `README.md`: links to `docs.ansible.com/ansible/intro_*.html` and `playbooks_intro.html` now return 404 (pages moved under `docs.ansible.com/projects/ansible/latest/`). The README's `github.com/mitchellh/vagrant` redirects to `hashicorp/vagrant`.
- `config/roles.yaml` line 15: the flow mapping `{type: shell, inline: "…"` is missing its closing `}`, so the file doesn't parse.
- `config/roles.yaml`: the `pe-puppet-agent` role isn't used by any VM in `vms.yaml`, and its `master: master.b.dnc.example` doesn't match the only VM's name, `master`. Its `pe_bootstrap` has no `role`; `:agent` is deprecated since PE 2015.2.0 per vagrant-pe_build.
- `config/pe_build.yaml`: PE 2016.1.2, a 2016 release; its support status was not checked against Puppet's lifecycle page. `config/vms.yaml`: CentOS 7.2 box; CentOS Linux 7 reached end of life on 30 June 2024.
- README says to put the PE `.tgz` in the repo root; vagrant-pe_build's README says the staging area defaults to `~/.vagrant/pe_builds` (or set `download_root`). Check before running.
- `.gitignore` is empty: neither the PE tarball nor `.vagrant/` is ignored, though the README says not to commit the tarball.
- Oscar and its plugins haven't been pushed to since 2019–2021 and don't state Vagrant 2.4 compatibility. The host here is arm64, and the box's architecture is "unknown".
