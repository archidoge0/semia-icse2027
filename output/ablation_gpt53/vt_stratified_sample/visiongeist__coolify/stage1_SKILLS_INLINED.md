---
name: coolify
description: Manage Coolify deployments, applications, databases, and services via the Coolify API. Use when the user wants to deploy, start, stop, restart, or manage applications hosted on Coolify.
homepage: https://coolify.io
user-invocable: true
metadata: {"openclaw":{"emoji":"🚀","requires":{"bins":["node"],"env":["COOLIFY_TOKEN"]},"primaryEnv":"COOLIFY_TOKEN"}}
---

# Coolify API Skill

Comprehensive management of Coolify deployments, applications, databases, services, and infrastructure via the Coolify API.

## When to Use This Skill

Use this skill when the user needs to:
- Deploy applications to Coolify
- Manage application lifecycle (start, stop, restart)
- View application logs
- Create and manage databases (PostgreSQL, MySQL, MongoDB, Redis, etc.)
- Deploy Docker Compose services
- Manage servers and infrastructure
- Configure environment variables
- Trigger and monitor deployments
- Manage GitHub App integrations
- Configure SSH private keys

## Prerequisites

1. **Coolify API Token** — Generate from Coolify dashboard:
   - Navigate to **Keys & Tokens** → **API tokens**
   - Create token with appropriate permissions (`read`, `write`, `deploy`)
   - Set `COOLIFY_TOKEN` environment variable

2. **bash, curl, jq** — Required for running bash scripts

3. **API Access** — Coolify Cloud (`app.coolify.io`) or self-hosted instance

## Quick Start

### Basic Commands

```bash
# List all applications
{baseDir}/scripts/coolify applications list

# Get application details
{baseDir}/scripts/coolify applications get --uuid abc-123

# Deploy an application
{baseDir}/scripts/coolify deploy --uuid abc-123 --force

# View application logs
{baseDir}/scripts/coolify applications logs --uuid abc-123

# Restart an application
{baseDir}/scripts/coolify applications restart --uuid abc-123
```

---

## Applications

### List Applications

```bash
{baseDir}/scripts/coolify applications list
```

**Output:**
```json
{
  "success": true,
  "data": [
    {
      "uuid": "abc-123",
      "name": "my-app",
      "status": "running",
      "fqdn": "https://app.example.com"
    }
  ],
  "count": 1
}
```

### Get Application Details

```bash
{baseDir}/scripts/coolify applications get --uuid abc-123
```

### Application Lifecycle

```bash
# Start
{baseDir}/scripts/coolify applications start --uuid abc-123

# Stop
{baseDir}/scripts/coolify applications stop --uuid abc-123

# Restart
{baseDir}/scripts/coolify applications restart --uuid abc-123
```

### View Logs

```bash
{baseDir}/scripts/coolify applications logs --uuid abc-123
```

### Environment Variables

```bash
# List environment variables
{baseDir}/scripts/coolify applications envs list --uuid abc-123

# Create environment variable
{baseDir}/scripts/coolify applications envs create \
  --uuid abc-123 \
  --key DATABASE_URL \
  --value "postgres://user:pass@host:5432/db" \
  --is-runtime true \
  --is-buildtime false

# Update environment variable
{baseDir}/scripts/coolify applications envs update \
  --uuid abc-123 \
  --env-uuid env-456 \
  --value "new-value"

# Bulk update environment variables
{baseDir}/scripts/coolify applications envs bulk-update \
  --uuid abc-123 \
  --json '{"DATABASE_URL":"postgres://...","API_KEY":"..."}'

# Delete environment variable
{baseDir}/scripts/coolify applications envs delete \
  --uuid abc-123 \
  --env-uuid env-456
```

### Create Applications

```bash
# Public Git repository
{baseDir}/scripts/coolify applications create-public \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --git-repository "https://github.com/user/repo" \
  --git-branch main \
  --name "My App"

# Private GitHub App
{baseDir}/scripts/coolify applications create-private-github-app \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --github-app-uuid gh-789 \
  --git-repository "user/repo" \
  --git-branch main

# Dockerfile
{baseDir}/scripts/coolify applications create-dockerfile \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --dockerfile-location "./Dockerfile" \
  --name "My Docker App"

# Docker Image
{baseDir}/scripts/coolify applications create-dockerimage \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --docker-image "nginx:latest" \
  --name "Nginx"

# Docker Compose
{baseDir}/scripts/coolify applications create-dockercompose \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --docker-compose-location "./docker-compose.yml"
```

---

## Databases

### List Databases

```bash
{baseDir}/scripts/coolify databases list
```

### Get Database Details

```bash
{baseDir}/scripts/coolify databases get --uuid db-123
```

### Database Lifecycle

```bash
# Start
{baseDir}/scripts/coolify databases start --uuid db-123

# Stop
{baseDir}/scripts/coolify databases stop --uuid db-123

# Restart
{baseDir}/scripts/coolify databases restart --uuid db-123

# Delete
{baseDir}/scripts/coolify databases delete --uuid db-123
```

### Create Databases

```bash
# PostgreSQL
{baseDir}/scripts/coolify databases create-postgresql \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-postgres" \
  --postgres-user admin \
  --postgres-password secret \
  --postgres-db myapp

# MySQL
{baseDir}/scripts/coolify databases create-mysql \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-mysql"

# MariaDB
{baseDir}/scripts/coolify databases create-mariadb \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-mariadb"

# MongoDB
{baseDir}/scripts/coolify databases create-mongodb \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-mongo"

# Redis
{baseDir}/scripts/coolify databases create-redis \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-redis"

# KeyDB
{baseDir}/scripts/coolify databases create-keydb \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-keydb"

# ClickHouse
{baseDir}/scripts/coolify databases create-clickhouse \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-clickhouse"

# Dragonfly
{baseDir}/scripts/coolify databases create-dragonfly \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "my-dragonfly"
```

### Backups

```bash
# List backup configurations
{baseDir}/scripts/coolify databases backups list --uuid db-123

# Create backup configuration
{baseDir}/scripts/coolify databases backups create \
  --uuid db-123 \
  --frequency "0 2 * * *" \
  --enabled true

# Get backup details
{baseDir}/scripts/coolify databases backups get \
  --uuid db-123 \
  --backup-uuid backup-456

# Update backup
{baseDir}/scripts/coolify databases backups update \
  --uuid db-123 \
  --backup-uuid backup-456 \
  --frequency "0 3 * * *"

# Trigger manual backup
{baseDir}/scripts/coolify databases backups trigger \
  --uuid db-123 \
  --backup-uuid backup-456

# List backup executions
{baseDir}/scripts/coolify databases backups executions \
  --uuid db-123 \
  --backup-uuid backup-456

# Delete backup configuration
{baseDir}/scripts/coolify databases backups delete \
  --uuid db-123 \
  --backup-uuid backup-456
```

