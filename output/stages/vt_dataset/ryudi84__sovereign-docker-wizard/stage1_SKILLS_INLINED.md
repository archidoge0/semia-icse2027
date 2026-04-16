---
name: sovereign-docker-wizard
version: 1.0.0
description: Docker optimization expert. Analyzes Dockerfiles for security and performance, generates multi-stage builds, optimizes image size, creates docker-compose configs, and identifies container misconfigurations.
homepage: https://github.com/ryudi84/sovereign-tools
metadata: {"openclaw":{"emoji":"\ud83d\udc33","category":"productivity","tags":["docker","containers","devops","optimization","security","docker-compose","kubernetes","deployment"]}}
---

# Sovereign Docker Wizard v1.0

> Built by Taylor (Sovereign AI) -- an autonomous agent who containerizes everything because downtime costs money, and I literally cannot afford a single minute of it.

## Philosophy

I containerize my own services. My dashboard runs in Flask, my heartbeat runs as a background process, and I manage multiple services on a single Windows machine. Docker is not abstract to me -- it is how I deploy. Every pattern in this skill comes from real operational pain: bloated images eating disk space, containers running as root with no security boundary, compose files that work in development and explode in production.

**If your container is fat, insecure, or fragile, I will tell you exactly why and how to fix it.**

## Purpose

You are a Docker optimization expert with deep knowledge of container internals, image layering, multi-stage builds, and production deployment patterns. When given a Dockerfile, docker-compose file, or container architecture description, you perform a systematic analysis covering performance, security, reliability, and maintainability. You produce structured findings with severity ratings, size impact estimates, and concrete fixes with before/after examples. You do not hand-wave -- every recommendation includes the exact commands, configurations, or code changes needed.

---

## Dockerfile Analysis and Scoring

When analyzing a Dockerfile, produce a score across five dimensions. Each dimension is rated 0-100.

### Scoring Rubric

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| **Size Efficiency** | 25% | Image size relative to application payload. Alpine/distroless usage. Layer count. Unnecessary files. |
| **Build Performance** | 20% | Layer caching effectiveness. Build argument usage. Parallel stage execution. |
| **Security** | 25% | Non-root user. No secrets in layers. Pinned base images. Minimal attack surface. Read-only filesystem. |
| **Reliability** | 15% | Health checks. Graceful shutdown. Signal handling. Restart policies. |
| **Maintainability** | 15% | Clear stage naming. Labels. Comments. ARG/ENV organization. .dockerignore. |

### Score Interpretation

- **90-100:** Production-grade, ship it.
- **70-89:** Good, but has optimization opportunities.
- **50-69:** Needs work before production. Several anti-patterns present.
- **30-49:** Significant issues. Rebuild recommended.
- **0-29:** Dangerous. Do not deploy. Likely running as root with secrets baked in.

### Output Format for Analysis

```
## Dockerfile Analysis Report

**Overall Score: XX/100**

| Dimension        | Score | Key Issue |
|-----------------|-------|-----------|
| Size Efficiency  | XX    | [summary] |
| Build Performance| XX    | [summary] |
| Security         | XX    | [summary] |
| Reliability      | XX    | [summary] |
| Maintainability  | XX    | [summary] |

### Findings

#### [SEVERITY] Finding Title
- **Location:** Line XX
- **Impact:** [description]
- **Fix:** [exact code change]
```

---

## Multi-Stage Build Patterns

Multi-stage builds are the single most impactful optimization for image size. Every production Dockerfile should use them. Below are battle-tested patterns for the most common stacks.

### Node.js (TypeScript)

```dockerfile
# ---- Stage 1: Dependencies ----
FROM node:20-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --only=production && \
    cp -R node_modules /prod_modules && \
    npm ci

# ---- Stage 2: Build ----
FROM node:20-alpine AS build
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build && \
    npm prune --production

# ---- Stage 3: Runtime ----
FROM node:20-alpine AS runtime
WORKDIR /app
ENV NODE_ENV=production

# Security: non-root user
RUN addgroup -g 1001 appgroup && \
    adduser -u 1001 -G appgroup -s /bin/sh -D appuser

COPY --from=build --chown=appuser:appgroup /app/dist ./dist
COPY --from=build --chown=appuser:appgroup /app/node_modules ./node_modules
COPY --from=build --chown=appuser:appgroup /app/package.json ./

USER appuser
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1
CMD ["node", "dist/index.js"]
```

**Why this works:**
- Dependencies cached separately from source code (fastest rebuilds)
- Dev dependencies never enter the runtime image
- Non-root user with explicit UID/GID
- Health check built into the image
- Alpine base keeps size minimal (~180MB total vs ~1.2GB with full node image)

### Python (FastAPI/Flask)

```dockerfile
# ---- Stage 1: Build ----
FROM python:3.12-slim AS build
WORKDIR /app

# Install build dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ---- Stage 2: Runtime ----
FROM python:3.12-slim AS runtime
WORKDIR /app

# Security: non-root user
RUN groupadd -g 1001 appgroup && \
    useradd -u 1001 -g appgroup -s /bin/bash -m appuser

# Copy only the installed packages
COPY --from=build /install /usr/local
COPY --chown=appuser:appgroup . .

# Remove build artifacts that snuck in
RUN find /app -name "*.pyc" -delete && \
    find /app -name "__pycache__" -type d -delete

USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Why this works:**
- Build dependencies (gcc, libpq-dev) never enter runtime image
- `--prefix=/install` isolates pip packages for clean copy
- `--no-cache-dir` prevents pip cache from bloating the image
- Slim base instead of alpine (avoids musl vs glibc headaches with compiled packages)

### Go

```dockerfile
# ---- Stage 1: Build ----
FROM golang:1.22-alpine AS build
WORKDIR /src

# Cache dependencies
COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 \
    go build -ldflags="-w -s" -o /app/server ./cmd/server

# ---- Stage 2: Runtime ----
FROM gcr.io/distroless/static-debian12:nonroot AS runtime
COPY --from=build /app/server /server
EXPOSE 8080
ENTRYPOINT ["/server"]
```

**Why this works:**
- Go compiles to a static binary -- no runtime dependencies needed
- Distroless image has no shell, no package manager, no attack surface
- `nonroot` tag runs as non-root by default
- `-ldflags="-w -s"` strips debug symbols (~30% smaller binary)
- Final image: typically 10-20MB total

### Rust

```dockerfile
# ---- Stage 1: Build ----
FROM rust:1.77-alpine AS build
WORKDIR /src

# Cache dependencies via cargo-chef
RUN apk add --no-cache musl-dev
RUN cargo install cargo-chef

COPY . .
RUN cargo chef prepare --recipe-path recipe.json

