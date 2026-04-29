---
name: Server
description: Configure, deploy, and troubleshoot web servers, application servers, and containerized services.
---

## Scope

This skill covers the **software layer** — what runs inside a machine.
For infrastructure (provisioning VMs, SSH hardening, firewalls, backups), use the `vps` skill.

## When to Use

- Configuring nginx, Caddy, or Apache
- Deploying Node.js, Python, Go, or other apps
- Docker and Docker Compose setups
- SSL/TLS certificates with Let's Encrypt
- Reverse proxy and load balancing
- Process management (pm2, systemd services)
- Troubleshooting port conflicts, CORS, connection errors
- Self-hosting (Plex, Nextcloud, game servers)
- Local development servers (Vite, webpack-dev-server)

## Common Pitfalls

- **Port already in use** — Check with `lsof -i :PORT` or `ss -tlnp | grep PORT`, kill stale processes
- **CORS in development** — Proxy through your dev server or configure backend headers, don't disable in production
- **SSL certificate issues** — Certbot needs port 80/443 open, use `--standalone` or `--webroot` mode appropriately
- **nginx config not loading** — Always run `nginx -t` before `systemctl reload nginx`
- **Docker container can't reach host** — Use `host.docker.internal` (Docker Desktop) or `172.17.0.1` (Linux)
- **Process dies after SSH disconnect** — Use systemd, pm2, or run inside tmux/screen
- **Wrong permissions on mounted volumes** — Match container user UID with host file ownership

## Patterns by Use Case

| Use Case | Recommended Stack |
|----------|-------------------|
| Static site | Caddy (auto-SSL, zero config) |
| Node.js app | PM2 + nginx reverse proxy |
| Python (Django/FastAPI) | Gunicorn + nginx |
| Multiple services | Docker Compose + Traefik |
| Game server | Dedicated container + port mapping |

For framework-specific configs, see `configs.md`.
For Docker Compose patterns, see `docker.md`.

## Debugging Checklist

1. **Is the process running?** `systemctl status` or `docker ps`
2. **Is it listening?** `ss -tlnp | grep PORT`
3. **Can you reach it locally?** `curl localhost:PORT`
4. **Firewall blocking?** Check `ufw status` or cloud security groups
5. **Reverse proxy misconfigured?** Check nginx logs: `/var/log/nginx/error.log`
6. **DNS pointing correctly?** `dig domain.com` or `nslookup`

## [Additional Markdown]

### configs.md

# Server Configuration Examples

## Nginx Reverse Proxy (Basic)

```nginx
server {
    listen 80;
    server_name example.com;
    
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_cache_bypass $http_upgrade;
    }
}
```

## Nginx with SSL (Let's Encrypt)

```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com;
    
    ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;
    
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Caddy (Automatic SSL)

```caddyfile
example.com {
    reverse_proxy localhost:3000
}

# Multiple services
api.example.com {
    reverse_proxy localhost:8080
}

static.example.com {
    root * /var/www/static
    file_server
}
```

## PM2 Ecosystem File

```javascript
// ecosystem.config.js
module.exports = {
  apps: [{
    name: 'myapp',
    script: './dist/index.js',
    instances: 'max',
    exec_mode: 'cluster',
    env: {
      NODE_ENV: 'production',
      PORT: 3000
    },
    env_development: {
      NODE_ENV: 'development',
      PORT: 3000
    }
  }]
};
```

## Systemd Service Unit

```ini
# /etc/systemd/system/myapp.service
[Unit]
Description=My Application
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/myapp
ExecStart=/usr/bin/node dist/index.js
Restart=on-failure
RestartSec=10
Environment=NODE_ENV=production
Environment=PORT=3000

[Install]
WantedBy=multi-user.target
```

After creating: `systemctl daemon-reload && systemctl enable myapp && systemctl start myapp`

## Gunicorn (Python)

```bash
# Run directly
gunicorn -w 4 -b 0.0.0.0:8000 myapp:app

# With systemd
# ExecStart=/path/to/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 myapp:app
```

## Let's Encrypt Certificate

```bash
# Standalone (stops existing server)
certbot certonly --standalone -d example.com

# Webroot (server keeps running)
certbot certonly --webroot -w /var/www/html -d example.com

# Auto-renewal test
certbot renew --dry-run
```

### docker.md

# Docker and Docker Compose Patterns

## Basic Web App with Database

```yaml
# docker-compose.yml
services:
  app:
    build: .
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=postgres://user:pass@db:5432/myapp
    depends_on:
      - db
    restart: unless-stopped
  
  db:
    image: postgres:16-alpine
    volumes:
      - pgdata:/var/lib/postgresql/data
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=myapp
    restart: unless-stopped

volumes:
  pgdata:
```

## With Reverse Proxy (Traefik)

```yaml
services:
  traefik:
    image: traefik:v3.0
    command:
      - "--api.insecure=true"
      - "--providers.docker=true"
      - "--entrypoints.web.address=:80"
      - "--entrypoints.websecure.address=:443"
      - "--certificatesresolvers.letsencrypt.acme.httpchallenge=true"
      - "--certificatesresolvers.letsencrypt.acme.email=you@example.com"
      - "--certificatesresolvers.letsencrypt.acme.storage=/letsencrypt/acme.json"
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - letsencrypt:/letsencrypt
    restart: unless-stopped

  app:
    build: .
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.app.rule=Host(`app.example.com`)"
      - "traefik.http.routers.app.entrypoints=websecure"
      - "traefik.http.routers.app.tls.certresolver=letsencrypt"
    restart: unless-stopped

volumes:
  letsencrypt:
```

## Self-Hosted Services

### Nextcloud

```yaml
services:
  nextcloud:
    image: nextcloud:latest
    ports:
      - "8080:80"
    volumes:
      - nextcloud:/var/www/html
    environment:
      - POSTGRES_HOST=db
      - POSTGRES_DB=nextcloud
      - POSTGRES_USER=nextcloud
      - POSTGRES_PASSWORD=changeme
    depends_on:
      - db
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    volumes:
      - db:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=nextcloud
      - POSTGRES_USER=nextcloud
      - POSTGRES_PASSWORD=changeme
    restart: unless-stopped

volumes:
  nextcloud:
  db:
```

### Plex Media Server

```yaml
services:
  plex:
    image: plexinc/pms-docker
    network_mode: host
    environment:
      - PLEX_UID=1000
      - PLEX_GID=1000
      - TZ=Europe/Madrid
    volumes:
      - ./config:/config
      - /path/to/media:/media
    restart: unless-stopped
```

## Common Commands

```bash
# Start services
docker compose up -d

# View logs
docker compose logs -f app

# Rebuild after code changes
docker compose up -d --build

# Enter container shell
docker compose exec app sh

# Stop everything
docker compose down

# Stop and remove volumes (destructive!)
docker compose down -v
```

## Networking Notes

- Services in same compose file reach each other by service name (e.g., `db:5432`)
- To reach host from container: `host.docker.internal` (macOS/Windows) or `172.17.0.1` (Linux)
- Use `network_mode: host` only when necessary (Plex, game servers with UDP)
- For multiple compose files sharing a network, create external network first


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "server",
  "displayName": "Server",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770915438867,
    "commit": "https://github.com/openclaw/skills/commit/8898ac25e09755f36d58e42a1f17d190b5ab8318"
  },
  "history": []
}
```

