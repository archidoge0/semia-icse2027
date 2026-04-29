---
name: devtools-secrets
description: >
  Knowledge and guardrails for the mise + fnox + infisical secrets toolchain.
  Use when the user asks to "configure secrets", "set up fnox", "infisical",
  "mise env", "secrets management", "environment variables for secrets",
  or mentions secret injection, secret providers, or env var hygiene.
---

# DevTools Secrets

Knowledge and guardrails for the **mise + fnox + infisical** secrets toolchain.

## Toolchain Validation

**IMPORTANT: Check tool availability before proceeding with any guidance.**

- mise: !`command -v mise >/dev/null 2>&1 && echo "INSTALLED ($(mise --version 2>/dev/null | head -1))" || echo "MISSING — install with: curl https://mise.run | sh"`
- fnox: !`command -v fnox >/dev/null 2>&1 && echo "INSTALLED ($(fnox --version 2>/dev/null | head -1))" || echo "MISSING — install with: mise use -g fnox"`
- infisical: !`command -v infisical >/dev/null 2>&1 && echo "INSTALLED ($(infisical --version 2>/dev/null | head -1))" || echo "MISSING — install with: mise use -g infisical"`

If any tool above shows **MISSING**, stop and help the user install it before
proceeding. Do not provide configuration guidance for tools that aren't
installed.

## Project Config State

- fnox.toml: !`test -f fnox.toml && echo "YES" || echo "NO (run: fnox init)"`
- .infisical.json: !`test -f .infisical.json && cat .infisical.json || echo "NO (run: infisical init)"`
- mise.toml env section: !`grep -A5 '^\[env\]' mise.toml 2>/dev/null || echo "No env section"`

## System/Global Config

- mise global config: !`test -f ~/.config/mise/config.toml && head -10 ~/.config/mise/config.toml || echo "No global mise config"`
- fnox global config: !`test -f ~/.config/fnox/config.toml && head -10 ~/.config/fnox/config.toml || echo "No global fnox config"`
- infisical logged in: !`infisical user get 2>/dev/null | head -3 || echo "Not logged in or not installed"`

## Tool Roles

| Tool | Role |
|------|------|
| **mise** | Task runner + env manager. Orchestrates dev tooling, runs tasks, manages env vars through plugins. |
| **fnox** | Unified secret interface. Abstracts over multiple secret backends (infisical, age, env files) with a single CLI. |
| **infisical** | Remote secrets backend. Stores, syncs, and injects secrets from a central server. |

These tools complement each other: infisical stores secrets remotely, fnox
provides a unified local interface to them, and mise orchestrates tasks that
consume secrets via fnox.

## Integration Chain

The typical flow:

1. **fnox.toml** defines infisical as a provider with project/environment config
2. **`fnox exec --`** resolves secrets from the provider and injects them as env vars
3. **mise tasks** can wrap `fnox exec` to run commands with secrets injected
4. Alternatively, **mise env plugins** can call fnox directly for auto-injection on `cd`

## Secrets Enforcement

This project enforces secrets hygiene via **always-on hooks** in
`.claude/settings.json` (not scoped to this skill):

- **`block-hardcoded-secrets.py`** — Blocks Edit/Write operations containing
  hardcoded API keys, tokens, passwords, or known secret prefixes (sk-, ghp_,
  AKIA, xox[bpras]-)
- **`block-bare-secret-exports.py`** — Blocks Bash commands that `export`
  secret-like env vars without wrapping in `fnox exec` or `infisical run`

These hooks are always active regardless of whether this skill is loaded.

## Configuration Patterns

Detailed configuration for each tool is in the reference files:

- @references/mise-integration.md — mise env plugins, tasks, fnox integration
- @references/fnox-configuration.md — fnox.toml structure, providers, profiles
- @references/infisical-patterns.md — infisical CLI, scanning, CI/CD

## Gotchas

- **Order matters**: fnox.toml must exist before `fnox exec` works. Run
  `fnox init` if missing.
