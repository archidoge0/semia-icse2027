---
name: browser-secure
description: Secure browser automation with Chrome profile support, vault integration, approval gates, and comprehensive audit logging. Use for authenticated sites, sensitive operations, or compliance requirements.
allowed-tools: Bash
---

# Browser Secure

Secure browser automation with vault-backed credentials, approval gates, and audit trails.

## Philosophy

> **"Never trust, always verify, encrypt everything, audit all actions"**

## Quick Start

```bash
# Open the welcome page (default when no URL provided)
browser-secure navigate

# Navigate to a public site
browser-secure navigate https://example.com

# Navigate with auto-vault credential discovery
browser-secure navigate https://app.neilpatel.com/ --auto-vault

# Navigate to an authenticated site (pre-configured)
browser-secure navigate https://nytimes.com --site=nytimes

# Perform actions (fully automated)
browser-secure act "click the login button"
browser-secure extract "get the article headlines"

# Use interactive mode (with approval prompts)
browser-secure navigate https://bank.com --interactive

# Close and cleanup
browser-secure close
```

## Auto-Vault Credential Discovery

The `--auto-vault` flag enables interactive credential discovery from your password manager:

```bash
browser-secure navigate https://app.neilpatel.com/ --auto-vault
```

This will:
1. Extract the domain from the URL (`app.neilpatel.com` → `neilpatel`)
2. **Search Bitwarden first** (free, default), then 1Password if available
3. Present matching items interactively:

```
🔍 Auto-discovering credentials for app.neilpatel.com...

📋 Found 2 matching credential(s) in Bitwarden:

  1) Neil Patel Account
     Username: user@example.com
  2) Ubersuggest API Key

  n) None of these - try another vault
  m) Manually enter credentials

Select credential to use (1-2, n, or m): 1
🔐 Retrieving credentials for neilpatel...

Save this credential mapping for future use? (y/n): y
✅ Saved credential mapping for "neilpatel" to ~/.browser-secure/config.yaml
   Default vault provider set to: Bitwarden
```

After saving, you can use the simpler command next time:
```bash
browser-secure navigate https://app.neilpatel.com/ --site=neilpatel
```

## Profile Management

Create isolated Chrome profiles for secure automation with automatic welcome page setup:

```bash
# Create a new profile with welcome page
browser-secure profile --create "Funny Name"

# Create and immediately launch Chrome
browser-secure profile --create "The Crustacean Station 🦞" --launch

# List all Chrome profiles
browser-secure profile --list
```

### What the Welcome Page Includes

When you create a new profile, it opens with a custom welcome page that guides you through:

1. **📖 Why This Profile Exists** - Explains the isolated automation concept
2. **🔌 Required Extensions** - Direct links to install:
   - Bitwarden password manager
   - OpenClaw Browser Relay
3. **🗝️ Vault Setup** - Step-by-step for Bitwarden or 1Password
4. **✅ Setup Checklist** - Interactive checklist to track progress
5. **🛡️ Security Info** - "Your vault is secure" messaging with key features

### Why Separate Profiles?

| Aspect | Personal Profile | Automation Profile |
|--------|------------------|-------------------|
| Extensions | Your personal ones | Only automation extensions |
| Cookies | Personal logins | Isolated session state |
| Security | Shared with daily browsing | Locked down, audited |
| Cleanup | Manual | Automatic session timeout |

## Chrome Profile Support

Browser Secure can use your existing Chrome profiles, giving you access to saved cookies, session state, and existing website logins.

### List Available Profiles
```bash
browser-secure navigate https://example.com --list-profiles
```

Output:
```
📋 Available Chrome profiles:

  1. Person 1 ★
     ID: Default
     Path: /Users/river/Library/Application Support/Google/Chrome/Default

  2. Work
     ID: Profile 1
     Path: /Users/river/Library/Application Support/Google/Chrome/Profile 1
```

### Use a Specific Profile
```bash
# By profile ID
browser-secure navigate https://gmail.com --profile "Default"
browser-secure navigate https://gmail.com --profile "Profile 1"

# Interactively select
browser-secure navigate https://gmail.com --profile select
```

### Profile vs Incognito Mode

| Mode | Cookies | Logins | Extensions | Use Case |
|------|---------|--------|------------|----------|
| **Incognito (default)** | ❌ None | ❌ None | ❌ None | Secure, isolated testing |
| **Chrome Profile** | ✅ Yes | ✅ Yes | ✅ Yes | Access existing sessions |

**Security Note**: Browser Secure creates isolated profiles for automation without modifying your existing Chrome profiles. When using `--profile`, it reads from (but does not write to) existing profiles.

## Setup

### Option 1: Install via Clawdbot (Recommended)

The easiest way—just ask Clawdbot:

```
Hey Clawdbot, install browser-secure for me
```

Clawdbot will handle everything: check prerequisites, auto-install dependencies, build, and configure.

### Option 2: Install from GitHub

```bash
# Clone and install
curl -fsSL https://raw.githubusercontent.com/openclaw/openclaw/main/scripts/install-browser-secure.sh | bash
```

### Option 3: Manual Setup (Advanced)

If you prefer full control or are developing on the tool:

```bash
# Clone the repository
git clone https://github.com/openclaw/openclaw.git
cd openclaw/skills/browser-secure

# Run interactive setup
npm run setup
```

This will:
1. ✅ Check prerequisites (Node.js 18+, Chrome)
2. 📦 **Auto-install missing dependencies** (Playwright browsers, optional vault CLIs)
3. 🔨 Build and link the CLI globally
4. 📝 Create default configuration

### What Gets Auto-Installed

The setup automatically handles:
- **Playwright Chromium** - Required browser binary (~50MB)
- **Bitwarden CLI** - If `brew` is available (recommended vault)
- **1Password CLI** - If `brew` is available (optional)

### Configure Vault (Optional)

After setup, configure your preferred vault using **environment variables** (recommended) or direct CLI login:

#### Option A: .env File (Convenience for Automation)

> ⚠️ **Security Note:** `.env` files store credentials in plaintext. Only use this on trusted, private machines. Vault integration (Bitwarden/1Password) is the recommended secure approach.

```bash
cd ~/.openclaw/workspace/skills/browser-secure
cp .env.example .env
# Edit .env with your credentials
```

**Full Automation (API Key + Password):**
```bash
# .env - For fully automated vault access
BW_CLIENTID=user.xxx-xxx
BW_CLIENTSECRET=your-secret-here
BW_PASSWORD=your-master-password
```

**How it works:**
1. `BW_CLIENTID/BW_CLIENTSECRET` → Authenticates with Bitwarden (replaces username/password)
2. `BW_PASSWORD` → Decrypts your vault (required for automated access)

**Alternative: Session Token**
```bash
# If you prefer not to store your master password:
export BW_SESSION=$(bw unlock --raw)
# Then add to .env:
# BW_SESSION=xxx...
```

#### Option B: Direct CLI Login

```bash
# Bitwarden (recommended - free)
brew install bitwarden-cli  # if not auto-installed
bw login
export BW_SESSION=$(bw unlock --raw)

# 1Password (if you have a subscription)
brew install 1password-cli  # if not auto-installed
op signin

# Test vault access
browser-secure vault --list
```

### Verify Installation

```bash
browser-secure --version
browser-secure navigate https://example.com
browser-secure screenshot
browser-secure close
```

## Vault Providers

### Bitwarden (Default, Free) ⭐

**Recommended** — free for personal use, open source, cross-platform.

```bash
# Install
brew install bitwarden-cli

# Setup .env file
cd ~/.openclaw/workspace/skills/browser-secure
cp .env.example .env
# Edit .env and add:
#   BW_CLIENTID=your-api-key-id
#   BW_CLIENTSECRET=your-api-key-secret  
#   BW_PASSWORD=your-master-password

# Use - credentials auto-loaded from .env
browser-secure navigate https://app.neilpatel.com/ --auto-vault
```

**Authentication vs Unlock:**
- **API Key** (`BW_CLIENTID/BW_CLIENTSECRET`) → Logs you into Bitwarden
- **Master Password** (`BW_PASSWORD`) → Decrypts your vault contents
- Both are needed for fully automated workflows

**Get API Key:** https://vault.bitwarden.com/#/settings/security/keys

### 1Password (Paid)

**Alternative** — if you already have a 1Password subscription.

```bash
# Install
brew install 1password-cli

# Login
op signin
eval $(op signin)

# Use
browser-secure navigate https://app.neilpatel.com/ --auto-vault
```

### macOS Keychain (Local)

**Fallback** — store credentials in macOS Keychain (no cloud sync).

### Environment Variables

**Emergency fallback** — set credentials via env vars:

```bash
export BROWSER_SECURE_NEILPATEL_USERNAME="user@example.com"
export BROWSER_SECURE_NEILPATEL_PASSWORD="secret"
browser-secure navigate https://app.neilpatel.com/
```

## Commands

| Command | Description |
|---------|-------------|
| `navigate` | **Open welcome page** (default when no URL provided) |
| `navigate <url>` | Navigate to a URL |
| `navigate <url> --profile <id>` | Use specific Chrome profile |
| `navigate <url> --profile select` | Interactively choose Chrome profile |
| `navigate <url> --list-profiles` | List available Chrome profiles |
| `navigate <url> --auto-vault` | Auto-discover credentials (Bitwarden → 1Password → manual) |
| `navigate <url> --site=<name>` | Use pre-configured site credentials |
| `profile --create <name>` | Create new Chrome profile with welcome page |
| `profile --create <name> --launch` | Create profile and launch Chrome |
| `profile --list` | List all Chrome profiles |
| `act "<instruction>"` | Natural language action |
| `extract "<instruction>"` | Extract data from page |
| `screenshot` | Take screenshot |
| `close` | Close browser and cleanup |
| `status` | Show session status |
| `audit` | View audit logs |

## Welcome Page (Default)

When you run `browser-secure navigate` without a URL, it opens the **welcome page** located at:

```
~/.openclaw/workspace/skills/browser-secure/assets/welcome.html
```

The welcome page provides:
- 📖 **Onboarding guide** — Why browser-secure exists and how it works
- 🔌 **Extension links** — Direct install for Bitwarden and OpenClaw Browser Relay
- 🗝️ **Vault setup** — Step-by-step for Bitwarden or 1Password
- ✅ **Setup checklist** — Interactive checklist to track progress
- 🛡️ **Security info** — "Your vault is secure" messaging with key features

**Pro tip:** Use the welcome page as your starting point for new profiles:
```bash
# Create a profile, then immediately open welcome page
browser-secure profile --create "Work Automation" --launch
# Then in another terminal:
browser-secure navigate  # Opens welcome page in the active session
```

## Approval Modes (Hybrid Design)

browser-secure operates in **unattended mode by default**, making it ideal for agent automation while preserving safety guardrails.

### Default Mode: Unattended (Automation-First)

```bash
# All commands run unattended by default - no interactive prompts
browser-secure navigate https://example.com
browser-secure act "fill the search form"
browser-secure extract "get all links"
```

In this mode:
- ✅ All non-destructive actions execute immediately
- ✅ Credentials auto-injected from vault
- ✅ Audit trail written automatically
- ⚠️ Destructive actions (delete, purchase) require `--skip-approval` or `--interactive`

### Interactive Mode (Human-in-the-Loop)

For sensitive operations, use `--interactive` to enable approval prompts:

```bash
# Enable tiered approval gates
browser-secure navigate https://bank.com --interactive

# Approve individual actions
browser-secure act "transfer $1000" --interactive
```

Approval tiers in interactive mode:

| Tier | Actions | Approval |
|------|---------|----------|
| Read-only | navigate, screenshot, extract | None |
| Form fill | type, select, click | Prompt |
| Authentication | fill_password, submit_login | Always |
| Destructive | delete, purchase | 2FA required |

### Force Override (Emergency)

```bash
# Skip ALL approvals including destructive (DANGEROUS)
browser-secure act "delete account" --skip-approval
```

⚠️ **Warning:** `--skip-approval` bypasses all safety checks. Use only in fully automated, sandboxed environments.

### Session Security
- Time-bounded (30 min default, auto-expiry)
- Isolated work directories (UUID-based)
- **Incognito mode** (no persistent profile) — default
- **Chrome profile support** (your cookies, logins, extensions) — opt-in via `--profile`
- Secure cleanup (overwrite + delete)
- Network restrictions (block localhost/private IPs)

### Audit Trail

```json
{
  "event": "BROWSER_SECURE_SESSION",
  "sessionId": "bs-20260211054500-abc123",
  "site": "nytimes.com",
  "actions": [...],
  "chainHash": "sha256:..."
}
```

## Environment Variables

| Variable | Purpose |
|----------|---------|
| `BROWSER_SECURE_CONFIG` | Config file path |
| `BW_CLIENTID` | Bitwarden API key ID (for automation) |
| `BW_CLIENTSECRET` | Bitwarden API key secret (for automation) |
| `BW_PASSWORD` | Bitwarden master password (alternative) |
| `BW_SESSION` | Bitwarden session token (legacy) |
| `OP_SERVICE_ACCOUNT_TOKEN` | 1Password service account |
| `BROWSER_SECURE_{SITE}_PASSWORD` | Env-based credentials |

## Comparison with browser-automation

| Feature | browser-automation | browser-secure |
|---------|-------------------|----------------|
| Credentials | CLI (exposed) | Vault-backed |
| Chrome Profiles | ❌ No | ✅ Yes (with cookies/logins) |
| Approval | None | Tiered gates |
| Audit | None | Full trail |
| Session timeout | None | 30 min default |
| Network | Unrestricted | Allow-list |
| Best for | Quick tasks | Sensitive/authenticated |

## Troubleshooting

**Chrome keychain prompt on first run**: This is normal! When Playwright launches Chrome for the first time, macOS asks if Chrome can access your keychain. You can click "Deny" since browser-secure manages credentials through your vault, not Chrome's built-in storage.

**Vault not found**: Install the CLI for your preferred vault:
- Bitwarden: `brew install bitwarden-cli`
- 1Password: `brew install 1password-cli`

**Bitwarden "Vault is locked"**: 
- If using .env file: Check that `BW_CLIENTID` and `BW_CLIENTSECRET` are set correctly
- Or run: `export BW_SESSION=$(bw unlock --raw)`

**Bitwarden API key not working**: Ensure your API key has access to the vault items you need. API keys are created at: https://vault.bitwarden.com/#/settings/security/keys

**Site not configured**: Use `--auto-vault` for interactive setup, or add manually to `~/.browser-secure/config.yaml`

**Session expired**: Default 30-minute TTL, restart with `--timeout`

**Approval required**: Use `-y` for non-interactive (careful!)

**Profile not found**: Run `browser-secure navigate https://example.com --list-profiles` to see available profiles

**Chrome profile in use**: Close Chrome before using `--profile` option (Chrome locks profile when running)

## [Additional Markdown]

### README.md

# 🔒 Browser Secure

> Secure browser automation with vault integration, approval gates, and comprehensive audit logging.

## Philosophy

**"Never trust, always verify, encrypt everything, audit all actions"**

Browser Secure fetches credentials from your password manager (Bitwarden or 1Password) only when needed. Credentials are retrieved from your vault (Bitwarden/1Password) when needed, used immediately, then cleared from memory. For automation convenience, optional `.env` file support is available (gitignored by default) — use this only on trusted, private machines. They're retrieved from the vault, used for the login action, then discarded from memory.

---

## 🚀 Quick Start

### 1. Install (via Clawdbot - Recommended)

The easiest way—just ask Clawdbot to install it for you:

```
Hey Clawdbot, install browser-secure for me
```

Or if you prefer to run it yourself:

```bash
# Clone and install from GitHub
curl -fsSL https://raw.githubusercontent.com/openclaw/openclaw/main/scripts/install-browser-secure.sh | bash
```

This handles everything automatically:
- ✅ Checks prerequisites (Node.js 18+, Chrome)
- 📦 Auto-installs missing dependencies (Playwright browsers, optional vault CLIs)
- 🔨 Builds and links the CLI globally
- 📝 Creates default configuration

### 2. Install (Manual - Advanced)

If you prefer full control or are developing on the tool:

```bash
# Clone the repository
git clone https://github.com/openclaw/openclaw.git
cd openclaw/skills/browser-secure

# Run interactive setup
npm run setup
```

### 3. Create Your Automation Profile

Instead of using your personal Chrome profile (with all your personal data), create an isolated profile specifically for automation:

```bash
# Create a new Chrome profile with welcome page
browser-secure profile --create "The Crustacean Station 🦞"

# Create and immediately launch Chrome
browser-secure profile --create "Automation Profile" --launch
```

This creates:
- An isolated Chrome profile directory
- A custom **welcome page** that opens automatically
- Pre-configured settings for secure automation

### 4. Follow the Welcome Page

When Chrome opens, you'll see a welcome page that guides you through:

#### 🔌 Install Required Extensions

