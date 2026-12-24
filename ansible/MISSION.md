# Mission: Ansible (and the old Puppet Enterprise lab)

> **Draft, to confirm.** An agent inferred this mission from the code in this folder. It is marked `"mission_status": "draft"` in `course.json` until you agree it or rewrite it.

## Why
Configure machines from code you can read and re-run, instead of by hand. Start with your own laptop, then a lab VM. This folder began that journey twice, once with Ansible (an install script and notes on pull mode) and once with a Vagrant lab for Puppet Enterprise, and finished neither.

## Success looks like
- You install Ansible the current way, and can say which `ansible.cfg` a run is using and why.
- You write and run a small playbook against `localhost` in check mode, then for real, and read its output.
- You can explain push mode (`ansible-playbook` from a control node) against pull mode (`ansible-pull` from Git on each node), and pick one for a given job.
- You can read the Oscar lab's `config/` files, say what each line asks Vagrant to build, and decide whether to revive the lab or retire it.

## Constraints
- A Mac on Apple silicon. Ansible comes from Homebrew; Vagrant 2.4 is installed; no VirtualBox.
- Short sessions: one lesson, one win.
- The original files stay as they are: lessons point out what is out of date rather than fixing it.

## Out of scope
- Writing Puppet code. The lab only installs Puppet Enterprise.
- Ansible roles, collections and Galaxy, until a first playbook works.
- Cloud provisioning (Terraform and friends).