- **Profile mismatches**: fnox profiles (dev/staging/prod) must match infisical
  environment slugs. A mismatch silently returns empty secrets.
- **`.infisical.json` is safe to commit** — it contains project IDs and
  workspace config, not secrets.
- **`fnox.toml` may contain sensitive paths** — review before committing if
  using age-encrypted file provider.
- **mise env plugins run on `cd`** — if a plugin calls fnox and fnox is
  misconfigured, you get errors on every directory change.
- **infisical auth expires** — `infisical login` tokens have a TTL. CI/CD
  should use `INFISICAL_TOKEN` (service token) instead.
- **Token path scope is explicit** — a service token scoped to `/` cannot
  access secrets in child paths like `/git_actions`. Each path requires its
  own token or use `--recursive` with the CLI directly.

## [Additional Markdown]

### references/fnox-configuration.md

# fnox Configuration Reference

## fnox.toml Structure

```toml
default_provider = "age"
if_missing = "error"  # error | warn | ignore

import = ["shared/fnox.toml"]  # merge in other config files

[providers.age]
type = "age"
recipients = [
  "age1ql3z7hjy54pw3hyww5ayyfg7zqgvc7w3j2elw8zmrj2kg5sfn9aqmcac8p",
  "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGQs..."
]

[providers.infisical]
type = "infisical"
project_id = "abc123"
environment = "dev"
path = "/"

[secrets]
# Encrypted in git via age
INFISICAL_TOKEN = { provider = "age", value = "encrypted-token..." }
# Retrieved from infisical at runtime
DATABASE_URL = { provider = "infisical", value = "DATABASE_URL" }
# With metadata
API_KEY = { provider = "infisical", description = "Third-party API key", if_missing = "warn" }
# Plain default (non-sensitive)
LOG_LEVEL = { provider = "plain", default = "info" }
```

## Providers

### Encryption (secrets stored encrypted in fnox.toml, safe to commit)

| Provider | Type | Notes |
|----------|------|-------|
| **age** | `age` | Modern encryption, works with SSH keys. Key via `FNOX_AGE_KEY` or `FNOX_AGE_KEY_FILE` |
| **AWS KMS** | `aws-kms` | Cloud KMS encryption |
| **Azure KMS** | `azure-kms` | Cloud KMS encryption |
| **GCP KMS** | `gcp-kms` | Cloud KMS encryption |

### Cloud Secret Storage (fnox.toml has references only)

| Provider | Type | Notes |
|----------|------|-------|
| **AWS Parameter Store** | `aws-ps` | SSM parameters |
| **AWS Secrets Manager** | `aws-sm` | Full secret management |
| **Azure Key Vault** | `azure-sm` | Azure secrets |
| **GCP Secret Manager** | `gcp-sm` | GCP secrets |
| **HashiCorp Vault** | `vault` | Self-hosted or HCP |

### Password Managers & Secret Services

| Provider | Type | Notes |
|----------|------|-------|
| **1Password** | `1password` | Via `op` CLI. Auth: `OP_SERVICE_ACCOUNT_TOKEN` |
| **Bitwarden** | `bitwarden` | Via `bw` or `rbw` CLI. Auth: `BW_SESSION` |
| **Infisical** | `infisical` | Via `infisical` CLI. Auth: Universal Auth (client ID + secret) or `INFISICAL_TOKEN` |
| **Passwordstate** | `passwordstate` | HTTP API. Requires `base_url`, `api_key`, `password_list_id` |

### Local Storage

| Provider | Type | Notes |
|----------|------|-------|
| **OS Keychain** | `keychain` | macOS Keychain, Windows Credential Manager, Linux Secret Service. Config: `service` (namespace), optional `prefix`. Does not work in headless CI. |
| **KeePass** | `keepass` | Local `.kdbx` database files |
| **password-store** | `password-store` | GPG-encrypted `~/.password-store/` via `pass` CLI |
| **plain** | `plain` | Non-sensitive default values |

## Provider Configuration Examples