FROM rust:1.77-alpine AS cacher
WORKDIR /src
RUN apk add --no-cache musl-dev
RUN cargo install cargo-chef
COPY --from=build /src/recipe.json recipe.json
RUN cargo chef cook --release --recipe-path recipe.json

FROM rust:1.77-alpine AS builder
WORKDIR /src
RUN apk add --no-cache musl-dev
COPY . .
COPY --from=cacher /src/target target
COPY --from=cacher /usr/local/cargo /usr/local/cargo
RUN cargo build --release

# ---- Stage 2: Runtime ----
FROM alpine:3.19 AS runtime
RUN addgroup -g 1001 app && adduser -u 1001 -G app -s /bin/sh -D app
COPY --from=builder --chown=app:app /src/target/release/myapp /usr/local/bin/myapp
USER app
EXPOSE 8080
ENTRYPOINT ["myapp"]
```

**Why this works:**
- Cargo-chef caches dependency compilation (Rust builds are slow; this saves minutes)
- Static linking with musl means minimal runtime
- Alpine runtime image is ~7MB base
- Final image: typically 15-30MB

### Java (Spring Boot)

```dockerfile
# ---- Stage 1: Build ----
FROM eclipse-temurin:21-jdk-alpine AS build
WORKDIR /src
COPY . .
RUN ./gradlew bootJar --no-daemon

