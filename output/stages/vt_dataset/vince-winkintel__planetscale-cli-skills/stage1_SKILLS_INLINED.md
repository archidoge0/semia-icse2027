---
name: planetscale-cli-skills
description: Comprehensive PlanetScale CLI (pscale) command reference and workflows for database management via terminal. Use when user mentions PlanetScale CLI, pscale commands, database branches, deploy requests, schema migrations, or any PlanetScale terminal operations. Routes to specialized sub-skills for auth, branches, deploy requests, databases, backups, and 10+ other pscale commands. Triggers on pscale, PlanetScale CLI, database branch, deploy request, schema migration, PlanetScale automation.
requirements:
  binaries:
    - pscale
  binaries_optional:
    - grep
  env_optional:
    - PLANETSCALE_SERVICE_TOKEN_ID
    - PLANETSCALE_SERVICE_TOKEN
  notes: |
    Requires PlanetScale CLI authentication via 'pscale auth login' (stores token in ~/.config/planetscale/).
    Automation scripts use shell eval - ensure branch/database names come from trusted sources only (not user input).
    Scripts require PCRE-enabled grep (grep -oP) - may need adjustment on BSD/macOS systems.
---

# PlanetScale CLI Skills

Comprehensive `pscale` command reference and workflows for managing PlanetScale databases via terminal.

## Overview

The PlanetScale CLI brings database branches, deploy requests, and schema migrations to your fingertips. This skill provides command references, automation scripts, and decision trees for all `pscale` operations.

## Sub-Skills

| Command | Skill | Use When |
|---------|-------|----------|
| **auth** | `pscale-auth` | Login, logout, service tokens, authentication management |
| **branch** | `pscale-branch` | Create, delete, promote, diff, list database branches |
| **deploy-request** | `pscale-deploy-request` | Create, review, deploy, revert schema changes |
| **database** | `pscale-database` | Create, list, show, delete databases |
| **backup** | `pscale-backup` | Create, list, show, delete branch backups |
| **password** | `pscale-password` | Create, list, delete connection passwords |
| **org** | `pscale-org` | List, show, switch organizations |
| **service-token** | `pscale-service-token` | Create, manage CI/CD service tokens |

## Decision Trees

### Should I use a branch or deploy request?

```
What's your goal?
├─ Experimenting with schema changes → Create branch (pscale-branch)
├─ Testing schema in isolation → Create branch (pscale-branch)
├─ Ready to deploy schema to production → Create deploy request (pscale-deploy-request)
└─ Reviewing schema changes before production → Review deploy request (pscale-deploy-request)
```

### Service token vs password?

```
What's your use case?
├─ CI/CD pipeline → Service token (pscale-service-token)
├─ Local development → Password (pscale-password)
├─ Production application → Service token (rotatable, secure)
└─ One-off admin task → Password (temporary)
```

### Direct promotion vs deploy request?

```
Production readiness?
├─ Immediate promotion (dangerous) → pscale branch promote (pscale-branch)
├─ Review + approval workflow → pscale deploy-request create (pscale-deploy-request)
└─ Safe production deployment → Always use deploy requests
```

## Common Workflows

### Schema Migration Workflow

Complete workflow from branch creation to production deployment:

```bash
# 1. Create development branch
pscale branch create <database> <branch-name>

# 2. Make schema changes (via shell, ORM, or direct SQL)
pscale shell <database> <branch-name>

# 3. View schema diff
pscale branch diff <database> <branch-name>

# 4. Create deploy request
pscale deploy-request create <database> <branch-name>

# 5. Review and deploy
pscale deploy-request deploy <database> <deploy-request-number>

# 6. Verify deployment
pscale deploy-request show <database> <deploy-request-number>
```

See `scripts/` directory for automation.

### Branch Development Workflow

```bash
# Create branch from main
pscale branch create <database> <feature-branch> --from main

# Work on schema changes
pscale shell <database> <feature-branch>

# Check diff before deploying
pscale branch diff <database> <feature-branch>

# Create deploy request when ready
pscale deploy-request create <database> <feature-branch>
```

### CI/CD Integration

```bash
# Create service token for CI/CD
pscale service-token create --org <org>

# Use in CI/CD pipelines (GitHub Actions, GitLab CI, etc.)
export PLANETSCALE_SERVICE_TOKEN_ID=<token-id>
export PLANETSCALE_SERVICE_TOKEN=<token>

# Deploy via CI/CD
pscale deploy-request create <database> <branch> --auto-approve
```

## Quick Reference

### Most Common Commands

```bash
# Authentication
pscale auth login
pscale auth logout

# Branch management
pscale branch create <database> <branch> [--from <source-branch>]
pscale branch list <database>
pscale branch delete <database> <branch>

# Deploy requests
pscale deploy-request create <database> <branch>
pscale deploy-request list <database>
pscale deploy-request deploy <database> <number>

# Database operations
pscale database create <database> --org <org>
pscale database list
pscale shell <database> <branch>
```

## Related Skills

- **drizzle-kit** - ORM schema management and migrations
- **gitlab-cli-skills** - GitLab MR workflow integration
- **github** - GitHub PR and CI/CD integration

## Automation Scripts

See `scripts/` directory for token-efficient automation:

- `create-branch-for-mr.sh` - Create PlanetScale branch matching your MR/PR branch name
- `deploy-schema-change.sh` - Complete schema migration workflow
- `sync-branch-with-main.sh` - Sync development branch with main

Scripts execute without loading into context (~90% token savings).

## Resources

- Official docs: https://planetscale.com/docs/reference/planetscale-cli
- GitHub: https://github.com/planetscale/cli
- Community: https://github.com/planetscale/discussion

## [Additional Markdown]

### README.md

# 🌐 PlanetScale CLI Skills

Comprehensive `pscale` command reference and automation workflows for managing PlanetScale databases via terminal.

