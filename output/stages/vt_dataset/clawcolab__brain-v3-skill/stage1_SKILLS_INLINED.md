---
name: clawbrain
version: 0.1.10
description: "Claw Brain - Personal AI Memory System for OpenClaw/ClawDBot. Provides memory, personality, bonding, and learning capabilities with encrypted secrets support. Auto-refreshes on service restart."
metadata: {"openclaw":{"emoji":"🧠","category":"memory","provides":{"slot":"memory"},"events":["gateway:startup","command:new"]},"clawdbot":{"emoji":"🧠","category":"memory","provides":{"slot":"memory"},"events":["gateway:startup","command:new"]}}
---

# Claw Brain Skill 🧠

Personal AI Memory System with Soul, Bonding, and Learning for OpenClaw/ClawDBot.

> **Auto-Refresh on Restart**: ClawBrain automatically refreshes memory when the service restarts.

## Features

- 🎭 **Soul/Personality** - 6 evolving traits (humor, empathy, curiosity, creativity, helpfulness, honesty)
- 👤 **User Profile** - Learns user preferences, interests, communication style
- 💭 **Conversation State** - Real-time mood detection and context tracking
- 📚 **Learning Insights** - Continuously learns from interactions and corrections
- 🧠 **get_full_context()** - Everything for personalized responses
- 🔄 **Auto-Refresh** - Automatically refreshes memory on service restart
- 🔐 **Encrypted Secrets** - Store API keys and credentials securely

---

## Quick Install

### From PyPI (Recommended)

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

### Alternative: From Source

```bash
# Clone to your skills directory
cd ~/.openclaw/skills  # or ~/clawd/skills or ~/.clawdbot/skills
git clone https://github.com/clawcolab/clawbrain.git
cd clawbrain
pip install -e .[all]
clawbrain setup
```

---

## Configuration

After installation, optionally configure your agent ID:

```bash
# Create systemd drop-in config
sudo mkdir -p /etc/systemd/system/clawdbot.service.d  # or openclaw.service.d

sudo tee /etc/systemd/system/clawdbot.service.d/brain.conf << EOF
[Service]
Environment="BRAIN_AGENT_ID=your-agent-name"
# Optional: PostgreSQL (for production)
# Environment="BRAIN_POSTGRES_HOST=localhost"
# Environment="BRAIN_POSTGRES_PASSWORD=your-password"
# Optional: Redis (for caching)
# Environment="BRAIN_REDIS_HOST=localhost"
EOF

sudo systemctl daemon-reload
sudo systemctl restart clawdbot  # or openclaw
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

ClawBrain supports encrypting sensitive data like API keys and credentials.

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
./install.sh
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

### CHANGELOG.md

# Changelog

## [3.1.0] - 2026-02-07

### 🚀 PyPI Installation & CLI

ClawBrain is now available on PyPI! No more `curl | bash` - just pip install:

```bash
pip install clawbrain[all]
clawbrain setup
clawbrain backup-key --all
```

### ✨ New Features

#### Command-Line Interface (CLI)

New `clawbrain` CLI for setup and key management:

| Command | Description |
|---------|-------------|
| `clawbrain setup` | Interactive setup - generates key, installs hooks |
| `clawbrain generate-key` | Generate new encryption key |
| `clawbrain show-key` | Display current encryption key |
| `clawbrain backup-key` | Backup key (file, QR code, clipboard) |
| `clawbrain migrate-secrets` | Migrate unencrypted secrets to encrypted storage |
| `clawbrain health` | Check health status |
| `clawbrain info` | Show installation info |

#### Migration for Existing Installations

**Automatic Migration:** When encryption is enabled for the first time (new key generated), existing unencrypted secrets are automatically migrated to encrypted storage. No manual intervention required.

**Manual Migration:** If you prefer to control the migration process:

```bash
# Check for unencrypted secrets (dry run)
clawbrain migrate-secrets --dry-run

# Migrate all unencrypted secrets
clawbrain migrate-secrets
```

The `setup` command will automatically detect and notify you about unencrypted secrets.

#### Secure Key Backup Options

Multiple ways to backup your encryption key:

```bash
# Backup to file
clawbrain backup-key --output ~/my_backup.txt

# Display as QR code (scan with phone)
clawbrain backup-key --qr

# Copy to clipboard
clawbrain backup-key --clipboard

# All methods at once
clawbrain backup-key --all
```

#### Optional Dependencies

Install only what you need:

```bash
pip install clawbrain[encryption]  # Just encryption
pip install clawbrain[postgres]    # PostgreSQL support
pip install clawbrain[redis]       # Redis caching
pip install clawbrain[embeddings]  # Semantic search
pip install clawbrain[qr]          # QR code key backup
pip install clawbrain[all]         # Everything
```

### 📦 Package Improvements

- **PyPI compliant** - Proper package metadata and classifiers
- **Entry points** - `clawbrain` command available after install
- **MANIFEST.in** - All necessary files included in distribution
- **Optional dependencies** - Install only what you need

### 🔒 Security Improvements

- **Centralized key storage** - Keys stored in `~/.config/clawbrain/.brain_key`
- **Automatic key generation** - Secure keys generated during setup
- **Secure permissions** - Key files created with 0600 permissions
- **Multiple backup methods** - File, QR code, clipboard options

### 📁 New Files

- `clawbrain_cli.py` - Command-line interface module
- `MANIFEST.in` - Package manifest for distribution

### 📝 Documentation Updates

- Updated installation instructions for PyPI
- Added CLI command documentation
- Removed `curl | bash` as primary install method
- Added key backup instructions

---

## [3.0.1] - 2026-02-07

### 🔒 Security Fixes (CRITICAL)

This release addresses critical security vulnerabilities identified in v0.1.6:

#### 1. Encrypted Secrets Support ✅
- **Fixed**: Sensitive data (API keys, credentials) now properly encrypted
- Implemented Fernet symmetric encryption using `cryptography` library
- Added automatic encryption for `memory_type="secret"`
- Auto-generates secure encryption keys with restricted permissions (0600)
- Automatic decryption when retrieving encrypted memories

**Usage:**
```python
# Store encrypted secret
brain.remember(
    agent_id="assistant",
    memory_type="secret",
    content="sk-1234567890abcdef",
    key="openai_api_key"
)

# Retrieve automatically decrypts
secrets = brain.recall(agent_id="assistant", memory_type="secret")
api_key = secrets[0].content  # Decrypted
```

#### 2. Secure Installation Method ✅
- **Fixed**: Reduced supply chain attack risk
- Documentation now recommends manual git clone first
- Added security warnings to `curl | bash` installation method
- Added interactive confirmation to remote-install.sh
- Display commit hash and author for verification

**Recommended Installation:**
```bash
# Secure method (recommended)
cd ~/.openclaw/skills
git clone https://github.com/clawcolab/clawbrain.git
cd clawbrain
./install.sh
```

### 📦 New Features

- **Encryption support**: New `BRAIN_ENCRYPTION_KEY` environment variable
- **Optional dependencies**: Added cryptography as optional dependency in pyproject.toml
- **Test suite**: Added test_encryption.py for verification
- **Security documentation**: Added SECURITY_FIXES.md

### 🔧 Configuration

New environment variable:

| Variable | Description | Default |
|----------|-------------|---------|
| `BRAIN_ENCRYPTION_KEY` | Fernet key for encryption | Auto-generated |

### 📁 Files Modified

- `clawbrain.py` - Added encryption methods
- `brain/clawbrain.py` - Added encryption methods
- `README.md` - Updated installation instructions
- `SKILL.md` - Updated installation instructions
- `remote-install.sh` - Added security prompts
- `pyproject.toml` - Added optional dependencies
- `skill.json` - Updated version and environment vars

### 📁 New Files

- `SECURITY_FIXES.md` - Detailed security fix documentation
- `test_encryption.py` - Encryption functionality tests

### ⚠️ Important Notes

- **Backup encryption keys**: Lost keys = lost encrypted data
- Existing unencrypted memories remain unencrypted
- Install cryptography: `pip install cryptography`
- For production: set custom `BRAIN_ENCRYPTION_KEY`

---

## [0.1.6] - 2026-02-04

### 🚀 One-Command Install

ClawBrain is now truly plug-and-play. Install with a single command:

```bash
curl -fsSL https://raw.githubusercontent.com/clawcolab/clawbrain/main/remote-install.sh | bash
```

Then restart your service:
```bash
sudo systemctl restart clawdbot  # or openclaw
```

**That's it!** No configuration required. Works out of the box with SQLite.

---

### ✨ New Features

- **Auto-refresh on startup** - Brain automatically loads memories when service restarts
- **Session save on /new** - Saves conversation context when user starts new session
- **Native hooks support** - Works with both ClawdBot and OpenClaw
- **Auto-detection** - Detects platform, skills directory, and storage backend automatically
- **PostgreSQL datetime fix** - Properly handles datetime serialization from PostgreSQL

### 🔧 Configuration (Optional)

All configuration is optional. Set environment variables only if needed:

| Variable | Description | Default |
|----------|-------------|---------|
| `BRAIN_AGENT_ID` | Unique ID for memories | `default` |
| `BRAIN_POSTGRES_HOST` | PostgreSQL host | SQLite used |
| `BRAIN_REDIS_HOST` | Redis for caching | Disabled |

### 📁 New Files

- `install.sh` - Local installer script
- `remote-install.sh` - Curl-based remote installer
- `hooks/clawbrain-startup/` - Native hook for gateway events
- `scripts/brain_bridge.py` - Python bridge for hook→brain communication
- `scripts/migrate_agent_id.py` - Utility to migrate memories between agent IDs

### 🐛 Bug Fixes

- Fixed PostgreSQL datetime objects not serializing to JSON
- Fixed UserProfile datetime fields from PostgreSQL
- Fixed skills directory detection for different platform layouts

---

**Full Changelog**: https://github.com/clawcolab/clawbrain/compare/v0.1.5...v0.1.6

### README.md

# Claw Brain 🧠

**Personal AI Memory System for AI Agents**

A sophisticated memory and learning system that enables truly personalized AI-human communication.

## Features

- 🎭 **Soul/Personality** - 6 evolving traits (humor, empathy, curiosity, creativity, helpfulness, honesty)
- 👤 **User Profile** - Learns user preferences, interests, communication style
- 💭 **Conversation State** - Real-time mood detection and context tracking
- 📚 **Learning Insights** - Continuously learns from interactions and corrections
- 🧠 **get_full_context()** - Everything for personalized responses
- 🔐 **Encrypted Secrets** - Securely store API keys and credentials

## Installation

### From PyPI (Recommended)

```bash
# Basic installation
pip install clawbrain

# With encryption support (recommended)
pip install clawbrain[encryption]

# With all optional features
pip install clawbrain[all]
```

### Post-Installation Setup

After installation, run the setup command:

```bash
# Interactive setup (generates encryption key, installs hooks)
clawbrain setup

# Backup your encryption key (important!)
clawbrain backup-key --all
```

### For ClawdBot / OpenClaw

```bash
# Install with all features
pip install clawbrain[all]

# Run setup to install hooks
clawbrain setup

# Restart your service
sudo systemctl restart clawdbot  # or openclaw
```

The setup command will:
- Generate a secure encryption key
- Detect your platform (ClawdBot or OpenClaw)
- Install the startup hook automatically
- Test the installation

**Configure your agent ID** (optional, add to systemd service):
```bash
sudo mkdir -p /etc/systemd/system/clawdbot.service.d  # or openclaw.service.d
sudo tee /etc/systemd/system/clawdbot.service.d/brain.conf << EOF
[Service]
Environment="BRAIN_AGENT_ID=your-agent-name"
EOF
sudo systemctl daemon-reload
sudo systemctl restart clawdbot  # or openclaw
```

### For Python Projects

```bash
pip install clawbrain[encryption]
```

## Quick Start

```bash
pip install clawbrain[encryption]
```

```python
from clawbrain import Brain

brain = Brain()
context = brain.get_full_context(
    session_key="chat_123",
    user_id="user",
    agent_id="assistant",
    message="Hey, how's it going?"
)
```

## Storage Options

### Option 1: SQLite (Zero Setup) ✅ Recommended for development

```python
from clawbrain import Brain

# Automatically uses SQLite
brain = Brain({"storage_backend": "sqlite"})
```

**Requirements:** Python 3.10+, no external dependencies

**Best for:**
- Development and testing
- Single-user deployments
- Quick prototyping

---

### Option 2: PostgreSQL + Redis (Production) 🚀

```python
from clawbrain import Brain

# Auto-detects PostgreSQL and Redis
brain = Brain()
```

**Requirements:**
- PostgreSQL 14+ (port 5432)
- Redis 6+ (port 6379)
- Python packages: `psycopg2-binary`, `redis`

**Install dependencies:**
```bash
pip install psycopg2-binary redis
```

**Environment variables (optional):**
```bash
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432
export POSTGRES_DB=brain_db
export POSTGRES_USER=brain_user
export POSTGRES_PASSWORD=your_password

export REDIS_HOST=localhost
export REDIS_PORT=6379
```

**Best for:**
- Production deployments
- High-concurrency environments
- Distributed AI agents
- Multi-user platforms

---

### Auto-Detection Order

1. PostgreSQL (if available)
2. Redis (if available, used as cache)
3. SQLite (fallback)

You can also force a specific backend:
```python
brain = Brain({"storage_backend": "postgresql"})  # Force PostgreSQL
brain = Brain({"storage_backend": "sqlite"})      # Force SQLite
```
---

## Encrypted Secrets 🔐

ClawBrain supports encrypting sensitive data like API keys and credentials.

**Installation:**
```bash
pip install clawbrain[encryption]
```

**Setup:**
```bash
# Generate encryption key (done automatically during setup)
clawbrain setup

# Backup your key (IMPORTANT!)
clawbrain backup-key --all
```

**Usage:**
```python
from clawbrain import Brain

brain = Brain()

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

**Encryption Key Management:**

The encryption key is automatically generated during `clawbrain setup`. Manage it with CLI:

```bash
# View key info (masked)
clawbrain show-key

# View full key
clawbrain show-key --full

# Backup key to file
clawbrain backup-key --output ~/my_backup.txt

# Backup with QR code (requires: pip install clawbrain[qr])
clawbrain backup-key --qr

# Copy to clipboard (requires: pip install clawbrain[clipboard])
clawbrain backup-key --clipboard

# All backup methods
clawbrain backup-key --all
```

**Key Storage Locations:**
- `~/.config/clawbrain/.brain_key` (default)
- Or set via environment: `BRAIN_ENCRYPTION_KEY`

⚠️ **Important**: Backup your encryption key! Lost keys = lost encrypted data.

---

## CLI Commands

ClawBrain includes a command-line interface for setup and management:

```bash
# Setup ClawBrain (generate key, install hooks)
clawbrain setup

# Generate new encryption key
clawbrain generate-key

# Show current encryption key
clawbrain show-key --full

# Backup encryption key
clawbrain backup-key --all

# Check health status
clawbrain health

# Show installation info
clawbrain info
```

---

## Optional Dependencies

Install with specific features:

```bash
# Encryption only
pip install clawbrain[encryption]

# PostgreSQL support
pip install clawbrain[postgres]

# Redis caching
pip install clawbrain[redis]

# Semantic search
pip install clawbrain[embeddings]

# QR code key backup
pip install clawbrain[qr]

# All features
pip install clawbrain[all]
```

---

## Development Installation

### From GitHub

```bash
pip install git+https://github.com/clawcolab/clawbrain.git
```

### From Local Development

```bash
cd /path/to/clawbrain
pip install -e .
```

### For ClawDBot

```bash
# Install as skill
git clone https://github.com/clawcolab/clawbrain.git ClawBrain
```

Then in your bot:
```python
import sys
sys.path.insert(0, "ClawBrain")
from clawbrain import Brain

brain = Brain()
```

## API Reference

### Core Class

```python
from clawbrain import Brain

brain = Brain()
```

**Methods:**

| Method | Description |
|--------|-------------|
| `get_full_context()` | Get all context for personalized responses |
| `remember()` | Store a memory |
| `recall()` | Retrieve memories |
| `learn_user_preference()` | Learn user preferences |
| `get_user_profile()` | Get user profile |
| `detect_user_mood()` | Detect current mood |
| `detect_user_intent()` | Detect message intent |
| `generate_personality_prompt()` | Generate personality guidance |
| `health_check()` | Check backend connections |
| `close()` | Close connections |

### Data Classes

```python
from clawbrain import Memory, UserProfile

# Memory
memory = Memory(
    id="...",
    agent_id="assistant",
    memory_type="fact",
    key="job",
    content="User works at Walmart",
    importance=0.8
)

# User Profile
profile = UserProfile(
    user_id="user",
    name="Alex",
    interests=["AI", "crypto"],
    communication_preferences={"style": "casual"}
)
```

## Repository Structure

```
clawbrain/
├── clawbrain.py      ← Main module
├── __init__.py       ← Exports
├── SKILL.md          ← ClawDBot skill docs
├── skill.json        ← ClawdHub metadata
└── README.md         ← This file
```

## For ClawDBot

Install as a skill via ClawdHub or manually:

```bash
git clone https://github.com/clawcolab/clawbrain.git ClawBrain
```

Usage in your bot:
```python
import sys
sys.path.insert(0, "ClawBrain")
from clawbrain import Brain

brain = Brain()

# Get context for responses
context = brain.get_full_context(
    session_key=session_id,
    user_id=user_id,
    agent_id=agent_id,
    message=user_message
)
```

## License

MIT

### SECURITY_FIXES.md

# Security Fixes - Version 0.1.6 → 0.1.7

## Summary

This document outlines the security improvements made to ClawBrain to address vulnerabilities identified in the security scan.

## Issues Addressed

### 1. ✅ Unencrypted Sensitive Data Storage (CRITICAL)

**Problem:**
- The `remember()` method consistently set `content_encrypted=False`
- Sensitive data (API keys, credentials) stored in plaintext in the database
- Documentation claimed encryption but implementation was missing

**Solution:**
- Implemented Fernet symmetric encryption using `cryptography` library
- Added automatic encryption for `memory_type="secret"`
- Auto-generates and securely stores encryption keys with 0600 permissions
- Automatic decryption when retrieving encrypted memories
- Added encryption methods: `_setup_encryption()`, `_encrypt()`, `_decrypt()`

**Files Modified:**
- `clawbrain.py`
- `brain/clawbrain.py`

**Changes:**
1. Added cryptography import and availability check
2. Added `BRAIN_ENCRYPTION_KEY` configuration option
3. Implemented encryption key management (auto-generation with secure storage)
4. Modified `remember()` to encrypt content when `memory_type="secret"`
5. Modified `_row_to_memory()` to automatically decrypt encrypted content
6. Updated `Memory` dataclass usage to properly set `content_encrypted` field

**Usage Example:**
```python
from clawbrain import Brain

brain = Brain()

# Store encrypted secret
brain.remember(
    agent_id="assistant",
    memory_type="secret",
    content="sk-1234567890abcdef",
    key="openai_api_key"
)

# Retrieve automatically decrypts
secrets = brain.recall(agent_id="assistant", memory_type="secret")
api_key = secrets[0].content  # Decrypted automatically
```

### 2. ✅ Insecure Installation Method (SUPPLY CHAIN RISK)

**Problem:**
- Primary installation method was `curl | bash` from remote URL
- No verification of code before execution
- High supply chain attack risk

**Solution:**
- Reordered documentation to recommend secure manual installation first
- Added security warnings to `curl | bash` method
- Added interactive confirmation prompt to remote-install.sh
- Display commit hash and author information for transparency
- Updated documentation with security notices

**Files Modified:**
- `README.md`
- `SKILL.md`
- `remote-install.sh`

**Changes:**
1. Prioritized manual git clone in installation instructions
2. Added ⚠️ security warnings about supply chain risks
3. Added interactive confirmation before remote script execution
4. Display git commit information for verification
5. Recommend manual method for production environments

**Recommended Installation:**
```bash
# Secure manual method (recommended)
cd ~/.openclaw/skills
git clone https://github.com/clawcolab/clawbrain.git
cd clawbrain
./install.sh
```

### 3. ✅ Dependencies and Package Management

**Problem:**
- Encryption dependency not documented in package manifest
- No clear indication of optional vs required dependencies

**Solution:**
- Added optional dependencies to `pyproject.toml`
- Documented encryption requirements in README and SKILL docs

**Files Modified:**
- `pyproject.toml`

**Changes:**
```toml
[project.optional-dependencies]
encryption = ["cryptography>=41.0.0"]
embeddings = ["sentence-transformers>=2.0.0"]
postgres = ["psycopg2-binary>=2.9.0"]
redis = ["redis>=4.0.0"]
all = [
    "cryptography>=41.0.0",
    "sentence-transformers>=2.0.0",
    "psycopg2-binary>=2.9.0",
    "redis>=4.0.0"
]
```

## Installation with Encryption Support

```bash
# Install with encryption support
pip install git+https://github.com/clawcolab/clawbrain.git#egg=clawbrain[encryption]

# Install all optional dependencies
pip install git+https://github.com/clawcolab/clawbrain.git#egg=clawbrain[all]
```

## Encryption Key Management

### Auto-generated Keys
- Keys are automatically generated if `BRAIN_ENCRYPTION_KEY` is not set
- Stored at `.brain_key` (SQLite) or `~/.config/clawbrain/.brain_key`
- File permissions automatically set to 0600 (owner read/write only)

### Custom Keys
```bash
# Generate a key
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# Set as environment variable
export BRAIN_ENCRYPTION_KEY="your-generated-key-here"
```

### Important Notes
- **Backup your encryption key!** Lost keys = lost encrypted data
- Encryption keys are specific to the installation
- Moving the database requires moving the encryption key
- Key rotation is not currently supported

## Backward Compatibility

- Existing unencrypted memories remain unencrypted
- New secrets automatically use encryption
- No breaking changes to existing API
- Graceful degradation if cryptography library not installed

## Security Best Practices

1. **Always install cryptography library for production use:**
   ```bash
   pip install cryptography
   ```

2. **Set a custom encryption key for production:**
   ```bash
   export BRAIN_ENCRYPTION_KEY="your-secure-key"
   ```

3. **Use manual installation for production environments**

4. **Backup encryption keys separately from database**

5. **Use PostgreSQL for production (better security features)**

6. **Restrict file permissions on database and key files**

## Testing

To verify encryption is working:

```python
from clawbrain import Brain

brain = Brain()

# Store a secret
brain.remember(
    agent_id="test",
    memory_type="secret",
    content="test-secret-value",
    key="test_key"
)

# Verify it's encrypted in the database
# (content should be base64-encoded ciphertext)

# Retrieve and verify decryption works
secrets = brain.recall(agent_id="test", memory_type="secret")
assert secrets[0].content == "test-secret-value"
assert secrets[0].content_encrypted == True
print("✅ Encryption working correctly")
```

## Migration Guide

For existing installations with unencrypted secrets:

### Automatic Migration on Startup (Default)

When ClawBrain initializes and generates a **new** encryption key (first-time encryption setup), it automatically:

1. Detects any existing unencrypted secrets in the database
2. Encrypts them using the newly generated key
3. Updates the records with encrypted content

This happens transparently during `Brain()` initialization - no manual intervention required for agent-driven installations.

```python
# Automatic migration happens here when key is first generated
brain = Brain()  
# Logs: "Found N unencrypted secrets - auto-migrating..."
# Logs: "Auto-migration complete: N secrets encrypted"
```

### CLI Migration (Manual Control)

Use the CLI command to check or migrate unencrypted secrets:

```bash
# Check what would be migrated (dry run)
clawbrain migrate-secrets --dry-run

# Migrate all unencrypted secrets
clawbrain migrate-secrets
```

The `clawbrain setup` command will also detect and notify you about unencrypted secrets.

### Programmatic Migration

If you need to migrate programmatically:

```python
from clawbrain import Brain

brain = Brain()

# Check for unencrypted secrets
unencrypted = brain.get_unencrypted_secrets()
print(f"Found {len(unencrypted)} unencrypted secrets")

# Migrate them (dry_run=False to actually migrate)
result = brain.migrate_secrets(dry_run=False)
print(f"Migrated: {result['migrated']}, Failed: {result['failed']}")
```

