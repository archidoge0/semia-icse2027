---
name: ansible
description: "Infrastructure automation with Ansible. Use for server provisioning, configuration management, application deployment, and multi-host orchestration. Includes playbooks for OpenClaw VPS setup, security hardening, and common server configurations."
metadata: {"openclaw":{"requires":{"bins":["ansible","ansible-playbook"]},"install":[{"id":"ansible","kind":"pip","package":"ansible","bins":["ansible","ansible-playbook"],"label":"Install Ansible (pip)"}]}}
---

# Ansible Skill

Infrastructure as Code automation for server provisioning, configuration management, and orchestration.

## Quick Start

### Prerequisites

```bash
# Install Ansible
pip install ansible

# Or on macOS
brew install ansible

# Verify
ansible --version
```

### Run Your First Playbook

```bash
# Test connection
ansible all -i inventory/hosts.yml -m ping

# Run playbook
ansible-playbook -i inventory/hosts.yml playbooks/site.yml

# Dry run (check mode)
ansible-playbook -i inventory/hosts.yml playbooks/site.yml --check

# With specific tags
ansible-playbook -i inventory/hosts.yml playbooks/site.yml --tags "security,nodejs"
```

## Directory Structure

```
skills/ansible/
├── SKILL.md              # This file
├── inventory/            # Host inventories
│   ├── hosts.yml         # Main inventory
│   └── group_vars/       # Group variables
├── playbooks/            # Runnable playbooks
│   ├── site.yml          # Master playbook
│   ├── openclaw-vps.yml  # OpenClaw VPS setup
│   └── security.yml      # Security hardening
├── roles/                # Reusable roles
│   ├── common/           # Base system setup
│   ├── security/         # Hardening (SSH, fail2ban, UFW)
│   ├── nodejs/           # Node.js installation
│   └── openclaw/         # OpenClaw installation
└── references/           # Documentation
    ├── best-practices.md
    ├── modules-cheatsheet.md
    └── troubleshooting.md
```

## Core Concepts

### Inventory

Define your hosts in `inventory/hosts.yml`:

```yaml
all:
  children:
    vps:
      hosts:
        eva:
          ansible_host: 217.13.104.208
          ansible_user: root
          ansible_ssh_pass: "{{ vault_eva_password }}"
        plane:
          ansible_host: 217.13.104.99
          ansible_user: asdbot
          ansible_ssh_private_key_file: ~/.ssh/id_ed25519_plane
    
    openclaw:
      hosts:
        eva:
```

### Playbooks

Entry points for automation:

```yaml
# playbooks/site.yml - Master playbook
---
- name: Configure all servers
  hosts: all
  become: yes
  roles:
    - common
    - security

- name: Setup OpenClaw servers
  hosts: openclaw
  become: yes
  roles:
    - nodejs
    - openclaw
```

### Roles

Reusable, modular configurations:

```yaml
# roles/common/tasks/main.yml
---
- name: Update apt cache
  ansible.builtin.apt:
    update_cache: yes
    cache_valid_time: 3600
  when: ansible_os_family == "Debian"

- name: Install essential packages
  ansible.builtin.apt:
    name:
      - curl
      - wget
      - git
      - htop
      - vim
      - unzip
    state: present
```

## Included Roles

### 1. common
Base system configuration:
- System updates
- Essential packages
- Timezone configuration
- User creation with SSH keys

### 2. security
Hardening following CIS benchmarks:
- SSH hardening (key-only, no root)
- fail2ban for brute-force protection
- UFW firewall configuration
- Automatic security updates

### 3. nodejs
Node.js installation via NodeSource:
- Configurable version (default: 22.x LTS)
- npm global packages
- pm2 process manager (optional)

### 4. openclaw
Complete OpenClaw setup:
- Node.js (via nodejs role)
- OpenClaw npm installation
- Systemd service
- Configuration file setup

## Usage Patterns

### Pattern 1: New VPS Setup (OpenClaw)

```bash
# 1. Add host to inventory
cat >> inventory/hosts.yml << 'EOF'
        newserver:
          ansible_host: 1.2.3.4
          ansible_user: root
          ansible_ssh_pass: "initial_password"
          deploy_user: asdbot
          deploy_ssh_pubkey: "ssh-ed25519 AAAA... asdbot"
EOF

# 2. Run OpenClaw playbook
ansible-playbook -i inventory/hosts.yml playbooks/openclaw-vps.yml \
  --limit newserver \
  --ask-vault-pass

# 3. After initial setup, update inventory to use key auth
# ansible_user: asdbot
# ansible_ssh_private_key_file: ~/.ssh/id_ed25519
```

### Pattern 2: Security Hardening Only

```bash
ansible-playbook -i inventory/hosts.yml playbooks/security.yml \
  --limit production \
  --tags "ssh,firewall"
```

### Pattern 3: Rolling Updates

```bash
# Update one server at a time
ansible-playbook -i inventory/hosts.yml playbooks/update.yml \
  --serial 1
```

### Pattern 4: Ad-hoc Commands

```bash
# Check disk space on all servers
ansible all -i inventory/hosts.yml -m shell -a "df -h"

# Restart service
ansible openclaw -i inventory/hosts.yml -m systemd -a "name=openclaw state=restarted"

# Copy file
ansible all -i inventory/hosts.yml -m copy -a "src=./file.txt dest=/tmp/"
```

## Variables & Secrets

### Group Variables

```yaml
# inventory/group_vars/all.yml
---
timezone: Europe/Budapest
deploy_user: asdbot
ssh_port: 22

# Security
security_ssh_password_auth: false
security_ssh_permit_root: false
security_fail2ban_enabled: true
security_ufw_enabled: true
security_ufw_allowed_ports:
  - 22
  - 80
  - 443

# Node.js
nodejs_version: "22.x"
```

### Vault for Secrets

```bash
# Create encrypted vars file
ansible-vault create inventory/group_vars/all/vault.yml

# Edit encrypted file
ansible-vault edit inventory/group_vars/all/vault.yml

# Run with vault
ansible-playbook site.yml --ask-vault-pass

# Or use vault password file
ansible-playbook site.yml --vault-password-file ~/.vault_pass
```

Vault file structure:
```yaml
# inventory/group_vars/all/vault.yml
---
vault_eva_password: "y8UGHR1qH"
vault_deploy_ssh_key: |
  -----BEGIN OPENSSH PRIVATE KEY-----
  ...
  -----END OPENSSH PRIVATE KEY-----
```

## Common Modules

| Module | Purpose | Example |
|--------|---------|---------|
| `apt` | Package management (Debian) | `apt: name=nginx state=present` |
| `yum` | Package management (RHEL) | `yum: name=nginx state=present` |
| `copy` | Copy files | `copy: src=file dest=/path/` |
| `template` | Template files (Jinja2) | `template: src=nginx.conf.j2 dest=/etc/nginx/nginx.conf` |
| `file` | File/directory management | `file: path=/dir state=directory mode=0755` |
| `user` | User management | `user: name=asdbot groups=sudo shell=/bin/bash` |
| `authorized_key` | SSH keys | `authorized_key: user=asdbot key="{{ ssh_key }}"` |
| `systemd` | Service management | `systemd: name=nginx state=started enabled=yes` |
| `ufw` | Firewall (Ubuntu) | `ufw: rule=allow port=22 proto=tcp` |
| `lineinfile` | Edit single line | `lineinfile: path=/etc/ssh/sshd_config regexp='^PermitRootLogin' line='PermitRootLogin no'` |
| `git` | Clone repos | `git: repo=https://github.com/x/y.git dest=/opt/y` |
| `npm` | npm packages | `npm: name=openclaw global=yes` |
| `command` | Run command | `command: /opt/script.sh` |
| `shell` | Run shell command | `shell: cat /etc/passwd \| grep root` |