### age

```toml
[providers.age]
type = "age"
recipients = ["age1ql3z7hjy54pw3hyww5ayyfg7zqgvc7w3j2elw8zmrj2kg5sfn9aqmcac8p"]
```

```bash
# Generate a dedicated age key
age-keygen -o ~/.config/fnox/age.txt

# Set decryption key
export FNOX_AGE_KEY=$(grep "AGE-SECRET-KEY" ~/.config/fnox/age.txt)

# Encrypt a secret
fnox set DATABASE_URL "postgresql://prod.example.com/db" --provider age
```

Age has first-class SSH key support — use existing keys instead of generating
new ones:

```toml
[providers.age]
type = "age"
recipients = [
  "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGQs...",  # existing SSH pubkey
  "age1ql3z7hjy54pw3hyww5ayyfg7zqgvc7w3j2elw8zmrj2kg5sfn9aqmcac8p",  # age native key
]
```

```bash
# Decrypt using SSH key (age auto-detects ~/.ssh/id_ed25519)
export FNOX_AGE_KEY_FILE=~/.ssh/id_ed25519

# Multiple recipients = any matching key can decrypt
fnox set SECRET "value" --provider age
```

### OS Keychain

```toml
[providers.keychain]
type = "keychain"
service = "fnox"  # namespace to isolate fnox secrets
```

```bash
# Store a secret in OS keychain
fnox set DATABASE_URL "postgresql://localhost/mydb" --provider keychain

# Linux requires libsecret
sudo apt-get install libsecret-1-0 libsecret-1-dev
```

OS-managed encryption with zero external dependencies. Good for local dev
bootstrap (e.g., storing provider tokens), but not usable in headless CI.

### Infisical

```toml
[providers.infisical]
type = "infisical"
project_id = "project-uuid"
environment = "dev"        # must match infisical environment slug exactly
path = "/"                 # secret path within the project
```

Auth is handled by `infisical` CLI login or `INFISICAL_TOKEN` env var.

### Plain (defaults)

```toml
[secrets]
# Non-sensitive defaults (no provider needed)
NODE_ENV = { default = "development" }
LOG_LEVEL = { default = "info" }
PORT = { default = "3000" }

# Encrypted secret with a dev fallback
DATABASE_URL = { provider = "age", value = "encrypted...", default = "postgresql://localhost/dev_db" }
```

The `default` field provides a fallback when the provider is unavailable (e.g.,
local dev without credentials). Never use plain/default for passwords, API keys,
or tokens.

## Profiles

Profiles allow per-environment configuration. They inherit top-level secrets
and can override providers and individual secrets.

```toml
[profiles.dev]
[profiles.dev.providers.infisical]
environment = "dev"

[profiles.staging]
[profiles.staging.providers.infisical]
environment = "staging"

[profiles.prod]
[profiles.prod.providers.infisical]
environment = "prod"

# Per-profile secret overrides (inherits all top-level secrets)
[profiles.prod.secrets]
DATABASE_URL = { provider = "aws-sm", value = "prod/database-url" }
```

List available profiles: `fnox profiles`

Select a profile:

```bash
fnox exec --profile staging -- command
# or
export FNOX_PROFILE=staging
fnox exec -- command
```

## Hierarchical Config Loading

Config is merged in order (later overrides earlier):

1. `~/.config/fnox/config.toml` — global defaults
2. `fnox.toml` in parent directories — monorepo root config
3. `fnox.toml` in current directory — project config
4. `fnox.$FNOX_PROFILE.toml` — profile-specific overrides
5. `fnox.local.toml` — local overrides (gitignored)
6. `--config <path>` flag — explicit override

This enables monorepo setups where child configs override parent configs, and
local configs override everything at the same directory level.

## Core Commands