---

## Services (Docker Compose)

### List Services

```bash
{baseDir}/scripts/coolify services list
```

### Get Service Details

```bash
{baseDir}/scripts/coolify services get --uuid service-123
```

### Service Lifecycle

```bash
# Start
{baseDir}/scripts/coolify services start --uuid service-123

# Stop
{baseDir}/scripts/coolify services stop --uuid service-123

# Restart
{baseDir}/scripts/coolify services restart --uuid service-123

# Delete
{baseDir}/scripts/coolify services delete --uuid service-123
```

### Create Service

```bash
{baseDir}/scripts/coolify services create \
  --project-uuid proj-123 \
  --server-uuid server-456 \
  --name "My Service" \
  --docker-compose '{"version":"3.8","services":{"web":{"image":"nginx"}}}'
```

### Environment Variables

```bash
# List
{baseDir}/scripts/coolify services envs list --uuid service-123

# Create
{baseDir}/scripts/coolify services envs create \
  --uuid service-123 \
  --key API_KEY \
  --value "secret"

# Update
{baseDir}/scripts/coolify services envs update \
  --uuid service-123 \
  --env-uuid env-456 \
  --value "new-secret"

# Bulk update
{baseDir}/scripts/coolify services envs bulk-update \
  --uuid service-123 \
  --json '{"API_KEY":"secret","DB_HOST":"localhost"}'

# Delete
{baseDir}/scripts/coolify services envs delete \
  --uuid service-123 \
  --env-uuid env-456
```

---

## Deployments

### Deploy Application

```bash
# Deploy by UUID
{baseDir}/scripts/coolify deploy --uuid abc-123

# Force rebuild
{baseDir}/scripts/coolify deploy --uuid abc-123 --force

# Deploy by tag
{baseDir}/scripts/coolify deploy --tag production

# Instant deploy (skip queue)
{baseDir}/scripts/coolify deploy --uuid abc-123 --instant-deploy
```

### List Deployments

```bash
# List all running deployments
{baseDir}/scripts/coolify deployments list

# List deployments for specific application
{baseDir}/scripts/coolify deployments list-for-app --uuid abc-123
```

### Get Deployment Details

```bash
{baseDir}/scripts/coolify deployments get --uuid deploy-456
```

### Cancel Deployment

```bash
{baseDir}/scripts/coolify deployments cancel --uuid deploy-456
```

---

## Servers

### List Servers

```bash
{baseDir}/scripts/coolify servers list
```

### Get Server Details

```bash
{baseDir}/scripts/coolify servers get --uuid server-123
```

### Create Server

```bash
{baseDir}/scripts/coolify servers create \
  --name "Production Server" \
  --ip "192.168.1.100" \
  --port 22 \
  --user root \
  --private-key-uuid key-456
```

### Update Server

```bash
{baseDir}/scripts/coolify servers update \
  --uuid server-123 \
  --name "Updated Name" \
  --description "Production environment"
```

### Validate Server

```bash
{baseDir}/scripts/coolify servers validate --uuid server-123
```

### Get Server Resources

```bash
# List all resources on server
{baseDir}/scripts/coolify servers resources --uuid server-123

# Get domains configured on server
{baseDir}/scripts/coolify servers domains --uuid server-123
```

### Delete Server

```bash
{baseDir}/scripts/coolify servers delete --uuid server-123
```

---

## Projects

### List Projects

```bash
{baseDir}/scripts/coolify projects list
```

### Get Project Details

```bash
{baseDir}/scripts/coolify projects get --uuid proj-123
```

### Create Project

```bash
{baseDir}/scripts/coolify projects create \
  --name "My Project" \
  --description "Production project"
```

### Update Project

```bash
{baseDir}/scripts/coolify projects update \
  --uuid proj-123 \
  --name "Updated Name"
```

### Delete Project

```bash
{baseDir}/scripts/coolify projects delete --uuid proj-123
```

### Environments

```bash
# List environments
{baseDir}/scripts/coolify projects environments list --uuid proj-123

# Create environment
{baseDir}/scripts/coolify projects environments create \
  --uuid proj-123 \
  --name "staging"

# Get environment details
{baseDir}/scripts/coolify projects environments get \
  --uuid proj-123 \
  --environment staging

# Delete environment
{baseDir}/scripts/coolify projects environments delete \
  --uuid proj-123 \
  --environment staging
```

---

## Teams

### List Teams

```bash
{baseDir}/scripts/coolify teams list
```

### Get Current Team

```bash
{baseDir}/scripts/coolify teams current
```

### Get Team Members

```bash
{baseDir}/scripts/coolify teams members
```

### Get Team by ID

```bash
{baseDir}/scripts/coolify teams get --id 1
```

---

## Security (Private Keys)

### List Private Keys

```bash
{baseDir}/scripts/coolify security keys list
```

### Get Private Key

```bash
{baseDir}/scripts/coolify security keys get --uuid key-123
```

### Create Private Key

```bash
{baseDir}/scripts/coolify security keys create \
  --name "Production Key" \
  --description "SSH key for production servers" \
  --private-key "$(cat ~/.ssh/id_rsa)"
```

### Update Private Key

```bash
{baseDir}/scripts/coolify security keys update \
  --uuid key-123 \
  --name "Updated Key Name"
```

### Delete Private Key

```bash
{baseDir}/scripts/coolify security keys delete --uuid key-123
```

---

## GitHub Apps

### List GitHub Apps

```bash
{baseDir}/scripts/coolify github-apps list
```

### Get GitHub App

```bash
{baseDir}/scripts/coolify github-apps get --uuid gh-123
```

### Create GitHub App

```bash
{baseDir}/scripts/coolify github-apps create \
  --name "My GitHub App" \
  --app-id 123456 \
  --installation-id 789012 \
  --private-key "$(cat github-app-key.pem)"
```

### Update GitHub App

```bash
{baseDir}/scripts/coolify github-apps update \
  --uuid gh-123 \
  --name "Updated App Name"
```

### Delete GitHub App

```bash
{baseDir}/scripts/coolify github-apps delete --uuid gh-123
```

### List Repositories

```bash
{baseDir}/scripts/coolify github-apps repos --uuid gh-123
```

### List Branches

```bash
{baseDir}/scripts/coolify github-apps branches \
  --uuid gh-123 \
  --owner myorg \
  --repo myrepo
```

---

## Common Use Cases

### Deploy a New Application

1. **List available servers:**
   ```bash
   {baseDir}/scripts/coolify servers list
   ```

2. **Create application:**
   ```bash
   {baseDir}/scripts/coolify applications create-public \
     --project-uuid proj-123 \
     --server-uuid server-456 \
     --git-repository "https://github.com/user/repo" \
     --git-branch main \
     --name "My App"
   ```