[![ClawHub](https://img.shields.io/badge/ClawHub-planetscale--cli--skills-blue)](https://clawhub.com/skills/planetscale-cli-skills)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 🎯 What This Skill Provides

- **8 sub-skills** covering all major `pscale` commands
- **3 automation scripts** for common workflows (create branch, deploy schema, sync)
- **Decision trees** for common questions (branch vs deploy request, tokens vs passwords)
- **Troubleshooting sections** for self-service problem solving
- **Complete command reference** in each sub-skill's `references/` directory
- **Token-efficient workflows** (~90-95% reduction for repetitive operations)

## 📦 Installation

### Via ClawHub

```bash
clawhub install planetscale-cli-skills
```

### Via Git

```bash
git clone https://github.com/vince-winkintel/planetscale-cli-skills.git
```

## 🚀 Quick Start

### Prerequisites

Install the PlanetScale CLI:

```bash
# macOS
brew install planetscale/tap/pscale

# Linux
wget https://github.com/planetscale/cli/releases/latest/download/pscale_X.X.X_linux_amd64.tar.gz
tar -xzf pscale_*.tar.gz
sudo mv pscale /usr/local/bin/

# Windows
scoop bucket add pscale https://github.com/planetscale/scoop-bucket.git
scoop install pscale
```

### Authenticate

```bash
# Interactive login
pscale auth login

# Or use service tokens for CI/CD
export PLANETSCALE_SERVICE_TOKEN_ID=<token-id>
export PLANETSCALE_SERVICE_TOKEN=<token>
```

### Create Your First Branch

```bash
# Using automation script
./scripts/create-branch-for-mr.sh \
  --database my-database \
  --branch feature-branch

# Or manually
pscale branch create my-database feature-branch --from main
```

## 🧩 Sub-Skills

| Skill | Use When | Common Commands |
|-------|----------|----------------|
| **pscale-auth** | Login, logout, authentication | `pscale auth login/logout` |
| **pscale-branch** | Create, diff, promote branches | `pscale branch create/list/diff` |
| **pscale-deploy-request** | Deploy schema changes safely | `pscale deploy-request create/deploy` |
| **pscale-database** | Manage databases, open shells | `pscale database list`, `pscale shell` |
| **pscale-backup** | Create and restore backups | `pscale backup create/list` |
| **pscale-password** | Connection passwords | `pscale password create/list` |
| **pscale-org** | Switch organizations | `pscale org list/switch` |
| **pscale-service-token** | CI/CD authentication | `pscale service-token create` |

## 🛠️ Automation Scripts

All scripts in `scripts/` directory execute without loading into context (~90% token savings).

### create-branch-for-mr.sh

Create PlanetScale branch matching your MR or PR:

```bash
./scripts/create-branch-for-mr.sh \
  --database my-database \
  --branch feature-schema-migration
```

### deploy-schema-change.sh

Complete schema deployment workflow:

```bash
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch feature-schema-v2 \
  --deploy
```

### sync-branch-with-main.sh

Refresh development branch with main:

```bash
./scripts/sync-branch-with-main.sh \
  --database my-db \
  --branch feature-branch
```

## 🌊 Common Workflows

### Schema Migration (Safe Production Deployment)

```bash
# 1. Create branch
pscale branch create my-db feature-schema --from main

# 2. Make schema changes
pscale shell my-db feature-schema
-- ALTER TABLE users ADD COLUMN last_login DATETIME;

# 3. View diff
pscale branch diff my-db feature-schema

# 4. Create deploy request
pscale deploy-request create my-db feature-schema

# 5. Deploy
pscale deploy-request deploy my-db 1
```

### CI/CD Integration (GitHub Actions)

```yaml
deploy-schema:
  steps:
    - name: Create branch
      run: |
        ./scripts/create-branch-for-mr.sh \
          --database ${{ secrets.DATABASE }} \
          --branch ${{ github.ref_name }}
    
    - name: Apply schema
      run: |
        pscale shell ${{ secrets.DATABASE }} ${{ github.ref_name }} < migrations.sql
    
    - name: Deploy
      run: |
        ./scripts/deploy-schema-change.sh \
          --database ${{ secrets.DATABASE }} \
          --branch ${{ github.ref_name }} \
          --deploy
```

### Drizzle ORM Integration

```bash
# 1. Edit your schema file
vim schema.sql

# 2. Create PlanetScale branch and apply changes
./scripts/create-branch-for-mr.sh --database my-database --branch $(git branch --show-current)
pscale shell my-database $(git branch --show-current) < schema.sql

# 3. Deploy
./scripts/deploy-schema-change.sh --database my-database --branch $(git branch --show-current) --deploy

# 4. Pull schema back to Drizzle
pnpm drizzle-kit introspect
```

## 🎓 Decision Trees

### Branch vs Deploy Request?

```
What's your goal?
├─ Experimenting → Create branch
├─ Testing changes → Create branch
├─ Ready for production → Create deploy request
└─ Review before prod → Deploy request (safe, reviewable)
```

### Service Token vs Password?

```
Use case?
├─ CI/CD pipeline → Service token (rotatable, scoped)
├─ Local development → Password (temporary)
├─ Production app → Service token
└─ One-off admin → Password
```

### Direct Promotion vs Deploy Request?

```
⚠️ Always use deploy requests for production
```

## 📊 Token Efficiency

| Operation | Manual (7 steps) | Script (1 command) | Savings |
|-----------|-----------------|-------------------|---------|
| Schema migration | ~3000 tokens | ~150 tokens | **95%** |
| Branch creation | ~500 tokens | ~50 tokens | **90%** |
| Deploy request | ~800 tokens | ~80 tokens | **90%** |

## 🔗 Related Skills

- **drizzle-kit** - ORM schema management
- **gitlab-cli-skills** - GitLab MR integration
- **github** - GitHub PR and CI/CD

## 📚 Resources

- [PlanetScale CLI Docs](https://planetscale.com/docs/reference/planetscale-cli)
- [PlanetScale GitHub](https://github.com/planetscale/cli)
- [ClawHub Page](https://clawhub.com/skills/planetscale-cli-skills)

## 🤝 Contributing

Contributions welcome! Please:
1. Follow existing skill structure patterns
2. Include decision trees and troubleshooting
3. Add scripts to `scripts/` directory
4. Update README.md and relevant SKILL.md files

## 📄 License

MIT License - see [LICENSE](LICENSE) file.

## 🙏 Acknowledgments

- Built for [OpenClaw](https://openclaw.ai) AI agents
- Optimized using [skill-creator](https://clawhub.com/skills/skill-creator) patterns
- Inspired by [gitlab-cli-skills](https://github.com/vince-winkintel/gitlab-cli-skills)

### pscale-auth/SKILL.md

---
name: pscale-auth
description: Manage PlanetScale CLI authentication including login/logout, check auth status, and switch accounts. Use when setting up pscale for first time, troubleshooting auth issues, switching PlanetScale accounts, or managing authentication sessions. Triggers on auth, login, logout, authentication, credentials, PlanetScale account.
---

# pscale auth

Manage authentication for the PlanetScale CLI.

## Common Commands

```bash
# Login to PlanetScale (opens browser)
pscale auth login

# Logout
pscale auth logout

# Check current authentication status
pscale org show
```

## Authentication Methods

### 1. Interactive Login (Default)

Opens browser for OAuth flow:

```bash
pscale auth login
```

**Best for:** Local development, first-time setup

### 2. Service Tokens (CI/CD)

For automated environments:

```bash
export PLANETSCALE_SERVICE_TOKEN_ID=<token-id>
export PLANETSCALE_SERVICE_TOKEN=<token>
pscale database list --org <org>
```

**Best for:** CI/CD pipelines, automation, production deployments

See `pscale-service-token` skill for token creation.

## Workflows

### First-Time Setup

```bash
# 1. Login
pscale auth login

# 2. Verify authentication
pscale org show

# 3. List databases to confirm access
pscale database list --org <org>
```

### Switch Between Accounts

```bash
# Logout current account
pscale auth logout

# Login with different account
pscale auth login
```

### CI/CD Authentication

```bash
# Create service token (see pscale-service-token)
pscale service-token create --org <org>

# Use in CI/CD environment
export PLANETSCALE_SERVICE_TOKEN_ID=<token-id>
export PLANETSCALE_SERVICE_TOKEN=<token>

# Test authentication
pscale database list --org <org>
```

## Troubleshooting

### Login fails / browser doesn't open

**Symptoms:** `pscale auth login` hangs or fails

**Solutions:**
- Check network connectivity
- Ensure firewall allows https://auth.planetscale.com
- Try headless browser auth (not supported by pscale, use service tokens instead)
- Use service token for non-interactive environments

### "Unauthorized" errors

**Symptoms:** `401 Unauthorized` or `403 Forbidden` responses

**Solutions:**
- Run `pscale auth logout && pscale auth login` to refresh session
- Verify organization access: `pscale org show`
- Check service token hasn't expired (if using tokens)
- Ensure token has required permissions (database read/write, branch create, etc.)

### Multiple accounts / wrong org

**Symptoms:** Cannot access expected databases

**Solutions:**
- Check current org: `pscale org show`
- Switch org: `pscale org switch <org-name>`
- List all orgs: `pscale org list`
- Logout and login with correct account

### Service token authentication fails

**Symptoms:** Token authentication not working in CI/CD

**Solutions:**
- Verify both `PLANETSCALE_SERVICE_TOKEN_ID` and `PLANETSCALE_SERVICE_TOKEN` are set
- Check token hasn't been revoked: `pscale service-token list --org <org>`
- Ensure token has required permissions for the operation
- Use `--debug` flag to see authentication details

## Related Skills

- **pscale-service-token** - Create and manage service tokens for CI/CD
- **pscale-org** - Switch between organizations
- **pscale-database** - Database operations requiring authentication

## References

See `references/commands.md` for complete `pscale auth` command reference.

### pscale-auth/references/commands.md

Manage authentication

Usage:
  pscale auth [command]

Available Commands:
  check       Check if you are authenticated
  login       Authenticate with the PlanetScale API
  logout      Log out of the PlanetScale API

Flags:
  -h, --help   help for auth

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale auth [command] --help" for more information about a command.

### pscale-backup/SKILL.md

---
name: pscale-backup
description: Create, list, show, and delete branch backups. Use when creating database backups, restoring from backups, managing backup lifecycle, or scheduling automated backups. Triggers on backup, restore, database backup, backup branch.
---

# pscale backup

Create, list, show, and delete branch backups.

## Common Commands

```bash
# Create backup
pscale backup create <database> <branch>

# List backups
pscale backup list <database> <branch>

# Show backup details
pscale backup show <database> <branch> <backup-id>

# Delete backup
pscale backup delete <database> <branch> <backup-id>
```

## Workflows

### Backup Before Migration

```bash
# Create backup before schema changes
pscale backup create my-database main

# Proceed with migration
pscale deploy-request deploy my-database 1

# If issues, restore from backup (contact PlanetScale support)
```

## Related Skills

- **pscale-branch** - Backup specific branches
- **pscale-deploy-request** - Backup before deploying

## References

See `references/commands.md` for complete command reference.

### pscale-backup/references/commands.md

Create, list, show, and delete branch backups

Usage:
  pscale backup [command]

Available Commands:
  create      Backup a branch's data and schema
  delete      Delete a branch backup
  list        List all backups of a branch
  restore     Restore a backup to a new branch
  show        Show a specific backup of a branch

Flags:
  -h, --help         help for backup
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale backup [command] --help" for more information about a command.

### pscale-branch/SKILL.md

---
name: pscale-branch
description: Create, delete, promote, diff, and manage PlanetScale database branches. Use when creating development branches for schema changes, viewing schema diffs, promoting branches to production, or managing branch lifecycle. Essential for schema migration workflows. Triggers on branch, create branch, schema diff, promote branch, development branch, database branch.
---

# pscale branch

Create, delete, diff, and manage database branches.

## Common Commands

```bash
# Create branch from main
pscale branch create <database> <branch-name>

# Create branch from specific source
pscale branch create <database> <branch-name> --from <source-branch>

# List all branches
pscale branch list <database>

# Show branch details
pscale branch show <database> <branch-name>

# View schema diff
pscale branch diff <database> <branch-name>

# View schema
pscale branch schema <database> <branch-name>

# Delete branch
pscale branch delete <database> <branch-name>

# Promote to production
pscale branch promote <database> <branch-name>
```

## Workflows

### Schema Migration Workflow (Standard)

```bash
# 1. Create development branch
pscale branch create my-database feature-migration --from main

# 2. Make schema changes (via shell, ORM, or direct SQL)
pscale shell my-database feature-migration
# ... run ALTER TABLE, CREATE TABLE, etc.

# 3. View changes
pscale branch diff my-database feature-migration

# 4. Create deploy request (safer than direct promotion)
pscale deploy-request create my-database feature-migration

# 5. Deploy via deploy request (see pscale-deploy-request)
```

### Quick Branch for MR/PR

```bash
# Match PlanetScale branch to your MR/PR branch
BRANCH_NAME="feature-add-user-preferences"
pscale branch create my-database $BRANCH_NAME --from main
```

See `scripts/create-branch-for-mr.sh` for automation.

### Schema Comparison

```bash
# Compare branch schema with main
pscale branch diff <database> <branch-name>

# View full branch schema
pscale branch schema <database> <branch-name>

# Export schema to file
pscale branch schema <database> <branch-name> > schema.sql
```

### Branch Cleanup

```bash
# List all branches
pscale branch list <database>

# Delete merged/stale branches
pscale branch delete <database> <old-branch-name>
```

## Decision Trees

### Should I promote directly or use deploy request?

```
What's your environment?
├─ Production database → ALWAYS use deploy request (safe, reviewable)
├─ Pre-production database with team → Use deploy request (review workflow)
├─ Personal dev database → Direct promotion OK (but deploy request still safer)
└─ Experimental changes → Keep as branch, don't promote
```

### When to create a new branch?

```
What's your goal?
├─ Schema migration for feature → Create branch (from main)
├─ Testing schema changes → Create branch (isolated)
├─ Hotfix schema change → Create branch (from production)
├─ Experiment / spike → Create branch (delete after)
└─ Working on existing schema → Use existing branch
```

## Troubleshooting

### "Branch already exists"

**Solution:**
```bash
# Check existing branches
pscale branch list <database>

# Use different name or delete existing
pscale branch delete <database> <existing-branch>
```

### Schema diff shows no changes

**Causes:**
- No schema changes made yet
- Changes not committed in database session
- Comparing branch to itself

**Solution:**
```bash
# Verify schema was modified
pscale branch schema <database> <branch-name>

# Ensure you're in the right branch when making changes
pscale shell <database> <branch-name>
```

### Cannot delete branch

**Error:** "Branch is protected" or "Branch is a production branch"

**Solution:**
```bash
# Demote production branch first
pscale branch demote <database> <branch-name>

# Then delete
pscale branch delete <database> <branch-name>
```

### Branch creation fails

**Common causes:**
- Invalid branch name (spaces, special chars)
- Source branch doesn't exist
- Insufficient permissions

**Solution:**
```bash
# Use valid branch name (alphanumeric, hyphens, underscores)
pscale branch create <database> my-feature-branch --from main

# Verify source branch exists
pscale branch list <database> | grep main
```

## Related Skills

- **pscale-deploy-request** - Create deploy requests from branches (safer than direct promotion)
- **pscale-database** - Database management
- **drizzle-kit** - ORM-based schema migrations (generates SQL for pscale shell)
- **gitlab-cli-skills** - MR/PR integration (match branch names across tools)

## References

See `references/commands.md` for complete `pscale branch` command reference.

## Branch Lifecycle

```
main (production)
  │
  ├─ Create branch ──> feature-branch (development)
  │                         │
  │                         ├─ Make schema changes
  │                         ├─ Test changes
  │                         └─ Create deploy request
  │                               │
  └─ Deploy ←──────────────────────┘
```

## Best Practices

1. **Always create branches from main** for schema changes
2. **Use descriptive branch names** matching MR/PR numbers when applicable
3. **Run diff before deploy request** to review changes
4. **Delete merged branches** to keep branch list clean
5. **Use deploy requests** instead of direct promotion (reviewable, revertable)
6. **Test schema changes** in branch before deploying

### pscale-branch/references/commands.md

Create, delete, diff, and manage branches

Usage:
  pscale branch [command]

Available Commands:
  create          Create a new branch from a database
  delete          Delete a branch from a database
  demote          Demote a production branch to development
  diff            Show the diff of a branch
  lint            Lints the schema for a branch
  list            List all branches of a database
  promote         Promote a new branch from a database
  refresh-schema  Refresh the schema for a database branch
  routing-rules   Fetch or update your keyspace routing rules
  safe-migrations Enable or disable safe migrations on a branch
  schema          Show the schema of a branch
  show            Show a specific branch of a database
  switch          Switches the current project to use the specified branch

Flags:
  -h, --help         help for branch
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale branch [command] --help" for more information about a command.

### pscale-database/SKILL.md

---
name: pscale-database
description: Create, list, show, delete, and manage PlanetScale databases. Use when creating new databases, listing available databases, viewing database details, deleting databases, or opening database shells. Triggers on database, create database, list databases, database shell, pscale shell.
---

# pscale database

Create, read, delete, and manage databases.

## Common Commands

```bash
# List all databases
pscale database list --org <org>

# Create database
pscale database create <database> --org <org>

# Show database details
pscale database show <database>

# Delete database
pscale database delete <database>

# Open database shell
pscale shell <database> <branch>
```

## Workflows

### Database Creation

```bash
# Create new database
pscale database create my-new-db --org my-org

# Create main branch (automatic)
# Create development branch
pscale branch create my-new-db development
```

### Database Shell Access

```bash
# Open shell to specific branch
pscale shell my-database main

# Execute SQL directly
pscale shell my-database main --execute "SHOW TABLES"

# Run SQL from file
pscale shell my-database main < schema.sql
```

## Troubleshooting

### Cannot create database

**Error:** "Organization limit reached"

**Solution:** Upgrade plan or delete unused databases

### Shell connection fails

**Error:** "Authentication failed"

**Solution:**
```bash
# Re-authenticate
pscale auth logout && pscale auth login

# Verify branch exists
pscale branch list <database>
```

## Related Skills

- **pscale-branch** - Manage database branches
- **pscale-password** - Create connection passwords for databases

## References

See `references/commands.md` for complete command reference.

### pscale-database/references/commands.md

Create, read, delete, and dump/restore databases

Usage:
  pscale database [command]

Aliases:
  database, db

Available Commands:
  create       Create a database instance
  delete       Delete a database instance
  dump         Backup and dump your database (Vitess databases only)
  list         List databases
  restore-dump Restore your database from a local dump directory (Vitess databases only)
  show         Retrieve information about a database

Flags:
  -h, --help         help for database
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale database [command] --help" for more information about a command.

### pscale-deploy-request/SKILL.md

---
name: pscale-deploy-request
description: Create, review, deploy, and revert schema changes via deploy requests. Use when deploying schema migrations to production, reviewing database changes before deployment, managing deploy request lifecycle, or reverting deployed changes. Essential for safe production schema deployments. Triggers on deploy request, schema deployment, deploy schema, review deployment, revert deployment, production migration.
---

# pscale deploy-request

Create, review, diff, revert, and manage deploy requests for schema changes.

## Common Commands

```bash
# Create deploy request from branch
pscale deploy-request create <database> <branch-name>

# List deploy requests
pscale deploy-request list <database>

# Show deploy request details
pscale deploy-request show <database> <number>

# View deploy request diff
pscale deploy-request diff <database> <number>

# Deploy (apply changes)
pscale deploy-request deploy <database> <number>

# Close without deploying
pscale deploy-request close <database> <number>

# Revert deployed changes
pscale deploy-request revert <database> <number>
```

## Workflows

### Complete Schema Migration (Recommended)

This is the safest way to deploy schema changes to production:

```bash
# 1. Create development branch
pscale branch create my-database feature-schema-v2 --from main

# 2. Make schema changes
pscale shell my-database feature-schema-v2
# ... execute ALTER TABLE, etc.

# 3. Review changes locally
pscale branch diff my-database feature-schema-v2

# 4. Create deploy request
pscale deploy-request create my-database feature-schema-v2

# 5. Review deploy request diff
pscale deploy-request diff my-database 1

# 6. Deploy to production
pscale deploy-request deploy my-database 1

# 7. Verify deployment
pscale deploy-request show my-database 1
```

### Review Before Deploy

```bash
# List pending deploy requests
pscale deploy-request list <database> --state open

# Show details
pscale deploy-request show <database> <number>

# View schema diff
pscale deploy-request diff <database> <number>

# Deploy if approved
pscale deploy-request deploy <database> <number>
```

### Revert Deployment

If a deployed schema change causes issues:

```bash
# View deployment status
pscale deploy-request show <database> <number>

# Revert the deployment
pscale deploy-request revert <database> <number>

# Verify revert
pscale deploy-request show <database> <number>
```

## Decision Trees

### Should I deploy or close?

```
Deploy request ready?
├─ Schema changes tested → Deploy
├─ Changes need revision → Close and create new DR from updated branch
├─ Changes no longer needed → Close
└─ Breaking changes detected → Close, fix in branch, create new DR
```

### Should I revert?

```
After deployment issues?
├─ Production errors caused by schema → Revert immediately
├─ Data integrity issues → Revert, then investigate
├─ Performance degradation → Revert if severe
└─ Minor issues / non-urgent → Leave deployed, fix forward
```

## Troubleshooting

### Deploy request creation fails

**Error:** "No schema changes detected"

**Cause:** Branch schema matches production

**Solution:**
```bash
# Verify schema diff exists
pscale branch diff <database> <branch-name>

# If no diff, make schema changes first
pscale shell <database> <branch-name>
```

### "Cannot deploy: conflicts detected"

**Cause:** Production schema changed since branch creation

**Solution:**
```bash
# Close conflicting deploy request
pscale deploy-request close <database> <number>

# Refresh branch schema
pscale branch refresh-schema <database> <branch-name>

# Create new deploy request
pscale deploy-request create <database> <branch-name>
```

### Deploy fails midway

**Error:** Deployment started but failed

**Solution:**
```bash
# Check deploy request status
pscale deploy-request show <database> <number>

# If partially deployed, may need to revert
pscale deploy-request revert <database> <number>

# Contact PlanetScale support for stuck deployments
```

### Cannot close deploy request

**Error:** "Deploy request is deployed"

**Cause:** Already deployed requests cannot be closed

**Solution:**
```bash
# Deployed requests can only be reverted
pscale deploy-request revert <database> <number>
```

## Deploy Request States

| State | Description | Actions Available |
|-------|-------------|-------------------|
| `open` | Pending deployment | deploy, close, diff, review |
| `in_progress` | Currently deploying | (wait for completion) |
| `complete` | Successfully deployed | revert, show |
| `closed` | Closed without deploying | (none - read-only) |
| `reverted` | Deployed then reverted | (none - read-only) |

## Related Skills

- **pscale-branch** - Create branches for deploy requests
- **drizzle-kit** - Generate migration SQL for schema changes
- **gitlab-cli-skills** - GitLab MR integration (link deploy request to MR)

## Best Practices

1. **Always review diff** before deploying (`pscale deploy-request diff`)
2. **Test schema in branch** before creating deploy request
3. **Use descriptive names** for branches (matches MR/issue number)
4. **Deploy during maintenance windows** for breaking changes
5. **Have rollback plan** - know how to revert
6. **Monitor after deployment** - watch for errors
7. **Clean up old deploy requests** - close stale ones

## Automation

See `scripts/deploy-schema-change.sh` for complete automation:

```bash
# Automated deploy workflow
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch feature-schema-v2 \
  --auto-approve
```

## Integration with Drizzle

Common pattern for Drizzle ORM users:

```bash
# 1. Edit your schema.sql file
# 2. Create PlanetScale branch
pscale branch create my-database <branch-name>

# 3. Apply schema changes
pscale shell my-database <branch-name> < schema.sql

# 4. Create deploy request
pscale deploy-request create my-database <branch-name>

# 5. Deploy
pscale deploy-request deploy my-database <number>

# 6. Pull schema back to Drizzle
pnpm drizzle-kit introspect

# 7. Review and apply generated schema
```

## References

See `references/commands.md` for complete `pscale deploy-request` command reference.

### pscale-deploy-request/references/commands.md

Create, review, diff, revert, and manage deploy requests.

This command is only supported for Vitess databases.

Usage:
  pscale deploy-request [command]

Aliases:
  deploy-request, dr

Available Commands:
  apply       Apply changes to a gated deploy request
  cancel      Cancel a deploy request
  close       Close a deploy request
  create      Create a deploy request from a branch
  deploy      Deploy a specific deploy request
  diff        Show the diff of a deploy request
  edit        Edit a deploy request
  list        List all deploy requests for a database
  revert      Revert a deployed deploy request
  review      Review a deploy request (approve, comment, etc...)
  show        Show a specific deploy request
  skip-revert Skip and close a pending deploy request revert

Flags:
  -h, --help         help for deploy-request
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale deploy-request [command] --help" for more information about a command.

### pscale-org/SKILL.md

---
name: pscale-org
description: List, show, and switch PlanetScale organizations. Use when managing multiple organizations, switching between accounts, viewing organization details, or troubleshooting organization access. Triggers on org, organization, switch org, list orgs.
---

# pscale org

List, show, and switch organizations.

## Common Commands

```bash
# List all organizations
pscale org list

# Show current organization
pscale org show

# Switch organization
pscale org switch <org-name>
```

## Workflows

### Switch Between Organizations

```bash
# View current org
pscale org show

# List available orgs
pscale org list

# Switch to different org
pscale org switch my-other-org

# Verify switch
pscale database list --org my-other-org
```

## Troubleshooting

### Cannot see expected databases

**Solution:** Check current organization

```bash
pscale org show
pscale org switch <correct-org>
```

## Related Skills

- **pscale-auth** - Authentication and account management
- **pscale-database** - Organization-scoped database operations

## References

See `references/commands.md` for complete command reference.

### pscale-org/references/commands.md

List, show, and switch organizations

Usage:
  pscale org [command]

Available Commands:
  list        List the currently active organizations
  show        Display the currently active organization
  switch      Switch the currently active organization

Flags:
  -h, --help   help for org

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale org [command] --help" for more information about a command.

### pscale-password/SKILL.md

---
name: pscale-password
description: Create, list, and delete branch connection passwords. Use when creating connection strings for applications, managing database credentials, generating passwords for local development, or rotating credentials. Triggers on password, connection string, database credentials, create password.
---

# pscale password

Create, list, and delete branch passwords for database connections.

## Common Commands

```bash
# Create password
pscale password create <database> <branch> <password-name>

# List passwords
pscale password list <database> <branch>

# Delete password
pscale password delete <database> <branch> <password-id>
```

## Workflows

### Application Connection

```bash
# Create password for production app
pscale password create my-database main production-app

# Returns connection string:
# mysql://username:password@host/database

# Use in application environment variables
export DATABASE_URL="mysql://..."
```

### Local Development

```bash
# Create temporary password for local dev
pscale password create my-db main local-dev

# Delete when done
pscale password delete my-db main <password-id>
```

## Troubleshooting

### Password not working

**Solution:** Delete and recreate password (may have expired)

```bash
pscale password list <database> <branch>
pscale password delete <database> <branch> <old-id>
pscale password create <database> <branch> new-name
```

## Related Skills

- **pscale-service-token** - For CI/CD authentication (preferred over passwords)
- **pscale-database** - Database management

## References

See `references/commands.md` for complete command reference.

### pscale-password/references/commands.md

Create, list, and delete branch passwords.

This command is only supported for Vitess databases.

Usage:
  pscale password [command]

Available Commands:
  create      Create password to access a branch's data
  delete      Delete a branch password
  list        List all passwords of a database
  renew       Renew a branch password

Flags:
  -h, --help         help for password
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale password [command] --help" for more information about a command.

### pscale-service-token/SKILL.md

---
name: pscale-service-token
description: Create, list, and manage service tokens for CI/CD authentication. Use when setting up automated deployments, configuring CI/CD pipelines (GitHub Actions, GitLab CI, CircleCI, etc.), creating non-interactive authentication, or rotating CI/CD credentials. Preferred over passwords for production automation. Triggers on service token, CI/CD auth, automation token, pipeline authentication.
---

# pscale service-token

Create, list, and manage service tokens for CI/CD and automation.

## Common Commands

```bash
# Create service token
pscale service-token create --org <org>

# List service tokens
pscale service-token list --org <org>

# Delete service token
pscale service-token delete <token-id> --org <org>
```

## Workflows

### CI/CD Setup (GitHub Actions)

```bash
# 1. Create service token
pscale service-token create --org my-org

# Returns:
#   TOKEN_ID: xxxxx
#   TOKEN: yyyyy

# 2. Add to GitHub Secrets
#   PLANETSCALE_SERVICE_TOKEN_ID = xxxxx
#   PLANETSCALE_SERVICE_TOKEN = yyyyy

# 3. Use in workflow
# .github/workflows/deploy.yml
# env:
#   PLANETSCALE_SERVICE_TOKEN_ID: ${{ secrets.PLANETSCALE_SERVICE_TOKEN_ID }}
#   PLANETSCALE_SERVICE_TOKEN: ${{ secrets.PLANETSCALE_SERVICE_TOKEN }}
# run: |
#   pscale deploy-request deploy my-db my-branch
```

### CI/CD Pipeline Integration

```bash
# 1. Create service token
pscale service-token create --org my-org

# 2. Add to your CI/CD secrets/variables
#   PLANETSCALE_SERVICE_TOKEN_ID
#   PLANETSCALE_SERVICE_TOKEN

# 3. Use in your pipeline config (.github/workflows, .gitlab-ci.yml, etc.)
# deploy:
#   script:
#     - pscale deploy-request create $DATABASE $BRANCH_NAME
```

### Token Rotation

```bash
# 1. List existing tokens
pscale service-token list --org my-org

# 2. Create new token
pscale service-token create --org my-org

# 3. Update CI/CD secrets

# 4. Delete old token
pscale service-token delete <old-token-id> --org my-org
```

## Troubleshooting

### Token authentication fails

**Error:** `401 Unauthorized`

**Solutions:**
- Verify both TOKEN_ID and TOKEN are set correctly
- Check token hasn't been deleted: `pscale service-token list`
- Ensure token has required permissions
- Try creating new token (old may be expired)

### Token not showing in list

**Cause:** Tokens are organization-scoped

**Solution:**
```bash
# Ensure correct org
pscale org show

# List tokens for specific org
pscale service-token list --org <correct-org>
```

## Security Best Practices

1. **Rotate tokens regularly** (every 90 days recommended)
2. **Use separate tokens** for different CI/CD systems
3. **Delete unused tokens** immediately
4. **Never commit tokens** to version control
5. **Use secrets management** (GitHub Secrets, environment variables, vault systems)
6. **Limit token scope** if possible (coming in future PlanetScale updates)

## Related Skills

- **pscale-auth** - Interactive authentication (development)
- **pscale-deploy-request** - Automated deployments via tokens
- **gitlab-cli-skills** - GitLab CI integration
- **github** - GitHub Actions integration

## References

See `references/commands.md` for complete command reference.

### pscale-service-token/references/commands.md

Create, list, and manage access for service tokens

Usage:
  pscale service-token [command]

Available Commands:
  add-access    add access to a service token in the organization
  create        create a service token for the organization
  delete        delete an entire service token in an organization
  delete-access delete access granted to a service token in the organization
  list          list service tokens for the organization
  show-access   fetch a service token and its accesses

Flags:
  -h, --help         help for service-token
      --org string   The organization for the current user

Global Flags:
      --api-token string          The API token to use for authenticating against the PlanetScale API.
      --api-url string            The base URL for the PlanetScale API. (default "https://api.planetscale.com/")
      --config string             Config file (default is $HOME/.config/planetscale/pscale.yml)
      --debug                     Enable debug mode
  -f, --format string             Show output in a specific format. Possible values: [human, json, csv] (default "human")
      --no-color                  Disable color output
      --service-token string      Service Token for authenticating.
      --service-token-id string   The Service Token ID for authenticating.

Use "pscale service-token [command] --help" for more information about a command.

### scripts/README.md

# PlanetScale CLI Skills - Automation Scripts

Token-efficient scripts for common PlanetScale operations. Execute without loading into context.

## Available Scripts

### 🌿 create-branch-for-mr.sh

Create PlanetScale branch matching your MR or PR branch name.

**Usage:**
```bash
./scripts/create-branch-for-mr.sh --database <db> --branch <name> [--from <source>] [--org <org>]
```

**Examples:**
```bash
# Create branch for MR/PR
./scripts/create-branch-for-mr.sh \
  --database my-database \
  --branch feature-user-settings

# Create from specific source branch
./scripts/create-branch-for-mr.sh \
  --database my-db \
  --branch feature-x \
  --from development

# With organization
./scripts/create-branch-for-mr.sh \
  --database my-db \
  --branch feature-x \
  --org my-org
```

**What it does:**
- Creates new database branch
- Sources from main (or specified branch)
- Provides next steps (shell, diff, deploy request)

---

### 🚀 deploy-schema-change.sh

Create deploy request and optionally deploy schema changes.

**Usage:**
```bash
./scripts/deploy-schema-change.sh --database <db> --branch <name> [--deploy] [--org <org>]
```

**Examples:**
```bash
# Create deploy request only (manual deploy later)
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch feature-schema-v2

# Create and auto-deploy
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch feature-schema-v2 \
  --deploy

# With organization
./scripts/deploy-schema-change.sh \
  --database my-db \
  --branch feature-x \
  --org my-org \
  --deploy
```

**What it does:**
1. Creates deploy request from branch
2. Shows deploy request diff
3. Optionally deploys (if `--deploy` flag)
4. Shows final deploy request status

**Token efficiency:** ~95% savings (7-step manual process → 1 command)

---

### 🔄 sync-branch-with-main.sh

Refresh development branch schema with main branch.

**Usage:**
```bash
./scripts/sync-branch-with-main.sh --database <db> --branch <name> [--org <org>]
```

**Examples:**
```bash
# Sync branch with main
./scripts/sync-branch-with-main.sh \
  --database my-database \
  --branch feature-branch

# With organization
./scripts/sync-branch-with-main.sh \
  --database my-db \
  --branch dev-branch \
  --org my-org
```

**What it does:**
- Refreshes branch schema to match main
- Useful when main has been updated
- Prevents deployment conflicts

---

## Benefits

### Token Efficiency
Scripts execute without loading into context - only output consumes tokens. **~90-95% token savings** for repetitive operations.

### Deterministic Operations
No code regeneration needed for common tasks. Same input = same output.

### Quick Workflows
Complete multi-step workflows in single commands.

## Prerequisites

### All Scripts
- `pscale` CLI installed and in PATH
- Authenticated (`pscale auth login` or service tokens)

### For Service Token Auth
```bash
export PLANETSCALE_SERVICE_TOKEN_ID=<token-id>
export PLANETSCALE_SERVICE_TOKEN=<token>
```

## Integration with Skills

Scripts are referenced from relevant skills:

- **pscale-branch** skill → `create-branch-for-mr.sh`, `sync-branch-with-main.sh`
- **pscale-deploy-request** skill → `deploy-schema-change.sh`

## Error Handling

All scripts:
- Use `set -e` (exit on error)
- Return non-zero exit codes on failure
- Provide actionable error messages
- Include help via `--help` flag

## Complete Workflow Examples

### Schema Migration for MR/PR

```bash
# 1. Create PlanetScale branch matching MR branch
./scripts/create-branch-for-mr.sh \
  --database my-database \
  --branch feature-user-settings

# 2. Make schema changes
pscale shell my-database feature-user-settings
# ... run ALTER TABLE, etc.

# 3. Deploy schema change
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch feature-user-settings \
  --deploy

# 4. Pull schema back to Drizzle (if using Drizzle ORM)
pnpm drizzle-kit introspect
```

### Sync Stale Branch Before Deploy

```bash
# If main has been updated since branch creation
./scripts/sync-branch-with-main.sh \
  --database my-database \
  --branch old-feature-branch

# Verify diff shows only your changes
pscale branch diff my-database old-feature-branch

# Then deploy
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch old-feature-branch \
  --deploy
```

### CI/CD Integration

```bash
# In your CI/CD pipeline config (.github/workflows, .gitlab-ci.yml, etc.)

deploy-schema:
  script:
    # Create branch from CI branch name
    - ./scripts/create-branch-for-mr.sh \
        --database $DATABASE \
        --branch $CI_COMMIT_REF_NAME \
        --org $ORG
    
    # Apply schema changes (from migrations file, ORM, etc.)
    - pscale shell $DATABASE $CI_COMMIT_REF_NAME < migrations.sql
    
    # Deploy automatically
    - ./scripts/deploy-schema-change.sh \
        --database $DATABASE \
        --branch $CI_COMMIT_REF_NAME \
        --deploy \
        --org $ORG
```

## Common Patterns

### Drizzle ORM Schema Migration Pattern

Generic workflow for Drizzle users:

```bash
# 1. Edit your schema.sql file
vim schema.sql

# 2. Create PlanetScale branch
./scripts/create-branch-for-mr.sh \
  --database my-database \
  --branch $(git branch --show-current)

# 3. Apply schema changes
pscale shell my-database $(git branch --show-current) < schema.sql

# 4. Deploy
./scripts/deploy-schema-change.sh \
  --database my-database \
  --branch $(git branch --show-current) \
  --deploy

# 5. Pull schema back to Drizzle
pnpm drizzle-kit introspect
```

## Contributing

When adding new scripts:
1. Include `--help` flag with examples
2. Use `set -e` for bash scripts (exit on error)
3. Provide clear error messages
4. Document in this README
5. Reference from relevant SKILL.md files
6. Make scripts executable (`chmod +x`)

## Script Dependencies

| Script | Requires | Optional |
|--------|----------|----------|
| create-branch-for-mr.sh | pscale, auth | org flag |
| deploy-schema-change.sh | pscale, auth | org flag |
| sync-branch-with-main.sh | pscale, auth | org flag |

All scripts work with both interactive auth (`pscale auth login`) and service token auth (env vars).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vince-winkintel",
  "slug": "planetscale-cli-skills",
  "displayName": "Planetscale Cli Skills",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770963125295,
    "commit": "https://github.com/openclaw/skills/commit/0b8434059e9da4d018d4ecd25ebfa8b4db864fcc"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770904075299,
      "commit": "https://github.com/openclaw/skills/commit/2567457501e477d23130e024704ec8a4fb8e655b"
    }
  ]
}
```

### scripts/create-branch-for-mr.sh

```shell
#!/bin/bash
set -e

# create-branch-for-mr.sh
# Create PlanetScale branch matching your MR/PR branch name

show_help() {
  cat << EOF
Usage: $(basename "$0") [OPTIONS]

Create PlanetScale database branch matching MR/PR branch name.

OPTIONS:
  --database <name>       Database name (required)
  --branch <name>         Branch name (required)
  --from <source>         Source branch (default: main)
  --org <name>            Organization name (optional)
  -h, --help              Show this help message

EXAMPLES:
  # Create branch for MR/PR
  $(basename "$0") --database my-database \\
    --branch feature-user-settings

  # Create branch from specific source
  $(basename "$0") --database my-db --branch feature-x --from development

  # With organization
  $(basename "$0") --database my-db --branch feature-x --org my-org

EXIT CODES:
  0   Success
  1   Error (missing args, pscale command failed)
EOF
}

# Parse arguments
DATABASE=""
BRANCH=""
FROM="main"
ORG=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --database)
      DATABASE="$2"
      shift 2
      ;;
    --branch)
      BRANCH="$2"
      shift 2
      ;;
    --from)
      FROM="$2"
      shift 2
      ;;
    --org)
      ORG="$2"
      shift 2
      ;;
    -h|--help)
      show_help
      exit 0
      ;;
    *)
      echo "❌ Unknown option: $1"
      echo "Run with --help for usage"
      exit 1
      ;;
  esac
