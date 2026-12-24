# Ansible Server Configuration Detailed Reference

## Common Tasks

### Docker Installation

```yaml
- name: Check if Docker is installed
  ansible.builtin.command: docker --version
  register: docker_installed
  ignore_errors: true
  changed_when: false

- name: Install Docker from the distribution package repository
  ansible.builtin.apt:
    name: docker.io
    state: present
    update_cache: true
  when: docker_installed.rc != 0

- name: Ensure Docker is running
  ansible.builtin.systemd:
    name: docker
    state: started
    enabled: true
```

### SSH Hardening

```yaml
# sshd keeps the first value it reads, so 00- overrides 50-cloud-init.conf.
- name: Harden SSH
  ansible.builtin.copy:
    dest: /etc/ssh/sshd_config.d/00-hardening.conf
    content: |
      PasswordAuthentication no
      PermitRootLogin prohibit-password
    mode: "0644"
    validate: /usr/sbin/sshd -t -f %s
  notify: Restart ssh

handlers:
  - name: Restart ssh
    ansible.builtin.systemd:
      name: ssh  # Ubuntu uses 'ssh', not 'sshd'
      state: restarted
```

### Fail2ban

```yaml
- name: Configure fail2ban for SSH
  ansible.builtin.copy:
    dest: /etc/fail2ban/jail.local
    content: |
      [sshd]
      enabled = true
      port = ssh
      maxretry = 5
      bantime = 3600
      findtime = 600
    mode: "0644"
  notify: Restart fail2ban

- name: Ensure fail2ban is running
  ansible.builtin.systemd:
    name: fail2ban
    state: started
    enabled: true

handlers:
  - name: Restart fail2ban
    ansible.builtin.systemd:
      name: fail2ban
      state: restarted
```

## Galaxy Dependencies

### requirements.yml

```yaml
---
roles:
  - name: geerlingguy.swap
    version: 2.2.0
  - name: geerlingguy.docker
    version: 8.0.1
  - name: geerlingguy.security

collections:
  - name: community.general
  - name: ansible.posix
```

### Installation

```bash
ansible-galaxy install -r requirements.yml --force
```

## Running Playbooks

### Basic Execution

```bash
ansible-playbook -i hosts.ini playbook.yml
```

### With Variables

```bash
ansible-playbook -i hosts.ini playbook.yml \
  -e "timezone=Europe/Berlin" \
  -e "swap_file_size_mb=4096"
```

### Dry Run

```bash
ansible-playbook -i hosts.ini playbook.yml --check --diff
```

### Limit to Specific Hosts

```bash
ansible-playbook -i hosts.ini playbook.yml --limit web
```

See [Kamal Server Preparation](kamal-playbook.md) for a complete Kamal deployment server playbook.

See [Integration with OpenTofu](provision-script.md) for the OpenTofu-Ansible-Kamal provisioning pipeline.

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| `ssh: connect refused` | Server not ready | Wait or check firewall |
| `Permission denied` | Wrong SSH key | Specify with `-i` |
| `sudo: password required` | User needs NOPASSWD | Run with `--ask-become-pass` or grant NOPASSWD |
| Module not found | Missing collection | Install from requirements.yml |