3. **Configure environment variables:**
   ```bash
   {baseDir}/scripts/coolify applications envs create \
     --uuid <new-app-uuid> \
     --key DATABASE_URL \
     --value "postgres://..." \
     --is-runtime true
   ```

4. **Deploy:**
   ```bash
   {baseDir}/scripts/coolify deploy --uuid <new-app-uuid>
   ```

### Set Up Database with Backups

1. **Create database:**
   ```bash
   {baseDir}/scripts/coolify databases create-postgresql \
     --project-uuid proj-123 \
     --server-uuid server-456 \
     --name "production-db"
   ```

2. **Configure daily backups:**
   ```bash
   {baseDir}/scripts/coolify databases backups create \
     --uuid <db-uuid> \
     --frequency "0 2 * * *" \
     --enabled true
   ```

3. **Trigger manual backup:**
   ```bash
   {baseDir}/scripts/coolify databases backups trigger \
     --uuid <db-uuid> \
     --backup-uuid <backup-uuid>
   ```

### Monitor Application Health

1. **Check application status:**
   ```bash
   {baseDir}/scripts/coolify applications get --uuid abc-123
   ```

2. **View recent logs:**
   ```bash
   {baseDir}/scripts/coolify applications logs --uuid abc-123
   ```

3. **List recent deployments:**
   ```bash
   {baseDir}/scripts/coolify deployments list-for-app --uuid abc-123
   ```

---

## Troubleshooting

### "API token not configured"

**Cause:** `COOLIFY_TOKEN` environment variable not set.

**Solution:**
```bash
export COOLIFY_TOKEN="your-token-here"
```

Or configure in OpenClaw config at `~/.openclaw/openclaw.json`:
```json
{
  "skills": {
    "entries": {
      "coolify": {
        "apiKey": "your-token-here"
      }
    }
  }
}
```

### "Rate limit exceeded"

**Cause:** Too many API requests in a short time.

**Solution:** The client automatically retries with exponential backoff. Wait for the retry or reduce request frequency.

### "Application not found"

**Cause:** Invalid or non-existent UUID.

**Solution:**
```bash
# List all applications to find correct UUID
{baseDir}/scripts/coolify applications list
```

### "connect ECONNREFUSED"

**Cause:** Cannot connect to Coolify API.

**Solution for self-hosted:**
```bash
# Set custom API URL
export COOLIFY_API_URL="https://your-coolify.example.com/api/v1"
```

**Solution for cloud:** Verify internet connection and that `app.coolify.io` is accessible.

### "Deployment failed"

**Cause:** Build or deployment error.

**Solution:**
1. Check deployment logs:
   ```bash
   {baseDir}/scripts/coolify deployments get --uuid deploy-456
   ```

2. Check application logs:
   ```bash
   {baseDir}/scripts/coolify applications logs --uuid abc-123
   ```

3. Verify environment variables are correct:
   ```bash
   {baseDir}/scripts/coolify applications envs list --uuid abc-123
   ```

### Node.js Not Found

**Cause:** Node.js not installed or not in PATH.

**Solution:**
```bash
# macOS (via Homebrew)
brew install node

# Verify installation
node --version
```

---

## Output Format

All commands return structured JSON:

### Success Response

```json
{
  "success": true,
  "data": { ... },
  "count": 42
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "type": "APIError",
    "message": "Application not found",
    "hint": "Use 'applications list' to find valid UUIDs"
  }
}
```

---

## Configuration

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `COOLIFY_TOKEN` | Yes | — | API token from Coolify dashboard |
| `COOLIFY_API_URL` | No | `https://app.coolify.io/api/v1` | API base URL (for self-hosted) |

### Self-Hosted Coolify

For self-hosted instances, set the API URL:

```bash
export COOLIFY_API_URL="https://coolify.example.com/api/v1"
export COOLIFY_TOKEN="your-token-here"
```

---

## Additional Resources

- **Coolify Documentation:** https://coolify.io/docs/
- **API Reference:** See `{baseDir}/references/API.md`
- **GitHub:** https://github.com/coollabsio/coolify
- **Discord:** https://coollabs.io/discord

---

## Edge Cases and Best Practices

### UUID vs Name

Most commands require UUIDs, not names. Always use `list` commands first to find UUIDs:

```bash
# Bad: Using name (will fail)
{baseDir}/scripts/coolify applications get --uuid "my-app"

# Good: Using UUID
{baseDir}/scripts/coolify applications list  # Find UUID first
{baseDir}/scripts/coolify applications get --uuid abc-123
```

### Force Deployments

Use `--force` flag carefully as it rebuilds from scratch:

```bash
# Normal deployment (uses cache)
{baseDir}/scripts/coolify deploy --uuid abc-123

# Force rebuild (slower, but ensures clean build)
{baseDir}/scripts/coolify deploy --uuid abc-123 --force
```

### Environment Variable Updates

After updating environment variables, restart the application:

```bash
# Update env var
{baseDir}/scripts/coolify applications envs update \
  --uuid abc-123 \
  --env-uuid env-456 \
  --value "new-value"

# Restart to apply changes
{baseDir}/scripts/coolify applications restart --uuid abc-123
```

### Backup Frequency

Use cron expressions for backup schedules:

| Expression | Description |
|------------|-------------|
| `0 2 * * *` | Daily at 2 AM |
| `0 */6 * * *` | Every 6 hours |
| `0 0 * * 0` | Weekly on Sunday at midnight |
| `0 0 1 * *` | Monthly on 1st at midnight |

---

## Summary

This skill provides complete access to Coolify's API across:
- **Applications** — Deployment, lifecycle, logs, environment variables
- **Databases** — 8 database types, backups, lifecycle management
- **Services** — Docker Compose orchestration
- **Deployments** — Trigger, monitor, cancel
- **Servers** — Infrastructure management and validation
- **Projects** — Organization and environment management
- **Teams** — Access control and collaboration
- **Security** — SSH key management
- **GitHub Apps** — Repository integration

All operations return structured JSON for easy agent consumption.

## [Additional Markdown]

### references/API.md

# Coolify API Reference

Complete reference for the Coolify API v1. This document provides detailed endpoint specifications, request/response formats, and examples for all API operations.

## Base Information

**Base URL:**
- Cloud: `https://app.coolify.io/api/v1`
- Self-hosted: `https://<your-instance>/api/v1`

**Authentication:** Bearer token in Authorization header
```http
Authorization: Bearer <your-api-token>
```

**Content-Type:** `application/json`

**API Version:** v1

---

## Response Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 400 | Invalid token or bad request |
| 401 | Unauthenticated |
| 403 | Forbidden (no permission) |
| 404 | Resource not found |
| 409 | Conflict (e.g., domain conflicts) |
| 422 | Validation error |
| 429 | Rate limit exceeded |

**Error Response Format:**
```json
{
  "message": "Error description",
  "errors": {
    "field_name": ["Validation error message"]
  }
}
```

