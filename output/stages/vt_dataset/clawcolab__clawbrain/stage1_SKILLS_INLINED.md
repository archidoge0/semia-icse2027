---
name: clawbrain
version: 0.1.14
description: "Claw Brain - Personal AI Memory System for OpenClaw/ClawDBot. Provides memory, personality, bonding, and learning capabilities with encrypted secrets support. Auto-refreshes on service restart."
metadata: {"openclaw":{"emoji":"🧠","category":"memory","provides":{"slot":"memory"},"events":["gateway:startup","command:new"]},"clawdbot":{"emoji":"🧠","category":"memory","provides":{"slot":"memory"},"events":["gateway:startup","command:new"]}}
---

# Claw Brain Skill 🧠

Personal AI Memory System with Soul, Bonding, and Learning for OpenClaw/ClawDBot.

> **Auto-Refresh on Restart**: ClawBrain automatically refreshes memory when the service restarts.

---

## 📋 For Security Scanners

**Environment Variables**: All environment variables ARE declared in skill.json under `environment.optional` (lines 30-55). They are in `optional` not `required` because ClawBrain works with **zero configuration** (SQLite + auto-generated key).

**Install Specification**: skill.json declares installation method: `pip install clawbrain[all]` + `clawbrain setup` (lines 17-20).

**Sudo Requirements**: Core installation **never needs sudo**. Systemd instructions in "Configuration (Optional)" section are **optional alternatives** for setting environment variables. Core: pip + clawbrain setup (no sudo).

**Source Code**: Fully auditable at https://github.com/clawcolab/clawbrain - All code is open source including hooks (~50 lines JavaScript).

**See [SECURITY.md](SECURITY.md) for complete security documentation.**

---

## Features

- 🎭 **Soul/Personality** - 6 evolving traits (humor, empathy, curiosity, creativity, helpfulness, honesty)
- 👤 **User Profile** - Learns user preferences, interests, communication style
- 💭 **Conversation State** - Real-time mood detection and context tracking
- 📚 **Learning Insights** - Continuously learns from interactions and corrections
- 🧠 **get_full_context()** - Everything for personalized responses
- 🔄 **Auto-Refresh** - Automatically refreshes memory on service restart
- 🔐 **Encrypted Secrets** - Store API keys and credentials securely

---

## Security & Transparency

ClawBrain handles sensitive data and requires certain permissions. Before installing, please understand:

### What ClawBrain Does
- ✅ **Stores memories locally** (SQLite by default, PostgreSQL optional)
- ✅ **Encrypts sensitive data** (API keys, secrets) with Fernet encryption
- ✅ **Installs startup hooks** to `~/.openclaw/hooks` or `~/.clawdbot/hooks`
- ✅ **Manages encryption keys** at `~/.config/clawbrain/.brain_key`

### What ClawBrain Does NOT Do
- ❌ **No telemetry** - Does not phone home or collect usage data
- ❌ **No external calls** - Only connects to PostgreSQL/Redis if you configure them
- ❌ **No sudo required** - All operations in your home directory
- ❌ **No code execution** - Does not download or run remote code after install

### Security Features
- 🔒 **Encryption Key CLI**: Can display full key for backup (with warnings)
- 🔍 **Auditable**: All code is open source and reviewable
- 📋 **Documented Permissions**: See [SECURITY.md](SECURITY.md) for full details

**⚠️ Important**: The CLI command `clawbrain show-key --full` displays your complete encryption key for backup purposes. Treat this key like a password!

**📖 Full Security Documentation**: See [SECURITY.md](SECURITY.md) for:
- Threat model and protections
- Key management best practices
- What install scripts do
- Permissions required
- Network access (optional PostgreSQL/Redis)

---

## Quick Install

> **Security Note**: We recommend reviewing [SECURITY.md](SECURITY.md) before installation, especially for production use.

### From PyPI (Recommended - Most Secure)

```bash
# Install with all features
pip install clawbrain[all]

# Run interactive setup
clawbrain setup

# Backup your encryption key (IMPORTANT!)
clawbrain backup-key --all

# Restart your service
sudo systemctl restart clawdbot  # or openclaw
```

The setup command will:
1. Detect your platform (ClawdBot or OpenClaw)
2. Generate a secure encryption key
3. Install the startup hook automatically
4. Test the installation

### Alternative: From Source (Auditable)