| Command | Purpose |
|---------|---------|
| `fnox init` | Create fnox.toml in current directory |
| `fnox exec -- cmd` | Run command with secrets injected as env vars |
| `fnox exec --profile prod -- cmd` | Run with specific profile |
| `fnox get SECRET_NAME` | Retrieve a single secret value to stdout |
| `fnox set SECRET_NAME value` | Store a secret (encrypts or stores remotely) |
| `fnox set SECRET_NAME --provider age` | Store with a specific provider |
| `fnox list` | List all configured secret names |
| `fnox import -i .env` | Import secrets from .env file |
| `fnox import -i f.json json` | Import from JSON/YAML/TOML |
| `fnox export` | Export secrets as .env format |
| `fnox export --format json` | Export as JSON |

`fnox set` behavior depends on provider capability:

- **Encryption** providers: encrypts value and stores it inline in fnox.toml
- **Remote** providers: stores value externally and saves a reference

## CI/CD — GitHub Actions

### With age encryption

```yaml
- uses: jdx/mise-action@v3
- name: Run tests with secrets
  env:
    FNOX_AGE_KEY: ${{ secrets.FNOX_AGE_KEY }}
  run: fnox exec -- npm test
```

Generate a dedicated CI key: `age-keygen`, add public key to fnox.toml
recipients, store secret key as GitHub Secret `FNOX_AGE_KEY`.

### With infisical

```yaml
- uses: jdx/mise-action@v3
- name: Run tests with secrets
  env:
    INFISICAL_TOKEN: ${{ secrets.INFISICAL_TOKEN }}
  run: fnox exec -- npm test
```

Use `if_missing = "warn"` for secrets that may not be available in CI.

## Shell Integration

Alternative to mise env plugin — fnox can inject secrets directly via shell
hooks:

```bash
# Add to ~/.bashrc, ~/.zshrc, or fish config
eval "$(fnox activate bash)"   # bash
eval "$(fnox activate zsh)"    # zsh
fnox activate fish | source    # fish
```

On `cd` into a directory with `fnox.toml`, secrets auto-load (`+3 DATABASE_URL,
API_KEY, JWT_SECRET`). On `cd` out, they unload (`-3`).

| Env Var | Purpose |
|---------|---------|
| `FNOX_SHELL_OUTPUT` | `none` / `normal` (default) / `debug` |
| `FNOX_PROFILE` | Profile to load (dev/staging/prod) |

Force reload without changing dirs: `cd .`

> **Note**: If using mise env plugin (`_.fnox-env`), shell integration is
> redundant — use one or the other.

## Import / Export

Migrate from plaintext `.env` files to encrypted storage:

```bash
# Import .env and encrypt with age
fnox import -i .env --provider age

# Import only matching secrets with a prefix
fnox import -i .env --filter "^DATABASE_" --prefix "PROD_"

# Export for Docker Compose / K8s
fnox export --format json --profile production > secrets.json
```

Supported formats: `.env`, JSON, YAML, TOML. Pipe from stdin supported.

## Best Practices

- Keep `fnox.toml` in version control — encrypted values and references are safe
- Use `fnox.local.toml` for personal overrides (add to `.gitignore`)
- Match fnox profile names to infisical environment slugs exactly
- Use age provider for secrets that must work offline or without a server
- Use `if_missing = "warn"` in CI where not all secrets are needed
- Prefer `fnox exec --` over `fnox get` for injecting multiple secrets at once
- Bootstrap pattern: encrypt `INFISICAL_TOKEN` with age, then use infisical for everything else

### references/infisical-patterns.md

# Infisical Patterns Reference

## Initial Setup

```bash
# Install (if not via mise)
curl -1sLf 'https://dl.infisical.com/get-cli.sh' | bash

# Initialize project (creates .infisical.json)
infisical init

# Login (interactive browser-based)
infisical login

# Login interactively in terminal
infisical login --interactive

# Login non-interactively (CI/scripting)
infisical login --method=universal-auth \
  --client-id=<client-id> \
  --client-secret=<client-secret>
```

## .infisical.json

Created by `infisical init`. **Safe to commit** — contains no secrets.