---

## Applications

### List All Applications

**GET** `/v1/applications`

**Response:**
```json
[
  {
    "uuid": "abc-123",
    "name": "my-app",
    "status": "running",
    "fqdn": "https://app.example.com",
    "git_repository": "https://github.com/user/repo",
    "git_branch": "main"
  }
]
```

### Get Application

**GET** `/v1/applications/{uuid}`

**Response:** Single application object

### Create Public Git Application

**POST** `/v1/applications/public`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "git_repository": "https://github.com/user/repo",
  "git_branch": "main",
  "name": "My App",
  "ports_exposes": "3000",
  "build_pack": "nixpacks"
}
```

### Create Private GitHub App Application

**POST** `/v1/applications/private-github-app`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "github_app_uuid": "gh-789",
  "git_repository": "user/repo",
  "git_branch": "main",
  "name": "My App"
}
```

### Create Dockerfile Application

**POST** `/v1/applications/dockerfile`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "dockerfile_location": "./Dockerfile",
  "name": "My Docker App"
}
```

### Create Docker Image Application

**POST** `/v1/applications/dockerimage`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "docker_image": "nginx:latest",
  "name": "Nginx"
}
```

### Create Docker Compose Application

**POST** `/v1/applications/dockercompose`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "docker_compose_location": "./docker-compose.yml"
}
```

### Update Application

**PATCH** `/v1/applications/{uuid}`

**Body:** Partial application object with fields to update

### Delete Application

**DELETE** `/v1/applications/{uuid}`

### Start Application

**POST** `/v1/applications/{uuid}/start`

### Stop Application

**POST** `/v1/applications/{uuid}/stop`

### Restart Application

**POST** `/v1/applications/{uuid}/restart`

### Get Application Logs

**GET** `/v1/applications/{uuid}/logs`

**Response:** Plain text logs

---

## Application Environment Variables

### List Environment Variables

**GET** `/v1/applications/{uuid}/envs`

**Response:**
```json
[
  {
    "uuid": "env-123",
    "key": "DATABASE_URL",
    "value": "postgres://...",
    "is_runtime": true,
    "is_buildtime": false,
    "is_preview": false
  }
]
```

### Create Environment Variable

**POST** `/v1/applications/{uuid}/envs`

**Body:**
```json
{
  "key": "API_KEY",
  "value": "secret-value",
  "is_runtime": true,
  "is_buildtime": false,
  "is_preview": false,
  "is_literal": false,
  "is_multiline": false
}
```

### Update Environment Variable

**PATCH** `/v1/applications/{uuid}/envs`

**Body:**
```json
{
  "uuid": "env-123",
  "value": "new-value"
}
```

### Bulk Update Environment Variables

**PATCH** `/v1/applications/{uuid}/envs/bulk`

**Body:**
```json
{
  "DATABASE_URL": "postgres://new-url",
  "API_KEY": "new-key"
}
```

### Delete Environment Variable

**DELETE** `/v1/applications/{uuid}/envs/{env_uuid}`

---

## Databases

### List All Databases

**GET** `/v1/databases`

**Response:**
```json
[
  {
    "uuid": "db-123",
    "name": "production-db",
    "type": "postgresql",
    "status": "running"
  }
]
```

### Get Database

**GET** `/v1/databases/{uuid}`

### Create PostgreSQL Database

**POST** `/v1/databases/postgresql`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "name": "my-postgres",
  "postgres_user": "admin",
  "postgres_password": "secret",
  "postgres_db": "myapp",
  "postgres_initdb_args": "--encoding=UTF8",
  "postgres_host_auth_method": "scram-sha-256"
}
```

### Create MySQL Database