## Best Practices

### 1. Always Name Tasks
```yaml
# Good
- name: Install nginx web server
  apt:
    name: nginx
    state: present

# Bad
- apt: name=nginx
```

### 2. Use FQCN (Fully Qualified Collection Names)
```yaml
# Good
- ansible.builtin.apt:
    name: nginx

# Acceptable but less clear
- apt:
    name: nginx
```

### 3. Explicit State
```yaml
# Good - explicit state
- ansible.builtin.apt:
    name: nginx
    state: present

# Bad - implicit state
- ansible.builtin.apt:
    name: nginx
```

### 4. Idempotency
Write tasks that can run multiple times safely:
```yaml
# Good - idempotent
- name: Ensure config line exists
  ansible.builtin.lineinfile:
    path: /etc/ssh/sshd_config
    regexp: '^PasswordAuthentication'
    line: 'PasswordAuthentication no'

# Bad - not idempotent
- name: Add config line
  ansible.builtin.shell: echo "PasswordAuthentication no" >> /etc/ssh/sshd_config
```

### 5. Use Handlers for Restarts
```yaml
# tasks/main.yml
- name: Update SSH config
  ansible.builtin.template:
    src: sshd_config.j2
    dest: /etc/ssh/sshd_config
  notify: Restart SSH

# handlers/main.yml
- name: Restart SSH
  ansible.builtin.systemd:
    name: sshd
    state: restarted
```

### 6. Tags for Selective Runs
```yaml
- name: Security tasks
  ansible.builtin.include_tasks: security.yml
  tags: [security, hardening]

- name: App deployment
  ansible.builtin.include_tasks: deploy.yml
  tags: [deploy, app]
```

## Troubleshooting

### Connection Issues

```bash
# Test SSH connection manually
ssh -v user@host

# Debug Ansible connection
ansible host -i inventory -m ping -vvv

# Check inventory parsing
ansible-inventory -i inventory --list
```

### Common Errors

**"Permission denied"**
- Check SSH key permissions: `chmod 600 ~/.ssh/id_*`
- Verify user has sudo access
- Add `become: yes` to playbook

**"Host key verification failed"**
- Add to ansible.cfg: `host_key_checking = False`
- Or add host key: `ssh-keyscan -H host >> ~/.ssh/known_hosts`

**"Module not found"**
- Use FQCN: `ansible.builtin.apt` instead of `apt`
- Install collection: `ansible-galaxy collection install community.general`

### Debugging Playbooks

```bash
# Verbose output
ansible-playbook site.yml -v    # Basic
ansible-playbook site.yml -vv   # More
ansible-playbook site.yml -vvv  # Maximum

# Step through tasks
ansible-playbook site.yml --step

# Start at specific task
ansible-playbook site.yml --start-at-task="Install nginx"

# Check mode (dry run)
ansible-playbook site.yml --check --diff
```

## Integration with OpenClaw

### From OpenClaw Agent

```bash
# Run playbook via exec tool
exec command="ansible-playbook -i skills/ansible/inventory/hosts.yml skills/ansible/playbooks/openclaw-vps.yml --limit eva"

# Ad-hoc command
exec command="ansible eva -i skills/ansible/inventory/hosts.yml -m shell -a 'systemctl status openclaw'"
```

### Storing Credentials

Use OpenClaw's Vaultwarden integration:
```bash
# Get password from vault cache
PASSWORD=$(.secrets/get-secret.sh "VPS - Eva")

# Use in ansible (not recommended - use ansible-vault instead)
ansible-playbook site.yml -e "ansible_ssh_pass=$PASSWORD"
```

Better: Store in Ansible Vault and use `--ask-vault-pass`.

## References

- `references/best-practices.md` - Detailed best practices guide
- `references/modules-cheatsheet.md` - Common modules quick reference
- `references/troubleshooting.md` - Extended troubleshooting guide

## External Resources

