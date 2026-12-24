# Ansible and Oscar Resources

## Knowledge

- [Ansible docs: Installing Ansible](https://docs.ansible.com/projects/ansible/latest/installation_guide/intro_installation.html)
  The current install guide: `pipx install --include-deps ansible` or `python3 -m pip install --user ansible`, and the `ansible` vs `ansible-core` packages. Use for: replacing `install.sh`.
- [Ansible docs: Ansible configuration settings](https://docs.ansible.com/projects/ansible/latest/reference_appendices/config.html)
  The order Ansible looks for `ansible.cfg`, the world-writable directory rule, `ansible-config init --disabled`, and every setting. Use for: anything in `data/ansible.cfg`.
- [Ansible docs: Ansible concepts](https://docs.ansible.com/projects/ansible/latest/getting_started/basic_concepts.html)
  Short definitions of control node, managed node, inventory, play, task and module. Use for: the glossary.
- [Ansible docs: Ansible playbooks](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_intro.html)
  What a playbook, play and task are, and the verification options (`--check`, `--diff`, `--syntax-check`, ansible-lint). Use for: the first playbook. **Primary source** for lesson 0002.
- [Ansible docs: Validating tasks, check mode and diff mode](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html)
  What `--check` and `--diff` do and don't do. Use for: dry runs.
- [Ansible docs: ansible-pull](https://docs.ansible.com/projects/ansible/latest/cli/ansible-pull.html)
  The pull-mode command: `-U`, `-C`, `-d`, `-o`, how it picks `local.yml`. Use for: `playbooks/notes.md`.
- [Ansible docs: local connection plugin](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/local_connection.html)
  Running tasks on the controller itself. Use for: `-c local`.
- [Ansible docs: How to build your inventory](https://docs.ansible.com/projects/ansible/latest/inventory_guide/intro_inventory.html)
  Inventory files, the default `/etc/ansible/hosts`, `ansible_connection=local`. Use for: the next step after `-i localhost,`.
- [setuptools: Easy Install (deprecated)](https://setuptools.pypa.io/en/latest/deprecated/easy_install.html)
  "Easy Install is deprecated. Do not use it. Instead use pip." Use for: why `install.sh` is out of date.
- [pipx](https://pipx.pypa.io/stable/)
  Installs Python applications each in its own virtual environment. Use for: installing Ansible without touching system Python.
- [Vagrant docs: Vagrantfile](https://developer.hashicorp.com/vagrant/docs/vagrantfile) and [configuration version](https://developer.hashicorp.com/vagrant/docs/vagrantfile/version)
  A Vagrantfile is Ruby; what `Vagrant.configure('2')` means. Use for: the `Vagrantfile`.
- [Vagrant docs: Plugin usage](https://developer.hashicorp.com/vagrant/docs/plugins/usage)
  `vagrant plugin install` and `list`, and the warning about third-party plugins. Use for: installing Oscar.
- [Vagrant docs: VirtualBox provider](https://developer.hashicorp.com/vagrant/docs/providers/virtualbox) and [its configuration](https://developer.hashicorp.com/vagrant/docs/providers/virtualbox/configuration)
  VirtualBox must be installed separately; supported versions; `customize` with `modifyvm` and `:id`. Use for: `roles.yaml`'s provider block.
- [oscar-stack/oscar](https://github.com/oscar-stack/oscar)
  Oscar's README: what it is, `vagrant plugin install oscar`, the `config/` layout. Use for: lesson 0003. **Primary source** for lesson 0003.
- [oscar-stack/vagrant-pe_build](https://github.com/oscar-stack/vagrant-pe_build)
  The `pe_bootstrap` provisioner, its `role` and `master` options, and where it looks for the installer tarball. Use for: `pe_build.yaml` and `roles.yaml`.
- [oscar-stack/vagrant-hosts](https://github.com/oscar-stack/vagrant-hosts) and [oscar-stack/vagrant-auto_network](https://github.com/oscar-stack/vagrant-auto_network)
  The `hosts` provisioner and `sync_hosts`; automatic private IPs from a `10.20.1.2/24` pool. Use for: the network and hosts lines in `roles.yaml`.
- [Red Hat: CentOS Linux end of life](https://www.redhat.com/en/topics/linux/centos-linux-eol)
  "CentOS Linux 7 reached end of life (EOL) on June 30, 2024." Use for: the lab's base box.

## Wisdom (Communities)

- [The Ansible Community forum](https://forum.ansible.com/)
  The project's own forum. Use for: "is this the right way?" playbook questions, and when people choose `ansible-pull`.

## Gaps

- No current, maintained replacement for Oscar was found. Before reviving the lab, look for one (or decide to build the lab with plain Vagrant provisioners, or with Ansible).
- The Oscar plugins don't state which Vagrant 2.4 versions they work with.
