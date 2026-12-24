---
name: kamal-deploy
description: "Deploy and operate Rails applications with Kamal 2; troubleshoot deployment infrastructure."
---

# Kamal Deploy

Servers need Docker, SSH access, and ports 22/80/443 open. Provision with Ansible or cloud-init.

## Configuration: config/deploy.yml

### Minimal Setup

```yaml
service: myapp
image: your-user/myapp

servers:
  web:
    - <SERVER_IP>

proxy:
  ssl: true
  host: myapp.com

registry:
  username: username
  password:
    - KAMAL_REGISTRY_PASSWORD

env:
  clear:
    RAILS_ENV: production
    RAILS_LOG_TO_STDOUT: "true"
  secret:
    - RAILS_MASTER_KEY
```

### Multi-Role Setup (Web + Job Worker)

```yaml
service: myapp
image: your-user/myapp

servers:
  web:
    - <SERVER_IP>
  job:
    hosts:
      - <SERVER_IP>
    cmd: bin/jobs start

proxy:
  ssl: true
  host: myapp.com

registry:
  username: username
  password:
    - KAMAL_REGISTRY_PASSWORD

env:
  clear:
    RAILS_ENV: production
  secret:
    - RAILS_MASTER_KEY
```

**Job worker notes:**
- `cmd: bin/jobs start` runs Solid Queue in a separate container
- Remove `SOLID_QUEUE_IN_PUMA` from env entirely; Rails 8.x enables the plugin for any value, including `false`
- Job role has no proxy, only web role serves HTTP traffic
- Fiber workers (`fibers:` in `config/queue.yml`) make the separate container the safer default: in-Puma mode forces `isolation_level = :fiber` on the web process too

### With Local Registry

Avoids a Docker Hub account, rate limits and external costs. Requires Kamal 2.8 or later:

```yaml
registry:
  server: localhost:5555
```

When the server is `localhost:<port>`, Kamal starts the registry on the machine running Kamal and servers pull from it over an SSH port forward. No credentials or registry accessory are needed. The servers' SSH configuration must have `AllowTcpForwarding` set to `yes` or `remote`.

### With Accessories

```yaml
accessories:
  db:
    image: postgres:16
    host: <SERVER_IP>
    # Optional: for access from this server or an SSH tunnel only.
    # The app connects to myapp-db:5432 over the kamal network.
    # If the app runs on another server, use this server's private IP instead.
    port: "127.0.0.1:5432:5432"
    env:
      clear:
        POSTGRES_DB: myapp_production
      secret:
        - POSTGRES_PASSWORD
    directories:
      - data:/var/lib/postgresql/data
    options:
      shm-size: 256m

  redis:
    image: redis:7-alpine
    host: <SERVER_IP>
    # Optional: for access from this server or an SSH tunnel only.
    # The app connects to myapp-redis:6379 over the kamal network.
    # If the app runs on another server, use this server's private IP instead.
    port: "127.0.0.1:6379:6379"
    directories:
      - data:/data
    cmd: redis-server --appendonly yes
```

Always name a bind address. A bare `port: 5432` is published on every interface and bypasses UFW, and current Kamal rejects it.

`kamal deploy` does not update running accessories. After changing an accessory's port, image, volumes, files, env or options, run `kamal accessory reboot NAME`. This restarts it, so expect a short outage. Until then, a port that was public stays public.

### Docker Volumes for Persistence

For SQLite + ActiveStorage apps, mount a named volume:

```yaml
servers:
  web:
    hosts:
      - <SERVER_IP>
    volumes:
      - myapp_storage:/rails/storage
    labels:
      docker-volume-backup.stop-during-backup: "true"
  job:
    hosts:
      - <SERVER_IP>
    cmd: bin/jobs start
    volumes:
      - myapp_storage:/rails/storage
```

Both web and job containers share the same volume for database access.

## Proxy Configuration (kamal-proxy)

Kamal 2 uses kamal-proxy (not Traefik). It handles SSL termination, routing, and zero-downtime deploys.

### Basic SSL

```yaml
proxy:
  ssl: true
  host: myapp.com
```

Automatic Let's Encrypt certificate provisioning, no manual cert management.

### Custom Port

```yaml
proxy:
  ssl: true
  host: myapp.com
  app_port: 3000
```

### Multiple Hosts

```yaml
proxy:
  ssl: true
  hosts:
    - myapp.com
    - www.myapp.com
```

### Health Check

```yaml
proxy:
  ssl: true
  host: myapp.com
  healthcheck:
    path: /up
    interval: 3
    timeout: 3
```

### Response Timeout

```yaml
proxy:
  ssl: true
  host: myapp.com
  response_timeout: 30
```

## Traps

- Accessory ports are public without a bind address.
- `proxy.app_port` defaults to 80.
- Check the resolved configuration with `kamal config` before deploying.

## Detailed Reference

Load [detailed-reference.md](references/detailed-reference.md) for extended examples, templates, and advanced patterns.