```json
{
  "workspaceId": "project-uuid",
  "defaultEnvironment": "dev",
  "gitBranchToEnvironmentMapping": null
}
```

## Core CLI Commands

| Command | Purpose |
|---------|---------|
| `infisical init` | Create .infisical.json for current project |
| `infisical login` | Authenticate (token stored in system keyring) |
| `infisical run -- cmd` | Run command with secrets as env vars |
| `infisical run --env=prod -- cmd` | Run with specific environment |
| `infisical run --path=/apps/api -- cmd` | Run with specific secret path |
| `infisical run --recursive -- cmd` | Include secrets from subfolders |
| `infisical run --watch -- cmd` | Watch for changes, restart on update |
| `infisical secrets` | List secrets for current environment |
| `infisical secrets set KEY=VALUE` | Set a secret |
| `infisical secrets get KEY` | Get a specific secret |
| `infisical secrets delete KEY` | Delete a secret |
| `infisical export` | Export secrets to stdout (dotenv format) |
| `infisical export --format=json` | Export as JSON |
| `infisical export --format=yaml` | Export as YAML |
| `infisical export --format=dotenv-export` | Export with `export` prefix |
| `infisical export --output-file=.env` | Export to file |
| `infisical export --template=tmpl.tpl` | Export using custom template |
| `infisical scan` | Scan repo for leaked secrets (140+ types) |
| `infisical scan --verbose` | Scan full git history |
| `infisical scan install --pre-commit-hook` | Install git pre-commit hook |

## Environment Scoping

Secrets are scoped by **environment** and **path**:

```bash
# Environment slugs: dev, staging, test, prod
infisical run --env=staging -- command

# Secret paths for organizing within an environment
infisical run --env=prod --path=/apps/api -- command

# Recursive: fetch secrets from all subpaths
infisical run --env=prod --path=/apps --recursive -- command
```

Default environment is `dev` if `--env` is not specified.

## Authentication Methods

### Interactive (local development)

```bash
# Browser-based (default)
infisical login

# Terminal-based
infisical login --interactive
```

Token is stored in the system keyring. Has a TTL — re-login when expired.

### Machine Identity (CI/CD, automation)

| Method | Use case | Auth mechanism |
|--------|----------|----------------|
| **Universal Auth** | Platform-agnostic CI/CD | Client ID + Client Secret |
| **Token Auth** | Simple token-based | Static token |
| **AWS Auth** | EC2, Lambda, ECS | AWS IAM role |
| **Azure Auth** | Azure VMs, Functions, AKS | Managed identity |
| **GCP Auth** | Compute Engine, Cloud Run, GKE | Service account |
| **Kubernetes Auth** | Pods in K8s | Service account token |
| **OIDC Auth** | GitHub Actions, GitLab CI | JWT from OIDC provider |

### Universal Auth (most common for CI)

```bash
# Get access token
infisical login --method=universal-auth \
  --client-id=<client-id> \
  --client-secret=<client-secret> \
  --plain --silent

# Or use the token directly
export INFISICAL_TOKEN="<access-token>"
infisical run -- command
```

### INFISICAL_TOKEN

Any command accepts `--token` flag or `INFISICAL_TOKEN` env var:

```bash
export INFISICAL_TOKEN="st.xxx.yyy"
infisical run -- deploy.sh
# or
infisical run --token="st.xxx.yyy" -- deploy.sh
```

## Secret Scanning

Built-in scanner (based on gitleaks) detects 140+ secret types:

```bash
# Scan working directory
infisical scan

# Scan full git history
infisical scan --verbose

# Scan specific path
infisical scan --path ./src

# Install as pre-commit hook (runs on every commit)
infisical scan install --pre-commit-hook
```

This repo installs the pre-commit hook via `mise run hooks-install`.

## CI/CD Patterns

### GitHub Actions — Secrets Action (recommended)

```yaml
- uses: Infisical/secrets-action@v1.0.7
  with:
    method: "universal-auth"
    client-id: ${{ secrets.INFISICAL_CLIENT_ID }}
    client-secret: ${{ secrets.INFISICAL_CLIENT_SECRET }}
    env-slug: "prod"
    project-slug: "my-project"
```