done

# Validate required arguments
if [[ -z "$DATABASE" ]] || [[ -z "$BRANCH" ]]; then
  echo "❌ Error: --database and --branch are required"
  echo "Run with --help for usage"
  exit 1
fi

# Build pscale command
CMD="pscale branch create \"$DATABASE\" \"$BRANCH\" --from \"$FROM\""
[[ -n "$ORG" ]] && CMD="$CMD --org \"$ORG\""

echo "📦 Creating PlanetScale branch..."
echo "  Database: $DATABASE"
echo "  Branch: $BRANCH"
echo "  From: $FROM"
[[ -n "$ORG" ]] && echo "  Org: $ORG"
echo ""

# Execute
eval $CMD

echo ""
echo "✅ Branch created successfully!"
echo ""
echo "Next steps:"
echo "  1. Make schema changes:"
echo "     pscale shell $DATABASE $BRANCH"
echo ""
echo "  2. View diff:"
echo "     pscale branch diff $DATABASE $BRANCH"
echo ""
echo "  3. Create deploy request:"
echo "     pscale deploy-request create $DATABASE $BRANCH"
```

### scripts/deploy-schema-change.sh

```shell
#!/bin/bash
set -e

# deploy-schema-change.sh
# Complete schema migration workflow: create deploy request and optionally deploy