**POST** `/v1/databases/mysql`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "name": "my-mysql",
  "mysql_root_password": "secret",
  "mysql_user": "admin",
  "mysql_password": "secret",
  "mysql_database": "myapp"
}
```

### Create MariaDB Database

**POST** `/v1/databases/mariadb`

### Create MongoDB Database

**POST** `/v1/databases/mongodb`

### Create Redis Database

**POST** `/v1/databases/redis`

### Create KeyDB Database

**POST** `/v1/databases/keydb`

### Create ClickHouse Database

**POST** `/v1/databases/clickhouse`

### Create Dragonfly Database

**POST** `/v1/databases/dragonfly`

### Update Database

**PATCH** `/v1/databases/{uuid}`

### Delete Database

**DELETE** `/v1/databases/{uuid}`

### Start Database

**POST** `/v1/databases/{uuid}/start`

### Stop Database

**POST** `/v1/databases/{uuid}/stop`

### Restart Database

**POST** `/v1/databases/{uuid}/restart`

---

## Database Backups

### List Backup Configurations

**GET** `/v1/databases/{uuid}/backups`

**Response:**
```json
[
  {
    "uuid": "backup-123",
    "frequency": "0 2 * * *",
    "enabled": true,
    "save_s3": false
  }
]
```

### Create Backup Configuration

**POST** `/v1/databases/{uuid}/backups`

**Body:**
```json
{
  "frequency": "0 2 * * *",
  "enabled": true,
  "save_s3": false,
  "s3_storage_uuid": null
}
```

### Get Backup

**GET** `/v1/databases/{uuid}/backups/{backup_uuid}`

### Update Backup

**PATCH** `/v1/databases/{uuid}/backups/{backup_uuid}`

**Body:** Partial backup object

### Delete Backup

**DELETE** `/v1/databases/{uuid}/backups/{backup_uuid}`

### Trigger Manual Backup

**POST** `/v1/databases/{uuid}/backups/{backup_uuid}/trigger`

### List Backup Executions

**GET** `/v1/databases/{uuid}/backups/{backup_uuid}/executions`

**Response:**
```json
[
  {
    "id": 1,
    "status": "success",
    "size": 1024000,
    "created_at": "2024-01-01T02:00:00Z"
  }
]
```

---

## Services (Docker Compose)

### List All Services

**GET** `/v1/services`

### Get Service

**GET** `/v1/services/{uuid}`

### Create Service

**POST** `/v1/services`

**Body:**
```json
{
  "project_uuid": "proj-123",
  "server_uuid": "server-456",
  "name": "My Service",
  "docker_compose": {
    "version": "3.8",
    "services": {
      "web": {
        "image": "nginx:latest",
        "ports": ["80:80"]
      }
    }
  }
}
```

### Update Service

**PATCH** `/v1/services/{uuid}`

### Delete Service

**DELETE** `/v1/services/{uuid}`

### Start Service

**POST** `/v1/services/{uuid}/start`

### Stop Service

**POST** `/v1/services/{uuid}/stop`

### Restart Service

**POST** `/v1/services/{uuid}/restart`

---

## Service Environment Variables

### List Environment Variables

**GET** `/v1/services/{uuid}/envs`

### Create Environment Variable

**POST** `/v1/services/{uuid}/envs`

**Body:** Same as application env vars

### Update Environment Variable

**PATCH** `/v1/services/{uuid}/envs`

### Bulk Update Environment Variables

**PATCH** `/v1/services/{uuid}/envs/bulk`

### Delete Environment Variable

**DELETE** `/v1/services/{uuid}/envs/{env_uuid}`

---

## Deployments

### Deploy Application

**POST** `/v1/deploy`

**Query Parameters:**
- `uuid` — Application UUID (comma-separated for multiple)
- `tag` — Tag name (comma-separated for multiple)
- `force` — Force rebuild (boolean)
- `instant_deploy` — Deploy immediately (boolean)

**Example:**
```
POST /v1/deploy?uuid=abc-123&force=true
```

**Response:**
```json
{
  "deployment_uuid": "deploy-456",
  "message": "Deployment queued"
}
```

### List Running Deployments

**GET** `/v1/deployments`

**Response:**
```json
[
  {
    "deployment_uuid": "deploy-456",
    "application_id": 1,
    "status": "in_progress",
    "commit": "abc123"
  }
]
```

### Get Deployment

**GET** `/v1/deployments/{uuid}`

### Cancel Deployment

**POST** `/v1/deployments/{uuid}/cancel`

### List Deployments for Application

**GET** `/v1/deployments/applications/{uuid}`

---

## Servers

### List All Servers

**GET** `/v1/servers`

**Response:**
```json
[
  {
    "uuid": "server-123",
    "name": "Production Server",
    "ip": "192.168.1.100",
    "port": 22,
    "user": "root",
    "proxy_type": "traefik"
  }
]
```

### Get Server

**GET** `/v1/servers/{uuid}`

### Create Server

**POST** `/v1/servers`

**Body:**
```json
{
  "name": "My Server",
  "description": "Production server",
  "ip": "192.168.1.100",
  "port": 22,
  "user": "root",
  "private_key_uuid": "key-456",
  "is_build_server": false,
  "instant_validate": true
}
```

### Update Server

**PATCH** `/v1/servers/{uuid}`

### Delete Server

**DELETE** `/v1/servers/{uuid}`

### Get Server Domains

**GET** `/v1/servers/{uuid}/domains`

### Get Server Resources

**GET** `/v1/servers/{uuid}/resources`

### Validate Server Connection

**GET** `/v1/servers/{uuid}/validate`

---

## Projects

### List All Projects

**GET** `/v1/projects`

### Get Project

**GET** `/v1/projects/{uuid}`

### Create Project

**POST** `/v1/projects`

**Body:**
```json
{
  "name": "My Project",
  "description": "Production project"
}
```

### Update Project

**PATCH** `/v1/projects/{uuid}`

### Delete Project

**DELETE** `/v1/projects/{uuid}`

### List Environments

**GET** `/v1/projects/{uuid}/environments`

### Create Environment

**POST** `/v1/projects/{uuid}/environments`

**Body:**
```json
{
  "name": "staging"
}
```

### Get Environment

**GET** `/v1/projects/{uuid}/{environment_name_or_uuid}`

### Delete Environment

**DELETE** `/v1/projects/{uuid}/{environment_name_or_uuid}`

---

## Teams

### List All Teams

**GET** `/v1/teams`

### Get Current Team

**GET** `/v1/teams/current`

### Get Current Team Members

**GET** `/v1/teams/current/members`

**Response:**
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "admin"
  }
]
```

### Get Team by ID

**GET** `/v1/teams/{id}`

---

## Security (Private Keys)

### List Private Keys

**GET** `/v1/security/keys`

**Response:**
```json
[
  {
    "uuid": "key-123",
    "name": "Production Key",
    "description": "SSH key for prod servers",
    "fingerprint": "SHA256:..."
  }
]
```

### Get Private Key

**GET** `/v1/security/keys/{uuid}`

### Create Private Key

**POST** `/v1/security/keys`

**Body:**
```json
{
  "name": "My Key",
  "description": "SSH key description",
  "private_key": "-----BEGIN OPENSSH PRIVATE KEY-----\n..."
}
```

### Update Private Key

**PATCH** `/v1/security/keys/{uuid}`

### Delete Private Key

**DELETE** `/v1/security/keys/{uuid}`

---

## GitHub Apps

### List GitHub Apps

**GET** `/v1/github-apps`

### Get GitHub App

**GET** `/v1/github-apps/{uuid}`

### Create GitHub App

**POST** `/v1/github-apps`

**Body:**
```json
{
  "name": "My GitHub App",
  "app_id": 123456,
  "installation_id": 789012,
  "client_id": "Iv1...",
  "client_secret": "secret...",
  "webhook_secret": "webhook...",
  "private_key": "-----BEGIN RSA PRIVATE KEY-----\n..."
}
```

### Update GitHub App

**PATCH** `/v1/github-apps/{uuid}`

### Delete GitHub App

**DELETE** `/v1/github-apps/{uuid}`

### List Repositories

**GET** `/v1/github-apps/{uuid}/repos`

**Response:**
```json
[
  {
    "id": 123,
    "name": "my-repo",
    "full_name": "user/my-repo",
    "private": true
  }
]
```

### List Branches

**GET** `/v1/github-apps/{uuid}/{owner}/{repo}/branches`

**Response:**
```json
[
  {
    "name": "main",
    "protected": true
  },
  {
    "name": "develop",
    "protected": false
  }
]
```

---

## Rate Limiting

The API implements rate limiting. When exceeded:

**Response:** 429 Too Many Requests

**Headers:**
```
Retry-After: 60
```

**Body:**
```json
{
  "message": "Rate limit exceeded. Please try again later."
}
```

**Client behavior:** Implement exponential backoff and respect the `Retry-After` header.

---

## Common Patterns

### Pagination

Some list endpoints support pagination:

**Query Parameters:**
- `skip` — Number of records to skip (default: 0)
- `take` — Number of records to return (default: 10)

**Example:**
```
GET /v1/applications?skip=10&take=20
```

### Filtering

List endpoints may support filtering via query parameters (endpoint-specific).

### UUID Format

UUIDs are hyphenated strings: `abc-123`, `server-456`

---

## Example Requests

### Deploy with Force Rebuild

```bash
curl -X POST "https://app.coolify.io/api/v1/deploy?uuid=abc-123&force=true" \
  -H "Authorization: Bearer $COOLIFY_TOKEN" \
  -H "Content-Type: application/json"
```

### Create Environment Variable

```bash
curl -X POST "https://app.coolify.io/api/v1/applications/abc-123/envs" \
  -H "Authorization: Bearer $COOLIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "key": "DATABASE_URL",
    "value": "postgres://user:pass@host:5432/db",
    "is_runtime": true,
    "is_buildtime": false
  }'
```

### List All Applications