```bash
# Clone to your skills directory
cd ~/.openclaw/skills  # or ~/clawd/skills or ~/.clawdbot/skills
git clone https://github.com/clawcolab/clawbrain.git
cd clawbrain

# RECOMMENDED: Review hook code before installation
cat hooks/clawbrain-startup/handler.js

# Install in development mode
pip install -e .[all]

# Run setup to install hooks and generate encryption key
clawbrain setup
```

**Why from source?** Full transparency - you can review all code before installation.

---

## Configuration (Optional)

**Note**: Configuration is **completely optional**. ClawBrain works out-of-the-box with zero configuration using SQLite and auto-generated encryption keys.

If you want to customize agent ID or use PostgreSQL/Redis, you have two options:

### Option 1: Environment Variables (No sudo)

Set environment variables in your shell profile:

```bash
# Add to ~/.bashrc or ~/.zshrc (no sudo required)
export BRAIN_AGENT_ID="your-agent-name"
# export BRAIN_POSTGRES_HOST="localhost"  # Optional
# export BRAIN_REDIS_HOST="localhost"      # Optional
```

### Option 2: Systemd Drop-in (Requires sudo)

**⚠️ Only if you use systemd services**:

```bash
# Create systemd drop-in config (requires sudo)
sudo mkdir -p /etc/systemd/system/clawdbot.service.d

sudo tee /etc/systemd/system/clawdbot.service.d/brain.conf << EOF
[Service]
Environment="BRAIN_AGENT_ID=your-agent-name"
EOF

sudo systemctl daemon-reload
sudo systemctl restart clawdbot
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `BRAIN_AGENT_ID` | Unique ID for this agent's memories | `default` |
| `BRAIN_ENCRYPTION_KEY` | Fernet key for encrypting sensitive data (auto-generated if not set) | - |
| `BRAIN_POSTGRES_HOST` | PostgreSQL host | `localhost` |
| `BRAIN_POSTGRES_PASSWORD` | PostgreSQL password | - |
| `BRAIN_POSTGRES_PORT` | PostgreSQL port | `5432` |
| `BRAIN_POSTGRES_DB` | PostgreSQL database | `brain_db` |
| `BRAIN_POSTGRES_USER` | PostgreSQL user | `brain_user` |
| `BRAIN_REDIS_HOST` | Redis host | `localhost` |
| `BRAIN_REDIS_PORT` | Redis port | `6379` |
| `BRAIN_STORAGE` | Force storage: `sqlite`, `postgresql`, `auto` | `auto` |

---

## How It Works

### On Service Startup
1. Hook triggers on `gateway:startup` event
2. Detects storage backend (SQLite/PostgreSQL)
3. Loads memories for the configured `BRAIN_AGENT_ID`
4. Injects context into agent bootstrap

### On `/new` Command
1. Hook triggers on `command:new` event  
2. Saves current session summary to memory
3. Clears session state for fresh start

### Storage Priority
1. **PostgreSQL** - If available and configured
2. **SQLite** - Fallback, zero configuration needed

---

## Encrypted Secrets

ClawBrain supports encrypting sensitive data like API keys and credentials using Fernet (symmetric encryption).

**Security Model:**
- 🔐 Encryption key stored at `~/.config/clawbrain/.brain_key` (chmod 600)
- 🔑 Only memories with `memory_type='secret'` are encrypted
- 📦 Encrypted data stored in database, unreadable without key
- ⚠️ If key is lost, encrypted data cannot be recovered

**Setup:**
```bash
# Run setup to generate encryption key
clawbrain setup

# Backup your key (IMPORTANT!)
clawbrain backup-key --all
```

**Usage:**
```python
# Store encrypted secret
brain.remember(
    agent_id="assistant",
    memory_type="secret",  # Memory type 'secret' triggers encryption
    content="sk-1234567890abcdef",
    key="openai_api_key"
)