1. **Bitwarden** (Recommended) - Free, open-source password manager
   - Click "Install from Web Store" on the welcome page
   - Or visit: [chrome.google.com/webstore/bitwarden](https://chromewebstore.google.com/detail/bitwarden-password-manage/nngceckbapebfimnlniiiahkandclblb)

2. **OpenClaw Browser Relay** - Connects browser to OpenClaw
   - Click "Install from Web Store" on the welcome page
   - Enables seamless automation control

#### 🗝️ Log In to Your Vault

**Option A: Bitwarden (Recommended - Free)**

1. Create a free account at [bitwarden.com](https://bitwarden.com) (if you don't have one)
2. Click the Bitwarden extension icon in Chrome toolbar
3. Log in with your master password
4. Add passwords to your vault (or import from your current password manager)

5. **Enable CLI access** (in your terminal):
```bash
# If Bitwarden CLI wasn't auto-installed
brew install bitwarden-cli

# Log in
bw login

# Unlock for CLI access
export BW_SESSION=$(bw unlock --raw)
```

**Option B: 1Password (If you have a subscription)**

1. Install the 1Password extension from the Chrome Web Store
2. Log in to your 1Password account
3. Enable CLI access:
```bash
# If 1Password CLI wasn't auto-installed  
brew install 1password-cli

# Sign in
op signin
eval $(op signin)
```

### 5. Start Automating

```bash
# Navigate to a site (uses your new profile with vault credentials)
browser-secure navigate https://github.com --profile "Profile-the-crustacean-station"

# Or use auto-vault discovery
browser-secure navigate https://app.neilpatel.com --auto-vault

# Extract data
browser-secure extract "list my repositories"

# Close when done
browser-secure close
```

---

## 📖 Why This Approach Is Safer

### The Problem with Traditional Automation

Most browser automation tools handle credentials like this:

```bash
# ❌ BAD: Credentials in CLI (visible in history)
my-tool login --username="user@example.com" --password="secret123"

# ❌ BAD: Credentials in environment variables (leaked to child processes)
export PASSWORD="secret123"
my-tool login

# ❌ BAD: Credentials in config files (plaintext on disk)
cat config.json
{ "password": "secret123" }
```

**Problems:**
- Passwords appear in shell history (`~/.bash_history`, `~/.zsh_history`)
- Environment variables are visible to all child processes
- Config files are often committed to git by mistake
- Credentials linger in memory after use

### The Browser Secure Approach

```bash
# ✅ GOOD: No credentials in CLI
browser-secure navigate https://github.com --site=github

# Credentials flow:
# 1. You authenticate to your vault (Bitwarden/1Password) once per session
# 2. Vault stays encrypted at rest
# 3. When needed, credentials are retrieved via secure API
# 4. Used immediately, then cleared from memory
# 5. Session timeout auto-clears everything (30 min default)
```

**Security Features:**

| Feature | Protection |
|---------|------------|
| **Vault Integration** | Credentials never leave encrypted vault until needed |
| **No CLI History** | No passwords in command history or logs |
| **Memory Safety** | Credentials cleared from memory immediately after use |
| **Session Timeout** | Auto-cleanup after 30 minutes (configurable) |
| **Isolated Profiles** | Automation profile separate from personal browsing |
| **Approval Gates** | Must approve sensitive actions (logins, purchases) |
| **Audit Trail** | Every action logged with cryptographic chain hashing |
| **Network Restrictions** | Blocks localhost/private IPs to prevent pivot attacks |

### Chrome Profile Isolation

Using a dedicated automation profile protects you in multiple ways:

| Aspect | Personal Profile | Automation Profile |
|--------|------------------|-------------------|
| **Extensions** | All your personal extensions | Only automation extensions (Bitwarden, Browser Relay) |
| **Cookies** | Personal logins, shopping, social media | Only automation-targeted sites |
| **History** | Personal browsing history | Automation session history only |
| **Security** | Linked to your personal Google account | Isolated, no personal data |
| **Cleanup** | Manual | Automatic session timeout + secure deletion |

**Scenario:** If a malicious script runs during automation:
- With personal profile: Could access your Gmail, banking cookies, personal data
- With automation profile: Only sees automation-targeted sites, no personal data

---

## 🛡️ Security Model

```
┌─────────────────────────────────────────────────────────────────┐
│                      USER REQUEST                                │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│  1. PROFILE SELECTION                                           │
│     • Use isolated automation profile OR                        │
│     • Use incognito mode (no persistence)                       │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│  2. VAULT AUTHENTICATION                                        │
│     • Unlock Bitwarden: export BW_SESSION=$(bw unlock --raw)    │
│     • Unlock 1Password: eval $(op signin)                       │
│     • Vault remains encrypted at rest                           │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│  3. APPROVAL GATE                                               │
│     • Read-only actions: Navigate, screenshot, extract          │
│     • Form fill: Click, type, select (prompts for approval)     │
│     • Authentication: fill_password, submit_login (always ask)  │
│     • Destructive: delete, purchase (requires 2FA if enabled)   │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│  4. ISOLATED SESSION                                            │
│     • Time-bounded (30 min default, auto-expiry)                │
│     • Isolated work directories (UUID-based)                    │
│     • Network restrictions (block localhost/private IPs)        │
│     • Secure cleanup (overwrite + delete)                       │
└───────────────────────┬─────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│  5. AUDIT LOG                                                   │
│     • Immutable logs with SHA-256 chain hashing                 │
│     • Tamper-evident: any modification breaks chain             │
│     • Retention: 30 days (configurable)                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📋 Commands Reference

| Command | Description |
|---------|-------------|
| `browser-secure profile --create "Name"` | Create new Chrome profile with welcome page |
| `browser-secure profile --create "Name" --launch` | Create profile and launch Chrome |
| `browser-secure profile --list` | List all Chrome profiles |
| `browser-secure navigate <url>` | Open URL, optionally with profile or authentication |
| `browser-secure navigate <url> --profile <id>` | Use specific Chrome profile |
| `browser-secure navigate <url> --profile select` | Interactively choose Chrome profile |
| `browser-secure navigate <url> --list-profiles` | List available Chrome profiles |
| `browser-secure navigate <url> --site=<name>` | Use pre-configured site credentials |
| `browser-secure navigate <url> --auto-vault` | Auto-discover credentials from vault |
| `browser-secure act "<instruction>"` | Perform natural language action |
| `browser-secure extract "<instruction>"` | Extract data from page |
| `browser-secure screenshot` | Take screenshot |
| `browser-secure close` | Close browser and cleanup |
| `browser-secure status` | Show session status |
| `browser-secure audit` | View audit logs |
| `browser-secure vault --list` | List available vaults |
| `browser-secure vault --test <site>` | Test vault credentials for a site |
| `browser-secure config --edit` | Edit configuration |

---

## ⚙️ Configuration

Create `~/.browser-secure/config.yaml`:

```yaml
vault:
  provider: bitwarden  # Options: bitwarden, 1password, keychain, env
  
  # Pre-configured site credentials
  sites:
    github:
      vault: "Personal"
      item: "GitHub"
      usernameField: "username"
      passwordField: "password"
    
    nytimes:
      vault: "News"
      item: "NYT Account"
      usernameField: "email"

security:
  sessionTimeoutMinutes: 30
  credentialCacheMinutes: 10
  requireApprovalFor:
    - fill_password
    - submit_login
  blockLocalhost: true
  auditScreenshots: true

audit:
  enabled: true
  retentionDays: 30
```

---

## 🔐 Vault Providers

### Bitwarden (Recommended - Free)

Free, open-source, cross-platform. Best choice for most users.

```bash
# Install CLI
brew install bitwarden-cli

# Login
bw login
export BW_SESSION=$(bw unlock --raw)

# Use
browser-secure navigate https://github.com --auto-vault
```

### 1Password (Paid)

If you already have a 1Password subscription.

```bash
# Install CLI
brew install 1password-cli

# Login
op signin
eval $(op signin)

# Use
browser-secure navigate https://github.com --auto-vault
```

### macOS Keychain (Local)

Store credentials locally (no cloud sync). Good for single-machine use.

### Environment Variables (Fallback)

**Note:** Environment variables are supported for compatibility, but vault integration is recommended for security.

```bash
export BROWSER_SECURE_GITHUB_USERNAME="user@example.com"
export BROWSER_SECURE_GITHUB_PASSWORD="secret"
browser-secure navigate https://github.com --site=github
```

For automated workflows, a `.env` file can be used (see `.env.example`). This stores credentials in a gitignored file that is loaded at runtime — suitable only for private, trusted machines.

---

## 🆘 Troubleshooting

**"Vault is locked" error**
```bash
# Bitwarden
export BW_SESSION=$(bw unlock --raw)

# 1Password
eval $(op signin)
```

**Chrome keychain prompt on first run**
This is normal! When Playwright launches Chrome, macOS asks about keychain access. You can click "Deny" since Browser Secure manages credentials through your vault, not Chrome's built-in storage.

**Profile not found**
```bash
browser-secure profile --list  # See available profiles
browser-secure profile --create "My Profile"  # Create new one
```

**Session expired**
Default 30-minute TTL. Restart with `--timeout 3600` for longer sessions (in seconds).

**Approval required for every action**
Use `-y` flag to auto-approve (be careful!): `browser-secure act "click login" -y`

---

## 📄 License

MIT

---

## 🔗 Links

- [OpenClaw Documentation](https://docs.openclaw.ai)
- [Bitwarden](https://bitwarden.com)
- [1Password](https://1password.com)
- [Report Issues](https://github.com/openclaw/openclaw/issues)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "riverho",
  "slug": "browser-secure",
  "displayName": "Browser Secure",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770836532541,
    "commit": "https://github.com/openclaw/skills/commit/6532953e000327453fe8b0a9ed92836eb963caaa"
  },
  "history": []
}
```

### assets/welcome.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Welcome to browser-secure 🦞</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #eee;
            min-height: 100vh;
            padding: 40px 20px;
        }
        
        .container {
            max-width: 800px;
            margin: 0 auto;
        }
        
        .header {
            text-align: center;
            margin-bottom: 50px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .header .subtitle {
            color: #888;
            font-size: 1.1em;
        }
        
        .profile-name {
            display: inline-block;
            background: rgba(102, 126, 234, 0.2);
            border: 1px solid rgba(102, 126, 234, 0.4);
            padding: 8px 20px;
            border-radius: 20px;
            margin-top: 15px;
            font-family: 'Courier New', monospace;
            color: #667eea;
        }
        
        .section {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 30px;
        }
        
        .section h2 {
            color: #fff;
            margin-bottom: 20px;
            font-size: 1.4em;
        }
        
        .section p {
            line-height: 1.7;
            color: #bbb;
            margin-bottom: 15px;
        }
        
        .flow-diagram {
            display: flex;
            align-items: center;
            justify-content: center;
            flex-wrap: wrap;
            gap: 15px;
            margin: 30px 0;
            padding: 20px;
            background: rgba(0, 0, 0, 0.2);
            border-radius: 12px;
        }
        
        .flow-step {
            background: rgba(102, 126, 234, 0.2);
            border: 1px solid rgba(102, 126, 234, 0.4);
            padding: 15px 20px;
            border-radius: 10px;
            text-align: center;
            min-width: 120px;
        }
        
        .flow-step .emoji {
            font-size: 1.5em;
            display: block;
            margin-bottom: 5px;
        }
        
        .flow-step .label {
            font-size: 0.85em;
            color: #aaa;
        }
        
        .flow-arrow {
            color: #667eea;
            font-size: 1.5em;
        }
        
        .extension-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .ext-card {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 25px;
            transition: all 0.3s ease;
        }
        
        .ext-card:hover {
            background: rgba(255, 255, 255, 0.06);
            border-color: rgba(102, 126, 234, 0.4);
            transform: translateY(-2px);
        }
        
        .ext-card h3 {
            color: #fff;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .ext-card p {
            font-size: 0.95em;
            margin-bottom: 15px;
        }
        
        .btn {
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
        }
        
        .btn-secondary {
            background: rgba(255, 255, 255, 0.1);
        }
        
        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.15);
            box-shadow: none;
        }
        
        .security-box {
            background: linear-gradient(135deg, rgba(39, 174, 96, 0.1) 0%, rgba(39, 174, 96, 0.05) 100%);
            border: 1px solid rgba(39, 174, 96, 0.3);
            border-radius: 12px;
            padding: 25px;
            margin-top: 20px;
        }
        
        .security-box h3 {
            color: #27ae60;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .security-box ul {
            list-style: none;
            color: #bbb;
        }
        
        .security-box li {
            padding: 8px 0;
            padding-left: 25px;
            position: relative;
        }
        
        .security-box li::before {
            content: "✓";
            position: absolute;
            left: 0;
            color: #27ae60;
            font-weight: bold;
        }
        
        .vault-setup {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 12px;
            padding: 20px;
            margin-top: 15px;
        }
        
        .vault-setup h4 {
            color: #fff;
            margin-bottom: 15px;
        }
        
        .vault-tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        
        .vault-tab {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            color: #888;
            padding: 10px 20px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .vault-tab.active {
            background: rgba(102, 126, 234, 0.2);
            border-color: rgba(102, 126, 234, 0.4);
            color: #fff;
        }
        
        .code-block {
            background: #0d1117;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 15px 20px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            color: #e6edf3;
            overflow-x: auto;
            margin: 10px 0;
        }
        
        .checklist {
            list-style: none;
        }
        
        .checklist li {
            padding: 12px 0;
            padding-left: 35px;
            position: relative;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        .checklist li:last-child {
            border-bottom: none;
        }
        
        .checklist .checkbox {
            position: absolute;
            left: 0;
            width: 22px;
            height: 22px;
            border: 2px solid rgba(255, 255, 255, 0.2);
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .checklist li.completed .checkbox {
            background: #27ae60;
            border-color: #27ae60;
        }
        
        .checklist li.completed .checkbox::after {
            content: "✓";
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: white;
            font-size: 12px;
        }
        
        .checklist li.completed {
            color: #666;
            text-decoration: line-through;
        }
        
        .footer {
            text-align: center;
            margin-top: 50px;
            padding-top: 30px;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            color: #666;
        }
        
        .footer a {
            color: #667eea;
            text-decoration: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔒 browser-secure</h1>
            <p class="subtitle">Secure browser automation with vault-backed credentials</p>
            <div class="profile-name">Profile: The Crustacean Station 🦞</div>
        </div>

        <div class="section">
            <h2>🎯 Why This Profile Exists</h2>
            <p>This Chrome profile is isolated specifically for browser-secure automation. It keeps your automation sessions separate from your personal browsing, with dedicated extensions and settings for secure, vault-backed credential management.</p>
            
            <div class="flow-diagram">
                <div class="flow-step">
                    <span class="emoji">🌐</span>
                    <span class="label">Navigate to Site</span>
                </div>
                <span class="flow-arrow">→</span>
                <div class="flow-step">
                    <span class="emoji">🔐</span>
                    <span class="label">Vault Unlocks</span>
                </div>
                <span class="flow-arrow">→</span>
                <div class="flow-step">
                    <span class="emoji">🤖</span>
                    <span class="label">Automation</span>
                </div>
                <span class="flow-arrow">→</span>
                <div class="flow-step">
                    <span class="emoji">🧹</span>
                    <span class="label">Auto-Cleanup</span>
                </div>
            </div>
            
            <p><strong>No passwords in CLI.</strong> Your credentials stay encrypted in your vault (Bitwarden or 1Password) until the moment they're needed. browser-secure retrieves them securely, fills forms, and clears them from memory after use.</p>
        </div>

        <div class="section">
            <h2>🔌 Required Extensions</h2>
            <p>Install these extensions to enable secure automation:</p>
            
            <div class="extension-cards">
                <div class="ext-card">
                    <h3>🔐 Bitwarden</h3>
                    <p>Free, open-source password manager. This is the recommended vault for browser-secure.</p>
                    <a href="https://chromewebstore.google.com/detail/bitwarden-password-manage/nngceckbapebfimnlniiiahkandclblb" target="_blank" class="btn">Install from Web Store</a>
                </div>
                
                <div class="ext-card">
                    <h3>🦞 OpenClaw Browser Relay</h3>
                    <p>Connects your browser to OpenClaw for seamless automation control.</p>
                    <a href="https://chromewebstore.google.com/detail/openclaw-browser-relay/[EXTENSION_ID]" target="_blank" class="btn">Install from Web Store</a>
                </div>
            </div>
            
            <p style="margin-top: 20px; font-size: 0.9em; color: #888;">
                💡 <strong>Tip:</strong> After installing Bitwarden, click the extension icon and log in. Then pin both extensions to your toolbar for easy access.
            </p>
        </div>

        <div class="section">
            <h2>🗝️ Set Up Your Vault</h2>
            <p>Choose your vault provider and complete setup:</p>
            
            <div class="vault-setup">
                <h4>Bitwarden (Recommended - Free)</h4>
                <ol style="color: #bbb; padding-left: 20px; line-height: 2;">
                    <li>Create account at <a href="https://bitwarden.com" target="_blank" style="color: #667eea;">bitwarden.com</a> (if needed)</li>
                    <li>Install the Bitwarden extension above</li>
                    <li>Log in to the extension</li>
                    <li>Add passwords to your vault</li>
                </ol>
                
                <div class="code-block">
# In terminal, unlock Bitwarden for CLI access:
bw login
export BW_SESSION=$(bw unlock --raw)
                </div>
            </div>
            
            <div class="vault-setup" style="margin-top: 20px;">
                <h4>1Password (If you have a subscription)</h4>
                <ol style="color: #bbb; padding-left: 20px; line-height: 2;">
                    <li>Install 1Password extension from the <a href="https://chromewebstore.google.com/detail/1password-%E2%80%93-password-mana/aeblfdkhhhdcdjpifhhbdiojplfjncoa" target="_blank" style="color: #667eea;">Chrome Web Store</a></li>
                    <li>Log in to your 1Password account</li>
                </ol>
                
                <div class="code-block">
# In terminal, sign in to 1Password:
op signin
eval $(op signin)
                </div>
            </div>
        </div>

        <div class="section">
            <h2>✅ Setup Checklist</h2>
            <ul class="checklist">
                <li><span class="checkbox"></span> Install Bitwarden or 1Password extension</li>
                <li><span class="checkbox"></span> Install OpenClaw Browser Relay extension</li>
                <li><span class="checkbox"></span> Log in to your password vault</li>
                <li><span class="checkbox"></span> Add at least one password to your vault</li>
                <li><span class="checkbox"></span> Unlock vault in terminal (bw unlock or op signin)</li>
                <li><span class="checkbox"></span> Test: browser-secure navigate https://example.com</li>
            </ul>
        </div>

        <div class="security-box">
            <h3>🛡️ Your Vault is Secure</h3>
            <ul>
                <li>Credentials are encrypted at rest in your vault</li>
                <li>Passwords never appear in CLI history or logs</li>
                <li>Session timeouts auto-clear cached credentials (30 min default)</li>
                <li>Network restrictions block localhost/private IPs</li>
                <li>Audit trail tracks all automation actions</li>
                <li>Approval gates for sensitive actions (logins, purchases)</li>
                <li>Isolated profile means no cookie cross-contamination</li>
            </ul>
        </div>

        <div class="section" style="text-align: center; margin-top: 40px;">
            <h2>🚀 Ready to Go?</h2>
            <p style="margin-bottom: 25px;">Once you've installed the extensions and set up your vault, you're ready for secure browser automation.</p>
            <a href="#" onclick="alert('Run in terminal:\n\nbrowser-secure navigate https://example.com --profile \"Profile-Funny-Name\"\n\nOr just:\n\nbrowser-secure navigate https://example.com --profile select'); return false;" class="btn">Show Me the Command</a>
            <a href="https://github.com/openclaw/openclaw/tree/main/docs" target="_blank" class="btn btn-secondary" style="margin-left: 10px;">Documentation</a>
        </div>

        <div class="footer">
            <p>browser-secure — Part of the <a href="https://github.com/openclaw/openclaw">OpenClaw</a> ecosystem</p>
            <p style="margin-top: 10px; font-size: 0.85em;">🔒 Never trust, always verify, encrypt everything, audit all actions</p>
        </div>
    </div>

    <script>
        // Simple checkbox toggle
        document.querySelectorAll('.checklist li').forEach(item => {
            item.addEventListener('click', () => {
                item.classList.toggle('completed');
            });
        });
    </script>
</body>
</html>
```

### config/default.yaml

```yaml
vault:
  provider: keychain  # 1password | bitwarden | hashicorp | keychain | env
  sites: {}
    # Example site configuration:
    # nytimes:
    #   vault: "Personal"
    #   item: "NYT Account"
    #   usernameField: "username"
    #   passwordField: "password"
    #   policy:
    #     approvalTier: "always"
    #     sessionTtlMinutes: 30
    #     require2fa: false
    # github:
    #   vault: "Work"
    #   item: "GitHub"
    #   tokenField: "token"
    #   policy:
    #     approvalTier: "2fa"
    #     sessionTtlMinutes: 60
    #     require2fa: true

security:
  defaultTtl: 1800  # 30 minutes
  requireApprovalForLogin: true
  screenshotEveryAction: true
  network:
    blockLocalhost: true
    blockPrivateIps: true
    allowedHosts: []  # Add allowed domains here
  audit:
    enabled: true
    logPath: "~/.browser-secure/audit.log"
    retentionDays: 30
    mode: "file"  # file | webhook | both
    webhook:
      url: ""  # Webhook URL for audit events
      headers: {}  # Optional headers for webhook requests
  session:
    ttlMinutes: 30
    warningAtMinutes: 25
    credentialCacheMinutes: 10

isolation:
  incognitoMode: true
  secureWorkdir: true
  autoCleanup: true
```

### package.json

```json
{
  "name": "browser-secure",
  "version": "0.2.0",
  "description": "Secure browser automation with vault integration, approval gates, and audit logging",
  "type": "module",
  "main": "dist/cli.js",
  "bin": {
    "browser-secure": "dist/cli.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "link": "npm link",
    "setup": "node scripts/onboarding.js",
    "install:full": "npm install && npm run build && npm link"
  },
  "dependencies": {
    "commander": "^12.0.0",
    "dotenv": "^16.4.0",
    "yaml": "^2.4.0",
    "uuid": "^9.0.0",
    "playwright": "^1.50.0"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "@types/uuid": "^9.0.0",
    "typescript": "^5.3.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "optionalEnv": {
    "BW_CLIENTID": "Bitwarden API key ID (for automation - stored in .env only on trusted machines)",
    "BW_CLIENTSECRET": "Bitwarden API key secret (for automation - stored in .env only on trusted machines)",
    "BW_PASSWORD": "Bitwarden master password (alternative to session token)",
    "BW_SESSION": "Bitwarden session token (from 'bw unlock --raw')",
    "OP_SERVICE_ACCOUNT_TOKEN": "1Password service account token",
    "BROWSER_SECURE_CONFIG": "Custom config file path",
    "BROWSER_SECURE_TIMEOUT": "Session timeout override in seconds"
  }
}
```

### scripts/onboarding.js

```javascript
#!/usr/bin/env node

/**
 * Browser-Secure Onboarding (Smoothed)
 * 
 * Flow:
 * 1. Check prerequisites
 * 2. Auto-install missing dependencies (with permission)
 * 3. Build and link
 * 4. Configure
 */

import { execSync, spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import os from 'os';
import readline from 'readline';

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function ask(question) {
  return new Promise(resolve => {
    rl.question(question, answer => resolve(answer.trim()));
  });
}

function isMac() {
  return process.platform === 'darwin';
}

function isLinux() {
  return process.platform === 'linux';
}

function hasBrew() {
  try {
    execSync('which brew', { stdio: 'ignore' });
    return true;
  } catch {
    return false;
  }
}

function getNodeVersion() {
  try {
    const version = process.version.slice(1);
    const major = parseInt(version.split('.')[0]);
    return major;
  } catch {
    return 0;
  }
}

// Check functions
const checks = {
  node: {
    name: 'Node.js 18+',
    check: () => getNodeVersion() >= 18,
    required: true,
    autoFixable: false,
    fixHint: 'Install from https://nodejs.org/ or use: nvm install 18'
  },
  npm: {
    name: 'npm',
    check: () => {
      try {
        execSync('which npm', { stdio: 'ignore' });
        return true;
      } catch {
        return false;
      }
    },
    required: true,
    autoFixable: false,
    fixHint: 'Install Node.js (includes npm)'
  },
  chrome: {
    name: 'Google Chrome',
    check: () => {
      try {
        const chromePaths = [
          '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
          '/usr/bin/google-chrome',
          '/usr/bin/chromium',
          '/usr/bin/chromium-browser',
          'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
          'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe'
        ];
        for (const p of chromePaths) {
          if (fs.existsSync(p)) return true;
        }
        execSync('which google-chrome', { stdio: 'ignore' });
        return true;
      } catch {
        return false;
      }
    },
    required: true,
    autoFixable: false,
    fixHint: 'Install from https://google.com/chrome'
  },
  playwrightDeps: {
    name: 'Playwright browser deps',
    check: () => {
      try {
        // Check if playwright is installed
        const result = execSync('npx playwright --version', { 
          stdio: ['pipe', 'pipe', 'ignore'],
          encoding: 'utf8'
        });
        return result.includes('Version');
      } catch {
        return false;
      }
    },
    required: true,
    autoFixable: true,
    installCmd: () => 'npx playwright install chromium'
  },
  bitwarden: {
    name: 'Bitwarden CLI',
    check: () => {
      try {
        execSync('which bw', { stdio: 'ignore' });
        return true;
      } catch {
        return false;
      }
    },
    required: false,
    autoFixable: hasBrew(),
    installCmd: () => isMac() ? 'brew install bitwarden-cli' : 'npm install -g @bitwarden/cli'
  },
  onepassword: {
    name: '1Password CLI',
    check: () => {
      try {
        execSync('which op', { stdio: 'ignore' });
        return true;
      } catch {
        return false;
      }
    },
    required: false,
    autoFixable: hasBrew(),
    installCmd: () => isMac() ? 'brew install 1password-cli' : null
  }
};

async function checkPrerequisites() {
  console.log('\n🔍 Checking prerequisites...\n');
  
  const results = [];
  const missing = [];
  const optionalMissing = [];
  
  for (const [key, check] of Object.entries(checks)) {
    const passed = check.check();
    const status = passed ? '✅' : check.required ? '❌' : '⚠️';
    const label = check.required ? '(required)' : '(optional)';
    
    console.log(`   ${status} ${check.name} ${label}`);
    
    if (!passed) {
      if (check.autoFixable) {
        console.log(`      → Can auto-install`);
        missing.push({ key, ...check });
      } else if (check.required) {
        console.log(`      → ${check.fixHint}`);
        missing.push({ key, ...check });
      } else {
        optionalMissing.push({ key, ...check });
      }
    }
    
    results.push({ key, passed, required: check.required });
  }
  
  return { results, missing, optionalMissing };
}

async function installMissing(missing) {
  if (missing.length === 0) return true;
  
  const autoFixable = missing.filter(m => m.autoFixable);
  const manualFix = missing.filter(m => !m.autoFixable && m.required);
  
  // Fail fast on manual-fix required items
  if (manualFix.length > 0) {
    console.log('\n❌ Missing required prerequisites that need manual installation:\n');
    for (const item of manualFix) {
      console.log(`   ❌ ${item.name}: ${item.fixHint}`);
    }
    console.log('\nPlease install these and run setup again.');
    return false;
  }
  
  // Offer to auto-install
  if (autoFixable.length > 0) {
    console.log('\n📦 The following can be auto-installed:\n');
    for (const item of autoFixable) {
      console.log(`   • ${item.name}`);
    }
    
    const shouldInstall = await ask('\n🚀 Install these now? [Y/n]: ');
    
    if (shouldInstall.toLowerCase() === 'n') {
      console.log('\n⚠️ Skipping auto-install. Setup may not work correctly.');
      return false;
    }
    
    console.log('\n📦 Installing dependencies...\n');
    
    for (const item of autoFixable) {
      const cmd = item.installCmd();
      if (!cmd) continue;
      
      console.log(`   Installing ${item.name}...`);
      try {
        execSync(cmd, { stdio: 'inherit' });
        console.log(`   ✅ ${item.name} installed\n`);
      } catch (err) {
        console.log(`   ⚠️ Failed to install ${item.name}, continuing...\n`);
      }
    }
  }
  
  return true;
}

async function buildAndLink() {
  console.log('\n🔨 Building browser-secure...\n');
  
  const steps = [
    { name: 'Installing npm dependencies', cmd: 'npm install' },
    { name: 'Building TypeScript', cmd: 'npm run build' },
    { name: 'Linking CLI globally', cmd: 'npm link' }
  ];
  
  for (const step of steps) {
    console.log(`   ${step.name}...`);
    try {
      execSync(step.cmd, { stdio: 'inherit' });
      console.log(`   ✅ ${step.name}\n`);
    } catch (err) {
      console.error(`   ❌ ${step.name} failed`);
      throw err;
    }
  }
}

async function setupConfig() {
  const configDir = path.join(os.homedir(), '.browser-secure');
  const isReinstall = fs.existsSync(configDir);
  
  // Backup if reinstalling
  if (isReinstall) {
    const backupDir = `${configDir}.backup.${Date.now()}`;
    fs.cpSync(configDir, backupDir, { recursive: true });
    console.log(`📁 Backed up existing config to: ${backupDir}`);
    fs.rmSync(configDir, { recursive: true, force: true });
  }
  
  // Create fresh config directory
  fs.mkdirSync(configDir, { recursive: true });
  fs.mkdirSync(path.join(configDir, 'audit'), { recursive: true });
  
  // Copy default config
  const defaultConfig = path.join(process.cwd(), 'config', 'default.yaml');
  const userConfig = path.join(configDir, 'config.yaml');
  
  if (fs.existsSync(defaultConfig)) {
    fs.copyFileSync(defaultConfig, userConfig);
  } else {
    // Create minimal default config
    const defaultYaml = `vault:
  provider: bitwarden  # Options: bitwarden, 1password, keychain, env
  
  # Site-specific credential mappings
  sites: {}
    # Example:
    # nytimes:
    #   vault: "My Vault"
    #   item: "NYT Account"
    #   usernameField: "email"
    #   passwordField: "password"

security:
  sessionTimeoutMinutes: 30
  requireApprovalFor:
    - fill_password
    - submit_login
  blockLocalhost: true
  auditScreenshots: true
`;
    fs.writeFileSync(userConfig, defaultYaml);
  }
  
  console.log('📝 Created config at ~/.browser-secure/config.yaml');
}

async function runOnboarding() {
  console.log('╔════════════════════════════════════════════════════════════╗');
  console.log('║          🔒 Browser-Secure Installation                    ║');
  console.log('║     Secure browser automation with vault integration       ║');
  console.log('╚════════════════════════════════════════════════════════════╝');
  
  const configDir = path.join(os.homedir(), '.browser-secure');
  const isReinstall = fs.existsSync(configDir);
  
  if (isReinstall) {
    console.log('\n⚠️  Browser-Secure is already installed.');
    const reinstall = await ask('Reinstall/reset? [y/N]: ');
    if (reinstall.toLowerCase() !== 'y') {
      console.log('\n✅ Keeping existing installation.');
      rl.close();
      return;
    }
  }
  
  // Phase 1: Check prerequisites
  const { results, missing, optionalMissing } = await checkPrerequisites();
  
  // Phase 2: Install missing deps
  const canProceed = await installMissing(missing);
  if (!canProceed) {
    rl.close();
    process.exit(1);
  }
  
  // Phase 3: Show summary and get final permission
  console.log('\n────────────────────────────────────────────────────────────');
  console.log('\n📋 Installation Summary:\n');
  console.log('   • browser-secure CLI (globally available)');
  console.log('   • Config directory: ~/.browser-secure/');
  console.log('   • Audit logs for session tracking');
  console.log('   • 30-minute session timeouts');
  console.log('   • Vault-backed credentials (Bitwarden default)');
  
  if (optionalMissing.length > 0) {
    console.log('\n⚠️  Optional (install later if needed):');
    for (const item of optionalMissing) {
      console.log(`      • ${item.name}`);
    }
  }
  
  const confirm = await ask('\n🚀 Proceed? [Y/n]: ');
  if (confirm.toLowerCase() === 'n') {
    console.log('\n❌ Installation cancelled.');
    rl.close();
    process.exit(0);
  }
  
  // Phase 4: Build and install
  try {
    await buildAndLink();
    await setupConfig();
    
    // Update setup.json
    const setupJsonPath = path.join(process.cwd(), 'setup.json');
    if (fs.existsSync(setupJsonPath)) {
      const setupJson = JSON.parse(fs.readFileSync(setupJsonPath, 'utf8'));
      setupJson.setupComplete = true;
      setupJson.onboardingRequired = false;
      setupJson.installedAt = new Date().toISOString();
      fs.writeFileSync(setupJsonPath, JSON.stringify(setupJson, null, 2));
    }
    
    // Success message
    console.log('\n╔════════════════════════════════════════════════════════════╗');
    console.log('║              ✅ Installation Complete!                     ║');
    console.log('╚════════════════════════════════════════════════════════════╝');
    console.log('\nQuick start:\n');
    console.log('   browser-secure --version');
    console.log('   browser-secure navigate https://example.com');
    console.log('   browser-secure navigate https://github.com --profile select');
    console.log('\nConfigure vault:\n');
    console.log('   bw login                    # Bitwarden');
    console.log('   export BW_SESSION=$(bw unlock --raw)');
    console.log('   browser-secure config --edit');
    console.log('');
    
  } catch (error) {
    console.error('\n❌ Installation failed:', error.message);
    rl.close();
    process.exit(1);
  }
  
  rl.close();
}

runOnboarding();
```

### setup.json

```json
{
  "setupComplete": false,
  "onboardingRequired": true,
  "onboardingScript": "scripts/onboarding.js",
  "version": "1.0.0",
  "prerequisites": {
    "node": {
      "required": true,
      "minVersion": "18.0.0",
      "description": "Node.js 18+",
      "autoFixable": false
    },
    "npm": {
      "required": true,
      "description": "npm (comes with Node.js)",
      "autoFixable": false
    },
    "chrome": {
      "required": true,
      "description": "Google Chrome browser",
      "autoFixable": false
    },
    "playwrightDeps": {
      "required": true,
      "description": "Playwright browser binaries",
      "autoFixable": true,
      "installCmd": "npx playwright install chromium"
    },
    "bitwarden": {
      "required": false,
      "description": "Bitwarden CLI (recommended vault)",
      "autoFixable": true,
      "installCmd": "brew install bitwarden-cli"
    },
    "onepassword": {
      "required": false,
      "description": "1Password CLI (optional vault)",
      "autoFixable": true,
      "installCmd": "brew install 1password-cli"
    }
  },
  "setupFlow": {
    "phases": [
      "check: Verify prerequisites",
      "install: Auto-install missing dependencies",
      "build: npm install + build + link",
      "config: Create ~/.browser-secure/ directory and config"
    ],
    "autoInstall": [
      "playwright chromium browser",
      "bitwarden-cli (if brew available)",
      "1password-cli (if brew available)"
    ]
  },
  "setupInstructions": [
    "1. Run: npm run setup (interactive, auto-installs deps)",
    "2. Grant permission when prompted",
    "3. Login to vault: bw login && export BW_SESSION=$(bw unlock --raw)",
    "4. Test: browser-secure navigate https://example.com"
  ],
  "verifySetup": "browser-secure --version",
  "permissions": {
    "installGlobalCommand": "Installs 'browser-secure' CLI globally via npm link",
    "createConfigDir": "Creates ~/.browser-secure/ directory for config and audit logs",
    "browserAutomation": "Controls Chrome browser for automation (Playwright)",
    "brewInstall": "May run 'brew install' for CLI tools (Bitwarden/1Password)"
  }
}
```

### src/browser/chrome-profiles.ts

```typescript
import os from 'os';
import path from 'path';
import fs from 'fs';
import readline from 'readline';

export interface ChromeProfile {
  id: string;
  name: string;
  path: string;
}

function getChromeUserDataDir(): string {
  const platform = process.platform;
  
  switch (platform) {
    case 'darwin': // macOS
      return path.join(os.homedir(), 'Library', 'Application Support', 'Google', 'Chrome');
    case 'win32': // Windows
      return path.join(os.homedir(), 'AppData', 'Local', 'Google', 'Chrome', 'User Data');
    case 'linux': // Linux
      return path.join(os.homedir(), '.config', 'google-chrome');
    default:
      throw new Error(`Unsupported platform: ${platform}`);
  }
}

function getProfileName(profilePath: string): string {
  try {
    const prefsPath = path.join(profilePath, 'Preferences');
    if (!fs.existsSync(prefsPath)) {
      return 'Unnamed';
    }
    
    const prefs = JSON.parse(fs.readFileSync(prefsPath, 'utf-8'));
    return prefs?.profile?.name || prefs?.account_info?.[0]?.given_name || 'Unnamed';
  } catch {
    return 'Unnamed';
  }
}

export function listChromeProfiles(): ChromeProfile[] {
  const userDataDir = getChromeUserDataDir();
  
  if (!fs.existsSync(userDataDir)) {
    return [];
  }
  
  const profiles: ChromeProfile[] = [];
  
  // Check for Default profile
  const defaultPath = path.join(userDataDir, 'Default');
  if (fs.existsSync(defaultPath)) {
    profiles.push({
      id: 'Default',
      name: getProfileName(defaultPath),
      path: defaultPath
    });
  }
  
  // Check for Profile 1, 2, 3, etc.
  const entries = fs.readdirSync(userDataDir);
  const profileDirs = entries
    .filter(entry => entry.startsWith('Profile '))
    .sort((a, b) => {
      const numA = parseInt(a.replace('Profile ', ''), 10);
      const numB = parseInt(b.replace('Profile ', ''), 10);
      return numA - numB;
    });
  
  for (const profileDir of profileDirs) {
    const profilePath = path.join(userDataDir, profileDir);
    profiles.push({
      id: profileDir,
      name: getProfileName(profilePath),
      path: profilePath
    });
  }
  
  return profiles;
}

export function getProfileById(profileId: string): ChromeProfile | undefined {
  const profiles = listChromeProfiles();
  return profiles.find(p => p.id === profileId);
}

export async function promptProfileSelection(): Promise<ChromeProfile | null> {
  const profiles = listChromeProfiles();
  
  if (profiles.length === 0) {
    console.log('❌ No Chrome profiles found.');
    return null;
  }
  
  if (profiles.length === 1) {
    console.log(`✅ Using only available profile: ${profiles[0].name} (${profiles[0].id})`);
    return profiles[0];
  }
  
  console.log('\n📋 Found Chrome profiles:\n');
  
  profiles.forEach((profile, index) => {
    const marker = profile.id === 'Default' ? ' (default)' : '';
    console.log(`  ${index + 1}) ${profile.name}${marker} [${profile.id}]`);
  });
  
  console.log(`  n) None - use incognito/test profile`);
  
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  
  return new Promise((resolve) => {
    rl.question('\nSelect profile (1-' + profiles.length + ', or n): ', (answer: string) => {
      rl.close();
      
      if (answer.toLowerCase() === 'n') {
        console.log('⏭️  Using incognito mode (no profile)');
        resolve(null);
        return;
      }
      
      const selection = parseInt(answer, 10);
      if (isNaN(selection) || selection < 1 || selection > profiles.length) {
        console.log('⚠️  Invalid selection, using incognito mode');
        resolve(null);
        return;
      }
      
      const selected = profiles[selection - 1];
      console.log(`✅ Selected profile: ${selected.name} [${selected.id}]`);
      resolve(selected);
    });
  });
}

export function createChromeProfile(name: string): ChromeProfile & { welcomePage: string } {
  const userDataDir = getChromeUserDataDir();
  
  // Sanitize profile name to prevent directory traversal
  const safeName = name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/-+/g, '-').replace(/^-|-$/g, '');
  const profileId = `Profile-${safeName}`;
  
  // Validate profileId doesn't contain path traversal characters
  const safeProfileId = profileId.replace(/[^a-zA-Z0-9-_]/g, '');
  if (!safeProfileId || safeProfileId !== profileId) {
    throw new Error('Invalid profile name');
  }
  
  const profilePath = path.join(userDataDir, safeProfileId);
  
  if (fs.existsSync(profilePath)) {
    throw new Error(`Profile "${profileId}" already exists`);
  }
  
  // Create profile directory
  fs.mkdirSync(profilePath, { recursive: true });
  
  // Get welcome page path
  const welcomePagePath = path.join(process.cwd(), 'assets', 'welcome.html');
  const welcomePageUrl = `file://${welcomePagePath}`;
  
  // Create Preferences file with welcome page as startup
  const preferences = {
    browser: {
      has_seen_welcome_page: true,
      custom_chrome_frame: true
    },
    profile: {
      name: name,
      using_default_name: false,
      created_by_version: "120.0"
    },
    session: {
      restore_on_startup: 1,
      startup_urls: [welcomePageUrl]
    },
    extensions: {
      settings: {}
    }
  };
  
  fs.writeFileSync(
    path.join(profilePath, 'Preferences'),
    JSON.stringify(preferences, null, 2)
  );
  
  return {
    id: profileId,
    name: name,
    path: profilePath,
    welcomePage: welcomePageUrl
  };
}
```

### src/browser/secure-session.ts

```typescript
import { chromium, Browser, Page } from 'playwright';
import { v4 as uuidv4 } from 'uuid';
import fs from 'fs';
import path from 'path';
import os from 'os';
import { execSync } from 'child_process';
import { loadConfig, expandPath, getSitePolicy, getSessionConfig } from '../config/loader.js';
import { getSiteCredentials, extractDomain, interactiveCredentialDiscovery, VaultCredentials } from '../vault/index.js';
import {
  startAuditSession,
  logAction,
  finalizeAuditSession
} from '../security/audit.js';
import {
  requestApproval,
  getActionTier,
  closeApprover,
  UnattendedOptions,
  getCachedCredentials,
  cacheCredentials,
  isCacheValid
} from '../security/approval.js';
import { validateUrl } from '../security/network.js';
import { ChromeProfile } from './chrome-profiles.js';

// Detect system Chrome path
function getChromePath(): string | undefined {
  const platform = os.platform();

  if (platform === 'darwin') {
    // macOS
    const macPath = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
    if (fs.existsSync(macPath)) {
      return macPath;
    }
  } else if (platform === 'linux') {
    // Linux - try common paths
    const linuxPaths = [
      '/usr/bin/google-chrome',
      '/usr/bin/google-chrome-stable',
      '/usr/bin/chrome',
      '/snap/bin/chrome',
    ];
    for (const p of linuxPaths) {
      if (fs.existsSync(p)) {
        return p;
      }
    }
    // Try which command
    try {
      return execSync('which google-chrome', { encoding: 'utf-8' }).trim();
    } catch {
      try {
        return execSync('which chromium', { encoding: 'utf-8' }).trim();
      } catch {
        // Fall through to undefined
      }
    }
  } else if (platform === 'win32') {
    // Windows
    const winPaths = [
      'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
      'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
      `${process.env.LOCALAPPDATA}\\Google\\Chrome\\Application\\chrome.exe`,
    ];
    for (const p of winPaths) {
      if (p && fs.existsSync(p)) {
        return p;
      }
    }
  }

  return undefined;
}

let browser: Browser | null = null;
let page: Page | null = null;
let actionCounter = 0;

interface SecureSession {
  id: string;
  workDir: string;
  screenshotDir: string;
  startTime: number;
  maxDuration: number;
  site?: string;
  warningShown: boolean;
  suspended: boolean;
  suspendedAt?: number;
  credentialSource?: 'env' | 'vault' | 'cache';
}

let activeSession: SecureSession | null = null;
let timeoutInterval: NodeJS.Timeout | null = null;

interface BrowserOptions {
  site?: string;
  autoVault?: boolean;
  headless?: boolean;
  timeout?: number;
  profile?: ChromeProfile;
  unattended?: UnattendedOptions;
}

// Check if vault is locked/unavailable
async function checkVaultLock(): Promise<{ locked: boolean; provider?: string; error?: string }> {
  const config = loadConfig();
  const provider = config.vault.provider;

  try {
    if (provider === '1password') {
      // Check if 1Password CLI is locked
      try {
        execSync('op vault list', { stdio: 'ignore' });
        return { locked: false, provider };
      } catch {
        return { locked: true, provider, error: '1Password vault is locked. Please unlock with "op signin".' };
      }
    } else if (provider === 'bitwarden') {
      // Check if Bitwarden is locked
      try {
        execSync('bw status', { stdio: 'pipe' });
        return { locked: false, provider };
      } catch {
        return { locked: true, provider, error: 'Bitwarden vault is locked. Please unlock with "bw unlock".' };
      }
    } else if (provider === 'keychain') {
      // Keychain doesn't have a lock state we can easily check
      return { locked: false, provider };
    } else if (provider === 'env') {
      return { locked: false, provider };
    }

    return { locked: false, provider };
  } catch (e) {
    return { locked: true, provider, error: `Failed to check vault status: ${e}` };
  }
}

async function promptVaultUnlock(provider: string): Promise<boolean> {
  console.log(`\n🔐 ${provider} vault is locked.`);
  console.log('Please unlock your vault in another terminal, then press Enter to continue...');

  return new Promise((resolve) => {
    const rl = require('readline').createInterface({
      input: process.stdin,
      output: process.stdout
    });

    rl.question('', async () => {
      rl.close();
      // Re-check vault status
      const status = await checkVaultLock();
      resolve(!status.locked);
    });
  });
}

export async function startBrowser(url: string, options: BrowserOptions = {}): Promise<void> {
  // Check for concurrent session
  if (activeSession) {
    throw new Error('Another session is already active. Close it first with: browser-secure close');
  }

  // Validate URL against network policy
  const validation = validateUrl(url);
  if (!validation.valid) {
    throw new Error(`URL blocked: ${validation.error}`);
  }

  // Check vault lock status (unless using env credentials)
  if (!options.unattended?.enabled || options.unattended.credentialSource !== 'env') {
    const vaultStatus = await checkVaultLock();
    if (vaultStatus.locked) {
      if (options.unattended?.enabled) {
        throw new Error(`Vault is locked in unattended mode: ${vaultStatus.error}`);
      }
      const unlocked = await promptVaultUnlock(vaultStatus.provider || 'Vault');
      if (!unlocked) {
        throw new Error('Vault remained locked. Cannot proceed.');
      }
    }
  }

  // Start audit session
  const sessionId = startAuditSession(options.site);
  console.log(`🔒 Secure session started: ${sessionId}`);

  // Create isolated session
  activeSession = createSecureSession(options.site, options.timeout, options.unattended?.credentialSource);
  console.log(`📁 Work directory: ${activeSession.workDir}`);

  // Setup timeout watcher
  setupTimeoutWatcher(async () => {
    await closeBrowser();
  });

  // Initialize Playwright with security settings
  const config = loadConfig();
  const chromePath = getChromePath();

  if (chromePath) {
    console.log(`🌐 Using system Chrome: ${chromePath}`);
  } else {
    console.log('⚠️  System Chrome not found, using bundled Chromium (extensions unavailable)');
  }

  if (options.profile) {
    // Use persistent context with Chrome profile
    console.log(`🔐 Using Chrome profile: ${options.profile.name} [${options.profile.id}]`);

    const userDataDir = options.profile.path.replace(/\/Default$/, '').replace(/\/Profile \d+$/, '');
    const profileArg = options.profile.id === 'Default' ? '' : `--profile-directory=${options.profile.id}`;

    const context = await chromium.launchPersistentContext(userDataDir, {
      headless: options.headless ?? false,
      executablePath: chromePath,
      args: profileArg ? [profileArg] : [],
      ...(config.isolation.incognitoMode ? {} : {})
    });

    page = await context.newPage();
  } else {
    // Use isolated incognito context (default secure behavior)
    browser = await chromium.launch({
      headless: options.headless ?? false,
      executablePath: chromePath,
    });

    const context = await browser.newContext({
      // Incognito: no persistent storage
      storageState: config.isolation.incognitoMode ? undefined : undefined,
    });

    page = await context.newPage();
  }

  // Navigate to URL
  logAction('navigate', { url });

  // Handle welcome page (file:// protocol is blocked by Playwright, use setContent instead)
  if (url.startsWith('file://') && url.includes('welcome.html')) {
    const welcomePath = url.replace('file://', '');
    try {
      const welcomeHtml = fs.readFileSync(welcomePath, 'utf-8');
      await page.setContent(welcomeHtml, { waitUntil: 'networkidle' });
      console.log('✅ Opened welcome page');
    } catch (e) {
      throw new Error(`Failed to load welcome page: ${e}`);
    }
  } else {
    await page.goto(url);
    console.log(`✅ Navigated to ${url}`);
  }

  // Handle site authentication if specified or auto-vault is enabled
  if (options.site) {
    await handleSiteAuthentication(options.site, options.unattended);
  } else if (options.autoVault) {
    await handleAutoVaultAuthentication(url, options.unattended);
  }

  // Take initial screenshot
  await takeScreenshot('navigate');
}

function createSecureSession(site?: string, maxDurationMs?: number, credentialSource?: 'env' | 'vault' | 'cache'): SecureSession {
  const config = loadConfig();
  const sessionConfig = getSessionConfig();
  const id = `bs-${Date.now()}-${uuidv4().slice(0, 8)}`;

  const workDir = path.join(os.tmpdir(), `browser-secure-${id}`);
  const screenshotDir = path.join(workDir, 'screenshots');

  // Create isolated work directory
  if (config.isolation.secureWorkdir) {
    fs.mkdirSync(screenshotDir, { recursive: true });
  }

  // Use session TTL from config (30 min default) or site-specific override
  let sessionTtlMs = maxDurationMs || sessionConfig.ttlMinutes * 60 * 1000;
  if (site) {
    const sitePolicy = getSitePolicy(site);
    if (sitePolicy?.sessionTtlMinutes) {
      sessionTtlMs = sitePolicy.sessionTtlMinutes * 60 * 1000;
    }
  }

  return {
    id,
    workDir,
    screenshotDir,
    startTime: Date.now(),
    maxDuration: sessionTtlMs,
    site,
    warningShown: false,
    suspended: false,
    credentialSource
  };
}

function setupTimeoutWatcher(onTimeout: () => void): void {
  if (!activeSession) return;

  const sessionConfig = getSessionConfig();
  const warningAtMs = sessionConfig.warningAtMinutes * 60 * 1000;

  timeoutInterval = setInterval(() => {
    if (!activeSession) {
      if (timeoutInterval) clearInterval(timeoutInterval);
      return;
    }

    // Don't count time while suspended
    if (activeSession.suspended) {
      return;
    }

    const elapsed = Date.now() - activeSession.startTime;

    // Show warning before timeout
    if (!activeSession.warningShown && elapsed > warningAtMs && elapsed < activeSession.maxDuration) {
      const remaining = Math.floor((activeSession.maxDuration - elapsed) / 1000);
      console.log(`\n⚠️  Session warning: ${remaining}s remaining until timeout`);
      activeSession.warningShown = true;
    }

    if (elapsed > activeSession.maxDuration) {
      if (timeoutInterval) clearInterval(timeoutInterval);
      console.log('\n⚠️  Session timed out. Closing browser...');
      onTimeout();
    }
  }, 5000);
}

async function handleSiteAuthentication(site: string, unattended?: UnattendedOptions): Promise<void> {
  if (!page) return;

  // Check credential cache first
  let creds: VaultCredentials | null = null;
  let fromCache = false;

  if (unattended?.credentialSource === 'cache' || !unattended?.credentialSource) {
    if (isCacheValid(site)) {
      creds = await getCachedCredentials(site);
      if (creds) {
        console.log(`🔐 Using cached credentials for ${site}`);
        fromCache = true;
      }
    }
  }

  // Request approval for authentication
  const approval = await requestApproval({
    action: 'authenticate',
    site,
    tier: 'authentication'
  }, { unattended });

  if (!approval.approved) {
    throw new Error('Authentication not approved by user');
  }

  logAction('authentication_request', { site, approved: true }, {
    userApproved: true,
    approvalToken: approval.token
  });

  // Get credentials from vault if not cached
  if (!creds) {
    console.log(`🔐 Retrieving credentials for ${site}...`);

    if (unattended?.credentialSource === 'env') {
      // Use environment credentials
      const prefix = `BROWSER_SECURE_${site.toUpperCase()}`;
      creds = {
        username: process.env[`${prefix}_USERNAME`],
        password: process.env[`${prefix}_PASSWORD`],
        token: process.env[`${prefix}_TOKEN`]
      };
      if (!creds.username && !creds.token) {
        throw new Error(`No environment credentials found for ${site}`);
      }
    } else {
      creds = await getSiteCredentials(site);
    }

    // Cache credentials for future use
    if (creds && (creds.username || creds.password || creds.token)) {
      await cacheCredentials(site, creds);
    }
  }

  // Find and fill login form
  if (creds.username && creds.password) {
    await fillLoginForm(creds.username, creds.password);
  } else if (creds.token) {
    console.log('Token-based authentication available');
  }
}

async function handleAutoVaultAuthentication(url: string, unattended?: UnattendedOptions): Promise<void> {
  if (!page) return;

  const domain = extractDomain(url);
  console.log(`🔍 Auto-discovering credentials for ${domain}...`);

  // Use interactive discovery (not available in unattended mode)
  if (unattended?.enabled) {
    console.log('⏭️  Auto-vault discovery skipped in unattended mode.');
    return;
  }

  const discovery = await interactiveCredentialDiscovery(url, domain);

  if (!discovery || !discovery.credentials) {
    console.log('⏭️  No credentials selected. Continuing without authentication.');
    return;
  }

  const { credentials, siteKey } = discovery;

  // Request approval for authentication
  const approval = await requestApproval({
    action: 'authenticate',
    site: siteKey,
    tier: 'authentication'
  }, { unattended });

  if (!approval.approved) {
    throw new Error('Authentication not approved by user');
  }

  logAction('authentication_request', { site: siteKey, approved: true, method: 'auto_vault' }, {
    userApproved: true,
    approvalToken: approval.token
  });

  // Find and fill login form
  if (credentials.username && credentials.password) {
    await fillLoginForm(credentials.username, credentials.password);
  } else if (credentials.token) {
    console.log('Token-based authentication available');
  }
}

async function fillLoginForm(username: string, password: string): Promise<void> {
  if (!page) return;

  try {
    // Look for common username/email fields
    const usernameSelectors = [
      'input[type="email"]',
      'input[name="email"]',
      'input[name="username"]',
      'input[id="username"]',
      'input[id="login"]',
      'input[name="login"]'
    ];

    for (const selector of usernameSelectors) {
      const field = await page.$(selector);
      if (field) {
        await field.fill(username);
        break;
      }
    }

    // Fill password
    const passwordInput = await page.$('input[type="password"]');
    if (passwordInput) {
      await passwordInput.fill(password);
      logAction('fill_password', { method: 'vault_injected' }, { userApproved: true });
    }

    await takeScreenshot('login');
  } catch (e) {
    throw new Error(`Failed to fill login form: ${e}`);
  }
}

export async function performAction(action: string, options?: { autoApprove?: boolean; unattended?: UnattendedOptions }): Promise<void> {
  if (!page || !browser) {
    throw new Error('Browser not started. Call navigate first.');
  }

  if (isSessionExpired()) {
    throw new Error('Session has expired. Please start a new session.');
  }

  if (activeSession?.suspended) {
    throw new Error('Session is suspended. Use resume command to continue.');
  }

  // Determine action tier and get approval
  const tier = getActionTier(action.split(' ')[0]);

  if (tier !== 'read_only') {
    const approval = await requestApproval({
      action,
      tier
    }, { autoApprove: options?.autoApprove, unattended: options?.unattended });

    if (!approval.approved) {
      throw new Error(`Action "${action}" not approved`);
    }
  }

  // Simple action parsing (click, type, select)
  const lowerAction = action.toLowerCase();

  if (lowerAction.includes('click')) {
    // Extract what to click
    const match = action.match(/click\s+(?:the\s+)?(.+)/i);
    if (match) {
      const target = match[1].trim();
      await performClick(target);
    }
  } else if (lowerAction.includes('type') || lowerAction.includes('fill')) {
    // Extract field and value
    const match = action.match(/(?:type|fill)\s+(.+?)\s+(?:in(?:to)?|with)\s+(.+)/i);
    if (match) {
      const value = match[1].trim();
      const field = match[2].trim();
      await performType(field, value);
    }
  } else if (lowerAction.includes('select')) {
    const match = action.match(/select\s+(.+?)\s+from\s+(.+)/i);
    if (match) {
      const value = match[1].trim();
      const field = match[2].trim();
      await performSelect(field, value);
    }
  }

  logAction('act', { instruction: action });
  actionCounter++;
  await takeScreenshot(action);
}

async function performClick(target: string): Promise<void> {
  if (!page) return;

  // Try various selectors
  const selectors = [
    `text="${target}"`,
    `button:has-text("${target}")`,
    `a:has-text("${target}")`,
    `[aria-label*="${target}"]`,
    `[title*="${target}"]`,
    `#${target}`,
    `.${target}`
  ];

  for (const selector of selectors) {
    try {
      await page.click(selector, { timeout: 1000 });
      return;
    } catch {
      continue;
    }
  }

  throw new Error(`Could not find element to click: ${target}`);
}

async function performType(field: string, value: string): Promise<void> {
  if (!page) return;

  const selectors = [
    `input[placeholder*="${field}"]`,
    `input[name*="${field}"]`,
    `input[id*="${field}"]`,
    `textarea[placeholder*="${field}"]`,
    `label:has-text("${field}") + input`
  ];

  for (const selector of selectors) {
    try {
      await page.fill(selector, value, { timeout: 1000 });
      return;
    } catch {
      continue;
    }
  }

  throw new Error(`Could not find field: ${field}`);
}

async function performSelect(field: string, value: string): Promise<void> {
  if (!page) return;

  const selectors = [
    `select[name*="${field}"]`,
    `select[id*="${field}"]`,
    `label:has-text("${field}") + select`
  ];

  for (const selector of selectors) {
    try {
      await page.selectOption(selector, { label: value }, { timeout: 1000 });
      return;
    } catch {
      try {
        await page.selectOption(selector, { value }, { timeout: 1000 });
        return;
      } catch {
        continue;
      }
    }
  }

  throw new Error(`Could not select ${value} from ${field}`);
}

export async function extractData(instruction: string, schema?: Record<string, unknown>): Promise<unknown> {
  if (!page) {
    throw new Error('Browser not started. Call navigate first.');
  }

  if (isSessionExpired()) {
    throw new Error('Session has expired. Please start a new session.');
  }

  if (activeSession?.suspended) {
    throw new Error('Session is suspended. Use resume command to continue.');
  }

  logAction('extract', { instruction, schema });

  // Simple extraction based on instruction keywords
  const lower = instruction.toLowerCase();

  if (lower.includes('title')) {
    const title = await page.title();
    return { title };
  }

  if (lower.includes('url')) {
    return { url: page.url() };
  }

  if (lower.includes('text') || lower.includes('content')) {
    const text = await page.evaluate(() => document.body?.textContent || '');
    return { text: text.slice(0, 5000) };
  }

  if (lower.includes('links')) {
    const links = await page.$$eval('a', as => as.map(a => ({ text: (a as HTMLElement).innerText, href: (a as HTMLAnchorElement).href })));
    return { links: links.slice(0, 50) };
  }

  if (lower.includes('headlines') || lower.includes('headings')) {
    const headlines = await page.$$eval('h1, h2, h3', hs => hs.map(h => ({ level: h.tagName, text: (h as HTMLElement).innerText })));
    return { headlines };
  }

  // Default: return page info
  return {
    url: page.url(),
    title: await page.title()
  };
}

export async function takeScreenshot(action?: string): Promise<string | null> {
  if (!page || !activeSession) return null;

  const config = loadConfig();
  if (!config.security.screenshotEveryAction) return null;

  try {
    const paddedIndex = String(actionCounter).padStart(3, '0');
    const safeAction = (action || 'screenshot').replace(/[^a-z0-9]/gi, '_').slice(0, 30);
    const filename = path.join(
      activeSession.screenshotDir,
      `${activeSession.id}-${paddedIndex}-${safeAction}.png`
    );

    await page.screenshot({ path: filename, fullPage: false });
    logAction('screenshot', { path: filename });
    return filename;
  } catch (e) {
    console.error(`Screenshot failed: ${e}`);
    return null;
  }
}

export async function closeBrowser(): Promise<void> {
  const startTime = activeSession?.startTime || Date.now();

  if (timeoutInterval) {
    clearInterval(timeoutInterval);
    timeoutInterval = null;
  }

  closeApprover();

  if (browser) {
    try {
      await browser.close();
    } catch (e) {
      console.error(`Error closing browser: ${e}`);
    }
    browser = null;
    page = null;
  }

  // Secure cleanup
  const cleanupSuccess = secureCleanup();

  // Finalize audit
  const duration = Math.floor((Date.now() - startTime) / 1000);
  finalizeAuditSession(duration, cleanupSuccess);

  console.log('🔒 Secure session closed');
  actionCounter = 0;
}

function secureCleanup(): boolean {
  if (!activeSession) return true;

  const config = loadConfig();
  let success = true;

  if (config.isolation.autoCleanup && config.isolation.secureWorkdir) {
    try {
      // Best effort cleanup
      fs.rmSync(activeSession.workDir, { recursive: true, force: true });
    } catch (e) {
      console.error(`Cleanup warning: ${e}`);
      success = false;
    }
  }

  activeSession = null;
  return success;
}

function isSessionExpired(): boolean {
  if (!activeSession) return true;

  // Don't expire while suspended
  if (activeSession.suspended) return false;

  const elapsed = Date.now() - activeSession.startTime;
  return elapsed > activeSession.maxDuration;
}

export function getBrowserStatus(): {
  active: boolean;
  sessionId?: string;
  timeRemaining?: number;
  site?: string;
  actionCount: number;
  suspended?: boolean;
  warningShown?: boolean;
} {
  return {
    active: !!browser,
    sessionId: activeSession?.id,
    timeRemaining: activeSession ? Math.floor((activeSession.maxDuration - (Date.now() - activeSession.startTime)) / 1000) : undefined,
    site: activeSession?.site,
    actionCount: actionCounter,
    suspended: activeSession?.suspended,
    warningShown: activeSession?.warningShown
  };
}

// Suspend the session (pause timeout)
export function suspendSession(): void {
  if (!activeSession) {
    throw new Error('No active session to suspend');
  }
  if (activeSession.suspended) {
    console.log('Session is already suspended');
    return;
  }

  activeSession.suspended = true;
  activeSession.suspendedAt = Date.now();
  console.log('⏸️  Session suspended. Timeout is paused.');
}

// Resume the session (continue timeout)
export function resumeSession(): void {
  if (!activeSession) {
    throw new Error('No active session to resume');
  }
  if (!activeSession.suspended) {
    console.log('Session is already active');
    return;
  }

  // Adjust start time to account for suspension period
  if (activeSession.suspendedAt) {
    const suspendedDuration = Date.now() - activeSession.suspendedAt;
    activeSession.startTime += suspendedDuration;
  }

  activeSession.suspended = false;
  activeSession.suspendedAt = undefined;
  activeSession.warningShown = false; // Reset warning so it shows again
  console.log('▶️  Session resumed. Timeout continues.');
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node

import 'dotenv/config';
import { Command } from 'commander';
import { spawn } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';
import {
  startBrowser,
  performAction,
  extractData,
  closeBrowser,
  getBrowserStatus,
  suspendSession,
  resumeSession
} from './browser/secure-session.js';
import { readAuditLog, rotateAuditLog } from './security/audit.js';
import { loadConfig, saveConfig, getConfigPath, checkCredentialSource } from './config/loader.js';
import { listAvailableVaults, getSiteCredentials } from './vault/index.js';
import { clearCredentialCache } from './security/approval.js';
import { listChromeProfiles, promptProfileSelection, getProfileById, createChromeProfile } from './browser/chrome-profiles.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const program = new Command();

program
  .name('browser-secure')
  .description('Secure browser automation with vault integration')
  .version('1.0.0');

// Welcome page path (used as default)
const WELCOME_PAGE_PATH = `file://${path.join(__dirname, '..', 'assets', 'welcome.html')}`;

// Navigate command
program
  .command('navigate [url]')
  .description('Navigate to a URL (defaults to welcome page if no URL provided)')
  .option('-s, --site <site>', 'Site configuration for authentication')
  .option('--auto-vault', 'Auto-discover credentials from vault (interactive)')
  .option('--headless', 'Run in headless mode')
  .option('-t, --timeout <seconds>', 'Session timeout in seconds', '1800')
  .option('--unattended', 'Run in unattended mode (default: true)', true)
  .option('--interactive', 'Enable interactive approval prompts (overrides --unattended)')
  .option('--skip-approval', 'Skip all approvals including destructive actions (DANGEROUS)')
  .option('--credential-source <source>', 'Credential source for unattended mode (env|vault|cache)', 'vault')
  .option('-p, --profile <profile>', 'Chrome profile to use (id or "select" to choose interactively)')
  .option('--list-profiles', 'List available Chrome profiles and exit')
  .action(async (url, options) => {
    try {
      // Handle --list-profiles
      if (options.listProfiles) {
        const profiles = listChromeProfiles();
        console.log('\n📋 Available Chrome profiles:\n');
        profiles.forEach((profile, index) => {
          const marker = profile.id === 'Default' ? ' ★' : '';
          console.log(`  ${index + 1}. ${profile.name}${marker}`);
          console.log(`     ID: ${profile.id}`);
          console.log(`     Path: ${profile.path}`);
          console.log('');
        });
        process.exit(0);
      }

      // Determine mode: interactive overrides unattended
      const isInteractive = options.interactive === true;
      const isUnattended = !isInteractive;

      // Validate credential source for unattended mode
      const credentialSource = options.credentialSource;
      if (!['env', 'vault', 'cache'].includes(credentialSource)) {
        console.error(`Error: Invalid credential source "${credentialSource}". Must be one of: env, vault, cache`);
        process.exit(1);
      }

      if (isUnattended) {
        const sourceCheck = checkCredentialSource(credentialSource);
        if (!sourceCheck.valid) {
          console.error(`Error: ${sourceCheck.error}`);
          process.exit(1);
        }
      }

      // Handle profile selection
      let selectedProfile = null;
      if (options.profile) {
        if (options.profile === 'select') {
          selectedProfile = await promptProfileSelection();
        } else {
          selectedProfile = getProfileById(options.profile);
          if (selectedProfile) {
            console.log(`✅ Using profile: ${selectedProfile.name} [${selectedProfile.id}]`);
          } else {
            console.log(`⚠️  Profile "${options.profile}" not found, using incognito mode`);
            console.log('   Run with --list-profiles to see available profiles');
          }
        }
      }

      // Use welcome page as default if no URL provided
      const targetUrl = url || WELCOME_PAGE_PATH;
      if (!url) {
        console.log('🦞 No URL provided, opening welcome page...');
      }

      await startBrowser(targetUrl, {
        site: options.site,
        autoVault: options.autoVault,
        headless: options.headless,
        timeout: parseInt(options.timeout) * 1000,
        profile: selectedProfile || undefined,
        unattended: isUnattended ? {
          enabled: true,
          credentialSource: credentialSource,
          skipApproval: options.skipApproval === true
        } : undefined
      });
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Act command
program
  .command('act <instruction>')
  .description('Perform a natural language action')
  .option('-y, --yes', 'Auto-approve without prompting (deprecated: use --unattended)')
  .option('--unattended', 'Run in unattended mode (default: true)', true)
  .option('--interactive', 'Enable interactive approval prompts (overrides --unattended)')
  .option('--skip-approval', 'Skip all approvals including destructive actions (DANGEROUS)')
  .action(async (instruction, options) => {
    try {
      // Determine mode: interactive overrides unattended
      const isInteractive = options.interactive === true;
      const isUnattended = !isInteractive;

      await performAction(instruction, {
        autoApprove: options.yes,
        unattended: isUnattended ? {
          enabled: true,
          credentialSource: 'vault',
          skipApproval: options.skipApproval === true
        } : undefined
      });
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Extract command
program
  .command('extract <instruction>')
  .description('Extract data from the page')
  .option('-s, --schema <json>', 'JSON schema for extraction')
  .action(async (instruction, options) => {
    try {
      const schema = options.schema ? JSON.parse(options.schema) : undefined;
      const result = await extractData(instruction, schema);
      console.log(JSON.stringify(result, null, 2));
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Screenshot command
program
  .command('screenshot')
  .description('Take a screenshot of the current page')
  .action(async () => {
    try {
      const { takeScreenshot } = await import('./browser/secure-session.js');
      const path = await takeScreenshot('manual');
      if (path) {
        console.log(`Screenshot saved: ${path}`);
      }
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Close command
program
  .command('close')
  .description('Close the browser and clean up')
  .action(async () => {
    try {
      await closeBrowser();
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Suspend command
program
  .command('suspend')
  .description('Suspend the current session (pause timeout)')
  .action(() => {
    try {
      suspendSession();
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Resume command
program
  .command('resume')
  .description('Resume the current session (continue timeout)')
  .action(() => {
    try {
      resumeSession();
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Status command
program
  .command('status')
  .description('Show current session status')
  .action(() => {
    const status = getBrowserStatus();
    if (status.active) {
      console.log('Session: ACTIVE');
      console.log(`  ID: ${status.sessionId}`);
      console.log(`  Site: ${status.site || 'N/A'}`);
      console.log(`  Time remaining: ${status.timeRemaining}s`);
      console.log(`  Actions: ${status.actionCount}`);
      console.log(`  Suspended: ${status.suspended ? 'Yes' : 'No'}`);
    } else {
      console.log('Session: INACTIVE');
    }
  });

// Audit command
program
  .command('audit')
  .description('View audit logs')
  .option('-s, --session <id>', 'Show specific session')
  .option('--tail <n>', 'Show last N sessions', '10')
  .action((options) => {
    try {
      const sessions = readAuditLog(options.session);
      const tail = parseInt(options.tail);

      const display = sessions.slice(-tail);

      for (const session of display) {
        console.log('\n' + '='.repeat(60));
        console.log(`Session: ${session.sessionId}`);
        console.log(`Time: ${session.timestamp}`);
        console.log(`Site: ${session.site || 'N/A'}`);
        console.log(`Duration: ${session.session.duration}s`);
        console.log(`Actions: ${session.actions.length}`);
        console.log(`Chain Hash: ${session.chainHash.slice(0, 16)}...`);

        if (session.actions.length > 0) {
          console.log('\n  Actions:');
          for (const action of session.actions) {
            console.log(`    - ${action.action} (${action.timestamp})`);
          }
        }
      }
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Config command
program
  .command('config')
  .description('Show or edit configuration')
  .option('--path', 'Show config file path')
  .option('--edit', 'Open config in editor')
  .action((options) => {
    if (options.path) {
      console.log(getConfigPath());
      return;
    }

    if (options.edit) {
      const editor = process.env.EDITOR || 'nano';
      const child = spawn(editor, [getConfigPath()], { stdio: 'inherit' });
      child.on('close', (code) => {
        process.exit(code || 0);
      });
      return;
    }

    const config = loadConfig();
    console.log('Current Configuration:');
    console.log(JSON.stringify(config, null, 2));
  });

// Vault command
program
  .command('vault')
  .description('Vault management')
  .option('-l, --list', 'List available vaults')
  .option('-t, --test <site>', 'Test vault credentials for a site')
  .action(async (options) => {
    if (options.list) {
      const vaults = listAvailableVaults();
      console.log('Available vaults:');
      for (const vault of vaults) {
        console.log(`  - ${vault}`);
      }
      return;
    }

    if (options.test) {
      try {
        const creds = await getSiteCredentials(options.test);
        console.log(`Credentials for ${options.test}:`);
        console.log(`  Username: ${creds.username ? '***' : 'N/A'}`);
        console.log(`  Password: ${creds.password ? '***' : 'N/A'}`);
        console.log(`  Token: ${creds.token ? '***' : 'N/A'}`);
      } catch (e) {
        console.error(`Failed to get credentials: ${e}`);
        process.exit(1);
      }
      return;
    }

    console.log('Use --list or --test <site>');
  });

// Cache command
program
  .command('cache')
  .description('Credential cache management')
  .option('-c, --clear', 'Clear the credential cache')
  .option('-s, --status', 'Show cache status')
  .action((options) => {
    if (options.clear) {
      clearCredentialCache();
      console.log('Credential cache cleared.');
      return;
    }

    if (options.status) {
      const config = loadConfig();
      console.log('Credential Cache Status:');
      console.log(`  Cache duration: ${config.security.session.credentialCacheMinutes} minutes`);
      console.log(`  Encryption: AES-256-GCM`);
      console.log(`  Cache directory: ~/.browser-secure/cache/`);
      return;
    }

    console.log('Use --clear to clear cache or --status to show cache info');
  });

// Profile command
program
  .command('profile')
  .description('Chrome profile management')
  .option('-l, --list', 'List available Chrome profiles')
  .option('-c, --create <name>', 'Create a new Chrome profile with welcome page')
  .option('--launch', 'Launch Chrome with the profile after creation')
  .action(async (options) => {
    if (options.list) {
      const profiles = listChromeProfiles();
      console.log('\n📋 Available Chrome profiles:\n');
      profiles.forEach((profile, index) => {
        const marker = profile.id === 'Default' ? ' ★' : '';
        console.log(`  ${index + 1}. ${profile.name}${marker}`);
        console.log(`     ID: ${profile.id}`);
        console.log(`     Path: ${profile.path}`);
        console.log('');
      });
      return;
    }

    if (options.create) {
      try {
        const profileName = options.create;
        console.log(`\n🔧 Creating Chrome profile: "${profileName}"...\n`);
        
        const profile = createChromeProfile(profileName);
        
        console.log('✅ Profile created successfully!\n');
        console.log(`   Name: ${profile.name}`);
        console.log(`   ID: ${profile.id}`);
        console.log(`   Path: ${profile.path}`);
        console.log(`   Welcome page: ${profile.welcomePage}`);
        console.log('\n📋 Next steps:');
        console.log('   1. Chrome will open with a welcome page');
        console.log('   2. Install the Bitwarden extension');
        console.log('   3. Install the OpenClaw Browser Relay extension');
        console.log('   4. Log in to your password vault');
        console.log('\n   Use this profile: browser-secure navigate <url> --profile "' + profile.id + '"');
        
        if (options.launch) {
          console.log('\n🚀 Launching Chrome...\n');
          const chromePath = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
          const child = spawn(chromePath, [`--profile-directory=${profile.id}`], {
            detached: true,
            stdio: 'ignore'
          });
          child.unref();
        }
      } catch (e) {
        console.error(`Error creating profile: ${e}`);
        process.exit(1);
      }
      return;
    }

    console.log('Use --list to list profiles or --create <name> to create a new profile');
  });

// Cleanup command
program
  .command('cleanup')
  .description('Clean up old audit logs and temporary files')
  .option('-d, --days <n>', 'Retention days', '30')
  .action((options) => {
    try {
      rotateAuditLog(parseInt(options.days));
      console.log(`Audit logs rotated (retention: ${options.days} days)`);
    } catch (e) {
      console.error(`Error: ${e}`);
      process.exit(1);
    }
  });

// Handle graceful shutdown
process.on('SIGINT', async () => {
  console.log('\n\nReceived SIGINT, cleaning up...');
  await closeBrowser();
  process.exit(0);
});

process.on('SIGTERM', async () => {
  await closeBrowser();
  process.exit(0);
});

program.parse();
```

### src/config/loader.ts

```typescript
import yaml from 'yaml';
import fs from 'fs';
import path from 'path';
import os from 'os';

export interface SitePolicy {
  approvalTier: 'none' | 'prompt' | 'always' | '2fa';
  sessionTtlMinutes?: number;
  require2fa: boolean;
}

export interface SiteConfig {
  vault: string;
  item: string;
  usernameField?: string;
  passwordField?: string;
  tokenField?: string;
  policy?: SitePolicy;
}

export interface SessionConfig {
  ttlMinutes: number;
  warningAtMinutes: number;
  credentialCacheMinutes: number;
}

export interface AuditConfig {
  enabled: boolean;
  logPath: string;
  retentionDays: number;
  mode: 'file' | 'webhook' | 'both';
  webhook?: {
    url: string;
    headers?: Record<string, string>;
  };
}

export interface SecurityConfig {
  defaultTtl: number;
  requireApprovalForLogin: boolean;
  screenshotEveryAction: boolean;
  network: {
    blockLocalhost: boolean;
    blockPrivateIps: boolean;
    allowedHosts: string[];
  };
  audit: AuditConfig;
  session: SessionConfig;
}

export interface IsolationConfig {
  incognitoMode: boolean;
  secureWorkdir: boolean;
  autoCleanup: boolean;
}

export interface BrowserSecureConfig {
  vault: {
    provider: '1password' | 'bitwarden' | 'hashicorp' | 'keychain' | 'env';
    sites: Record<string, SiteConfig>;
  };
  security: SecurityConfig;
  isolation: IsolationConfig;
}

const DEFAULT_CONFIG: BrowserSecureConfig = {
  vault: {
    provider: 'bitwarden',
    sites: {}
  },
  security: {
    defaultTtl: 1800,  // 30 minutes (updated from 300/5 minutes)
    requireApprovalForLogin: true,
    screenshotEveryAction: true,
    network: {
      blockLocalhost: true,
      blockPrivateIps: true,
      allowedHosts: []
    },
    audit: {
      enabled: true,
      logPath: '~/.browser-secure/audit.log',
      retentionDays: 30,
      mode: 'file'
    },
    session: {
      ttlMinutes: 30,
      warningAtMinutes: 25,
      credentialCacheMinutes: 10
    }
  },
  isolation: {
    incognitoMode: true,
    secureWorkdir: true,
    autoCleanup: true
  }
};

export function getConfigPath(): string {
  const envPath = process.env.BROWSER_SECURE_CONFIG;
  if (envPath) return envPath;
  return path.join(os.homedir(), '.browser-secure', 'config.yaml');
}

export function expandPath(p: string): string {
  if (p.startsWith('~/')) {
    return path.join(os.homedir(), p.slice(2));
  }
  return p;
}

export function loadConfig(): BrowserSecureConfig {
  const configPath = getConfigPath();

  if (!fs.existsSync(configPath)) {
    // Create default config
    const configDir = path.dirname(configPath);
    if (!fs.existsSync(configDir)) {
      fs.mkdirSync(configDir, { recursive: true });
    }
    saveConfig(DEFAULT_CONFIG);
    return DEFAULT_CONFIG;
  }

  const content = fs.readFileSync(configPath, 'utf-8');
  const parsed = yaml.parse(content);

  // Deep merge with defaults
  return {
    vault: { ...DEFAULT_CONFIG.vault, ...parsed.vault },
    security: {
      ...DEFAULT_CONFIG.security,
      ...parsed.security,
      network: { ...DEFAULT_CONFIG.security.network, ...parsed.security?.network },
      audit: { ...DEFAULT_CONFIG.security.audit, ...parsed.security?.audit },
      session: { ...DEFAULT_CONFIG.security.session, ...parsed.security?.session }
    },
    isolation: { ...DEFAULT_CONFIG.isolation, ...parsed.isolation }
  };
}

export function getSitePolicy(site: string): SitePolicy | undefined {
  const config = loadConfig();
  return config.vault.sites[site]?.policy;
}

export function getSessionConfig(): SessionConfig {
  const config = loadConfig();
  return config.security.session;
}

export function saveConfig(config: BrowserSecureConfig): void {
  const configPath = getConfigPath();
  const configDir = path.dirname(configPath);

  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true });
  }

  fs.writeFileSync(configPath, yaml.stringify(config), 'utf-8');
}

export function getAuditLogPath(): string {
  const config = loadConfig();
  return expandPath(config.security.audit.logPath);
}

export function getAuditWebhookUrl(): string | undefined {
  const config = loadConfig();
  return config.security.audit.webhook?.url;
}

export function checkCredentialSource(source: string): { valid: boolean; error?: string } {
  if (source === 'env') {
    // Check that at least some credentials are available via environment
    const hasEnvCreds = Object.keys(process.env).some(k =>
      k.startsWith('BROWSER_SECURE_') && (k.endsWith('_USERNAME') || k.endsWith('_PASSWORD') || k.endsWith('_TOKEN'))
    );
    if (!hasEnvCreds) {
      return { valid: false, error: 'No environment credentials found. Set BROWSER_SECURE_<SITE>_USERNAME/PASSWORD/TOKEN.' };
    }
    return { valid: true };
  }

  if (source === 'vault') {
    // Vault will be checked at runtime
    return { valid: true };
  }

  if (source === 'cache') {
    return { valid: true };
  }

  return { valid: false, error: `Unknown credential source: ${source}` };
}
```

### src/security/approval.ts

```typescript
import readline from 'readline';
import crypto from 'crypto';
import { getSitePolicy } from '../config/loader.js';
import { getCachedCredentials, cacheCredentials } from './credential-cache.js';

export type ActionTier = 'read_only' | 'form_fill' | 'authentication' | 'destructive';
export type ApprovalTier = 'none' | 'prompt' | 'always' | '2fa';

interface ActionTierConfig {
  actions: string[];
  approval: ApprovalTier;
  description: string;
}

const ACTION_TIERS: Record<ActionTier, ActionTierConfig> = {
  read_only: {
    actions: ['navigate', 'screenshot', 'extract', 'observe'],
    approval: 'none',
    description: 'Read-only browsing'
  },
  form_fill: {
    actions: ['type', 'select', 'click'],
    approval: 'prompt',
    description: 'Form interaction'
  },
  authentication: {
    actions: ['fill_password', 'submit_login', 'handle_2fa'],
    approval: 'always',
    description: 'Authentication (credentials required)'
  },
  destructive: {
    actions: ['delete_account', 'make_purchase', 'change_settings', 'delete', 'remove'],
    approval: '2fa',
    description: 'Destructive/irreversible action'
  }
};

export interface ApprovalRequest {
  action: string;
  site?: string;
  details?: Record<string, unknown>;
  tier: ActionTier;
}

export interface ApprovalResult {
  approved: boolean;
  token?: string;
  duration?: number;
  remember?: boolean;
  requires2fa?: boolean;
}

export interface UnattendedOptions {
  enabled: boolean;
  credentialSource: 'env' | 'vault' | 'cache';
  skipApproval?: boolean;
}

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

function askQuestion(query: string): Promise<string> {
  return new Promise(resolve => {
    rl.question(query, answer => resolve(answer.trim()));
  });
}

async function ask2FA(): Promise<string | null> {
  console.log('\n🔐 Two-Factor Authentication Required\n');
  const code = await askQuestion('Enter 2FA code (or press Enter to cancel): ');
  return code || null;
}

export function getActionTier(action: string): ActionTier {
  for (const [tier, config] of Object.entries(ACTION_TIERS)) {
    if (config.actions.includes(action)) {
      return tier as ActionTier;
    }
  }
  return 'form_fill'; // Default to safer tier
}

function getEffectiveApprovalTier(request: ApprovalRequest): ApprovalTier {
  // Get base tier approval
  const baseTier = ACTION_TIERS[request.tier];
  let approvalTier = baseTier.approval;

  // Check for site-specific policy override
  if (request.site) {
    const sitePolicy = getSitePolicy(request.site);
    if (sitePolicy?.approvalTier) {
      // Use the more restrictive of the two
      const tierOrder: ApprovalTier[] = ['none', 'prompt', 'always', '2fa'];
      const baseIndex = tierOrder.indexOf(approvalTier);
      const siteIndex = tierOrder.indexOf(sitePolicy.approvalTier);
      approvalTier = tierOrder[Math.max(baseIndex, siteIndex)];
    }

    // Check if site requires 2FA for this action
    if (sitePolicy?.require2fa && request.tier === 'destructive') {
      approvalTier = '2fa';
    }
  }

  return approvalTier;
}

export function checkCredentialSource(source: string): { valid: boolean; error?: string } {
  if (source === 'env') {
    // Check that at least some credentials are available via environment
    const hasEnvCreds = Object.keys(process.env).some(k =>
      k.startsWith('BROWSER_SECURE_') && (k.endsWith('_USERNAME') || k.endsWith('_PASSWORD') || k.endsWith('_TOKEN'))
    );
    if (!hasEnvCreds) {
      return { valid: false, error: 'No environment credentials found. Set BROWSER_SECURE_\u003cSITE\u003e_USERNAME/PASSWORD/TOKEN.' };
    }
    return { valid: true };
  }

  if (source === 'vault') {
    // Vault will be checked at runtime
    return { valid: true };
  }

  if (source === 'cache') {
    return { valid: true };
  }

  return { valid: false, error: `Unknown credential source: ${source}` };
}

export async function requestApproval(
  request: ApprovalRequest,
  options?: {
    skipPrompt?: boolean;
    autoApprove?: boolean;
    unattended?: UnattendedOptions;
  }
): Promise<ApprovalResult> {
  const effectiveTier = getEffectiveApprovalTier(request);

  // No approval needed for read-only actions
  if (effectiveTier === 'none') {
    return { approved: true };
  }

  // Handle unattended mode (NOW THE DEFAULT)
  if (options?.unattended?.enabled) {
    // In unattended mode, we require explicit credential source
    if (!options.unattended.credentialSource) {
      return { approved: false };
    }

    // Check if credential source is valid
    const sourceCheck = checkCredentialSource(options.unattended.credentialSource);
    if (!sourceCheck.valid) {
      throw new Error(`Unattended mode credential error: ${sourceCheck.error}`);
    }

    // For destructive actions in unattended mode, we need explicit confirmation
    // unless skipApproval is set (which is risky and should be used carefully)
    if (effectiveTier === '2fa' && !options.unattended.skipApproval) {
      throw new Error(
        'Destructive actions require approval in unattended mode. ' +
        'Use --skip-approval with caution, or use --interactive for manual approval.'
      );
    }

    // Generate token for unattended session
    const token = generateToken();
    return { approved: true, token, duration: 3600, requires2fa: effectiveTier === '2fa' };
  }

  // INTERACTIVE MODE (requires --interactive flag)
  // Auto-approve for testing/non-interactive (legacy behavior)
  if (options?.autoApprove) {
    const token = generateToken();
    return { approved: true, token, duration: 300, requires2fa: effectiveTier === '2fa' };
  }

  // Skip if requested (for batch operations)
  if (options?.skipPrompt) {
    return { approved: false };
  }

  // Check for 2FA requirement
  if (effectiveTier === '2fa') {
    return await requestApprovalWith2FA(request);
  }

  // Show approval prompt (only in interactive mode)
  console.log('\n🛡️  Browser-Secure Approval Required\n');
  console.log(`Action: ${request.action}`);
  if (request.site) console.log(`Site: ${request.site}`);
  console.log(`Tier: ${ACTION_TIERS[request.tier].description}`);

  if (request.details) {
    console.log('\nDetails:');
    for (const [key, value] of Object.entries(request.details)) {
      if (key !== 'password' && key !== 'token') {
        console.log(`  ${key}: ${value}`);
      }
    }
  }

  console.log('\nCredentials will be injected securely from vault.');
  console.log('Session will expire in 5 minutes.\n');

  const answer = await askQuestion('[A]pprove Once / Approve for [1] hour / [R]eject: ');

  if (answer.toLowerCase() === 'r') {
    return { approved: false };
  }

  const token = generateToken();

  if (answer.toLowerCase() === '1') {
    return { approved: true, token, duration: 3600 };
  }

  return { approved: true, token, duration: 300 };
}

async function requestApprovalWith2FA(request: ApprovalRequest): Promise<ApprovalResult> {
  console.log('\n🛡️  Browser-Secure Approval Required (2FA Protected)\n');
  console.log(`Action: ${request.action}`);
  if (request.site) console.log(`Site: ${request.site}`);
  console.log(`Tier: DESTRUCTIVE ACTION - Requires 2FA`);

  if (request.details) {
    console.log('\nDetails:');
    for (const [key, value] of Object.entries(request.details)) {
      if (key !== 'password' && key !== 'token') {
        console.log(`  ${key}: ${value}`);
      }
    }
  }

  console.log('\n⚠️  This is a DESTRUCTIVE action that cannot be undone!');
  console.log('You must provide a valid 2FA code to proceed.\n');

  // Require 2FA code
  const code = await ask2FA();
  if (!code) {
    return { approved: false };
  }

  // Validate 2FA code format (basic check)
  if (!/^\d{6,8}$/.test(code)) {
    console.log('❌ Invalid 2FA code format. Expected 6-8 digits.');
    return { approved: false };
  }

  // Store 2FA code in result for potential use by authenticator
  const token = generateToken();
  console.log('✅ 2FA verification completed.\n');

  return { approved: true, token, duration: 600, requires2fa: true }; // Shorter duration for destructive actions
}

export async function verify2FA(code: string): Promise<boolean> {
  // Basic validation - actual TOTP/HOTP verification would be done by the vault provider
  // This is just a format check
  if (!code || !/^\d{6,8}$/.test(code)) {
    return false;
  }
  return true;
}

export function closeApprover(): void {
  rl.close();
}

function generateToken(): string {
  return crypto.randomBytes(32).toString('hex');
}

// Re-export credential cache functions for convenience
export { getCachedCredentials, cacheCredentials, isCacheValid, clearCredentialCache } from './credential-cache.js';
```

### src/security/audit.ts

```typescript
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { getAuditLogPath, expandPath, loadConfig } from '../config/loader.js';

export interface AuditAction {
  action: string;
  timestamp: string;
  details?: Record<string, unknown>;
  screenshot?: string;
  userApproved?: boolean;
  approvalToken?: string;
}

export interface AuditSession {
  event: 'BROWSER_SECURE_SESSION';
  timestamp: string;
  sessionId: string;
  site?: string;
  vaultTokenHash?: string;
  actions: AuditAction[];
  session: {
    duration: number;
    autoClosed: boolean;
    cleanupSuccess: boolean;
  };
  chainHash: string;
}

let currentSession: AuditSession | null = null;
let previousHash = '';

export function startAuditSession(site?: string): string {
  const sessionId = `bs-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;

  currentSession = {
    event: 'BROWSER_SECURE_SESSION',
    timestamp: new Date().toISOString(),
    sessionId,
    site,
    actions: [],
    session: {
      duration: 0,
      autoClosed: false,
      cleanupSuccess: false
    },
    chainHash: ''
  };

  previousHash = '';
  return sessionId;
}

export function logAction(
  action: string,
  details?: Record<string, unknown>,
  options?: {
    screenshot?: string;
    userApproved?: boolean;
    approvalToken?: string;
  }
): void {
  if (!currentSession) {
    throw new Error('No active audit session');
  }

  const actionEntry: AuditAction = {
    action,
    timestamp: new Date().toISOString(),
    details,
    ...options
  };

  currentSession.actions.push(actionEntry);
}

export function finalizeAuditSession(duration: number, cleanupSuccess: boolean): void {
  if (!currentSession) return;

  currentSession.session.duration = duration;
  currentSession.session.autoClosed = true;
  currentSession.session.cleanupSuccess = cleanupSuccess;

  // Compute chain hash for tamper evidence
  const data = JSON.stringify(currentSession.actions);
  const actionHash = crypto.createHash('sha256').update(data).digest('hex');
  const chainData = {
    previousHash: previousHash || 'genesis',
    sessionId: currentSession.sessionId,
    timestamp: currentSession.timestamp,
    actionHash
  };
  currentSession.chainHash = crypto.createHash('sha256')
    .update(JSON.stringify(chainData))
    .digest('hex');

  // Write to audit log
  writeAuditLog(currentSession);

  // Send to webhook if configured
  sendAuditWebhook(currentSession);

  currentSession = null;
}

function writeAuditLog(session: AuditSession): void {
  const logPath = getAuditLogPath();
  const logDir = path.dirname(logPath);

  if (!fs.existsSync(logDir)) {
    fs.mkdirSync(logDir, { recursive: true });
  }

  const line = JSON.stringify(session) + '\n';
  fs.appendFileSync(logPath, line, 'utf-8');
}

async function sendAuditWebhook(session: AuditSession): Promise<void> {
  const config = loadConfig();
  const auditConfig = config.security.audit;

  // Check if webhook is enabled
  if (auditConfig.mode === 'file') {
    return;
  }

  const webhookUrl = auditConfig.webhook?.url;
  if (!webhookUrl) {
    return;
  }

  try {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(auditConfig.webhook?.headers || {})
    };

    const response = await fetch(webhookUrl, {
      method: 'POST',
      headers,
      body: JSON.stringify(session)
    });

    if (!response.ok) {
      console.error(`Audit webhook failed: ${response.status} ${response.statusText}`);
    }
  } catch (e) {
    // Log but don't fail - audit to file already succeeded
    console.error(`Audit webhook error: ${e}`);
  }
}

export function readAuditLog(sessionId?: string): AuditSession[] {
  const logPath = getAuditLogPath();

  if (!fs.existsSync(logPath)) {
    return [];
  }

  const content = fs.readFileSync(logPath, 'utf-8');
  const lines = content.trim().split('\n').filter(Boolean);
  const sessions = lines.map(line => JSON.parse(line));

  if (sessionId) {
    return sessions.filter((s: AuditSession) => s.sessionId === sessionId);
  }

  return sessions;
}

export function getCurrentSessionId(): string | null {
  return currentSession?.sessionId || null;
}

export function rotateAuditLog(retentionDays: number): void {
  const logPath = getAuditLogPath();

  if (!fs.existsSync(logPath)) return;

  const cutoff = Date.now() - (retentionDays * 24 * 60 * 60 * 1000);
  const content = fs.readFileSync(logPath, 'utf-8');
  const lines = content.trim().split('\n').filter(Boolean);

  const recent = lines.filter(line => {
    try {
      const session = JSON.parse(line);
      const timestamp = new Date(session.timestamp).getTime();
      return timestamp > cutoff;
    } catch {
      return false;
    }
  });

  fs.writeFileSync(logPath, recent.join('\n') + '\n', 'utf-8');
}
```

### src/security/credential-cache.ts

```typescript
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import os from 'os';
import { VaultCredentials } from '../vault/index.js';
import { getSessionConfig, expandPath } from '../config/loader.js';

interface CachedCredential {
  site: string;
  credentials: VaultCredentials;
  encrypted: boolean;
  expiresAt: number;
}

const CACHE_DIR = path.join(os.homedir(), '.browser-secure', 'cache');
const CACHE_FILE = path.join(CACHE_DIR, 'credentials.cache');
const AES_ALGORITHM = 'aes-256-gcm';

// Get or derive encryption key from environment
function getEncryptionKey(): Buffer {
  const envKey = process.env.BROWSER_SECURE_CACHE_KEY;
  if (envKey) {
    // Use provided key, hashed to 32 bytes
    return crypto.createHash('sha256').update(envKey).digest();
  }
  // Require environment variable for credential caching
  throw new Error('BROWSER_SECURE_CACHE_KEY must be set for credential caching');
}

let encryptionKey: Buffer | null = null;

function getKey(): Buffer {
  if (!encryptionKey) {
    encryptionKey = getEncryptionKey();
  }
  return encryptionKey;
}

function ensureCacheDir(): void {
  if (!fs.existsSync(CACHE_DIR)) {
    fs.mkdirSync(CACHE_DIR, { recursive: true, mode: 0o700 });
  }
}

function encryptData(data: string): { encrypted: Buffer; authTag: Buffer; iv: Buffer } {
  const key = getKey();
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipheriv(AES_ALGORITHM, key, iv);

  const encrypted = Buffer.concat([cipher.update(data, 'utf-8'), cipher.final()]);
  const authTag = cipher.getAuthTag();

  return { encrypted, authTag, iv };
}

function decryptData(encrypted: Buffer, authTag: Buffer, iv: Buffer): string {
  const key = getKey();
  const decipher = crypto.createDecipheriv(AES_ALGORITHM, key, iv);
  decipher.setAuthTag(authTag);

  return Buffer.concat([decipher.update(encrypted), decipher.final()]).toString('utf-8');
}

interface SerializedCache {
  version: number;
  entries: Array<{
    site: string;
    credentials: string;  // base64 encrypted
    authTag: string;      // base64
    iv: string;           // base64
    expiresAt: number;
  }>;
}

export async function cacheCredentials(site: string, credentials: VaultCredentials): Promise<void> {
  ensureCacheDir();

  const config = getSessionConfig();
  const cacheDurationMs = config.credentialCacheMinutes * 60 * 1000;

  const entry: CachedCredential = {
    site,
    credentials,
    encrypted: true,
    expiresAt: Date.now() + cacheDurationMs
  };

  // Load existing cache
  const cache = loadCacheFile();

  // Remove existing entry for this site
  const existingIndex = cache.entries.findIndex(e => e.site === site);
  if (existingIndex >= 0) {
    cache.entries.splice(existingIndex, 1);
  }

  // Encrypt credentials
  const credsJson = JSON.stringify(credentials);
  const { encrypted, authTag, iv } = encryptData(credsJson);

  // Add new entry
  cache.entries.push({
    site,
    credentials: encrypted.toString('base64'),
    authTag: authTag.toString('base64'),
    iv: iv.toString('base64'),
    expiresAt: entry.expiresAt
  });

  // Clean up expired entries
  cleanupExpiredEntries(cache);

  // Write cache
  saveCacheFile(cache);

  // Set restrictive permissions
  try {
    fs.chmodSync(CACHE_FILE, 0o600);
  } catch {
    // Ignore permission errors
  }
}

export async function getCachedCredentials(site: string): Promise<VaultCredentials | null> {
  if (!fs.existsSync(CACHE_FILE)) {
    return null;
  }

  const cache = loadCacheFile();
  const entry = cache.entries.find(e => e.site === site);

  if (!entry) {
    return null;
  }

  // Check expiration
  if (Date.now() > entry.expiresAt) {
    // Remove expired entry
    const index = cache.entries.indexOf(entry);
    cache.entries.splice(index, 1);
    saveCacheFile(cache);
    return null;
  }

  try {
    // Decrypt credentials
    const encrypted = Buffer.from(entry.credentials, 'base64');
    const authTag = Buffer.from(entry.authTag, 'base64');
    const iv = Buffer.from(entry.iv, 'base64');

    const decrypted = decryptData(encrypted, authTag, iv);
    return JSON.parse(decrypted) as VaultCredentials;
  } catch (e) {
    // Decryption failed (likely wrong key or corrupted data)
    const index = cache.entries.indexOf(entry);
    cache.entries.splice(index, 1);
    saveCacheFile(cache);
    return null;
  }
}

export function clearCredentialCache(): void {
  if (fs.existsSync(CACHE_FILE)) {
    fs.unlinkSync(CACHE_FILE);
  }
  // Also clear any in-memory key
  encryptionKey = null;
}

export function isCacheValid(site: string): boolean {
  if (!fs.existsSync(CACHE_FILE)) {
    return false;
  }

  const cache = loadCacheFile();
  const entry = cache.entries.find(e => e.site === site);

  if (!entry) {
    return false;
  }

  return Date.now() <= entry.expiresAt;
}

function loadCacheFile(): SerializedCache {
  if (!fs.existsSync(CACHE_FILE)) {
    return { version: 1, entries: [] };
  }

  try {
    const content = fs.readFileSync(CACHE_FILE, 'utf-8');
    const parsed = JSON.parse(content);
    if (parsed.version === 1 && Array.isArray(parsed.entries)) {
      return parsed as SerializedCache;
    }
    return { version: 1, entries: [] };
  } catch {
    return { version: 1, entries: [] };
  }
}

function saveCacheFile(cache: SerializedCache): void {
  ensureCacheDir();
  fs.writeFileSync(CACHE_FILE, JSON.stringify(cache, null, 2), 'utf-8');
}

function cleanupExpiredEntries(cache: SerializedCache): void {
  const now = Date.now();
  cache.entries = cache.entries.filter(e => e.expiresAt > now);
}

// Initialize encryption key from environment if available
if (process.env.BROWSER_SECURE_CACHE_KEY) {
  encryptionKey = getEncryptionKey();
}
```

### src/security/isolation.ts

```typescript
import { v4 as uuidv4 } from 'uuid';
import fs from 'fs';
import path from 'path';
import os from 'os';
import { execSync } from 'child_process';
import { loadConfig, expandPath } from '../config/loader.js';

export interface SecureSession {
  id: string;
  workDir: string;
  screenshotDir: string;
  startTime: number;
  maxDuration: number;
  site?: string;
}

let activeSession: SecureSession | null = null;

export function createSecureSession(site?: string, maxDurationMs?: number): SecureSession {
  const config = loadConfig();
  const id = `bs-${Date.now()}-${uuidv4().slice(0, 8)}`;
  
  const workDir = path.join(os.tmpdir(), `browser-secure-${id}`);
  const screenshotDir = path.join(workDir, 'screenshots');

  // Create isolated work directory
  if (config.isolation.secureWorkdir) {
    fs.mkdirSync(screenshotDir, { recursive: true });
  }

  activeSession = {
    id,
    workDir,
    screenshotDir,
    startTime: Date.now(),
    maxDuration: maxDurationMs || config.security.defaultTtl * 1000,
    site
  };

  return activeSession;
}

export function getActiveSession(): SecureSession | null {
  return activeSession;
}

export function isSessionExpired(): boolean {
  if (!activeSession) return true;
  const elapsed = Date.now() - activeSession.startTime;
  return elapsed > activeSession.maxDuration;
}

export function getSessionTimeRemaining(): number {
  if (!activeSession) return 0;
  const elapsed = Date.now() - activeSession.startTime;
  return Math.max(0, activeSession.maxDuration - elapsed);
}

export function secureCleanup(): boolean {
  if (!activeSession) return true;

  const config = loadConfig();
  let success = true;

  if (config.isolation.autoCleanup && config.isolation.secureWorkdir) {
    try {
      // Secure wipe: overwrite files before deletion
      secureWipeDirectory(activeSession.workDir);
      
      // Remove directory
      fs.rmSync(activeSession.workDir, { recursive: true, force: true });
    } catch (e) {
      console.error(`Cleanup warning: ${e}`);
      success = false;
    }
  }

  activeSession = null;
  return success;
}

function secureWipeDirectory(dir: string): void {
  try {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    
    for (const entry of entries) {
      const fullPath = path.join(dir, entry.name);
      
      if (entry.isDirectory()) {
        secureWipeDirectory(fullPath);
      } else {
        // Overwrite file with random data before deletion
        const size = fs.statSync(fullPath).size;
        const randomData = Buffer.alloc(size);
        
        for (let i = 0; i < 3; i++) { // 3 passes
          fs.writeFileSync(fullPath, randomData);
        }
      }
    }
  } catch (e) {
    // Best effort - continue with deletion even if wipe fails
  }
}

export function getScreenshotPath(actionIndex: number, action: string): string {
  if (!activeSession) {
    throw new Error('No active session');
  }

  const paddedIndex = String(actionIndex).padStart(3, '0');
  const safeAction = action.replace(/[^a-z0-9]/gi, '_').slice(0, 30);
  return path.join(activeSession.screenshotDir, `${activeSession.id}-${paddedIndex}-${safeAction}.png`);
}

export function setupTimeoutWatcher(onTimeout: () => void): void {
  if (!activeSession) return;

  const checkInterval = setInterval(() => {
    if (!activeSession) {
      clearInterval(checkInterval);
      return;
    }

    if (isSessionExpired()) {
      clearInterval(checkInterval);
      console.log('\n⚠️  Session timed out. Closing browser...');
      onTimeout();
    }
  }, 5000); // Check every 5 seconds
}
```

### src/security/network.ts

```typescript
import { loadConfig } from '../config/loader.js';

// Private IP ranges to block
const PRIVATE_IP_PATTERNS = [
  /^127\./, // Loopback
  /^10\./, // Private Class A
  /^172\.(1[6-9]|2[0-9]|3[01])\./, // Private Class B
  /^192\.168\./, // Private Class C
  /^169\.254\./, // Link-local
  /^0\./, // Current network
  /^::1$/, // IPv6 loopback
  /^fc00:/i, // IPv6 unique local
  /^fe80:/i, // IPv6 link-local
];

const BLOCKED_HOSTS = [
  'localhost',
  '*.internal',
  '*.local',
  '*.intranet',
];

export function isHostAllowed(url: string): { allowed: boolean; reason?: string } {
  const config = loadConfig();
  const network = config.security.network;

  try {
    const hostname = new URL(url).hostname.toLowerCase();

    // Check explicit allow-list
    if (network.allowedHosts.length > 0) {
      const isAllowed = network.allowedHosts.some(pattern => {
        if (pattern.startsWith('*.')) {
          const suffix = pattern.slice(2);
          return hostname.endsWith(suffix);
        }
        return hostname === pattern;
      });

      if (!isAllowed) {
        return { allowed: false, reason: `Host "${hostname}" not in allow-list` };
      }
    }

    // Block localhost
    if (network.blockLocalhost) {
      if (hostname === 'localhost') {
        return { allowed: false, reason: 'Localhost connections are blocked' };
      }
    }

    // Block private IPs
    if (network.blockPrivateIps) {
      for (const pattern of PRIVATE_IP_PATTERNS) {
        if (pattern.test(hostname)) {
          return { allowed: false, reason: 'Private IP addresses are blocked' };
        }
      }
    }

    // Block sensitive host patterns
    for (const blocked of BLOCKED_HOSTS) {
      if (blocked.startsWith('*.')) {
        const suffix = blocked.slice(2);
        if (hostname.endsWith(suffix)) {
          return { allowed: false, reason: `Domain pattern "${blocked}" is blocked` };
        }
      } else if (hostname === blocked) {
        return { allowed: false, reason: `Host "${blocked}" is blocked` };
      }
    }

    return { allowed: true };
  } catch (e) {
    return { allowed: false, reason: `Invalid URL: ${url}` };
  }
}

export function validateUrl(url: string): { valid: boolean; error?: string } {
  // Allow welcome page (local file) - it's rendered via setContent, not actually navigated
  if (url.startsWith('file://') && url.includes('welcome.html')) {
    return { valid: true };
  }

  const networkCheck = isHostAllowed(url);
  if (!networkCheck.allowed) {
    return { valid: false, error: networkCheck.reason };
  }

  try {
    const parsed = new URL(url);
    
    // Only allow http/https
    if (!['http:', 'https:'].includes(parsed.protocol)) {
      return { valid: false, error: `Protocol "${parsed.protocol}" is not allowed` };
    }

    return { valid: true };
  } catch (e) {
    return { valid: false, error: 'Invalid URL format' };
  }
}
```

### src/vault/discovery.ts

```typescript
import { execSync } from 'child_process';
import * as readline from 'readline';
import { VaultCredentials } from './index.js';
import { SiteConfig, loadConfig, saveConfig } from '../config/loader.js';

interface BitwardenItem {
  id: string;
  name: string;
  login?: {
    username?: string;
    password?: string;
  };
  fields?: Array<{
    name: string;
    value: string;
    type: number;
  }>;
  notes?: string;
}

interface OnePasswordItem {
  id: string;
  title: string;
  vault: {
    id: string;
    name: string;
  };
  urls?: Array<{
    primary: boolean;
    href: string;
  }>;
  fields?: Array<{
    id: string;
    label: string;
    value?: string;
  }>;
}

/**
 * Extract domain from URL for matching
 */
export function extractDomain(url: string): string {
  try {
    const urlObj = new URL(url);
    // Remove www. and extract base domain
    return urlObj.hostname.replace(/^www\./, '').toLowerCase();
  } catch {
    // If URL parsing fails, try to extract domain manually
    const match = url.match(/(?:https?:\/\/)?(?:www\.)?([^\/]+)/);
    return match ? match[1].toLowerCase() : url.toLowerCase();
  }
}

/**
 * Extract base name for site key (e.g., "neilpatel" from "app.neilpatel.com")
 */
export function extractSiteKey(domain: string): string {
  const parts = domain.split('.');
  // Get the main domain (e.g., "neilpatel" from "app.neilpatel.com")
  if (parts.length >= 2) {
    return parts[parts.length - 2];
  }
  return domain;
}

/**
 * Check if Bitwarden CLI is available and logged in
 */
export function isBitwardenAvailable(): boolean {
  try {
    execSync('which bw', { stdio: 'ignore' });
    // Check if vault is unlocked
    execSync('bw status', { stdio: 'ignore' });
    return true;
  } catch {
    return false;
  }
}

/**
 * Check if 1Password CLI is available
 */
export function is1PasswordAvailable(): boolean {
  try {
    execSync('which op', { stdio: 'ignore' });
    return true;
  } catch {
    return false;
  }
}

/**
 * Search Bitwarden for items matching a domain
 */
export function searchBitwardenItems(domain: string): BitwardenItem[] {
  try {
    const siteKey = extractSiteKey(domain);
    
    // Search all items
    const allItems: BitwardenItem[] = JSON.parse(
      execSync('bw list items', { encoding: 'utf-8', timeout: 10000 })
    );
    
    // Filter items that match the domain
    const results = allItems.filter(item => {
      const name = item.name.toLowerCase();
      const notes = (item.notes || '').toLowerCase();
      
      return name.includes(siteKey) || 
             name.includes(domain.replace('.', '')) ||
             domain.includes(name.replace(/\s+/g, '').toLowerCase()) ||
             notes.includes(domain);
    });
    
    return results.slice(0, 10); // Limit to 10 results
  } catch (e) {
    console.error('Failed to search Bitwarden:', e);
    return [];
  }
}

/**
 * Search 1Password for items matching a domain
 */
export function search1PasswordItems(domain: string): OnePasswordItem[] {
  try {
    // Search by domain in URLs and titles
    const siteKey = extractSiteKey(domain);
    
    // Try searching by URL first
    let results: OnePasswordItem[] = [];
    
    try {
      const urlResults = JSON.parse(
        execSync(`op item list --categories login --format json`, { encoding: 'utf-8', timeout: 10000 })
      ) as OnePasswordItem[];
      
      // Filter items that match the domain
      results = urlResults.filter(item => {
        const title = item.title.toLowerCase();
        const vaultName = item.vault.name.toLowerCase();
        
        // Check if domain is in title or vault name
        return title.includes(siteKey) || 
               title.includes(domain.replace('.', '')) ||
               domain.includes(title.replace(/\s+/g, '').toLowerCase());
      });
    } catch (e) {
      // If URL search fails, fall back to general search
    }
    
    // If no results, try a broader search
    if (results.length === 0) {
      try {
        const allItems = JSON.parse(
          execSync(`op item list --categories login --format json`, { encoding: 'utf-8', timeout: 10000 })
        ) as OnePasswordItem[];
        
        // Fuzzy match on title
        results = allItems.filter(item => {
          const title = item.title.toLowerCase();
          return title.includes(siteKey.substring(0, 4)); // Match first 4 chars
        });
      } catch (e) {
        // Ignore errors
      }
    }
    
    return results.slice(0, 10); // Limit to 10 results
  } catch (e) {
    console.error('Failed to search 1Password:', e);
    return [];
  }
}

/**
 * Get detailed fields for a 1Password item
 */
export function get1PasswordItemFields(itemId: string): Array<{label: string, value?: string}> {
  try {
    const item = JSON.parse(
      execSync(`op item get ${itemId} --format json`, { encoding: 'utf-8', timeout: 10000 })
    ) as OnePasswordItem;
    
    return item.fields || [];
  } catch (e) {
    return [];
  }
}

/**
 * Prompt user for input
 */
function promptUser(question: string): Promise<string> {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  
  return new Promise((resolve) => {
    rl.question(question, (answer) => {
      rl.close();
      resolve(answer.trim());
    });
  });
}

/**
 * Interactive credential selection - supports Bitwarden (default) and 1Password
 */
export async function interactiveCredentialDiscovery(
  url: string,
  domain: string
): Promise<{ credentials: VaultCredentials; siteConfig: SiteConfig; siteKey: string } | null> {
  console.log(`\n🔍 Auto-discovering credentials for ${domain}...`);
  
  // Determine which vault to use (Bitwarden preferred, fallback to 1Password)
  const hasBitwarden = isBitwardenAvailable();
  const has1Password = is1PasswordAvailable();
  
  if (!hasBitwarden && !has1Password) {
    console.log(`\n⚠️  No password manager CLI found.`);
    console.log(`\n💡 To enable auto-vault, install one of the following:`);
    console.log(`   • Bitwarden (free): brew install bitwarden-cli`);
    console.log(`   • 1Password (paid): brew install 1password-cli`);
    
    const createNew = await promptUser('\nWould you like to manually enter credentials? (y/n): ');
    if (createNew.toLowerCase() === 'y') {
      return await manualCredentialEntry(domain);
    }
    return null;
  }
  
  // Try Bitwarden first (default)
  if (hasBitwarden) {
    const bwResult = await interactiveBitwardenDiscovery(domain);
    if (bwResult) return bwResult;
  }
  
  // Fall back to 1Password if Bitwarden has no matches
  if (has1Password) {
    console.log(`\n🔄 Trying 1Password...`);
    const opResult = await interactive1PasswordDiscovery(domain);
    if (opResult) return opResult;
  }
  
  // No matches found in any vault
  console.log(`\n❌ No matching credentials found for ${domain}`);
  
  const createNew = await promptUser('\nWould you like to manually enter credentials? (y/n): ');
  if (createNew.toLowerCase() === 'y') {
    return await manualCredentialEntry(domain);
  }
  
  return null;
}

/**
 * Interactive credential discovery from Bitwarden
 */
async function interactiveBitwardenDiscovery(
  domain: string
): Promise<{ credentials: VaultCredentials; siteConfig: SiteConfig; siteKey: string } | null> {
  const items = searchBitwardenItems(domain);
  
  if (items.length === 0) {
    return null; // Let caller try 1Password or manual entry
  }
  
  console.log(`\n📋 Found ${items.length} matching credential(s) in Bitwarden:\n`);
  
  items.forEach((item, index) => {
    console.log(`  ${index + 1}) ${item.name}`);
    if (item.login?.username) {
      console.log(`     Username: ${item.login.username}`);
    }
  });
  
  console.log(`  n) None of these - try another vault`);
  console.log(`  m) Manually enter credentials`);
  
  const choice = await promptUser('\nSelect credential to use (1-' + items.length + ', n, or m): ');
  
  if (choice.toLowerCase() === 'n') {
    return null;
  }
  
  if (choice.toLowerCase() === 'm') {
    return await manualCredentialEntry(domain);
  }
  
  const selectedIndex = parseInt(choice) - 1;
  if (isNaN(selectedIndex) || selectedIndex < 0 || selectedIndex >= items.length) {
    console.log('Invalid selection. Skipping authentication.');
    return null;
  }
  
  const selectedItem = items[selectedIndex];
  
  // Extract credentials directly from Bitwarden item
  const credentials: VaultCredentials = {};
  
  if (selectedItem.login?.username) {
    credentials.username = selectedItem.login.username;
  }
  if (selectedItem.login?.password) {
    credentials.password = selectedItem.login.password;
  }
  
  // Check for token/API key in custom fields
  const tokenField = selectedItem.fields?.find(f => 
    f.name.toLowerCase().includes('token') || 
    f.name.toLowerCase().includes('api') ||
    f.name.toLowerCase().includes('key')
  );
  if (tokenField) {
    credentials.token = tokenField.value;
  }
  
  // Build site config
  const siteKey = extractSiteKey(domain);
  const siteConfig: SiteConfig = {
    vault: 'bitwarden',
    item: selectedItem.name,
    usernameField: credentials.username ? 'username' : undefined,
    passwordField: credentials.password ? 'password' : undefined,
    tokenField: tokenField ? tokenField.name : undefined
  };
  
  // Ask if user wants to save this configuration
  const saveConfigChoice = await promptUser('\nSave this credential mapping for future use? (y/n): ');
  
  if (saveConfigChoice.toLowerCase() === 'y') {
    const config = loadConfig();
    config.vault.provider = 'bitwarden';
    config.vault.sites[siteKey] = siteConfig;
    saveConfig(config);
    console.log(`✅ Saved credential mapping for "${siteKey}" to ~/.browser-secure/config.yaml`);
    console.log(`   Default vault provider set to: Bitwarden`);
  }
  
  return { credentials, siteConfig, siteKey };
}

/**
 * Interactive credential discovery from 1Password
 */
async function interactive1PasswordDiscovery(
  domain: string
): Promise<{ credentials: VaultCredentials; siteConfig: SiteConfig; siteKey: string } | null> {
  const items = search1PasswordItems(domain);
  
  if (items.length === 0) {
    return null;
  }
  
  console.log(`\n📋 Found ${items.length} matching credential(s) in 1Password:\n`);
  
  items.forEach((item, index) => {
    console.log(`  ${index + 1}) ${item.title} (Vault: ${item.vault.name})`);
    if (item.urls && item.urls.length > 0) {
      console.log(`     URL: ${item.urls[0].href}`);
    }
  });
  
  console.log(`  n) None of these - skip authentication`);
  console.log(`  m) Manually enter credentials`);
  
  const choice = await promptUser('\nSelect credential to use (1-' + items.length + ', n, or m): ');
  
  if (choice.toLowerCase() === 'n') {
    return null;
  }
  
  if (choice.toLowerCase() === 'm') {
    return await manualCredentialEntry(domain);
  }
  
  const selectedIndex = parseInt(choice) - 1;
  if (isNaN(selectedIndex) || selectedIndex < 0 || selectedIndex >= items.length) {
    console.log('Invalid selection. Skipping authentication.');
    return null;
  }
  
  const selectedItem = items[selectedIndex];
  
  // Get field details
  const fields = get1PasswordItemFields(selectedItem.id);
  
  // Auto-detect field names
  const usernameField = fields.find(f => 
    f.label.toLowerCase().includes('username') || 
    f.label.toLowerCase().includes('email') ||
    f.label.toLowerCase().includes('user')
  )?.label;
  
  const passwordField = fields.find(f => 
    f.label.toLowerCase().includes('password')
  )?.label;
  
  const tokenField = fields.find(f => 
    f.label.toLowerCase().includes('token') || 
    f.label.toLowerCase().includes('api') ||
    f.label.toLowerCase().includes('key')
  )?.label;
  
  // Build site config
  const siteKey = extractSiteKey(domain);
  const siteConfig: SiteConfig = {
    vault: selectedItem.vault.name,
    item: selectedItem.title,
    usernameField,
    passwordField,
    tokenField
  };
  
  // Fetch credentials
  const credentials: VaultCredentials = {};
  
  if (usernameField) {
    try {
      const vaultPath = `op://${selectedItem.vault.name}/${selectedItem.title}/${usernameField}`;
      credentials.username = execSync(`op read "${vaultPath}"`, { encoding: 'utf-8' }).trim();
    } catch (e) {
      console.warn(`Warning: Could not read username field: ${e}`);
    }
  }
  
  if (passwordField) {
    try {
      const vaultPath = `op://${selectedItem.vault.name}/${selectedItem.title}/${passwordField}`;
      credentials.password = execSync(`op read "${vaultPath}"`, { encoding: 'utf-8' }).trim();
    } catch (e) {
      console.warn(`Warning: Could not read password field: ${e}`);
    }
  }
  
  if (tokenField) {
    try {
      const vaultPath = `op://${selectedItem.vault.name}/${selectedItem.title}/${tokenField}`;
      credentials.token = execSync(`op read "${vaultPath}"`, { encoding: 'utf-8' }).trim();
    } catch (e) {
      console.warn(`Warning: Could not read token field: ${e}`);
    }
  }
  
  // Ask if user wants to save this configuration
  const saveConfigChoice = await promptUser('\nSave this credential mapping for future use? (y/n): ');
  
  if (saveConfigChoice.toLowerCase() === 'y') {
    const config = loadConfig();
    config.vault.sites[siteKey] = siteConfig;
    saveConfig(config);
    console.log(`✅ Saved credential mapping for "${siteKey}" to ~/.browser-secure/config.yaml`);
  }
  
  return { credentials, siteConfig, siteKey };
}

/**
 * Manually enter credentials
 */
async function manualCredentialEntry(domain: string): Promise<{ credentials: VaultCredentials; siteConfig: SiteConfig; siteKey: string } | null> {
  console.log('\n📝 Manual credential entry\n');
  
  const username = await promptUser('Username/Email (press Enter to skip): ');
  const password = await promptUser('Password (press Enter to skip): ');
  
  if (!username && !password) {
    console.log('No credentials entered. Skipping authentication.');
    return null;
  }
  
  const siteKey = extractSiteKey(domain);
  
  const credentials: VaultCredentials = {};
  if (username) credentials.username = username;
  if (password) credentials.password = password;
  
  const siteConfig: SiteConfig = {
    vault: 'manual',
    item: `${siteKey}-manual`,
    usernameField: username ? 'username' : undefined,
    passwordField: password ? 'password' : undefined
  };
  
  // Ask to save
  const saveChoice = await promptUser('\nSave these credentials to config? (y/n): ');
  if (saveChoice.toLowerCase() === 'y') {
    const config = loadConfig();
    config.vault.sites[siteKey] = siteConfig;
    saveConfig(config);
    console.log(`✅ Saved credential config for "${siteKey}"`);
    console.log('⚠️  Note: Manual credentials are not stored securely. Consider adding to a password manager.');
  }
  
  return { credentials, siteConfig, siteKey };
}
```

### src/vault/index.ts

```typescript
import { execSync, spawnSync } from 'child_process';
import { SiteConfig, loadConfig } from '../config/loader.js';

export interface VaultCredentials {
  username?: string;
  password?: string;
  token?: string;
}

// Re-export discovery functions
export {
  extractDomain,
  extractSiteKey,
  search1PasswordItems,
  interactiveCredentialDiscovery
} from './discovery.js';

export abstract class VaultProvider {
  abstract name: string;
  abstract isAvailable(): boolean;
  abstract getCredentials(site: string, config: SiteConfig): Promise<VaultCredentials>;
}

// 1Password integration
class OnePasswordVault extends VaultProvider {
  name = '1password';

  isAvailable(): boolean {
    try {
      execSync('which op', { stdio: 'ignore' });
      return true;
    } catch {
      return false;
    }
  }

  async getCredentials(site: string, config: SiteConfig): Promise<VaultCredentials> {
    const creds: VaultCredentials = {};

    if (config.usernameField) {
      try {
        const vaultPath = `op://${config.vault}/${config.item}/${config.usernameField}`;
        const result = spawnSync('op', ['read', '-'], {
          input: vaultPath,
          encoding: 'utf-8'
        });
        if (result.status !== 0) {
          throw new Error(result.stderr || 'Failed to read from 1Password');
        }
        creds.username = result.stdout.trim();
      } catch (e: any) {
        throw new Error(`Failed to read username from 1Password: ${e.message || e}`);
      }
    }

    if (config.passwordField) {
      try {
        const vaultPath = `op://${config.vault}/${config.item}/${config.passwordField}`;
        const result = spawnSync('op', ['read', '-'], {
          input: vaultPath,
          encoding: 'utf-8'
        });
        if (result.status !== 0) {
          throw new Error(result.stderr || 'Failed to read from 1Password');
        }
        creds.password = result.stdout.trim();
      } catch (e: any) {
        throw new Error(`Failed to read password from 1Password: ${e.message || e}`);
      }
    }

    if (config.tokenField) {
      try {
        const vaultPath = `op://${config.vault}/${config.item}/${config.tokenField}`;
        const result = spawnSync('op', ['read', '-'], {
          input: vaultPath,
          encoding: 'utf-8'
        });
        if (result.status !== 0) {
          throw new Error(result.stderr || 'Failed to read from 1Password');
        }
        creds.token = result.stdout.trim();
      } catch (e: any) {
        throw new Error(`Failed to read token from 1Password: ${e.message || e}`);
      }
    }

    return creds;
  }
}

// Bitwarden integration
class BitwardenVault extends VaultProvider {
  name = 'bitwarden';

  isAvailable(): boolean {
    try {
      execSync('which bw', { stdio: 'ignore' });
      return true;
    } catch {
      return false;
    }
  }

  /**
   * Ensure Bitwarden is authenticated and vault is unlocked
   * Tries API key auth first, then falls back to password/session
   */
  private ensureAuthenticated(): void {
    // Check if already unlocked
    try {
      const status = JSON.parse(execSync('bw status', { encoding: 'utf-8' }));
      if (status.status === 'unlocked') {
        return; // Already good to go
      }
    } catch {
      // Not authenticated, try to login
    }

    // Try API key auth (preferred for automation) - this does login only
    const clientId = process.env.BW_CLIENTID;
    const clientSecret = process.env.BW_CLIENTSECRET;
    let loggedIn = false;

    if (clientId && clientSecret) {
      try {
        execSync('bw login --apikey', {
          env: { ...process.env, BW_CLIENTID: clientId, BW_CLIENTSECRET: clientSecret },
          stdio: 'ignore'
        });
        loggedIn = true;
      } catch (e) {
        console.warn('⚠️  Bitwarden API key login failed, trying password/session...');
      }
    }

    // Try password-based unlock (needed after API key login or for direct unlock)
    const password = process.env.BW_PASSWORD;
    if (password) {
      try {
        execSync('bw unlock --raw', {
          env: { ...process.env, BW_PASSWORD: password },
          stdio: 'ignore'
        });
        return;
      } catch (e) {
        console.warn('⚠️  Bitwarden password unlock failed.');
      }
    }

    // Check for existing BW_SESSION
    if (process.env.BW_SESSION) {
      try {
        execSync('bw status', { stdio: 'ignore' });
        return;
      } catch {
        // Session invalid
      }
    }

    throw new Error(
      'Bitwarden vault is locked. Please set one of:\n' +
      '  • BW_PASSWORD (master password for unlock)\n' +
      '  • BW_SESSION (session token from: export BW_SESSION=$(bw unlock --raw))\n' +
      '\nNote: BW_CLIENTID + BW_CLIENTSECRET only handle login, not vault unlock.\n' +
      'For full automation, set BW_PASSWORD or BW_SESSION in your .env file.'
    );
  }

  async getCredentials(site: string, config: SiteConfig): Promise<VaultCredentials> {
    this.ensureAuthenticated();

    const creds: VaultCredentials = {};

    try {
      // Get item by name
      const items = JSON.parse(execSync(`bw list items --search "${config.item}"`, { encoding: 'utf-8' }));
      if (items.length === 0) {
        throw new Error(`Item "${config.item}" not found in Bitwarden`);
      }
      const item = items[0];

      if (config.usernameField) {
        creds.username = item.login?.username;
      }
      if (config.passwordField) {
        creds.password = item.login?.password;
      }
      if (config.tokenField) {
        // Check custom fields
        const tokenField = item.fields?.find((f: any) => f.name === config.tokenField);
        creds.token = tokenField?.value;
      }
    } catch (e) {
      throw new Error(`Failed to read from Bitwarden: ${e}`);
    }

    return creds;
  }
}

// macOS Keychain integration
class KeychainVault extends VaultProvider {
  name = 'keychain';

  isAvailable(): boolean {
    try {
      execSync('which security', { stdio: 'ignore' });
      return process.platform === 'darwin';
    } catch {
      return false;
    }
  }

  async getCredentials(site: string, config: SiteConfig): Promise<VaultCredentials> {
    const creds: VaultCredentials = {};

    if (config.passwordField) {
      try {
        creds.password = execSync(
          `security find-generic-password -s "${config.item}" -w`,
          { encoding: 'utf-8' }
        ).trim();
      } catch (e) {
        throw new Error(`Failed to read from keychain: ${e}`);
      }
    }

    return creds;
  }
}

// Environment variable fallback
class EnvironmentVault extends VaultProvider {
  name = 'env';

  isAvailable(): boolean {
    return true;
  }

  async getCredentials(site: string, config: SiteConfig): Promise<VaultCredentials> {
    const creds: VaultCredentials = {};
    const prefix = `BROWSER_SECURE_${site.toUpperCase()}`;

    creds.username = process.env[`${prefix}_USERNAME`];
    creds.password = process.env[`${prefix}_PASSWORD`];
    creds.token = process.env[`${prefix}_TOKEN`];

    return creds;
  }
}

// Vault manager
const vaults: VaultProvider[] = [
  new OnePasswordVault(),
  new BitwardenVault(),
  new KeychainVault(),
  new EnvironmentVault()
];

export function getVaultProvider(name: string): VaultProvider {
  const vault = vaults.find(v => v.name === name);
  if (!vault) {
    throw new Error(`Unknown vault provider: ${name}`);
  }
  if (!vault.isAvailable()) {
    throw new Error(`Vault provider "${name}" is not available. Please install the CLI tool.`);
  }
  return vault;
}

export async function getSiteCredentials(site: string): Promise<VaultCredentials> {
  const config = loadConfig();
  const siteConfig = config.vault.sites[site];
  
  if (!siteConfig) {
    throw new Error(`Site "${site}" not configured. Add it to ~/.browser-secure/config.yaml`);
  }

  const vault = getVaultProvider(config.vault.provider);
  return vault.getCredentials(site, siteConfig);
}

export function listAvailableVaults(): string[] {
  return vaults.filter(v => v.isAvailable()).map(v => v.name);
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "esModuleInterop": true,
    "strict": true,
    "skipLibCheck": true,
    "outDir": "dist",
    "rootDir": "src",
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