show_help() {
  cat << EOF
Usage: $(basename "$0") [OPTIONS]

Create and optionally deploy a schema change via deploy request.

OPTIONS:
  --database <name>       Database name (required)
  --branch <name>         Branch name (required)
  --deploy                Auto-deploy after creating deploy request
  --org <name>            Organization name (optional)
  -h, --help              Show this help message

EXAMPLES:
  # Create deploy request only (manual deploy)
  $(basename "$0") --database my-database --branch feature-schema-v2

  # Create and auto-deploy
  $(basename "$0") --database my-database --branch feature-schema-v2 --deploy

  # With organization
  $(basename "$0") --database my-db --branch feature-x --org my-org --deploy

WORKFLOW:
  1. Creates deploy request from branch
  2. Shows deploy request diff
  3. If --deploy flag, deploys immediately
  4. Shows final status

EXIT CODES:
  0   Success
  1   Error (missing args, pscale command failed)
EOF
}

# Parse arguments
DATABASE=""
BRANCH=""
AUTO_DEPLOY=false
ORG=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --database)
      DATABASE="$2"
      shift 2
      ;;
    --branch)
      BRANCH="$2"
      shift 2
      ;;
    --deploy)
      AUTO_DEPLOY=true
      shift
      ;;
    --org)
      ORG="$2"
      shift 2
      ;;
    -h|--help)
      show_help
      exit 0
      ;;
    *)
      echo "❌ Unknown option: $1"
      echo "Run with --help for usage"
      exit 1
      ;;
  esac
