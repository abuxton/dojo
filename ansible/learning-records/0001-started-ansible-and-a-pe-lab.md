# Prior knowledge: an Ansible start and a Puppet Enterprise lab, both unfinished

The folder shows an install of Ansible with `sudo easy_install pip` and `sudo pip install ansible` (`install.sh`), an empty `ansible.cfg` pointing at the docs, and a note that Ansible can work in pull mode from Git. There is no playbook. Separately it holds a working-looking Oscar/Vagrant config for a Puppet Enterprise 2016.1.2 master on CentOS 7.2, which shows you can read Vagrant and YAML config and knew Puppet Enterprise's install flow.

**Evidence:** `install.sh`, `data/ansible.cfg`, `playbooks/notes.md`, `Vagrantfile` and `config/*.yaml`, merged in from `abuxton/ansible-dojo` (commit `e73b938`). The code dates from around 2016, so its install methods and links are out of date.

**Implications:** start from a modern install and the first playbook, not from inventory or roles. Treat the lab as something to read and assess before anyone tries to run it.