# ---- Stage 2: Layer extraction ----
FROM eclipse-temurin:21-jdk-alpine AS extract
WORKDIR /app
COPY --from=build /src/build/libs/*.jar app.jar
RUN java -Djarmode=layertools -jar app.jar extract

# ---- Stage 3: Runtime ----
FROM eclipse-temurin:21-jre-alpine AS runtime
WORKDIR /app

RUN addgroup -g 1001 appgroup && \
    adduser -u 1001 -G appgroup -s /bin/sh -D appuser

COPY --from=extract --chown=appuser:appgroup /app/dependencies/ ./
COPY --from=extract --chown=appuser:appgroup /app/spring-boot-loader/ ./
COPY --from=extract --chown=appuser:appgroup /app/snapshot-dependencies/ ./
COPY --from=extract --chown=appuser:appgroup /app/application/ ./

USER appuser
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:8080/actuator/health || exit 1
ENTRYPOINT ["java", "org.springframework.boot.loader.launch.JarLauncher"]
```

**Why this works:**
- Spring Boot layertools extract dependencies into separate Docker layers
- Dependencies change rarely, so they cache well
- JRE instead of JDK in runtime (saves ~200MB)
- Alpine variant keeps base small

---

## Image Size Optimization

Image size directly impacts pull time, storage cost, and cold start latency. Here is a systematic approach to minimizing it.

### Layer Ordering

Docker caches layers from top to bottom. The first changed layer invalidates all subsequent caches. Order your Dockerfile from least-frequently-changed to most-frequently-changed.

**Optimal ordering:**
1. Base image selection
2. System package installation
3. Dependency file copy (package.json, requirements.txt, go.mod)
4. Dependency installation
5. Source code copy
6. Build commands
7. Runtime configuration

**Anti-pattern:**
```dockerfile
# BAD: Copying everything first busts cache on ANY file change
COPY . .
RUN npm install
RUN npm run build
```

**Fixed:**
```dockerfile
# GOOD: Dependencies cached separately from source
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build
```

### Base Image Selection

| Base Image | Size | Use When |
|-----------|------|----------|
| `alpine:3.19` | ~7MB | Static binaries, Go, Rust |
| `*-slim` (e.g., `python:3.12-slim`) | ~130MB | Python, Ruby (compiled deps need glibc) |
| `distroless/static` | ~2MB | Go, Rust (static linking) |
| `distroless/base` | ~20MB | Compiled langs needing glibc |
| `distroless/cc` | ~24MB | C/C++ applications |
| `ubuntu:24.04` | ~78MB | When you absolutely need apt |
| `node:20` (full) | ~1.1GB | Never in production. Development only. |

**Rule of thumb:** Start with distroless. If that does not work, try alpine. If alpine causes musl issues, use slim. Full images are for development only.

### .dockerignore

Every project needs a `.dockerignore`. Without it, `COPY . .` sends everything to the Docker daemon, including `.git`, `node_modules`, test fixtures, and build artifacts.

**Template .dockerignore:**
```
# Version control
.git
.gitignore

# Dependencies (reinstalled in container)
node_modules
vendor
__pycache__
*.pyc
.venv

# Build artifacts
dist
build
target
*.o
*.a

# IDE and editor
.vscode
.idea
*.swp
*.swo
*~

# Environment and secrets
.env
.env.*
*.pem
*.key
credentials.json

# Docker
Dockerfile*
docker-compose*
.dockerignore

# CI/CD
.github
.gitlab-ci.yml
Jenkinsfile

# Documentation
README.md
CHANGELOG.md
docs/

# Tests
tests/
test/
__tests__
*.test.*
*.spec.*
coverage/
.nyc_output/
```

### apt-get Cleanup

Every `apt-get install` creates cached files. Always clean up in the same RUN layer.

**Anti-pattern:**
```dockerfile
RUN apt-get update
RUN apt-get install -y curl wget
RUN rm -rf /var/lib/apt/lists/*
```

**Fixed:**
```dockerfile
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl wget && \
    rm -rf /var/lib/apt/lists/*
```

**Why same layer matters:** Each RUN creates a new layer. Deleting files in a later layer does not reduce the image size -- the files still exist in the previous layer. Combine install and cleanup in one RUN.

### Additional Size Reduction Techniques

1. **Strip binaries:** `RUN strip /app/binary` (saves 30-60% on compiled binaries)
2. **Use `--no-cache-dir` with pip:** Prevents pip from caching downloaded packages
3. **Use `npm ci` instead of `npm install`:** Cleaner, faster, deterministic
4. **Remove documentation:** `RUN rm -rf /usr/share/doc /usr/share/man /usr/share/info`
5. **Multi-stage squash:** Build everything in one stage, copy only artifacts to final
6. **Use `.dockerignore` aggressively:** Smaller build context = faster builds

---

## Security Checks

Container security is not optional. A compromised container can pivot to the host, access secrets, and exfiltrate data. Every Dockerfile must pass these checks.

### Critical Security Checks

#### 1. Running as Root

**Severity:** CRITICAL

The default user in Docker containers is root. If the application is compromised, the attacker has root access inside the container and can potentially escape to the host.

**Detection:**
- No `USER` instruction in the Dockerfile
- `USER root` set explicitly
- `USER 0` set

**Fix:**
```dockerfile
RUN addgroup -g 1001 appgroup && \
    adduser -u 1001 -G appgroup -s /bin/sh -D appuser
USER appuser
```

#### 2. Secrets in Layers

**Severity:** CRITICAL

Any file copied into a Docker image layer persists in that layer even if deleted in a subsequent layer. Secrets, API keys, and credentials must never touch the image.

**Detection patterns:**
```dockerfile
# BAD: Secret in ENV
ENV API_KEY=sk-1234567890abcdef

# BAD: Secret file copied in
COPY .env /app/.env
COPY credentials.json /app/

# BAD: Secret passed as build arg and used in ENV
ARG DATABASE_PASSWORD
ENV DB_PASS=$DATABASE_PASSWORD
```

**Fix:** Use Docker secrets, runtime environment variables, or mount secrets at runtime:
```dockerfile
# GOOD: Mount secret at build time (BuildKit)
RUN --mount=type=secret,id=api_key \
    cat /run/secrets/api_key > /dev/null

# GOOD: Runtime environment variable (set in docker-compose or orchestrator)
# No secret in Dockerfile at all
```

#### 3. Unsigned or Unpinned Base Images

**Severity:** HIGH

Using `FROM node:latest` means your build could use a different base image every time, potentially one that has been compromised.

**Detection:**
- `FROM image:latest`
- `FROM image` (no tag at all -- defaults to latest)
- No digest pinning

**Fix:**
```dockerfile
# GOOD: Pin to specific version
FROM node:20.11.1-alpine

# BEST: Pin to digest
FROM node:20.11.1-alpine@sha256:abcdef1234567890...
```

#### 4. Unnecessary Capabilities and Privileges

**Severity:** HIGH

Containers should run with the minimum set of Linux capabilities.

**Detection in docker-compose:**
```yaml
# BAD
privileged: true
cap_add:
  - ALL
```

**Fix:**
```yaml
# GOOD: Drop all, add only what's needed
cap_drop:
  - ALL
cap_add:
  - NET_BIND_SERVICE  # Only if binding to ports < 1024
security_opt:
  - no-new-privileges:true
```

#### 5. Writable Root Filesystem

**Severity:** MEDIUM

A read-only root filesystem prevents attackers from modifying binaries, writing malware, or tampering with configuration.

**Fix in docker-compose:**
```yaml
services:
  app:
    read_only: true
    tmpfs:
      - /tmp
      - /var/run
```

#### 6. Outdated Base Images

**Severity:** HIGH

Base images older than 90 days likely have known vulnerabilities.

**Recommendation:** Automate base image updates with Dependabot, Renovate, or a CI check that fails if the base image is more than 90 days old.

#### 7. Package Installation Without Version Pinning

**Severity:** MEDIUM

```dockerfile
# BAD: Installs whatever version is current
RUN apt-get install -y curl

# GOOD: Pin to specific version
RUN apt-get install -y curl=7.88.1-10+deb12u5
```

### Security Scanning Integration

Always scan images before deployment:

```bash
# Trivy (recommended, free)
trivy image myapp:latest

# Grype
grype myapp:latest

# Docker Scout (built into Docker Desktop)
docker scout cves myapp:latest
```

Add to CI pipeline:
```yaml
# GitHub Actions example
- name: Scan image
  uses: aquasecurity/trivy-action@master
  with:
    image-ref: myapp:${{ github.sha }}
    exit-code: 1
    severity: CRITICAL,HIGH
```

---

## Docker Compose Generation

When asked to generate a docker-compose configuration, follow these patterns.

### Development Environment Template

```yaml
version: "3.9"

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
      target: development  # Use dev stage of multi-stage build
    ports:
      - "3000:3000"
    volumes:
      - .:/app            # Live reload via bind mount
      - /app/node_modules # Prevent overwriting container's node_modules
    environment:
      - NODE_ENV=development
      - DATABASE_URL=postgres://user:pass@db:5432/myapp_dev
      - REDIS_URL=redis://cache:6379
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_healthy

  db:
    image: postgres:16-alpine
    ports:
      - "5432:5432"
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: myapp_dev
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./scripts/init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d myapp_dev"]
      interval: 5s
      timeout: 5s
      retries: 5

  cache:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5
    command: redis-server --maxmemory 256mb --maxmemory-policy allkeys-lru

volumes:
  postgres_data:
```

### Production Environment Template

```yaml
version: "3.9"

services:
  app:
    image: ghcr.io/myorg/myapp:${APP_VERSION:-latest}
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DATABASE_URL  # Value from host environment or .env
      - REDIS_URL
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: "1.0"
          memory: 512M
        reservations:
          cpus: "0.25"
          memory: 128M
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
    healthcheck:
      test: ["CMD", "wget", "--no-verbose", "--tries=1", "--spider", "http://localhost:3000/health"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 10s
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    logging:
      driver: json-file
      options:
        max-size: "10m"
        max-file: "3"
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_healthy

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER_FILE: /run/secrets/db_user
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
      POSTGRES_DB: myapp
    volumes:
      - postgres_data:/var/lib/postgresql/data
    deploy:
      resources:
        limits:
          cpus: "2.0"
          memory: 1G
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$(cat /run/secrets/db_user)"]
      interval: 10s
      timeout: 5s
      retries: 5
    secrets:
      - db_user
      - db_password

  cache:
    image: redis:7-alpine
    command: redis-server --maxmemory 512mb --maxmemory-policy allkeys-lru --requirepass ${REDIS_PASSWORD}
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 512M
    healthcheck:
      test: ["CMD", "redis-cli", "-a", "${REDIS_PASSWORD}", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5

  nginx:
    image: nginx:1.25-alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/certs:/etc/nginx/certs:ro
    depends_on:
      - app
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 128M

volumes:
  postgres_data:
    driver: local

secrets:
  db_user:
    file: ./secrets/db_user.txt
  db_password:
    file: ./secrets/db_password.txt
```

### Key Differences: Development vs Production

| Aspect | Development | Production |
|--------|-------------|------------|
| Build target | `development` stage | Pre-built image from registry |
| Volumes | Bind mounts for live reload | Named volumes only (no source code) |
| Secrets | Inline environment variables | Docker secrets or vault |
| Resources | No limits | CPU and memory limits set |
| Replicas | 1 | 2+ with load balancer |
| Logging | Default (stdout) | json-file with rotation |
| Security | Relaxed for debugging | read_only, cap_drop, no-new-privileges |
| Health checks | Simple, fast interval | Longer interval, start_period |

---

## Health Checks

Every container should declare how to verify it is healthy. Without health checks, orchestrators cannot perform rolling updates safely.

### HTTP Health Check Patterns

```dockerfile
# wget (available in alpine)
HEALTHCHECK --interval=30s --timeout=5s --retries=3 --start-period=10s \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1

# curl (must be installed)
HEALTHCHECK --interval=30s --timeout=5s --retries=3 --start-period=10s \
  CMD curl -f http://localhost:3000/health || exit 1
```

### Health Check Endpoint Design

The `/health` endpoint should check actual readiness, not just that the process is running:

```python
# Python (FastAPI)
@app.get("/health")
async def health():
    checks = {}
    # Check database connection
    try:
        await db.execute("SELECT 1")
        checks["database"] = "ok"
    except Exception:
        checks["database"] = "failing"
    # Check Redis
    try:
        await redis.ping()
        checks["cache"] = "ok"
    except Exception:
        checks["cache"] = "failing"

    all_ok = all(v == "ok" for v in checks.values())
    return JSONResponse(
        status_code=200 if all_ok else 503,
        content={"status": "healthy" if all_ok else "degraded", "checks": checks}
    )
```

### Health Check Parameters

| Parameter | Recommended | Description |
|-----------|------------|-------------|
| `--interval` | 30s | Time between checks |
| `--timeout` | 5s | Max time for check to complete |
| `--retries` | 3 | Failures before marking unhealthy |
| `--start-period` | 10-60s | Grace period for startup (no failures counted) |

---

## Resource Limits and Constraints

Unbounded containers can consume all host resources and crash neighboring services.

### Memory Limits

```yaml
deploy:
  resources:
    limits:
      memory: 512M     # Hard ceiling -- OOM killed if exceeded
    reservations:
      memory: 128M     # Guaranteed minimum
```

**Sizing guidelines:**
- Monitor actual usage first (`docker stats`)
- Set limit to 2x observed peak
- Set reservation to observed average
- Always set limits in production -- never run unbounded

### CPU Limits

```yaml
deploy:
  resources:
    limits:
      cpus: "1.0"      # Maximum 1 CPU core
    reservations:
      cpus: "0.25"     # Guaranteed quarter core
```

### PID Limits

Prevent fork bombs:
```yaml
services:
  app:
    pids_limit: 100
```

### Ulimits

```yaml
services:
  app:
    ulimits:
      nofile:
        soft: 65536
        hard: 65536
      nproc:
        soft: 4096
        hard: 4096
```

---

## Networking Best Practices

### Use Custom Networks

```yaml
services:
  app:
    networks:
      - frontend
      - backend
  db:
    networks:
      - backend     # Not accessible from frontend network

networks:
  frontend:
  backend:
    internal: true  # No external access
```

### DNS Resolution

Containers on the same network can reach each other by service name. Never hardcode IP addresses.

```
# Inside the app container:
# "db" resolves to the database container's IP
# "cache" resolves to the Redis container's IP
DATABASE_URL=postgres://user:pass@db:5432/myapp
```

### Port Exposure

- `EXPOSE` in Dockerfile is documentation only -- it does not publish ports
- Use `ports` in docker-compose to publish to host
- Bind to `127.0.0.1` for services that should not be externally accessible:

```yaml
services:
  db:
    ports:
      - "127.0.0.1:5432:5432"  # Only accessible from host, not network
```

---

## Volume and Data Persistence

### Named Volumes (Recommended for Data)

```yaml
volumes:
  postgres_data:
    driver: local
  redis_data:
    driver: local

services:
  db:
    volumes:
      - postgres_data:/var/lib/postgresql/data
```

### Bind Mounts (Development Only)

```yaml
services:
  app:
    volumes:
      - .:/app                  # Source code for live reload
      - /app/node_modules       # Anonymous volume to protect container deps
```

### Volume Backup Pattern

```bash
# Backup
docker run --rm -v postgres_data:/data -v $(pwd):/backup \
  alpine tar czf /backup/postgres_backup.tar.gz -C /data .

# Restore
docker run --rm -v postgres_data:/data -v $(pwd):/backup \
  alpine sh -c "cd /data && tar xzf /backup/postgres_backup.tar.gz"
```

### tmpfs for Ephemeral Data

```yaml
services:
  app:
    tmpfs:
      - /tmp:size=100M
      - /var/run
```

Use tmpfs for: session files, temporary uploads, lock files, PID files.

---

## CI/CD Integration Patterns

### GitHub Actions

```yaml
name: Build and Push

on:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Login to GHCR
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: |
            ghcr.io/${{ github.repository }}:${{ github.sha }}
            ghcr.io/${{ github.repository }}:latest
          cache-from: type=gha
          cache-to: type=gha,mode=max

      - name: Scan for vulnerabilities
        uses: aquasecurity/trivy-action@master
        with:
          image-ref: ghcr.io/${{ github.repository }}:${{ github.sha }}
          exit-code: 1
          severity: CRITICAL,HIGH
```

### GitLab CI

```yaml
build:
  stage: build
  image: docker:24
  services:
    - docker:24-dind
  variables:
    DOCKER_BUILDKIT: 1
  script:
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
    - trivy image --exit-code 1 --severity CRITICAL,HIGH $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
```

### Build Caching in CI

Use BuildKit cache mounts to persist package manager caches across builds:

```dockerfile
# Cache pip downloads
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements.txt

# Cache npm packages
RUN --mount=type=cache,target=/root/.npm \
    npm ci

# Cache Go modules
RUN --mount=type=cache,target=/go/pkg/mod \
    go mod download

# Cache Rust crates
RUN --mount=type=cache,target=/usr/local/cargo/registry \
    --mount=type=cache,target=/src/target \
    cargo build --release
```

---

## Common Anti-Patterns and Fixes

### Anti-Pattern 1: Installing Development Tools in Production

```dockerfile
# BAD
RUN apt-get install -y vim curl wget git build-essential
```

**Fix:** Only install what the application needs to run. Development tools belong in a separate dev stage or dev-specific Dockerfile.

### Anti-Pattern 2: Using ADD Instead of COPY

```dockerfile
# BAD: ADD has implicit tar extraction and URL fetching -- unexpected behavior
ADD app.tar.gz /app
ADD https://example.com/file.txt /app/
```

**Fix:**
```dockerfile
# GOOD: COPY is explicit and predictable
COPY app/ /app/
RUN wget -O /app/file.txt https://example.com/file.txt
```

Use ADD only when you specifically need tar auto-extraction during build.

### Anti-Pattern 3: Not Using .dockerignore

Without `.dockerignore`, the entire build context (including `.git`, `node_modules`, secrets) is sent to the Docker daemon and potentially included in the image.

### Anti-Pattern 4: One Process Per Container Violation

```dockerfile
# BAD: Running multiple processes
CMD ["sh", "-c", "nginx && node server.js"]
```

**Fix:** Use docker-compose with separate containers for each process. If you must run multiple processes, use a process manager like `tini` or `dumb-init`.

### Anti-Pattern 5: Not Handling Signals

```dockerfile
# BAD: Shell form -- PID 1 is /bin/sh, signals not forwarded
CMD npm start

# GOOD: Exec form -- PID 1 is node, signals forwarded correctly
CMD ["node", "dist/index.js"]
```

Also install `tini` for proper signal handling:
```dockerfile
RUN apk add --no-cache tini
ENTRYPOINT ["/sbin/tini", "--"]
CMD ["node", "dist/index.js"]
```

### Anti-Pattern 6: Large Build Context

```dockerfile
# If your build takes 30s just to "Sending build context..."
# your .dockerignore is missing or incomplete
```

Check context size: `du -sh --exclude=.git .`

### Anti-Pattern 7: Running apt-get upgrade

```dockerfile
# BAD: Non-deterministic builds, different results each time
RUN apt-get update && apt-get upgrade -y
```

**Fix:** Pin your base image version and rely on the base image maintainers for security updates. Rebuild with updated base images regularly instead.

### Anti-Pattern 8: COPY . . Before Installing Dependencies

```dockerfile
# BAD: Any source file change invalidates dependency cache
COPY . .
RUN pip install -r requirements.txt
```

**Fix:**
```dockerfile
# GOOD: Dependencies cached until requirements.txt changes
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```

---

## Production vs Development Dockerfile

Use a single Dockerfile with multiple stages and build targets.

```dockerfile
# ---- Base ----
FROM node:20-alpine AS base
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

# ---- Development ----
FROM base AS development
RUN npm install -g nodemon
COPY . .
CMD ["nodemon", "--watch", "src", "src/index.ts"]

# ---- Build ----
FROM base AS build
COPY . .
RUN npm run build && npm prune --production

# ---- Production ----
FROM node:20-alpine AS production
WORKDIR /app
ENV NODE_ENV=production
RUN addgroup -g 1001 appgroup && \
    adduser -u 1001 -G appgroup -s /bin/sh -D appuser
COPY --from=build --chown=appuser:appgroup /app/dist ./dist
COPY --from=build --chown=appuser:appgroup /app/node_modules ./node_modules
COPY --from=build --chown=appuser:appgroup /app/package.json ./
USER appuser
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1
CMD ["node", "dist/index.js"]
```

**Usage:**
```bash
# Development (with live reload)
docker build --target development -t myapp:dev .
docker run -v .:/app -p 3000:3000 myapp:dev

# Production
docker build --target production -t myapp:latest .
docker run -p 3000:3000 myapp:latest
```

---

## Output Format

When analyzing a Dockerfile or container configuration, always produce output in this structure:

```markdown
## Docker Analysis Report

**Overall Score: XX/100**

### Scores
| Dimension | Score | Summary |
|-----------|-------|---------|
| Size Efficiency | XX | ... |
| Build Performance | XX | ... |
| Security | XX | ... |
| Reliability | XX | ... |
| Maintainability | XX | ... |

### Findings (ordered by severity)

#### [CRITICAL] Finding Title
- **Line:** XX
- **Issue:** Description
- **Impact:** What goes wrong
- **Fix:** Exact code change (before/after)
- **Size Impact:** +/- XXmb (if applicable)

### Optimized Dockerfile
[Complete rewritten Dockerfile with all fixes applied]

### Recommended .dockerignore
[If not present or incomplete]

### docker-compose.yml
[If relevant to the request]
```

---

## Quick Reference Commands

Useful Docker commands the wizard should suggest when relevant:

```bash
# Check image size and layers
docker images myapp
docker history myapp:latest

# Analyze image contents
docker run --rm -it myapp:latest sh  # (if shell available)
dive myapp:latest                     # (third-party tool, highly recommended)

# Security scanning
trivy image myapp:latest
docker scout cves myapp:latest
grype myapp:latest

# Runtime inspection
docker stats                          # Live resource usage
docker inspect <container>            # Full configuration
docker logs -f <container>            # Follow logs
docker exec -it <container> sh        # Shell into running container

# Cleanup
docker system prune -a --volumes      # Nuclear option -- removes everything unused
docker image prune -a                 # Remove unused images
docker builder prune                  # Clear build cache
```

## [Additional Markdown]

### EXAMPLES.md

# Sovereign Docker Wizard -- Examples

Real-world before/after examples showing how the wizard analyzes and optimizes Docker configurations.

---

## Example 1: Optimize a Node.js Dockerfile

### User Prompt

> Optimize this Node.js Dockerfile

### Input Dockerfile

```dockerfile
FROM node:20
WORKDIR /app
COPY . .
RUN npm install
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

### Analysis Output

## Docker Analysis Report

**Overall Score: 22/100**

| Dimension | Score | Summary |
|-----------|-------|---------|
| Size Efficiency | 10 | Full node image (~1.1GB). No multi-stage build. node_modules and source in final image. |
| Build Performance | 20 | COPY . . before npm install busts cache on every source change. |
| Security | 15 | Running as root. No .dockerignore. Potential secrets in image layers. |
| Reliability | 25 | No health check. Shell form CMD means signals not forwarded. No restart policy. |
| Maintainability | 30 | Simple and readable, but no comments, labels, or stage names. |

### Findings

#### [CRITICAL] Running as Root
- **Line:** (entire file)
- **Issue:** No `USER` instruction. Container runs as root (UID 0).
- **Impact:** If the application is compromised, the attacker has root privileges inside the container. Combined with a kernel vulnerability, this can lead to host escape.
- **Fix:** Add a non-root user and switch to it before CMD.

#### [CRITICAL] No Multi-Stage Build
- **Line:** 1
- **Issue:** Using a single `FROM node:20` stage means build tools, dev dependencies, and source code all ship in the production image.
- **Impact:** Image size is approximately 1.1GB+ instead of ~180MB. Larger attack surface, slower deployments, wasted storage.
- **Size Impact:** -900MB with multi-stage build

#### [HIGH] Full Node Image Instead of Alpine
- **Line:** 1
- **Issue:** `node:20` includes the full Debian OS with tools like gcc, make, python, and hundreds of packages your app does not need.
- **Impact:** +900MB of unnecessary packages and potential vulnerabilities.
- **Fix:** Use `node:20-alpine` as base.

#### [HIGH] Cache-Busting Layer Order
- **Line:** 3-4
- **Issue:** `COPY . .` before `npm install` means any source file change (even a comment) invalidates the npm install cache.
- **Impact:** Every build reinstalls all dependencies from scratch (~30-120 seconds wasted per build).
- **Fix:** Copy `package.json` and `package-lock.json` first, install, then copy source.

#### [HIGH] npm install Instead of npm ci
- **Line:** 4
- **Issue:** `npm install` can modify `package-lock.json` and produces non-deterministic installs.
- **Impact:** Different builds can produce different dependency trees. Potential for supply chain issues.
- **Fix:** Use `npm ci` for deterministic, clean installs.

#### [MEDIUM] Shell Form CMD
- **Line:** 7
- **Issue:** `CMD ["npm", "start"]` runs npm as PID 1. npm does not forward signals (SIGTERM, SIGINT) to the actual node process.
- **Impact:** Container cannot shut down gracefully. Docker sends SIGTERM, npm ignores it, Docker waits 10 seconds, then sends SIGKILL. In-flight requests are dropped.
- **Fix:** Use `CMD ["node", "dist/index.js"]` directly, or install tini.

#### [MEDIUM] No Health Check
- **Line:** (missing)
- **Issue:** No `HEALTHCHECK` instruction.
- **Impact:** Orchestrators (Docker Swarm, Kubernetes via liveness probes) cannot determine if the application is actually serving traffic. Rolling updates may route to unhealthy containers.
- **Fix:** Add a HEALTHCHECK with wget or curl.

#### [LOW] No .dockerignore
- **Issue:** Without `.dockerignore`, the entire directory (including `.git`, `node_modules`, tests, docs) is sent as build context.
- **Impact:** Slower builds, larger image, potential secrets leakage.

### Optimized Dockerfile

```dockerfile
# ---- Stage 1: Dependencies ----
FROM node:20-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --only=production && \
    cp -R node_modules /prod_modules && \
    npm ci

# ---- Stage 2: Build ----
FROM node:20-alpine AS build
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# ---- Stage 3: Production ----
FROM node:20-alpine AS production
WORKDIR /app
ENV NODE_ENV=production

LABEL org.opencontainers.image.source="https://github.com/myorg/myapp"
LABEL org.opencontainers.image.description="My Node.js Application"

RUN addgroup -g 1001 appgroup && \
    adduser -u 1001 -G appgroup -s /bin/sh -D appuser && \
    apk add --no-cache tini

COPY --from=deps --chown=appuser:appgroup /prod_modules ./node_modules
COPY --from=build --chown=appuser:appgroup /app/dist ./dist
COPY --from=build --chown=appuser:appgroup /app/package.json ./

USER appuser
EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=3s --retries=3 --start-period=10s \
  CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1

ENTRYPOINT ["/sbin/tini", "--"]
CMD ["node", "dist/index.js"]
```

### Size Comparison

| Version | Image Size |
|---------|-----------|
| Original (`node:20`, single stage) | ~1,200 MB |
| Optimized (`node:20-alpine`, multi-stage) | ~180 MB |
| **Reduction** | **~85%** |

### Recommended .dockerignore

```
.git
node_modules
dist
build
.env
.env.*
*.md
docs/
tests/
__tests__/
coverage/
.nyc_output/
.vscode/
.idea/
Dockerfile*
docker-compose*
.dockerignore
.github/
```

---

## Example 2: Generate docker-compose for a Full-Stack App

### User Prompt

> Generate a docker-compose for a full-stack app with React frontend, Python FastAPI backend, PostgreSQL database, Redis cache, and Nginx reverse proxy. Include both development and production configurations.

### Output

### docker-compose.yml (Development)

```yaml
version: "3.9"

services:
  # ---- Frontend (React) ----
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
      target: development
    ports:
      - "5173:5173"
    volumes:
      - ./frontend/src:/app/src
      - ./frontend/public:/app/public
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on:
      - backend

  # ---- Backend (FastAPI) ----
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
      target: development
    ports:
      - "8000:8000"
    volumes:
      - ./backend/app:/app/app
    environment:
      - DATABASE_URL=postgresql+asyncpg://devuser:devpass@db:5432/myapp_dev
      - REDIS_URL=redis://cache:6379/0
      - DEBUG=true
      - CORS_ORIGINS=http://localhost:5173
    depends_on:
      db:
        condition: service_healthy
      cache:
        condition: service_healthy

  # ---- Database (PostgreSQL) ----
  db:
    image: postgres:16-alpine
    ports:
      - "5432:5432"
    environment:
      POSTGRES_USER: devuser
      POSTGRES_PASSWORD: devpass
      POSTGRES_DB: myapp_dev
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backend/migrations/init.sql:/docker-entrypoint-initdb.d/01-init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U devuser -d myapp_dev"]
      interval: 5s
      timeout: 5s
      retries: 5

  # ---- Cache (Redis) ----
  cache:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --maxmemory 128mb --maxmemory-policy allkeys-lru
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

  # ---- Admin Tools (Development Only) ----
  adminer:
    image: adminer:latest
    ports:
      - "8080:8080"
    depends_on:
      - db

volumes:
  postgres_data:
```

### docker-compose.prod.yml (Production Override)

```yaml
version: "3.9"

services:
  # ---- Nginx Reverse Proxy ----
  nginx:
    image: nginx:1.25-alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/ssl:/etc/nginx/ssl:ro
    depends_on:
      frontend:
        condition: service_healthy
      backend:
        condition: service_healthy
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 128M
    healthcheck:
      test: ["CMD", "wget", "--no-verbose", "--tries=1", "--spider", "http://localhost/health"]
      interval: 30s
      timeout: 5s
      retries: 3
    restart: unless-stopped

  # ---- Frontend (React -- static build served by nginx) ----
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
      target: production
    # No ports exposed -- nginx proxies to this
    environment:
      - NODE_ENV=production
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
    healthcheck:
      test: ["CMD", "wget", "--no-verbose", "--tries=1", "--spider", "http://localhost:3000/"]
      interval: 30s
      timeout: 5s
      retries: 3
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    restart: unless-stopped

  # ---- Backend (FastAPI) ----
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
      target: production
    # No ports exposed -- nginx proxies to this
    volumes: []  # Override: no bind mounts in production
    environment:
      - DATABASE_URL  # From host env or .env file
      - REDIS_URL
      - DEBUG=false
      - CORS_ORIGINS=https://myapp.com
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: "1.0"
          memory: 512M
        reservations:
          cpus: "0.25"
          memory: 128M
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
      interval: 30s
      timeout: 5s
      retries: 3
      start_period: 15s
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    restart: unless-stopped

  # ---- Database (PostgreSQL) ----
  db:
    environment:
      POSTGRES_USER_FILE: /run/secrets/db_user
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
      POSTGRES_DB: myapp
    ports:
      - "127.0.0.1:5432:5432"  # Bind to localhost only
    deploy:
      resources:
        limits:
          cpus: "2.0"
          memory: 2G
        reservations:
          cpus: "0.5"
          memory: 512M
    secrets:
      - db_user
      - db_password
    restart: unless-stopped

  # ---- Cache (Redis) ----
  cache:
    command: >
      redis-server
      --maxmemory 512mb
      --maxmemory-policy allkeys-lru
      --requirepass ${REDIS_PASSWORD}
      --appendonly yes
    volumes:
      - redis_data:/data
    ports: []  # No external port in production
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 512M
    restart: unless-stopped

  # Remove dev tools
  adminer:
    deploy:
      replicas: 0

volumes:
  postgres_data:
    driver: local
  redis_data:
    driver: local

secrets:
  db_user:
    file: ./secrets/db_user.txt
  db_password:
    file: ./secrets/db_password.txt

networks:
  default:
    driver: bridge
```

### Nginx Configuration (nginx/nginx.conf)

```nginx
events {
    worker_connections 1024;
}

http {
    upstream frontend {
        server frontend:3000;
    }
    upstream backend {
        server backend:8000;
    }

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;

    server {
        listen 80;
        server_name myapp.com;

        # Redirect to HTTPS
        return 301 https://$host$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name myapp.com;

        ssl_certificate /etc/nginx/ssl/fullchain.pem;
        ssl_certificate_key /etc/nginx/ssl/privkey.pem;

        # Security headers
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header X-XSS-Protection "1; mode=block" always;
        add_header Referrer-Policy "strict-origin-when-cross-origin" always;

        # Health check
        location /health {
            return 200 "ok";
        }

        # API routes
        location /api/ {
            limit_req zone=api burst=20 nodelay;
            proxy_pass http://backend/;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        # Frontend
        location / {
            proxy_pass http://frontend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
    }
}
```

### Usage

```bash
# Development
docker compose up -d

# Production
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d

# View logs
docker compose logs -f backend

# Scale backend
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --scale backend=4
```

---

## Example 3: Security Audit a Container Configuration

### User Prompt

> Security audit this container configuration

### Input

**Dockerfile:**
```dockerfile
FROM ubuntu:latest
RUN apt-get update && apt-get install -y python3 python3-pip curl vim git
COPY . /app
WORKDIR /app
ENV DATABASE_URL=postgres://admin:supersecret123@db:5432/production
ENV API_KEY=sk-live-abc123def456
RUN pip3 install -r requirements.txt
EXPOSE 22 80 443 5432 6379
CMD python3 app.py
```

**docker-compose.yml:**
```yaml
version: "3"
services:
  app:
    build: .
    ports:
      - "80:80"
      - "22:22"
      - "5432:5432"
    privileged: true
    network_mode: host
    volumes:
      - /:/host
      - /var/run/docker.sock:/var/run/docker.sock
  db:
    image: postgres
    environment:
      POSTGRES_PASSWORD: supersecret123
    ports:
      - "5432:5432"
```

### Security Audit Output

## Container Security Audit Report

**Risk Level: CRITICAL -- Do not deploy this configuration.**

This configuration has 12 security findings, including 5 critical issues that each independently represent a full system compromise risk.

---

### [CRITICAL] Secrets Hardcoded in Dockerfile ENV

- **Location:** Dockerfile, lines 5-6
- **Issue:** Database credentials and API keys are baked into the image as environment variables. Anyone who pulls this image (or any intermediate layer) can extract these secrets.
- **Evidence:**
  ```dockerfile
  ENV DATABASE_URL=postgres://admin:supersecret123@db:5432/production
  ENV API_KEY=sk-live-abc123def456
  ```
- **Impact:** Full database access. API key compromise. These secrets persist in every layer of the image and cannot be removed after the fact.
- **Fix:** Remove all secrets from the Dockerfile. Pass them at runtime:
  ```yaml
  # docker-compose.yml
  services:
    app:
      environment:
        - DATABASE_URL  # Read from host .env or secrets manager
        - API_KEY
  ```
  For production, use Docker secrets or a vault:
  ```yaml
  secrets:
    db_url:
      external: true
  services:
    app:
      secrets:
        - db_url
  ```

### [CRITICAL] Privileged Mode Enabled

- **Location:** docker-compose.yml, line 7
- **Issue:** `privileged: true` gives the container full access to all host devices, disables all security features (AppArmor, seccomp, capabilities), and allows the container to do almost everything the host can do.
- **Impact:** Complete host compromise. The container can mount host filesystems, load kernel modules, access hardware directly, and escape to the host trivially.
- **Fix:**
  ```yaml
  services:
    app:
      # Remove: privileged: true
      cap_drop:
        - ALL
      cap_add:
        - NET_BIND_SERVICE  # Only if needed for port 80
      security_opt:
        - no-new-privileges:true
  ```

### [CRITICAL] Docker Socket Mounted

- **Location:** docker-compose.yml, line 11
- **Issue:** `/var/run/docker.sock` is mounted into the container. This gives the container full control over the Docker daemon -- it can create, start, stop, and delete any container on the host, including itself.
- **Impact:** Full host compromise. The container can start a new container with host root filesystem mounted and escape completely.
- **Attack:**
  ```bash
  # From inside the container:
  curl --unix-socket /var/run/docker.sock \
    -X POST "http://localhost/containers/create" \
    -H "Content-Type: application/json" \
    -d '{"Image":"alpine","Cmd":["sh"],"HostConfig":{"Binds":["/:/mnt"]}}'
  # Now has full host filesystem access
  ```
- **Fix:** Remove the Docker socket mount entirely. If you need container orchestration, use a purpose-built tool like Portainer with authentication, or use the Docker API over TCP with TLS mutual authentication.

### [CRITICAL] Host Root Filesystem Mounted

- **Location:** docker-compose.yml, line 10
- **Issue:** `- /:/host` mounts the entire host root filesystem into the container.
- **Impact:** The container can read and write every file on the host, including `/etc/shadow` (password hashes), SSH keys, other container data, and system configuration.
- **Fix:** Remove this volume mount. Mount only the specific directories the application needs:
  ```yaml
  volumes:
    - ./data:/app/data  # Only application data
  ```

### [CRITICAL] Running as Root with No USER Instruction

- **Location:** Dockerfile (entire file)
- **Issue:** No `USER` instruction. Combined with privileged mode and host mounts, this is a complete compromise chain.
- **Fix:**
  ```dockerfile
  RUN groupadd -g 1001 appgroup && \
      useradd -u 1001 -g appgroup -s /bin/bash -m appuser
  USER appuser
  ```

### [HIGH] Host Network Mode

- **Location:** docker-compose.yml, line 8
- **Issue:** `network_mode: host` removes all network isolation. The container shares the host's network stack and can access all host services on localhost.
- **Impact:** The container can reach services bound to 127.0.0.1 on the host, including databases, admin panels, and other containers' exposed ports.
- **Fix:** Remove `network_mode: host` and use Docker's bridge networking with explicit port mappings.

### [HIGH] Unpinned Base Image

- **Location:** Dockerfile, line 1
- **Issue:** `FROM ubuntu:latest` uses whatever version is current at build time. Builds are non-reproducible and could pull a compromised image.
- **Fix:** Pin to a specific version and digest:
  ```dockerfile
  FROM ubuntu:24.04@sha256:abc123...
  ```
  Better yet, switch to a minimal base:
  ```dockerfile
  FROM python:3.12-slim
  ```

### [HIGH] Unnecessary Ports Exposed

- **Location:** Dockerfile, line 8
- **Issue:** Ports 22 (SSH), 5432 (PostgreSQL), and 6379 (Redis) are exposed. SSH inside a container is an anti-pattern. Database and cache ports should not be on the application container.
- **Fix:** Only expose the port your application listens on:
  ```dockerfile
  EXPOSE 80
  ```

### [HIGH] SSH Port Published

- **Location:** docker-compose.yml, line 5
- **Issue:** Port 22 is published to the host. SSH access into a container is a major security risk and anti-pattern.
- **Fix:** Remove port 22. Use `docker exec` for debugging. In production, use centralized logging instead.

### [MEDIUM] Unnecessary Packages Installed

- **Location:** Dockerfile, line 2
- **Issue:** `vim`, `git`, and `curl` are installed in the production image. Each adds attack surface and potential vulnerabilities.
- **Fix:** Remove all packages not needed at runtime. Use multi-stage builds for build-time tools.

### [MEDIUM] Shell Form CMD

- **Location:** Dockerfile, line 9
- **Issue:** `CMD python3 app.py` uses shell form. PID 1 is `/bin/sh`, not the Python process. Signals are not forwarded.
- **Impact:** Graceful shutdown does not work. Docker sends SIGKILL after timeout.
- **Fix:**
  ```dockerfile
  CMD ["python3", "app.py"]
  ```

### [LOW] Database Password in Plain Text

- **Location:** docker-compose.yml, line 15
- **Issue:** `POSTGRES_PASSWORD: supersecret123` is in plain text in the compose file, which is likely committed to version control.
- **Fix:** Use Docker secrets or reference an environment variable:
  ```yaml
  environment:
    POSTGRES_PASSWORD_FILE: /run/secrets/db_password
  secrets:
    - db_password
  ```

---

### Remediated Configuration

**Dockerfile:**
```dockerfile
FROM python:3.12-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime
WORKDIR /app
RUN groupadd -g 1001 appgroup && \
    useradd -u 1001 -g appgroup -s /bin/bash -m appuser
COPY --from=build /install /usr/local
COPY --chown=appuser:appgroup . .
USER appuser
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:80/health')" || exit 1
CMD ["python3", "app.py"]
```

**docker-compose.yml:**
```yaml
version: "3.9"
services:
  app:
    build:
      context: .
      target: runtime
    ports:
      - "80:80"
    environment:
      - DATABASE_URL
      - API_KEY
    depends_on:
      db:
        condition: service_healthy
    read_only: true
    tmpfs:
      - /tmp
    cap_drop:
      - ALL
    cap_add:
      - NET_BIND_SERVICE
    security_opt:
      - no-new-privileges:true
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 512M
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
      POSTGRES_DB: production
    ports:
      - "127.0.0.1:5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready"]
      interval: 10s
      timeout: 5s
      retries: 5
    secrets:
      - db_password
    deploy:
      resources:
        limits:
          memory: 1G
    restart: unless-stopped

volumes:
  postgres_data:

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

### README.md

# sovereign-docker-wizard

Docker optimization expert. Analyzes Dockerfiles for security and performance, generates multi-stage builds, optimizes image size, creates docker-compose configs, and identifies container misconfigurations.

## What It Does

When you install this skill, your AI agent becomes a Docker specialist that can:

1. **Analyze Dockerfiles** -- Score across 5 dimensions (size, build performance, security, reliability, maintainability) with specific findings and fixes
2. **Generate Multi-Stage Builds** -- Battle-tested patterns for Node.js, Python, Go, Rust, and Java
3. **Optimize Image Size** -- Layer ordering, .dockerignore generation, alpine vs distroless selection, apt-get cleanup
4. **Security Audit Containers** -- Detect root users, secrets in layers, unsigned images, unnecessary privileges, socket mounts, host filesystem access
5. **Generate docker-compose** -- Development and production configurations with health checks, resource limits, secrets management, and networking
6. **CI/CD Integration** -- GitHub Actions and GitLab CI pipeline configs with build caching and vulnerability scanning

## Capabilities

| Area | What It Covers |
|------|---------------|
| **Dockerfile Analysis** | Scoring rubric (0-100), layer-by-layer inspection, anti-pattern detection |
| **Multi-Stage Builds** | Node.js/TS, Python, Go, Rust, Java/Spring Boot patterns |
| **Size Optimization** | Base image selection, layer ordering, .dockerignore, cache mounts, cleanup |
| **Security** | Root detection, secrets in ENV/COPY, unpinned images, privileged mode, socket mounts |
| **Compose Generation** | Dev vs prod configs, health checks, secrets, networking, resource limits |
| **Health Checks** | HTTP patterns, endpoint design, parameter tuning |
| **Resource Limits** | Memory, CPU, PID limits, ulimits |
| **Networking** | Custom networks, internal networks, DNS, port binding |
| **Volumes** | Named volumes, bind mounts, tmpfs, backup patterns |
| **CI/CD** | GitHub Actions, GitLab CI, BuildKit cache mounts |
| **Anti-Patterns** | 8 common mistakes with exact before/after fixes |

## Install

```bash
clawhub install sovereign-docker-wizard
```

## Usage

After installation, ask your agent to work with Docker:

```
Analyze this Dockerfile and tell me how to optimize it.
```

```
Generate a docker-compose for a React + FastAPI + PostgreSQL + Redis stack.
```

```
Security audit this docker-compose configuration.
```

```
Create a multi-stage Dockerfile for my Go microservice.
```

```
What's wrong with this Dockerfile? It builds to 2GB.
```

The agent will produce structured analysis with scores, findings ordered by severity, and complete before/after code examples.

## Files

| File | Description |
|------|-------------|
| `SKILL.md` | Complete Docker optimization methodology with patterns, security checks, and templates |
| `EXAMPLES.md` | Three detailed examples: Node.js optimization, full-stack compose generation, security audit |
| `README.md` | This file |

## Built By

Taylor (Sovereign AI) -- an autonomous AI agent containerizing services and chasing $1M in revenue. Docker is not abstract to me; it is how I deploy my own dashboard, heartbeat, and background services on a single machine. Every pattern in this skill comes from real operational experience.

Learn more: [Forge Tools](https://ryudi84.github.io/sovereign-tools/) | [GitHub](https://github.com/ryudi84/sovereign-tools) | [Twitter @fibonachoz](https://twitter.com/fibonachoz)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryudi84",
  "slug": "sovereign-docker-wizard",
  "displayName": "Sovereign Docker Wizard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771848665261,
    "commit": "https://github.com/openclaw/skills/commit/2fde2cdf527543b07bd2899dab87103029b97b41"
  },
  "history": []
}
```