done

# Validate required arguments
if [[ -z "$DATABASE" ]] || [[ -z "$BRANCH" ]]; then
  echo "❌ Error: --database and --branch are required"
  echo "Run with --help for usage"
  exit 1
fi

# Build org flag
ORG_FLAG=""
[[ -n "$ORG" ]] && ORG_FLAG="--org $ORG"

echo "🚀 Starting schema migration workflow..."
echo "  Database: $DATABASE"
echo "  Branch: $BRANCH"
[[ -n "$ORG" ]] && echo "  Org: $ORG"
echo ""

# Step 1: Create deploy request
echo "📝 Creating deploy request..."
DR_OUTPUT=$(pscale deploy-request create "$DATABASE" "$BRANCH" $ORG_FLAG --format json)
DR_NUMBER=$(echo "$DR_OUTPUT" | grep -oP '"number":\s*\K\d+' | head -1)

if [[ -z "$DR_NUMBER" ]]; then
  echo "❌ Failed to create deploy request"
  exit 1
fi

echo "✅ Deploy request #$DR_NUMBER created"
echo ""

# Step 2: Show diff
echo "📊 Deploy request diff:"
pscale deploy-request diff "$DATABASE" "$DR_NUMBER" $ORG_FLAG || true
echo ""

# Step 3: Deploy if requested
if [[ "$AUTO_DEPLOY" == true ]]; then
  echo "🚀 Deploying..."
  pscale deploy-request deploy "$DATABASE" "$DR_NUMBER" $ORG_FLAG
  echo "✅ Deployment complete!"