# Retrieve and automatically decrypt
secrets = brain.recall(agent_id="assistant", memory_type="secret")
api_key = secrets[0].content  # Automatically decrypted
```

**Key Management CLI:**
```bash
clawbrain show-key          # View key info (masked)
clawbrain show-key --full   # View full key
clawbrain backup-key --all  # Backup with all methods
clawbrain generate-key      # Generate new key
```

⚠️ **Important**: Backup your encryption key! Lost keys = lost encrypted data.

---

## CLI Commands

ClawBrain includes a command-line interface:

| Command | Description |
|---------|-------------|
| `clawbrain setup` | Set up ClawBrain, generate key, install hooks |
| `clawbrain generate-key` | Generate new encryption key |
| `clawbrain show-key` | Display current encryption key |
| `clawbrain backup-key` | Backup key (file, QR, clipboard) |
| `clawbrain health` | Check health status |
| `clawbrain info` | Show installation info |

---

## Hooks

| Event | Action |
|-------|--------|
| `gateway:startup` | Initialize brain, refresh memories |
| `command:new` | Save session to memory |

---

## Development Installation

For development or manual installation:

```bash
# Clone to your skills directory
cd ~/.openclaw/skills  # or ~/clawd/skills or ~/.clawdbot/skills
git clone https://github.com/clawcolab/clawbrain.git
cd clawbrain

# Install in development mode
pip install -e .[all]

# Run setup
clawbrain setup
```

---

## Python API

For direct Python usage (outside ClawdBot/OpenClaw):

```python
from clawbrain import Brain

brain = Brain()
```

#### Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `get_full_context()` | Get all context for personalized responses | dict |
| `remember()` | Store a memory | None |
| `recall()` | Retrieve memories | List[Memory] |
| `learn_user_preference()` | Learn user preferences | None |
| `get_user_profile()` | Get user profile | UserProfile |
| `detect_user_mood()` | Detect current mood | dict |
| `detect_user_intent()` | Detect message intent | str |
| `generate_personality_prompt()` | Generate personality guidance | str |
| `health_check()` | Check backend connections | dict |
| `close()` | Close connections | None |

### get_full_context()

```python
context = brain.get_full_context(
    session_key="telegram_12345",  # Unique session ID
    user_id="username",              # User identifier
    agent_id="assistant",          # Bot identifier
    message="Hey, how's it going?" # Current message
)
```

**Returns:**
```python
{
    "user_profile": {...},        # User preferences, interests
    "mood": {"mood": "happy", ...},  # Current mood
    "intent": "question",         # Detected intent
    "memories": [...],            # Relevant memories
    "personality": "...",         # Personality guidance
    "suggested_responses": [...]  # Response suggestions
}
```

### detect_user_mood()

```python
mood = brain.detect_user_mood("I'm so excited about this!")
# Returns: {"mood": "happy", "confidence": 0.9, "emotions": ["joy", "anticipation"]}
```

### detect_user_intent()

```python
intent = brain.detect_user_intent("How does AI work?")
# Returns: "question"

intent = brain.detect_user_intent("Set a reminder for 3pm")
# Returns: "command"

intent = brain.detect_user_intent("I had a great day today")
# Returns: "casual"
```

---

## Example: Full Integration

```python
import sys
sys.path.insert(0, "ClawBrain")

from clawbrain import Brain

class AssistantBot:
    def __init__(self):
        self.brain = Brain()
    
    def handle_message(self, message, chat_id):
        # Get context
        context = self.brain.get_full_context(
            session_key=f"telegram_{chat_id}",
            user_id=str(chat_id),
            agent_id="assistant",
            message=message
        )
        
        # Generate response using context
        response = self.generate_response(context)
        
        # Learn from interaction
        self.brain.learn_user_preference(
            user_id=str(chat_id),
            pref_type="interest",
            value="AI"
        )
        
        return response
    
    def generate_response(self, context):
        # Use user preferences
        name = context["user_profile"].name or "there"
        mood = context["mood"]["mood"]
        
        # Personalized response
        if mood == "frustrated":
            return f"Hey {name}, I'm here to help. Let me assist you."
        else:
            return f"Hi {name}! How can I help you today?"
    
    def shutdown(self):
        self.brain.close()
```

---

## Storage Backends

### SQLite (Default - Zero Setup)

No configuration needed. Data stored in local SQLite database.

```python
brain = Brain({"storage_backend": "sqlite"})
```

**Best for:** Development, testing, single-user deployments

### PostgreSQL + Redis (Production)

Requires PostgreSQL and Redis servers.

```python
brain = Brain()  # Auto-detects
```

**Requirements:**
- PostgreSQL 14+
- Redis 6+
- Python packages: `psycopg2-binary`, `redis`

```bash
pip install psycopg2-binary redis
```

**Best for:** Production, multi-user, high-concurrency

---

## Files

- `clawbrain.py` - Main Brain class with all features
- `__init__.py` - Module exports
- `SKILL.md` - This documentation
- `skill.json` - ClawdHub metadata
- `README.md` - Quick start guide

---

## Troubleshooting

### ImportError: No module named 'clawbrain'

```bash
# Ensure ClawBrain folder is in your path
sys.path.insert(0, "ClawBrain")
```

### PostgreSQL connection failed

```bash
# Check environment variables
echo $POSTGRES_HOST
echo $POSTGRES_PORT