```bash
curl -X GET "https://app.coolify.io/api/v1/applications" \
  -H "Authorization: Bearer $COOLIFY_TOKEN" \
  -H "Content-Type: application/json"
```

---

## Resources

- **Coolify Documentation:** https://coolify.io/docs/
- **GitHub Repository:** https://github.com/coollabsio/coolify
- **Discord Community:** https://coollabs.io/discord


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "visiongeist",
  "slug": "coolify",
  "displayName": "Coolify",
  "latest": {
    "version": "2.1.1",
    "publishedAt": 1770972935382,
    "commit": "https://github.com/openclaw/skills/commit/0720ee4706f37b38c2c5e6033b4121c759c5c4d3"
  },
  "history": [
    {
      "version": "2.0.3",
      "publishedAt": 1769939799421,
      "commit": "https://github.com/clawdbot/skills/commit/39d7a9bdfe2e0df350f7452cb024bb027cba4798"
    },
    {
      "version": "2.0.1",
      "publishedAt": 1769171364811,
      "commit": "https://github.com/clawdbot/skills/commit/e45d1943d6dadf03303e72276c33631d3b0bb6a0"
    }
  ]
}
```

### scripts/coolify.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Coolify CLI - Pure bash implementation
# Manages Coolify deployments, applications, databases, and services via the Coolify API

# Configuration
COOLIFY_API_URL="${COOLIFY_API_URL:-https://app.coolify.io/api/v1}"
COOLIFY_TOKEN="${COOLIFY_TOKEN:-}"

# Colors for output (optional, falls back to plain)
if [[ -t 1 ]]; then
  RED='\033[0;31m'
  GREEN='\033[0;32m'
  YELLOW='\033[1;33m'
  NC='\033[0m'
else
  RED='' GREEN='' YELLOW='' NC=''
fi

# ============================================================================
# Helper Functions
# ============================================================================

check_requirements() {
  local missing=()
  
  command -v curl >/dev/null 2>&1 || missing+=("curl")
  command -v jq >/dev/null 2>&1 || missing+=("jq")
  
  if [[ ${#missing[@]} -gt 0 ]]; then
    error_response "MissingDependency" \
      "Missing required tools: ${missing[*]}" \
      "Install with: apt-get install ${missing[*]} (Debian/Ubuntu) or brew install ${missing[*]} (macOS)"
    exit 1
  fi
  
  if [[ -z "$COOLIFY_TOKEN" ]]; then
    error_response "MissingToken" \
      "COOLIFY_TOKEN environment variable not set" \
      "Set your API token: export COOLIFY_TOKEN='your-token-here'"
    exit 1
  fi
}

api_call() {
  local method="$1"
  local endpoint="$2"
  local data="${3:-}"
  
  local url="${COOLIFY_API_URL}${endpoint}"
  local response
  local http_code
  local temp_file
  
  temp_file=$(mktemp)
  
  if [[ -n "$data" ]]; then
    http_code=$(curl -s -w "%{http_code}" -o "$temp_file" \
      -X "$method" \
      -H "Authorization: Bearer ${COOLIFY_TOKEN}" \
      -H "Content-Type: application/json" \
      -d "$data" \
      "$url")
  else
    http_code=$(curl -s -w "%{http_code}" -o "$temp_file" \
      -X "$method" \
      -H "Authorization: Bearer ${COOLIFY_TOKEN}" \
      "$url")
  fi
  
  response=$(cat "$temp_file")
  rm -f "$temp_file"
  
  # Handle HTTP errors
  if [[ "$http_code" -ge 400 ]]; then
    local error_msg
    error_msg=$(echo "$response" | jq -r '.message // .error // "Unknown error"' 2>/dev/null || echo "HTTP $http_code error")
    
    error_response "APIError" \
      "API request failed (HTTP $http_code): $error_msg" \
      "Check your API token and parameters"
    return 1
  fi
  
  echo "$response"
}

success_response() {
  local data="$1"
  local count="${2:-}"
  
  if [[ -n "$count" ]]; then
    echo "$data" | jq --argjson cnt "$count" '{success: true, data: ., count: $cnt}'
  else
    echo "$data" | jq '{success: true, data: .}'
  fi
}

error_response() {
  local type="$1"
  local message="$2"
  local hint="${3:-}"
  
  jq -n \
    --arg type "$type" \
    --arg msg "$message" \
    --arg hint "$hint" \
    '{success: false, error: {type: $type, message: $msg, hint: $hint}}'
}

# ============================================================================
# Applications Commands
# ============================================================================

cmd_applications_list() {
  local tag=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --tag)
        tag="$2"
        shift 2
        ;;
      *)
        error_response "UnknownOption" "Unknown option: $1" "Run: coolify applications list --help"
        return 1
        ;;
    esac
  done
  
  local endpoint="/applications"
  [[ -n "$tag" ]] && endpoint="${endpoint}?tag=${tag}"
  
  local response
  response=$(api_call GET "$endpoint")
  
  local count
  count=$(echo "$response" | jq 'length')
  success_response "$response" "$count"
}

cmd_applications_get() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        error_response "UnknownOption" "Unknown option: $1" "Run: coolify applications get --uuid <uuid>"
        return 1
        ;;
    esac
  done
  
  if [[ -z "$uuid" ]]; then
    error_response "MissingParameter" "Missing required parameter: --uuid" "Usage: coolify applications get --uuid <uuid>"
    return 1
  fi
  
  local response
  response=$(api_call GET "/applications/${uuid}")
  success_response "$response"
}

cmd_applications_start() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        shift
        ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/applications/${uuid}/start")
  success_response "$response"
}

cmd_applications_stop() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        shift
        ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/applications/${uuid}/stop")
  success_response "$response"
}

cmd_applications_restart() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        shift
        ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/applications/${uuid}/restart")
  success_response "$response"
}

cmd_applications_logs() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        shift
        ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/applications/${uuid}/logs")
  success_response "$response"
}

cmd_applications_envs() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list)
      cmd_applications_envs_list "$@"
      ;;
    create)
      cmd_applications_envs_create "$@"
      ;;
    update)
      cmd_applications_envs_update "$@"
      ;;
    delete)
      cmd_applications_envs_delete "$@"
      ;;
    bulk-update)
      cmd_applications_envs_bulk_update "$@"
      ;;
    *)
      error_response "UnknownSubcommand" "Unknown envs subcommand: $subcommand" \
        "Available: list, create, update, delete, bulk-update"
      return 1
      ;;
  esac
}

cmd_applications_envs_list() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid)
        uuid="$2"
        shift 2
        ;;
      *)
        shift
        ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/applications/${uuid}/envs")
  success_response "$response"
}

cmd_applications_envs_create() {
  local uuid="" key="" value="" is_runtime="true" is_buildtime="false"
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      --key) key="$2"; shift 2 ;;
      --value) value="$2"; shift 2 ;;
      --is-runtime) is_runtime="$2"; shift 2 ;;
      --is-buildtime) is_buildtime="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  [[ -z "$key" ]] && { error_response "MissingParameter" "Missing --key" ""; return 1; }
  [[ -z "$value" ]] && { error_response "MissingParameter" "Missing --value" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg key "$key" \
    --arg value "$value" \
    --argjson runtime "$is_runtime" \
    --argjson buildtime "$is_buildtime" \
    '{key: $key, value: $value, is_runtime: $runtime, is_buildtime: $buildtime}')
  
  local response
  response=$(api_call POST "/applications/${uuid}/envs" "$data")
  success_response "$response"
}

cmd_applications_envs_update() {
  local uuid="" env_uuid="" value=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      --env-uuid) env_uuid="$2"; shift 2 ;;
      --value) value="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  [[ -z "$env_uuid" ]] && { error_response "MissingParameter" "Missing --env-uuid" ""; return 1; }
  [[ -z "$value" ]] && { error_response "MissingParameter" "Missing --value" ""; return 1; }
  
  local data
  data=$(jq -n --arg value "$value" '{value: $value}')
  
  local response
  response=$(api_call PATCH "/applications/${uuid}/envs/${env_uuid}" "$data")
  success_response "$response"
}

cmd_applications_envs_delete() {
  local uuid="" env_uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      --env-uuid) env_uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  [[ -z "$env_uuid" ]] && { error_response "MissingParameter" "Missing --env-uuid" ""; return 1; }
  
  local response
  response=$(api_call DELETE "/applications/${uuid}/envs/${env_uuid}")
  success_response "$response"
}

cmd_applications_envs_bulk_update() {
  local uuid="" json=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      --json) json="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  [[ -z "$json" ]] && { error_response "MissingParameter" "Missing --json" ""; return 1; }
  
  local response
  response=$(api_call POST "/applications/${uuid}/envs/bulk" "$json")
  success_response "$response"
}

cmd_applications_create_public() {
  local project_uuid="" server_uuid="" git_repository="" git_branch="" name=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --git-repository) git_repository="$2"; shift 2 ;;
      --git-branch) git_branch="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$git_repository" ]] && { error_response "MissingParameter" "Missing --git-repository" ""; return 1; }
  [[ -z "$git_branch" ]] && { error_response "MissingParameter" "Missing --git-branch" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg repo "$git_repository" \
    --arg branch "$git_branch" \
    --arg name "$name" \
    '{project_uuid: $project, server_uuid: $server, git_repository: $repo, git_branch: $branch, name: $name, build_pack: "nixpacks", ports_exposes: "3000"}')
  
  local response
  response=$(api_call POST "/applications/public" "$data")
  success_response "$response"
}

# ============================================================================
# Databases Commands
# ============================================================================

cmd_databases_list() {
  local response
  response=$(api_call GET "/databases")
  
  local count
  count=$(echo "$response" | jq 'length')
  success_response "$response" "$count"
}

cmd_databases_get() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/databases/${uuid}")
  success_response "$response"
}

cmd_databases_start() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/databases/${uuid}/start")
  success_response "$response"
}

cmd_databases_stop() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/databases/${uuid}/stop")
  success_response "$response"
}

cmd_databases_restart() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call POST "/databases/${uuid}/restart")
  success_response "$response"
}

cmd_databases_delete() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call DELETE "/databases/${uuid}")
  success_response "$response"
}

cmd_databases_create_postgresql() {
  local project_uuid="" server_uuid="" name="" postgres_user="postgres" postgres_password="" postgres_db=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --postgres-user) postgres_user="$2"; shift 2 ;;
      --postgres-password) postgres_password="$2"; shift 2 ;;
      --postgres-db) postgres_db="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg user "$postgres_user" \
    --arg password "$postgres_password" \
    --arg db "$postgres_db" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "postgresql", postgres_user: $user, postgres_password: $password, postgres_db: $db}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}


cmd_databases_create_mysql() {
  local project_uuid="" server_uuid="" name="" mysql_root_password="" mysql_database=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --mysql-root-password) mysql_root_password="$2"; shift 2 ;;
      --mysql-database) mysql_database="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg password "$mysql_root_password" \
    --arg database "$mysql_database" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "mysql", mysql_root_password: $password, mysql_database: $database}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_mariadb() {
  local project_uuid="" server_uuid="" name="" mariadb_root_password="" mariadb_database=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --mariadb-root-password) mariadb_root_password="$2"; shift 2 ;;
      --mariadb-database) mariadb_database="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg password "$mariadb_root_password" \
    --arg database "$mariadb_database" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "mariadb", mariadb_root_password: $password, mariadb_database: $database}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_mongodb() {
  local project_uuid="" server_uuid="" name="" mongo_initdb_root_username="" mongo_initdb_root_password=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --mongo-initdb-root-username) mongo_initdb_root_username="$2"; shift 2 ;;
      --mongo-initdb-root-password) mongo_initdb_root_password="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg username "$mongo_initdb_root_username" \
    --arg password "$mongo_initdb_root_password" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "mongodb", mongo_initdb_root_username: $username, mongo_initdb_root_password: $password}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_redis() {
  local project_uuid="" server_uuid="" name="" redis_password=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --redis-password) redis_password="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg password "$redis_password" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "redis", redis_password: $password}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_keydb() {
  local project_uuid="" server_uuid="" name="" keydb_password=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --keydb-password) keydb_password="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg password "$keydb_password" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "keydb", keydb_password: $password}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_clickhouse() {
  local project_uuid="" server_uuid="" name="" clickhouse_admin_user="" clickhouse_admin_password=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --clickhouse-admin-user) clickhouse_admin_user="$2"; shift 2 ;;
      --clickhouse-admin-password) clickhouse_admin_password="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg user "$clickhouse_admin_user" \
    --arg password "$clickhouse_admin_password" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "clickhouse", clickhouse_admin_user: $user, clickhouse_admin_password: $password}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}

cmd_databases_create_dragonfly() {
  local project_uuid="" server_uuid="" name="" dragonfly_password=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --project-uuid) project_uuid="$2"; shift 2 ;;
      --server-uuid) server_uuid="$2"; shift 2 ;;
      --name) name="$2"; shift 2 ;;
      --dragonfly-password) dragonfly_password="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$project_uuid" ]] && { error_response "MissingParameter" "Missing --project-uuid" ""; return 1; }
  [[ -z "$server_uuid" ]] && { error_response "MissingParameter" "Missing --server-uuid" ""; return 1; }
  [[ -z "$name" ]] && { error_response "MissingParameter" "Missing --name" ""; return 1; }
  
  local data
  data=$(jq -n \
    --arg project "$project_uuid" \
    --arg server "$server_uuid" \
    --arg name "$name" \
    --arg password "$dragonfly_password" \
    '{project_uuid: $project, server_uuid: $server, name: $name, type: "dragonfly", dragonfly_password: $password}')
  
  local response
  response=$(api_call POST "/databases" "$data")
  success_response "$response"
}


# ============================================================================
# Deployment Commands
# ============================================================================

cmd_deploy() {
  local uuid="" force="false" tag="" instant_deploy="false"
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      --tag) tag="$2"; shift 2 ;;
      --force) force="true"; shift ;;
      --instant-deploy) instant_deploy="true"; shift ;;
      *) shift ;;
    esac
  done
  
  if [[ -z "$uuid" && -z "$tag" ]]; then
    error_response "MissingParameter" "Missing --uuid or --tag" "Provide either --uuid or --tag"
    return 1
  fi
  
  local data
  data=$(jq -n \
    --argjson force "$force" \
    --argjson instant "$instant_deploy" \
    '{force: $force, instant_deploy: $instant}')
  
  local endpoint
  if [[ -n "$uuid" ]]; then
    endpoint="/applications/${uuid}/deploy"
  else
    endpoint="/deploy?tag=${tag}"
  fi
  
  local response
  response=$(api_call POST "$endpoint" "$data")
  success_response "$response"
}

cmd_deployments_list() {
  local response
  response=$(api_call GET "/deployments")
  success_response "$response"
}

cmd_deployments_get() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/deployments/${uuid}")
  success_response "$response"
}

# ============================================================================
# Servers Commands
# ============================================================================

cmd_servers_list() {
  local response
  response=$(api_call GET "/servers")
  
  local count
  count=$(echo "$response" | jq 'length')
  success_response "$response" "$count"
}

cmd_servers_get() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/servers/${uuid}")
  success_response "$response"
}

# ============================================================================
# Projects Commands
# ============================================================================

cmd_projects_list() {
  local response
  response=$(api_call GET "/projects")
  
  local count
  count=$(echo "$response" | jq 'length')
  success_response "$response" "$count"
}

cmd_projects_get() {
  local uuid=""
  
  while [[ $# -gt 0 ]]; do
    case $1 in
      --uuid) uuid="$2"; shift 2 ;;
      *) shift ;;
    esac
  done
  
  [[ -z "$uuid" ]] && { error_response "MissingParameter" "Missing --uuid" ""; return 1; }
  
  local response
  response=$(api_call GET "/projects/${uuid}")
  success_response "$response"
}

# ============================================================================
# Teams Commands
# ============================================================================

cmd_teams_list() {
  local response
  response=$(api_call GET "/teams")
  success_response "$response"
}

cmd_teams_current() {
  local response
  response=$(api_call GET "/teams/current")
  success_response "$response"
}

# ============================================================================
# Main Command Router
# ============================================================================

cmd_applications() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_applications_list "$@" ;;
    get) cmd_applications_get "$@" ;;
    start) cmd_applications_start "$@" ;;
    stop) cmd_applications_stop "$@" ;;
    restart) cmd_applications_restart "$@" ;;
    logs) cmd_applications_logs "$@" ;;
    envs) cmd_applications_envs "$@" ;;
    create-public) cmd_applications_create_public "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown applications subcommand: $subcommand" \
        "Available: list, get, start, stop, restart, logs, envs, create-public"
      return 1
      ;;
  esac
}

cmd_databases() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_databases_list "$@" ;;
    get) cmd_databases_get "$@" ;;
    start) cmd_databases_start "$@" ;;
    stop) cmd_databases_stop "$@" ;;
    restart) cmd_databases_restart "$@" ;;
    delete) cmd_databases_delete "$@" ;;
    create-postgresql) cmd_databases_create_postgresql "$@" ;;
    create-mysql) cmd_databases_create_mysql "$@" ;;
    create-mariadb) cmd_databases_create_mariadb "$@" ;;
    create-mongodb) cmd_databases_create_mongodb "$@" ;;
    create-redis) cmd_databases_create_redis "$@" ;;
    create-keydb) cmd_databases_create_keydb "$@" ;;
    create-clickhouse) cmd_databases_create_clickhouse "$@" ;;
    create-dragonfly) cmd_databases_create_dragonfly "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown databases subcommand: $subcommand" \
        "Available: list, get, start, stop, restart, delete, create-postgresql, create-mysql, create-mariadb, create-mongodb, create-redis, create-keydb, create-clickhouse, create-dragonfly"
      return 1
      ;;
  esac
}

cmd_deployments() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_deployments_list "$@" ;;
    get) cmd_deployments_get "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown deployments subcommand: $subcommand" \
        "Available: list, get"
      return 1
      ;;
  esac
}

cmd_servers() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_servers_list "$@" ;;
    get) cmd_servers_get "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown servers subcommand: $subcommand" \
        "Available: list, get"
      return 1
      ;;
  esac
}

cmd_projects() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_projects_list "$@" ;;
    get) cmd_projects_get "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown projects subcommand: $subcommand" \
        "Available: list, get"
      return 1
      ;;
  esac
}

cmd_teams() {
  local subcommand="${1:-}"
  shift || true
  
  case "$subcommand" in
    list) cmd_teams_list "$@" ;;
    current) cmd_teams_current "$@" ;;
    *)
      error_response "UnknownSubcommand" "Unknown teams subcommand: $subcommand" \
        "Available: list, current"
      return 1
      ;;
  esac
}

show_help() {
  cat <<EOF
Coolify CLI - Manage Coolify deployments via API

Usage: coolify <command> <subcommand> [options]

Commands:
  applications    Manage applications
  databases       Manage databases
  deploy          Deploy an application
  deployments     View deployments
  servers         Manage servers
  projects        Manage projects
  teams           Manage teams

Examples:
  coolify applications list
  coolify applications get --uuid abc-123
  coolify deploy --uuid abc-123 --force
  coolify databases create-postgresql --project-uuid proj-123 --server-uuid srv-456 --name mydb

Environment Variables:
  COOLIFY_TOKEN      API token (required)
  COOLIFY_API_URL    API base URL (default: https://app.coolify.io/api/v1)

For more information, see SKILL.md
EOF
}

# ============================================================================
# Main Entry Point
# ============================================================================

main() {
  # Check requirements first
  check_requirements
  
  local command="${1:-}"
  
  if [[ -z "$command" || "$command" == "--help" || "$command" == "-h" ]]; then
    show_help
    exit 0
  fi
  
  shift
  
  case "$command" in
    applications) cmd_applications "$@" ;;
    databases) cmd_databases "$@" ;;
    deploy) cmd_deploy "$@" ;;
    deployments) cmd_deployments "$@" ;;
    servers) cmd_servers "$@" ;;
    projects) cmd_projects "$@" ;;
    teams) cmd_teams "$@" ;;
    *)
      error_response "UnknownCommand" "Unknown command: $command" "Run: coolify --help"
      exit 1
      ;;
  esac
}

main "$@"
```