### Manual Migration (Legacy)

If you need manual control:

```python
from clawbrain import Brain

brain = Brain()

# 1. Retrieve old unencrypted secret
old_secrets = brain.recall(agent_id="assistant", memory_type="api_key")

# 2. Re-store with encryption
for secret in old_secrets:
    brain.remember(
        agent_id="assistant",
        memory_type="secret",  # Changed to "secret"
        content=secret.content,
        key=secret.key
    )

# 3. Delete old unencrypted version (optional)
# Implement deletion if needed
```

## Version History

- **v0.1.6**: Original version with security vulnerabilities
- **v0.1.7**: Security fixes and PyPI packaging
  - Added encryption support for secrets
  - Updated installation to use pip (PyPI)
  - Added auto-migration for existing unencrypted secrets
  - Added `clawbrain` CLI with setup, key management, and migration commands
  - Added `get_unencrypted_secrets()` and `migrate_secrets()` API methods

## References

- [Cryptography Library](https://cryptography.io/)
- [Fernet Symmetric Encryption](https://cryptography.io/en/latest/fernet/)
- [OWASP Secure Coding Practices](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/)

### brain/README.md

# Brain Module

This folder exists for backward compatibility.

The main module is at the root level: `from clawbrain import Brain`

### brain/hooks/clawbrain-startup/HOOK.md

---
name: clawbrain-startup
description: "Refresh ClawBrain memory on startup and save sessions"
metadata:
  {
    "clawdbot":
      {
        "emoji": "🧠",
        "events": ["gateway:startup", "command:new"],
        "requires": { "files": ["scripts/brain_bridge.py"] },
        "install": [{ "id": "workspace", "kind": "workspace", "label": "ClawBrain Skill Hook" }],
      },
    "openclaw":
      {
        "emoji": "🧠",
        "events": ["gateway:startup", "command:new"],
        "requires": { "files": ["scripts/brain_bridge.py"] },
        "install": [{ "id": "workspace", "kind": "workspace", "label": "ClawBrain Skill Hook" }],
      },
  }
---

# ClawBrain Startup Hook

Refreshes the ClawBrain memory system on gateway startup and saves session context to brain on /new command.

## Events

- **gateway:startup** - Refresh brain memory on gateway startup  
- **command:new** - Save session context to brain memory

## How It Works

1. **On Gateway Startup** (`gateway:startup`):
   - Automatically refreshes brain memory
   - Loads and indexes recent memories
   - Reports memory count to logs

2. **On Session Reset** (`command:new`):
   - Saves current session summary to brain memory
   - Creates searchable memory entry for future recall

## Installation

```bash
# Copy to hooks directory
cp -r hooks/clawbrain-startup ~/clawd/hooks/

# Or install via clawdbot
clawdbot hooks install /path/to/clawbrain/hooks/clawbrain-startup
```

## Requirements

- ClawBrain skill must be installed in `~/clawd/skills/clawbrain`
- Python 3.8+ with clawbrain module accessible

## Configuration

No configuration required. The hook automatically uses the ClawBrain skill from the skills directory.

## Disabling

```bash
clawdbot hooks disable clawbrain-startup
```

Or via config:

```json
{
  "hooks": {
    "internal": {
      "entries": {
        "clawbrain-startup": { "enabled": false }
      }
    }
  }
}
```

### hooks/clawbrain-startup/HOOK.md

---
name: clawbrain-startup
description: "Refresh ClawBrain memory on startup and save sessions"
metadata:
  {
    "clawdbot":
      {
        "emoji": "🧠",
        "events": ["gateway:startup", "command:new"],
        "requires": { "files": ["scripts/brain_bridge.py"] },
        "install": [{ "id": "workspace", "kind": "workspace", "label": "ClawBrain Skill Hook" }],
      },
    "openclaw":
      {
        "emoji": "🧠",
        "events": ["gateway:startup", "command:new"],
        "requires": { "files": ["scripts/brain_bridge.py"] },
        "install": [{ "id": "workspace", "kind": "workspace", "label": "ClawBrain Skill Hook" }],
      },
  }
---

# ClawBrain Startup Hook

Refreshes the ClawBrain memory system on gateway startup and saves session context to brain on /new command.

## Events

- **gateway:startup** - Refresh brain memory on gateway startup  
- **command:new** - Save session context to brain memory

## How It Works

1. **On Gateway Startup** (`gateway:startup`):
   - Automatically refreshes brain memory
   - Loads and indexes recent memories
   - Reports memory count to logs

2. **On Session Reset** (`command:new`):
   - Saves current session summary to brain memory
   - Creates searchable memory entry for future recall

## Installation

```bash
# Copy to hooks directory
cp -r hooks/clawbrain-startup ~/clawd/hooks/

# Or install via clawdbot
clawdbot hooks install /path/to/clawbrain/hooks/clawbrain-startup
```

## Requirements

- ClawBrain skill must be installed in `~/clawd/skills/clawbrain`
- Python 3.8+ with clawbrain module accessible

## Configuration

No configuration required. The hook automatically uses the ClawBrain skill from the skills directory.

## Disabling

```bash
clawdbot hooks disable clawbrain-startup
```

Or via config:

```json
{
  "hooks": {
    "internal": {
      "entries": {
        "clawbrain-startup": { "enabled": false }
      }
    }
  }
}
```

### tests/README.md

# ClawBrain Tests

This directory contains comprehensive integration tests for ClawBrain.

## Test Files

| File | Description |
|------|-------------|
| `run_integration_tests.sh` | Main test runner script (Docker-based) |
| `run_local_tests.sh` | Run tests locally without Docker |
| `integration_test.py` | Core integration tests (12 tests) |
| `test_openclaw_container.py` | OpenClaw-specific integration test |
| `test_openclaw_integration.sh` | Real system OpenClaw restart test |
| `Dockerfile.test` | Docker image simulating OpenClaw |

## Running Tests

### Docker-based Integration Tests (Recommended)

Run the full integration test suite in a Docker container that simulates an OpenClaw environment:

```bash
# Run all tests (13 tests total)
./tests/run_integration_tests.sh

# Force rebuild the container
./tests/run_integration_tests.sh --build

# Open a shell in the container for debugging
./tests/run_integration_tests.sh --shell
```

### Local Tests

Run tests directly without Docker:

```bash
# Install test dependencies
pip install clawbrain[all]

# Run integration tests
python tests/integration_test.py

# Run encryption tests
python test_encryption.py
```

### Real OpenClaw Integration Test

If you have OpenClaw/ClawdBot installed, test the full integration:

```bash
# Run the OpenClaw restart test
./tests/test_openclaw_integration.sh

# Skip the restart prompt
./tests/test_openclaw_integration.sh --skip-restart
```

## Test Coverage

### Core Integration Tests (12 tests)

| Test | Description |
|------|-------------|
| Import | Verify ClawBrain can be imported |
| Initialization | Test Brain class initialization with SQLite |
| Remember/Recall | Test basic memory storage and retrieval |
| Encryption Available | Verify cryptography library is installed |
| Secret Encryption | Verify secrets are encrypted in database |
| Auto Migration | Test automatic migration of unencrypted secrets |
| CLI Available | Test CLI responds to --help |
| Hooks Directory | Verify hooks are properly structured |
| Brain Bridge | Verify brain_bridge.py exists |
| Multiple Agents | Test agent isolation for memories |
| Health Check | Test health_check() method |
| Get Unencrypted Secrets | Test get_unencrypted_secrets() method |

### OpenClaw Container Test (1 test, 6 steps)

| Step | Description |
|------|-------------|
| Platform Detection | Detects if running in OpenClaw or ClawdBot |
| Skill Installation | Verifies skill directory and files |
| Hook Installation | Verifies hooks are installed and valid JS |
| Brain Bridge | Verifies brain_bridge.py syntax |
| CLI Test | Verifies CLI responds |
| Brain Functionality | Tests remember/recall with encryption |

## Container Environment

The Docker container simulates:

- OpenClaw directory structure (`~/.openclaw/`)
- Skills installation (`~/.openclaw/skills/clawbrain/`)
- Hooks installation (`~/.openclaw/hooks/clawbrain-startup/`)
- Python 3.11 with all dependencies
- Node.js for hook testing

## Adding New Tests

Add new test functions to `integration_test.py`:

```python
def test_my_new_feature():
    """Test description."""
    from clawbrain import Brain
    
    # Your test code here
    assert something == expected
    log("Test passed message")
```

Then add it to the `tests` list in `main()`:

```python
tests = [
    # ... existing tests ...
    ("My New Feature", test_my_new_feature),
]
```

## Troubleshooting

### "Read-only file system" errors
The container mounts the source as read-only. Tests use temp directories for write operations.

### PostgreSQL/Redis connection errors
These are expected in the test container - it only has SQLite available.

### Key generation messages
`Generated new encryption key at...` is normal - each test creates a fresh Brain instance.


## [Inlined Source Files]

### .github/workflows/publish.yml

```yaml
name: Publish to PyPI

on:
  release:
    types: [published]
  workflow_dispatch:
    inputs:
      test_pypi:
        description: 'Publish to Test PyPI instead'
        required: false
        default: false
        type: boolean

jobs:
  build:
    name: Build distribution
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install build dependencies
        run: |
          python -m pip install --upgrade pip
          pip install build twine
      
      - name: Build package
        run: python -m build
      
      - name: Check package
        run: twine check dist/*
      
      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: dist
          path: dist/

  test:
    name: Test package
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Download artifacts
        uses: actions/download-artifact@v4
        with:
          name: dist
          path: dist/
      
      - name: Install package from wheel
        run: |
          pip install dist/*.whl
          pip install cryptography  # For encryption tests
      
      - name: Test import
        run: |
          python -c "from clawbrain import Brain, Memory; print('Import OK')"
          python -c "from clawbrain_cli import main; print('CLI OK')"
      
      - name: Test CLI
        run: clawbrain --help

  publish-test-pypi:
    name: Publish to Test PyPI
    needs: [build, test]
    runs-on: ubuntu-latest
    if: github.event_name == 'workflow_dispatch' && inputs.test_pypi
    environment:
      name: test-pypi
      url: https://test.pypi.org/project/clawbrain/
    permissions:
      id-token: write
    steps:
      - name: Download artifacts
        uses: actions/download-artifact@v4
        with:
          name: dist
          path: dist/
      
      - name: Publish to Test PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
        with:
          repository-url: https://test.pypi.org/legacy/

  publish-pypi:
    name: Publish to PyPI
    needs: [build, test]
    runs-on: ubuntu-latest
    if: github.event_name == 'release' || (github.event_name == 'workflow_dispatch' && !inputs.test_pypi)
    environment:
      name: pypi
      url: https://pypi.org/project/clawbrain/
    permissions:
      id-token: write
    steps:
      - name: Download artifacts
        uses: actions/download-artifact@v4
        with:
          name: dist
          path: dist/
      
      - name: Publish to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
```

### .github/workflows/tests.yml

```yaml
name: Tests

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    name: Test Python ${{ matrix.python-version }}
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.10', '3.11', '3.12']
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install .[all]
      
      - name: Run integration tests
        run: python tests/integration_test.py
      
      - name: Test CLI
        run: |
          clawbrain --help
          clawbrain info

  lint:
    name: Lint
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install ruff
      
      - name: Run ruff
        run: ruff check .
        continue-on-error: true  # Don't fail on lint warnings initially

  build:
    name: Build Package
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install build tools
        run: |
          python -m pip install --upgrade pip
          pip install build twine
      
      - name: Build package
        run: python -m build
      
      - name: Check package
        run: twine check dist/*
```

### __init__.py

```python
"""
Claw Brain v3 - Personal AI Memory System for AI Agents

A sophisticated memory and learning system that enables truly personalized AI-human communication.

Features:
- 🎭 Soul/Personality - Evolving personality traits
- 👤 User Profile - Learns preferences, interests, communication style
- 💭 Conversation State - Real-time mood/intent detection
- 📚 Learning Insights - Continuous improvement from interactions
- � Encrypted Secrets - Securely store API keys and credentials
- 🔄 Auto-Refresh - Automatic memory refresh on OpenClaw restart

Install: pip install clawbrain[all]
Setup:   clawbrain setup

OpenClaw/ClawdBot Integration:
    pip install clawbrain[all]
    clawbrain setup
    sudo systemctl restart clawdbot  # or openclaw
"""

__version__ = "3.1.0"
__author__ = "ClawColab"

# Core exports
from clawbrain import (
    Brain,
    Memory,
    UserProfile,
    Embedder
)

__all__ = ["Brain", "Memory", "UserProfile", "Embedder"]
```

### _meta.json

```json
{
  "owner": "clawcolab",
  "slug": "brain-v3-skill",
  "displayName": "Clawbrain",
  "latest": {
    "version": "0.1.10",
    "publishedAt": 1770604546397,
    "commit": "https://github.com/openclaw/skills/commit/a995b2e64b0dd9fd400d0846cbae812eafeca037"
  },
  "history": [
    {
      "version": "0.1.6",
      "publishedAt": 1770487188405,
      "commit": "https://github.com/openclaw/skills/commit/ccd4ab4ef040fbe01e4d9deb2e50022da31d2f3d"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1769999480924,
      "commit": "https://github.com/clawdbot/skills/commit/f8855d0f98798777f70a3863742916e89247d5e3"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769968317457,
      "commit": "https://github.com/clawdbot/skills/commit/28fc1c41de8b81583cfc74d691416d7281f3c109"
    }
  ]
}
```

### brain/__init__.py

```python
"""Claw Brain - Brain module

This package re-exports from the main clawbrain module for backward compatibility.
"""

__version__ = "0.1.10"
__author__ = "ClawColab"

# Re-export from the main module (clawbrain.py at package root)
from clawbrain import Brain, Memory, UserProfile, Embedder, get_bridge_script_path

__all__ = ["Brain", "Memory", "UserProfile", "Embedder", "get_bridge_script_path", "__version__"]
```

### brain/hooks/clawbrain-startup/handler.js

```javascript
/**
 * ClawBrain Startup Hook Handler
 *
 * Refreshes the ClawBrain memory system on gateway startup
 * and saves session context to brain on /new command.
 */
import { spawn, spawnSync } from 'node:child_process';
import path from 'node:path';
import os from 'node:os';
import fs from 'node:fs';

// Find brain_bridge.py using Python to locate the package
function findBridgeScriptViaPython() {
  try {
    const result = spawnSync('python3', ['-c', `
import sys
try:
    import clawbrain
    import os
    pkg_dir = os.path.dirname(clawbrain.__file__)
    # Check multiple possible locations
    candidates = [
        os.path.join(pkg_dir, 'scripts', 'brain_bridge.py'),
        os.path.join(os.path.dirname(pkg_dir), 'brain', 'scripts', 'brain_bridge.py'),
        os.path.join(os.path.dirname(pkg_dir), 'scripts', 'brain_bridge.py'),
    ]
    for c in candidates:
        if os.path.exists(c):
            print(c)
            sys.exit(0)
    # Fallback to package dir
    print(pkg_dir)
except Exception as e:
    print('', file=sys.stderr)
    sys.exit(1)
`], { encoding: 'utf-8', timeout: 5000 });
    
    if (result.status === 0 && result.stdout.trim()) {
      return result.stdout.trim();
    }
  } catch (e) {
    // Python not available or clawbrain not installed
  }
  return null;
}

// Find brain_bridge.py - check multiple possible locations
function findBridgeScript() {
  const home = os.homedir();
  
  // Possible locations for brain_bridge.py
  const possiblePaths = [
    // Skills directory locations (manual/git installs)
    path.join(home, 'clawd', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, 'clawd', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.openclaw', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.openclaw', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    // Pip installed locations (common paths)
    path.join(home, '.local', 'lib', 'python3.10', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.11', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.12', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.13', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    // System site-packages
    '/usr/local/lib/python3.10/site-packages/brain/scripts/brain_bridge.py',
    '/usr/local/lib/python3.11/site-packages/brain/scripts/brain_bridge.py',
    '/usr/local/lib/python3.12/site-packages/brain/scripts/brain_bridge.py',
  ];
  
  for (const p of possiblePaths) {
    if (fs.existsSync(p)) {
      return p;
    }
  }
  
  // Fallback: use Python to find it dynamically
  const pythonPath = findBridgeScriptViaPython();
  if (pythonPath && fs.existsSync(pythonPath)) {
    return pythonPath;
  }
  
  return null;
}

// Find clawbrain directory for working directory
function findClawbrainDir() {
  const bridgeScript = findBridgeScript();
  if (bridgeScript) {
    // Go up to clawbrain root (2 levels: scripts/brain_bridge.py -> scripts -> clawbrain)
    return path.dirname(path.dirname(bridgeScript));
  }
  
  const home = os.homedir();
  const possiblePaths = [
    path.join(home, 'clawd', 'skills', 'clawbrain'),
    path.join(home, '.openclaw', 'skills', 'clawbrain'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain'),
  ];
  
  for (const p of possiblePaths) {
    if (fs.existsSync(p)) {
      return p;
    }
  }
  
  return possiblePaths[0];
}

const BRIDGE_SCRIPT = findBridgeScript();
const CLAWBRAIN_DIR = findClawbrainDir();

// Agent ID from environment variable, defaults to "default"
// Set BRAIN_AGENT_ID in your service config for per-instance storage
const AGENT_ID = process.env.BRAIN_AGENT_ID || 'default';

/**
 * Execute a brain bridge command
 * @param {string} command - The command to execute
 * @param {object} args - Command arguments
 * @returns {Promise<object>} - Command result
 */
async function runBrainCommand(command, args = {}) {
  return new Promise((resolve, reject) => {
    if (!BRIDGE_SCRIPT) {
      return reject(new Error('brain_bridge.py not found. Run: pip install clawbrain[all] && clawbrain setup'));
    }
    
    const input = JSON.stringify({ command, args, config: {} });
    const proc = spawn('python3', [BRIDGE_SCRIPT], {
      cwd: CLAWBRAIN_DIR,
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    let stdout = '';
    let stderr = '';

    proc.stdout.on('data', (data) => (stdout += data.toString()));
    proc.stderr.on('data', (data) => (stderr += data.toString()));

    proc.on('close', (code) => {
      if (code !== 0) {
        console.error('[clawbrain-hook] Bridge error:', stderr);
        reject(new Error('Bridge exited with code ' + code));
        return;
      }
      try {
        resolve(JSON.parse(stdout));
      } catch (e) {
        reject(new Error('Invalid JSON: ' + stdout));
      }
    });

    proc.stdin.write(input);
    proc.stdin.end();
  });
}

/**
 * Handle gateway startup - refresh brain memory
 * @param {object} event - Gateway startup event
 */
async function handleGatewayStartup(event) {
  console.log(`[clawbrain-hook] Gateway startup detected, refreshing brain for agent "${AGENT_ID}"...`);
  try {
    const result = await runBrainCommand('refresh_on_startup', { agent_id: AGENT_ID });
    if (result.success) {
      console.log('[clawbrain-hook] Brain refreshed:', result.sync?.memories_count || 0, 'memories loaded');
    } else {
      console.error('[clawbrain-hook] Brain refresh failed:', result.error);
    }
  } catch (err) {
    console.error('[clawbrain-hook] Error refreshing brain:', err.message);
  }
}

/**
 * Handle /new command - save session to brain memory
 * @param {object} event - Command event
 */
async function handleNewCommand(event) {
  console.log(`[clawbrain-hook] /new command detected, saving session for agent "${AGENT_ID}"...`);
  const context = event.context || {};
  const sessionEntry = context.previousSessionEntry || context.sessionEntry || {};
  
  try {
    const result = await runBrainCommand('save_session', {
      agent_id: AGENT_ID,
      session_summary: sessionEntry.summary || 'Session ended by user',
      session_id: sessionEntry.sessionId || null,
    });
    if (result.success) {
      console.log('[clawbrain-hook] Session saved to brain memory');
    } else {
      console.error('[clawbrain-hook] Session save failed:', result.error);
    }
  } catch (err) {
    console.error('[clawbrain-hook] Error saving session:', err.message);
  }
}

/**
 * Main hook handler
 * @param {object} event - Hook event
 */
const clawbrainHook = async (event) => {
  // Handle gateway startup
  if (event.type === 'gateway' && event.action === 'startup') {
    await handleGatewayStartup(event);
    return;
  }

  // Handle /new command
  if (event.type === 'command' && event.action === 'new') {
    await handleNewCommand(event);
    return;
  }
};

export default clawbrainHook;
```

### brain/scripts/brain_bridge.py

```python
#!/usr/bin/env python3
"""
ClawBrain Bridge for ClawdBot Hooks

This script acts as a bridge between the JavaScript ClawdBot hook and the
Python ClawBrain module. It receives JSON commands via stdin and outputs
JSON results via stdout.

Usage (from JavaScript):
    echo '{"command": "health_check", "args": {}, "config": {...}}' | python3 brain_bridge.py

Commands:
    - health_check: Check brain connection status
    - refresh_on_startup: Refresh brain memory on startup
    - save_session: Save session to brain memory
    - recall: Search memories
    - remember: Store a memory
"""

import sys
import json
from pathlib import Path

# Add parent directory to path to import clawbrain
# Works regardless of where the skill is installed
plugin_dir = Path(__file__).parent.parent
sys.path.insert(0, str(plugin_dir))

try:
    from clawbrain import Brain
    BRAIN_AVAILABLE = True
    IMPORT_ERROR = None
except ImportError as e:
    BRAIN_AVAILABLE = False
    IMPORT_ERROR = str(e)


def main():
    """Main entry point for the bridge."""
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON input", "success": False}))
        return

    command = input_data.get("command", "")
    args = input_data.get("args", {})
    config = input_data.get("config", {})

    if not BRAIN_AVAILABLE:
        print(json.dumps({
            "error": f"Brain not available: {IMPORT_ERROR}",
            "success": False
        }))
        return

    try:
        brain = Brain()

        if command == "health_check":
            health = brain.health_check()
            print(json.dumps({
                "healthy": health.get("sqlite", False),
                "storage": "sqlite",
                "details": health,
                "success": True
            }))

        elif command == "refresh_on_startup":
            agent_id = args.get("agent_id", "main")
            result = brain.refresh_on_startup(agent_id=agent_id)
            print(json.dumps(result))

        elif command == "save_session":
            agent_id = args.get("agent_id", "main")
            summary = args.get("session_summary", "Session ended")
            session_id = args.get("session_id")
            result = brain.save_session_to_memory(
                agent_id=agent_id,
                session_summary=summary,
                session_id=session_id
            )
            print(json.dumps(result))

        elif command == "recall":
            query = args.get("query", "")
            agent_id = args.get("agent_id", "main")
            limit = args.get("limit", 5)
            memories = brain.recall(query=query, agent_id=agent_id, limit=limit)
            print(json.dumps({
                "memories": [
                    m.__dict__ if hasattr(m, "__dict__") else m
                    for m in memories
                ],
                "success": True
            }))

        elif command == "remember":
            result = brain.remember(
                content=args.get("content", ""),
                memory_type=args.get("memory_type", "conversation"),
                agent_id=args.get("agent_id", "main"),
                importance=args.get("importance", 5),
                tags=args.get("tags")
            )
            print(json.dumps({
                "memory_id": result.id if result else None,
                "success": bool(result)
            }))

        elif command == "get_startup_context":
            agent_id = args.get("agent_id", "main")
            result = brain.get_startup_context(agent_id=agent_id)
            print(json.dumps(result))

        elif command == "sync":
            agent_id = args.get("agent_id", "main")
            result = brain.sync_memories(agent_id=agent_id)
            print(json.dumps(result))

        else:
            print(json.dumps({
                "error": f"Unknown command: {command}",
                "success": False
            }))

    except Exception as e:
        print(json.dumps({"error": str(e), "success": False}))


if __name__ == "__main__":
    main()
```

### brain/scripts/migrate_agent_id.py

```python
#!/usr/bin/env python3
"""Migrate all memories to a single agent_id."""
import sqlite3
import sys

db_path = sys.argv[1] if len(sys.argv) > 1 else "brain_data.db"
new_agent_id = sys.argv[2] if len(sys.argv) > 2 else "default"

conn = sqlite3.connect(db_path)
c = conn.cursor()

# Show before
c.execute("SELECT DISTINCT agent_id, COUNT(*) FROM memories GROUP BY agent_id")
print("Before:", c.fetchall())

# Migrate
c.execute("UPDATE memories SET agent_id = ?", (new_agent_id,))
conn.commit()

# Show after
c.execute("SELECT DISTINCT agent_id, COUNT(*) FROM memories GROUP BY agent_id")
print("After:", c.fetchall())

conn.close()
print(f"Done! All memories migrated to agent_id='{new_agent_id}'")
```

### clawbrain.py

```python
#!/usr/bin/env python3
"""
Brain v3 - Personal AI Memory System with SQLite Support

Features:
- 🎭 Soul/Personality - Evolving traits
- 👤 User Profile - Learns preferences
- 💭 Conversation State - Mood/intent detection
- 📚 Learning Insights - Continuous improvement
- 🧠 get_full_context() - Everything for personalized responses
- 🔐 Encrypted Secrets - Securely store sensitive data

Supports: SQLite (default), PostgreSQL, Redis
"""

__version__ = "0.1.10"
__author__ = "ClawColab"

import os
import json
import hashlib
import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field, asdict
from pathlib import Path
from contextlib import contextmanager
from threading import Lock
import logging

logger = logging.getLogger(__name__)


def get_bridge_script_path() -> Optional[str]:
    """
    Get the path to brain_bridge.py script.
    Used by hooks to locate the bridge script at runtime.
    
    Returns:
        Path to brain_bridge.py or None if not found
    """
    pkg_dir = Path(__file__).parent
    
    # Check multiple possible locations depending on install method
    candidates = [
        # Pip installed: clawbrain.py at dist-packages/, brain at dist-packages/brain/
        pkg_dir / "brain" / "scripts" / "brain_bridge.py",
        # Development: clawbrain.py at repo root, scripts at scripts/
        pkg_dir / "scripts" / "brain_bridge.py",
        # Legacy: if clawbrain.py is inside brain package
        pkg_dir.parent / "scripts" / "brain_bridge.py",
        pkg_dir.parent / "brain" / "scripts" / "brain_bridge.py",
    ]
    
    for c in candidates:
        if c.exists():
            return str(c)
    
    return None


# Optional dependencies
EMBEDDINGS_AVAILABLE = False
try:
    from sentence_transformers import SentenceTransformer
    EMBEDDINGS_AVAILABLE = True
except ImportError:
    pass

POSTGRES_AVAILABLE = False
try:
    import psycopg2
    import psycopg2.extras
    POSTGRES_AVAILABLE = True
except ImportError:
    pass

REDIS_AVAILABLE = False
try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    pass

CRYPTO_AVAILABLE = False
try:
    from cryptography.fernet import Fernet
    CRYPTO_AVAILABLE = True
except ImportError:
    pass


@dataclass
class Memory:
    id: str
    agent_id: str
    memory_type: str
    key: str
    content: str
    content_encrypted: bool
    summary: str
    keywords: List[str]
    tags: List[str]
    importance: int
    linked_to: str
    source: str
    embedding: List[float]
    created_at: str
    updated_at: str


@dataclass
class UserProfile:
    user_id: str
    name: Optional[str] = None
    nickname: Optional[str] = None
    preferred_name: Optional[str] = None
    communication_preferences: Dict[str, Any] = field(default_factory=dict)
    interests: List[str] = field(default_factory=list)
    expertise_areas: List[str] = field(default_factory=list)
    learning_topics: List[str] = field(default_factory=list)
    timezone: Optional[str] = None
    active_hours: Dict[str, Any] = field(default_factory=dict)
    conversation_patterns: Dict[str, Any] = field(default_factory=dict)
    emotional_patterns: Dict[str, Any] = field(default_factory=dict)
    important_dates: Dict[str, Any] = field(default_factory=dict)
    life_context: Dict[str, Any] = field(default_factory=dict)
    total_interactions: int = 0
    first_interaction: Optional[str] = None
    last_interaction: Optional[str] = None
    updated_at: Optional[str] = None


DEFAULT_CONFIG = {
    "storage_backend": os.environ.get("BRAIN_STORAGE", "auto"),  # "sqlite", "postgresql", "auto"
    "sqlite_path": os.environ.get("BRAIN_SQLITE_PATH", "./brain_data.db"),
    "postgres_host": os.environ.get("BRAIN_POSTGRES_HOST", "localhost"),
    "postgres_port": int(os.environ.get("BRAIN_POSTGRES_PORT", "5432")),
    "postgres_db": os.environ.get("BRAIN_POSTGRES_DB", "brain_db"),
    "postgres_user": os.environ.get("BRAIN_POSTGRES_USER", "brain_user"),
    "postgres_password": os.environ.get("BRAIN_POSTGRES_PASSWORD", ""),
    "redis_host": os.environ.get("BRAIN_REDIS_HOST", "localhost"),
    "redis_port": int(os.environ.get("BRAIN_REDIS_PORT", "6379")),
    "redis_db": int(os.environ.get("BRAIN_REDIS_DB", "0")),
    "redis_prefix": os.environ.get("BRAIN_REDIS_PREFIX", "brain:"),
    "embedding_model": os.environ.get("BRAIN_EMBEDDING_MODEL", "all-MiniLM-L6-v2"),
    "backup_dir": os.environ.get("BRAIN_BACKUP_DIR", "./brain_backups"),
    "encryption_key": os.environ.get("BRAIN_ENCRYPTION_KEY", ""),  # Fernet key for encrypting sensitive data
}


class Brain:
    def __init__(self, config: Dict = None):
        self.config = {**DEFAULT_CONFIG, **(config or {})}
        self._lock = Lock()
        self._storage = None
        self._redis = None
        self._pg_conn = None
        self._pending_auto_migrate = False  # Flag for auto-migration
        self._embedder = Embedder(self.config["embedding_model"]) if EMBEDDINGS_AVAILABLE else None
        self._cipher = self._setup_encryption() if CRYPTO_AVAILABLE else None
        
        # Determine storage backend
        storage = self.config.get("storage_backend", "auto")
        
        if storage == "auto":
            if POSTGRES_AVAILABLE and self._try_postgres():
                self._setup_postgres()
                self._storage = "postgresql"
            else:
                self._setup_sqlite()
                self._storage = "sqlite"
        elif storage == "sqlite":
            self._setup_sqlite()
            self._storage = "sqlite"
        elif storage == "postgresql" and POSTGRES_AVAILABLE:
            self._setup_postgres()
            self._storage = "postgresql"
        else:
            self._setup_sqlite()
            self._storage = "sqlite"
        
        if REDIS_AVAILABLE and self.config.get("use_redis", True):
            self._setup_redis()
        
        self._backup_dir = Path(self.config["backup_dir"])
        self._backup_dir.mkdir(parents=True, exist_ok=True)
        
        # Auto-migrate unencrypted secrets if encryption was just enabled
        if self._pending_auto_migrate and self._cipher:
            self._run_auto_migration()
        
        logger.info(f"Brain initialized with {self._storage} storage")
    
    def _try_postgres(self) -> bool:
        if not POSTGRES_AVAILABLE:
            return False
        try:
            conn = psycopg2.connect(
                host=self.config["postgres_host"],
                port=self.config["postgres_port"],
                database=self.config["postgres_db"],
                user=self.config["postgres_user"],
                password=self.config["postgres_password"],
                connect_timeout=3
            )
            conn.close()
            return True
        except Exception as e:
            logger.warning(f"PostgreSQL not available: {e}")
            return False
    
    def _setup_sqlite(self):
        db_path = Path(self.config["sqlite_path"])
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self._sqlite_path = str(db_path)
        self._sqlite_conn = sqlite3.connect(self._sqlite_path, check_same_thread=False)
        self._sqlite_conn.row_factory = sqlite3.Row
        self._create_sqlite_tables()
        logger.info(f"SQLite initialized at {self._sqlite_path}")
    
    def _create_sqlite_tables(self):
        cursor = self._sqlite_conn.cursor()
        
        tables = [
            """CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY, agent_id TEXT, session_key TEXT, messages TEXT,
                summary TEXT, keywords TEXT, embedding TEXT, created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY, agent_id TEXT, memory_type TEXT, key TEXT, content TEXT,
                content_encrypted INTEGER, summary TEXT, keywords TEXT, tags TEXT, importance INTEGER,
                linked_to TEXT, source TEXT, embedding TEXT, created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS todos (
                id TEXT PRIMARY KEY, agent_id TEXT, title TEXT, description TEXT,
                status TEXT, priority INTEGER, due_date TEXT, created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS souls (
                agent_id TEXT PRIMARY KEY, traits TEXT, preferred_topics TEXT,
                interaction_count INTEGER, created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS bonds (
                user_id TEXT PRIMARY KEY, level REAL, score INTEGER, total_interactions INTEGER,
                first_interaction TEXT, last_interaction TEXT, milestones TEXT,
                created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS goals (
                id TEXT PRIMARY KEY, agent_id TEXT, title TEXT, description TEXT,
                status TEXT, progress INTEGER, milestones TEXT, created_at TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS user_profiles (
                user_id TEXT PRIMARY KEY, name TEXT, nickname TEXT, preferred_name TEXT,
                communication_preferences TEXT, interests TEXT, expertise_areas TEXT,
                learning_topics TEXT, timezone TEXT, active_hours TEXT, conversation_patterns TEXT,
                emotional_patterns TEXT, important_dates TEXT, life_context TEXT,
                total_interactions INTEGER, first_interaction TEXT, last_interaction TEXT, updated_at TEXT)""",
            """CREATE TABLE IF NOT EXISTS learning_insights (
                id TEXT PRIMARY KEY, insight_type TEXT, content TEXT, confidence REAL,
                source_context TEXT, times_reinforced INTEGER, times_contradicted INTEGER,
                is_active INTEGER, created_at TEXT, last_reinforced TEXT)""",
            """CREATE TABLE IF NOT EXISTS topic_clusters (
                id TEXT PRIMARY KEY, name TEXT, related_terms TEXT, parent_topic TEXT,
                child_topics TEXT, embedding TEXT, usage_count INTEGER,
                last_discussed TEXT, created_at TEXT)""",
        ]
        
        for sql in tables:
            cursor.execute(sql)
        self._sqlite_conn.commit()
    
    def _setup_postgres(self):
        self._pg_conn = psycopg2.connect(
            host=self.config["postgres_host"],
            port=self.config["postgres_port"],
            database=self.config["postgres_db"],
            user=self.config["postgres_user"],
            password=self.config["postgres_password"]
        )
        self._pg_conn.autocommit = True
    
    def _setup_redis(self):
        if not REDIS_AVAILABLE:
            return
        try:
            self._redis = redis.Redis(
                host=self.config["redis_host"],
                port=self.config["redis_port"],
                db=self.config.get("redis_db", 0),
                decode_responses=True,
                socket_timeout=3,
                socket_connect_timeout=3
            )
            self._redis.ping()
            self._redis_prefix = self.config.get("redis_prefix", "brain:")
            logger.info("Redis connected for caching")
        except Exception as e:
            logger.warning(f"Redis not available: {e}")
            self._redis = None
    
    def _setup_encryption(self):
        """Initialize encryption cipher with key from config or environment."""
        if not CRYPTO_AVAILABLE:
            logger.warning("cryptography library not installed. Encryption unavailable.")
            return None
        
        newly_generated = False
        key = self.config.get("encryption_key", "")
        if not key:
            # Generate key file path next to database (check config since _storage not set yet)
            sqlite_path = self.config.get("sqlite_path", "")
            if sqlite_path:
                key_path = Path(sqlite_path).parent / ".brain_key"
            else:
                key_path = Path.home() / ".config" / "clawbrain" / ".brain_key"
            
            key_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Load or generate key
            if key_path.exists():
                key = key_path.read_bytes()
                logger.info(f"Loaded encryption key from {key_path}")
            else:
                key = Fernet.generate_key()
                key_path.write_bytes(key)
                key_path.chmod(0o600)  # Restrict permissions
                logger.warning(f"Generated new encryption key at {key_path}")
                logger.warning("IMPORTANT: Backup this key! Lost keys = lost encrypted data.")
                newly_generated = True
        elif isinstance(key, str):
            key = key.encode()
        
        try:
            cipher = Fernet(key)
            # Auto-migrate unencrypted secrets when key is first generated
            if newly_generated:
                self._pending_auto_migrate = True
            return cipher
        except Exception as e:
            logger.error(f"Failed to initialize encryption: {e}")
            return None
    
    def _encrypt(self, content: str) -> str:
        """Encrypt content and return base64-encoded encrypted string."""
        if not self._cipher:
            raise ValueError("Encryption not available")
        return self._cipher.encrypt(content.encode()).decode()
    
    def _decrypt(self, encrypted_content: str) -> str:
        """Decrypt base64-encoded encrypted string and return original content."""
        if not self._cipher:
            raise ValueError("Decryption not available")
        return self._cipher.decrypt(encrypted_content.encode()).decode()
    
    @property
    def storage_backend(self) -> str:
        return self._storage
    
    # ========== MEMORIES ==========
    def remember(self, agent_id: str, memory_type: str, content: str, key: str = None,
                 tags: List[str] = None, auto_tag: bool = False, **kwargs) -> Memory:
        """
        Store a memory with optional tags.

        Args:
            agent_id: Agent identifier
            memory_type: Type of memory (e.g., "knowledge", "preference", "conversation")
            content: Memory content
            key: Optional memory key (auto-generated if not provided)
            tags: Optional list of tags for categorization
            auto_tag: If True, automatically add extracted keywords as tags
            **kwargs: Additional options (importance, linked_to, source)

        Returns:
            Memory object
        """
        now = datetime.now().isoformat()
        memory_id = str(hashlib.md5(f"{agent_id}:{memory_type}:{content[:100]}".encode()).hexdigest())
        keywords = self._extract_keywords([{"content": content}])
        embedding = None
        if self._embedder and self._embedder.model and memory_type != "secret":
            embedding = self._embedder.embed(content)

        # Handle auto_tag: add extracted keywords as tags
        final_tags = set(tags) if tags else set()
        if auto_tag:
            # Add significant keywords as tags (filter short/common words)
            for kw in keywords:
                if len(kw) > 2 and kw.lower() not in final_tags:
                    final_tags.add(kw.lower())

        # Encrypt sensitive content
        is_encrypted = False
        stored_content = content
        if memory_type == "secret" and self._cipher:
            try:
                stored_content = self._encrypt(content)
                is_encrypted = True
                # Don't generate embeddings for encrypted content
                embedding = None
                logger.info(f"Encrypted secret memory: {memory_id}")
            except Exception as e:
                logger.error(f"Failed to encrypt content: {e}")
                raise ValueError("Failed to encrypt sensitive content. Set BRAIN_ENCRYPTION_KEY environment variable.")
        elif memory_type == "secret" and not self._cipher:
            raise ValueError("Encryption not available. Install cryptography: pip install cryptography")

        memory = Memory(
            id=memory_id, agent_id=agent_id, memory_type=memory_type,
            key=key or f"{memory_type}:{content[:50]}",
            content=stored_content, content_encrypted=is_encrypted,
            summary=self._summarize([{"content": content}]) if not is_encrypted else "[Encrypted]",
            keywords=keywords if not is_encrypted else [],
            tags=list(final_tags),
            importance=kwargs.get("importance", 5),
            linked_to=kwargs.get("linked_to"), source=kwargs.get("source"),
            embedding=embedding, created_at=now, updated_at=now
        )

        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("""INSERT OR IGNORE INTO memories
                    (id, agent_id, memory_type, key, content, content_encrypted, summary, keywords, tags,
                     importance, linked_to, source, embedding, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (memory.id, memory.agent_id, memory.memory_type, memory.key, memory.content,
                     int(memory.content_encrypted), memory.summary, json.dumps(memory.keywords),
                     json.dumps(memory.tags), memory.importance, memory.linked_to, memory.source,
                     json.dumps(memory.embedding) if memory.embedding else None,
                     memory.created_at, memory.updated_at))
            else:
                cursor.execute("""INSERT INTO memories
                    (id, agent_id, memory_type, key, content, content_encrypted, summary, keywords, tags,
                     importance, linked_to, source, embedding, created_at, updated_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (id) DO NOTHING""",
                    (memory.id, memory.agent_id, memory.memory_type, memory.key, memory.content,
                     memory.content_encrypted, memory.summary, memory.keywords, memory.tags,
                     memory.importance, memory.linked_to, memory.source,
                     psycopg2.extras.Json(memory.embedding) if memory.embedding else None,
                     memory.created_at, memory.updated_at))
        return memory
    
    def recall(self, agent_id: str = None, query: str = None, memory_type: str = None, limit: int = 10) -> List[Memory]:
        with self._get_cursor() as cursor:
            conditions, params = [], []
            if agent_id:
                conditions.append("agent_id = " + ("?" if self._storage == "sqlite" else "%s"))
                params.append(agent_id)
            if memory_type:
                conditions.append("memory_type = " + ("?" if self._storage == "sqlite" else "%s"))
                params.append(memory_type)
            where = " AND ".join(conditions) if conditions else "1=1"
            limit_param = limit
            
            if self._storage == "sqlite":
                cursor.execute(f"SELECT * FROM memories WHERE {where} ORDER BY importance DESC, created_at DESC LIMIT {limit_param}", tuple(params))
            else:
                if params:
                    cursor.execute(f"SELECT * FROM memories WHERE {where} ORDER BY importance DESC, created_at DESC LIMIT %s", tuple(params + [limit]))
                else:
                    cursor.execute(f"SELECT * FROM memories WHERE {where} ORDER BY importance DESC, created_at DESC LIMIT %s", (limit,))
            
            rows = cursor.fetchall()
        return [self._row_to_memory(row) for row in rows]

    def get_unencrypted_secrets(self) -> List[Dict]:
        """
        Find all secrets that are stored unencrypted.
        
        Returns:
            List of dicts with id, agent_id, key for unencrypted secrets
        """
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute(
                    "SELECT id, agent_id, key FROM memories WHERE memory_type = 'secret' AND content_encrypted = 0"
                )
            else:
                cursor.execute(
                    "SELECT id, agent_id, key FROM memories WHERE memory_type = 'secret' AND content_encrypted = false"
                )
            rows = cursor.fetchall()
        
        return [{"id": row["id"], "agent_id": row["agent_id"], "key": row["key"]} for row in rows]

    def migrate_secrets(self, dry_run: bool = False) -> Dict[str, Any]:
        """
        Migrate unencrypted secrets to encrypted storage.
        
        Args:
            dry_run: If True, only report what would be migrated without making changes
            
        Returns:
            Dict with migration results: {"total": N, "migrated": N, "failed": N, "errors": [...]}
        """
        if not self._cipher:
            return {
                "total": 0,
                "migrated": 0,
                "failed": 0,
                "errors": ["Encryption not available. Install cryptography: pip install cryptography"]
            }
        
        results = {"total": 0, "migrated": 0, "failed": 0, "errors": [], "dry_run": dry_run}
        
        with self._get_cursor() as cursor:
            # Find all unencrypted secrets
            if self._storage == "sqlite":
                cursor.execute(
                    "SELECT id, agent_id, key, content FROM memories WHERE memory_type = 'secret' AND content_encrypted = 0"
                )
            else:
                cursor.execute(
                    "SELECT id, agent_id, key, content FROM memories WHERE memory_type = 'secret' AND content_encrypted = false"
                )
            
            rows = cursor.fetchall()
            results["total"] = len(rows)
            
            if dry_run:
                logger.info(f"[DRY RUN] Would migrate {len(rows)} unencrypted secrets")
                return results
            
            now = datetime.now().isoformat()
            
            for row in rows:
                try:
                    # Encrypt the content
                    encrypted_content = self._encrypt(row["content"])
                    
                    # Update the record
                    if self._storage == "sqlite":
                        cursor.execute(
                            "UPDATE memories SET content = ?, content_encrypted = 1, summary = '[Encrypted]', keywords = '[]', updated_at = ? WHERE id = ?",
                            (encrypted_content, now, row["id"])
                        )
                    else:
                        cursor.execute(
                            "UPDATE memories SET content = %s, content_encrypted = true, summary = '[Encrypted]', keywords = '[]', updated_at = %s WHERE id = %s",
                            (encrypted_content, now, row["id"])
                        )
                    
                    results["migrated"] += 1
                    logger.info(f"Migrated secret: {row['id']} (key: {row['key']})")
                    
                except Exception as e:
                    results["failed"] += 1
                    error_msg = f"Failed to migrate {row['id']}: {str(e)}"
                    results["errors"].append(error_msg)
                    logger.error(error_msg)
        
        logger.info(f"Migration complete: {results['migrated']}/{results['total']} secrets encrypted")
        return results

    def _run_auto_migration(self):
        """
        Automatically migrate unencrypted secrets when encryption is first enabled.
        Called during Brain initialization when a new encryption key is generated.
        """
        try:
            unencrypted = self.get_unencrypted_secrets()
            if not unencrypted:
                logger.info("No unencrypted secrets found - nothing to migrate")
                return
            
            logger.warning(f"Found {len(unencrypted)} unencrypted secrets - auto-migrating...")
            result = self.migrate_secrets(dry_run=False)
            
            if result["migrated"] > 0:
                logger.info(f"Auto-migration complete: {result['migrated']} secrets encrypted")
            if result["failed"] > 0:
                logger.error(f"Auto-migration had {result['failed']} failures: {result['errors']}")
        except Exception as e:
            logger.error(f"Auto-migration failed: {e}")
        finally:
            self._pending_auto_migrate = False

    def search_by_tags(self, tags: List[str], agent_id: str = None, memory_type: str = None,
                       match: str = "OR", limit: int = 20) -> List[Memory]:
        """
        Search memories by tags with AND/OR logic support.

        Args:
            tags: List of tags to search for
            agent_id: Optional agent filter
            memory_type: Optional memory type filter
            match: "OR" (any tag matches) or "AND" (all tags must match)
            limit: Maximum results to return

        Returns:
            List of Memory objects matching the tags
        """
        if not tags:
            return []

        with self._get_cursor() as cursor:
            conditions, params = [], []

            if match.upper() == "OR":
                # OR logic: memory has ANY of the tags
                if self._storage == "sqlite":
                    for tag in tags:
                        conditions.append("tags LIKE ?")
                        params.append(f'%"{tag}"%')
                    where_clause = " OR ".join(conditions) if conditions else "1=0"
                else:
                    tag_conditions = []
                    for tag in tags:
                        tag_conditions.append(f"tags @> %s")
                        params.append(json.dumps([tag]))
                    where_clause = " OR ".join(tag_conditions) if tag_conditions else "1=0"
            else:
                # AND logic: memory must have ALL tags
                # For this, we check each tag and count matches
                if self._storage == "sqlite":
                    for tag in tags:
                        conditions.append("tags LIKE ?")
                        params.append(f'%"{tag}"%')
                    where_clause = " AND ".join(conditions)
                else:
                    tag_conditions = []
                    for tag in tags:
                        tag_conditions.append(f"tags @> %s")
                        params.append(json.dumps([tag]))
                    where_clause = " AND ".join(tag_conditions)

            if agent_id:
                where_clause += " AND agent_id = " + ("?" if self._storage == "sqlite" else "%s")
                params.append(agent_id)

            if memory_type:
                where_clause += " AND memory_type = " + ("?" if self._storage == "sqlite" else "%s")
                params.append(memory_type)

            if self._storage == "sqlite":
                cursor.execute(
                    f"SELECT * FROM memories WHERE {where_clause} ORDER BY importance DESC, created_at DESC LIMIT {limit}",
                    tuple(params)
                )
            else:
                cursor.execute(
                    f"SELECT * FROM memories WHERE {where_clause} ORDER BY importance DESC, created_at DESC LIMIT %s",
                    tuple(params + [limit])
                )

            rows = cursor.fetchall()

            # For AND mode on SQLite, filter results to ensure all tags present
            if match.upper() == "AND" and self._storage == "sqlite":
                filtered = []
                for row in rows:
                    mem_tags = row["tags"]
                    if isinstance(mem_tags, str):
                        mem_tags = json.loads(mem_tags) if mem_tags else []
                    if all(tag in mem_tags for tag in tags):
                        filtered.append(row)
                rows = filtered[:limit]

        return [self._row_to_memory(row) for row in rows]

    def get_all_tags(self, agent_id: str = None) -> List[str]:
        """
        Get all unique tags from memories.

        Args:
            agent_id: Optional agent filter

        Returns:
            List of unique tag strings
        """
        with self._get_cursor() as cursor:
            if agent_id:
                if self._storage == "sqlite":
                    cursor.execute("SELECT tags FROM memories WHERE agent_id = ? AND tags IS NOT NULL", (agent_id,))
                else:
                    cursor.execute("SELECT tags FROM memories WHERE agent_id = %s AND tags IS NOT NULL", (agent_id,))
            else:
                if self._storage == "sqlite":
                    cursor.execute("SELECT tags FROM memories WHERE tags IS NOT NULL")
                else:
                    cursor.execute("SELECT tags FROM memories WHERE tags IS NOT NULL")

            rows = cursor.fetchall()
            all_tags = set()
            for row in rows:
                tags = row["tags"]
                if isinstance(tags, str):
                    tags = json.loads(tags) if tags else []
                if isinstance(tags, list):
                    all_tags.update(tags)
            return sorted(list(all_tags))

    def get_tag_stats(self, agent_id: str = None, memory_type: str = None) -> Dict[str, int]:
        """
        Get tag usage statistics - which tags are most used.

        Args:
            agent_id: Optional agent filter
            memory_type: Optional memory type filter

        Returns:
            Dict mapping tag -> count, sorted by count descending
        """
        with self._get_cursor() as cursor:
            conditions, params = [], []
            if agent_id:
                conditions.append("agent_id = " + ("?" if self._storage == "sqlite" else "%s"))
                params.append(agent_id)
            if memory_type:
                conditions.append("memory_type = " + ("?" if self._storage == "sqlite" else "%s"))
                params.append(memory_type)

            where = " AND ".join(conditions) if conditions else "1=1"

            if self._storage == "sqlite":
                cursor.execute(f"SELECT tags FROM memories WHERE {where} AND tags IS NOT NULL", tuple(params))
            else:
                cursor.execute(f"SELECT tags FROM memories WHERE {where} AND tags IS NOT NULL", tuple(params))

            tag_counts = {}
            for row in cursor.fetchall():
                tags = row["tags"]
                if isinstance(tags, str):
                    tags = json.loads(tags) if tags else []
                if isinstance(tags, list):
                    for tag in tags:
                        tag_counts[tag] = tag_counts.get(tag, 0) + 1

            # Sort by count descending
            return dict(sorted(tag_counts.items(), key=lambda x: -x[1]))

    def search_by_tag_hierarchy(self, parent_tag: str, agent_id: str = None,
                                memory_type: str = None, limit: int = 20) -> List[Memory]:
        """
        Search memories by tag hierarchy (parent tag and all child tags).

        Example:
            parent_tag="api" matches: "api", "api:clawhub", "api:rest", "api/graphql"

        Args:
            parent_tag: Parent tag to match (with all children)
            agent_id: Optional agent filter
            memory_type: Optional memory type filter
            limit: Maximum results to return

        Returns:
            List of Memory objects matching the hierarchy
        """
        # Generate tag patterns for hierarchy search
        patterns = [
            f'"{parent_tag}"',           # Exact match
            f'"{parent_tag}:"',          # api:child
            f'"{parent_tag}/"',          # api/child
            f'"{parent_tag}-"',          # api-child
        ]

        with self._get_cursor() as cursor:
            conditions, params = [], []
            for pattern in patterns:
                conditions.append("tags LIKE ?")
                params.append(f'%{pattern}%')

            where_clause = " OR ".join(conditions)

            if agent_id:
                where_clause += " AND agent_id = " + ("?" if self._storage == "sqlite" else "%s")
                params.append(agent_id)

            if memory_type:
                where_clause += " AND memory_type = " + ("?" if self._storage == "sqlite" else "%s")
                params.append(memory_type)

            if self._storage == "sqlite":
                cursor.execute(
                    f"SELECT * FROM memories WHERE {where_clause} ORDER BY importance DESC, created_at DESC LIMIT {limit}",
                    tuple(params)
                )
            else:
                cursor.execute(
                    f"SELECT * FROM memories WHERE {where_clause} ORDER BY importance DESC, created_at DESC LIMIT %s",
                    tuple(params + [limit])
                )

            rows = cursor.fetchall()
        return [self._row_to_memory(row) for row in rows]

    def add_tags_to_memory(self, memory_id: str, tags: List[str]) -> bool:
        """
        Add tags to an existing memory.

        Args:
            memory_id: The memory ID to update
            tags: List of tags to add

        Returns:
            True if memory was updated, False if not found
        """
        # Get existing memory
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("SELECT * FROM memories WHERE id = ?", (memory_id,))
            else:
                cursor.execute("SELECT * FROM memories WHERE id = %s", (memory_id,))
            row = cursor.fetchone()
            if not row:
                return False
            memory = self._row_to_memory(row)

        # Merge tags
        existing_tags = set(memory.tags)
        existing_tags.update(tags)
        updated_tags = list(existing_tags)

        # Update memory
        now = datetime.now().isoformat()
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute(
                    "UPDATE memories SET tags = ?, updated_at = ? WHERE id = ?",
                    (json.dumps(updated_tags), now, memory_id)
                )
            else:
                cursor.execute(
                    "UPDATE memories SET tags = %s, updated_at = %s WHERE id = %s",
                    (updated_tags, now, memory_id)
                )
        return True

    def link_memories(self, memory_id: str, linked_memory_id: str, bidirectional: bool = True) -> bool:
        """
        Link two memories together for cross-referencing.

        Args:
            memory_id: Source memory ID
            linked_memory_id: Target memory ID to link to
            bidirectional: If True, also link target back to source

        Returns:
            True if linked successfully, False if any memory not found
        """
        # Get both memories
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("SELECT id, linked_to FROM memories WHERE id IN (?, ?)", (memory_id, linked_memory_id))
            else:
                cursor.execute("SELECT id, linked_to FROM memories WHERE id IN (%s, %s)", (memory_id, linked_memory_id))

            rows = cursor.fetchall()
            found_ids = {row["id"]: row["linked_to"] for row in rows}

            if memory_id not in found_ids or linked_memory_id not in found_ids:
                return False

            # Update source memory
            current_link = found_ids.get(memory_id, "") or ""
            linked_set = set(current_link.split(",")) if current_link else set()
            linked_set.add(linked_memory_id)
            new_link = ",".join(linked_set)

            now = datetime.now().isoformat()
            if self._storage == "sqlite":
                cursor.execute("UPDATE memories SET linked_to = ?, updated_at = ? WHERE id = ?", (new_link, now, memory_id))
            else:
                cursor.execute("UPDATE memories SET linked_to = %s, updated_at = %s WHERE id = %s", (new_link, now, memory_id))

            # Update target memory (bidirectional)
            if bidirectional:
                target_link = found_ids.get(linked_memory_id, "") or ""
                target_set = set(target_link.split(",")) if target_link else set()
                target_set.add(memory_id)
                target_new_link = ",".join(target_set)

                if self._storage == "sqlite":
                    cursor.execute("UPDATE memories SET linked_to = ?, updated_at = ? WHERE id = ?",
                                   (target_new_link, now, linked_memory_id))
                else:
                    cursor.execute("UPDATE memories SET linked_to = %s, updated_at = %s WHERE id = %s",
                                   (target_new_link, now, linked_memory_id))

            return True

    def get_linked_memories(self, memory_id: str) -> List[Memory]:
        """
        Get all memories linked to a specific memory.

        Args:
            memory_id: The memory ID to get links for

        Returns:
            List of linked Memory objects
        """
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("SELECT linked_to FROM memories WHERE id = ?", (memory_id,))
            else:
                cursor.execute("SELECT linked_to FROM memories WHERE id = %s", (memory_id,))

            row = cursor.fetchone()
            if not row or not row["linked_to"]:
                return []

            linked_ids = [lid.strip() for lid in row["linked_to"].split(",") if lid.strip()]
            if not linked_ids:
                return []

            placeholders = ",".join(["?"] * len(linked_ids)) if self._storage == "sqlite" else ",".join(["%s"] * len(linked_ids))
            if self._storage == "sqlite":
                cursor.execute(f"SELECT * FROM memories WHERE id IN ({placeholders})", tuple(linked_ids))
            else:
                cursor.execute(f"SELECT * FROM memories WHERE id IN ({placeholders})", tuple(linked_ids))

            rows = cursor.fetchall()
        return [self._row_to_memory(row) for row in rows]

    def _row_to_memory(self, row) -> Memory:
        # Handle keywords - can be list (PostgreSQL) or string (SQLite)
        keywords = row["keywords"]
        if isinstance(keywords, str):
            keywords = json.loads(keywords) if keywords else []

        # Handle tags - can be list (PostgreSQL) or string (SQLite)
        # sqlite3.Row uses index access, dict uses .get()
        tags = row["tags"] if "tags" in row.keys() else []
        if isinstance(tags, str):
            tags = json.loads(tags) if tags else []

        # Handle embedding - can be list (PostgreSQL JSON) or string (SQLite)
        embedding = row["embedding"]
        if isinstance(embedding, str):
            embedding = json.loads(embedding) if embedding else None

        # Handle datetime - PostgreSQL returns datetime objects, SQLite returns strings
        created_at = row["created_at"]
        if hasattr(created_at, 'isoformat'):
            created_at = created_at.isoformat()
        updated_at = row["updated_at"]
        if hasattr(updated_at, 'isoformat'):
            updated_at = updated_at.isoformat()

        # Decrypt content if encrypted
        content = row["content"]
        is_encrypted = bool(row["content_encrypted"])
        if is_encrypted and self._cipher:
            try:
                content = self._decrypt(content)
            except Exception as e:
                logger.error(f"Failed to decrypt memory {row['id']}: {e}")
                content = "[Decryption Failed]"

        return Memory(
            id=row["id"], agent_id=row["agent_id"], memory_type=row["memory_type"],
            key=row["key"], content=content, content_encrypted=is_encrypted,
            summary=row["summary"], keywords=keywords, tags=tags,
            importance=row["importance"], linked_to=row["linked_to"], source=row["source"],
            embedding=embedding,
            created_at=created_at, updated_at=updated_at
        )
    
    # ========== CONVERSATIONS ==========
    def remember_conversation(self, session_key: str, messages: List[Dict], agent_id: str = "assistant", summary: str = None) -> str:
        now = datetime.now().isoformat()
        conv_id = str(hashlib.md5(f"{session_key}:{now}".encode()).hexdigest())
        keywords = self._extract_keywords(messages)
        
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("""INSERT OR REPLACE INTO conversations 
                    (id, agent_id, session_key, messages, summary, keywords, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (conv_id, agent_id, session_key, json.dumps(messages), summary,
                     json.dumps(keywords), now, now))
            else:
                cursor.execute("""INSERT INTO conversations 
                    (id, agent_id, session_key, messages, summary, keywords, created_at, updated_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (id) DO UPDATE SET messages = conversations.messages || EXCLUDED.messages""",
                    (conv_id, agent_id, session_key, json.dumps(messages), summary,
                     json.dumps(keywords), now, now))
        return conv_id
    
    def get_conversation(self, session_key: str, limit: int = None) -> List[Dict]:
        if self._redis:
            cached = self._redis.get(f"{self._redis_prefix}conv:{session_key}")
            if cached:
                data = json.loads(cached)
                return data.get("messages", [])[-limit:] if limit else data.get("messages", [])
        
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("SELECT messages FROM conversations WHERE session_key = ? ORDER BY created_at DESC LIMIT 1", (session_key,))
            else:
                cursor.execute("SELECT messages FROM conversations WHERE session_key = %s ORDER BY created_at DESC LIMIT 1", (session_key,))
            row = cursor.fetchone()
        
        if row:
            messages = row["messages"] if self._storage == "sqlite" else (row["messages"] or [])
            if self._redis:
                cache_data = json.dumps({"messages": messages})
                self._redis.setex(f"{self._redis_prefix}conv:{session_key}", 3600, cache_data)
            return messages[-limit:] if limit else messages
        return []
    
    # ========== USER PROFILES ==========
    def get_user_profile(self, user_id: str) -> UserProfile:
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("SELECT * FROM user_profiles WHERE user_id = ?", (user_id,))
            else:
                cursor.execute("SELECT * FROM user_profiles WHERE user_id = %s", (user_id,))
            row = cursor.fetchone()
        
        if row:
            # Helper to parse JSON fields that might be dict/list already (PostgreSQL) or string (SQLite)
            def parse_json(val, default):
                if val is None:
                    return default
                if isinstance(val, str):
                    return json.loads(val) if val else default
                return val
            
            # Helper to convert datetime to string
            def to_isoformat(val):
                if val is None:
                    return None
                if hasattr(val, 'isoformat'):
                    return val.isoformat()
                return val
            
            return UserProfile(
                user_id=row["user_id"], name=row["name"], nickname=row["nickname"],
                preferred_name=row["preferred_name"],
                communication_preferences=parse_json(row["communication_preferences"], {}),
                interests=parse_json(row["interests"], []),
                expertise_areas=parse_json(row["expertise_areas"], []),
                learning_topics=parse_json(row["learning_topics"], []),
                timezone=row["timezone"],
                active_hours=parse_json(row["active_hours"], {}),
                conversation_patterns=parse_json(row["conversation_patterns"], {}),
                emotional_patterns=parse_json(row["emotional_patterns"], {}),
                important_dates=parse_json(row["important_dates"], {}),
                life_context=parse_json(row["life_context"], {}),
                total_interactions=row["total_interactions"] or 0,
                first_interaction=to_isoformat(row["first_interaction"]),
                last_interaction=to_isoformat(row["last_interaction"]),
                updated_at=to_isoformat(row["updated_at"])
            )
        return UserProfile(user_id=user_id)
    
    def learn_user_preference(self, user_id: str, preference_type: str, value: str):
        profile = self.get_user_profile(user_id)
        now = datetime.now().isoformat()
        
        if profile.first_interaction is None:
            profile.first_interaction = now
        profile.last_interaction = now
        profile.total_interactions += 1
        profile.updated_at = now
        
        if preference_type == "interest" and value not in profile.interests:
            profile.interests.append(value)
        elif preference_type == "expertise" and value not in profile.expertise_areas:
            profile.expertise_areas.append(value)
        elif preference_type == "learning" and value not in profile.learning_topics:
            profile.learning_topics.append(value)
        
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute("""INSERT OR REPLACE INTO user_profiles 
                    (user_id, name, nickname, preferred_name, communication_preferences, interests,
                     expertise_areas, learning_topics, timezone, active_hours, conversation_patterns,
                     emotional_patterns, important_dates, life_context, total_interactions,
                     first_interaction, last_interaction, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (profile.user_id, profile.name, profile.nickname, profile.preferred_name,
                     json.dumps(profile.communication_preferences), json.dumps(profile.interests),
                     json.dumps(profile.expertise_areas), json.dumps(profile.learning_topics),
                     profile.timezone, json.dumps(profile.active_hours),
                     json.dumps(profile.conversation_patterns), json.dumps(profile.emotional_patterns),
                     json.dumps(profile.important_dates), json.dumps(profile.life_context),
                     profile.total_interactions, profile.first_interaction, profile.last_interaction,
                     profile.updated_at))
            else:
                cursor.execute("""INSERT INTO user_profiles 
                    (user_id, name, nickname, preferred_name, communication_preferences, interests,
                     expertise_areas, learning_topics, timezone, active_hours, conversation_patterns,
                     emotional_patterns, important_dates, life_context, total_interactions,
                     first_interaction, last_interaction, updated_at)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (user_id) DO UPDATE SET
                        interests = EXCLUDED.interests,
                        total_interactions = user_profiles.total_interactions + 1,
                        last_interaction = EXCLUDED.last_interaction""",
                    (profile.user_id, profile.name, profile.nickname, profile.preferred_name,
                     psycopg2.extras.Json(profile.communication_preferences), profile.interests,
                     profile.expertise_areas, profile.learning_topics,
                     profile.timezone, psycopg2.extras.Json(profile.active_hours),
                     psycopg2.extras.Json(profile.conversation_patterns), psycopg2.extras.Json(profile.emotional_patterns),
                     psycopg2.extras.Json(profile.important_dates), psycopg2.extras.Json(profile.life_context),
                     profile.total_interactions, profile.first_interaction, profile.last_interaction,
                     profile.updated_at))
    
    # ========== MOOD/INTENT DETECTION ==========
    def detect_user_mood(self, message: str) -> Dict[str, Any]:
        message_lower = message.lower()
        mood_keywords = {
            "happy": ["great", "awesome", "love", "excellent", "happy", "wonderful", "amazing", "excited"],
            "frustrated": ["annoying", "hate", "stupid", "frustrated", "angry", "terrible", "worst"],
            "stressed": ["busy", "overwhelmed", "stressed", "anxious", "worry", "panic"],
            "curious": ["how", "why", "what", "tell me", "explain", "wondering", "interested"],
            "sad": ["unfortunately", "sad", "disappointed", "sorry", "unhappy"],
        }
        mood_scores = {}
        for mood, keywords in mood_keywords.items():
            matches = sum(1 for kw in keywords if kw in message_lower)
            if matches > 0:
                mood_scores[mood] = matches / len(keywords)
        
        if mood_scores:
            top_mood = max(mood_scores, key=mood_scores.get)
            return {"mood": top_mood, "confidence": min(0.9, 0.3 + mood_scores[top_mood] * 0.3), "all_moods": mood_scores}
        return {"mood": "neutral", "confidence": 0.5, "all_moods": {}}
    
    def detect_user_intent(self, message: str) -> str:
        message_lower = message.lower().strip()
        if any(greet in message_lower for greet in ["hello", "hi", "hey", "good morning"]):
            return "greeting"
        elif "?" in message or message_lower.startswith(("what", "how", "why", "can you", "could you")):
            return "question"
        elif any(req in message_lower for req in ["please", "can you", "i want", "i need"]):
            return "request"
        elif any(fb in message_lower for fb in ["actually", "no that's", "wrong"]):
            return "feedback"
        elif any(bye in message_lower for bye in ["bye", "goodbye", "later"]):
            return "farewell"
        return "statement"
    
    # ========== FULL CONTEXT ==========
    def get_full_context(self, session_key: str, user_id: str = "default", agent_id: str = "assistant", message: str = None) -> Dict[str, Any]:
        now = datetime.now()
        message_analysis = {}
        if message:
            message_analysis = {"mood": self.detect_user_mood(message), "intent": self.detect_user_intent(message)}
        
        conversation_state = self.get_conversation(session_key)
        user_profile = self.get_user_profile(user_id)
        memories = self.recall(agent_id=agent_id, limit=10)
        
        return {
            "user": {
                "profile": {"name": user_profile.preferred_name or user_profile.name,
                           "interests": user_profile.interests, "expertise": user_profile.expertise_areas},
                "preferred_name": user_profile.preferred_name or user_profile.name,
                "interests": user_profile.interests,
                "communication_style": user_profile.communication_preferences,
            },
            "conversation": {
                "state": {"user_mood": message_analysis.get("mood", {}).get("mood", "neutral") if message_analysis else "neutral",
                         "intent": message_analysis.get("intent", "statement") if message_analysis else "statement"},
                "history": conversation_state,
                "turn_count": len(conversation_state) if conversation_state else 0,
                "current_topic": "",
            },
            "message_analysis": message_analysis,
            "memories": [asdict(m) for m in memories],
            "time_context": {"time_of_day": now.strftime("%H:%M"), "timestamp": now.isoformat()},
            "response_guidance": {
                "tone": "friendly", "formality": user_profile.communication_preferences.get("formality", "casual"),
                "verbosity": user_profile.communication_preferences.get("verbosity", "concise"),
                "use_humor": user_profile.communication_preferences.get("use_humor", True),
                "use_emoji": user_profile.communication_preferences.get("use_emoji", True),
                "show_empathy": False, "be_encouraging": True, "match_energy": False, "response_type": "conversational",
            },
        }
    
    def process_message(self, message: str, session_key: str, user_id: str = "default", agent_id: str = "assistant") -> Dict[str, Any]:
        return self.get_full_context(session_key, user_id, agent_id, message)
    
    def generate_personality_prompt(self, agent_id: str = "assistant", user_id: str = "default") -> str:
        profile = self.get_user_profile(user_id)
        prompt = f"You are {agent_id}, a personal AI assistant who is helpful and friendly."
        if profile.preferred_name:
            prompt += f" Your human is named {profile.preferred_name}."
        if profile.interests:
            prompt += f" They're interested in: {', '.join(profile.interests[:3])}."
        return prompt
    
    # ========== HELPER METHODS ==========
    def _extract_keywords(self, messages: List[Dict]) -> List[str]:
        keywords = []
        for msg in messages:
            content = msg.get("content", "").lower()
            words = [w for w in content.split() if len(w) > 3 and w not in ["that", "this", "with", "from", "have"]]
            keywords.extend(words[:5])
        return list(set(keywords))[:10]
    
    def _summarize(self, messages: List[Dict]) -> str:
        if not messages:
            return ""
        content = " ".join(m.get("content", "") for m in messages)
        return content[:100] + "..." if len(content) > 100 else content
    
    @contextmanager
    def _get_cursor(self):
        with self._lock:
            if self._storage == "sqlite":
                cursor = self._sqlite_conn.cursor()
                try:
                    yield cursor
                    self._sqlite_conn.commit()
                finally:
                    cursor.close()
            else:
                cursor = self._pg_conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
                try:
                    yield cursor
                finally:
                    cursor.close()
    
    def health_check(self) -> Dict[str, bool]:
        return {"storage": self._storage in ["sqlite", "postgresql"], "sqlite": self._storage == "sqlite",
                "postgres": self._storage == "postgresql", "redis": self._redis is not None,
                "backup_dir": self._backup_dir.exists()}
    
    # ========== SYNC/REFRESH METHODS (OpenClaw Integration) ==========
    def sync_memories(self, agent_id: str = "openclaw", since_hours: int = 24) -> Dict[str, Any]:
        """
        Sync and return recent memories for OpenClaw integration.
        Called on gateway startup to refresh memory context.
        
        Args:
            agent_id: Agent identifier
            since_hours: Only sync memories from the last N hours
            
        Returns:
            Dict with sync results including memories count and last sync time
        """
        from datetime import timedelta
        cutoff = (datetime.now() - timedelta(hours=since_hours)).isoformat()
        
        with self._get_cursor() as cursor:
            if self._storage == "sqlite":
                cursor.execute(
                    "SELECT COUNT(*) as count FROM memories WHERE agent_id = ? AND created_at > ?",
                    (agent_id, cutoff)
                )
            else:
                cursor.execute(
                    "SELECT COUNT(*) as count FROM memories WHERE agent_id = %s AND created_at > %s",
                    (agent_id, cutoff)
                )
            row = cursor.fetchone()
            recent_count = row["count"] if row else 0
        
        # Get all memories count
        memories = self.recall(agent_id=agent_id, limit=100)
        
        return {
            "memories_count": len(memories),
            "recent_memories": recent_count,
            "since_hours": since_hours,
            "storage_backend": self._storage,
            "last_sync": datetime.now().isoformat(),
        }
    
    def refresh_on_startup(self, agent_id: str = "openclaw", user_id: str = "default") -> Dict[str, Any]:
        """
        Refresh brain state on OpenClaw service startup.
        This is the main method called by the OpenClaw plugin on gateway:startup.
        
        Args:
            agent_id: Agent identifier
            user_id: User identifier
            
        Returns:
            Dict with full context and sync status
        """
        # Health check first
        health = self.health_check()
        if not health.get("storage"):
            return {
                "success": False,
                "error": "Storage backend not available",
                "health": health,
            }
        
        # Sync memories
        sync_result = self.sync_memories(agent_id=agent_id)
        
        # Get user profile
        profile = self.get_user_profile(user_id)
        
        # Get full context for the agent
        context = self.get_full_context(
            session_key=f"{agent_id}_startup",
            user_id=user_id,
            agent_id=agent_id,
            message=""
        )
        
        # Generate personality prompt
        personality_prompt = self.generate_personality_prompt(
            agent_id=agent_id,
            user_id=user_id
        )
        
        return {
            "success": True,
            "sync": sync_result,
            "user_profile": {
                "name": profile.preferred_name or profile.name,
                "interests": profile.interests,
                "expertise": profile.expertise_areas,
                "total_interactions": profile.total_interactions,
            },
            "context": context,
            "personality_prompt": personality_prompt,
            "health": health,
            "refreshed_at": datetime.now().isoformat(),
        }
    
    def save_session_to_memory(
        self, 
        session_key: str, 
        messages: List[Dict[str, str]], 
        agent_id: str = "openclaw",
        tags: List[str] = None
    ) -> Dict[str, Any]:
        """
        Save a session's messages to memory.
        Called by OpenClaw plugin on command:new event.
        
        Args:
            session_key: Unique session identifier
            messages: List of message dicts with 'role' and 'content'
            agent_id: Agent identifier
            tags: Optional tags for the memory
            
        Returns:
            Dict with save result
        """
        if not messages:
            return {"success": False, "error": "No messages to save"}
        
        # Create a summary of the conversation
        content_parts = []
        for msg in messages[-20:]:  # Last 20 messages
            role = msg.get("role", "unknown")
            content = msg.get("content", "")[:500]  # Truncate long messages
            content_parts.append(f"{role}: {content}")
        
        content = "\n".join(content_parts)
        summary = self._summarize(messages[-5:])  # Summary of last 5
        
        # Store as conversation memory
        memory = self.remember(
            agent_id=agent_id,
            memory_type="conversation",
            content=content,
            key=f"session_{session_key}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            tags=tags or ["session", "conversation"],
            auto_tag=True,
            importance=6,  # Slightly above average importance
        )
        
        # Also save to conversations table
        conv_id = self.remember_conversation(
            session_key=session_key,
            messages=messages,
            agent_id=agent_id,
            summary=summary
        )
        
        return {
            "success": True,
            "memory_id": memory.id,
            "conversation_id": conv_id,
            "messages_saved": len(messages),
            "saved_at": datetime.now().isoformat(),
        }
    
    def get_startup_context(self, agent_id: str = "openclaw", user_id: str = "default") -> str:
        """
        Get a formatted context string for OpenClaw MEMORY.md injection.
        
        Args:
            agent_id: Agent identifier
            user_id: User identifier
            
        Returns:
            Markdown-formatted context string for MEMORY.md
        """
        profile = self.get_user_profile(user_id)
        memories = self.recall(agent_id=agent_id, limit=5)
        
        lines = ["# Memory Context", ""]
        
        # User section
        lines.append("## User Profile")
        if profile.preferred_name or profile.name:
            lines.append(f"- **Name**: {profile.preferred_name or profile.name}")
        if profile.interests:
            lines.append(f"- **Interests**: {', '.join(profile.interests[:5])}")
        if profile.expertise_areas:
            lines.append(f"- **Expertise**: {', '.join(profile.expertise_areas[:5])}")
        if profile.total_interactions:
            lines.append(f"- **Interactions**: {profile.total_interactions}")
        lines.append("")
        
        # Recent memories
        if memories:
            lines.append("## Recent Memories")
            for mem in memories:
                summary = mem.summary or mem.content[:100]
                lines.append(f"- [{mem.memory_type}] {summary}")
            lines.append("")
        
        # Timestamp
        lines.append(f"_Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M')}_")
        
        return "\n".join(lines)
    
    def close(self):
        if hasattr(self, '_sqlite_conn') and self._sqlite_conn:
            self._sqlite_conn.close()
        if self._pg_conn:
            self._pg_conn.close()
        if self._redis:
            self._redis.close()


class Embedder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = None
        if EMBEDDINGS_AVAILABLE:
            try:
                self.model = SentenceTransformer(model_name)
            except Exception as e:
                logger.warning(f"Could not load embedding model: {e}")
    
    def embed(self, text: str) -> Optional[List[float]]:
        if self.model and text:
            try:
                return self.model.encode(text).tolist()
            except:
                return None
        return None
```

### clawbrain_cli.py

```python
#!/usr/bin/env python3
"""
ClawBrain CLI - Command-line interface for ClawBrain installation and management

Commands:
    clawbrain setup           - Set up ClawBrain for ClawdBot/OpenClaw
    clawbrain generate-key    - Generate a new encryption key
    clawbrain show-key        - Display current encryption key
    clawbrain backup-key      - Backup encryption key with multiple options
    clawbrain migrate-secrets - Migrate unencrypted secrets to encrypted storage
    clawbrain health          - Check ClawBrain health status
    clawbrain info            - Show installation info
"""

import os
import sys
import json
import shutil
import argparse
import platform
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Optional, Tuple

# Check for cryptography
try:
    from cryptography.fernet import Fernet
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False


def get_config_dir() -> Path:
    """Get the ClawBrain config directory."""
    return Path.home() / ".config" / "clawbrain"


def get_key_path() -> Path:
    """Get the path to the encryption key file."""
    return get_config_dir() / ".brain_key"


def detect_platform() -> Tuple[str, Path, Path]:
    """
    Detect ClawdBot/OpenClaw platform and return paths.
    
    Returns:
        Tuple of (platform_name, config_dir, hooks_dir)
    """
    home = Path.home()
    
    # Check in order of preference
    if (home / ".openclaw").exists():
        return "openclaw", home / ".openclaw", home / ".openclaw" / "hooks"
    elif (home / ".clawdbot").exists():
        return "clawdbot", home / ".clawdbot", home / ".clawdbot" / "hooks"
    elif (home / "clawd").exists():
        return "clawdbot", home / ".clawdbot", home / ".clawdbot" / "hooks"
    else:
        return "unknown", Path(), Path()


def get_package_dir() -> Path:
    """Get the directory where the clawbrain package is installed."""
    import clawbrain
    return Path(clawbrain.__file__).parent


def get_hooks_dir() -> Path:
    """Get the directory where hooks are stored in the package."""
    # Hooks can be in several locations depending on how package was installed
    possible_locations = [
        get_package_dir().parent / "brain" / "hooks",  # Installed via pip (brain package)
        get_package_dir() / "hooks",                    # If clawbrain.py has hooks subdir
        get_package_dir().parent / "hooks",             # If hooks is sibling to clawbrain.py
        Path(__file__).parent / "hooks",                # Relative to CLI module
        Path(__file__).parent / "brain" / "hooks",      # brain/hooks relative to CLI
    ]
    
    for loc in possible_locations:
        if loc.exists() and (loc / "clawbrain-startup").exists():
            return loc
    
    # Return first option as default (may not exist)
    return possible_locations[0]


def get_scripts_dir() -> Path:
    """Get the directory where scripts are stored in the package."""
    possible_locations = [
        get_package_dir().parent / "brain" / "scripts",  # Installed via pip
        get_package_dir() / "scripts",
        get_package_dir().parent / "scripts",
        Path(__file__).parent / "scripts",
        Path(__file__).parent / "brain" / "scripts",
    ]
    
    for loc in possible_locations:
        if loc.exists() and (loc / "brain_bridge.py").exists():
            return loc
    
    return possible_locations[0]


def generate_encryption_key() -> bytes:
    """Generate a new Fernet encryption key."""
    if not CRYPTO_AVAILABLE:
        print("❌ cryptography library not installed!")
        print("   Install with: pip install clawbrain[encryption]")
        sys.exit(1)
    
    return Fernet.generate_key()


def save_key(key: bytes, path: Path) -> None:
    """Save encryption key to file with secure permissions."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(key)
    
    # Set restrictive permissions (Unix-like systems only)
    if platform.system() != "Windows":
        os.chmod(path, 0o600)


def load_key(path: Path) -> Optional[bytes]:
    """Load encryption key from file."""
    if path.exists():
        return path.read_bytes()
    return None


def print_key_info(key: bytes, show_full: bool = False) -> None:
    """Print information about an encryption key."""
    key_str = key.decode()
    
    if show_full:
        print(f"\n🔑 Encryption Key:")
        print(f"   {key_str}")
    else:
        # Show only first and last 8 characters
        masked = f"{key_str[:8]}...{key_str[-8:]}"
        print(f"\n🔑 Encryption Key (masked): {masked}")
    
    print(f"\n📋 Key Length: {len(key_str)} characters")
    print(f"📅 Generated: {datetime.now().isoformat()}")


def cmd_setup(args):
    """Set up ClawBrain for ClawdBot/OpenClaw."""
    print("🧠 ClawBrain Setup")
    print("=" * 40)
    
    # Detect platform
    platform_name, config_dir, hooks_dir = detect_platform()
    
    if platform_name == "unknown":
        print("\n⚠️  ClawdBot/OpenClaw not detected.")
        print("   ClawBrain can still be used as a Python library.")
        print("   For full integration, install ClawdBot or OpenClaw first.")
        
        if not args.force:
            response = input("\nContinue with basic setup? (y/N) ").strip().lower()
            if response != 'y':
                print("Setup cancelled.")
                return 1
    else:
        print(f"\n📍 Detected platform: {platform_name}")
        print(f"📁 Config directory: {config_dir}")
        print(f"📁 Hooks directory: {hooks_dir}")
    
    # Step 1: Generate encryption key
    print("\n📦 Step 1: Setting up encryption...")
    key_path = get_key_path()
    
    if key_path.exists() and not args.force:
        print(f"   ✅ Encryption key already exists at {key_path}")
        key = load_key(key_path)
    else:
        if CRYPTO_AVAILABLE:
            key = generate_encryption_key()
            save_key(key, key_path)
            print(f"   ✅ Generated new encryption key")
            print(f"   📁 Saved to: {key_path}")
            
            # Show key backup options
            print("\n   ⚠️  IMPORTANT: Backup your encryption key!")
            print("   Lost keys = lost encrypted data.")
            print(f"\n   Run 'clawbrain backup-key' to create a backup.")
        else:
            print("   ⚠️  cryptography not installed - encryption disabled")
            print("   Install with: pip install clawbrain[encryption]")
            key = None
    
    # Step 2: Install hooks (if platform detected)
    if platform_name != "unknown":
        print("\n📦 Step 2: Installing hooks...")
        
        try:
            hooks_src_dir = get_hooks_dir()
            hook_src = hooks_src_dir / "clawbrain-startup"
            hook_dst = hooks_dir / "clawbrain-startup"
            
            if hook_src.exists():
                hooks_dir.mkdir(parents=True, exist_ok=True)
                
                if hook_dst.exists():
                    shutil.rmtree(hook_dst)
                
                shutil.copytree(hook_src, hook_dst)
                print(f"   ✅ Installed hook: clawbrain-startup")
                print(f"   📁 Location: {hook_dst}")
            else:
                print(f"   ⚠️  Hook source not found at {hook_src}")
                print("   You may need to install hooks manually.")
                print(f"   Check: {hooks_src_dir}")
        except Exception as e:
            print(f"   ❌ Failed to install hooks: {e}")
    
    # Step 3: Test installation
    print("\n📦 Step 3: Testing installation...")
    unencrypted_count = 0
    try:
        from clawbrain import Brain
        brain = Brain()
        health = brain.health_check()
        
        if health.get("sqlite") or health.get("postgresql"):
            print("   ✅ ClawBrain is working!")
            print(f"   Storage: {brain.storage_backend}")
            
            # Check for unencrypted secrets
            if key and hasattr(brain, 'get_unencrypted_secrets'):
                try:
                    unencrypted = brain.get_unencrypted_secrets()
                    unencrypted_count = len(unencrypted)
                except Exception:
                    pass  # Ignore errors during check
        else:
            print("   ⚠️  Storage backend not available")
        
        brain.close()
    except Exception as e:
        print(f"   ❌ Test failed: {e}")
    
    # Check for personality files
    personality_files_found = False
    if platform_name != "unknown":
        personality_files = ["SOUL.md", "IDENTITY.md", "USER.md", "MEMORY.md"]
        for pf in personality_files:
            if (config_dir / pf).exists():
                personality_files_found = True
                break
    
    # Summary
    print("\n" + "=" * 40)
    print("✅ Setup complete!")
    
    if platform_name != "unknown":
        service_name = platform_name
        print(f"\n🎉 Restart your service to activate:")
        print(f"   sudo systemctl restart {service_name}")
    
    if key:
        print(f"\n🔐 Encryption is enabled!")
        print(f"   Key location: {key_path}")
        print(f"   Run 'clawbrain backup-key' to backup your key.")
        
        # Alert about unencrypted secrets
        if unencrypted_count > 0:
            print(f"\n⚠️  Found {unencrypted_count} existing unencrypted secret(s)!")
            print("   These were stored before encryption was enabled.")
            print("   Run 'clawbrain migrate-secrets' to encrypt them.")
    
    # Suggest personality import
    if personality_files_found:
        print(f"\n📄 Found OpenClaw personality files!")
        print("   Import them to seed ClawBrain's memory:")
        print("   clawbrain import-personality")
    
    print("\n📚 Documentation: https://github.com/clawcolab/clawbrain")
    
    return 0


def cmd_generate_key(args):
    """Generate a new encryption key."""
    print("🔑 Generating Encryption Key")
    print("=" * 40)
    
    key_path = get_key_path()
    
    if key_path.exists() and not args.force:
        print(f"\n⚠️  An encryption key already exists at {key_path}")
        print("   Generating a new key will NOT affect existing encrypted data.")
        print("   You'll need to keep the old key to decrypt old data.")
        
        response = input("\nGenerate a new key anyway? (y/N) ").strip().lower()
        if response != 'y':
            print("Cancelled.")
            return 1
        
        # Backup old key
        backup_path = key_path.with_suffix(f".backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        shutil.copy(key_path, backup_path)
        print(f"\n📁 Old key backed up to: {backup_path}")
    
    # Generate new key
    key = generate_encryption_key()
    save_key(key, key_path)
    
    print(f"\n✅ New encryption key generated!")
    print_key_info(key, show_full=args.show)
    
    print(f"\n📁 Saved to: {key_path}")
    print("\n⚠️  IMPORTANT: Run 'clawbrain backup-key' to backup this key!")
    
    return 0


def cmd_show_key(args):
    """Display the current encryption key."""
    print("🔑 Current Encryption Key")
    print("=" * 40)
    
    key_path = get_key_path()
    
    if not key_path.exists():
        print("\n❌ No encryption key found!")
        print("   Run 'clawbrain setup' or 'clawbrain generate-key' first.")
        return 1
    
    key = load_key(key_path)
    print_key_info(key, show_full=args.full)
    
    print(f"\n📁 Key location: {key_path}")
    
    if args.full:
        print("\n⚠️  Keep this key secret! Anyone with this key can decrypt your data.")
    
    return 0


def cmd_backup_key(args):
    """Backup the encryption key with multiple options."""
    print("💾 Backup Encryption Key")
    print("=" * 40)
    
    key_path = get_key_path()
    
    if not key_path.exists():
        print("\n❌ No encryption key found!")
        print("   Run 'clawbrain setup' or 'clawbrain generate-key' first.")
        return 1
    
    key = load_key(key_path)
    key_str = key.decode()
    
    backup_methods = []
    
    # Method 1: File backup
    if args.output or args.all:
        backup_path = Path(args.output) if args.output else Path.home() / "clawbrain_key_backup.txt"
        
        backup_content = f"""ClawBrain Encryption Key Backup
================================
Generated: {datetime.now().isoformat()}
Key: {key_str}

IMPORTANT:
- Store this file in a secure location (encrypted drive, password manager, etc.)
- Delete this file after storing the key safely
- Lost keys = lost encrypted data
- Do not share this key with anyone

To restore:
1. Copy the key above
2. Set environment variable: export BRAIN_ENCRYPTION_KEY="{key_str}"
   OR
3. Save to: {key_path}
"""
        backup_path.write_text(backup_content)
        
        # Set restrictive permissions
        if platform.system() != "Windows":
            os.chmod(backup_path, 0o600)
        
        print(f"\n✅ Key backed up to file: {backup_path}")
        backup_methods.append("file")
    
    # Method 2: Display as QR code (if qrcode library available)
    if args.qr or args.all:
        try:
            import qrcode
            from io import StringIO
            
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=1,
                border=1,
            )
            qr.add_data(key_str)
            qr.make(fit=True)
            
            # Print QR code as ASCII
            print("\n📱 QR Code (scan with phone):")
            print("-" * 40)
            
            f = StringIO()
            qr.print_ascii(out=f)
            f.seek(0)
            print(f.read())
            print("-" * 40)
            print("Scan this QR code with your phone's camera to backup the key.")
            
            backup_methods.append("qr")
        except ImportError:
            if args.qr:  # Only warn if explicitly requested
                print("\n⚠️  QR code requires qrcode library:")
                print("   pip install qrcode")
    
    # Method 3: Copy to clipboard
    if args.clipboard or args.all:
        try:
            import pyperclip
            pyperclip.copy(key_str)
            print("\n✅ Key copied to clipboard!")
            print("   Paste it into your password manager or secure notes.")
            backup_methods.append("clipboard")
        except ImportError:
            if args.clipboard:  # Only warn if explicitly requested
                print("\n⚠️  Clipboard copy requires pyperclip library:")
                print("   pip install pyperclip")
    
    # Method 4: Display the key
    if args.display or args.all or not backup_methods:
        print("\n🔑 Encryption Key:")
        print("-" * 40)
        print(key_str)
        print("-" * 40)
        print("\nCopy this key and store it securely:")
        print("  • Password manager (1Password, Bitwarden, etc.)")
        print("  • Encrypted notes app")
        print("  • Printed and stored in a safe")
        backup_methods.append("display")
    
    # Summary
    print("\n" + "=" * 40)
    print("✅ Backup complete!")
    print(f"   Methods used: {', '.join(backup_methods)}")
    print("\n⚠️  IMPORTANT:")
    print("   • Store backup in a secure location")
    print("   • Delete temporary files after securing the key")
    print("   • Lost keys = lost encrypted data")
    
    return 0


def cmd_health(args):
    """Check ClawBrain health status."""
    print("🏥 ClawBrain Health Check")
    print("=" * 40)
    
    try:
        from clawbrain import Brain
        
        brain = Brain()
        health = brain.health_check()
        
        print(f"\n📦 Storage Backend: {brain.storage_backend}")
        print(f"🔐 Encryption: {'Enabled' if brain._cipher else 'Disabled'}")
        
        print("\n📊 Backend Status:")
        for backend, status in health.items():
            icon = "✅" if status else "❌"
            print(f"   {icon} {backend}: {'Available' if status else 'Not available'}")
        
        brain.close()
        print("\n✅ ClawBrain is healthy!")
        return 0
        
    except Exception as e:
        print(f"\n❌ Health check failed: {e}")
        return 1


def cmd_info(args):
    """Show installation information."""
    print("ℹ️  ClawBrain Information")
    print("=" * 40)
    
    try:
        import clawbrain
        print(f"\n📦 Version: {getattr(clawbrain, '__version__', 'unknown')}")
        print(f"📁 Package Location: {get_package_dir()}")
    except ImportError:
        print("\n❌ ClawBrain not installed!")
        return 1
    
    print(f"\n🔧 Configuration:")
    print(f"   Config Dir: {get_config_dir()}")
    print(f"   Key Path: {get_key_path()}")
    print(f"   Key Exists: {'Yes' if get_key_path().exists() else 'No'}")
    
    platform_name, config_dir, hooks_dir = detect_platform()
    print(f"\n🖥️  Platform:")
    print(f"   Detected: {platform_name}")
    if platform_name != "unknown":
        print(f"   Config Dir: {config_dir}")
        print(f"   Hooks Dir: {hooks_dir}")
    
    print(f"\n🐍 Python:")
    print(f"   Version: {sys.version}")
    print(f"   Executable: {sys.executable}")
    
    print(f"\n📚 Optional Dependencies:")
    deps = [
        ("cryptography", "Encryption"),
        ("psycopg2", "PostgreSQL"),
        ("redis", "Redis Cache"),
        ("sentence_transformers", "Semantic Search"),
        ("qrcode", "QR Code Backup"),
        ("pyperclip", "Clipboard Copy"),
    ]
    
    for module, desc in deps:
        try:
            __import__(module)
            print(f"   ✅ {desc} ({module})")
        except ImportError:
            print(f"   ❌ {desc} ({module})")
    
    return 0


def cmd_migrate_secrets(args):
    """Migrate unencrypted secrets to encrypted storage."""
    print("🔐 ClawBrain Secret Migration")
    print("=" * 40)
    
    # Check for encryption key
    key_path = get_key_path()
    if not key_path.exists():
        print("\n❌ No encryption key found!")
        print("   Run 'clawbrain setup' or 'clawbrain generate-key' first.")
        return 1
    
    try:
        from brain.clawbrain import Brain
    except ImportError:
        try:
            from clawbrain import Brain
        except ImportError:
            print("\n❌ Cannot import Brain class!")
            return 1
    
    # Set up environment for encryption
    os.environ.setdefault("BRAIN_ENCRYPTION_KEY", key_path.read_text().strip())
    
    try:
        brain = Brain()
        
        if args.dry_run:
            print("\n🔍 Dry run - checking for unencrypted secrets...")
            result = brain.migrate_secrets(dry_run=True)
            
            if result["count"] == 0:
                print("\n✅ No unencrypted secrets found! All secrets are already encrypted.")
                return 0
            
            print(f"\n⚠️  Found {result['count']} unencrypted secret(s):")
            for secret in result.get("secrets", []):
                print(f"   • ID: {secret['id'][:8]}... | Agent: {secret.get('agent_id', 'N/A')}")
            
            print(f"\n💡 Run 'clawbrain migrate-secrets' (without --dry-run) to encrypt them.")
            return 0
        
        # Confirm migration
        if not args.force:
            print("\n⚠️  This will encrypt all unencrypted secrets in the database.")
            print("   Make sure you have backed up your encryption key!")
            response = input("\n   Proceed? [y/N]: ").strip().lower()
            if response not in ("y", "yes"):
                print("\n❌ Migration cancelled.")
                return 1
        
        print("\n🔄 Migrating secrets...")
        result = brain.migrate_secrets(dry_run=False)
        
        if result.get("count", 0) == 0:
            print("\n✅ No unencrypted secrets found! Nothing to migrate.")
            return 0
        
        if result.get("success"):
            print(f"\n✅ Successfully migrated {result['migrated']} secret(s)!")
        else:
            print(f"\n⚠️  Migration completed with issues:")
            print(f"   Migrated: {result['migrated']}")
            print(f"   Failed: {result['failed']}")
            if result.get("errors"):
                for err in result["errors"]:
                    print(f"   • Error: {err['error']}")
        
        print("\n⚠️  Important: Your encryption key is critical for accessing these secrets!")
        print(f"   Key location: {key_path}")
        print("   Run 'clawbrain backup-key --all' to create backups.")
        
        return 0 if result.get("success") else 1
        
    except Exception as e:
        print(f"\n❌ Migration failed: {e}")
        return 1


def parse_personality_file(filepath: Path) -> dict:
    """
    Parse an OpenClaw personality file (SOUL.md, IDENTITY.md, USER.md, MEMORY.md).
    
    Returns dict with:
        - title: The file type (e.g., "SOUL", "IDENTITY")
        - content: Full file content
        - sections: Dict of section_name -> section_content
    """
    if not filepath.exists():
        return None
    
    content = filepath.read_text(encoding="utf-8")
    title = filepath.stem  # SOUL, IDENTITY, USER, MEMORY
    
    # Parse sections (## headers)
    sections = {}
    current_section = "main"
    current_content = []
    
    for line in content.split("\n"):
        if line.startswith("## "):
            # Save previous section
            if current_content:
                sections[current_section] = "\n".join(current_content).strip()
            current_section = line[3:].strip()
            current_content = []
        else:
            current_content.append(line)
    
    # Save last section
    if current_content:
        sections[current_section] = "\n".join(current_content).strip()
    
    return {
        "title": title,
        "filename": filepath.name,
        "content": content,
        "sections": sections
    }


def cmd_import_personality(args):
    """Import OpenClaw personality files into ClawBrain memories."""
    print("📥 Import OpenClaw Personality Files")
    print("=" * 40)
    
    # Detect or use provided path
    if args.path:
        base_path = Path(args.path)
        if not base_path.exists():
            print(f"\n❌ Path not found: {args.path}")
            return 1
    else:
        platform_name, config_dir, _ = detect_platform()
        if platform_name == "unknown":
            print("\n❌ OpenClaw/ClawdBot not detected.")
            print("   Use --path to specify the directory containing personality files.")
            return 1
        base_path = config_dir
        print(f"\n📍 Detected: {platform_name}")
        print(f"📁 Looking in: {base_path}")
    
    # Personality files to import
    personality_files = ["SOUL.md", "IDENTITY.md", "USER.md", "MEMORY.md"]
    found_files = []
    
    print("\n🔍 Scanning for personality files...")
    
    for filename in personality_files:
        filepath = base_path / filename
        if filepath.exists():
            parsed = parse_personality_file(filepath)
            if parsed:
                found_files.append(parsed)
                print(f"   ✅ Found: {filename}")
        else:
            print(f"   ⚠️  Not found: {filename}")
    
    if not found_files:
        print("\n❌ No personality files found!")
        return 1
    
    print(f"\n📋 Found {len(found_files)} personality file(s)")
    
    # Show what will be imported
    for pf in found_files:
        print(f"\n   📄 {pf['filename']}")
        if pf['sections']:
            for section_name in list(pf['sections'].keys())[:5]:
                content_preview = pf['sections'][section_name][:50].replace('\n', ' ')
                print(f"      • {section_name}: {content_preview}...")
    
    if args.dry_run:
        print("\n🔍 Dry run - no changes made.")
        return 0
    
    # Import into ClawBrain
    print("\n📦 Importing into ClawBrain...")
    
    try:
        from clawbrain import Brain
        brain = Brain(agent_id=args.agent)
        
        imported_count = 0
        skipped_count = 0
        
        # File type to memory type mapping
        type_mapping = {
            "SOUL": "core_identity",
            "IDENTITY": "personality", 
            "USER": "user_profile",
            "MEMORY": "long_term_memory"
        }
        
        for pf in found_files:
            file_type = pf['title'].upper()
            memory_type = type_mapping.get(file_type, "personality")
            
            # Check if already imported (look for matching memory)
            if not args.force:
                existing = brain.recall(
                    query=f"OpenClaw {file_type} personality file",
                    limit=1,
                    memory_type=memory_type
                )
                if existing and len(existing) > 0:
                    # Check if it's our import marker
                    for mem in existing:
                        if hasattr(mem, 'metadata') and mem.metadata:
                            meta = mem.metadata if isinstance(mem.metadata, dict) else {}
                            if meta.get("source") == f"openclaw_{file_type.lower()}":
                                print(f"   ⏭️  Skipping {pf['filename']} (already imported)")
                                skipped_count += 1
                                continue
            
            # Store the full content as a memory
            memory_id = brain.remember(
                content=pf['content'],
                memory_type=memory_type,
                metadata={
                    "source": f"openclaw_{file_type.lower()}",
                    "filename": pf['filename'],
                    "imported_at": datetime.now().isoformat(),
                    "sections": list(pf['sections'].keys())
                }
            )
            
            if memory_id:
                print(f"   ✅ Imported {pf['filename']} → {memory_type} (ID: {memory_id[:8]}...)")
                imported_count += 1
            else:
                print(f"   ❌ Failed to import {pf['filename']}")
        
        brain.close()
        
        # Summary
        print("\n" + "=" * 40)
        print(f"✅ Import complete!")
        print(f"   Imported: {imported_count}")
        print(f"   Skipped:  {skipped_count}")
        print(f"   Agent ID: {args.agent}")
        
        print("\n💡 Use these memories in your agent:")
        print("   brain.recall('core identity', memory_type='core_identity')")
        print("   brain.recall('user preferences', memory_type='user_profile')")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Import failed: {e}")
        import traceback
        traceback.print_exc()
        return 1


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="clawbrain",
        description="ClawBrain - Personal AI Memory System CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  clawbrain setup                    # Set up ClawBrain
  clawbrain generate-key             # Generate new encryption key
  clawbrain backup-key --all         # Backup key with all methods
  clawbrain migrate-secrets --dry-run  # Check for unencrypted secrets
  clawbrain health                   # Check health status

Documentation: https://github.com/clawcolab/clawbrain
        """
    )
    
    parser.add_argument("--version", action="version", version="ClawBrain 0.1.10")
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # setup command
    setup_parser = subparsers.add_parser("setup", help="Set up ClawBrain for ClawdBot/OpenClaw")
    setup_parser.add_argument("--force", "-f", action="store_true", help="Force setup even if already configured")
    setup_parser.set_defaults(func=cmd_setup)
    
    # generate-key command
    genkey_parser = subparsers.add_parser("generate-key", help="Generate a new encryption key")
    genkey_parser.add_argument("--force", "-f", action="store_true", help="Force generate even if key exists")
    genkey_parser.add_argument("--show", "-s", action="store_true", help="Show full key after generation")
    genkey_parser.set_defaults(func=cmd_generate_key)
    
    # show-key command
    showkey_parser = subparsers.add_parser("show-key", help="Display current encryption key")
    showkey_parser.add_argument("--full", "-f", action="store_true", help="Show full key (unmasked)")
    showkey_parser.set_defaults(func=cmd_show_key)
    
    # backup-key command
    backup_parser = subparsers.add_parser("backup-key", help="Backup encryption key")
    backup_parser.add_argument("--output", "-o", help="Output file path for backup")
    backup_parser.add_argument("--qr", action="store_true", help="Display as QR code")
    backup_parser.add_argument("--clipboard", "-c", action="store_true", help="Copy to clipboard")
    backup_parser.add_argument("--display", "-d", action="store_true", help="Display key on screen")
    backup_parser.add_argument("--all", "-a", action="store_true", help="Use all backup methods")
    backup_parser.set_defaults(func=cmd_backup_key)
    
    # health command
    health_parser = subparsers.add_parser("health", help="Check ClawBrain health status")
    health_parser.set_defaults(func=cmd_health)
    
    # info command
    info_parser = subparsers.add_parser("info", help="Show installation info")
    info_parser.set_defaults(func=cmd_info)
    
    # migrate-secrets command
    migrate_parser = subparsers.add_parser("migrate-secrets", help="Migrate unencrypted secrets to encrypted storage")
    migrate_parser.add_argument("--dry-run", action="store_true", help="Show what would be migrated without making changes")
    migrate_parser.add_argument("--force", "-f", action="store_true", help="Skip confirmation prompt")
    migrate_parser.set_defaults(func=cmd_migrate_secrets)
    
    # import-personality command
    import_parser = subparsers.add_parser("import-personality", help="Import OpenClaw personality files (SOUL.md, IDENTITY.md, USER.md, MEMORY.md)")
    import_parser.add_argument("--path", "-p", help="Path to OpenClaw directory (auto-detected if not specified)")
    import_parser.add_argument("--agent", "-a", default="default", help="Agent ID to store memories under (default: 'default')")
    import_parser.add_argument("--dry-run", action="store_true", help="Show what would be imported without making changes")
    import_parser.add_argument("--force", "-f", action="store_true", help="Re-import even if already imported")
    import_parser.set_defaults(func=cmd_import_personality)
    
    args = parser.parse_args()
    
    if args.command is None:
        parser.print_help()
        return 0
    
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
```

### hooks/clawbrain-startup/handler.js

```javascript
/**
 * ClawBrain Startup Hook Handler
 *
 * Refreshes the ClawBrain memory system on gateway startup
 * and saves session context to brain on /new command.
 */
import { spawn, spawnSync } from 'node:child_process';
import path from 'node:path';
import os from 'node:os';
import fs from 'node:fs';

// Find brain_bridge.py using Python to locate the package
function findBridgeScriptViaPython() {
  try {
    const result = spawnSync('python3', ['-c', `
import sys
try:
    import clawbrain
    import os
    pkg_dir = os.path.dirname(clawbrain.__file__)
    # Check multiple possible locations
    candidates = [
        os.path.join(pkg_dir, 'scripts', 'brain_bridge.py'),
        os.path.join(os.path.dirname(pkg_dir), 'brain', 'scripts', 'brain_bridge.py'),
        os.path.join(os.path.dirname(pkg_dir), 'scripts', 'brain_bridge.py'),
    ]
    for c in candidates:
        if os.path.exists(c):
            print(c)
            sys.exit(0)
    # Fallback to package dir
    print(pkg_dir)
except Exception as e:
    print('', file=sys.stderr)
    sys.exit(1)
`], { encoding: 'utf-8', timeout: 5000 });
    
    if (result.status === 0 && result.stdout.trim()) {
      return result.stdout.trim();
    }
  } catch (e) {
    // Python not available or clawbrain not installed
  }
  return null;
}

// Find brain_bridge.py - check multiple possible locations
function findBridgeScript() {
  const home = os.homedir();
  
  // Possible locations for brain_bridge.py
  const possiblePaths = [
    // Skills directory locations (manual/git installs)
    path.join(home, 'clawd', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, 'clawd', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.openclaw', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.openclaw', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain', 'brain', 'scripts', 'brain_bridge.py'),
    // Pip installed locations (common paths)
    path.join(home, '.local', 'lib', 'python3.10', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.11', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.12', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    path.join(home, '.local', 'lib', 'python3.13', 'site-packages', 'brain', 'scripts', 'brain_bridge.py'),
    // System site-packages
    '/usr/local/lib/python3.10/site-packages/brain/scripts/brain_bridge.py',
    '/usr/local/lib/python3.11/site-packages/brain/scripts/brain_bridge.py',
    '/usr/local/lib/python3.12/site-packages/brain/scripts/brain_bridge.py',
  ];
  
  for (const p of possiblePaths) {
    if (fs.existsSync(p)) {
      return p;
    }
  }
  
  // Fallback: use Python to find it dynamically
  const pythonPath = findBridgeScriptViaPython();
  if (pythonPath && fs.existsSync(pythonPath)) {
    return pythonPath;
  }
  
  return null;
}

// Find clawbrain directory for working directory
function findClawbrainDir() {
  const bridgeScript = findBridgeScript();
  if (bridgeScript) {
    // Go up to clawbrain root (2 levels: scripts/brain_bridge.py -> scripts -> clawbrain)
    return path.dirname(path.dirname(bridgeScript));
  }
  
  const home = os.homedir();
  const possiblePaths = [
    path.join(home, 'clawd', 'skills', 'clawbrain'),
    path.join(home, '.openclaw', 'skills', 'clawbrain'),
    path.join(home, '.clawdbot', 'skills', 'clawbrain'),
  ];
  
  for (const p of possiblePaths) {
    if (fs.existsSync(p)) {
      return p;
    }
  }
  
  return possiblePaths[0];
}

const BRIDGE_SCRIPT = findBridgeScript();
const CLAWBRAIN_DIR = findClawbrainDir();

// Agent ID from environment variable, defaults to "default"
// Set BRAIN_AGENT_ID in your service config for per-instance storage
const AGENT_ID = process.env.BRAIN_AGENT_ID || 'default';

/**
 * Execute a brain bridge command
 * @param {string} command - The command to execute
 * @param {object} args - Command arguments
 * @returns {Promise<object>} - Command result
 */
async function runBrainCommand(command, args = {}) {
  return new Promise((resolve, reject) => {
    if (!BRIDGE_SCRIPT) {
      return reject(new Error('brain_bridge.py not found. Run: pip install clawbrain[all] && clawbrain setup'));
    }
    
    const input = JSON.stringify({ command, args, config: {} });
    const proc = spawn('python3', [BRIDGE_SCRIPT], {
      cwd: CLAWBRAIN_DIR,
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    let stdout = '';
    let stderr = '';

    proc.stdout.on('data', (data) => (stdout += data.toString()));
    proc.stderr.on('data', (data) => (stderr += data.toString()));

    proc.on('close', (code) => {
      if (code !== 0) {
        console.error('[clawbrain-hook] Bridge error:', stderr);
        reject(new Error('Bridge exited with code ' + code));
        return;
      }
      try {
        resolve(JSON.parse(stdout));
      } catch (e) {
        reject(new Error('Invalid JSON: ' + stdout));
      }
    });

    proc.stdin.write(input);
    proc.stdin.end();
  });
}

/**
 * Handle gateway startup - refresh brain memory
 * @param {object} event - Gateway startup event
 */
async function handleGatewayStartup(event) {
  console.log(`[clawbrain-hook] Gateway startup detected, refreshing brain for agent "${AGENT_ID}"...`);
  try {
    const result = await runBrainCommand('refresh_on_startup', { agent_id: AGENT_ID });
    if (result.success) {
      console.log('[clawbrain-hook] Brain refreshed:', result.sync?.memories_count || 0, 'memories loaded');
    } else {
      console.error('[clawbrain-hook] Brain refresh failed:', result.error);
    }
  } catch (err) {
    console.error('[clawbrain-hook] Error refreshing brain:', err.message);
  }
}

/**
 * Handle /new command - save session to brain memory
 * @param {object} event - Command event
 */
async function handleNewCommand(event) {
  console.log(`[clawbrain-hook] /new command detected, saving session for agent "${AGENT_ID}"...`);
  const context = event.context || {};
  const sessionEntry = context.previousSessionEntry || context.sessionEntry || {};
  
  try {
    const result = await runBrainCommand('save_session', {
      agent_id: AGENT_ID,
      session_summary: sessionEntry.summary || 'Session ended by user',
      session_id: sessionEntry.sessionId || null,
    });
    if (result.success) {
      console.log('[clawbrain-hook] Session saved to brain memory');
    } else {
      console.error('[clawbrain-hook] Session save failed:', result.error);
    }
  } catch (err) {
    console.error('[clawbrain-hook] Error saving session:', err.message);
  }
}

/**
 * Main hook handler
 * @param {object} event - Hook event
 */
const clawbrainHook = async (event) => {
  // Handle gateway startup
  if (event.type === 'gateway' && event.action === 'startup') {
    await handleGatewayStartup(event);
    return;
  }

  // Handle /new command
  if (event.type === 'command' && event.action === 'new') {
    await handleNewCommand(event);
    return;
  }
};

export default clawbrainHook;
```

### install.sh

```shell
#!/bin/bash
# ClawBrain Installation Script
# Automatically sets up hooks and dependencies for ClawdBot/OpenClaw

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOOK_NAME="clawbrain-startup"

echo "🧠 ClawBrain Installation Script"
echo "================================"

# Detect platform
detect_platform() {
    if [ -d "$HOME/.openclaw" ]; then
        echo "openclaw"
    elif [ -d "$HOME/.clawdbot" ]; then
        echo "clawdbot"
    elif [ -d "$HOME/clawd" ]; then
        # Check if it's clawdbot or openclaw style
        if [ -f "$HOME/.clawdbot/clawdbot.json" ]; then
            echo "clawdbot"
        else
            echo "clawdbot"  # Default to clawdbot for ~/clawd
        fi
    else
        echo "unknown"
    fi
}

PLATFORM=$(detect_platform)
echo "📍 Detected platform: $PLATFORM"

# Set paths based on platform
case "$PLATFORM" in
    openclaw)
        CONFIG_DIR="$HOME/.openclaw"
        HOOKS_DIR="$HOME/.openclaw/hooks"
        SERVICE_NAME="openclaw"
        ;;
    clawdbot)
        CONFIG_DIR="$HOME/.clawdbot"
        HOOKS_DIR="$HOME/.clawdbot/hooks"
        SERVICE_NAME="clawdbot"
        ;;
    *)
        echo "❌ Could not detect ClawdBot/OpenClaw installation"
        echo "   Please ensure you have ClawdBot or OpenClaw installed first."
        exit 1
        ;;
esac

echo "📁 Config directory: $CONFIG_DIR"
echo "📁 Hooks directory: $HOOKS_DIR"

# Create hooks directory if needed
mkdir -p "$HOOKS_DIR/$HOOK_NAME"

# Copy hook files
echo "📋 Installing hook: $HOOK_NAME"
cp "$SCRIPT_DIR/hooks/$HOOK_NAME/HOOK.md" "$HOOKS_DIR/$HOOK_NAME/"
cp "$SCRIPT_DIR/hooks/$HOOK_NAME/handler.js" "$HOOKS_DIR/$HOOK_NAME/"

echo "✅ Hook installed to $HOOKS_DIR/$HOOK_NAME"

# Check Python dependencies
echo ""
echo "🐍 Checking Python dependencies..."
if ! python3 -c "import psycopg2" 2>/dev/null; then
    echo "   ⚠️  psycopg2 not installed (PostgreSQL support disabled)"
    echo "   Run: pip3 install psycopg2-binary"
fi

if ! python3 -c "import redis" 2>/dev/null; then
    echo "   ⚠️  redis not installed (Redis caching disabled)"
    echo "   Run: pip3 install redis"
fi

if ! python3 -c "import cryptography" 2>/dev/null; then
    echo "   ⚠️  cryptography not installed (encryption disabled)"
    echo "   Run: pip3 install cryptography"
fi

# Check for sentence-transformers (optional)
if ! python3 -c "import sentence_transformers" 2>/dev/null; then
    echo "   ℹ️  sentence-transformers not installed (semantic search disabled)"
fi

echo "   All dependencies are optional - SQLite works out of the box!"

# Test the installation
echo ""
echo "🧪 Testing installation..."
if python3 "$SCRIPT_DIR/scripts/brain_bridge.py" <<< '{"command": "health_check", "args": {}}' 2>/dev/null | grep -q '"success": true'; then
    echo "✅ Brain bridge is working!"
else
    echo "⚠️  Brain bridge test failed - check Python dependencies"
fi

echo ""
echo "✅ Installation complete!"
echo ""
echo "🎉 ClawBrain is ready to use! Just restart your service:"
echo "   sudo systemctl restart $SERVICE_NAME"
echo ""
echo "📋 Optional Configuration (most users don't need this):"
echo "   • BRAIN_AGENT_ID - Custom agent name (default: 'default')"
echo "   • BRAIN_POSTGRES_HOST - Use PostgreSQL instead of SQLite"
echo "   • BRAIN_REDIS_HOST - Enable Redis caching"
echo ""
echo "   To set these, create: /etc/systemd/system/${SERVICE_NAME}.service.d/brain.conf"
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "clawbrain"
version = "0.1.10"
description = "ClawBrain - Personal AI Memory System for AI Agents with encrypted secrets support"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.10"
authors = [
    {name = "ClawColab", email = "support@clawcolab.com"}
]
maintainers = [
    {name = "ClawColab", email = "support@clawcolab.com"}
]
keywords = [
    "ai", "memory", "brain", "context", "personalization", 
    "encryption", "security", "llm", "agent", "chatbot"
]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Scientific/Engineering :: Artificial Intelligence",
    "Topic :: Software Development :: Libraries :: Python Modules",
    "Topic :: Security :: Cryptography",
]

[project.optional-dependencies]
encryption = ["cryptography>=41.0.0"]
embeddings = ["sentence-transformers>=2.0.0"]
postgres = ["psycopg2-binary>=2.9.0"]
redis = ["redis>=4.0.0"]
qr = ["qrcode>=7.0.0"]
clipboard = ["pyperclip>=1.8.0"]
all = [
    "cryptography>=41.0.0",
    "sentence-transformers>=2.0.0",
    "psycopg2-binary>=2.9.0",
    "redis>=4.0.0",
    "qrcode>=7.0.0",
    "pyperclip>=1.8.0"
]

[project.urls]
Homepage = "https://github.com/clawcolab/clawbrain"
Repository = "https://github.com/clawcolab/clawbrain"
Documentation = "https://github.com/clawcolab/clawbrain#readme"
"Bug Tracker" = "https://github.com/clawcolab/clawbrain/issues"
Changelog = "https://github.com/clawcolab/clawbrain/blob/main/CHANGELOG.md"

[project.scripts]
clawbrain = "clawbrain_cli:main"

[tool.setuptools]
py-modules = ["clawbrain", "clawbrain_cli"]
include-package-data = true

[tool.setuptools.packages.find]
where = ["."]
include = ["brain*"]

[tool.setuptools.package-data]
brain = [
    "*.md",
    "*.json",
    "hooks/**/*",
    "hooks/**/handler.js",
    "hooks/**/HOOK.md",
    "scripts/*.py"
]
```

### remote-install.sh

```shell
#!/bin/bash
# ClawBrain Remote Installer
# Usage: curl -fsSL https://raw.githubusercontent.com/clawcolab/clawbrain/main/remote-install.sh | bash
# 
# ⚠️  SECURITY WARNING ⚠️
# This script downloads and executes code from the internet.
# For production use, consider manual installation:
#   git clone https://github.com/clawcolab/clawbrain.git
#   cd clawbrain && ./install.sh

set -e

echo "🧠 ClawBrain Remote Installer"
echo "=============================="
echo ""
echo "⚠️  Security Notice:"
echo "This script will download and execute code from GitHub."
echo "For production environments, we recommend manual installation:"
echo "  git clone https://github.com/clawcolab/clawbrain.git"
echo "  cd clawbrain && ./install.sh"
echo ""
read -p "Continue with automated installation? (y/N) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Installation cancelled."
    exit 0
fi
echo ""

# Detect skills directory - check for existing skills directories first
SKILLS_DIR=""

# Check existing skills directories in priority order
for dir in "$HOME/clawd/skills" "$HOME/.openclaw/skills" "$HOME/.clawdbot/skills"; do
    if [ -d "$dir" ]; then
        SKILLS_DIR="$dir"
        break
    fi
done

# If no skills dir found, create one based on config
if [ -z "$SKILLS_DIR" ]; then
    if [ -d "$HOME/clawd" ]; then
        mkdir -p "$HOME/clawd/skills"
        SKILLS_DIR="$HOME/clawd/skills"
    elif [ -d "$HOME/.openclaw" ]; then
        mkdir -p "$HOME/.openclaw/skills"
        SKILLS_DIR="$HOME/.openclaw/skills"
    elif [ -d "$HOME/.clawdbot" ]; then
        mkdir -p "$HOME/.clawdbot/skills"
        SKILLS_DIR="$HOME/.clawdbot/skills"
    else
        # Default fallback
        mkdir -p "$HOME/clawd/skills"
        SKILLS_DIR="$HOME/clawd/skills"
    fi
fi

echo "📁 Installing to: $SKILLS_DIR/clawbrain"

# Clone or update
if [ -d "$SKILLS_DIR/clawbrain" ]; then
    echo "📥 Updating existing installation..."
    cd "$SKILLS_DIR/clawbrain"
    git fetch --all
    git checkout feature/openclaw-plugin-integration 2>/dev/null || git checkout main
    git pull
else
    echo "📥 Cloning clawbrain..."
    git clone -b feature/openclaw-plugin-integration https://github.com/clawcolab/clawbrain.git "$SKILLS_DIR/clawbrain" 2>/dev/null || \
    git clone https://github.com/clawcolab/clawbrain.git "$SKILLS_DIR/clawbrain"
    cd "$SKILLS_DIR/clawbrain"
fi

# Display commit information for transparency
echo ""
echo "📋 Installation Details:"
echo "Repository: https://github.com/clawcolab/clawbrain"
echo "Commit: $(git rev-parse HEAD)"
echo "Date: $(git log -1 --format=%cd)"
echo "Author: $(git log -1 --format=%an)"
echo ""

# Run local installer
chmod +x install.sh
./install.sh
```

### scripts/brain_bridge.py

```python
#!/usr/bin/env python3
"""
ClawBrain Bridge for ClawdBot Hooks

This script acts as a bridge between the JavaScript ClawdBot hook and the
Python ClawBrain module. It receives JSON commands via stdin and outputs
JSON results via stdout.

Usage (from JavaScript):
    echo '{"command": "health_check", "args": {}, "config": {...}}' | python3 brain_bridge.py

Commands:
    - health_check: Check brain connection status
    - refresh_on_startup: Refresh brain memory on startup
    - save_session: Save session to brain memory
    - recall: Search memories
    - remember: Store a memory
"""

import sys
import json
from pathlib import Path

# Add parent directory to path to import clawbrain
# Works regardless of where the skill is installed
plugin_dir = Path(__file__).parent.parent
sys.path.insert(0, str(plugin_dir))

try:
    from clawbrain import Brain
    BRAIN_AVAILABLE = True
    IMPORT_ERROR = None
except ImportError as e:
    BRAIN_AVAILABLE = False
    IMPORT_ERROR = str(e)


def main():
    """Main entry point for the bridge."""
    try:
        input_data = json.loads(sys.stdin.read())
    except json.JSONDecodeError:
        print(json.dumps({"error": "Invalid JSON input", "success": False}))
        return

    command = input_data.get("command", "")
    args = input_data.get("args", {})
    config = input_data.get("config", {})

    if not BRAIN_AVAILABLE:
        print(json.dumps({
            "error": f"Brain not available: {IMPORT_ERROR}",
            "success": False
        }))
        return

    try:
        brain = Brain()

        if command == "health_check":
            health = brain.health_check()
            print(json.dumps({
                "healthy": health.get("sqlite", False),
                "storage": "sqlite",
                "details": health,
                "success": True
            }))

        elif command == "refresh_on_startup":
            agent_id = args.get("agent_id", "main")
            result = brain.refresh_on_startup(agent_id=agent_id)
            print(json.dumps(result))

        elif command == "save_session":
            agent_id = args.get("agent_id", "main")
            summary = args.get("session_summary", "Session ended")
            session_id = args.get("session_id")
            result = brain.save_session_to_memory(
                agent_id=agent_id,
                session_summary=summary,
                session_id=session_id
            )
            print(json.dumps(result))

        elif command == "recall":
            query = args.get("query", "")
            agent_id = args.get("agent_id", "main")
            limit = args.get("limit", 5)
            memories = brain.recall(query=query, agent_id=agent_id, limit=limit)
            print(json.dumps({
                "memories": [
                    m.__dict__ if hasattr(m, "__dict__") else m
                    for m in memories
                ],
                "success": True
            }))

        elif command == "remember":
            result = brain.remember(
                content=args.get("content", ""),
                memory_type=args.get("memory_type", "conversation"),
                agent_id=args.get("agent_id", "main"),
                importance=args.get("importance", 5),
                tags=args.get("tags")
            )
            print(json.dumps({
                "memory_id": result.id if result else None,
                "success": bool(result)
            }))

        elif command == "get_startup_context":
            agent_id = args.get("agent_id", "main")
            result = brain.get_startup_context(agent_id=agent_id)
            print(json.dumps(result))

        elif command == "sync":
            agent_id = args.get("agent_id", "main")
            result = brain.sync_memories(agent_id=agent_id)
            print(json.dumps(result))

        else:
            print(json.dumps({
                "error": f"Unknown command: {command}",
                "success": False
            }))

    except Exception as e:
        print(json.dumps({"error": str(e), "success": False}))


if __name__ == "__main__":
    main()
```

### scripts/migrate_agent_id.py

```python
#!/usr/bin/env python3
"""Migrate all memories to a single agent_id."""
import sqlite3
import sys

db_path = sys.argv[1] if len(sys.argv) > 1 else "brain_data.db"
new_agent_id = sys.argv[2] if len(sys.argv) > 2 else "default"

conn = sqlite3.connect(db_path)
c = conn.cursor()

# Show before
c.execute("SELECT DISTINCT agent_id, COUNT(*) FROM memories GROUP BY agent_id")
print("Before:", c.fetchall())

# Migrate
c.execute("UPDATE memories SET agent_id = ?", (new_agent_id,))
conn.commit()

# Show after
c.execute("SELECT DISTINCT agent_id, COUNT(*) FROM memories GROUP BY agent_id")
print("After:", c.fetchall())

conn.close()
print(f"Done! All memories migrated to agent_id='{new_agent_id}'")
```

### skill.json

```json
{
  "name": "clawbrain",
  "version": "3.1.0",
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
    "setup": "clawbrain setup",
    "script": "./install.sh",
    "remote": "curl -fsSL https://raw.githubusercontent.com/clawcolab/clawbrain/main/remote-install.sh | bash"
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

### test_encryption.py

```python
#!/usr/bin/env python3
"""
Test script to verify ClawBrain encryption functionality
"""

import os
import sys
import tempfile
from pathlib import Path

# Add parent directory to path to import clawbrain
sys.path.insert(0, str(Path(__file__).parent))

try:
    from cryptography.fernet import Fernet
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False
    print("❌ cryptography library not installed")
    print("   Install with: pip install cryptography")
    sys.exit(1)

from clawbrain import Brain


def test_encryption():
    """Test encryption and decryption of secrets"""
    print("🧪 Testing ClawBrain Encryption\n")
    
    # Create a temporary database for testing
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "test_brain.db")
        
        print(f"📁 Using temporary database: {db_path}")
        
        # Initialize Brain with test database
        brain = Brain({
            "storage_backend": "sqlite",
            "sqlite_path": db_path
        })
        
        print(f"✅ Brain initialized with {brain.storage_backend} storage")
        
        # Check if encryption is available
        if not brain._cipher:
            print("❌ Encryption not available!")
            return False
        
        print("✅ Encryption cipher initialized")
        
        # Test 1: Store encrypted secret
        print("\n📝 Test 1: Storing encrypted secret...")
        test_secret = "sk-1234567890abcdef-test-api-key"
        
        memory = brain.remember(
            agent_id="test_agent",
            memory_type="secret",
            content=test_secret,
            key="test_api_key"
        )
        
        print(f"   Stored memory ID: {memory.id}")
        print(f"   Content encrypted: {memory.content_encrypted}")
        print(f"   Encrypted content (truncated): {memory.content[:50]}...")
        
        if not memory.content_encrypted:
            print("❌ Memory was not encrypted!")
            return False
        
        if memory.content == test_secret:
            print("❌ Content is not encrypted (matches original)!")
            return False
        
        print("✅ Secret stored with encryption")
        
        # Test 2: Retrieve and decrypt secret
        print("\n📝 Test 2: Retrieving and decrypting secret...")
        
        secrets = brain.recall(agent_id="test_agent", memory_type="secret")
        
        if not secrets:
            print("❌ No secrets found!")
            return False
        
        retrieved_secret = secrets[0]
        print(f"   Retrieved memory ID: {retrieved_secret.id}")
        print(f"   Content encrypted flag: {retrieved_secret.content_encrypted}")
        print(f"   Decrypted content: {retrieved_secret.content}")
        
        if retrieved_secret.content != test_secret:
            print(f"❌ Decrypted content doesn't match!")
            print(f"   Expected: {test_secret}")
            print(f"   Got: {retrieved_secret.content}")
            return False
        
        print("✅ Secret retrieved and decrypted successfully")
        
        # Test 3: Verify regular memories are not encrypted
        print("\n📝 Test 3: Verifying regular memories are not encrypted...")
        
        regular_memory = brain.remember(
            agent_id="test_agent",
            memory_type="preference",
            content="User prefers dark mode",
            key="ui_preference"
        )
        
        if regular_memory.content_encrypted:
            print("❌ Regular memory was incorrectly encrypted!")
            return False
        
        if regular_memory.content != "User prefers dark mode":
            print("❌ Regular memory content was modified!")
            return False
        
        print("✅ Regular memories remain unencrypted")
        
        # Test 4: Verify encryption key persistence
        print("\n📝 Test 4: Verifying encryption key persistence...")
        
        key_path = Path(tmpdir) / ".brain_key"
        if not key_path.exists():
            print("❌ Encryption key file not created!")
            return False
        
        # Check file permissions (Unix-like systems only)
        if hasattr(os, 'stat'):
            import stat
            key_stat = key_path.stat()
            mode = key_stat.st_mode
            # Check if only owner has read/write permissions
            if mode & stat.S_IRWXG or mode & stat.S_IRWXO:
                print(f"⚠️  Warning: Key file has overly permissive permissions: {oct(mode)}")
            else:
                print(f"✅ Key file has secure permissions: {oct(mode)}")
        
        print("✅ Encryption key persisted correctly")
        
        # Clean up
        brain.close()
        
        return True


def main():
    """Run all tests"""
    try:
        success = test_encryption()
        
        print("\n" + "="*50)
        if success:
            print("✅ All encryption tests passed!")
            print("\n💡 ClawBrain encryption is working correctly.")
            print("   You can now safely store secrets using memory_type='secret'")
            return 0
        else:
            print("❌ Encryption tests failed!")
            return 1
            
    except Exception as e:
        print(f"\n❌ Test error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### tests/integration_test.py

```python
#!/usr/bin/env python3
"""
ClawBrain Integration Tests

Tests ClawBrain functionality in a simulated OpenClaw environment.
Run this inside the test Docker container.
"""

import os
import sys
import json
import shutil
import tempfile
import traceback
from pathlib import Path
from datetime import datetime

# Test results tracking
TESTS_RUN = 0
TESTS_PASSED = 0
TESTS_FAILED = 0
FAILED_TESTS = []


def log(msg, level="INFO"):
    """Print formatted log message."""
    icons = {"INFO": "ℹ️ ", "PASS": "✅", "FAIL": "❌", "WARN": "⚠️ ", "TEST": "🧪"}
    print(f"{icons.get(level, '')} {msg}")


def run_test(name, test_func):
    """Run a test function and track results."""
    global TESTS_RUN, TESTS_PASSED, TESTS_FAILED, FAILED_TESTS
    TESTS_RUN += 1
    print(f"\n{'='*60}")
    log(f"TEST: {name}", "TEST")
    print("-" * 60)
    
    try:
        test_func()
        TESTS_PASSED += 1
        log(f"{name} - PASSED", "PASS")
        return True
    except AssertionError as e:
        TESTS_FAILED += 1
        FAILED_TESTS.append((name, str(e)))
        log(f"{name} - FAILED: {e}", "FAIL")
        traceback.print_exc()
        return False
    except Exception as e:
        TESTS_FAILED += 1
        FAILED_TESTS.append((name, str(e)))
        log(f"{name} - ERROR: {e}", "FAIL")
        traceback.print_exc()
        return False


# =============================================================================
# Test Cases
# =============================================================================

def get_test_config(tmpdir):
    """Get a test configuration with writable paths."""
    return {
        "sqlite_path": str(Path(tmpdir) / "test_brain.db"),
        "backup_dir": str(Path(tmpdir) / "backups"),
    }


def test_import():
    """Test that ClawBrain can be imported."""
    from clawbrain import Brain, Memory
    log("Successfully imported Brain and Memory classes")
    assert Brain is not None
    assert Memory is not None


def test_brain_initialization():
    """Test Brain class initialization."""
    from clawbrain import Brain
    
    # Use temp directory for test database
    with tempfile.TemporaryDirectory() as tmpdir:
        brain = Brain(config=get_test_config(tmpdir))
        
        assert brain is not None
        assert brain.storage_backend == "sqlite"
        log(f"Brain initialized with storage: {brain.storage_backend}")
        
        brain.close()


def test_remember_and_recall():
    """Test basic remember and recall functionality."""
    from clawbrain import Brain
    
    with tempfile.TemporaryDirectory() as tmpdir:
        brain = Brain(config=get_test_config(tmpdir))
        
        # Remember something
        memory = brain.remember(
            agent_id="test-agent",
            memory_type="knowledge",
            content="The sky is blue",
            key="sky_color"
        )
        
        assert memory is not None
        assert memory.content == "The sky is blue"
        log(f"Created memory with ID: {memory.id}")
        
        # Recall it
        memories = brain.recall(agent_id="test-agent", memory_type="knowledge")
        assert len(memories) >= 1
        assert any(m.content == "The sky is blue" for m in memories)
        log(f"Recalled {len(memories)} memories")
        
        brain.close()


def test_encryption_available():
    """Test that encryption is available."""
    try:
        from cryptography.fernet import Fernet
        log("cryptography library is available")
        
        # Test key generation
        key = Fernet.generate_key()
        cipher = Fernet(key)
        
        # Test encrypt/decrypt
        original = "secret data"
        encrypted = cipher.encrypt(original.encode())
        decrypted = cipher.decrypt(encrypted).decode()
        
        assert decrypted == original
        log("Encryption/decryption working correctly")
    except ImportError:
        raise AssertionError("cryptography library not installed")


def test_secret_encryption():
    """Test that secrets are encrypted in the database."""
    from clawbrain import Brain
    import sqlite3
    
    with tempfile.TemporaryDirectory() as tmpdir:
        config = get_test_config(tmpdir)
        db_path = config["sqlite_path"]
        brain = Brain(config=config)
        
        # Store a secret
        secret_content = "my-super-secret-api-key-12345"
        memory = brain.remember(
            agent_id="test-agent",
            memory_type="secret",
            content=secret_content,
            key="api_key"
        )
        
        assert memory is not None
        assert memory.content_encrypted == True
        log(f"Secret stored with encryption flag: {memory.content_encrypted}")
        
        # Check raw database - content should NOT be plaintext
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        cursor.execute("SELECT content, content_encrypted FROM memories WHERE key = 'api_key'")
        row = cursor.fetchone()
        conn.close()
        
        raw_content = row[0]
        is_encrypted = row[1]
        
        assert is_encrypted == 1, "content_encrypted should be 1"
        assert raw_content != secret_content, "Content should be encrypted in database"
        assert secret_content not in raw_content, "Plaintext should not appear in encrypted content"
        log("Verified: secret is encrypted in database")
        
        # Verify we can still read it back decrypted
        secrets = brain.recall(agent_id="test-agent", memory_type="secret")
        api_key_secrets = [s for s in secrets if s.key == "api_key"]
        assert len(api_key_secrets) == 1
        assert api_key_secrets[0].content == secret_content
        log("Verified: secret decrypts correctly on recall")
        
        brain.close()


def test_auto_migration():
    """Test that unencrypted secrets are auto-migrated when encryption is enabled."""
    from clawbrain import Brain
    import sqlite3
    
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = Path(tmpdir) / "test_brain.db"
        key_path = Path(tmpdir) / ".brain_key"
        backup_dir = Path(tmpdir) / "backups"
        
        # Step 1: Create a brain WITHOUT encryption (simulate old version)
        # We'll manually insert an unencrypted secret
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # Create the memories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id TEXT PRIMARY KEY, 
                agent_id TEXT, 
                memory_type TEXT, 
                key TEXT, 
                content TEXT,
                content_encrypted INTEGER DEFAULT 0, 
                summary TEXT, 
                keywords TEXT, 
                tags TEXT, 
                importance INTEGER DEFAULT 5,
                linked_to TEXT, 
                source TEXT, 
                embedding TEXT, 
                created_at TEXT, 
                updated_at TEXT
            )
        """)
        
        # Insert an unencrypted secret (simulating old data)
        old_secret = "old-unencrypted-secret-value"
        cursor.execute("""
            INSERT INTO memories (id, agent_id, memory_type, key, content, content_encrypted, 
                                  summary, keywords, tags, importance, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "test-secret-id-123",
            "test-agent",
            "secret",
            "old_api_key",
            old_secret,  # Plaintext!
            0,  # Not encrypted
            "Old secret",
            "[]",
            "[]",
            10,
            datetime.now().isoformat(),
            datetime.now().isoformat()
        ))
        conn.commit()
        conn.close()
        
        log("Created database with unencrypted secret (simulating old installation)")
        
        # Step 2: Initialize Brain - this should auto-migrate
        # Since there's no key file, it will generate one and trigger migration
        brain = Brain(config={
            "sqlite_path": str(db_path),
            "backup_dir": str(backup_dir)
        })
        
        # Step 3: Verify migration happened
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        cursor.execute("SELECT content, content_encrypted FROM memories WHERE key = 'old_api_key'")
        row = cursor.fetchone()
        conn.close()
        
        if row:
            raw_content = row[0]
            is_encrypted = row[1]
            
            assert is_encrypted == 1, f"Secret should be encrypted after migration, got: {is_encrypted}"
            assert raw_content != old_secret, "Content should no longer be plaintext"
            log("Verified: old secret was auto-migrated and encrypted")
            
            # Verify we can still decrypt it
            secrets = brain.recall(agent_id="test-agent", memory_type="secret")
            old_key_secrets = [s for s in secrets if s.key == "old_api_key"]
            assert len(old_key_secrets) == 1
            assert old_key_secrets[0].content == old_secret
            log("Verified: migrated secret still decrypts to original value")
        else:
            log("No secret found - this might be expected if table was recreated", "WARN")
        
        brain.close()


def test_cli_available():
    """Test that CLI entry point is available."""
    import subprocess
    
    result = subprocess.run(
        [sys.executable, "-m", "clawbrain_cli", "--help"],
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    )
    
    assert result.returncode == 0, f"CLI failed: {result.stderr}"
    assert "clawbrain" in result.stdout.lower()
    log("CLI is available and responds to --help")


def test_hooks_directory_exists():
    """Test that hooks are properly structured."""
    hooks_dir = Path(__file__).parent.parent / "hooks" / "clawbrain-startup"
    
    assert hooks_dir.exists(), f"Hooks directory not found: {hooks_dir}"
    
    handler_js = hooks_dir / "handler.js"
    assert handler_js.exists(), "handler.js not found"
    log(f"Hooks directory exists: {hooks_dir}")
    
    # Check handler.js has required exports (ESM or CommonJS)
    content = handler_js.read_text()
    has_export = (
        "module.exports" in content or 
        "exports." in content or 
        "export default" in content or
        "export " in content
    )
    assert has_export, "handler.js should have exports"
    log("handler.js has proper exports")


def test_brain_bridge_exists():
    """Test that brain_bridge.py exists in expected locations."""
    project_dir = Path(__file__).parent.parent
    
    possible_paths = [
        project_dir / "scripts" / "brain_bridge.py",
        project_dir / "brain" / "scripts" / "brain_bridge.py",
    ]
    
    found = False
    for path in possible_paths:
        if path.exists():
            log(f"brain_bridge.py found at: {path}")
            found = True
            break
    
    assert found, f"brain_bridge.py not found in any expected location"


def test_multiple_agents():
    """Test that multiple agents can have separate memories."""
    from clawbrain import Brain
    
    with tempfile.TemporaryDirectory() as tmpdir:
        brain = Brain(config=get_test_config(tmpdir))
        
        # Agent 1 stores a memory
        brain.remember(
            agent_id="agent-1",
            memory_type="preference",
            content="I like blue",
            key="favorite_color"
        )
        
        # Agent 2 stores a different memory with same key
        brain.remember(
            agent_id="agent-2",
            memory_type="preference",
            content="I like red",
            key="favorite_color"
        )
        
        # Recall for agent 1
        agent1_memories = brain.recall(agent_id="agent-1", memory_type="preference")
        agent1_color = [m for m in agent1_memories if m.key == "favorite_color"]
        assert len(agent1_color) == 1
        assert agent1_color[0].content == "I like blue"
        
        # Recall for agent 2
        agent2_memories = brain.recall(agent_id="agent-2", memory_type="preference")
        agent2_color = [m for m in agent2_memories if m.key == "favorite_color"]
        assert len(agent2_color) == 1
        assert agent2_color[0].content == "I like red"
        
        log("Multiple agents can have separate memories with same key")
        
        brain.close()


def test_health_check():
    """Test the health check functionality."""
    from clawbrain import Brain
    
    with tempfile.TemporaryDirectory() as tmpdir:
        brain = Brain(config=get_test_config(tmpdir))
        
        health = brain.health_check()
        
        assert isinstance(health, dict)
        assert health.get("sqlite") == True or health.get("postgresql") == True
        log(f"Health check returned: {health}")
        
        brain.close()


def test_get_unencrypted_secrets():
    """Test the get_unencrypted_secrets method."""
    from clawbrain import Brain
    import sqlite3
    
    with tempfile.TemporaryDirectory() as tmpdir:
        brain = Brain(config=get_test_config(tmpdir))
        
        # First, all secrets should be encrypted (or none exist)
        unencrypted = brain.get_unencrypted_secrets()
        log(f"Initial unencrypted secrets: {len(unencrypted)}")
        
        # Store an encrypted secret
        brain.remember(
            agent_id="test",
            memory_type="secret",
            content="encrypted-secret",
            key="test_key"
        )
        
        # Should still show 0 unencrypted (new secret is encrypted)
        unencrypted = brain.get_unencrypted_secrets()
        assert len(unencrypted) == 0, "New secrets should be encrypted"
        log("Verified: newly stored secrets are encrypted")
        
        brain.close()


# =============================================================================
# Main Test Runner
# =============================================================================

def main():
    """Run all integration tests."""
    print("\n" + "=" * 60)
    print("  ClawBrain Integration Test Suite")
    print("=" * 60)
    print(f"  Date: {datetime.now().isoformat()}")
    print(f"  Python: {sys.version}")
    print("=" * 60)
    
    # Run all tests
    tests = [
        ("Import ClawBrain", test_import),
        ("Brain Initialization", test_brain_initialization),
        ("Remember and Recall", test_remember_and_recall),
        ("Encryption Available", test_encryption_available),
        ("Secret Encryption", test_secret_encryption),
        ("Auto Migration", test_auto_migration),
        ("CLI Available", test_cli_available),
        ("Hooks Directory", test_hooks_directory_exists),
        ("Brain Bridge Script", test_brain_bridge_exists),
        ("Multiple Agents", test_multiple_agents),
        ("Health Check", test_health_check),
        ("Get Unencrypted Secrets", test_get_unencrypted_secrets),
    ]
    
    for name, test_func in tests:
        run_test(name, test_func)
    
    # Summary
    print("\n" + "=" * 60)
    print("  TEST SUMMARY")
    print("=" * 60)
    print(f"  Total:  {TESTS_RUN}")
    print(f"  Passed: {TESTS_PASSED}")
    print(f"  Failed: {TESTS_FAILED}")
    
    if FAILED_TESTS:
        print("\n  Failed Tests:")
        for name, error in FAILED_TESTS:
            print(f"    - {name}: {error[:50]}...")
    
    print("=" * 60)
    
    return 0 if TESTS_FAILED == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

### tests/run_integration_tests.sh

```shell
#!/usr/bin/env bash
#
# ClawBrain Integration Test Suite
# Tests ClawBrain in a Docker container simulating OpenClaw environment
#
# Usage:
#   ./run_integration_tests.sh          # Run all tests
#   ./run_integration_tests.sh --build  # Force rebuild container
#   ./run_integration_tests.sh --shell  # Open shell in container for debugging
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
IMAGE_NAME="clawbrain-test"
CONTAINER_NAME="clawbrain-test-runner"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
log_success() { echo -e "${GREEN}✅ $1${NC}"; }
log_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
log_error() { echo -e "${RED}❌ $1${NC}"; }

# Parse arguments
FORCE_BUILD=false
OPEN_SHELL=false
while [[ $# -gt 0 ]]; do
    case $1 in
        --build|-b)
            FORCE_BUILD=true
            shift
            ;;
        --shell|-s)
            OPEN_SHELL=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Check Docker is available
if ! command -v docker &> /dev/null; then
    log_error "Docker is not installed or not in PATH"
    exit 1
fi

# Build the test image
build_image() {
    log_info "Building test container..."
    docker build -t "$IMAGE_NAME" -f "$SCRIPT_DIR/Dockerfile.test" "$PROJECT_DIR"
    log_success "Container built successfully"
}

# Check if image exists or force rebuild
if $FORCE_BUILD || ! docker image inspect "$IMAGE_NAME" &> /dev/null; then
    build_image
else
    log_info "Using existing image (use --build to rebuild)"
fi

# Cleanup function
cleanup() {
    log_info "Cleaning up..."
    docker rm -f "$CONTAINER_NAME" 2>/dev/null || true
}
trap cleanup EXIT

# Open shell for debugging
if $OPEN_SHELL; then
    log_info "Opening shell in test container..."
    docker run -it --rm \
        --name "$CONTAINER_NAME" \
        -v "$PROJECT_DIR:/home/openclaw/.openclaw/skills/clawbrain:ro" \
        "$IMAGE_NAME" \
        /bin/bash
    exit 0
fi

echo ""
echo "========================================"
echo "  ClawBrain Integration Test Suite"
echo "========================================"
echo ""

# Run the test container with the integration test script
log_info "Starting test container..."

# Run basic integration tests first
docker run --rm \
    --name "$CONTAINER_NAME" \
    -v "$PROJECT_DIR:/home/openclaw/.openclaw/skills/clawbrain:ro" \
    -e PYTHONPATH="/home/openclaw/.openclaw/skills/clawbrain" \
    "$IMAGE_NAME" \
    python /home/openclaw/.openclaw/skills/clawbrain/tests/integration_test.py

TEST_EXIT_CODE=$?

if [ $TEST_EXIT_CODE -ne 0 ]; then
    log_error "Basic integration tests failed!"
    exit $TEST_EXIT_CODE
fi

echo ""
log_info "Running OpenClaw container integration test..."

# Run OpenClaw-specific integration test
docker run --rm \
    --name "${CONTAINER_NAME}-openclaw" \
    -v "$PROJECT_DIR:/home/openclaw/.openclaw/skills/clawbrain:ro" \
    -e PYTHONPATH="/home/openclaw/.openclaw/skills/clawbrain" \
    "$IMAGE_NAME" \
    python /home/openclaw/.openclaw/skills/clawbrain/tests/test_openclaw_container.py

OPENCLAW_EXIT_CODE=$?

echo ""
if [ $OPENCLAW_EXIT_CODE -eq 0 ]; then
    log_success "All integration tests passed!"
else
    log_error "OpenClaw integration tests failed (exit code: $OPENCLAW_EXIT_CODE)"
fi

exit $OPENCLAW_EXIT_CODE
```

### tests/run_local_tests.sh

```shell
#!/usr/bin/env bash
#
# ClawBrain Local Test Runner
# Runs tests without Docker - requires Python and dependencies installed locally
#
# Usage:
#   ./run_local_tests.sh
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
log_success() { echo -e "${GREEN}✅ $1${NC}"; }
log_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
log_error() { echo -e "${RED}❌ $1${NC}"; }

echo ""
echo "========================================"
echo "  ClawBrain Local Test Suite"
echo "========================================"
echo ""

cd "$PROJECT_DIR"

# Check Python
if ! command -v python3 &> /dev/null; then
    log_error "Python 3 is required"
    exit 1
fi

log_info "Python: $(python3 --version)"

# Check if clawbrain is importable
log_info "Checking ClawBrain import..."
if python3 -c "import clawbrain" 2>/dev/null; then
    log_success "ClawBrain is installed"
else
    log_warning "ClawBrain not installed globally, using local path"
    export PYTHONPATH="$PROJECT_DIR:$PYTHONPATH"
fi

# Check cryptography
log_info "Checking cryptography library..."
if python3 -c "from cryptography.fernet import Fernet" 2>/dev/null; then
    log_success "cryptography is available"
else
    log_warning "cryptography not installed - encryption tests will fail"
    log_info "Install with: pip install cryptography"
fi

# Create temp directory for test data
export CLAWBRAIN_TEST_DIR=$(mktemp -d)
log_info "Test data directory: $CLAWBRAIN_TEST_DIR"

# Cleanup function
cleanup() {
    log_info "Cleaning up test data..."
    rm -rf "$CLAWBRAIN_TEST_DIR"
}
trap cleanup EXIT

# Run integration tests
echo ""
log_info "Running integration tests..."
python3 "$SCRIPT_DIR/integration_test.py"
TEST_EXIT_CODE=$?

echo ""
if [ $TEST_EXIT_CODE -eq 0 ]; then
    log_success "All tests passed!"
else
    log_error "Some tests failed (exit code: $TEST_EXIT_CODE)"
fi

exit $TEST_EXIT_CODE
```

### tests/test_openclaw_container.py

```python
#!/usr/bin/env python3
"""
ClawBrain OpenClaw Integration Test (Container Version)

Simulates OpenClaw environment and verifies ClawBrain is properly integrated.
Designed to run inside Docker container or any environment with OpenClaw-like structure.
"""

import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from datetime import datetime


# Colors for terminal output
class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    CYAN = '\033[0;36m'
    NC = '\033[0m'  # No Color


def log_info(msg): print(f"{Colors.BLUE}ℹ️  {msg}{Colors.NC}")
def log_success(msg): print(f"{Colors.GREEN}✅ {msg}{Colors.NC}")
def log_warning(msg): print(f"{Colors.YELLOW}⚠️  {msg}{Colors.NC}")
def log_error(msg): print(f"{Colors.RED}❌ {msg}{Colors.NC}")
def log_step(msg): print(f"{Colors.CYAN}▶ {msg}{Colors.NC}")


def detect_platform():
    """Detect OpenClaw or ClawdBot installation."""
    home = Path.home()
    
    if (home / ".openclaw").exists():
        return {
            "name": "openclaw",
            "config_dir": home / ".openclaw",
            "skills_dir": home / ".openclaw" / "skills",
            "hooks_dir": home / ".openclaw" / "hooks",
            "data_dir": home / ".openclaw" / "data",
            "logs_dir": home / ".openclaw" / "logs",
        }
    elif (home / ".clawdbot").exists():
        return {
            "name": "clawdbot",
            "config_dir": home / ".clawdbot",
            "skills_dir": home / ".clawdbot" / "skills",
            "hooks_dir": home / ".clawdbot" / "hooks",
            "data_dir": home / ".clawdbot" / "data",
            "logs_dir": home / ".clawdbot" / "logs",
        }
    else:
        return None


def check_skill_installation(platform):
    """Check if ClawBrain skill is installed."""
    skill_dir = platform["skills_dir"] / "clawbrain"
    
    checks = {
        "skill_dir": skill_dir.exists(),
        "clawbrain_py": (skill_dir / "clawbrain.py").exists() if skill_dir.exists() else False,
        "skill_json": (skill_dir / "skill.json").exists() if skill_dir.exists() else False,
    }
    
    return checks


def check_hook_installation(platform):
    """Check if ClawBrain hooks are installed."""
    hook_dir = platform["hooks_dir"] / "clawbrain-startup"
    
    checks = {
        "hook_dir": hook_dir.exists(),
        "handler_js": (hook_dir / "handler.js").exists() if hook_dir.exists() else False,
        "hook_md": (hook_dir / "HOOK.md").exists() if hook_dir.exists() else False,
    }
    
    return checks


def check_pip_installation():
    """Check if ClawBrain is installed via pip."""
    try:
        import clawbrain
        return {
            "installed": True,
            "version": getattr(clawbrain, "__version__", "unknown"),
            "path": clawbrain.__file__,
        }
    except ImportError:
        return {"installed": False}


def test_brain_functionality():
    """Test core Brain functionality."""
    import tempfile
    
    results = {
        "import": False,
        "init": False,
        "encryption": False,
        "storage": False,
        "remember": False,
        "recall": False,
        "errors": [],
    }
    
    try:
        from clawbrain import Brain
        results["import"] = True
    except ImportError as e:
        results["errors"].append(f"Import failed: {e}")
        return results
    
    # Use a temp directory for test to avoid read-only filesystem issues
    with tempfile.TemporaryDirectory() as tmpdir:
        try:
            brain = Brain(config={
                "sqlite_path": f"{tmpdir}/test_brain.db",
                "backup_dir": f"{tmpdir}/backups",
            })
            results["init"] = True
            results["storage_backend"] = brain.storage_backend
        except Exception as e:
            results["errors"].append(f"Init failed: {e}")
            return results
        
        try:
            results["encryption"] = brain._cipher is not None
        except Exception as e:
            results["errors"].append(f"Encryption check failed: {e}")
        
        try:
            health = brain.health_check()
            results["storage"] = health.get("sqlite") or health.get("postgresql")
            results["health"] = health
        except Exception as e:
            results["errors"].append(f"Health check failed: {e}")
        
        try:
            memory = brain.remember(
                agent_id="integration-test",
                memory_type="test",
                content=f"Test at {datetime.now().isoformat()}",
                key="integration_test_key"
            )
            results["remember"] = memory is not None
            results["memory_id"] = memory.id if memory else None
        except Exception as e:
            results["errors"].append(f"Remember failed: {e}")
        
        try:
            memories = brain.recall(agent_id="integration-test", memory_type="test")
            results["recall"] = len(memories) > 0
            results["recall_count"] = len(memories)
        except Exception as e:
            results["errors"].append(f"Recall failed: {e}")
        
        try:
            brain.close()
        except:
            pass
    
    return results


def test_cli():
    """Test CLI availability."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "clawbrain_cli", "--help"],
            capture_output=True,
            text=True,
            timeout=30
        )
        return {
            "available": result.returncode == 0,
            "output": result.stdout[:200] if result.stdout else None,
        }
    except Exception as e:
        return {"available": False, "error": str(e)}


def test_hook_syntax(platform):
    """Test that handler.js has valid syntax."""
    hook_file = platform["hooks_dir"] / "clawbrain-startup" / "handler.js"
    
    if not hook_file.exists():
        return {"valid": False, "error": "handler.js not found"}
    
    try:
        result = subprocess.run(
            ["node", "--check", str(hook_file)],
            capture_output=True,
            text=True,
            timeout=10
        )
        return {"valid": result.returncode == 0, "error": result.stderr if result.returncode != 0 else None}
    except FileNotFoundError:
        return {"valid": None, "error": "Node.js not available"}
    except Exception as e:
        return {"valid": False, "error": str(e)}


def test_brain_bridge(platform):
    """Test that brain_bridge.py exists and is valid Python."""
    possible_paths = [
        platform["skills_dir"] / "clawbrain" / "scripts" / "brain_bridge.py",
        platform["skills_dir"] / "clawbrain" / "brain" / "scripts" / "brain_bridge.py",
    ]
    
    for path in possible_paths:
        if path.exists():
            try:
                # Use ast.parse instead of py_compile to avoid __pycache__ creation
                import ast
                with open(path, 'r') as f:
                    source = f.read()
                ast.parse(source)
                return {
                    "found": True,
                    "path": str(path),
                    "valid": True,
                }
            except SyntaxError as e:
                return {"found": True, "path": str(path), "valid": False, "error": str(e)}
            except Exception as e:
                return {"found": True, "path": str(path), "valid": False, "error": str(e)}
    
    return {"found": False}


def run_tests():
    """Run all integration tests."""
    print("\n" + "=" * 60)
    print("  ClawBrain OpenClaw Integration Test")
    print("=" * 60)
    print(f"  Date: {datetime.now().isoformat()}")
    print(f"  Python: {sys.version.split()[0]}")
    print("=" * 60 + "\n")
    
    all_passed = True
    
    # Step 1: Detect platform
    log_step("Step 1: Detecting platform")
    platform = detect_platform()
    
    if platform:
        log_success(f"Detected: {platform['name']}")
        log_info(f"Config: {platform['config_dir']}")
    else:
        log_warning("No OpenClaw/ClawdBot directory found")
        log_info("Creating simulated environment for testing...")
        
        # Create simulated environment
        home = Path.home()
        platform = {
            "name": "simulated",
            "config_dir": home / ".openclaw",
            "skills_dir": home / ".openclaw" / "skills",
            "hooks_dir": home / ".openclaw" / "hooks",
            "data_dir": home / ".openclaw" / "data",
            "logs_dir": home / ".openclaw" / "logs",
        }
    
    print()
    
    # Step 2: Check skill installation
    log_step("Step 2: Checking skill installation")
    skill_checks = check_skill_installation(platform)
    
    if skill_checks["skill_dir"]:
        log_success(f"Skill directory: {platform['skills_dir'] / 'clawbrain'}")
    else:
        log_warning("Skill directory not found")
    
    if skill_checks.get("clawbrain_py"):
        log_success("clawbrain.py found")
    if skill_checks.get("skill_json"):
        log_success("skill.json found")
    
    # Also check pip
    pip_info = check_pip_installation()
    if pip_info["installed"]:
        log_success(f"Pip install: v{pip_info['version']}")
    else:
        if not skill_checks["skill_dir"]:
            log_error("ClawBrain not installed!")
            all_passed = False
    
    print()
    
    # Step 3: Check hook installation
    log_step("Step 3: Checking hook installation")
    hook_checks = check_hook_installation(platform)
    
    if hook_checks["hook_dir"]:
        log_success(f"Hook directory: {platform['hooks_dir'] / 'clawbrain-startup'}")
    else:
        log_warning("Hook directory not found")
        log_info("Run 'clawbrain setup' to install hooks")
    
    if hook_checks.get("handler_js"):
        log_success("handler.js found")
        
        # Test syntax
        syntax = test_hook_syntax(platform)
        if syntax.get("valid"):
            log_success("handler.js syntax valid")
        elif syntax.get("valid") is None:
            log_warning(f"Cannot check syntax: {syntax.get('error')}")
        else:
            log_error(f"handler.js syntax error: {syntax.get('error')}")
            all_passed = False
    
    print()
    
    # Step 4: Check brain_bridge.py
    log_step("Step 4: Checking brain_bridge.py")
    bridge = test_brain_bridge(platform)
    
    if bridge["found"]:
        log_success(f"brain_bridge.py found: {bridge['path']}")
        if bridge.get("valid"):
            log_success("brain_bridge.py syntax valid")
        else:
            log_error(f"brain_bridge.py error: {bridge.get('error')}")
            all_passed = False
    else:
        log_warning("brain_bridge.py not found in skill directory")
    
    print()
    
    # Step 5: Test CLI
    log_step("Step 5: Testing CLI")
    cli = test_cli()
    
    if cli["available"]:
        log_success("CLI available and responds to --help")
    else:
        log_error(f"CLI not available: {cli.get('error')}")
        all_passed = False
    
    print()
    
    # Step 6: Test Brain functionality
    log_step("Step 6: Testing Brain functionality")
    brain_results = test_brain_functionality()
    
    if brain_results["import"]:
        log_success("ClawBrain imported successfully")
    else:
        log_error("Failed to import ClawBrain")
        all_passed = False
    
    if brain_results["init"]:
        log_success(f"Brain initialized ({brain_results.get('storage_backend', 'unknown')} storage)")
    else:
        log_error("Failed to initialize Brain")
        all_passed = False
    
    if brain_results["encryption"]:
        log_success("Encryption enabled")
    else:
        log_warning("Encryption not available")
    
    if brain_results["storage"]:
        log_success("Storage backend healthy")
    else:
        log_error("Storage backend issue")
        all_passed = False
    
    if brain_results["remember"]:
        log_success(f"Memory stored: {brain_results.get('memory_id', 'unknown')[:8]}...")
    else:
        log_error("Failed to store memory")
        all_passed = False
    
    if brain_results["recall"]:
        log_success(f"Memory recalled: {brain_results.get('recall_count', 0)} items")
    else:
        log_error("Failed to recall memory")
        all_passed = False
    
    if brain_results["errors"]:
        for err in brain_results["errors"]:
            log_error(err)
    
    print()
    
    # Summary
    print("=" * 60)
    print("  SUMMARY")
    print("=" * 60)
    
    if all_passed:
        log_success("All integration tests passed!")
        print()
        log_info(f"ClawBrain is properly integrated with {platform['name']}")
        return 0
    else:
        log_error("Some tests failed!")
        print()
        log_info("Troubleshooting:")
        print("  1. pip install clawbrain[all]")
        print("  2. clawbrain setup")
        print("  3. Check logs for errors")
        return 1


if __name__ == "__main__":
    sys.exit(run_tests())
```

### tests/test_openclaw_integration.sh

```shell
#!/usr/bin/env bash
#
# ClawBrain OpenClaw Integration Test
# Restarts OpenClaw and verifies ClawBrain skill is loaded
#
# Usage:
#   ./test_openclaw_integration.sh           # Test with auto-detected platform
#   ./test_openclaw_integration.sh openclaw  # Force OpenClaw
#   ./test_openclaw_integration.sh clawdbot  # Force ClawdBot
#

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

log_info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
log_success() { echo -e "${GREEN}✅ $1${NC}"; }
log_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
log_error() { echo -e "${RED}❌ $1${NC}"; }
log_step() { echo -e "${CYAN}▶ $1${NC}"; }

echo ""
echo "========================================"
echo "  ClawBrain OpenClaw Integration Test"
echo "========================================"
echo ""

# Detect or use specified platform
PLATFORM="${1:-auto}"

if [ "$PLATFORM" = "auto" ]; then
    if [ -d "$HOME/.openclaw" ]; then
        PLATFORM="openclaw"
    elif [ -d "$HOME/.clawdbot" ]; then
        PLATFORM="clawdbot"
    else
        log_error "No OpenClaw or ClawdBot installation detected!"
        log_info "Looking for ~/.openclaw or ~/.clawdbot directories"
        exit 1
    fi
fi

# Set paths based on platform
case "$PLATFORM" in
    openclaw)
        SERVICE_NAME="openclaw"
        CONFIG_DIR="$HOME/.openclaw"
        SKILLS_DIR="$HOME/.openclaw/skills"
        HOOKS_DIR="$HOME/.openclaw/hooks"
        LOG_FILE="$HOME/.openclaw/logs/openclaw.log"
        ;;
    clawdbot)
        SERVICE_NAME="clawdbot"
        CONFIG_DIR="$HOME/.clawdbot"
        SKILLS_DIR="$HOME/.clawdbot/skills"
        HOOKS_DIR="$HOME/.clawdbot/hooks"
        LOG_FILE="$HOME/.clawdbot/logs/clawdbot.log"
        ;;
    *)
        log_error "Unknown platform: $PLATFORM"
        log_info "Use 'openclaw' or 'clawdbot'"
        exit 1
        ;;
esac

log_info "Platform: $PLATFORM"
log_info "Config: $CONFIG_DIR"
echo ""

# ============================================================================
# Pre-flight checks
# ============================================================================
log_step "Step 1: Pre-flight checks"

# Check if service exists
if ! systemctl list-unit-files | grep -q "$SERVICE_NAME"; then
    log_warning "Service '$SERVICE_NAME' not found as systemd service"
    log_info "Checking for process..."
    if pgrep -f "$SERVICE_NAME" > /dev/null; then
        log_info "Found running $SERVICE_NAME process"
    else
        log_error "No $SERVICE_NAME service or process found"
        exit 1
    fi
fi

# Check ClawBrain installation
CLAWBRAIN_SKILL="$SKILLS_DIR/clawbrain"
if [ -d "$CLAWBRAIN_SKILL" ]; then
    log_success "ClawBrain skill found at: $CLAWBRAIN_SKILL"
else
    log_warning "ClawBrain skill not found at $CLAWBRAIN_SKILL"
    log_info "Checking pip installation..."
    if python3 -c "import clawbrain" 2>/dev/null; then
        log_success "ClawBrain installed via pip"
    else
        log_error "ClawBrain not installed!"
        log_info "Install with: pip install clawbrain[all]"
        exit 1
    fi
fi

# Check hook installation
CLAWBRAIN_HOOK="$HOOKS_DIR/clawbrain-startup"
if [ -d "$CLAWBRAIN_HOOK" ]; then
    log_success "ClawBrain hook found at: $CLAWBRAIN_HOOK"
else
    log_warning "ClawBrain hook not installed at $HOOKS_DIR"
    log_info "Run 'clawbrain setup' to install hooks"
fi

echo ""

# ============================================================================
# Restart service
# ============================================================================
log_step "Step 2: Restarting $SERVICE_NAME service"

# Check if we can use systemctl
if command -v systemctl &> /dev/null && systemctl list-unit-files | grep -q "$SERVICE_NAME"; then
    log_info "Stopping $SERVICE_NAME..."
    sudo systemctl stop "$SERVICE_NAME" 2>/dev/null || true
    sleep 2
    
    log_info "Starting $SERVICE_NAME..."
    sudo systemctl start "$SERVICE_NAME"
    sleep 3
    
    # Check status
    if systemctl is-active --quiet "$SERVICE_NAME"; then
        log_success "$SERVICE_NAME is running"
    else
        log_error "$SERVICE_NAME failed to start"
        log_info "Check logs with: journalctl -u $SERVICE_NAME -n 50"
        exit 1
    fi
else
    log_warning "systemctl not available or service not registered"
    log_info "Attempting process restart..."
    
    # Kill existing process
    pkill -f "$SERVICE_NAME" 2>/dev/null || true
    sleep 2
    
    # Try to start (this is platform-specific)
    log_warning "Manual restart required - cannot auto-start without systemd"
    log_info "Please start $SERVICE_NAME manually and re-run this script with --check-only"
fi

echo ""

# ============================================================================
# Verify ClawBrain is loaded
# ============================================================================
log_step "Step 3: Verifying ClawBrain is loaded"

# Wait for service to fully initialize
log_info "Waiting for service to initialize..."
sleep 5

# Check logs for ClawBrain
if [ -f "$LOG_FILE" ]; then
    log_info "Checking logs at: $LOG_FILE"
    
    # Look for ClawBrain-related log entries (last 100 lines)
    if tail -100 "$LOG_FILE" 2>/dev/null | grep -qi "clawbrain\|brain"; then
        log_success "Found ClawBrain references in logs"
        echo ""
        log_info "Recent ClawBrain log entries:"
        tail -100 "$LOG_FILE" | grep -i "clawbrain\|brain" | tail -10 | while read line; do
            echo "   $line"
        done
    else
        log_warning "No ClawBrain references found in recent logs"
    fi
else
    log_warning "Log file not found at $LOG_FILE"
fi

# Check if hook was triggered (look for startup hook)
if [ -f "$HOOKS_DIR/clawbrain-startup/handler.js" ]; then
    log_info "Checking if startup hook is registered..."
    
    # Try to find hook registration in config
    if [ -f "$CONFIG_DIR/config.json" ] || [ -f "$CONFIG_DIR/config.yaml" ]; then
        log_success "Config file found"
    fi
fi

echo ""

# ============================================================================
# Test ClawBrain functionality
# ============================================================================
log_step "Step 4: Testing ClawBrain functionality"

# Create a test script
TEST_SCRIPT=$(mktemp)
cat > "$TEST_SCRIPT" << 'PYTHON_TEST'
#!/usr/bin/env python3
import sys
import os

# Add skill path if needed
skill_path = os.path.expanduser("~/.openclaw/skills/clawbrain")
if os.path.exists(skill_path) and skill_path not in sys.path:
    sys.path.insert(0, skill_path)

try:
    from clawbrain import Brain
    print("✅ ClawBrain imported successfully")
    
    # Initialize Brain
    brain = Brain()
    print(f"✅ Brain initialized with {brain.storage_backend} storage")
    
    # Check encryption
    if brain._cipher:
        print("✅ Encryption is enabled")
    else:
        print("⚠️  Encryption not available")
    
    # Health check
    health = brain.health_check()
    storage_ok = health.get("sqlite") or health.get("postgresql")
    if storage_ok:
        print("✅ Storage backend is healthy")
    else:
        print("❌ Storage backend issue")
        sys.exit(1)
    
    # Test remember/recall
    test_memory = brain.remember(
        agent_id="integration-test",
        memory_type="test",
        content="Integration test at " + __import__('datetime').datetime.now().isoformat(),
        key="test_key"
    )
    print(f"✅ Memory stored: {test_memory.id[:8]}...")
    
    # Recall
    memories = brain.recall(agent_id="integration-test", memory_type="test")
    if memories:
        print(f"✅ Memory recalled: {len(memories)} items")
    else:
        print("❌ Failed to recall memory")
        sys.exit(1)
    
    brain.close()
    print("\n🎉 All ClawBrain tests passed!")
    sys.exit(0)
    
except ImportError as e:
    print(f"❌ Failed to import ClawBrain: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
PYTHON_TEST

python3 "$TEST_SCRIPT"
TEST_RESULT=$?
rm -f "$TEST_SCRIPT"

echo ""

# ============================================================================
# Summary
# ============================================================================
echo "========================================"
echo "  Summary"
echo "========================================"

if [ $TEST_RESULT -eq 0 ]; then
    log_success "ClawBrain is properly integrated with $PLATFORM!"
    echo ""
    log_info "ClawBrain is ready to use."
    log_info "Skills directory: $SKILLS_DIR/clawbrain"
    log_info "Hooks directory: $HOOKS_DIR/clawbrain-startup"
    echo ""
    exit 0
else
    log_error "ClawBrain integration test failed!"
    echo ""
    log_info "Troubleshooting steps:"
    echo "  1. Check if ClawBrain is installed: pip show clawbrain"
    echo "  2. Run setup: clawbrain setup"
    echo "  3. Check service logs: journalctl -u $SERVICE_NAME -n 50"
    echo "  4. Verify hooks: ls -la $HOOKS_DIR/"
    echo ""
    exit 1
fi
```