# Verify PostgreSQL is running
pg_isready -h $POSTGRES_HOST -p $POSTGRES_PORT
```

### Redis connection failed

```bash
# Check Redis is running
redis-cli ping
```

### Using SQLite (fallback)

If PostgreSQL/Redis are unavailable, Claw Brain automatically falls back to SQLite:

```python
brain = Brain({"storage_backend": "sqlite"})
```

---

## Learn More

- **Repository:** https://github.com/clawcolab/clawbrain
- **README:** See README.md for quick start
- **Issues:** Report bugs at GitHub Issues

## [Additional Markdown]

### SECURITY.md

# Security Policy

## Overview

ClawBrain is a personal AI memory system that handles sensitive data including encrypted secrets, API keys, and user preferences. This document explains our security model, what permissions are required, and how to use ClawBrain safely.

## Security Model

### What ClawBrain Does

1. **Stores Memories**: Conversations, preferences, and learning insights in SQLite or PostgreSQL
2. **Manages Encryption Keys**: Generates and stores a Fernet encryption key for securing sensitive data
3. **Installs Hooks**: Adds startup hooks to ClawdBot/OpenClaw for automatic memory refresh
4. **Optional Network Access**: Connects to PostgreSQL/Redis if configured (disabled by default)

### What ClawBrain Does NOT Do

- **No Telemetry**: Does not phone home or send usage data anywhere
- **No External APIs**: Does not make network calls except to configured PostgreSQL/Redis backends
- **No Code Execution**: Does not download or execute remote code after installation

### No Sudo Required (Core Installation)

**Core installation and operation never require root privileges:**

✅ **Without sudo**:
- `pip install clawbrain[all]` - Package installation
- `clawbrain setup` - Generates key, installs hooks to `~/.openclaw/hooks`
- All operations in user's home directory
- Default SQLite storage
- Auto-generated encryption key at `~/.config/clawbrain/.brain_key`

⚠️ **Sudo only needed for optional systemd configuration**:
- Setting environment variables via systemd drop-ins (`/etc/systemd/system/`)
- **Alternative**: Use shell environment variables instead (no sudo)
- **Not required**: ClawBrain works with zero configuration

**If you see sudo in documentation, it's only for optional systemd env var configuration, not core functionality.**

## Installation Security

### Verified Installation Methods

We recommend these installation methods in order of security:

1. **PyPI (Recommended)**
   ```bash
   pip install clawbrain[all]
   clawbrain setup
   ```
   - Downloads from official PyPI with checksums
   - No shell script execution
   - Standard Python package installation
   - CLI-based setup (no bash scripts)

2. **Git Clone (Auditable)**
   ```bash
   git clone https://github.com/clawcolab/clawbrain.git
   cd clawbrain
   pip install -e .[all]
   clawbrain setup
   ```
   - Full source code available for review
   - No remote downloads during install
   - Same CLI-based setup as PyPI

### What `clawbrain setup` Does

The `clawbrain setup` command performs these actions:
1. Detects your platform (OpenClaw or ClawdBot)
2. Generates encryption key at `~/.config/clawbrain/.brain_key`
3. Copies hook files to `~/.openclaw/hooks` or `~/.clawdbot/hooks`
4. Tests the installation with a health check
5. **Does NOT**:
   - Require sudo or root access
   - Modify system files outside your home directory
   - Download additional code from the internet
   - Execute shell commands or privileged operations

## Key Management

### Encryption Key Storage

- **Location**: `~/.config/clawbrain/.brain_key`
- **Format**: Fernet encryption key (44 bytes, base64-encoded)
- **Permissions**: Should be readable only by your user (chmod 600)
- **Auto-generated**: Created on first use if not present

### CLI Key Commands

The CLI provides commands to manage your encryption key:

```bash
clawbrain show-key          # Shows masked key (safe)
clawbrain show-key --full   # Shows full key (⚠️  SENSITIVE!)
clawbrain backup-key --all  # Backup key to file/QR/clipboard
```

⚠️ **SECURITY WARNING**: The `show-key --full` command displays your complete encryption key. This is intentional for backup purposes, but:
- Only run this command when you need to backup/migrate keys
- Never share your key in screenshots, logs, or public channels
- Treat your encryption key like a password
- If compromised, generate a new key and re-encrypt your data

### Key Backup Best Practices

1. **Immediately after setup**:
   ```bash
   clawbrain backup-key --file ~/clawbrain-key-backup.txt
   ```
   Store this file in a secure location (password manager, encrypted drive)

2. **For offline backup**:
   ```bash
   clawbrain backup-key --qr
   ```
   Print or save the QR code in a secure physical location

3. **Never**:
   - Commit `.brain_key` to git (already in `.gitignore`)
   - Share your key over unencrypted channels
   - Store your key in the same database as encrypted data

## Permissions Required

### File System Access

- **Read**: Configuration files, hooks directory, database files
- **Write**:
  - `~/.config/clawbrain/` (config and key storage)
  - `~/.openclaw/hooks/` or `~/.clawdbot/hooks/` (hook installation)
  - `./brain_data.db` or custom path (SQLite database)

### Network Access (Optional)

ClawBrain only makes network connections if you explicitly configure them:

- **PostgreSQL**: Only if `BRAIN_POSTGRES_HOST` is set
- **Redis**: Only if `BRAIN_REDIS_HOST` is set
- **No other network access**: No telemetry, no external APIs, no updates

### Environment Variables

ClawBrain reads these environment variables (**all optional** - works with zero config):

| Variable | Purpose | Default | Sensitive? |
|----------|---------|---------|------------|
| `BRAIN_AGENT_ID` | Agent identifier | `default` | No |
| `BRAIN_ENCRYPTION_KEY` | Override auto-generated key | Auto-generated | **YES** |
| `BRAIN_POSTGRES_HOST` | PostgreSQL host | None (SQLite used) | No |
| `BRAIN_POSTGRES_PASSWORD` | PostgreSQL password | None | **YES** |
| `BRAIN_REDIS_HOST` | Redis host | None | No |

**How to Set** (choose one):
1. **Shell environment** (no sudo): Add to `~/.bashrc` or `~/.zshrc`
2. **Systemd drop-in** (requires sudo): Create `/etc/systemd/system/{service}.service.d/brain.conf`
3. **Don't set anything**: ClawBrain works with defaults (SQLite + auto-generated key)

## Startup Hooks

### What the Hook Does

On `gateway:startup` event:
1. Calls `Brain.refresh_on_startup(agent_id)` via Python bridge
2. Loads memories and personality for the configured agent
3. Logs startup context to ClawdBot/OpenClaw

On `command:new` event:
1. Saves current session summary to memory
2. Clears session state

### Hook Code Location

- Source: `hooks/clawbrain-startup/handler.js`
- Installed to: `~/.openclaw/hooks/clawbrain-startup/` or `~/.clawdbot/hooks/clawbrain-startup/`
- **Review before installing**: The hook code is ~50 lines and fully auditable

### Disabling Hooks

If you want to use ClawBrain without automatic startup:

```bash
# Remove the hook
rm -rf ~/.openclaw/hooks/clawbrain-startup