- [Ansible Documentation](https://docs.ansible.com/)
- [Ansible Galaxy](https://galaxy.ansible.com/) - Community roles
- [geerlingguy roles](https://github.com/geerlingguy?tab=repositories&q=ansible-role) - High quality roles
- [Ansible for DevOps](https://www.ansiblefordevops.com/) - Book by Jeff Geerling

## [Additional Markdown]

### references/best-practices.md

# Ansible Best Practices

## Directory Layout

```
production/                # Production inventory
staging/                   # Staging inventory
group_vars/
   all.yml                 # Variables for all groups
   webservers.yml          # Variables for webservers group
host_vars/
   hostname1.yml           # Variables for specific host
roles/
   common/                 # Role: common tasks
   webservers/             # Role: webserver setup
site.yml                   # Master playbook
webservers.yml             # Webserver playbook
```

## Naming Conventions

### Files
- Use `.yml` extension (not `.yaml`)
- Lowercase with hyphens: `web-servers.yml`
- Playbooks: descriptive action names: `deploy-app.yml`, `setup-database.yml`

### Variables
- Prefix role variables with role name: `nginx_port`, `nodejs_version`
- Use snake_case: `deploy_user`, `ssh_port`
- Boolean variables: use `_enabled` suffix: `firewall_enabled`

### Tasks
- Always use `name:` - descriptive, starts with verb
- Good: `name: Install nginx web server`
- Bad: `name: nginx` or no name at all

## Idempotency

Every task should be safe to run multiple times:

```yaml
# ✅ Good - idempotent
- name: Ensure nginx is installed
  ansible.builtin.apt:
    name: nginx
    state: present

# ❌ Bad - not idempotent
- name: Install nginx
  ansible.builtin.shell: apt-get install nginx
```

## Use Handlers

Don't restart services inline:

```yaml
# ✅ Good - use handlers
- name: Update SSH config
  ansible.builtin.template:
    src: sshd_config.j2
    dest: /etc/ssh/sshd_config
  notify: Restart SSH

# handlers/main.yml
- name: Restart SSH
  ansible.builtin.systemd:
    name: sshd
    state: restarted

# ❌ Bad - inline restart
- name: Update SSH config
  ansible.builtin.template:
    src: sshd_config.j2
    dest: /etc/ssh/sshd_config

- name: Restart SSH
  ansible.builtin.systemd:
    name: sshd
    state: restarted
```

## Use FQCN

Always use Fully Qualified Collection Names:

```yaml
# ✅ Good
- ansible.builtin.apt:
    name: nginx

# ⚠️ Acceptable but less clear
- apt:
    name: nginx
```

## Explicit State

Always specify state:

```yaml
# ✅ Good
- ansible.builtin.apt:
    name: nginx
    state: present

# ⚠️ Implicit (depends on module default)
- ansible.builtin.apt:
    name: nginx
```

## Variables

### Priority (highest to lowest)
1. Extra vars (`-e "var=value"`)
2. Task vars
3. Block vars
4. Role vars
5. Play vars
6. Host vars
7. Group vars
8. Role defaults

### Secrets with Vault

```bash
# Create encrypted file
ansible-vault create group_vars/all/vault.yml

# Structure: prefix vault variables
vault_db_password: "secret123"
vault_api_key: "key123"

# Reference in vars file
db_password: "{{ vault_db_password }}"
api_key: "{{ vault_api_key }}"
```

## Tags

Use tags for selective execution:

```yaml
- name: Install packages
  ansible.builtin.apt:
    name: nginx
  tags: [packages, nginx]

- name: Configure nginx
  ansible.builtin.template:
    src: nginx.conf.j2
    dest: /etc/nginx/nginx.conf
  tags: [config, nginx]
```

```bash
# Run only tagged tasks
ansible-playbook site.yml --tags "config"

# Skip tagged tasks
ansible-playbook site.yml --skip-tags "packages"
```

## Error Handling

### Ignore Errors (carefully)
```yaml
- name: Check if service exists
  ansible.builtin.command: systemctl status myservice
  register: service_status
  failed_when: false
  changed_when: false
```

### Block/Rescue/Always
```yaml
- name: Handle potential failure
  block:
    - name: Try risky operation
      ansible.builtin.command: /opt/risky-script.sh
  rescue:
    - name: Handle failure
      ansible.builtin.debug:
        msg: "Operation failed, cleaning up..."
  always:
    - name: Always run this
      ansible.builtin.debug:
        msg: "Cleanup complete"
```

## Performance

### Gather Facts Selectively
```yaml
- hosts: all
  gather_facts: no  # Skip if not needed
  
- hosts: all
  gather_subset:
    - network
    - hardware
```

### Async for Long Tasks
```yaml
- name: Long running task
  ansible.builtin.command: /opt/long-script.sh
  async: 3600  # Max runtime
  poll: 0      # Don't wait
  register: long_task

- name: Check on long task
  ansible.builtin.async_status:
    jid: "{{ long_task.ansible_job_id }}"
  register: job_result
  until: job_result.finished
  retries: 30
  delay: 60
```

### Limit Parallelism
```yaml
- hosts: all
  serial: 5  # 5 hosts at a time
  
- hosts: all
  serial: "25%"  # 25% of hosts at a time
```

## Testing

### Syntax Check
```bash
ansible-playbook site.yml --syntax-check
```

### Check Mode (Dry Run)
```bash
ansible-playbook site.yml --check --diff
```

### Lint
```bash
ansible-lint site.yml
```

## Security

1. **Never commit secrets** - Use ansible-vault
2. **Limit sudo** - Use `become` only when needed
3. **Secure connections** - Use SSH keys, not passwords
4. **Audit changes** - Use `--diff` to see what changed
5. **Minimize permissions** - Principle of least privilege

### references/modules-cheatsheet.md

# Ansible Modules Cheatsheet

## Package Management

### apt (Debian/Ubuntu)
```yaml
# Install package
- ansible.builtin.apt:
    name: nginx
    state: present

# Install multiple packages
- ansible.builtin.apt:
    name:
      - nginx
      - curl
      - git
    state: present

# Install specific version
- ansible.builtin.apt:
    name: nginx=1.18.0-0ubuntu1
    state: present

# Remove package
- ansible.builtin.apt:
    name: nginx
    state: absent

# Update cache
- ansible.builtin.apt:
    update_cache: yes
    cache_valid_time: 3600

# Upgrade all packages
- ansible.builtin.apt:
    upgrade: safe  # or: full, dist
```

### yum/dnf (RHEL/CentOS)
```yaml
- ansible.builtin.yum:
    name: nginx
    state: present

- ansible.builtin.dnf:
    name: nginx
    state: present
```

## Files & Directories

### file
```yaml
# Create directory
- ansible.builtin.file:
    path: /opt/myapp
    state: directory
    owner: www-data
    group: www-data
    mode: '0755'

# Create symlink
- ansible.builtin.file:
    src: /opt/myapp/current
    dest: /var/www/html
    state: link

# Delete file/directory
- ansible.builtin.file:
    path: /tmp/garbage
    state: absent

# Touch file
- ansible.builtin.file:
    path: /opt/myapp/.deployed
    state: touch
    mode: '0644'
```

### copy
```yaml
# Copy file
- ansible.builtin.copy:
    src: files/nginx.conf
    dest: /etc/nginx/nginx.conf
    owner: root
    group: root
    mode: '0644'
    backup: yes

# Copy content directly
- ansible.builtin.copy:
    content: |
      server {
        listen 80;
      }
    dest: /etc/nginx/conf.d/default.conf
```

### template
```yaml
- ansible.builtin.template:
    src: nginx.conf.j2
    dest: /etc/nginx/nginx.conf
    owner: root
    mode: '0644'
    validate: 'nginx -t -c %s'
```

### lineinfile
```yaml
# Ensure line exists
- ansible.builtin.lineinfile:
    path: /etc/ssh/sshd_config
    regexp: '^PermitRootLogin'
    line: 'PermitRootLogin no'

# Add line if not exists
- ansible.builtin.lineinfile:
    path: /etc/hosts
    line: '192.168.1.100 myserver'
    state: present

# Remove line
- ansible.builtin.lineinfile:
    path: /etc/crontab
    regexp: '^.*/opt/oldscript.sh.*$'
    state: absent
```

### blockinfile
```yaml
- ansible.builtin.blockinfile:
    path: /etc/ssh/sshd_config
    block: |
      Match User deploy
        PasswordAuthentication no
        PubkeyAuthentication yes
    marker: "# {mark} ANSIBLE MANAGED - deploy user"
```

## Users & Groups

### user
```yaml
# Create user
- ansible.builtin.user:
    name: deploy
    groups: [sudo, docker]
    shell: /bin/bash
    create_home: yes

# Remove user
- ansible.builtin.user:
    name: olduser
    state: absent
    remove: yes  # Remove home directory
```

### group
```yaml
- ansible.builtin.group:
    name: developers
    state: present
```

### authorized_key
```yaml
- ansible.posix.authorized_key:
    user: deploy
    key: "{{ lookup('file', '~/.ssh/id_ed25519.pub') }}"
    state: present
    exclusive: no  # Don't remove other keys
```

## Services

### systemd
```yaml
# Start and enable service
- ansible.builtin.systemd:
    name: nginx
    state: started
    enabled: yes

# Restart service
- ansible.builtin.systemd:
    name: nginx
    state: restarted

# Reload systemd daemon
- ansible.builtin.systemd:
    daemon_reload: yes
```

### service (generic)
```yaml
- ansible.builtin.service:
    name: nginx
    state: started
    enabled: yes
```

## Commands

### command
```yaml
# Simple command
- ansible.builtin.command: /opt/script.sh

# With arguments
- ansible.builtin.command:
    cmd: /opt/script.sh --option value
    chdir: /opt
    creates: /opt/.done  # Skip if file exists
```

### shell
```yaml
# Pipe and redirects
- ansible.builtin.shell: cat /etc/passwd | grep deploy > /tmp/user.txt

# With environment
- ansible.builtin.shell: echo $MY_VAR
  environment:
    MY_VAR: "hello"
```

### script
```yaml
# Run local script on remote
- ansible.builtin.script: scripts/setup.sh
  args:
    creates: /opt/.setup-done
```

## Git

```yaml
- ansible.builtin.git:
    repo: https://github.com/user/repo.git
    dest: /opt/myapp
    version: main  # branch, tag, or commit
    force: yes     # Discard local changes
```

## Archive

### unarchive
```yaml
- ansible.builtin.unarchive:
    src: files/app.tar.gz
    dest: /opt/myapp
    remote_src: no  # src is on control machine

- ansible.builtin.unarchive:
    src: /tmp/app.tar.gz
    dest: /opt/myapp
    remote_src: yes  # src is on remote
```

### archive
```yaml
- community.general.archive:
    path: /opt/myapp
    dest: /tmp/backup.tar.gz
    format: gz
```

## Networking

### ufw (Ubuntu firewall)
```yaml
- community.general.ufw:
    rule: allow
    port: '22'
    proto: tcp

- community.general.ufw:
    state: enabled
    policy: deny
    direction: incoming
```

### wait_for
```yaml
# Wait for port to be open
- ansible.builtin.wait_for:
    port: 80
    host: localhost
    timeout: 60

# Wait for file
- ansible.builtin.wait_for:
    path: /tmp/ready.txt
    state: present
```

## Debug & Info

### debug
```yaml
- ansible.builtin.debug:
    msg: "Variable value: {{ my_var }}"

- ansible.builtin.debug:
    var: ansible_facts
```

### assert
```yaml
- ansible.builtin.assert:
    that:
      - my_var is defined
      - my_var | int > 0
    fail_msg: "my_var must be a positive integer"
```

### stat
```yaml
- ansible.builtin.stat:
    path: /etc/nginx/nginx.conf
  register: nginx_conf

- ansible.builtin.debug:
    msg: "File exists"
  when: nginx_conf.stat.exists
```

## Conditionals

```yaml
# When
- ansible.builtin.apt:
    name: nginx
  when: ansible_os_family == "Debian"

# Multiple conditions
- ansible.builtin.debug:
    msg: "Production Debian"
  when:
    - ansible_os_family == "Debian"
    - env == "production"

# Or conditions
- ansible.builtin.debug:
    msg: "Debian or Ubuntu"
  when: ansible_distribution == "Debian" or ansible_distribution == "Ubuntu"
```

## Loops

```yaml
# Simple loop
- ansible.builtin.apt:
    name: "{{ item }}"
  loop:
    - nginx
    - curl
    - git

# Dict loop
- ansible.builtin.user:
    name: "{{ item.name }}"
    groups: "{{ item.groups }}"
  loop:
    - { name: 'alice', groups: 'sudo' }
    - { name: 'bob', groups: 'developers' }

# With index
- ansible.builtin.debug:
    msg: "{{ index }}: {{ item }}"
  loop:
    - a
    - b
    - c
  loop_control:
    index_var: index
```

## Registers & Results

```yaml
- ansible.builtin.command: whoami
  register: result

- ansible.builtin.debug:
    msg: "Running as {{ result.stdout }}"

# Common result attributes
# result.stdout - command output
# result.stderr - error output
# result.rc - return code
# result.changed - whether task changed anything
# result.failed - whether task failed
```

### references/troubleshooting.md

# Ansible Troubleshooting Guide

## Connection Issues

### "Permission denied" / SSH Key Issues

```bash
# Test SSH manually first
ssh -v user@host

# Check key permissions (must be 600)
chmod 600 ~/.ssh/id_*
chmod 644 ~/.ssh/*.pub
chmod 700 ~/.ssh

# Specify key explicitly
ansible all -i inventory -m ping --private-key=~/.ssh/mykey

# Debug Ansible connection
ansible all -i inventory -m ping -vvv
```

### "Host key verification failed"

```bash
# Option 1: Add host key manually
ssh-keyscan -H hostname >> ~/.ssh/known_hosts

# Option 2: Disable host key checking (less secure)
# In ansible.cfg:
[defaults]
host_key_checking = False

# Or per-command:
ANSIBLE_HOST_KEY_CHECKING=False ansible-playbook site.yml
```

### "No route to host" / Network Issues

```bash
# Check basic connectivity
ping hostname
nc -zv hostname 22

# Check firewall
sudo ufw status
sudo iptables -L

# Try with specific port
ansible all -i inventory -m ping -e "ansible_port=2222"
```

### Python Interpreter Not Found

```yaml
# Specify in inventory
all:
  vars:
    ansible_python_interpreter: /usr/bin/python3

# Or per-host
myhost:
  ansible_python_interpreter: /usr/bin/python3
```

## Authentication Issues

### "SUDO password required"

```bash
# Option 1: Ask for password
ansible-playbook site.yml --ask-become-pass

# Option 2: Use passwordless sudo on target
# /etc/sudoers.d/myuser:
myuser ALL=(ALL) NOPASSWD:ALL

# Option 3: Set in inventory
all:
  vars:
    ansible_become_pass: "{{ vault_sudo_password }}"
```

### Vault Password Issues

```bash
# Interactive password prompt
ansible-playbook site.yml --ask-vault-pass

# Password file
ansible-playbook site.yml --vault-password-file ~/.vault_pass

# Multiple vault passwords
ansible-playbook site.yml --vault-id dev@~/.vault_dev --vault-id prod@~/.vault_prod

# View encrypted file
ansible-vault view group_vars/all/vault.yml

# Edit encrypted file
ansible-vault edit group_vars/all/vault.yml

# Rekey (change password)
ansible-vault rekey group_vars/all/vault.yml
```

## Module Errors

### "Module not found"

```bash
# Use FQCN
# Wrong: ufw
# Right: community.general.ufw

# Install missing collection
ansible-galaxy collection install community.general

# List installed collections
ansible-galaxy collection list
```

### "Requires X library"

```bash
# Install on target machine
ansible myhost -m apt -a "name=python3-xyz state=present" --become

# Or install via pip on target
ansible myhost -m pip -a "name=xyz state=present"
```

## Playbook Errors

### Syntax Errors

```bash
# Check syntax
ansible-playbook site.yml --syntax-check

# Lint playbook
pip install ansible-lint
ansible-lint site.yml
```

### Variable Undefined

```yaml
# Check if defined before use
- debug:
    msg: "{{ my_var }}"
  when: my_var is defined

# Provide default value
- debug:
    msg: "{{ my_var | default('fallback') }}"
```

### Template Errors

```bash
# Test template rendering
ansible localhost -m template -a "src=template.j2 dest=/dev/stdout"

# Common issues:
# - Missing variable: {{ undefined_var }}
# - Wrong filter: {{ var | wrong_filter }}
# - Syntax: {% if %}...missing{% endif %}
```

## Debugging

### Verbose Output

```bash
# Increasing verbosity levels
ansible-playbook site.yml -v      # Basic
ansible-playbook site.yml -vv     # More
ansible-playbook site.yml -vvv    # Connection debug
ansible-playbook site.yml -vvvv   # Maximum
```

### Step Through Tasks

```bash
# Step mode - confirm each task
ansible-playbook site.yml --step

# Start at specific task
ansible-playbook site.yml --start-at-task="Install nginx"

# List tasks without running
ansible-playbook site.yml --list-tasks

# List hosts that would be affected
ansible-playbook site.yml --list-hosts
```

### Debug Module

```yaml
# Print variable
- ansible.builtin.debug:
    var: my_var

# Print message
- ansible.builtin.debug:
    msg: "Value is {{ my_var }}"

# Print all facts
- ansible.builtin.debug:
    var: ansible_facts

# Conditional debug
- ansible.builtin.debug:
    msg: "This is production!"
  when: env == "production"
```

### Register and Check

```yaml
- name: Run command
  ansible.builtin.command: /opt/script.sh
  register: result
  ignore_errors: yes

- name: Show result
  ansible.builtin.debug:
    var: result

- name: Show specific parts
  ansible.builtin.debug:
    msg: |
      stdout: {{ result.stdout }}
      stderr: {{ result.stderr }}
      rc: {{ result.rc }}
```

## Performance Issues

### Slow Playbook Execution

```yaml
# Disable fact gathering if not needed
- hosts: all
  gather_facts: no

# Gather only needed facts
- hosts: all
  gather_subset:
    - network

# Use pipelining (faster but needs requiretty disabled)
# ansible.cfg:
[ssh_connection]
pipelining = True

# Increase parallelism
# ansible.cfg:
[defaults]
forks = 20
```

### Slow SSH Connections

```bash
# Use ControlMaster (connection reuse)
# ansible.cfg:
[ssh_connection]
ssh_args = -o ControlMaster=auto -o ControlPersist=60s
```

## Common Error Messages

### "Aborting, target uses selinux but python bindings aren't installed"

```yaml
- name: Install SELinux Python bindings
  ansible.builtin.yum:
    name:
      - libselinux-python3
      - python3-policycoreutils
    state: present
```

### "msg: Destination not writable"

```yaml
# Add become: yes
- name: Copy file to protected location
  ansible.builtin.copy:
    src: file.txt
    dest: /etc/myfile.txt
  become: yes
```

### "Failed to connect to the host via ssh: Connection timed out"

```yaml
# Increase timeout
# In inventory or playbook:
ansible_ssh_timeout: 30

# Or command line:
ansible-playbook site.yml -T 30
```

### "Error while fetching server API version"

Usually Docker-related:
```yaml
# Ensure user is in docker group
- name: Add user to docker group
  ansible.builtin.user:
    name: "{{ ansible_user }}"
    groups: docker
    append: yes
  become: yes
# Note: Requires logout/login to take effect
```

## Recovery

### Retry Failed Hosts

```bash
# Ansible creates .retry file with failed hosts
ansible-playbook site.yml --limit @site.retry
```

### Rollback

```yaml
# Use block/rescue
- name: Deploy with rollback
  block:
    - name: Deploy new version
      ansible.builtin.unarchive:
        src: app-v2.tar.gz
        dest: /opt/app
    - name: Restart service
      ansible.builtin.systemd:
        name: myapp
        state: restarted
  rescue:
    - name: Rollback to previous version
      ansible.builtin.command: /opt/rollback.sh
    - name: Notify failure
      ansible.builtin.debug:
        msg: "Deployment failed, rolled back"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "botond-rackhost",
  "slug": "ansible-skill",
  "displayName": "Ansible",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769956578976,
    "commit": "https://github.com/clawdbot/skills/commit/95ece9ce5bd1d5143b9d34a14599e12b73cd9cd0"
  },
  "history": []
}
```

### ansible.cfg

```ini
[defaults]
# Inventory
inventory = inventory/hosts.yml

# Roles path
roles_path = roles

# Output
stdout_callback = yaml
callbacks_enabled = timer, profile_tasks

# Performance
forks = 10
gathering = smart
fact_caching = jsonfile
fact_caching_connection = /tmp/ansible_facts
fact_caching_timeout = 86400

# Security
host_key_checking = True

# Logging
log_path = /tmp/ansible.log

[ssh_connection]
# Performance
pipelining = True
ssh_args = -o ControlMaster=auto -o ControlPersist=60s -o PreferredAuthentications=publickey

[privilege_escalation]
become = True
become_method = sudo
become_ask_pass = False
```

### inventory/group_vars/all.yml

```yaml
---
# Global variables for all hosts

# Timezone
common_timezone: Europe/Budapest

# Packages
common_upgrade_packages: true

# User setup
common_deploy_user: asdbot
common_deploy_user_groups: [sudo]
common_deploy_user_nopasswd_sudo: true

# Security
security_ssh_permit_root: "no"
security_ssh_password_auth: "no"
security_ufw_enabled: true
security_fail2ban_enabled: true
security_autoupdate_enabled: true

# Node.js
nodejs_version: "22"

# OpenClaw
openclaw_version: "latest"
openclaw_user: "{{ common_deploy_user }}"
```

### inventory/hosts.yml

```yaml
---
# Ansible Inventory
# 
# Structure:
#   all:
#     children:
#       group_name:
#         hosts:
#           hostname:
#             ansible_host: IP
#             custom_var: value

all:
  vars:
    # Global defaults
    ansible_python_interpreter: /usr/bin/python3
    timezone: Europe/Budapest
    deploy_user: asdbot
    
  children:
    # === VPS Servers ===
    vps:
      hosts:
        # Example: Plane VPS (already configured)
        plane:
          ansible_host: 217.13.104.99
          ansible_user: asdbot
          ansible_ssh_private_key_file: ~/.ssh/id_ed25519_plane
          
        # Example: Vault VPS (already configured)
        vault:
          ansible_host: 217.13.104.231
          ansible_user: asdbot
          ansible_ssh_private_key_file: ~/.ssh/id_ed25519_plane
          
        # New server template (uncomment and modify)
        # newserver:
        #   ansible_host: 1.2.3.4
        #   ansible_user: root
        #   ansible_ssh_pass: "{{ vault_newserver_password }}"
        #   deploy_ssh_pubkey: "ssh-ed25519 AAAA..."
    
    # === OpenClaw Instances ===
    openclaw:
      hosts:
        # Servers that run/will run OpenClaw
        # eva:
        #   ansible_host: 217.13.104.208
        #   ansible_user: root  # Initial setup
        #   ansible_ssh_pass: "{{ vault_eva_password }}"
        #   deploy_ssh_pubkey: "ssh-ed25519 AAAA... asdbot@mac"
      vars:
        nodejs_version: "22"
        openclaw_version: "latest"
    
    # === By Environment ===
    production:
      hosts:
        plane:
        vault:
    
    staging:
      hosts: {}
```

### playbooks/openclaw-vps.yml

```yaml
---
# OpenClaw VPS Setup Playbook
# Sets up a fresh VPS with OpenClaw ready to run
#
# Usage:
#   ansible-playbook -i inventory/hosts.yml playbooks/openclaw-vps.yml --limit newserver
#
# Requirements:
#   - Fresh Ubuntu 22.04/24.04 VPS
#   - Root SSH access (password or key)
#   - Variables defined in inventory or group_vars

- name: Initial server setup (as root)
  hosts: all
  gather_facts: yes
  become: yes
  
  vars:
    # Override these in inventory/group_vars
    deploy_user: asdbot
    deploy_user_groups: [sudo]
    deploy_ssh_pubkey: ""
    timezone: Europe/Budapest
    
  pre_tasks:
    - name: Validate required variables
      ansible.builtin.assert:
        that:
          - deploy_user is defined
          - deploy_ssh_pubkey is defined and deploy_ssh_pubkey != ""
        fail_msg: "Required variables: deploy_user, deploy_ssh_pubkey"
        
  tasks:
    # === System Setup ===
    - name: Set timezone
      community.general.timezone:
        name: "{{ timezone }}"
        
    - name: Update apt cache
      ansible.builtin.apt:
        update_cache: yes
        cache_valid_time: 3600
        
    - name: Upgrade all packages
      ansible.builtin.apt:
        upgrade: safe
        
    - name: Install essential packages
      ansible.builtin.apt:
        name:
          - curl
          - wget
          - git
          - htop
          - vim
          - unzip
          - tmux
          - rsync
          - jq
          - ca-certificates
          - gnupg
          - apt-transport-https
        state: present
        
    # === User Setup ===
    - name: Create deploy user
      ansible.builtin.user:
        name: "{{ deploy_user }}"
        groups: "{{ deploy_user_groups }}"
        shell: /bin/bash
        create_home: yes
        state: present
        
    - name: Add SSH key for deploy user
      ansible.posix.authorized_key:
        user: "{{ deploy_user }}"
        key: "{{ deploy_ssh_pubkey }}"
        state: present
        exclusive: no
        
    - name: Allow deploy user passwordless sudo
      ansible.builtin.lineinfile:
        path: /etc/sudoers.d/{{ deploy_user }}
        line: "{{ deploy_user }} ALL=(ALL) NOPASSWD:ALL"
        create: yes
        mode: '0440'
        validate: 'visudo -cf %s'

    # === SSH Hardening ===
    - name: Harden SSH - Disable root login
      ansible.builtin.lineinfile:
        path: /etc/ssh/sshd_config
        regexp: '^#?PermitRootLogin'
        line: 'PermitRootLogin no'
      notify: Restart SSH
      
    - name: Harden SSH - Disable password auth
      ansible.builtin.lineinfile:
        path: /etc/ssh/sshd_config
        regexp: '^#?PasswordAuthentication'
        line: 'PasswordAuthentication no'
      notify: Restart SSH
      
    - name: Harden SSH - Disable empty passwords
      ansible.builtin.lineinfile:
        path: /etc/ssh/sshd_config
        regexp: '^#?PermitEmptyPasswords'
        line: 'PermitEmptyPasswords no'
      notify: Restart SSH

    # === Firewall (UFW) ===
    - name: Install UFW
      ansible.builtin.apt:
        name: ufw
        state: present
        
    - name: Allow SSH through firewall
      community.general.ufw:
        rule: allow
        port: '22'
        proto: tcp
        
    - name: Allow HTTP through firewall
      community.general.ufw:
        rule: allow
        port: '80'
        proto: tcp
        
    - name: Allow HTTPS through firewall
      community.general.ufw:
        rule: allow
        port: '443'
        proto: tcp
        
    - name: Enable UFW
      community.general.ufw:
        state: enabled
        policy: deny
        direction: incoming

    # === Fail2ban ===
    - name: Install fail2ban
      ansible.builtin.apt:
        name: fail2ban
        state: present
        
    - name: Configure fail2ban for SSH
      ansible.builtin.copy:
        dest: /etc/fail2ban/jail.local
        content: |
          [DEFAULT]
          bantime = 1h
          findtime = 10m
          maxretry = 5
          
          [sshd]
          enabled = true
          port = ssh
          filter = sshd
          logpath = /var/log/auth.log
          maxretry = 3
          bantime = 1d
        mode: '0644'
      notify: Restart fail2ban
      
    - name: Enable fail2ban
      ansible.builtin.systemd:
        name: fail2ban
        state: started
        enabled: yes

  handlers:
    - name: Restart SSH
      ansible.builtin.systemd:
        name: sshd
        state: restarted
        
    - name: Restart fail2ban
      ansible.builtin.systemd:
        name: fail2ban
        state: restarted


- name: Install Node.js and OpenClaw (as deploy user)
  hosts: all
  gather_facts: yes
  become: yes
  
  vars:
    deploy_user: asdbot
    nodejs_version: "22"
    openclaw_version: "latest"
    openclaw_config_dir: "/home/{{ deploy_user }}/.config/openclaw"
    
  tasks:
    # === Node.js Installation ===
    - name: Install NodeSource GPG key
      ansible.builtin.shell: |
        curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg
      args:
        creates: /etc/apt/keyrings/nodesource.gpg
        
    - name: Add NodeSource repository
      ansible.builtin.apt_repository:
        repo: "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_{{ nodejs_version }}.x nodistro main"
        state: present
        filename: nodesource
        
    - name: Install Node.js
      ansible.builtin.apt:
        name: nodejs
        state: present
        update_cache: yes
        
    - name: Verify Node.js installation
      ansible.builtin.command: node --version
      register: node_version
      changed_when: false
      
    - name: Display Node.js version
      ansible.builtin.debug:
        msg: "Node.js {{ node_version.stdout }} installed"

    # === OpenClaw Installation ===
    - name: Install OpenClaw globally
      community.general.npm:
        name: openclaw
        global: yes
        state: "{{ 'latest' if openclaw_version == 'latest' else 'present' }}"
        version: "{{ omit if openclaw_version == 'latest' else openclaw_version }}"
        
    - name: Create OpenClaw config directory
      ansible.builtin.file:
        path: "{{ openclaw_config_dir }}"
        state: directory
        owner: "{{ deploy_user }}"
        group: "{{ deploy_user }}"
        mode: '0700'
        
    - name: Check if OpenClaw config exists
      ansible.builtin.stat:
        path: "{{ openclaw_config_dir }}/config.json"
      register: openclaw_config
      
    - name: Note about OpenClaw configuration
      ansible.builtin.debug:
        msg: |
          OpenClaw installed! Next steps:
          1. SSH as {{ deploy_user }}: ssh {{ deploy_user }}@{{ ansible_host }}
          2. Run: openclaw init
          3. Configure your API keys and channels
          4. Start: openclaw gateway start
      when: not openclaw_config.stat.exists

    # === Systemd Service (Optional) ===
    - name: Create OpenClaw systemd service
      ansible.builtin.copy:
        dest: /etc/systemd/system/openclaw.service
        content: |
          [Unit]
          Description=OpenClaw Gateway
          After=network.target
          
          [Service]
          Type=simple
          User={{ deploy_user }}
          WorkingDirectory=/home/{{ deploy_user }}
          ExecStart=/usr/bin/openclaw gateway start --foreground
          Restart=on-failure
          RestartSec=10
          
          # Environment
          Environment=NODE_ENV=production
          
          # Logging
          StandardOutput=journal
          StandardError=journal
          SyslogIdentifier=openclaw
          
          [Install]
          WantedBy=multi-user.target
        mode: '0644'
      notify: Reload systemd
      
    - name: Note about systemd service
      ansible.builtin.debug:
        msg: |
          Systemd service created but NOT enabled.
          After configuring OpenClaw, enable with:
            sudo systemctl enable --now openclaw

  handlers:
    - name: Reload systemd
      ansible.builtin.systemd:
        daemon_reload: yes


- name: Final verification
  hosts: all
  gather_facts: no
  become: no
  
  vars:
    deploy_user: asdbot
    
  tasks:
    - name: Test SSH as deploy user
      ansible.builtin.wait_for_connection:
        timeout: 30
      vars:
        ansible_user: "{{ deploy_user }}"
        ansible_ssh_pass: ""
        
    - name: Summary
      ansible.builtin.debug:
        msg: |
          ✅ VPS Setup Complete!
          
          Server: {{ inventory_hostname }} ({{ ansible_host }})
          User: {{ deploy_user }}
          
          Installed:
          - Essential packages
          - UFW firewall (22, 80, 443 open)
          - fail2ban (SSH protection)
          - Node.js
          - OpenClaw
          
          Security:
          - Root login disabled
          - Password auth disabled
          - SSH key required
          
          Next steps:
          1. ssh {{ deploy_user }}@{{ ansible_host }}
          2. openclaw init
          3. Configure API keys
          4. sudo systemctl enable --now openclaw
```

### playbooks/security.yml

```yaml
---
# Security hardening playbook
#
# Usage:
#   ansible-playbook -i inventory/hosts.yml playbooks/security.yml
#   ansible-playbook -i inventory/hosts.yml playbooks/security.yml --tags "ssh"
#   ansible-playbook -i inventory/hosts.yml playbooks/security.yml --tags "firewall"

- name: Apply security hardening
  hosts: all
  become: yes
  roles:
    - role: security
      tags: [security]
```

### playbooks/site.yml

```yaml
---
# Master playbook - orchestrates all roles
#
# Usage:
#   ansible-playbook -i inventory/hosts.yml playbooks/site.yml
#   ansible-playbook -i inventory/hosts.yml playbooks/site.yml --tags "security"
#   ansible-playbook -i inventory/hosts.yml playbooks/site.yml --limit production

- name: Base configuration for all servers
  hosts: all
  become: yes
  roles:
    - role: common
      tags: [common, base]
    - role: security
      tags: [security, hardening]

- name: OpenClaw servers
  hosts: openclaw
  become: yes
  roles:
    - role: nodejs
      tags: [nodejs, runtime]
    - role: openclaw
      tags: [openclaw, app]
```

### roles/common/defaults/main.yml

```yaml
---
# Common role defaults

common_timezone: Europe/Budapest

common_upgrade_packages: true

common_packages:
  - curl
  - wget
  - git
  - htop
  - vim
  - unzip
  - tmux
  - rsync
  - jq
  - ca-certificates
  - gnupg
  - apt-transport-https

# Deploy user (optional - set in inventory)
# common_deploy_user: asdbot
# common_deploy_user_groups: [sudo]
# common_deploy_ssh_pubkey: "ssh-ed25519 AAAA..."
# common_deploy_user_nopasswd_sudo: true

# Hostname (optional - set in inventory)
# common_hostname: myserver
```

### roles/common/tasks/main.yml

```yaml
---
# Common role - Base system setup

- name: Set timezone
  community.general.timezone:
    name: "{{ common_timezone | default('UTC') }}"
  tags: [common, timezone]

- name: Update apt cache
  ansible.builtin.apt:
    update_cache: yes
    cache_valid_time: 3600
  when: ansible_os_family == "Debian"
  tags: [common, packages]

- name: Upgrade all packages
  ansible.builtin.apt:
    upgrade: safe
  when: common_upgrade_packages | default(true) | bool
  tags: [common, packages, upgrade]

- name: Install essential packages
  ansible.builtin.apt:
    name: "{{ common_packages }}"
    state: present
  tags: [common, packages]

- name: Create deploy user
  ansible.builtin.user:
    name: "{{ common_deploy_user }}"
    groups: "{{ common_deploy_user_groups }}"
    shell: /bin/bash
    create_home: yes
    state: present
  when: common_deploy_user is defined
  tags: [common, users]

- name: Add SSH key for deploy user
  ansible.posix.authorized_key:
    user: "{{ common_deploy_user }}"
    key: "{{ common_deploy_ssh_pubkey }}"
    state: present
  when: 
    - common_deploy_user is defined
    - common_deploy_ssh_pubkey is defined
  tags: [common, users, ssh]

- name: Allow deploy user passwordless sudo
  ansible.builtin.lineinfile:
    path: "/etc/sudoers.d/{{ common_deploy_user }}"
    line: "{{ common_deploy_user }} ALL=(ALL) NOPASSWD:ALL"
    create: yes
    mode: '0440'
    validate: 'visudo -cf %s'
  when: 
    - common_deploy_user is defined
    - common_deploy_user_nopasswd_sudo | default(true) | bool
  tags: [common, users, sudo]

- name: Set hostname
  ansible.builtin.hostname:
    name: "{{ common_hostname }}"
  when: common_hostname is defined
  tags: [common, hostname]
```

### roles/nodejs/defaults/main.yml

```yaml
---
# Node.js role defaults

# Version to install (major version number)
nodejs_version: "22"

# Global npm packages to install
# Can be simple list or list of dicts with name/version
nodejs_npm_global_packages: []
# Examples:
#   - pm2
#   - { name: "typescript", version: "5.0.0" }
#   - { name: "openclaw" }

# PM2 Process Manager
nodejs_pm2_enabled: false
# nodejs_pm2_user: asdbot
```

### roles/nodejs/tasks/main.yml

```yaml
---
# Node.js role - Install via NodeSource

- name: Ensure keyrings directory exists
  ansible.builtin.file:
    path: /etc/apt/keyrings
    state: directory
    mode: '0755'
  tags: [nodejs]

- name: Install NodeSource GPG key
  ansible.builtin.shell: |
    curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg
  args:
    creates: /etc/apt/keyrings/nodesource.gpg
  tags: [nodejs]

- name: Add NodeSource repository
  ansible.builtin.apt_repository:
    repo: "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_{{ nodejs_version }}.x nodistro main"
    state: present
    filename: nodesource
  tags: [nodejs]

- name: Install Node.js
  ansible.builtin.apt:
    name: nodejs
    state: present
    update_cache: yes
  tags: [nodejs]

- name: Verify Node.js installation
  ansible.builtin.command: node --version
  register: nodejs_installed_version
  changed_when: false
  tags: [nodejs]

- name: Display Node.js version
  ansible.builtin.debug:
    msg: "Node.js {{ nodejs_installed_version.stdout }} installed"
  tags: [nodejs]

# === Global npm packages ===
- name: Install global npm packages
  community.general.npm:
    name: "{{ item.name | default(item) }}"
    version: "{{ item.version | default(omit) }}"
    global: yes
    state: present
  loop: "{{ nodejs_npm_global_packages | default([]) }}"
  when: nodejs_npm_global_packages | default([]) | length > 0
  tags: [nodejs, npm]

# === PM2 Process Manager (optional) ===
- name: Install PM2
  community.general.npm:
    name: pm2
    global: yes
    state: present
  when: nodejs_pm2_enabled | default(false) | bool
  tags: [nodejs, pm2]

- name: Setup PM2 startup script
  ansible.builtin.command: "pm2 startup systemd -u {{ nodejs_pm2_user }} --hp /home/{{ nodejs_pm2_user }}"
  when: 
    - nodejs_pm2_enabled | default(false) | bool
    - nodejs_pm2_user is defined
  tags: [nodejs, pm2]
```

### roles/openclaw/defaults/main.yml

```yaml
---
# OpenClaw role defaults

# Version to install ('latest' or specific version)
openclaw_version: "latest"

# User to run OpenClaw as
openclaw_user: asdbot

# Config directory
openclaw_config_dir: "/home/{{ openclaw_user }}/.config/openclaw"

# Workspace directory (optional)
# openclaw_workspace: "/home/{{ openclaw_user }}/clawd"

# Systemd service
openclaw_service_enabled: false   # Enable on boot
openclaw_service_started: false   # Start immediately (only if config exists)

# Environment variables for service
openclaw_env_vars: {}
# Example:
#   NODE_ENV: production
#   ANTHROPIC_API_KEY: "{{ vault_anthropic_key }}"
```

### roles/openclaw/handlers/main.yml

```yaml
---
# OpenClaw role handlers

- name: Reload systemd
  ansible.builtin.systemd:
    daemon_reload: yes

- name: Restart OpenClaw
  ansible.builtin.systemd:
    name: openclaw
    state: restarted
  when: openclaw_service_enabled | default(false) | bool
```

### roles/openclaw/tasks/main.yml

```yaml
---
# OpenClaw role - Install and configure OpenClaw

- name: Install OpenClaw globally
  community.general.npm:
    name: openclaw
    global: yes
    state: "{{ 'latest' if openclaw_version == 'latest' else 'present' }}"
    version: "{{ omit if openclaw_version == 'latest' else openclaw_version }}"
  tags: [openclaw]

- name: Verify OpenClaw installation
  ansible.builtin.command: openclaw --version
  register: openclaw_installed_version
  changed_when: false
  failed_when: false
  tags: [openclaw]

- name: Display OpenClaw version
  ansible.builtin.debug:
    msg: "OpenClaw {{ openclaw_installed_version.stdout | default('not installed') }}"
  tags: [openclaw]

# === Config Directory ===
- name: Create OpenClaw config directory
  ansible.builtin.file:
    path: "{{ openclaw_config_dir }}"
    state: directory
    owner: "{{ openclaw_user }}"
    group: "{{ openclaw_user }}"
    mode: '0700'
  tags: [openclaw, config]

- name: Create OpenClaw workspace directory
  ansible.builtin.file:
    path: "{{ openclaw_workspace }}"
    state: directory
    owner: "{{ openclaw_user }}"
    group: "{{ openclaw_user }}"
    mode: '0755'
  when: openclaw_workspace is defined
  tags: [openclaw, config]

# === Systemd Service ===
- name: Create OpenClaw systemd service
  ansible.builtin.template:
    src: openclaw.service.j2
    dest: /etc/systemd/system/openclaw.service
    mode: '0644'
  notify: Reload systemd
  tags: [openclaw, systemd]

- name: Enable OpenClaw service
  ansible.builtin.systemd:
    name: openclaw
    enabled: yes
  when: openclaw_service_enabled | default(false) | bool
  tags: [openclaw, systemd]

- name: Start OpenClaw service
  ansible.builtin.systemd:
    name: openclaw
    state: started
  when: 
    - openclaw_service_enabled | default(false) | bool
    - openclaw_service_started | default(false) | bool
  tags: [openclaw, systemd]

# === Post-install Notes ===
- name: Check if OpenClaw is configured
  ansible.builtin.stat:
    path: "{{ openclaw_config_dir }}/config.json"
  register: openclaw_config_exists
  tags: [openclaw]

- name: Display setup instructions
  ansible.builtin.debug:
    msg: |
      
      ╔══════════════════════════════════════════════════════════════════╗
      ║                    OpenClaw Installation Complete                 ║
      ╠══════════════════════════════════════════════════════════════════╣
      ║                                                                  ║
      ║  Next Steps:                                                     ║
      ║  1. SSH to server: ssh {{ openclaw_user }}@{{ ansible_host }}
      ║  2. Initialize:    openclaw init                                 ║
      ║  3. Configure API keys and channels                              ║
      ║  4. Enable service: sudo systemctl enable --now openclaw         ║
      ║                                                                  ║
      ║  Config location: {{ openclaw_config_dir }}
      ║  Workspace: {{ openclaw_workspace | default('~/' + openclaw_user + '/clawd') }}
      ║                                                                  ║
      ╚══════════════════════════════════════════════════════════════════╝
  when: not openclaw_config_exists.stat.exists
  tags: [openclaw]
```

### roles/security/defaults/main.yml

```yaml
---
# Security role defaults

# SSH
security_ssh_port: 22
security_ssh_permit_root: "no"
security_ssh_password_auth: "no"
security_ssh_x11: "no"

# UFW Firewall
security_ufw_enabled: true
security_ufw_allowed_ports:
  - { port: "80", proto: "tcp" }    # HTTP
  - { port: "443", proto: "tcp" }   # HTTPS

# Fail2ban
security_fail2ban_enabled: true
security_fail2ban_bantime: "1h"
security_fail2ban_findtime: "10m"
security_fail2ban_maxretry: 5
security_fail2ban_ssh_maxretry: 3
security_fail2ban_ssh_bantime: "1d"

# Automatic updates
security_autoupdate_enabled: true
```

### roles/security/handlers/main.yml

```yaml
---
# Security role handlers

- name: Restart SSH
  ansible.builtin.systemd:
    name: sshd
    state: restarted

- name: Restart fail2ban
  ansible.builtin.systemd:
    name: fail2ban
    state: restarted
```

### roles/security/tasks/main.yml

```yaml
---
# Security role - SSH hardening, firewall, fail2ban

# === SSH Hardening ===
- name: Harden SSH configuration
  ansible.builtin.lineinfile:
    path: /etc/ssh/sshd_config
    regexp: "{{ item.regexp }}"
    line: "{{ item.line }}"
  loop:
    - { regexp: '^#?PermitRootLogin', line: 'PermitRootLogin {{ security_ssh_permit_root | default("no") }}' }
    - { regexp: '^#?PasswordAuthentication', line: 'PasswordAuthentication {{ security_ssh_password_auth | default("no") }}' }
    - { regexp: '^#?PermitEmptyPasswords', line: 'PermitEmptyPasswords no' }
    - { regexp: '^#?ChallengeResponseAuthentication', line: 'ChallengeResponseAuthentication no' }
    - { regexp: '^#?UsePAM', line: 'UsePAM yes' }
    - { regexp: '^#?X11Forwarding', line: 'X11Forwarding {{ security_ssh_x11 | default("no") }}' }
  notify: Restart SSH
  tags: [security, ssh]

- name: Set SSH port
  ansible.builtin.lineinfile:
    path: /etc/ssh/sshd_config
    regexp: '^#?Port'
    line: 'Port {{ security_ssh_port }}'
  when: security_ssh_port is defined
  notify: Restart SSH
  tags: [security, ssh]

# === UFW Firewall ===
- name: Install UFW
  ansible.builtin.apt:
    name: ufw
    state: present
  when: security_ufw_enabled | default(true) | bool
  tags: [security, firewall]

- name: Configure UFW defaults
  community.general.ufw:
    direction: "{{ item.direction }}"
    policy: "{{ item.policy }}"
  loop:
    - { direction: incoming, policy: deny }
    - { direction: outgoing, policy: allow }
  when: security_ufw_enabled | default(true) | bool
  tags: [security, firewall]

- name: Allow SSH through UFW
  community.general.ufw:
    rule: allow
    port: "{{ security_ssh_port | default('22') }}"
    proto: tcp
  when: security_ufw_enabled | default(true) | bool
  tags: [security, firewall]

- name: Allow additional ports through UFW
  community.general.ufw:
    rule: allow
    port: "{{ item.port }}"
    proto: "{{ item.proto | default('tcp') }}"
  loop: "{{ security_ufw_allowed_ports | default([]) }}"
  when: security_ufw_enabled | default(true) | bool
  tags: [security, firewall]

- name: Enable UFW
  community.general.ufw:
    state: enabled
  when: security_ufw_enabled | default(true) | bool
  tags: [security, firewall]

# === Fail2ban ===
- name: Install fail2ban
  ansible.builtin.apt:
    name: fail2ban
    state: present
  when: security_fail2ban_enabled | default(true) | bool
  tags: [security, fail2ban]

- name: Configure fail2ban
  ansible.builtin.template:
    src: jail.local.j2
    dest: /etc/fail2ban/jail.local
    mode: '0644'
  when: security_fail2ban_enabled | default(true) | bool
  notify: Restart fail2ban
  tags: [security, fail2ban]

- name: Enable fail2ban
  ansible.builtin.systemd:
    name: fail2ban
    state: started
    enabled: yes
  when: security_fail2ban_enabled | default(true) | bool
  tags: [security, fail2ban]

# === Automatic Updates ===
- name: Install unattended-upgrades
  ansible.builtin.apt:
    name:
      - unattended-upgrades
      - apt-listchanges
    state: present
  when: security_autoupdate_enabled | default(true) | bool
  tags: [security, autoupdate]

- name: Enable automatic security updates
  ansible.builtin.copy:
    dest: /etc/apt/apt.conf.d/20auto-upgrades
    content: |
      APT::Periodic::Update-Package-Lists "1";
      APT::Periodic::Unattended-Upgrade "1";
      APT::Periodic::AutocleanInterval "7";
    mode: '0644'
  when: security_autoupdate_enabled | default(true) | bool
  tags: [security, autoupdate]
```

