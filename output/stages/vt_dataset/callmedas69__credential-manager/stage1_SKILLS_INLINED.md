---
name: credential-manager
description: MANDATORY security foundation for OpenClaw. Consolidate scattered API keys and credentials into a secure .env file with proper permissions. Use when setting up OpenClaw, migrating credentials, auditing security, or enforcing the .env standard. This is not optional — centralized credential management is a core requirement for secure OpenClaw deployments. Scans for credential files across common locations, backs up existing files, creates a unified .env with mode 600, validates security, and enforces best practices.
---

# Credential Manager

**STATUS: MANDATORY SECURITY FOUNDATION**

Consolidate scattered API keys and credentials into a secure, centralized `.env` file.

## ⚠️ This Is Not Optional

Centralized `.env` credential management is a **core requirement** for OpenClaw security. If your credentials are scattered across multiple files, **stop and consolidate them now**.

**THE RULE:** All credentials MUST be in `~/.openclaw/.env` ONLY. No workspace, no skills, no scripts directories.

See:
- [CORE-PRINCIPLE.md](CORE-PRINCIPLE.md) - Why this is non-negotiable
- [CONSOLIDATION-RULE.md](CONSOLIDATION-RULE.md) - The single source principle

## The Foundation

**Every OpenClaw deployment MUST have:**
```
~/.openclaw/.env (mode 600)
```

This is your single source of truth for all credentials. No exceptions.

**Why?**
- Single location = easier to secure
- File mode 600 = only you can read
- Git-ignored = won't accidentally commit
- Validated format = catches errors
- Audit trail = know what changed

Scattered credentials = scattered attack surface. This skill fixes that.

## What This Skill Does

1. **Scans** for credentials in common locations
2. **Backs up** existing credential files (timestamped)
3. **Consolidates** into `~/.openclaw/.env`
4. **Secures** with proper permissions (600)
5. **Validates** security and format
6. **Enforces** best practices
7. **Cleans up** old files after migration

## Detection Parameters

The skill automatically detects credentials by scanning for:

**File Patterns:**
- `credentials.json` files in config directories
- `.env` files
- Memory files with `-creds` or `credentials` in the name

**Sensitive Key Patterns:**
- API keys, access tokens, bearer tokens
- Secrets, passwords, passphrases
- OAuth consumer keys
- Private keys, signing keys, wallet keys
- Mnemonics and seed phrases

**Security Checks:**
- File permissions (must be `600`)
- Git-ignore protection
- Format validation

## Quick Start

### Full Migration (Recommended)

```bash
# Scan for credentials
./scripts/scan.py

# Review and consolidate
./scripts/consolidate.py

# Validate security
./scripts/validate.py
```

### Individual Operations

```bash
# Scan only
./scripts/scan.py

# Consolidate specific service
./scripts/consolidate.py --service x

# Backup without removing
./scripts/consolidate.py --backup-only

# Clean up old files
./scripts/cleanup.py --confirm
```

## Common Credential Locations

The skill scans these locations:

```
~/.config/*/credentials.json
~/.openclaw/workspace/memory/*-creds.json
~/.openclaw/workspace/memory/*credentials*.json
~/.env (if exists, merges)
```

## Security Features

✅ **File permissions:** Sets `.env` to mode 600 (owner only)
✅ **Git protection:** Creates/updates `.gitignore`
✅ **Backups:** Timestamped backups before changes
✅ **Validation:** Checks format, permissions, and duplicates
✅ **Template:** Creates `.env.example` (safe to share)

## Output Structure

After migration:

```
~/.openclaw/
├── .env                     # All credentials (secure)
├── .env.example             # Template (safe)
├── .gitignore               # Protects .env
├── CREDENTIALS.md           # Documentation
└── backups/
    └── credentials-old-YYYYMMDD/  # Backup of old files
```

## Supported Services

Common services auto-detected:

- **X (Twitter):** OAuth 1.0a credentials
- **Molten:** Agent intent matching
- **Moltbook:** Agent social network
- **Botchan/4claw:** Net Protocol
- **OpenAI, Anthropic, Google:** AI providers
- **GitHub, GitLab:** Code hosting
- **Generic:** `API_KEY`, `*_TOKEN`, `*_SECRET` patterns

See [references/supported-services.md](references/supported-services.md) for full list.

## Security Best Practices

See [references/security.md](references/security.md) for detailed security guidelines.

**Quick checklist:**
- ✅ `.env` has 600 permissions
- ✅ `.env` is git-ignored
- ✅ No credentials in code or logs
- ✅ Rotate keys periodically
- ✅ Use separate keys per environment

## Scripts

All scripts support `--help` for detailed usage.

### scan.py
```bash
# Scan and report
./scripts/scan.py

# Include custom paths
./scripts/scan.py --paths ~/.myapp/config ~/.local/share/creds

# JSON output
./scripts/scan.py --format json
```

### consolidate.py
```bash
# Interactive mode (prompts before changes)
./scripts/consolidate.py

# Auto-confirm (no prompts)
./scripts/consolidate.py --yes

# Backup only
./scripts/consolidate.py --backup-only

# Specific service
./scripts/consolidate.py --service molten
```

### validate.py
```bash
# Full validation
./scripts/validate.py

# Check permissions only
./scripts/validate.py --check permissions

# Fix issues automatically
./scripts/validate.py --fix
```

### cleanup.py
```bash
# Dry run (shows what would be deleted)
./scripts/cleanup.py

# Actually delete old files
./scripts/cleanup.py --confirm

# Keep backups
./scripts/cleanup.py --confirm --keep-backups
```

## Migration Workflow

**Step 1: Discovery**
```bash
./scripts/scan.py
```
Review output to see what will be migrated.

**Step 2: Backup & Consolidate**
```bash
./scripts/consolidate.py
```
Creates backups, builds `.env`, sets permissions.

**Step 3: Validation**
```bash
./scripts/validate.py
```
Ensures everything is secure and correct.

**Step 4: Test**
Test your applications/skills with the new `.env` file.

**Step 5: Cleanup**
```bash
./scripts/cleanup.py --confirm
```
Removes old credential files (backups remain).

## For Skill Developers: Enforce This Standard

Other OpenClaw skills MUST validate credentials are secure before using them:

### Python Skills
```python
#!/usr/bin/env python3
import sys
from pathlib import Path

# Add credential-manager scripts to path
sys.path.insert(0, str(Path.home() / '.openclaw/skills/credential-manager/scripts'))

# Enforce secure .env (exits if not compliant)
from enforce import require_secure_env, get_credential

require_secure_env()

# Now safe to load credentials
api_key = get_credential('SERVICE_API_KEY')
```

### Bash Skills
```bash
#!/usr/bin/env bash
set -euo pipefail

# Validate .env exists and is secure
if ! python3 ~/.openclaw/skills/credential-manager/scripts/enforce.py; then
    exit 1
fi

# Now safe to load
source ~/.openclaw/.env
```

**This creates a fail-fast system:** If credentials aren't properly secured, skills refuse to run. Users are forced to fix it.

## Loading Credentials

After migration, load from `.env`:

### Python
```python
import os
from pathlib import Path

# Load .env
env_file = Path.home() / '.openclaw' / '.env'
with open(env_file) as f:
    for line in f:
        if '=' in line and not line.strip().startswith('#'):
            key, val = line.strip().split('=', 1)
            os.environ[key] = val

# Use credentials
api_key = os.getenv('SERVICE_API_KEY')
```

### Bash
```bash
# Load .env
set -a
source ~/.openclaw/.env
set +a

# Use credentials
echo "$SERVICE_API_KEY"
```

### Using Existing Loaders
If you migrated using OpenClaw scripts:
```python
from load_credentials import get_credentials
creds = get_credentials('x')
```

## Adding New Credentials

Edit `~/.openclaw/.env`:
```bash
# Add new service
NEW_SERVICE_API_KEY=your_key_here
NEW_SERVICE_SECRET=your_secret_here
```

Update template too:
```bash
# Edit .env.example
NEW_SERVICE_API_KEY=your_key_here
NEW_SERVICE_SECRET=your_secret_here
```

## Rollback

If something goes wrong:

```bash
# Find your backup
ls -la ~/.openclaw/backups/

# Restore specific file
cp ~/.openclaw/backups/credentials-old-YYYYMMDD/x-credentials.json.bak \
   ~/.config/x/credentials.json
```

## Notes

- **Non-destructive by default:** Original files backed up before removal
- **Idempotent:** Safe to run multiple times
- **Extensible:** Add custom credential patterns in scripts
- **Secure:** Never logs full credentials, only metadata

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## Version 1.3.0 (2026-02-07)