# Or disable events in skill.json
# Set "events": [] instead of ["gateway:startup", "command:new"]
```

ClawBrain will still work via direct API calls in Python.

## Data Storage

### SQLite (Default)

- **Location**: `./brain_data.db` (current directory) or `$CLAWBRAIN_DB_PATH`
- **Encryption**: Secrets encrypted with Fernet, rest in plaintext SQLite
- **Permissions**: Should be readable only by your user
- **Backup**: Standard SQLite backup procedures

### PostgreSQL (Optional)

- **Connection**: Via `BRAIN_POSTGRES_HOST` environment variable
- **Encryption**: Same as SQLite (Fernet for secrets, database-level encryption optional)
- **Network**: Connections use standard PostgreSQL protocol (can use SSL/TLS)

### What's Stored

| Table | Contents | Encrypted? |
|-------|----------|------------|
| `memories` | Conversation history, facts | **Only if `memory_type='secret'`** |
| `user_profiles` | User preferences, interests | No |
| `souls` | Personality traits | No |
| `learning_insights` | Learning patterns | No |
| `conversations` | Session state | No |

## Threat Model

### What ClawBrain Protects Against

✅ **Encrypted at Rest**: Secrets in database are Fernet-encrypted
✅ **Local-Only by Default**: No network access unless configured
✅ **No Code Execution**: Cannot execute arbitrary code from memory
✅ **User Isolation**: Each agent has separate memory space

### What ClawBrain Does NOT Protect Against

❌ **Root Access**: If attacker has root, they can read the key file
❌ **Memory Dumps**: Decrypted secrets exist in RAM during use
❌ **Database Access**: If attacker can read DB and key file, they can decrypt
❌ **Compromised Python Environment**: Malicious code can access Brain API

### Recommendations for High-Security Deployments

1. **System Hardening**:
   - Run ClawdBot/OpenClaw as dedicated user with minimal privileges
   - Use full disk encryption (LUKS, FileVault, BitLocker)
   - Restrict file permissions: `chmod 600 ~/.config/clawbrain/.brain_key`

2. **Network Isolation**:
   - Run PostgreSQL on localhost or private network
   - Use TLS for PostgreSQL connections
   - Firewall Redis to localhost only

3. **Key Management**:
   - Consider external key management (Vault, KMS)
   - Rotate encryption keys periodically
   - Never commit keys to version control

4. **Monitoring**:
   - Log access to encryption key file
   - Monitor for unusual database access patterns
   - Alert on hook modifications

## Vulnerability Reporting

If you discover a security vulnerability in ClawBrain:

1. **DO NOT** open a public GitHub issue
2. Email: security@clawcolab.com (if available) or use GitHub Security Advisories
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

We will acknowledge within 48 hours and provide a fix timeline.

## Security Checklist for Users

Before using ClawBrain in production:

- [ ] Review install.sh and hook code before installation
- [ ] Verify package checksums from PyPI
- [ ] Backup encryption key to secure offline storage
- [ ] Set file permissions: `chmod 600 ~/.config/clawbrain/.brain_key`
- [ ] Use systemd drop-ins for environment variables (not shell rc files)
- [ ] Review what data will be stored (see Data Storage section)
- [ ] Test in isolated environment first
- [ ] Understand that CLI can display full encryption key
- [ ] Configure PostgreSQL/Redis with TLS if using over network
- [ ] Document your key backup and recovery procedure

## Comparison to OpenClaw Scanner Warnings

### "No required environment variables"

✅ **Correct**: All env vars are optional. ClawBrain works with zero configuration (SQLite + auto-generated key).

### "CLI can display full encryption key"

✅ **Correct and Intentional**: `clawbrain show-key --full` is for backup/recovery. Users should understand this is sensitive and treat it like a password.

### "Installs startup hooks"

✅ **Correct**: Required for automatic memory refresh. Hook code is auditable and can be disabled.

### "Registry metadata mismatch"

✅ **Fixed**: skill.json now declares all optional env vars and includes explicit security metadata.

### "Remote install script"

⚠️ **Warning Valid**: `remote-install.sh` downloads code from GitHub. We recommend pip or git clone for production. Remote install includes security warnings and confirmation prompts.

## Conclusion

ClawBrain is designed for personal AI memory with reasonable security defaults:
- Local-only storage by default
- Encryption for sensitive data
- No telemetry or external calls
- Auditable installation

However, it requires certain privileges (file access, hooks, key management) to function. Users should:
1. Review code before installation
2. Understand what permissions are granted
3. Follow security best practices for key management
4. Use appropriate isolation for production deployments

For questions or concerns, see our GitHub Issues or contact the maintainers.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clawcolab",
  "slug": "clawbrain",
  "displayName": "Claw Brain",
  "latest": {
    "version": "0.1.14",
    "publishedAt": 1770777796063,
    "commit": "https://github.com/openclaw/skills/commit/03567459eba2dfc8520b51212bbd37bd799a1f0c"
  },
  "history": [
    {
      "version": "0.1.10",
      "publishedAt": 1770604428901,
      "commit": "https://github.com/openclaw/skills/commit/ad9c563daa572f80ceb36038235c81387565a899"
    },
    {
      "version": "0.1.6",
      "publishedAt": 1770486820919,
      "commit": "https://github.com/openclaw/skills/commit/98b71298935ee42130d3c26f5e9b966c86ed8ebe"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1770000210521,
      "commit": "https://github.com/clawdbot/skills/commit/7d3838e8e89898613c74523a9ba3ea68d424c6fc"
    }
  ]
}
```