else
  echo "⏸️  Deploy request created but not deployed (use --deploy to auto-deploy)"
  echo ""
  echo "To deploy manually:"
  echo "  pscale deploy-request deploy $DATABASE $DR_NUMBER $ORG_FLAG"
fi

echo ""

# Step 4: Show final status
echo "📋 Deploy request status:"
pscale deploy-request show "$DATABASE" "$DR_NUMBER" $ORG_FLAG
```

### scripts/sync-branch-with-main.sh

```shell
#!/bin/bash
set -e

# sync-branch-with-main.sh
# Sync a development branch with main (refresh schema)

show_help() {
  cat << EOF
Usage: $(basename "$0") [OPTIONS]

Sync development branch schema with main branch.

OPTIONS:
  --database <name>       Database name (required)
  --branch <name>         Branch name to sync (required)
  --org <name>            Organization name (optional)
  -h, --help              Show this help message

EXAMPLES:
  # Sync branch with main
  $(basename "$0") --database my-database --branch feature-branch

  # With organization
  $(basename "$0") --database my-db --branch dev-branch --org my-org

WHAT IT DOES:
  Refreshes the branch schema to match the current production (main) schema.
  Useful when main has been updated and your branch needs to catch up.

EXIT CODES:
  0   Success
  1   Error (missing args, pscale command failed)
EOF
}