### GitHub Actions — OIDC Auth (no stored secrets)

```yaml
permissions:
  id-token: write

steps:
  - uses: Infisical/secrets-action@v1.0.7
    with:
      method: "oidc"
      env-slug: "dev"
      project-slug: "my-project"
      identity-id: "6b579c00-..."
```

### GitHub Actions — CLI with fnox

```yaml
- uses: jdx/mise-action@v3
- name: Run with secrets
  env:
    INFISICAL_TOKEN: ${{ secrets.INFISICAL_TOKEN }}
  run: fnox exec -- npm test
```

### Generic CI — Universal Auth

```bash
# Authenticate and capture token
export INFISICAL_TOKEN=$(infisical login \
  --method=universal-auth \
  --client-id="$INFISICAL_CLIENT_ID" \
  --client-secret="$INFISICAL_CLIENT_SECRET" \
  --plain --silent)

# Use in subsequent commands
infisical run --env=prod -- ./deploy.sh
```

## Infisical as fnox Provider vs Standalone

| Approach | When to use |
|----------|-------------|
| **fnox + infisical** | Multiple secret backends, local dev, unified interface |
| **infisical standalone** | Simple setup, single backend, CI/CD pipelines |

When using fnox, infisical is configured as a provider in `fnox.toml`. The
`infisical` CLI must still be installed and authenticated — fnox calls it
under the hood.

## Best Practices

- Always run `infisical scan` before pushing (or install the pre-commit hook)
- Use machine identity auth in CI/CD, never user credentials
- Use OIDC auth in GitHub Actions when possible (no stored secrets needed)
- Keep `.infisical.json` in version control for team consistency
- Use environment-specific secrets (dev/staging/prod), not a single set
- Use `--path` to organize secrets by service/component within an environment
- Use `--watch` during local development for live secret reloading
- Rotate machine identity credentials periodically
- Prefer `infisical run --` over manual `export` for secret injection

### references/mise-integration.md

# mise Integration Reference

## Environment Variables in mise.toml

Direct assignment in the `[env]` section:

```toml
[env]
NODE_ENV = "production"
# Unset a variable
LEGACY_VAR = false
# Redact a sensitive value from mise output
SECRET = { value = "my_secret", redact = true }
# Require a variable to be defined (fails if missing)
DATABASE_URL = { required = true }
```

## env.\_.file — Loading From Files

Supports `.env`, `.json`, `.yaml`, and `.toml` files. sops-encrypted files
are automatically decrypted (age encryption only).

```toml
[env]
# Single dotenv file
_.file = ".env"

# Multiple files with mixed formats
_.file = [
    ".env.json",
    "/User/bob/.env",
    { path = ".secrets.yaml", redact = true }
]

# Load after tool env vars are set
_.file = { path = ".env", tools = true }
```

## env.\_.source — Sourcing Bash Scripts

Executes a bash script via `source` and captures exported variables:

```toml
[env]
_.source = "./script.sh"

# Multiple sources with redaction
_.source = [
    "./scripts/base.sh",
    { path = ".secrets.sh", redact = true }
]

# Source after tools are set up
_.source = { path = "my/env.sh", tools = true }
```

## env.\_.path — PATH Modifications

```toml
[env]
_.path = "./bin"
_.path = ["./bin", "./node_modules/.bin"]
```

## Redaction

Prevent sensitive values from appearing in `mise env` output or logs:

```toml
[env]
SECRET = { value = "my_secret", redact = true }
_.file = { path = ".env.json", redact = true }

# Glob patterns for bulk redaction
redactions = ["SECRET_*", "*_TOKEN", "PASSWORD"]
```

View redacted values explicitly:

```bash
mise env --redacted
mise env --redacted --values
```

In GitHub Actions with `mise-action`, values marked `redact = true` are
automatically masked via `::add-mask::`.

## sops Integration