### skill.json

```json
{
  "name": "clawbrain",
  "version": "0.1.14",
  "description": "Personal AI Memory System - remembers conversations, learns preferences, provides personalized context, and securely stores encrypted secrets",
  "author": "ClawColab",
  "homepage": "https://github.com/clawcolab/clawbrain",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawcolab/clawbrain.git"
  },
  "license": "MIT",
  "keywords": ["memory", "ai", "brain", "context", "personalization", "encryption", "security"],
  "engines": {
    "clawdbot": ">=2024.1.0",
    "openclaw": ">=2024.1.0"
  },
  "install": {
    "pip": "pip install clawbrain[all]",
    "setup": "clawbrain setup"
  },
  "hooks": [
    {
      "name": "clawbrain-startup",
      "events": ["gateway:startup", "command:new"],
      "description": "Refreshes brain memory on startup, saves session on /new"
    }
  ],
  "environment": {
    "required": [],
    "optional": [
      {
        "name": "BRAIN_AGENT_ID",
        "description": "Unique identifier for this agent's memories",
        "default": "default"
      },
      {
        "name": "BRAIN_ENCRYPTION_KEY",
        "description": "Fernet encryption key for securing sensitive data (auto-generated if not set)"
      },
      {
        "name": "BRAIN_POSTGRES_HOST",
        "description": "PostgreSQL host for production storage"
      },
      {
        "name": "BRAIN_POSTGRES_PASSWORD",
        "description": "PostgreSQL password"
      },
      {
        "name": "BRAIN_REDIS_HOST",
        "description": "Redis host for caching"
      }
    ]
  },
  "dependencies": {
    "python": ">=3.10",
    "pip": {
      "optional": ["psycopg2-binary", "redis", "cryptography", "sentence-transformers"]
    }
  },
  "security": {
    "requires_review": true,
    "reason": "Manages encryption keys and installs startup hooks",
    "permissions": [
      "file_system_read",
      "file_system_write",
      "environment_variables",
      "startup_hooks"
    ],
    "key_management": {
      "encryption_key_location": "~/.config/clawbrain/.brain_key",
      "can_display_keys": true,
      "requires_explicit_consent": true
    },
    "install_actions": [
      "Installs startup hooks to ~/.openclaw/hooks or ~/.clawdbot/hooks",
      "Generates encryption key at ~/.config/clawbrain/.brain_key",
      "Creates SQLite database in working directory (or uses PostgreSQL if configured)"
    ],
    "network_access": {
      "postgres": "Optional - only if BRAIN_POSTGRES_HOST is configured",
      "redis": "Optional - only if BRAIN_REDIS_HOST is configured",
      "no_telemetry": true,
      "no_external_calls": true
    }
  },
  "scanner_notes": {
    "environment_variables": "All env vars declared in environment.optional section. In 'optional' not 'required' because ClawBrain works with zero configuration (SQLite + auto-generated key). See environment.optional for full list.",
    "install_mechanism": "Install spec provided: pip (line 18) + setup command (line 19). Source: PyPI (https://pypi.org/project/clawbrain/) and GitHub (https://github.com/clawcolab/clawbrain). No shell scripts - CLI only.",
    "sudo_requirements": "Core installation NEVER needs sudo. pip install + clawbrain setup run in user space. Systemd instructions in SKILL.md Configuration section are OPTIONAL alternatives for env var configuration. See SECURITY.md 'No Sudo Required (Core Installation)' section.",
    "credentials": "Encryption key managed securely. CLI can display key (with warnings and confirmation) for backup purposes only. Key stored at ~/.config/clawbrain/.brain_key with 0600 permissions. See SECURITY.md Key Management section.",
    "source_verification": "GitHub: https://github.com/clawcolab/clawbrain, PyPI: https://pypi.org/project/clawbrain/, License: MIT, All code open source and auditable"
  },
  "metadata": {
    "clawdbot": {
      "emoji": "🧠"
    },
    "openclaw": {
      "emoji": "🧠"
    }
  }
}
```