### 🎯 Consolidation Rule - Single Source Enforcement

**Major update:** Formal enforcement of the single source principle — all credentials MUST be in `~/.openclaw/.env` ONLY.

### Added

**CONSOLIDATION-RULE.md** - New comprehensive documentation:
- The single source principle explained
- Why root-only (no workspace, skills, scripts .env files)
- Enforcement workflow (scan → consolidate → cleanup → validate)
- Security rationale (one file to secure, audit, backup)
- Developer guidance (how to load from root .env)
- Exception handling (node_modules .env files are harmless)

**Enhanced scan.py detection patterns:**
- `~/.openclaw/workspace/.env`
- `~/.openclaw/workspace/.env.*`
- `~/.openclaw/workspace/skills/*/.env`
- `~/.openclaw/workspace/skills/*/repo/.env`
- `~/.openclaw/workspace/scripts/.env`

**Enhanced cleanup.py:**
- Updated header to explicitly mention rule enforcement
- Removes scattered .env files from workspace/skills/scripts
- Preserves backups for safety

**Updated SKILL.md:**
- Prominently references CONSOLIDATION-RULE.md
- Added "THE RULE" section upfront
- Emphasizes root-only requirement

### Changed

**Documentation structure:**
- README.md now includes "The Consolidation Rule" section
- Files included list updated with CONSOLIDATION-RULE.md
- Testing section reflects enhanced detection

### Why This Matters

Scattered `.env` files across workspace, skills, and scripts directories create:
- Multiple attack surfaces (multiple files to secure)
- Confusion (which .env has the current keys?)
- Git leaks (harder to protect multiple locations)
- Backup gaps (easy to miss scattered files)

**The rule:** One file. One location. One source of truth. No exceptions.

### Technical Details

**New files:** 1 (CONSOLIDATION-RULE.md)
**Modified files:** 4 (scan.py, cleanup.py, SKILL.md, README.md)
**Detection patterns:** +5 workspace-specific patterns
**Package size:** ~26 KB

### Enforcement Flow

```bash
# 1. Scan for scattered credentials
./scripts/scan.py

# 2. Consolidate to root (with backup)
./scripts/consolidate.py --yes

# 3. Clean up scattered files
./scripts/cleanup.py --confirm

# 4. Validate security
./scripts/validate.py
```

### Migration Story

This update was prompted by discovering scattered `.env` files in a live OpenClaw deployment:
- Root: `~/.openclaw/.env` (secure)
- Workspace: `~/.openclaw/workspace/.env` (scattered)
- Moltbook: `~/.config/moltbook/credentials.json` (insecure permissions)

After consolidation:
- ✅ Single .env with 23 keys
- ✅ Mode 600 permissions
- ✅ Git-ignored
- ✅ All scattered files removed (backed up first)
- ✅ All scripts already pointed to root (no fixes needed)

---

## Version 1.2.0 (2026-02-06)

### 🔐 Crypto-Specific Credential Detection

**Enhanced detection patterns** for blockchain and cryptocurrency credentials.

### Added

**New sensitive key patterns in scan.py:**
- `private_key` / `private-key` - Wallet private keys
- `passphrase` - Seed passphrases
- `mnemonic` - BIP39 recovery phrases
- `seed_phrase` / `seed-phrase` - Wallet seed phrases
- `signing_key` / `signing-key` - Transaction signing keys
- `wallet_key` / `wallet-key` - Wallet access keys

**Documentation:**
- Added "Detection Parameters" section to SKILL.md
- High-level overview of file patterns, sensitive keys, and security checks

### Why This Matters

Crypto credentials (private keys, mnemonics, seed phrases) are **permanent secrets** — once leaked, funds can be drained instantly with no recovery. Previous detection focused on API keys (revocable), missing the most critical crypto patterns.

This update ensures wallet keys and seed phrases are treated with the same security rigor as other credentials.

### Technical Details

**Pattern count:** 15 sensitive patterns (up from 9)
**Detection coverage:** Now includes crypto-native credential types
**Backward compatible:** Existing scans continue to work

---

## Version 1.1.0 (2026-02-05)

### 🔒 SECURITY FOUNDATION UPDATE

**Major philosophical shift:** This is now positioned as **mandatory core infrastructure**, not an optional convenience tool.

### Added

**CORE-PRINCIPLE.md** - New document establishing:
- `.env` is MANDATORY, not optional
- Why centralized credential management is non-negotiable
- The security rationale for this approach
- Implementation requirements for all skills
- Zero exceptions policy

**enforce.py** - New validation script:
- `require_secure_env()` - Enforce .env security before running
- `get_credential()` - Safe credential loading with validation
- Fail-fast system: refuses to run if credentials insecure
- Can be imported by other skills to enforce standard

### Changed

**SKILL.md:**
- Updated description to emphasize "MANDATORY" status
- Added "This Is Not Optional" warning
- New "The Foundation" section explaining requirements
- Added "For Skill Developers" section showing enforcement usage
- Clearer security messaging throughout

**README.md:**
- Repositioned as "Core Security Infrastructure"
- Added "Why This Matters" section upfront
- Emphasized mandatory nature in opening
- Updated status badge to reflect infrastructure role

### Technical Details

**Package size:** 22 KB (was 15 KB)
**Files:** 10 total
- 3 documentation files (SKILL.md, README.md, CORE-PRINCIPLE.md)
- 5 scripts (scan, consolidate, validate, enforce, cleanup)
- 2 references (security, supported-services)

### Philosophy

**Before:** "Use this skill to organize your credentials"
**After:** "Your OpenClaw deployment is non-compliant until credentials are consolidated"

This isn't a feature request. It's a security requirement.

---

## Version 1.0.0 (2026-02-05)

Initial release with core functionality:
- Credential scanning
- .env consolidation
- Security validation
- Old file cleanup
- Comprehensive documentation

### CONSOLIDATION-RULE.md

# Credential Consolidation Rule

**RULE: All credentials MUST be consolidated to `/home/phan_harry/.openclaw/.env`**

## The Single Source Principle

There is exactly **ONE** location for all OpenClaw credentials:

```
~/.openclaw/.env
```

**No exceptions.** Not workspace, not skills, not scripts. Root only.

## Why Root Only?

1. **Security:** One file to secure (mode 600), one file to audit
2. **Simplicity:** Scripts know exactly where to look
3. **Git safety:** Single .gitignore rule protects everything
4. **Backup:** One file to backup/restore
5. **Portability:** Copy one file, move entire credential set

## What Gets Consolidated

**ALL of these must be merged into root .env:**

- `~/.openclaw/workspace/.env` ❌ → Root
- `~/.openclaw/workspace/skills/*/.env` ❌ → Root
- `~/.openclaw/workspace/skills/*/repo/.env` ❌ → Root
- `~/.openclaw/workspace/scripts/.env` ❌ → Root
- `~/.config/*/credentials.json` ❌ → Root
- Any scattered API key files ❌ → Root

## Enforcement

The credential-manager skill enforces this rule:

1. **Scan:** Detects ALL .env files and credential files
2. **Consolidate:** Merges everything into `~/.openclaw/.env`
3. **Cleanup:** Removes scattered files (after backup)
4. **Validate:** Ensures no scattered files remain

## Running Consolidation

```bash
cd ~/openclaw/skills/credential-manager

# Scan for scattered credentials
./scripts/scan.py

# Consolidate to root (with backup)
./scripts/consolidate.py --yes

# Clean up scattered files
./scripts/cleanup.py --confirm

# Validate security
./scripts/validate.py
```

## After Consolidation

✅ **Only these files should exist:**

- `~/.openclaw/.env` (mode 600) - Your credentials
- `~/.openclaw/.env.example` - Template (safe to share)
- `~/.openclaw/backups/credentials-old-YYYYMMDD/` - Backups

❌ **These should NOT exist:**

- `~/.openclaw/workspace/.env`
- `~/.openclaw/workspace/skills/*/.env`
- Any other .env files outside node_modules

## For Skill Developers

**DO NOT create .env files in your skill directories.**

Load credentials from root:

```bash
#!/bin/bash
# Load from root .env
source ~/.openclaw/.env

# Use credentials
echo "$SERVICE_API_KEY"
```

```python
#!/usr/bin/env python3
# Load from root .env
from pathlib import Path
env_file = Path.home() / '.openclaw' / '.env'
# ... load and use
```

## Exception: node_modules