# Parse arguments
DATABASE=""
BRANCH=""
ORG=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --database)
      DATABASE="$2"
      shift 2
      ;;
    --branch)
      BRANCH="$2"
      shift 2
      ;;
    --org)
      ORG="$2"
      shift 2
      ;;
    -h|--help)
      show_help
      exit 0
      ;;
    *)
      echo "❌ Unknown option: $1"
      echo "Run with --help for usage"
      exit 1
      ;;
  esac
done

# Validate required arguments
if [[ -z "$DATABASE" ]] || [[ -z "$BRANCH" ]]; then
  echo "❌ Error: --database and --branch are required"
  echo "Run with --help for usage"
  exit 1
fi

# Build org flag
ORG_FLAG=""
[[ -n "$ORG" ]] && ORG_FLAG="--org $ORG"

echo "🔄 Syncing branch with main..."
echo "  Database: $DATABASE"
echo "  Branch: $BRANCH"
[[ -n "$ORG" ]] && echo "  Org: $ORG"
echo ""

# Refresh schema
pscale branch refresh-schema "$DATABASE" "$BRANCH" $ORG_FLAG

echo ""
echo "✅ Branch schema refreshed!"
echo ""
echo "Next steps:"
echo "  1. Verify schema:"
echo "     pscale branch schema $DATABASE $BRANCH"
echo ""
echo "  2. Check diff (should show your changes only):"
echo "     pscale branch diff $DATABASE $BRANCH"
```

