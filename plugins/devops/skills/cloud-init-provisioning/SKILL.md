---
name: cloud-init-provisioning
description: "Bootstrap virtual machines with cloud-init user data and first-boot configuration."
---

# Cloud-Init Provisioning

Package examples target Ubuntu 24.04. Adapt package managers, service names, and SSH paths for the selected image.

## Package Installation

### Basic Packages

```yaml
#cloud-config
package_update: true
package_upgrade: true
packages:
  - docker.io
  - docker-compose-v2
  - nginx
  - certbot
  - python3-certbot-nginx
  - fail2ban
  - ufw
```

### From Custom Repositories

```yaml
#cloud-config
apt:
  sources:
    docker:
      source: "deb https://download.docker.com/linux/ubuntu $RELEASE stable"
      keyid: 9DC858229FC7DD38854AE2D88D81803C0EBFCD88

packages:
  - docker-ce
  - docker-ce-cli
  - containerd.io
  - docker-compose-plugin
```

## SSH Hardening

Confirm a working non-root account with an authorized key and sudo access before disabling root login. When provisioning, include that account in the same [cloud-config](https://docs.cloud-init.io/en/latest/reference/modules.html#users-and-groups).

```yaml
#cloud-config
ssh_pwauth: false

write_files:
  - path: /etc/ssh/sshd_config.d/00-hardening.conf
    permissions: '0644'
    content: |
      PasswordAuthentication no
      PermitRootLogin no
      ClientAliveInterval 60
      ClientAliveCountMax 10

runcmd:
  # /run/sshd is absent until ssh.service first starts on socket-activated images
  - mkdir -p /run/sshd && sshd -t && systemctl restart ssh
```

Use `PermitRootLogin prohibit-password` to keep key-only root access.

## Docker Setup

### Docker with Compose

```yaml
#cloud-config
package_update: true
packages:
  - docker.io
  - docker-compose-v2

groups:
  - docker

users:
  - name: deploy
    groups: docker
    sudo: ALL=(ALL) NOPASSWD:ALL
    shell: /bin/bash
    ssh_authorized_keys:
      - ssh-ed25519 AAAA...

runcmd:
  - systemctl enable --now docker
  - usermod -aG docker deploy
```

### Docker with Custom Daemon Config

```yaml
#cloud-config
write_files:
  - path: /etc/docker/daemon.json
    content: |
      {
        "log-driver": "json-file",
        "log-opts": {
          "max-size": "10m",
          "max-file": "3"
        },
        "storage-driver": "overlay2"
      }

runcmd:
  - systemctl enable --now docker
```

## File Creation

### Write Configuration Files

```yaml
#cloud-config
write_files:
  - path: /etc/nginx/sites-available/app
    content: |
      server {
          listen 80;
          server_name example.com;
          location / {
              proxy_pass http://127.0.0.1:3000;
              proxy_set_header Host $host;
              proxy_set_header X-Real-IP $remote_addr;
          }
      }
    owner: root:root
    permissions: '0644'

  - path: /opt/app/.env
    content: |
      RAILS_ENV=production
      PORT=3000
    owner: deploy:deploy
    permissions: '0600'
    defer: true  # deploy does not exist yet when write_files first runs
```

### Verify Downloaded Scripts

Pin remote scripts to an immutable release or commit and verify a project-owned checksum before executing them as root. Replace the example URL and checksum with reviewed real values:

```yaml
#cloud-config
runcmd:
  - |
    set -eu
    curl -fsSL https://example.com/releases/v1.2.3/setup.sh -o /opt/setup.sh
    echo '<EXPECTED_SHA256>  /opt/setup.sh' | sha256sum -c -
    chmod 0755 /opt/setup.sh
    /opt/setup.sh
```

## Traps

- Modules run in a fixed order: `write_files` runs before `users` and `packages`. A file owned by a user created here needs `defer: true`.
- sshd keeps the first value it reads. Files in `/etc/ssh/sshd_config.d/` are included first, in name order, so editing `sshd_config` can be silently overridden. Write a `00-` drop-in.
- On Ubuntu 24.04 the unit is `ssh.service`; `systemctl restart sshd` fails.

## Validate

```bash
# Before provisioning
cloud-init schema -c user-data.yaml --annotate
# After boot, on the server
cloud-init status --wait --long
```

## Detailed Reference

Load [detailed-reference.md](references/detailed-reference.md) for extended examples, templates, and advanced patterns.
