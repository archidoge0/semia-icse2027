---
name: ghapp
description: Give your AI agents and automations their own GitHub (App) identity. Authenticate using GitHub Apps so every commit, PR, and action is attributed to the bot — not your personal account.
homepage: https://github.com/operator-kit/ghapp-cli
metadata: {"clawdbot":{"emoji":"🔑","requires":{"bins":["ghapp"]},"install":[{"id":"brew","kind":"brew","formula":"operator-kit/tap/ghapp","bins":["ghapp"],"label":"Install ghapp (brew)"}]}}
---

# ghapp

Use `ghapp` to authenticate as a GitHub App so `git` and `gh` commands use installation tokens. Requires a GitHub App with App ID, Installation ID, and a private key (.pem).

Setup
- `ghapp setup` — interactive wizard: enter App ID, Installation ID, key path, then configure auth
- `ghapp auth configure` — configure git + gh authentication (if skipped during setup)
- `ghapp auth status` — show current auth config and diagnostics

Commands
- `ghapp --help` — list all commands and flags
- `ghapp token` — print an installation token (cached; `--no-cache` for fresh)
- `ghapp auth configure [--gh-auth shell-function|path-shim|none]` — configure how git/gh authenticate
- `ghapp auth status` — check auth health
- `ghapp auth reset [--remove-key]` — undo all auth config
- `ghapp config set`, `ghapp config get [key]`, `ghapp config path` — manage config
- `ghapp update` — self-update to latest release
- `ghapp version` — print version

gh auth modes (passed to `auth configure`)
- `shell-function` — auto-authenticates gh commands via shell integration (recommended)
- `path-shim` — wrapper binary for CI/containers
- `none` — static token in hosts.yml

Notes
- After setup, `git clone/push/pull` and `gh` work without manual tokens.
- Commits are attributed to the app's bot account (e.g., `myapp[bot]`).
- Tokens are cached locally and auto-refreshed.
- Config stored at `~/.config/ghapp/config.yaml`.

## [Additional Markdown]

### skill.md

---
name: ghapp
description: Give your AI agents and automations their own GitHub (App) identity. Authenticate using GitHub Apps so every commit, PR, and action is attributed to the bot — not your personal account.
homepage: https://github.com/operator-kit/ghapp-cli
metadata: {"clawdbot":{"emoji":"🔑","requires":{"bins":["ghapp"]},"install":[{"id":"brew","kind":"brew","formula":"operator-kit/tap/ghapp","bins":["ghapp"],"label":"Install ghapp (brew)"},{"id":"bash","kind":"bash","command":"curl -sSL https://raw.githubusercontent.com/operator-kit/ghapp-cli/main/install.sh | bash","bins":["ghapp"],"label":"Install ghapp (bash)"}]}}
---

# ghapp

Use `ghapp` to authenticate as a GitHub App and use `git`/`gh` with installation tokens. Requires a GitHub App with App ID, Installation ID, and a private key (.pem).

Setup (once) — interactive
- `ghapp setup` — prompts for App ID, Installation ID, key path; optionally configures git+gh auth

Setup (once) — non-interactive (scripted/LLM)
- `ghapp config set --app-id 123 --installation-id 456 --private-key-path /path/to/key.pem`
- Or with keyring: `ghapp config set --app-id 123 --installation-id 456 --import-key /path/to/key.pem`
- Then: `ghapp auth configure --gh-auth shell-function`

Post-setup
- `ghapp auth configure` — configure git credential helper, gh CLI auth, and git identity (if skipped during setup)
- `ghapp auth status` — show current auth config and diagnostics

Common commands
- Get token: `ghapp token` (cached; `--no-cache` for fresh)
- Configure auth: `ghapp auth configure [--gh-auth shell-function|path-shim|none]`
- Check status: `ghapp auth status`
- Reset auth: `ghapp auth reset [--remove-key]`
- Config: `ghapp config set`, `ghapp config get [key]`, `ghapp config path`
- Self-update: `ghapp update`
- Version: `ghapp version`

gh auth modes
- `--gh-auth shell-function` — wraps `gh` via shell function injecting fresh token per call (recommended)
- `--gh-auth path-shim` — installs wrapper binary as `gh` earlier in PATH (CI/containers)
- `--gh-auth none` — only writes `hosts.yml` (token expires ~1hr)

Notes
- After setup+auth configure, `git clone/push/pull` and `gh` commands work transparently — no manual tokens.
- SSH-style URLs (`git@github.com:...`) are auto-rewritten to HTTPS.
- Commits are attributed to the app's bot account (e.g., `myapp[bot]`).
- Tokens are cached locally; `ghapp token` returns in <10ms on cache hit.
- Config lives at `~/.config/ghapp/config.yaml`.
- Env overrides: `GHAPP_APP_ID`, `GHAPP_INSTALLATION_ID`, `GHAPP_PRIVATE_KEY_PATH`, `GHAPP_NO_UPDATE_CHECK=1`.
- Private key can be stored on disk (default) or imported into OS keyring with `--import-key`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rmorse",
  "slug": "ghapp",
  "displayName": "Github App Authentication",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771930510280,
    "commit": "https://github.com/openclaw/skills/commit/ec7e088bd20c62b1e06e71430bb5ca0e71c6fdf4"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1771880320985,
      "commit": "https://github.com/openclaw/skills/commit/b6c6aa96c9ec5bf030ba9b3689c684b60e160042"
    }
  ]
}
```

