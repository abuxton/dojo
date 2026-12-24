# Ansible Dojo 🥋

A short course built from this folder's two unfinished starts: an Ansible install with notes on pull mode, and a Vagrant + [Oscar](https://github.com/oscar-stack/oscar) lab for Puppet Enterprise. The lessons install Ansible the current way, write the playbook the folder never had, and read the lab closely enough to decide whether to revive it. Why it exists: [MISSION.md](MISSION.md) (a **draft**, to confirm).

Made with the `teach` skill: lessons are HTML pages in [`lessons/`](lessons/). The original files are left as they were; new code lives in [`exercises/`](exercises/). Every course in the repo is on the [board](../index.html).

---

## Prerequisites

| Thing | Notes |
|---|---|
| **Ansible** | `pipx install --include-deps ansible`, or Homebrew. Lessons were checked with `ansible [core 2.22.1]`. Don't run `install.sh` (lesson 0001 says why). |
| **Ruby** | Only to parse the Oscar YAML in lesson 0003. macOS and most Linux systems have one. |
| **Vagrant** | Optional, for lesson 0003's look-around. Checked with 2.4.9. |
| **VirtualBox, the Oscar plugin, a PE 2016.1.2 tarball** | Only to actually boot the lab. Not installed here, and not needed for any lesson. |

---

## Quick start

Everything runs from this folder:

```bash
cd ansible/
ansible --version
ansible-playbook -i localhost, -c local exercises/0002_local.yml --check --diff
open lessons/0001-install-ansible-and-find-its-config.html
```

`--check` predicts changes without making any. Scratch files go in the repo's git-ignored `../tmp/`.

---

## Curriculum

| Lesson | Topic | Files it covers | One-liner to run |
|---|---|---|---|
| [0001](lessons/0001-install-ansible-and-find-its-config.html) | Install Ansible, and find its config | [`install.sh`](install.sh), [`data/ansible.cfg`](data/ansible.cfg) | `ANSIBLE_CONFIG=data/ansible.cfg ansible-config dump --only-changed` |
| [0002](lessons/0002-push-pull-and-a-first-playbook.html) | Push, pull, and a first playbook | [`playbooks/notes.md`](playbooks/notes.md), [`exercises/0002_local.yml`](exercises/0002_local.yml) | `ansible-playbook -i localhost, -c local exercises/0002_local.yml --check --diff` |
| [0003](lessons/0003-read-the-oscar-lab.html) | Read the Oscar lab before you run it | [`Vagrantfile`](Vagrantfile), [`config/vms.yaml`](config/vms.yaml), [`config/roles.yaml`](config/roles.yaml), [`config/pe_build.yaml`](config/pe_build.yaml) | `vagrant plugin list` |

Next up, once the mission is confirmed: an inventory file and a playbook against a second machine, or the lab rebuilt as a plain Vagrantfile with an Ansible provisioner.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and a community |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [Ansible and the Oscar lab](reference/ansible-and-oscar.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run here, and known issues in the code |
| [`exercises/`](exercises/) | New code the lessons use |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## The original README

Kept as it was. Some of its links are out of date; see [NOTES.md](NOTES.md#known-issues-in-the-code).

Ansible Dojo
------------

This repo is for simple purposes of learning Ansible and ansible functionality.

#Install

Installing Ansible, OSX for my needs http://docs.ansible.com/ansible/intro_installation.html#latest-releases-via-pip


Oscar Puppet Enterprise
----------------------------

## Dependancies
To make best use of this lab you will need Vagrant and the Oscar related plugins

### Vagrant
https://www.vagrantup.com/
https://github.com/mitchellh/vagrant

### Oscar
https://github.com/oscar-stack/oscar

### Puppet Enterprise
You'll need a extraction tarball of Puppet Enterprise from Puppet.com.
Unce you have the .tgz in the root of the repo(no do not commit it to git) you need to updated config/pe_build.yml with the version number from the .tgz name.

##Usage

This repository is provided as a Vagrant managed Puppet Enterprise server and agent for Lab work.

Once you have cloned the repository locally simply run `vagrant up`


###Author

Central Delivery Enablement Platform (CDEP)