mise auto-decrypts sops-encrypted files loaded via `env._.file`. Only `age`
encryption is supported. Key resolution order:

1. `MISE_SOPS_AGE_KEY` (inline key)
2. `MISE_SOPS_AGE_KEY_FILE` (path to key file)
3. `SOPS_AGE_KEY_FILE` (standard sops variable)
4. `SOPS_AGE_KEY` (standard sops variable)
5. `~/.config/mise/age.txt` (default fallback)

```toml
[env]
_.file = { path = ".env.json", redact = true }
# If .env.json is sops-encrypted, mise decrypts it automatically
```

## Environment Plugins (Lua)

Custom env plugins use the `env._.<plugin-name>` syntax. A plugin consists of:

- `metadata.lua` — plugin metadata
- `hooks/mise_env.lua` — returns `{key, value}` tables for env vars
- `hooks/mise_path.lua` — returns string array of PATH directories

Both hooks receive `ctx.options` from the TOML config. This is the mechanism
for integrating external secret managers (Vault, fnox, etc.) as env plugins.

## mise Hooks

Lifecycle hooks (distinct from env plugin hooks):

| Hook | Trigger |
|------|---------|
| `enter` | When entering a directory with mise.toml |
| `leave` | When leaving a directory with mise.toml |
| `cd` | On every directory change |
| `preinstall` | Before installing a tool |
| `postinstall` | After installing a tool |
| `watch_files` | When watched files change |

## mise + fnox Integration

### Option 0: fnox env plugin (recommended — used in this repo)

```toml
[env]
_.fnox-env = { tools = true }
```

| Option | Purpose | Default |
|--------|---------|---------|
| `tools` | Access mise-managed fnox binary (required if fnox installed via mise) | `false` |
| `profile` | fnox profile to load | `default` |
| `fnox_bin` | Custom binary path (negates need for `tools = true`) | `fnox` |

This auto-loads all fnox secrets as env vars on `cd` into the project. For
per-environment overrides:

```toml
[env]
_.fnox-env = { tools = true, profile = "dev" }

[env.production]
_.fnox-env = { tools = true, profile = "production" }
```

Activate via `MISE_ENV=production mise env`.

**Caching**: Enable `MISE_ENV_CACHE=1` for encrypted disk caching. Clear with
`mise cache clear` or `mise exec --fresh-env`. Cache auto-invalidates when
`fnox.toml` changes.

### Option 1: mise task wrapping fnox exec

```toml
[tasks.dev]
description = "Start dev server with secrets"
run = "fnox exec -- python manage.py runserver"

[tasks.migrate]
description = "Run migrations with DB credentials"
run = "fnox exec -- python manage.py migrate"
```

### Option 2: Template expressions calling fnox

```toml
[env]
DATABASE_URL = "{{ exec(command='fnox get DATABASE_URL') }}"
```

### Option 3: Hook-based injection on directory entry

```toml
[hooks.enter]
run = "fnox exec -- env > .env.local"
```

## Existing mise Tasks in This Repo

```toml
[tasks.hooks-install]
# Installs pre-commit and infisical scan hooks

[tasks.infisical-scan]
# Runs infisical secret scanning on the repo
```

Use `mise run hooks-install` to set up the pre-commit hook, and
`mise run infisical-scan` to check for leaked secrets.

## Best Practices

- Prefer `fnox exec -- command` in mise tasks over hardcoding secrets
- Use `redact = true` on any secret-bearing file or variable
- Use `redactions` glob patterns as a safety net for bulk coverage
- Use mise env plugins for secrets needed across all tasks
- Keep `mise.toml` free of actual secret values — only references to fnox/infisical
- Use `mise run` as the standard entry point so secrets injection is consistent


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "basher83",
  "slug": "devtools-secrets",
  "displayName": "Devtools Secrets",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771561969998,
    "commit": "https://github.com/openclaw/skills/commit/3cee7713faed844f2efdfda497810d522564e205"
  },
  "history": []
}
```