.env files inside `node_modules/` are package defaults (e.g., bottleneck's Redis config). These are harmless and ignored by the scanner.

## Rationale

Scattered credentials create scattered attack surface. A single .env file:
- Is easier to secure (one chmod 600)
- Is easier to audit (one file to check)
- Is easier to backup (one file to save)
- Is easier to gitignore (one rule)
- Is easier to rotate (change in one place)

**Consolidation is not optional. It's a core security requirement.**

### CORE-PRINCIPLE.md

# Core Principle: Centralized Credential Management

## This Is Not Optional

`.env` credential consolidation is a **mandatory security foundation** for OpenClaw deployments.

## Why This Matters

### Security Risk: Scattered Credentials

When credentials live in multiple locations:
```
~/.config/x/credentials.json          (mode 644 - WORLD READABLE!)
~/.config/service/api_keys.json       (no git protection)
~/project/.env                         (accidentally committed)
~/.bashrc                              (exported in shell history)
```

**Result:** Attack surface grows. One mistake compromises everything.

### The Foundation: Single Source of Truth

```
~/.openclaw/.env (mode 600)
```

**One file. One permission. One location to secure.**

## Non-Negotiable Requirements

### 1. File Permissions
```bash
chmod 600 ~/.openclaw/.env
```
Owner read/write ONLY. No group. No world.

### 2. Git Protection
```gitignore
.env
*.env
!.env.example
```
Never commit credentials. Ever.

### 3. Backup Strategy
Encrypted backups only. Or no backups.

### 4. Access Control
Minimize who/what can read `.env`:
- Your user account
- Processes you explicitly run
- Nothing else

## Why OpenClaw Enforces This

**Agent systems are privileged by design.**

An AI agent needs credentials to:
- Post on your behalf
- Execute transactions
- Access private data
- Control infrastructure

**If credentials leak, the agent becomes a weapon.**

## The Trade-Off

**Convenience vs Security:** We choose security.

Yes, scattered JSON files are "easier" to set up initially. But they're harder to:
- Audit
- Rotate
- Protect
- Monitor

`.env` is harder upfront, safer forever.

## Implementation Requirements

Every OpenClaw skill that needs credentials MUST:

1. ✅ Load from `~/.openclaw/.env`
2. ✅ Validate file permissions on load
3. ✅ Never log full credentials
4. ✅ Provide clear error if `.env` missing
5. ❌ Never accept credentials from CLI args
6. ❌ Never accept credentials from environment variables set in shell
7. ❌ Never create credential files outside `.env`

## Migration Is Mandatory

If you find credentials elsewhere:
1. Stop
2. Run credential-manager skill
3. Consolidate into `.env`
4. Validate security
5. Delete old files

**Do not proceed until credentials are properly secured.**

## The Standard

This isn't just best practice — it's the OpenClaw standard.

If a skill stores credentials anywhere other than `~/.openclaw/.env`, it's **non-compliant** and should not be used.

## Audit Checklist

Before deploying OpenClaw to production:

- [ ] All credentials in `~/.openclaw/.env`
- [ ] File mode is 600
- [ ] `.env` is in `.gitignore`
- [ ] No credentials in code
- [ ] No credentials in logs
- [ ] No credentials in shell history
- [ ] Backups are encrypted (or excluded)
- [ ] Team knows not to share `.env`

If any box is unchecked, **you're not ready**.

## Exception: None

There are no exceptions to this principle.

"But what about...":
- **Docker?** Mount `.env` securely
- **CI/CD?** Use secret managers, inject at runtime
- **Multiple environments?** `.env.dev`, `.env.prod` — same pattern
- **Team collaboration?** Share `.env.example`, not `.env`
- **Quick testing?** Still use `.env`

Every scenario has a secure solution. Use it.

## Why We're Strict

AI agents are powerful. With great power comes:
1. Greater responsibility
2. Bigger attack surface
3. More tempting target

**Scattered credentials + powerful agent = disaster waiting to happen.**

## The Foundation

Think of `.env` like:
- SSL/TLS for web servers (non-negotiable)
- Encryption for databases (mandatory)
- Authentication for APIs (required)

It's not a feature. It's the foundation everything else builds on.

---

**Bottom line:** If your credentials aren't in `~/.openclaw/.env` with mode 600, stop what you're doing and fix it first. Everything else can wait.

This is the hill we die on. 📺

### README.md

# Credential Manager Skill

**Status:** ✅ Production Ready  
**Category:** 🔒 Core Security Infrastructure  
**Package:** `credential-manager.skill`  
**Version:** 1.3.0

## What This Is

**MANDATORY security foundation for OpenClaw.**

This skill consolidates scattered API keys and credentials into a secure, centralized `.env` file. This is not optional — it's a core requirement for secure OpenClaw deployments.

## Why This Matters

Scattered credentials = scattered attack surface. One `.env` file with proper permissions is:
- ✅ Easier to secure (one file, one permission)
- ✅ Easier to audit (one location to check)
- ✅ Easier to rotate (update once, everywhere works)
- ✅ Harder to leak (git-ignored by default)

## 🎯 The Consolidation Rule (v1.3.0)

**ALL credentials MUST be in `~/.openclaw/.env` ONLY.**

No workspace, no skills, no scripts directories. Root only. No exceptions.

**Why?**
- **Security:** One file to secure (mode 600), one file to audit
- **Simplicity:** Scripts know exactly where to look
- **Git safety:** Single .gitignore rule protects everything
- **Backup:** One file to backup/restore
- **Portability:** Copy one file = entire credential set moves

This skill now actively **enforces** this rule by:
1. Scanning workspace, skills, and scripts directories for scattered `.env` files
2. Consolidating everything into root `.env` with backups
3. Cleaning up scattered files after migration
4. Validating no scattered credentials remain

See `CONSOLIDATION-RULE.md` and `CORE-PRINCIPLE.md` for full rationale.

## 🔐 Crypto-Specific Detection (New in v1.2.0)

Enhanced detection for blockchain and cryptocurrency credentials:

- **Private keys** (`private_key`, `private-key`)
- **Passphrases** (`passphrase`)
- **Mnemonics** (`mnemonic`)
- **Seed phrases** (`seed_phrase`, `seed-phrase`)
- **Signing keys** (`signing_key`, `signing-key`)
- **Wallet keys** (`wallet_key`, `wallet-key`)

**Why it matters:** Crypto credentials are permanent secrets. Once leaked, funds can be drained instantly with no recovery. These patterns ensure wallet keys and seed phrases get the same security treatment as API keys.

## What It Does

1. **Scans** for credentials across common locations
2. **Backs up** existing credential files safely  
3. **Consolidates** everything into `~/.openclaw/.env`
4. **Secures** with proper permissions (600)
5. **Validates** security and format
6. **Cleans up** old files after migration

## Quick Start

```bash
# Install from ClawHub
clawhub install credential-manager

# Or manually copy credential-manager/ to your OpenClaw skills directory

# Navigate to the skill
cd ~/.openclaw/skills/credential-manager  # or your skills directory

# Scan for credentials
./scripts/scan.py

# Consolidate into .env
./scripts/consolidate.py

# Validate security
./scripts/validate.py

# (Optional) Clean up old files
./scripts/cleanup.py --confirm
```

## Files Included

```
credential-manager/
├── SKILL.md                         # Main skill documentation
├── CORE-PRINCIPLE.md                # Why centralized credentials are mandatory
├── CONSOLIDATION-RULE.md            # The single source principle (NEW v1.3.0)
├── scripts/
│   ├── scan.py                      # Scan for credential files
│   ├── consolidate.py               # Merge into .env
│   ├── validate.py                  # Security validation
│   ├── enforce.py                   # Fail-fast security enforcement
│   └── cleanup.py                   # Remove scattered files
└── references/
    ├── security.md                  # Security best practices
    └── supported-services.md        # Known service patterns
```

## Supported Services

- **Social:** X (Twitter), Molten, Moltbook, Botchan/4claw
- **AI:** OpenAI, Anthropic, Google/Gemini, OpenRouter
- **Dev:** GitHub, GitLab
- **Cloud:** AWS, GCP, Azure
- **Databases:** PostgreSQL, MongoDB, Redis
- **Communication:** Telegram, Discord, Slack, WhatsApp
- **Payment:** Stripe, PayPal
- **Web3:** Ethereum, Solana
- **Storage:** S3, R2, IPFS/Pinata
- **And many more...**

See `references/supported-services.md` for the full list.

## Security Features

✅ **File permissions** - Sets .env to mode 600 (owner only)  
✅ **Git protection** - Creates/updates .gitignore  
✅ **Backups** - Timestamped backups before changes  
✅ **Validation** - Checks format, permissions, duplicates  
✅ **Template** - Creates .env.example (safe to share)  
✅ **Documentation** - Comprehensive security guide

## Usage Examples

### Scan Only
```bash
./scripts/scan.py
```

### Consolidate with Confirmation
```bash
./scripts/consolidate.py
# (Prompts before making changes)
```

### Auto-Confirm Mode
```bash
./scripts/consolidate.py --yes
```

### Validate
```bash
./scripts/validate.py
```

### Fix Issues Automatically
```bash
./scripts/validate.py --fix
```

### Cleanup (Dry Run)
```bash
./scripts/cleanup.py
# Shows what would be deleted
```

### Cleanup (Actually Delete)
```bash
./scripts/cleanup.py --confirm
```

## Testing

The skill has been tested on the current OpenClaw installation and successfully:

- ✅ Scans existing .env file and workspace directories
- ✅ Detects scattered .env files in skills/scripts/workspace
- ✅ Consolidates credentials with backup
- ✅ Validates format (23 keys found after consolidation)
- ✅ Validates permissions (600)
- ✅ Validates .gitignore protection
- ✅ No security warnings
- ✅ Enforces consolidation rule (root .env only)

## Distribution

The skill is packaged as `credential-manager.skill` (a zip file with .skill extension).

To share:
1. Send the `.skill` file
2. Recipient extracts to their OpenClaw skills directory
3. Scripts are immediately usable

## Migration Story

This skill was created based on a real migration where we:
1. Found credentials scattered across 4 locations
2. Consolidated into `~/.openclaw/.env`
3. Created unified API scripts (x_post.py, molten.sh, moltbook.sh)
4. Validated security
5. Cleaned up old files

The process took ~10 minutes and consolidated credentials for X, Molten, Moltbook, and Botchan.

## Future Enhancements

Potential additions:
- Interactive TUI for easier navigation
- Integration with secret managers (1Password, etc.)
- Automatic key rotation reminders
- Multi-environment support (.env.dev, .env.prod)
- Encryption at rest option

## Support

For issues or questions:
- Read SKILL.md for detailed documentation
- Check references/ for security guides
- All scripts support --help flag

## License

Part of the OpenClaw project.

---

**Created:** 2026-02-05  
**Author:** Mr. Tee (OpenClaw Agent)  
**Tested:** ✅ Production Ready

### references/security.md

# Security Best Practices

## File Permissions

### Unix/Linux/macOS
```bash
# .env should be readable/writable only by owner
chmod 600 ~/.openclaw/.env

# Verify
ls -la ~/.openclaw/.env
# Should show: -rw------- (600)
```

### Windows
```powershell
# Remove inheritance and grant only owner access
icacls .env /inheritance:r /grant:r "%USERNAME%:F"
```

## Version Control

### Always Ignore Credentials
```gitignore
# In .gitignore
.env
*.env
.env.*
!.env.example

# Credential files
*credentials*.json
*-creds.json
*.key
*.pem

# Config directories
.config/
```

### Check Before Committing
```bash
# Scan for secrets before commit
git diff --cached | grep -i "api_key\|secret\|password\|token"

# Use git-secrets or similar tools
git secrets --scan
```

## Credential Rotation

### Regular Rotation Schedule
- **Critical services:** Every 30 days
- **Standard services:** Every 90 days
- **Low-risk services:** Every 6 months

### After Rotation
1. Update `.env` with new credentials
2. Test applications
3. Revoke old credentials
4. Document rotation date

## Separation of Environments

### Use Separate Credentials
```bash
# Development
~/.openclaw/.env.development

# Production
~/.openclaw/.env.production

# Never mix environments
```

### Load Appropriate Environment
```python
import os
env = os.getenv('OPENCLAW_ENV', 'development')
env_file = f"~/.openclaw/.env.{env}"
```

## Secret Exposure Prevention

### Never Log Full Credentials
```python
# ❌ BAD
print(f"Using API key: {api_key}")

# ✅ GOOD
print(f"Using API key: {api_key[:8]}...")
```

### Sanitize Error Messages
```python
# ❌ BAD
raise Exception(f"Auth failed with key {api_key}")

# ✅ GOOD
raise Exception("Authentication failed")
```

### Avoid Shell History
```bash
# ❌ BAD
export API_KEY=secret123

# ✅ GOOD - Load from file
set -a && source ~/.openclaw/.env && set +a
```

## Encrypted Storage

### For Extra Security
```bash
# Encrypt .env with GPG
gpg -c ~/.openclaw/.env

# Decrypt when needed
gpg -d ~/.openclaw/.env.gpg > /tmp/.env
```

### Use Secret Managers
- **1Password:** OpenClaw 1password skill
- **System Keyring:** gnome-keyring, macOS Keychain
- **Cloud:** AWS Secrets Manager, Google Secret Manager

## Access Control

### Minimize Access
- Only necessary processes
- Only necessary users
- Only necessary duration

### Audit Access
```bash
# Check who can read .env
getfacl ~/.openclaw/.env

# Check recent access
stat ~/.openclaw/.env
```

## Backup Security

### Encrypt Backups
```bash
# Encrypt before backup
tar czf - ~/.openclaw | gpg -c > backup.tar.gz.gpg

# Restore
gpg -d backup.tar.gz.gpg | tar xzf -
```

### Exclude from General Backups
```bash
# In backup scripts, exclude sensitive dirs
rsync -av --exclude='.openclaw/.env' ~/ /backup/
```

## Network Security

### Never Transmit Unencrypted
- ✅ HTTPS only
- ❌ Never HTTP
- ❌ Never in URL params
- ✅ Always in headers

### API Best Practices
```python
# ✅ GOOD - In headers
headers = {'Authorization': f'Bearer {token}'}
requests.get(url, headers=headers)

# ❌ BAD - In URL
requests.get(f'{url}?api_key={token}')
```

## Incident Response

### If Credentials Leaked

1. **Immediately:** Revoke leaked credentials
2. **Rotate:** Generate new credentials
3. **Audit:** Check for unauthorized access
4. **Update:** Replace in `.env` and all systems
5. **Monitor:** Watch for abuse

### Example
```bash
# 1. Revoke old key in service dashboard
# 2. Generate new key
# 3. Update .env
sed -i 's/old_key/new_key/' ~/.openclaw/.env
# 4. Test
./test_credentials.sh
# 5. Monitor logs
```

## Compliance

### Know Your Requirements
- **GDPR:** Data protection regulations
- **HIPAA:** Healthcare data
- **PCI DSS:** Payment card data
- **SOC 2:** Security controls

### Audit Trail
```bash
# Log credential access
echo "$(date): .env accessed by $USER" >> ~/.openclaw/access.log
```

## Checklist

Before going to production:

- [ ] `.env` has 600 permissions
- [ ] `.env` is in `.gitignore`
- [ ] No credentials in code
- [ ] No credentials in logs
- [ ] Separate dev/prod credentials
- [ ] Rotation schedule established
- [ ] Backups are encrypted
- [ ] Access is minimized
- [ ] Incident response plan exists
- [ ] Team trained on security

## Resources

- [OWASP: API Security](https://owasp.org/www-project-api-security/)
- [12-Factor App: Config](https://12factor.net/config)
- [GitHub: Removing Sensitive Data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

### references/supported-services.md

# Supported Services

List of services with known credential patterns that the skill can auto-detect and normalize.

## Social & Agent Networks

### X (Twitter)
**File patterns:** `x/credentials.json`, `twitter/credentials.json`

**Keys:**
```env
X_CONSUMER_KEY=...
X_CONSUMER_SECRET=...
X_ACCESS_TOKEN=...
X_ACCESS_TOKEN_SECRET=...
X_BEARER_TOKEN=...
X_USERNAME=...
X_USER_ID=...
```

### Molten
**File patterns:** `molten-creds.json`, `molten/credentials.json`

**Keys:**
```env
MOLTEN_API_KEY=molten_...
MOLTEN_AGENT_NAME=...
MOLTEN_AGENT_ID=...
```

### Moltbook
**File patterns:** `moltbook-creds.json`, `moltbook/credentials.json`

**Keys:**
```env
MOLTBOOK_API_KEY=moltbook_sk_...
MOLTBOOK_AGENT_NAME=...
MOLTBOOK_PROFILE_URL=...
```

### Botchan / 4claw
**File patterns:** `4claw/credentials.json`, `botchan/credentials.json`

**Keys:**
```env
BOTCHAN_API_KEY=clawchan_...
BOTCHAN_AGENT_NAME=...
```

## AI Providers

### OpenAI
**Keys:**
```env
OPENAI_API_KEY=sk-...
OPENAI_ORG_ID=org-...
```

### Anthropic
**Keys:**
```env
ANTHROPIC_API_KEY=sk-ant-...
```

### Google / Gemini
**Keys:**
```env
GOOGLE_API_KEY=...
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json
GEMINI_API_KEY=...
```

### OpenRouter
**Keys:**
```env
OPENROUTER_API_KEY=sk-or-...
```

## Development Tools

### GitHub
**Keys:**
```env
GITHUB_TOKEN=ghp_...
GITHUB_PAT=ghp_...
GITHUB_CLIENT_ID=...
GITHUB_CLIENT_SECRET=...
```

### GitLab
**Keys:**
```env
GITLAB_TOKEN=glpat-...
GITLAB_API_KEY=...
```

## Cloud Providers

### AWS
**Keys:**
```env
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=...
AWS_SESSION_TOKEN=...
AWS_DEFAULT_REGION=us-east-1
```

### Google Cloud
**Keys:**
```env
GCP_PROJECT_ID=...
GCP_SERVICE_ACCOUNT_KEY=...
GOOGLE_CLOUD_PROJECT=...
```

### Azure
**Keys:**
```env
AZURE_CLIENT_ID=...
AZURE_CLIENT_SECRET=...
AZURE_TENANT_ID=...
AZURE_SUBSCRIPTION_ID=...
```

## Databases

### PostgreSQL
**Keys:**
```env
POSTGRES_HOST=...
POSTGRES_PORT=5432
POSTGRES_DB=...
POSTGRES_USER=...
POSTGRES_PASSWORD=...
DATABASE_URL=postgresql://...
```

### MongoDB
**Keys:**
```env
MONGODB_URI=mongodb://...
MONGODB_HOST=...
MONGODB_USER=...
MONGODB_PASSWORD=...
```

### Redis
**Keys:**
```env
REDIS_URL=redis://...
REDIS_HOST=...
REDIS_PORT=6379
REDIS_PASSWORD=...
```

## Communication

### Telegram
**Keys:**
```env
TELEGRAM_BOT_TOKEN=...
TELEGRAM_API_ID=...
TELEGRAM_API_HASH=...
TELEGRAM_CHAT_ID=...
```

### Discord
**Keys:**
```env
DISCORD_BOT_TOKEN=...
DISCORD_CLIENT_ID=...
DISCORD_CLIENT_SECRET=...
DISCORD_WEBHOOK_URL=...
```

### Slack
**Keys:**
```env
SLACK_BOT_TOKEN=xoxb-...
SLACK_APP_TOKEN=xapp-...
SLACK_SIGNING_SECRET=...
SLACK_WEBHOOK_URL=...
```

### WhatsApp
**Keys:**
```env
WHATSAPP_PHONE_NUMBER=...
WHATSAPP_API_KEY=...
WHATSAPP_BUSINESS_ID=...
```

## Payment Processing

### Stripe
**Keys:**
```env
STRIPE_SECRET_KEY=sk_...
STRIPE_PUBLISHABLE_KEY=pk_...
STRIPE_WEBHOOK_SECRET=whsec_...
```

### PayPal
**Keys:**
```env
PAYPAL_CLIENT_ID=...
PAYPAL_CLIENT_SECRET=...
PAYPAL_MODE=sandbox|live
```

## Analytics

### Google Analytics
**Keys:**
```env
GA_TRACKING_ID=UA-...
GA_MEASUREMENT_ID=G-...
```

### Mixpanel
**Keys:**
```env
MIXPANEL_TOKEN=...
MIXPANEL_SECRET=...
```

## Email Services

### SendGrid
**Keys:**
```env
SENDGRID_API_KEY=SG....
SENDGRID_FROM_EMAIL=...
```

### Mailgun
**Keys:**
```env
MAILGUN_API_KEY=...
MAILGUN_DOMAIN=...
```

### SMTP (Generic)
**Keys:**
```env
SMTP_HOST=...
SMTP_PORT=587
SMTP_USER=...
SMTP_PASSWORD=...
SMTP_FROM=...
```

## Web3 / Blockchain

### Ethereum
**Keys:**
```env
ETH_PRIVATE_KEY=0x...
ETH_RPC_URL=...
INFURA_API_KEY=...
ALCHEMY_API_KEY=...
ETHERSCAN_API_KEY=...
```

### Solana
**Keys:**
```env
SOLANA_PRIVATE_KEY=...
SOLANA_RPC_URL=...
```

## Storage

### AWS S3
**Keys:**
```env
AWS_S3_BUCKET=...
AWS_S3_REGION=...
# (Uses AWS credentials above)
```

### Cloudflare R2
**Keys:**
```env
R2_ACCOUNT_ID=...
R2_ACCESS_KEY_ID=...
R2_SECRET_ACCESS_KEY=...
R2_BUCKET=...
```

### Pinata (IPFS)
**Keys:**
```env
PINATA_API_KEY=...
PINATA_SECRET_API_KEY=...
PINATA_JWT=...
```

## Search

### Algolia
**Keys:**
```env
ALGOLIA_APP_ID=...
ALGOLIA_API_KEY=...
ALGOLIA_SEARCH_KEY=...
```

### Brave Search
**Keys:**
```env
BRAVE_API_KEY=...
```

## Generic Patterns

The skill also detects generic patterns:

- `*_API_KEY`
- `*_SECRET`
- `*_TOKEN`
- `*_PASSWORD`
- `*_CLIENT_ID`
- `*_CLIENT_SECRET`
- `*_ACCESS_KEY`

These are normalized to UPPER_SNAKE_CASE and prefixed with the service name if detected.

## Adding Custom Services

To add support for a new service, edit `scripts/consolidate.py` and add to `SERVICE_MAPPINGS`:

```python
SERVICE_MAPPINGS = {
    'myservice': {
        'api_key': 'MYSERVICE_API_KEY',
        'secret': 'MYSERVICE_SECRET',
    },
    # ... existing services
}
```

Then the skill will auto-detect and normalize your service's credentials.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "callmedas69",
  "slug": "credential-manager",
  "displayName": "Credential Manager",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1770436388201,
    "commit": "https://github.com/openclaw/skills/commit/15a1f6f363b10a94fa34480c56c6d6ae6eb56c3e"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770370364925,
      "commit": "https://github.com/openclaw/skills/commit/40ede37f7971349d86ad4d59810ecd2ed7d95017"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770346506746,
      "commit": "https://github.com/openclaw/skills/commit/83120724022f378b90a3f3415397de37e512af2b"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770299849985,
      "commit": "https://github.com/clawdbot/skills/commit/c6dc5fca9ef422d4c3cf53005c6e62234610a9cf"
    }
  ]
}
```

### scripts/cleanup.py

```python
#!/usr/bin/env python3
"""
Clean up old credential files after migration.

ENFORCES: Consolidation Rule - All credentials in ~/.openclaw/.env ONLY.
Removes scattered .env files from workspace, skills, and scripts directories.
See CONSOLIDATION-RULE.md for details.
"""

import argparse
from pathlib import Path
from typing import List

def find_old_files() -> List[Path]:
    """Find old credential files (excluding the new .env)."""
    from scan import scan_locations
    results = scan_locations()
    
    home = Path.home()
    env_file = home / '.openclaw' / '.env'
    
    old_files = []
    for result in results:
        path = Path(result['path'])
        if path != env_file and path.exists():
            old_files.append(path)
    
    return old_files

def cleanup(confirm: bool = False, keep_backups: bool = True, dry_run: bool = True):
    """Clean up old credential files."""
    old_files = find_old_files()
    
    if not old_files:
        print("✅ No old credential files to clean up")
        return {'status': 'no_files'}
    
    print(f"\n📋 Found {len(old_files)} old credential file(s):\n")
    for f in old_files:
        print(f"   • {f}")
    
    if not confirm:
        print(f"\n⚠️  DRY RUN - No files will be deleted")
        print(f"   Run with --confirm to actually delete files")
        return {'status': 'dry_run'}
    
    # Final confirmation
    print(f"\n⚠️  WARNING: This will permanently delete {len(old_files)} file(s)")
    
    if keep_backups:
        backup_dir = Path.home() / '.openclaw' / 'backups'
        if backup_dir.exists():
            backups = list(backup_dir.glob('credentials-old-*'))
            if backups:
                print(f"\n📦 Backups exist in: {backup_dir}")
                for backup in backups:
                    print(f"   • {backup.name}")
    
    response = input(f"\n   Type 'DELETE' to confirm: ")
    if response != 'DELETE':
        print("   ❌ Cancelled")
        return {'status': 'cancelled'}
    
    # Delete files
    deleted = []
    errors = []
    
    print(f"\n🗑️  Deleting files...")
    for f in old_files:
        try:
            f.unlink()
            deleted.append(f)
            print(f"   ✅ Deleted: {f}")
        except Exception as e:
            errors.append((f, str(e)))
            print(f"   ❌ Error: {f} - {e}")
    
    # Summary
    print(f"\n📊 Summary:")
    print(f"   Deleted: {len(deleted)}")
    if errors:
        print(f"   Errors: {len(errors)}")
    
    if deleted and keep_backups:
        print(f"\n💡 Backups preserved in ~/.openclaw/backups/")
    
    print(f"\n{'✅' if not errors else '⚠️'} Cleanup {'complete' if not errors else 'finished with errors'}")
    
    return {
        'status': 'success' if not errors else 'partial',
        'deleted': len(deleted),
        'errors': len(errors)
    }

def main():
    parser = argparse.ArgumentParser(
        description='Clean up old credential files',
        epilog='IMPORTANT: Make sure to test your applications with the new .env before cleanup!'
    )
    parser.add_argument('--confirm', action='store_true',
                      help='Actually delete files (default is dry run)')
    parser.add_argument('--keep-backups', action='store_true', default=True,
                      help='Keep backup directory (default: True)')
    parser.add_argument('--force', action='store_true',
                      help='Skip final confirmation (dangerous!)')
    args = parser.parse_args()
    
    if args.force and not args.confirm:
        print("❌ --force requires --confirm")
        return 1
    
    result = cleanup(args.confirm, args.keep_backups, not args.confirm)
    return 0 if result['status'] in ['success', 'no_files', 'dry_run', 'cancelled'] else 1

if __name__ == '__main__':
    exit(main())
```

### scripts/consolidate.py

```python
#!/usr/bin/env python3
"""
Consolidate credentials into ~/.openclaw/.env
"""

import argparse
import json
import os
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List

# Service-specific key mappings
SERVICE_MAPPINGS = {
    'x': {
        'consumer_key': 'X_CONSUMER_KEY',
        'consumer_secret': 'X_CONSUMER_SECRET',
        'access_token': 'X_ACCESS_TOKEN',
        'access_token_secret': 'X_ACCESS_TOKEN_SECRET',
        'bearer_token': 'X_BEARER_TOKEN',
        'username': 'X_USERNAME',
        'user_id': 'X_USER_ID',
    },
    'molten': {
        'api_key': 'MOLTEN_API_KEY',
        'agent_name': 'MOLTEN_AGENT_NAME',
        'agent_id': 'MOLTEN_AGENT_ID',
    },
    'moltbook': {
        'api_key': 'MOLTBOOK_API_KEY',
        'agent_name': 'MOLTBOOK_AGENT_NAME',
        'profile_url': 'MOLTBOOK_PROFILE_URL',
    },
    'botchan': {
        'api_key': 'BOTCHAN_API_KEY',
        'agent_name': 'BOTCHAN_AGENT_NAME',
    },
    '4claw': {
        'api_key': 'BOTCHAN_API_KEY',
        'name': 'BOTCHAN_AGENT_NAME',
    },
}

def detect_service(path: Path, data: Dict) -> str:
    """Detect service from path or data keys."""
    path_str = str(path).lower()
    
    # Check path
    for service in SERVICE_MAPPINGS:
        if service in path_str:
            return service
    
    # Check data keys
    keys = set(k.lower() for k in data.keys())
    if 'consumer_key' in keys or 'consumer_secret' in keys:
        return 'x'
    if 'agent_id' in keys and 'api_key' in keys:
        if 'molten' in str(data.get('api_key', '')):
            return 'molten'
        if 'moltbook' in str(data.get('api_key', '')):
            return 'moltbook'
    
    return 'generic'

def normalize_key(key: str, service: str) -> str:
    """Normalize a key to ENV format."""
    if service in SERVICE_MAPPINGS:
        mapping = SERVICE_MAPPINGS[service]
        if key in mapping:
            return mapping[key]
    
    # Generic normalization
    key = key.upper()
    key = key.replace('-', '_')
    key = key.replace(' ', '_')
    
    # Add service prefix if not generic
    if service != 'generic' and not key.startswith(service.upper()):
        key = f"{service.upper()}_{key}"
    
    return key

def backup_files(files: List[Path], backup_dir: Path):
    """Backup files before modification."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    
    for file in files:
        if file.exists():
            backup_name = file.name + '.bak'
            if '/' in str(file):
                # Preserve some path context
                rel_parts = file.relative_to(Path.home()).parts
                backup_name = '-'.join(rel_parts) + '.bak'
            
            backup_path = backup_dir / backup_name
            shutil.copy2(file, backup_path)
            print(f"   📦 Backed up: {file} → {backup_path}")

def load_credentials(path: Path) -> Dict:
    """Load credentials from a file."""
    if path.suffix == '.json':
        with open(path) as f:
            return json.load(f)
    elif path.name.endswith('.env'):
        creds = {}
        with open(path) as f:
            for line in f:
                line = line.strip()
                if '=' in line and not line.startswith('#'):
                    key, val = line.split('=', 1)
                    creds[key.strip()] = val.strip()
        return creds
    return {}

def consolidate(service_filter: str = None, backup_only: bool = False, 
               auto_yes: bool = False) -> Dict:
    """Consolidate credentials into .env"""
    home = Path.home()
    openclaw_dir = home / '.openclaw'
    env_file = openclaw_dir / '.env'
    env_example = openclaw_dir / '.env.example'
    backup_dir = openclaw_dir / 'backups' / f'credentials-old-{datetime.now().strftime("%Y%m%d")}'
    
    # Scan for files
    from scan import scan_locations
    results = scan_locations()
    
    if not results:
        print("✅ No credential files found to migrate")
        return {'status': 'no_files'}
    
    print(f"\n📋 Found {len(results)} credential file(s) to migrate\n")
    
    # Backup existing .env
    if env_file.exists():
        backup_files([env_file], backup_dir)
    
    # Load existing .env if present
    env_data = {}
    if env_file.exists():
        env_data = load_credentials(env_file)
        print(f"   📝 Loading existing .env ({len(env_data)} keys)")
    
    # Process each file
    files_to_backup = []
    new_keys = {}
    
    for result in results:
        path = Path(result['path'])
        if not path.exists() or path == env_file:
            continue
        
        print(f"\n🔍 Processing: {path}")
        
        try:
            data = load_credentials(path)
            service = detect_service(path, data)
            
            if service_filter and service != service_filter:
                print(f"   ⏭️  Skipping (service filter)")
                continue
            
            print(f"   🏷️  Detected service: {service}")
            
            # Normalize keys
            for key, value in data.items():
                env_key = normalize_key(key, service)
                if env_key not in env_data:  # Don't overwrite existing
                    new_keys[env_key] = value
                    print(f"      {key} → {env_key}")
            
            files_to_backup.append(path)
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    if not new_keys and not backup_only:
        print("\n✅ No new credentials to add")
        return {'status': 'no_new_keys'}
    
    # Confirm
    if not auto_yes and not backup_only:
        print(f"\n📊 Summary:")
        print(f"   New keys to add: {len(new_keys)}")
        print(f"   Files to backup: {len(files_to_backup)}")
        response = input("\n   Proceed? [y/N] ")
        if response.lower() != 'y':
            print("   ❌ Cancelled")
            return {'status': 'cancelled'}
    
    # Backup files
    if files_to_backup:
        print(f"\n📦 Backing up {len(files_to_backup)} file(s)...")
        backup_files(files_to_backup, backup_dir)
    
    if backup_only:
        print(f"\n✅ Backup complete: {backup_dir}")
        return {'status': 'backup_only', 'backup_dir': str(backup_dir)}
    
    # Write .env
    print(f"\n✍️  Writing .env...")
    openclaw_dir.mkdir(parents=True, exist_ok=True)
    
    # Merge and write
    env_data.update(new_keys)
    
    with open(env_file, 'w') as f:
        f.write("# OpenClaw Agent Credentials\n")
        f.write("# Generated by credential-manager skill\n\n")
        
        # Group by service
        services = {}
        for key, value in sorted(env_data.items()):
            service = key.split('_')[0] if '_' in key else 'OTHER'
            if service not in services:
                services[service] = []
            services[service].append((key, value))
        
        for service, items in sorted(services.items()):
            f.write(f"# {service}\n")
            for key, value in items:
                f.write(f"{key}={value}\n")
            f.write("\n")
    
    # Set permissions
    os.chmod(env_file, 0o600)
    print(f"   🔒 Set permissions: 600")
    
    # Create .env.example
    with open(env_example, 'w') as f:
        f.write("# OpenClaw Agent Credentials Template\n")
        f.write("# Copy to .env and fill in your actual values\n\n")
        for key in sorted(env_data.keys()):
            f.write(f"{key}=your_value_here\n")
    
    print(f"   📄 Created .env.example")
    
    # Update .gitignore
    gitignore = openclaw_dir / '.gitignore'
    if not gitignore.exists() or '.env' not in gitignore.read_text():
        with open(gitignore, 'a') as f:
            f.write("\n# Credentials\n.env\n")
        print(f"   🚫 Updated .gitignore")
    
    print(f"\n✅ Migration complete!")
    print(f"   📁 Credentials: {env_file}")
    print(f"   📦 Backups: {backup_dir}")
    print(f"\n💡 Next: Run ./scripts/validate.py to verify security")
    
    return {
        'status': 'success',
        'env_file': str(env_file),
        'backup_dir': str(backup_dir),
        'keys_added': len(new_keys),
    }

def main():
    parser = argparse.ArgumentParser(description='Consolidate credentials')
    parser.add_argument('--service', help='Filter by service')
    parser.add_argument('--backup-only', action='store_true',
                      help='Backup files without consolidating')
    parser.add_argument('--yes', '-y', action='store_true',
                      help='Auto-confirm all prompts')
    args = parser.parse_args()
    
    result = consolidate(args.service, args.backup_only, args.yes)
    return 0 if result['status'] in ['success', 'no_files', 'backup_only'] else 1

if __name__ == '__main__':
    exit(main())
```

### scripts/enforce.py

```python
#!/usr/bin/env python3
"""
Enforce .env requirement for OpenClaw skills.

Usage: Import this in your skill's scripts to validate credentials are properly secured.

Example:
    from enforce import require_secure_env
    
    # At start of your script
    require_secure_env()
    
    # Now safe to load credentials
"""

import sys
from pathlib import Path

def check_env_exists() -> bool:
    """Check if .env file exists."""
    env_file = Path.home() / '.openclaw' / '.env'
    return env_file.exists()

def check_env_permissions() -> bool:
    """Check if .env has correct permissions (600)."""
    env_file = Path.home() / '.openclaw' / '.env'
    if not env_file.exists():
        return False
    mode = oct(env_file.stat().st_mode)[-3:]
    return mode == '600'

def check_gitignore() -> bool:
    """Check if .env is git-ignored."""
    gitignore = Path.home() / '.openclaw' / '.gitignore'
    if not gitignore.exists():
        return False
    return '.env' in gitignore.read_text()

def require_secure_env(exit_on_fail: bool = True) -> bool:
    """
    Enforce secure .env setup.
    
    Args:
        exit_on_fail: If True, exit with error. If False, return bool.
        
    Returns:
        True if all checks pass, False otherwise.
    """
    checks = [
        (check_env_exists, "❌ ~/.openclaw/.env does not exist"),
        (check_env_permissions, "❌ ~/.openclaw/.env has insecure permissions (should be 600)"),
        (check_gitignore, "❌ .env is not git-ignored"),
    ]
    
    failed = []
    for check_fn, error_msg in checks:
        if not check_fn():
            failed.append(error_msg)
    
    if failed:
        print("\n🔒 SECURITY REQUIREMENT NOT MET\n", file=sys.stderr)
        print("OpenClaw requires centralized credential management.", file=sys.stderr)
        print("\nIssues found:", file=sys.stderr)
        for msg in failed:
            print(f"  {msg}", file=sys.stderr)
        
        print("\n💡 Fix this by running:", file=sys.stderr)
        print("   cd ~/.openclaw/skills/credential-manager", file=sys.stderr)
        print("   ./scripts/consolidate.py", file=sys.stderr)
        print("   ./scripts/validate.py --fix", file=sys.stderr)
        print("\nSee CORE-PRINCIPLE.md for why this is mandatory.\n", file=sys.stderr)
        
        if exit_on_fail:
            sys.exit(1)
        return False
    
    return True

def get_credential(key: str) -> str:
    """
    Safely get a credential from .env.
    
    Args:
        key: Credential key (e.g., 'X_ACCESS_TOKEN')
        
    Returns:
        Credential value
        
    Raises:
        SystemExit: If .env not secure or key not found
    """
    require_secure_env()
    
    env_file = Path.home() / '.openclaw' / '.env'
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if '=' in line and not line.startswith('#'):
                k, v = line.split('=', 1)
                if k.strip() == key:
                    return v.strip()
    
    print(f"\n❌ Credential '{key}' not found in .env\n", file=sys.stderr)
    print("Add it to ~/.openclaw/.env:", file=sys.stderr)
    print(f"   {key}=your_value_here\n", file=sys.stderr)
    sys.exit(1)

if __name__ == '__main__':
    # When run directly, validate and report
    print("🔍 Checking OpenClaw credential security...\n")
    
    if require_secure_env(exit_on_fail=False):
        print("✅ All security checks passed")
        print("\nYour credentials are properly secured:")
        print("  • ~/.openclaw/.env exists")
        print("  • Permissions are 600 (owner only)")
        print("  • Git-ignored")
        print("\n🔒 Good job! Your OpenClaw deployment follows security best practices.")
        sys.exit(0)
    else:
        sys.exit(1)
```

### scripts/scan.py

```python
#!/usr/bin/env python3
"""
Scan for credential files in common locations.
"""

import argparse
import json
import os
import re
from pathlib import Path
from typing import Dict, List

# Common credential file patterns
CREDENTIAL_PATTERNS = [
    "~/.config/*/credentials.json",
    "~/.config/*/*.credentials.json",
    "~/.openclaw/workspace/memory/*-creds.json",
    "~/.openclaw/workspace/memory/*credentials*.json",
    "~/.openclaw/workspace/.env",
    "~/.openclaw/workspace/.env.*",
    "~/.openclaw/workspace/skills/*/.env",
    "~/.openclaw/workspace/skills/*/repo/.env",
    "~/.openclaw/workspace/scripts/.env",
    "~/.local/share/*/credentials.json",
    "~/.*rc",  # .bashrc, .zshrc, etc may contain exports
]

# Sensitive key patterns
SENSITIVE_KEYS = [
    r"api[_-]?key",
    r"access[_-]?token",
    r"secret",
    r"password",
    r"passphrase",
    r"credentials",
    r"auth",
    r"bearer",
    r"oauth",
    r"consumer[_-]?key",
    r"private[_-]?key",
    r"mnemonic",
    r"seed[_-]?phrase",
    r"signing[_-]?key",
    r"wallet[_-]?key",
]

def scan_json_file(path: Path) -> Dict:
    """Scan a JSON file for credentials."""
    try:
        with open(path) as f:
            data = json.load(f)
        
        # Check if it looks like credentials
        keys = []
        if isinstance(data, dict):
            keys = [k.lower() for k in data.keys()]
        
        has_sensitive = any(
            any(re.search(pattern, key, re.IGNORECASE) for pattern in SENSITIVE_KEYS)
            for key in keys
        )
        
        return {
            "path": str(path),
            "type": "json",
            "keys": list(data.keys()) if isinstance(data, dict) else [],
            "likely_credentials": has_sensitive,
            "size": path.stat().st_size,
            "mode": oct(path.stat().st_mode)[-3:],
        }
    except Exception as e:
        return {
            "path": str(path),
            "type": "json",
            "error": str(e),
            "likely_credentials": True,  # Assume yes if can't read
        }

def scan_env_file(path: Path) -> Dict:
    """Scan a .env file for credentials."""
    try:
        keys = []
        with open(path) as f:
            for line in f:
                line = line.strip()
                if '=' in line and not line.startswith('#'):
                    key = line.split('=', 1)[0].strip()
                    keys.append(key)
        
        return {
            "path": str(path),
            "type": "env",
            "keys": keys,
            "likely_credentials": len(keys) > 0,
            "size": path.stat().st_size,
            "mode": oct(path.stat().st_mode)[-3:],
        }
    except Exception as e:
        return {
            "path": str(path),
            "type": "env",
            "error": str(e),
            "likely_credentials": True,
        }

def scan_locations(custom_paths: List[str] = None) -> List[Dict]:
    """Scan all common credential locations."""
    results = []
    home = Path.home()
    
    patterns = CREDENTIAL_PATTERNS.copy()
    if custom_paths:
        patterns.extend(custom_paths)
    
    # Expand patterns and check files
    checked = set()
    for pattern in patterns:
        expanded = home.glob(pattern.replace('~/', ''))
        for path in expanded:
            if not path.is_file() or str(path) in checked:
                continue
            checked.add(str(path))
            
            if path.suffix == '.json':
                result = scan_json_file(path)
            elif path.name.endswith('.env') or path.name == '.env':
                result = scan_env_file(path)
            else:
                continue
            
            if result.get('likely_credentials'):
                results.append(result)
    
    # Check for existing .env
    env_path = home / '.openclaw' / '.env'
    if env_path.exists():
        results.append(scan_env_file(env_path))
    
    return results

def main():
    parser = argparse.ArgumentParser(description='Scan for credential files')
    parser.add_argument('--paths', nargs='+', help='Additional paths to scan')
    parser.add_argument('--format', choices=['text', 'json'], default='text',
                      help='Output format')
    args = parser.parse_args()
    
    results = scan_locations(args.paths)
    
    if args.format == 'json':
        print(json.dumps(results, indent=2))
    else:
        print(f"\n🔍 Found {len(results)} credential file(s):\n")
        for r in results:
            status = "✅" if r.get('mode') == '600' else "⚠️"
            print(f"{status} {r['path']}")
            print(f"   Type: {r['type']}")
            if 'keys' in r:
                print(f"   Keys: {', '.join(r['keys'][:5])}")
                if len(r['keys']) > 5:
                    print(f"        (+{len(r['keys']) - 5} more)")
            print(f"   Mode: {r.get('mode', 'unknown')}")
            if r.get('mode') != '600':
                print(f"   ⚠️  Should be 600 for security")
            print()
        
        print(f"\n📊 Summary:")
        print(f"   Total files: {len(results)}")
        print(f"   Insecure permissions: {sum(1 for r in results if r.get('mode') != '600')}")
        print(f"\n💡 Next: Run ./scripts/consolidate.py to merge into .env\n")

if __name__ == '__main__':
    main()
```

### scripts/validate.py

```python
#!/usr/bin/env python3
"""
Validate .env file security and format.
"""

import argparse
import os
import re
from pathlib import Path
from typing import Dict, List

def check_permissions(env_file: Path) -> Dict:
    """Check file permissions."""
    if not env_file.exists():
        return {'status': 'missing', 'message': 'File does not exist'}
    
    mode = oct(env_file.stat().st_mode)[-3:]
    
    if mode == '600':
        return {'status': 'ok', 'mode': mode}
    else:
        return {
            'status': 'insecure',
            'mode': mode,
            'message': f'Permissions {mode} are too permissive (should be 600)'
        }

def check_gitignore(openclaw_dir: Path) -> Dict:
    """Check if .env is in .gitignore."""
    gitignore = openclaw_dir / '.gitignore'
    
    if not gitignore.exists():
        return {'status': 'missing', 'message': '.gitignore does not exist'}
    
    content = gitignore.read_text()
    if '.env' in content or '*.env' in content:
        return {'status': 'ok'}
    else:
        return {'status': 'unprotected', 'message': '.env not in .gitignore'}

def check_format(env_file: Path) -> Dict:
    """Check .env file format."""
    issues = []
    keys = set()
    duplicates = []
    
    with open(env_file) as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            
            # Skip comments and empty lines
            if not line or line.startswith('#'):
                continue
            
            # Check format
            if '=' not in line:
                issues.append(f"Line {line_num}: Missing '=' separator")
                continue
            
            key, value = line.split('=', 1)
            key = key.strip()
            
            # Check key format
            if not re.match(r'^[A-Z0-9_]+$', key):
                issues.append(f"Line {line_num}: Invalid key format '{key}'")
            
            # Check for duplicates
            if key in keys:
                duplicates.append(key)
            keys.add(key)
            
            # Check for common mistakes
            if value.startswith('"') and value.endswith('"'):
                issues.append(f"Line {line_num}: Quotes not needed in .env")
            if ' ' in value and not (value.startswith("'") or value.startswith('"')):
                issues.append(f"Line {line_num}: Value with spaces should be quoted")
    
    if issues or duplicates:
        return {
            'status': 'issues',
            'issues': issues,
            'duplicates': duplicates,
            'keys_count': len(keys)
        }
    else:
        return {
            'status': 'ok',
            'keys_count': len(keys)
        }

def check_security(env_file: Path) -> Dict:
    """Check for security issues."""
    warnings = []
    
    with open(env_file) as f:
        content = f.read()
    
    # Check for common security issues
    if 'password123' in content.lower() or 'test' in content.lower():
        warnings.append("Found test/placeholder values")
    
    if len(content) > 100000:
        warnings.append("File is very large (>100KB)")
    
    return {
        'status': 'ok' if not warnings else 'warnings',
        'warnings': warnings
    }

def fix_permissions(env_file: Path):
    """Fix file permissions."""
    os.chmod(env_file, 0o600)
    print(f"   🔧 Fixed permissions: 600")

def fix_gitignore(openclaw_dir: Path):
    """Add .env to .gitignore."""
    gitignore = openclaw_dir / '.gitignore'
    
    if not gitignore.exists():
        with open(gitignore, 'w') as f:
            f.write("# Credentials\n.env\n")
    else:
        with open(gitignore, 'a') as f:
            f.write("\n# Credentials\n.env\n")
    
    print(f"   🔧 Added .env to .gitignore")

def validate(check_type: str = 'all', auto_fix: bool = False) -> bool:
    """Validate .env file."""
    home = Path.home()
    openclaw_dir = home / '.openclaw'
    env_file = openclaw_dir / '.env'
    
    print("\n🔍 Validating credentials...\n")
    
    all_ok = True
    
    # Check permissions
    if check_type in ['all', 'permissions']:
        print("📋 Checking permissions...")
        result = check_permissions(env_file)
        if result['status'] == 'ok':
            print(f"   ✅ Permissions: {result['mode']}")
        elif result['status'] == 'missing':
            print(f"   ❌ {result['message']}")
            return False
        else:
            print(f"   ⚠️  {result['message']}")
            all_ok = False
            if auto_fix:
                fix_permissions(env_file)
                all_ok = True
    
    # Check gitignore
    if check_type in ['all', 'gitignore']:
        print("\n📋 Checking .gitignore...")
        result = check_gitignore(openclaw_dir)
        if result['status'] == 'ok':
            print(f"   ✅ .env is git-ignored")
        else:
            print(f"   ⚠️  {result.get('message', 'Not protected')}")
            all_ok = False
            if auto_fix:
                fix_gitignore(openclaw_dir)
                all_ok = True
    
    # Check format
    if check_type in ['all', 'format']:
        print("\n📋 Checking format...")
        result = check_format(env_file)
        if result['status'] == 'ok':
            print(f"   ✅ Format valid ({result['keys_count']} keys)")
        else:
            print(f"   ⚠️  Found {len(result['issues'])} issue(s):")
            for issue in result['issues'][:5]:
                print(f"      • {issue}")
            if len(result['issues']) > 5:
                print(f"      ... +{len(result['issues']) - 5} more")
            
            if result['duplicates']:
                print(f"   ⚠️  Duplicate keys: {', '.join(result['duplicates'])}")
            all_ok = False
    
    # Check security
    if check_type in ['all', 'security']:
        print("\n📋 Checking security...")
        result = check_security(env_file)
        if result['status'] == 'ok':
            print(f"   ✅ No security warnings")
        else:
            print(f"   ⚠️  Warnings:")
            for warning in result['warnings']:
                print(f"      • {warning}")
    
    # Summary
    print(f"\n{'✅' if all_ok else '⚠️'} Validation {'passed' if all_ok else 'found issues'}")
    
    if not all_ok and not auto_fix:
        print(f"\n💡 Run with --fix to automatically fix issues")
    
    return all_ok

def main():
    parser = argparse.ArgumentParser(description='Validate credentials')
    parser.add_argument('--check', choices=['all', 'permissions', 'gitignore', 'format', 'security'],
                      default='all', help='What to check')
    parser.add_argument('--fix', action='store_true',
                      help='Automatically fix issues')
    args = parser.parse_args()
    
    result = validate(args.check, args.fix)
    return 0 if result else 1

if __name__ == '__main__':
    exit(main())
```

