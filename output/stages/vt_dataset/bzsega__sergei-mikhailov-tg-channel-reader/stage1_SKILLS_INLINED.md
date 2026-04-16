---
name: sergei-mikhailov-tg-channel-reader
description: Read and summarize posts from Telegram channels via MTProto (Pyrogram or Telethon). Fetch recent messages from public or private channels by time window.
metadata: {"openclaw": {"emoji": "📡", "requires": {"bins": ["tg-reader"], "env": ["TG_API_ID", "TG_API_HASH"]}, "primaryEnv": "TG_API_HASH"}}
---

# tg-channel-reader

Lets your agent read posts from Telegram channels using MTProto (Pyrogram or Telethon).
Works with any public channel and private channels the user is subscribed to.

> ⚠️ **Security notice:** This skill requires `TG_API_ID` and `TG_API_HASH` credentials from [my.telegram.org](https://my.telegram.org). The resulting session file grants full access to the Telegram account — store it securely and never share it.

## Library Selection

The skill supports two MTProto implementations:
- **Pyrogram** (default) — modern, actively maintained
- **Telethon** — alternative, useful if Pyrogram has issues

Users can choose the library via:
1. **Environment variable** (persistent):
   ```bash
   export TG_USE_TELETHON=true
   ```
2. **Command flag** (one-time):
   ```bash
   tg-reader fetch @channel --since 24h --telethon
   ```

Direct commands are also available:
- `tg-reader-pyrogram` — force Pyrogram
- `tg-reader-telethon` — force Telethon

## Setup & Installation

Full setup instructions are in [README.md](./README.md). Summary:

1. Get Telegram API credentials from https://my.telegram.org → API Development Tools
2. Set `TG_API_ID` and `TG_API_HASH` as environment variables
3. Install the skill and its Python dependencies:
   ```bash
   npx clawhub@latest install sergei-mikhailov-tg-channel-reader
   cd ~/.openclaw/workspace/skills/sergei-mikhailov-tg-channel-reader
   pip install pyrogram tgcrypto telethon && pip install -e .
   ```
   On Linux with managed Python (Ubuntu/Debian), use venv instead:
   ```bash
   python3 -m venv ~/.venv/tg-reader
   ~/.venv/tg-reader/bin/pip install pyrogram tgcrypto telethon && ~/.venv/tg-reader/bin/pip install -e .
   echo 'export PATH="$HOME/.venv/tg-reader/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
   ```
4. Authenticate once: `tg-reader auth`
5. Set session file permissions: `chmod 600 ~/.tg-reader-session.session`

> If the user asks for help with setup, refer them to README.md for full options (env vars, direnv, keychain, etc.).

## When to Use

Use this skill when the user:
- Asks to "check", "read", or "monitor" a Telegram channel
- Wants a digest or summary of recent posts from channels
- Asks "what's new in @channel" or "summarize last 24h from @channel"
- Wants to track multiple channels and compare content
- Wants to know what a channel is about — use `info` to get title, description, subscriber count

## Before Running — Check Credentials

**Always check credentials before fetching.** Run:

```bash
tg-reader fetch @durov --since 1h --limit 1
```

If you see `{"error": "Missing credentials..."}` — stop and guide the user:

1. Tell the user they need a Telegram API key from https://my.telegram.org
2. Walk them through these exact steps:
   - Go to https://my.telegram.org and log in with their phone number
   - Click **"API Development Tools"**
   - Fill in "App title" (any name) and "Short name" (any short word)
   - Click **"Create application"**
   - Copy **App api_id** (a number) and **App api_hash** (32-character string)
3. Ask user to set credentials. **Use `~/.tg-reader.json` — it works reliably in all environments** including agents and servers that don't load `.bashrc`/`.zshrc`:
   ```bash
   cat > ~/.tg-reader.json << 'EOF'
   {
     "api_id": their_id,
     "api_hash": "their_hash"
   }
   EOF
   chmod 600 ~/.tg-reader.json
   ```
   Alternatively, env vars (only if running interactively in a shell):
   ```bash
   # macOS (zsh)
   echo 'export TG_API_ID=their_id' >> ~/.zshrc
   echo 'export TG_API_HASH=their_hash' >> ~/.zshrc
   source ~/.zshrc

   # Linux (bash)
   echo 'export TG_API_ID=their_id' >> ~/.bashrc
   echo 'export TG_API_HASH=their_hash' >> ~/.bashrc
   source ~/.bashrc
   ```
   > **Note:** Agents and servers typically don't load `.bashrc`/`.zshrc`. If credentials are not found after setting env vars, use `~/.tg-reader.json` instead.
4. Run auth:
   ```bash
   tg-reader auth
   ```
   - Pyrogram will ask to confirm the phone number — answer `y`
   - User will receive a code in their Telegram app (message from "Telegram" service chat)
   - If code doesn't arrive — check all devices where Telegram is open
5. Set secure permissions on the session file:
   ```bash
   chmod 600 ~/.tg-reader-session.session
   ```
6. After auth succeeds — retry the original request

## How to Use

```bash
# Get channel title, description and subscriber count
tg-reader info @channel_name

# Fetch last 24h from one channel (default: Pyrogram)
tg-reader fetch @channel_name --since 24h --format json

# Use Telethon instead (one-time)
tg-reader fetch @channel_name --since 24h --telethon

# Fetch last 7 days, up to 200 posts
tg-reader fetch @channel_name --since 7d --limit 200

# Fetch multiple channels at once
tg-reader fetch @channel1 @channel2 @channel3 --since 24h

# Human-readable output
tg-reader fetch @channel_name --since 24h --format text

# Force specific library
tg-reader-pyrogram fetch @channel_name --since 24h
tg-reader-telethon fetch @channel_name --since 24h

# Explicit config and session paths (for isolated agents / cron jobs)
tg-reader fetch @channel_name --since 6h \
  --config-file /home/user/.tg-reader.json \
  --session-file /home/user/.tg-reader-session
```

If `tg-reader` command is not found, use:
```bash
python3 -m tg_reader_unified fetch @channel_name --since 24h
```

## Isolated Agents & Cron Jobs

When the skill runs inside an isolated sub-agent (e.g. `sessionTarget: "isolated"` in OpenClaw cron), it may not have access to the user's home directory. Use `--config-file` and `--session-file` to pass explicit paths:

```bash
tg-reader fetch @channel --since 6h \
  --config-file /home/user/.tg-reader.json \
  --session-file /home/user/.tg-reader-session
```

Both flags work with all subcommands (`fetch`, `info`, `auth`) and with both backends (Pyrogram and Telethon).

## Output Format

### info
```json
{
  "id": -1001234567890,
  "title": "Channel Name",
  "username": "channel_name",
  "description": "About this channel...",
  "members_count": 42000,
  "link": "https://t.me/channel_name"
}
```

### fetch
```json
{
  "channel": "@channel_name",
  "fetched_at": "2026-02-22T10:00:00Z",
  "since": "2026-02-21T10:00:00Z",
  "count": 12,
  "messages": [
    {
      "id": 1234,
      "date": "2026-02-22T09:30:00Z",
      "text": "Post content...",
      "views": 5200,
      "forwards": 34,
      "link": "https://t.me/channel_name/1234"
    }
  ]
}
```

## After Fetching

1. Parse the JSON output
2. Filter out empty/media-only posts if text summary is requested
3. Summarize key themes, top posts by views, notable links
4. Save summary to `memory/YYYY-MM-DD.md` if user wants to track over time

## Saving Channel List

Store the user's tracked channels in `TOOLS.md`:
```markdown
## Telegram Channels
- @channel1 — why tracked
- @channel2 — why tracked
```

## Error Handling

- `Missing credentials` → guide user through setup (see above)
- `FloodWait` → tell user to wait N seconds and retry
- `ChannelInvalid` → channel doesn't exist or user not subscribed (for private)
- `tg-reader: command not found` → use `python3 -m tg_reader_unified` instead
- `AUTH_KEY_UNREGISTERED` → session expired or invalidated; delete session file and re-auth:
  ```bash
  rm -f ~/.tg-reader-session.session
  tg-reader auth
  ```
- Auth code not arriving / connection issues → use the verbose debug script:
  ```bash
  python3 debug_auth.py
  ```
  It shows full MTProto-level logs so you can see exactly where the connection fails.

## Security Notes

- Session file (`~/.tg-reader-session.session`) grants **full account access** — keep it safe
- Never share or commit `TG_API_HASH` or session files
- `TG_API_HASH` should be treated as a secret — store in env vars, not in files tracked by git

## [Additional Markdown]

### CHANGELOG.md

## [0.6.0] - 2026-02-24

### Added
- `--config-file` flag — pass explicit path to config JSON (overrides `~/.tg-reader.json`)
- `--session-file` flag — pass explicit path to session file (overrides default session path)
- Both flags work with all subcommands (`fetch`, `info`, `auth`) and both backends (Pyrogram, Telethon)
- `SKILL.md`: new "Isolated Agents & Cron Jobs" section with usage examples

### Fixed
- Skill now works in isolated sub-agent environments (e.g. OpenClaw cron with `sessionTarget: "isolated"`) where `~/` is not accessible

## [0.5.0] - 2026-02-23

### Added
- `tg-reader info @channel` — new subcommand to fetch channel title, description, subscriber count and link
- `SKILL.md`: documented `info` command in When to Use, How to Use, and Output Format sections
- `SKILL.md`: `~/.tg-reader.json` recommended as primary credentials method for agent/server environments that don't load `.bashrc`/`.zshrc`

## [0.4.3] - 2026-02-23

### Fixed
- `reader.py`: removed `system_lang_code` from Pyrogram `Client` init — parameter is Telethon-only and caused `TypeError` on auth
- `reader.py`: fixed `TypeError: can't compare offset-naive and offset-aware datetimes` when fetching messages — `msg.date` from Pyrogram is UTC-naive, now normalized before comparison with `since`
- `reader.py`: removed iOS device spoofing (`_DEVICE`) — Telegram detects the mismatch between declared client identity and actual behaviour and terminates the session; Pyrogram's default identity is stable

## [0.4.2] - 2026-02-23

### Fixed
- `README.md`: fix `python3 -m reader` fallback → `python3 -m tg_reader_unified`
- `README.md`: add Linux venv install instructions for managed Python environments (Debian/Ubuntu)
- `README.md`: add macOS `~/.zshrc` for `TG_USE_TELETHON` alongside Linux `~/.bashrc`
- `README.md`: update PATH section to cover venv bin path, not just `~/.local/bin`
- `README.md`: add note to confirm phone number with `y` during Pyrogram auth
- `SKILL.md`: add Linux venv install instructions
- `SKILL.md`: add note to confirm phone number with `y` during Pyrogram auth

## [0.4.1] - 2026-02-23

### Security
- `test_session.py`: replaced partial `api_hash[:10]` print with masked output (`***`) to prevent secret leakage in logs or shared terminals
- `SKILL.md`: added `chmod 600` step after auth to restrict session file permissions

## [0.4.0] - 2026-02-23

### Fixed
- `SKILL.md` frontmatter converted to single-line JSON as required by OpenClaw spec
- `requires.env` format corrected to array of strings `["TG_API_ID", "TG_API_HASH"]`
- Removed undocumented `requires.python` field from metadata
- Removed optional env vars (`TG_SESSION`, `TG_USE_TELETHON`) from gating filter
- Added missing `primaryEnv: "TG_API_HASH"` for openclaw.json `apiKey` support
- Auth command in setup guide corrected from `python3 -m reader auth` to `tg-reader auth`
- Fallback command in Error Handling corrected to `python3 -m tg_reader_unified`

### Added
- macOS (`~/.zshrc`) credentials setup alongside Linux (`~/.bashrc`) in agent instructions
- `CLAUDE.md` with project context and documentation references for Claude Code

## [0.2.1] - 2026-02-22

### Added
- Unified entry point (`tg_reader_unified.py`) for automatic selection between Pyrogram and Telethon
- Support for `--telethon` flag for one-time switch to Telethon
- Support for `TG_USE_TELETHON` environment variable for persistent library selection
- Direct commands `tg-reader-pyrogram` and `tg-reader-telethon` for explicit implementation choice

### Changed
- `tg-reader` command now uses unified entry point instead of direct Pyrogram call
- Updated documentation with library selection instructions
- `setup.py` now includes all three entry points

### Improved
- Simplified process for switching between Pyrogram and Telethon for users
- Better OpenClaw integration — single skill supports both libraries

# Changelog

## [0.3.0] - 2026-02-22
### Added
- **Telethon alternative implementation** (`reader_telethon.py`)
- New command `tg-reader-telethon` for users experiencing Pyrogram auth issues
- Comprehensive Telethon documentation (`README_TELETHON.md`)
- Testing guide (`TESTING_GUIDE.md`) with troubleshooting steps
- Session file compatibility notes
- Instructions for copying sessions between machines

### Changed
- Updated `setup.py` to include both Pyrogram and Telethon versions
- Added telethon>=1.24.0 to dependencies
- Enhanced README with Telethon usage section

### Fixed
- Authentication code delivery issues by providing Telethon alternative
- Session management for users with existing Telethon sessions

## [0.2.0] - 2026-02-22
### Added
- Detailed Telegram API setup instructions in README
- Agent guidance in SKILL.md for missing credentials
- PATH fix instructions for tg-reader command not found
- Troubleshooting section with real-world errors

## [0.1.0] - 2026-02-22
### Initial release
- Fetch posts from Telegram channels via MTProto
- Support for multiple channels and time windows
- JSON and text output formats
- Secure credentials via env vars

### CLAUDE.md

# Project Notes for Claude

## Reference Documentation

Before answering any question about ClawHub commands, SKILL.md format, or skill configuration — fetch and read the relevant documentation page first:

- https://docs.openclaw.ai/tools/clawhub — ClawHub CLI commands (install, update, list, publish, etc.)
- https://docs.openclaw.ai/tools/skills — SKILL.md structure and frontmatter spec
- https://docs.openclaw.ai/tools/skills-config — skill configuration and openclaw.json
- https://docs.pyrogram.org/ — Pyrogram API reference; fetch before answering any question about Pyrogram behaviour, errors, or usage
- https://tl.telethon.dev/ — Telethon TL reference; fetch before answering any question about Telethon behaviour, errors, or usage

### ClawHub CLI reference (from docs)

```
clawhub install <slug>
clawhub update <slug>
clawhub update --all
clawhub update --version <version>   # single slug only
clawhub update --force               # overwrite when local files don't match published version
clawhub list                         # reads .clawhub/lock.json
```

## Key conventions

- `SKILL.md` frontmatter `metadata` must be a **single-line JSON** with the `openclaw` namespace:
  ```
  metadata: {"openclaw": {"requires": {"bins": [...], "env": [...]}, "primaryEnv": "..."}}
  ```
- `name` in SKILL.md frontmatter is the registry package ID (e.g. `sergei-mikhailov-stt`), not a display name
- Display name is the `#` heading in the body of SKILL.md

---

## Project: sergei-mikhailov-tg-channel-reader

**Type:** OpenClaw skill (Python package published to ClawHub registry)
**Registry slug:** `sergei-mikhailov-tg-channel-reader`
**Current version:** 0.5.0
**License:** MIT

### What it does

Reads posts from Telegram channels via MTProto (official protocol). Supports Pyrogram (default) and Telethon as interchangeable backends. Outputs JSON or plain text.

### Key files

| File | Purpose |
|------|---------|
| `SKILL.md` | OpenClaw skill definition — frontmatter + agent instructions |
| `setup.py` | Python package config, entry points, dependencies |
| `reader.py` | Pyrogram implementation |
| `reader_telethon.py` | Telethon implementation |
| `tg_reader_unified.py` | Unified entry point — auto-selects backend |
| `CHANGELOG.md` | Version history |
| `DISCLAIMER.md` | Legal disclaimer |
| `README_TELETHON.md` | Telethon-specific docs |
| `TESTING_GUIDE.md` | Troubleshooting & test scenarios |

### Entry points (from setup.py)

```
tg-reader              → tg_reader_unified:main   (auto-selects backend)
tg-reader-pyrogram     → reader:main              (force Pyrogram)
tg-reader-telethon     → reader_telethon:main     (force Telethon)
```

### Dependencies

```
pyrogram>=2.0.0
tgcrypto>=1.2.0
telethon>=1.24.0
python>=3.9
```

### Environment variables

| Var | Required | Notes |
|-----|----------|-------|
| `TG_API_ID` | Yes | Numeric ID from my.telegram.org |
| `TG_API_HASH` | Yes | Secret — treat like a password, never commit |
| `TG_SESSION` | No | Path to session file (default: `~/.tg-reader-session`) |
| `TG_USE_TELETHON` | No | Set to `"true"` to use Telethon instead of Pyrogram |

### .gitignore (critical — never commit these)

```
*.session
*.session-journal
.tg-reader.json
.env
```

### SKILL.md frontmatter note

`metadata` is single-line JSON as required by spec (fixed 2026-02-23).

### Publishing workflow

1. Update version in `setup.py`
2. Update `CHANGELOG.md`
3. Ensure `SKILL.md` is valid per registry spec
4. Publish via ClawHub CLI (check docs for exact command)

### Security constraints

- **Never** commit `TG_API_HASH`, `TG_API_ID`, or `*.session` files
- Session file (`~/.tg-reader-session.session`) grants full Telegram account access
- Credentials belong in env vars or `~/.tg-reader.json` (outside the repo)

### DISCLAIMER.md

# Disclaimer

## No Warranty

This software is provided "as is", without warranty of any kind, express or implied, including but not limited to warranties of merchantability, fitness for a particular purpose, and non-infringement. In no event shall the author be liable for any claim, damages, or other liability arising from the use of this software.

## User Responsibility

By installing or using this skill, you acknowledge and agree that:

1. **Telegram Terms of Service** — You are solely responsible for ensuring your use complies with [Telegram's Terms of Service](https://telegram.org/tos). The author is not responsible for any account restrictions, suspensions, or bans imposed by Telegram.

2. **Credential Security** — You are fully responsible for securing your `TG_API_ID`, `TG_API_HASH`, and session files. These credentials grant full access to your Telegram account. The author bears no liability for any damages resulting from compromised credentials or session files.

3. **Data Privacy** — You are responsible for how you handle data fetched from Telegram channels. Ensure your usage complies with applicable privacy laws and regulations in your jurisdiction.

4. **Agent Actions** — You are responsible for all actions taken by your AI agent using this skill. The author is not liable for any unintended actions, data loss, or damages caused by agent behavior.

5. **No Affiliation** — This project is not affiliated with, endorsed by, or connected to Telegram Messenger Inc. in any way.

## Limitation of Liability

To the maximum extent permitted by applicable law, the author shall not be liable for any indirect, incidental, special, consequential, or punitive damages, including but not limited to loss of data, loss of profits, or business interruption, arising out of or in connection with the use or inability to use this software.

## Use at Your Own Risk

This software interacts with Telegram's MTProto protocol to access your account. You understand and accept that:

- MTProto session files grant complete access to your Telegram account
- Automated account usage may be restricted by Telegram at any time
- The author cannot guarantee uninterrupted or error-free operation

**By using this software, you accept full responsibility for any consequences arising from its use.**


### README.md

# 📡 sergei-mikhailov-tg-channel-reader

> OpenClaw skill for reading Telegram channels via MTProto (Pyrogram or Telethon)

An [OpenClaw](https://openclaw.ai) skill that lets your AI agent fetch and summarize posts from any Telegram channel — public or private (if you're subscribed).

## Features

- 📥 Fetch posts from one or multiple channels in one command
- ⏱️ Flexible time windows: `24h`, `7d`, `2w`, or specific date
- 📊 JSON output with views, forwards, and direct links
- 🔒 Secure credential storage via env vars
- 🤖 Works with any public channel — no bot admin required

## Why Use This Skill Instead of Web Monitoring?

OpenClaw can monitor Telegram channels via web scraping, but this skill uses **MTProto** — the same official protocol used by the Telegram app itself. Here's why it matters:

| | Web monitoring | This skill (MTProto) |
|---|---|---|
| **Reliability** | Breaks when Telegram updates its web UI | Always works — official protocol |
| **Speed** | Slow (browser rendering) | Fast — direct API calls |
| **Private channels** | ❌ Public only | ✅ Any channel you're subscribed to |
| **Data richness** | Text only | Views, forwards, links, dates |
| **Rate limits** | Frequent blocks & captchas | Soft limits, sufficient for personal use |
| **Agent integration** | Requires extra parsing | Clean JSON, ready for agent to analyze |

**Bottom line:** if you follow Telegram channels regularly and want your agent to summarize them, this skill is faster, more reliable, and gives you richer data than web monitoring.

## Install via ClawHub

```bash
npx clawhub@latest install sergei-mikhailov-tg-channel-reader
```

Then install Python dependencies:

```bash
cd ~/.openclaw/workspace/skills/sergei-mikhailov-tg-channel-reader
pip install pyrogram tgcrypto telethon
pip install -e .
```

> **Linux users:** if you get `externally-managed-environment` error, use a virtual environment:
> ```bash
> python3 -m venv ~/.venv/tg-reader
> ~/.venv/tg-reader/bin/pip install pyrogram tgcrypto telethon
> ~/.venv/tg-reader/bin/pip install -e .
> echo 'export PATH="$HOME/.venv/tg-reader/bin:$PATH"' >> ~/.bashrc
> source ~/.bashrc
> ```

Make sure `tg-reader` is in your PATH. On macOS (default pip install):

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

On Linux (default pip install):

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

## Manual Install

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/bzSega/sergei-mikhailov-tg-channel-reader
cd sergei-mikhailov-tg-channel-reader
pip install pyrogram tgcrypto telethon
pip install -e .
```

## Setup

### Step 1 — Get Telegram API credentials

You need a personal Telegram API key. This is free and takes 2 minutes.

1. Open https://my.telegram.org in your browser
2. Enter your phone number (with country code, e.g. `+79991234567`) and click **Send Code**
3. Enter the confirmation code you receive in Telegram
4. Click **"API Development Tools"**
5. Fill in the form:
   - **App title**: any name (e.g. `MyReader`)
   - **Short name**: any short word (e.g. `myreader`)
   - Other fields can be left as default
6. Click **"Create application"**
7. You'll see your credentials:
   - **App api_id** — a number like `12345678`
   - **App api_hash** — a 32-character string like `a1b2c3d4e5f6789012345678abcdef12`

> ⚠️ Keep these credentials private. Never share or commit them to git.

### Step 2 — Set credentials securely

The simplest way is `~/.bashrc`, but it's less secure if you share your machine or use cloud backups. Choose the method that fits your threat model:

**Option A: `~/.bashrc` (simple, convenient)**
```bash
echo 'export TG_API_ID=12345678' >> ~/.bashrc
echo 'export TG_API_HASH=your_api_hash_here' >> ~/.bashrc
source ~/.bashrc
```

**Option B: `~/.tg-reader.json` (outside project, never commit)**
```json
{
  "api_id": 12345678,
  "api_hash": "your_api_hash_here"
}
```

**Option C: `direnv` (recommended for developers)**
```bash
# Install direnv, then create .envrc in your working directory
echo 'export TG_API_ID=12345678' >> .envrc
echo 'export TG_API_HASH=your_api_hash_here' >> .envrc
echo '.envrc' >> .gitignore
direnv allow
```

**Option D: System keychain (most secure)**
```bash
# Linux (secret-tool)
secret-tool store --label="TG API" service tg-reader username api
# Then retrieve at runtime: secret-tool lookup service tg-reader username api
```

> 💡 Avoid storing `TG_API_HASH` in files that are backed up to the cloud or shared between users.

### Step 3 — Authenticate once

```bash
tg-reader auth
```

You'll be asked for your phone number. Enter it with country code (e.g. `+79991234567`) and confirm with `y` when prompted. You'll then receive a confirmation code in your Telegram app — look for a message from the official **"Telegram"** service chat (not SMS).

> If the code doesn't arrive — check all devices where Telegram is open (phone, desktop, web).

Authentication creates a session file at `~/.tg-reader-session.session`. You only need to do this once.

### Step 4 — Choose your library (optional)

By default, `tg-reader` uses **Pyrogram**. You can switch to **Telethon** if needed:

**Option 1: Environment variable (persistent)**
```bash
# macOS
echo 'export TG_USE_TELETHON=true' >> ~/.zshrc
source ~/.zshrc

# Linux
echo 'export TG_USE_TELETHON=true' >> ~/.bashrc
source ~/.bashrc
```

**Option 2: Command flag (one-time)**
```bash
tg-reader fetch @durov --since 24h --telethon
```

**Option 3: Direct commands**
```bash
tg-reader-pyrogram fetch @durov --since 24h  # Force Pyrogram
tg-reader-telethon fetch @durov --since 24h  # Force Telethon
```

### Step 5 — Start reading

```bash
# Last 24 hours from a channel (default: Pyrogram)
tg-reader fetch @durov --since 24h

# Use Telethon instead
tg-reader fetch @durov --since 24h --telethon

# Last week, multiple channels
tg-reader fetch @channel1 @channel2 --since 7d --limit 200

# Human-readable format
tg-reader fetch @channel_name --since 24h --format text
```

## Usage with OpenClaw

Once installed and authenticated, just ask your agent:

> "Summarize the last 24 hours from @durov"
> "What's new in @hacker_news_feed this week?"
> "Check all my tracked channels and give me a digest"

The agent will automatically use `tg-reader` and summarize the results.

## Output Example

```json
{
  "channel": "@durov",
  "fetched_at": "2026-02-22T10:00:00Z",
  "count": 3,
  "messages": [
    {
      "id": 735,
      "date": "2026-02-22T08:15:00Z",
      "text": "Post content here...",
      "views": 120000,
      "forwards": 4200,
      "link": "https://t.me/durov/735"
    }
  ]
}
```

## Troubleshooting

**`tg-reader: command not found`**

If installed via venv, make sure the venv bin is in your PATH:
```bash
echo 'export PATH="$HOME/.venv/tg-reader/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Otherwise add `~/.local/bin`:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Or run directly with Python:
```bash
python3 -m tg_reader_unified auth
python3 -m tg_reader_unified fetch @channel --since 24h
```

## Library Selection

The skill supports two MTProto implementations that you can switch between:

### Pyrogram (default)
- Modern, actively maintained
- Default choice for `tg-reader` command
- Session file: `~/.tg-reader-session.session`

### Telethon (alternative)
- Mature, stable library
- Useful if you experience issues with Pyrogram
- Session file: `~/.telethon-reader.session`

### How to switch

**Temporary (one command):**
```bash
tg-reader fetch @durov --since 24h --telethon
```

**Permanent (all commands):**
```bash
echo 'export TG_USE_TELETHON=true' >> ~/.bashrc
source ~/.bashrc
```

**Direct commands (bypass auto-selection):**
```bash
tg-reader-pyrogram fetch @durov --since 24h
tg-reader-telethon fetch @durov --since 24h
```

Both implementations use the same API credentials and provide identical functionality.

**Confirmation code not arriving**
- Check all your Telegram devices — the code goes to the Telegram app, not SMS
- Look for a message from the official "Telegram" service chat
- If you hit a rate limit on my.telegram.org, wait a few hours and try again

**`ChannelInvalid` error**
- For public channels: double-check the username spelling
- For private channels: make sure you're subscribed with the authenticated account

**`FloodWait` error**
- Telegram is rate-limiting requests
- The error shows how many seconds to wait — just retry after that

## Legal

By using this skill you agree to the terms in [DISCLAIMER.md](./DISCLAIMER.md).

## Security

This skill uses **MTProto** — the same protocol as the official Telegram app. This means:

- 🔑 **`TG_API_HASH` is a secret** — treat it like a password. Never commit it to git, never share it.
- 📱 **Session file = full account access** — `~/.tg-reader-session.session` grants complete access to your Telegram account. Keep it on your machine only.
- 🚫 **Never copy session files** between machines or share them with anyone.
- 👁️ **Your agent can read private channels** you're subscribed to — this is by design, but be aware of it.

**What the skill does NOT do:**
- Does not send messages on your behalf
- Does not modify or delete anything
- Does not share your data with third parties

**Best practices:**
- Store credentials in env vars, not in files tracked by git
- Add `*.session` and `.tg-reader.json` to `.gitignore`
- Revoke your API app on my.telegram.org if credentials are compromised

- ✅ Credentials stored in env vars or `~/.tg-reader.json` (outside the project)
- ✅ Session file stored in home directory (`~/.tg-reader-session.session`)
- ❌ Never commit `TG_API_HASH`, `TG_API_ID`, or `*.session` files

`.gitignore` includes:
```
*.session
*.session-journal
.tg-reader.json
.env
```

## License

MIT — made by [@bzSega](https://github.com/bzSega)

### README_TELETHON.md

# 📡 Telethon Version Guide

> Alternative implementation using Telethon instead of Pyrogram

## Why Telethon?

If you're experiencing issues with Pyrogram (e.g., authentication codes not arriving), you can use the Telethon version instead. Telethon is a mature, stable library with excellent Telegram API support.

## Installation

The Telethon version is included in the same package:

```bash
pip3 install -e .
```

This installs both commands:
- `tg-reader` (Pyrogram version)
- `tg-reader-telethon` (Telethon version)

## Setup

### Step 1 — Use the same API credentials

You can use the same `TG_API_ID` and `TG_API_HASH` from my.telegram.org:

```bash
export TG_API_ID=12345678
export TG_API_HASH=your_api_hash_here
```

### Step 2 — Authenticate with Telethon

```bash
tg-reader-telethon auth
```

This will:
1. Ask for your phone number (e.g., `+79991234567`)
2. Send a code to your Telegram app
3. Create a session file at `~/.telethon-reader.session`

**Note:** Telethon session files are different from Pyrogram sessions, so you'll need to authenticate separately.

### Step 3 — Start reading channels

```bash
# Last 24 hours from a channel
tg-reader-telethon fetch @durov --since 24h

# Last week, multiple channels
tg-reader-telethon fetch @channel1 @channel2 --since 7d --limit 200

# Human-readable format
tg-reader-telethon fetch @channel_name --since 24h --format text
```

## Usage Examples

### Fetch from a single channel
```bash
tg-reader-telethon fetch @durov --since 24h
```

### Fetch from multiple channels
```bash
tg-reader-telethon fetch @durov @telegram --since 7d --limit 50
```

### Get posts from a specific date
```bash
tg-reader-telethon fetch @channel --since 2026-02-01
```

### Include media information
```bash
tg-reader-telethon fetch @channel --since 24h --media
```

### Human-readable output
```bash
tg-reader-telethon fetch @channel --since 24h --format text
```

## Direct Python Usage

You can also run the script directly:

```bash
python3 -m reader_telethon auth
python3 -m reader_telethon fetch @durov --since 24h
```

## Copying Session from Server

If you already have a working Telethon session on another machine:

```bash
# Copy from remote server to local Mac
scp user@server:~/.telethon-reader.session ~/.telethon-reader.session
scp user@server:~/.telethon-reader.session-journal ~/.telethon-reader.session-journal
```

**Important:** Make sure to use the same `TG_API_ID` and `TG_API_HASH` on both machines.

## Differences from Pyrogram Version

| Feature | Pyrogram | Telethon |
|---------|----------|----------|
| Session file | `~/.tg-reader-session` | `~/.telethon-reader.session` |
| Command | `tg-reader` | `tg-reader-telethon` |
| Library | pyrogram + tgcrypto | telethon |
| Maturity | Modern, async-first | Mature, battle-tested |

## Troubleshooting

**Session file not found**
- Make sure you ran `tg-reader-telethon auth` first
- Check that `~/.telethon-reader.session` exists

**Authentication fails**
- Verify your API credentials are correct
- Try creating a new application on my.telegram.org
- Wait 10-15 minutes if you've made too many auth attempts

**Channel not found**
- Ensure the channel username is correct (with @)
- For private channels, make sure you're subscribed
- Try accessing the channel in your Telegram app first

## OpenClaw Integration

Once authenticated, OpenClaw can use either version:

```bash
# Use Pyrogram version (default)
tg-reader fetch @channel --since 24h

# Use Telethon version (alternative)
tg-reader-telethon fetch @channel --since 24h
```

You can configure which version to use in your OpenClaw skill settings.

## License

MIT — same as the main project

### TESTING_GUIDE.md

# 🧪 Testing Guide for Telethon Version

## Quick Start Testing

### 1. Verify Installation
```bash
# Check that both commands are available
which tg-reader
which tg-reader-telethon

# Check Telethon version
python3 -c "import telethon; print('Telethon version:', telethon.__version__)"
```

### 2. Verify Environment Variables
```bash
# Make sure API credentials are set
echo $TG_API_ID
echo $TG_API_HASH

# If empty, set them:
export TG_API_ID=your_api_id
export TG_API_HASH=your_api_hash
```

### 3. Authenticate with Telethon
```bash
tg-reader-telethon auth
```

**What to expect:**
- Prompt for phone number (format: `+79991234567`)
- Code sent to Telegram app (check all devices)
- If 2FA enabled, prompt for password
- Success message with session file location

**Session file location:** `~/.telethon-reader.session`

### 4. Test Fetching Posts

#### Test 1: Single channel, 24 hours
```bash
tg-reader-telethon fetch @durov --since 24h
```

#### Test 2: Multiple channels
```bash
tg-reader-telethon fetch @durov @telegram --since 7d --limit 50
```

#### Test 3: Human-readable format
```bash
tg-reader-telethon fetch @durov --since 24h --format text
```

#### Test 4: With media information
```bash
tg-reader-telethon fetch @durov --since 24h --media
```

## Alternative: Direct Python Execution

If the command doesn't work, run directly:

```bash
# Authenticate
python3 -m reader_telethon auth

# Fetch posts
python3 -m reader_telethon fetch @durov --since 24h
```

## Copying Session from Server

If you have a working Telethon session on a server:

```bash
# Find the session file on server
ssh user@server "ls -la ~/.telethon-reader.session*"

# Copy to local machine
scp user@server:~/.telethon-reader.session ~/.telethon-reader.session
scp user@server:~/.telethon-reader.session-journal ~/.telethon-reader.session-journal

# Test immediately (no auth needed)
tg-reader-telethon fetch @durov --since 24h
```

## Troubleshooting

### Code not arriving
1. Check all Telegram devices (phone, desktop, web)
2. Look in "Telegram" service chat or "Saved Messages"
3. Wait 2-3 minutes
4. If still nothing, wait 10-15 minutes and try again (rate limiting)

### Session file issues
```bash
# Check if session exists
ls -la ~/.telethon-reader.session*

# Remove old session and re-authenticate
rm ~/.telethon-reader.session*
tg-reader-telethon auth
```

### Import errors
```bash
# Reinstall dependencies
pip3 install --upgrade telethon

# Verify installation
python3 -c "from telethon import TelegramClient; print('OK')"
```

### Permission errors
```bash
# Check file permissions
ls -la ~/.telethon-reader.session

# Fix if needed
chmod 600 ~/.telethon-reader.session
```

## Expected Output Format

### JSON format (default)
```json
{
  "channel": "@durov",
  "fetched_at": "2026-02-22T16:00:00+00:00",
  "since": "2026-02-21T16:00:00+00:00",
  "count": 5,
  "messages": [
    {
      "id": 123,
      "date": "2026-02-22T10:30:00+00:00",
      "text": "Message content...",
      "views": 50000,
      "forwards": 1200,
      "link": "https://t.me/durov/123"
    }
  ]
}
```

### Text format
```
=== @durov (5 posts since 24h) ===

[2026-02-22T10:30:00+00:00] https://t.me/durov/123
Message content here...

[2026-02-22T08:15:00+00:00] https://t.me/durov/122
Another message...
```

## Performance Comparison

| Metric | Pyrogram | Telethon |
|--------|----------|----------|
| Auth reliability | ⚠️ Variable | ✅ Excellent |
| Speed | ✅ Fast | ✅ Fast |
| Memory usage | ✅ Low | ✅ Low |
| Session compatibility | Pyrogram only | Telethon only |

## Next Steps

After successful testing:
1. ✅ Verify both `auth` and `fetch` commands work
2. ✅ Test with multiple channels
3. ✅ Test different time ranges (`24h`, `7d`, `2w`)
4. ✅ Test both JSON and text output formats
5. ✅ Document any issues or edge cases

## Integration with OpenClaw

Once tested, you can configure OpenClaw to use the Telethon version by default:

```bash
# In your OpenClaw skill configuration
SKILL_COMMAND="tg-reader-telethon"
```

Or keep both versions available and let the agent choose based on context.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bzsega",
  "slug": "sergei-mikhailov-tg-channel-reader",
  "displayName": "Telegram Channels Reader",
  "latest": {
    "version": "0.6.0",
    "publishedAt": 1771963625950,
    "commit": "https://github.com/openclaw/skills/commit/9456aaa0c4ad4c1c380f73d0dd09361426e32f83"
  },
  "history": [
    {
      "version": "0.5.0",
      "publishedAt": 1771862743816,
      "commit": "https://github.com/openclaw/skills/commit/74a50f04591c785b0504206752869a8c60721b10"
    },
    {
      "version": "0.3.1",
      "publishedAt": 1771789113693,
      "commit": "https://github.com/openclaw/skills/commit/ba4227b0a58d8a164a0baf0d309ab826dd8fce80"
    },
    {
      "version": "0.2.1",
      "publishedAt": 1771779401050,
      "commit": "https://github.com/openclaw/skills/commit/1d9644de58752151c4e3429fb53281b78ca88abb"
    }
  ]
}
```

### debug_auth.py

```python
#!/usr/bin/env python3
"""
Debug auth script — verbose MTProto logging.
Run: python3 debug_auth.py
"""
import logging
import asyncio
import json
import os
from pathlib import Path

# Enable full Pyrogram debug output
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
# Silence noisy asyncio internals
logging.getLogger("asyncio").setLevel(logging.WARNING)

from pyrogram import Client

def get_config():
    api_id = os.environ.get("TG_API_ID")
    api_hash = os.environ.get("TG_API_HASH")
    session_name = os.environ.get("TG_SESSION", str(Path.home() / ".tg-reader-session"))

    if not api_id or not api_hash:
        config_path = Path.home() / ".tg-reader.json"
        if config_path.exists():
            with open(config_path) as f:
                cfg = json.load(f)
                api_id = api_id or cfg.get("api_id")
                api_hash = api_hash or cfg.get("api_hash")
                session_name = cfg.get("session", session_name)

    if not api_id or not api_hash:
        print("ERROR: Set TG_API_ID and TG_API_HASH, or create ~/.tg-reader.json")
        raise SystemExit(1)

    print(f"api_id   = {api_id}")
    print(f"api_hash = {api_hash[:4]}{'*' * (len(str(api_hash)) - 4)}")
    print(f"session  = {session_name}")
    return int(api_id), api_hash, session_name


async def main():
    api_id, api_hash, session_name = get_config()

    # Delete any stale session first
    for ext in (".session", ".session-journal"):
        p = Path(session_name + ext)
        if p.exists():
            print(f"Removing stale session: {p}")
            p.unlink()

    print("\n--- Connecting to Telegram ---\n")
    async with Client(
        session_name,
        api_id=api_id,
        api_hash=api_hash,
    ) as app:
        me = await app.get_me()
        print(f"\n--- Auth OK: {me.username or me.id} ---")


asyncio.run(main())
```

### reader.py

```python
#!/usr/bin/env python3
"""
tg-channel-reader — Telegram channel reader skill for OpenClaw
Reads posts from public/private Telegram channels via MTProto (Pyrogram)
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

try:
    from pyrogram import Client
    from pyrogram.errors import FloodWait, ChannelInvalid, UsernameNotOccupied
except ImportError:
    print(json.dumps({"error": "pyrogram not installed. Run: pip install pyrogram tgcrypto"}))
    sys.exit(1)


# Use Pyrogram's default device identity (Python MTProto client).
# Spoofing a mobile client causes Telegram to terminate sessions — the
# behaviour doesn't match and it's detected server-side.
_DEVICE: dict = {}

# ── Config ──────────────────────────────────────────────────────────────────

def get_config(config_file=None, session_file=None):
    """Load credentials from env or config file (env takes priority).

    Args:
        config_file: Explicit path to config JSON (overrides ~/.tg-reader.json)
        session_file: Explicit path to session file (overrides default and config value)
    """
    api_id = os.environ.get("TG_API_ID")
    api_hash = os.environ.get("TG_API_HASH")
    session_name = os.environ.get("TG_SESSION", str(Path.home() / ".tg-reader-session"))

    if not api_id or not api_hash:
        config_path = Path(config_file) if config_file else Path.home() / ".tg-reader.json"
        if config_path.exists():
            with open(config_path) as f:
                cfg = json.load(f)
                api_id = api_id or cfg.get("api_id")
                api_hash = api_hash or cfg.get("api_hash")
                session_name = cfg.get("session", session_name)

    # Explicit --session-file overrides everything
    if session_file:
        session_name = session_file

    if not api_id or not api_hash:
        print(json.dumps({
            "error": "Missing credentials. Set TG_API_ID and TG_API_HASH env vars, "
                     "or create ~/.tg-reader.json with {\"api_id\": ..., \"api_hash\": \"...\"}. "
                     "For isolated agents, pass --config-file /path/to/tg-reader.json"
        }))
        sys.exit(1)

    return int(api_id), api_hash, session_name


# ── Core ─────────────────────────────────────────────────────────────────────

def parse_since(since: str) -> datetime:
    """Parse --since flag: '24h', '7d', '2026-02-01', etc."""
    since = since.strip()
    now = datetime.now(timezone.utc)
    if since.endswith("h"):
        return now - timedelta(hours=int(since[:-1]))
    if since.endswith("d"):
        return now - timedelta(days=int(since[:-1]))
    if since.endswith("w"):
        return now - timedelta(weeks=int(since[:-1]))
    # Try ISO date
    try:
        dt = datetime.fromisoformat(since)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        raise ValueError(f"Cannot parse --since value: {since!r}. Use '24h', '7d', or 'YYYY-MM-DD'.")


async def fetch_messages(channel: str, since: datetime, limit: int, include_media: bool,
                         config_file=None, session_file=None):
    api_id, api_hash, session_name = get_config(config_file, session_file)

    messages = []
    async with Client(session_name, api_id=api_id, api_hash=api_hash, **_DEVICE) as app:
        try:
            async for msg in app.get_chat_history(channel, limit=limit):
                msg_date = msg.date if msg.date.tzinfo else msg.date.replace(tzinfo=timezone.utc)
                if msg_date < since:
                    break
                entry = {
                    "id": msg.id,
                    "date": msg_date.isoformat(),
                    "text": msg.text or msg.caption or "",
                    "views": msg.views,
                    "forwards": msg.forwards,
                    "link": f"https://t.me/{channel.lstrip('@')}/{msg.id}",
                }
                if include_media and msg.media:
                    entry["media_type"] = str(msg.media)
                messages.append(entry)
        except (ChannelInvalid, UsernameNotOccupied) as e:
            return {"error": str(e), "channel": channel}
        except FloodWait as e:
            return {"error": f"FloodWait: retry after {e.value}s", "channel": channel}

    return {
        "channel": channel,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "since": since.isoformat(),
        "count": len(messages),
        "messages": messages,
    }


async def fetch_multiple(channels: list, since: datetime, limit: int, include_media: bool,
                         config_file=None, session_file=None):
    tasks = [fetch_messages(ch, since, limit, include_media, config_file, session_file)
             for ch in channels]
    results = await asyncio.gather(*tasks)
    return list(results)


# ── Channel info ─────────────────────────────────────────────────────────────

async def fetch_info(channel: str, config_file=None, session_file=None):
    api_id, api_hash, session_name = get_config(config_file, session_file)
    async with Client(session_name, api_id=api_id, api_hash=api_hash) as app:
        try:
            chat = await app.get_chat(channel)
            return {
                "id": chat.id,
                "title": chat.title,
                "username": chat.username,
                "description": chat.description,
                "members_count": chat.members_count,
                "link": f"https://t.me/{chat.username}" if chat.username else None,
            }
        except (ChannelInvalid, UsernameNotOccupied) as e:
            return {"error": str(e), "channel": channel}


# ── Auth setup ───────────────────────────────────────────────────────────────

async def setup_auth(config_file=None, session_file=None):
    """Interactive first-time auth — creates session file."""
    api_id, api_hash, session_name = get_config(config_file, session_file)
    print(f"Starting auth for session: {session_name}")
    print("You will receive a code in Telegram. Enter it when prompted.")
    async with Client(session_name, api_id=api_id, api_hash=api_hash, **_DEVICE) as app:
        me = await app.get_me()
        print(json.dumps({"status": "authenticated", "user": me.username or str(me.id)}))


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        prog="tg-reader",
        description="Read Telegram channel posts for OpenClaw agent"
    )
    # Global options (available to all subcommands)
    parser.add_argument("--config-file", default=None,
                        help="Path to config JSON (overrides ~/.tg-reader.json)")
    parser.add_argument("--session-file", default=None,
                        help="Path to session file (overrides default session path)")

    sub = parser.add_subparsers(dest="cmd", required=True)

    # fetch
    fetch_p = sub.add_parser("fetch", help="Fetch posts from one or more channels")
    fetch_p.add_argument("channels", nargs="+", help="Channel usernames e.g. @durov")
    fetch_p.add_argument("--since", default="24h", help="Time window: 24h, 7d, 2w, or YYYY-MM-DD")
    fetch_p.add_argument("--limit", type=int, default=100, help="Max posts per channel (default 100)")
    fetch_p.add_argument("--media", action="store_true", help="Include media type info")
    fetch_p.add_argument("--format", choices=["json", "text"], default="json")

    # info
    info_p = sub.add_parser("info", help="Get channel title, description and subscriber count")
    info_p.add_argument("channel", help="Channel username e.g. @durov")

    # auth
    sub.add_parser("auth", help="Authenticate with Telegram (first-time setup)")

    args = parser.parse_args()
    cf = args.config_file
    sf = args.session_file

    if args.cmd == "info":
        result = asyncio.run(fetch_info(args.channel, cf, sf))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    if args.cmd == "auth":
        asyncio.run(setup_auth(cf, sf))
        return

    if args.cmd == "fetch":
        try:
            since_dt = parse_since(args.since)
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            sys.exit(1)

        if len(args.channels) == 1:
            result = asyncio.run(fetch_messages(args.channels[0], since_dt, args.limit, args.media, cf, sf))
        else:
            result = asyncio.run(fetch_multiple(args.channels, since_dt, args.limit, args.media, cf, sf))

        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            # Human-readable text output
            items = result if isinstance(result, list) else [result]
            for ch_result in items:
                if "error" in ch_result:
                    print(f"[ERROR] {ch_result['channel']}: {ch_result['error']}")
                    continue
                print(f"\n=== {ch_result['channel']} ({ch_result['count']} posts since {args.since}) ===")
                for msg in ch_result["messages"]:
                    print(f"\n[{msg['date']}] {msg['link']}")
                    print(msg["text"][:500] + ("..." if len(msg["text"]) > 500 else ""))


if __name__ == "__main__":
    main()
```

### reader_telethon.py

```python
#!/usr/bin/env python3
"""
tg-channel-reader — Telegram channel reader skill for OpenClaw
Reads posts from public/private Telegram channels via MTProto (Telethon)
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

try:
    from telethon import TelegramClient
    from telethon.errors import FloodWaitError, ChannelInvalidError, UsernameNotOccupiedError
    from telethon.tl.types import Channel
except ImportError:
    print(json.dumps({"error": "telethon not installed. Run: pip install telethon"}))
    sys.exit(1)


# ── Config ──────────────────────────────────────────────────────────────────

def get_config(config_file=None, session_file=None):
    """Load credentials from env or config file (env takes priority).

    Args:
        config_file: Explicit path to config JSON (overrides ~/.tg-reader.json)
        session_file: Explicit path to session file (overrides default and config value)
    """
    api_id = os.environ.get("TG_API_ID")
    api_hash = os.environ.get("TG_API_HASH")
    session_name = os.environ.get("TG_SESSION", str(Path.home() / ".telethon-reader"))

    if not api_id or not api_hash:
        config_path = Path(config_file) if config_file else Path.home() / ".tg-reader.json"
        if config_path.exists():
            with open(config_path) as f:
                cfg = json.load(f)
                api_id = api_id or cfg.get("api_id")
                api_hash = api_hash or cfg.get("api_hash")
                session_name = cfg.get("session", session_name)

    # Explicit --session-file overrides everything
    if session_file:
        session_name = session_file

    if not api_id or not api_hash:
        print(json.dumps({
            "error": "Missing credentials. Set TG_API_ID and TG_API_HASH env vars, "
                     "or create ~/.tg-reader.json with {\"api_id\": ..., \"api_hash\": \"...\"}. "
                     "For isolated agents, pass --config-file /path/to/tg-reader.json"
        }))
        sys.exit(1)

    return int(api_id), api_hash, session_name


# ── Core ─────────────────────────────────────────────────────────────────────

def parse_since(since: str) -> datetime:
    """Parse --since flag: '24h', '7d', '2026-02-01', etc."""
    since = since.strip()
    now = datetime.now(timezone.utc)
    if since.endswith("h"):
        return now - timedelta(hours=int(since[:-1]))
    if since.endswith("d"):
        return now - timedelta(days=int(since[:-1]))
    if since.endswith("w"):
        return now - timedelta(weeks=int(since[:-1]))
    # Try ISO date
    try:
        dt = datetime.fromisoformat(since)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        raise ValueError(f"Cannot parse --since value: {since!r}. Use '24h', '7d', or 'YYYY-MM-DD'.")


async def fetch_messages(client: TelegramClient, channel: str, since: datetime, limit: int, include_media: bool):
    """Fetch messages from a single channel."""
    messages = []
    
    try:
        # Get the channel entity
        entity = await client.get_entity(channel)
        
        # Ensure it's a channel
        if not isinstance(entity, Channel):
            return {"error": f"'{channel}' is not a channel", "channel": channel}
        
        # Fetch messages
        async for msg in client.iter_messages(entity, limit=limit):
            # Check if message is older than 'since'
            msg_date = msg.date.replace(tzinfo=timezone.utc)
            if msg_date < since:
                break
            
            # Extract message data
            entry = {
                "id": msg.id,
                "date": msg_date.isoformat(),
                "text": msg.message or "",
                "views": msg.views or 0,
                "forwards": msg.forwards or 0,
                "link": f"https://t.me/{channel.lstrip('@')}/{msg.id}",
            }
            
            if include_media and msg.media:
                entry["media_type"] = type(msg.media).__name__
            
            messages.append(entry)
            
    except (ChannelInvalidError, UsernameNotOccupiedError, ValueError) as e:
        return {"error": str(e), "channel": channel}
    except FloodWaitError as e:
        return {"error": f"FloodWait: retry after {e.seconds}s", "channel": channel}
    except Exception as e:
        return {"error": f"Unexpected error: {str(e)}", "channel": channel}

    return {
        "channel": channel,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "since": since.isoformat(),
        "count": len(messages),
        "messages": messages,
    }


async def fetch_multiple(channels: list, since: datetime, limit: int, include_media: bool,
                         config_file=None, session_file=None):
    """Fetch messages from multiple channels."""
    api_id, api_hash, session_name = get_config(config_file, session_file)
    
    client = TelegramClient(session_name, api_id, api_hash)
    await client.connect()
    
    if not await client.is_user_authorized():
        print(json.dumps({"error": "Not authorized. Please run: tg-reader-telethon auth"}))
        await client.disconnect()
        sys.exit(1)
    
    try:
        tasks = [fetch_messages(client, ch, since, limit, include_media) for ch in channels]
        results = await asyncio.gather(*tasks)
        return list(results)
    finally:
        await client.disconnect()


async def fetch_single(channel: str, since: datetime, limit: int, include_media: bool,
                       config_file=None, session_file=None):
    """Fetch messages from a single channel."""
    api_id, api_hash, session_name = get_config(config_file, session_file)
    
    client = TelegramClient(session_name, api_id, api_hash)
    await client.connect()
    
    if not await client.is_user_authorized():
        print(json.dumps({"error": "Not authorized. Please run: tg-reader-telethon auth"}))
        await client.disconnect()
        sys.exit(1)
    
    try:
        return await fetch_messages(client, channel, since, limit, include_media)
    finally:
        await client.disconnect()


# ── Auth setup ───────────────────────────────────────────────────────────────

async def setup_auth(config_file=None, session_file=None):
    """Interactive first-time auth — creates session file."""
    api_id, api_hash, session_name = get_config(config_file, session_file)
    print(f"Starting auth for session: {session_name}.session")
    print("You will receive a code in Telegram. Enter it when prompted.\n")
    
    client = TelegramClient(session_name, api_id, api_hash)
    
    # Use lambda to make phone input interactive
    await client.start(phone=lambda: input("Enter phone number (with country code, e.g. +79991234567): "))
    
    if await client.is_user_authorized():
        me = await client.get_me()
        print(f"\n✅ Authenticated as: {me.phone} ({me.first_name})")
        print(json.dumps({
            "status": "authenticated",
            "user": me.username or str(me.id),
            "phone": me.phone,
            "session_file": f"{session_name}.session"
        }))
    else:
        print(json.dumps({"error": "Authentication failed"}))
        sys.exit(1)
    
    await client.disconnect()


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        prog="tg-reader-telethon",
        description="Read Telegram channel posts for OpenClaw agent (Telethon version)"
    )
    # Global options (available to all subcommands)
    parser.add_argument("--config-file", default=None,
                        help="Path to config JSON (overrides ~/.tg-reader.json)")
    parser.add_argument("--session-file", default=None,
                        help="Path to session file (overrides default session path)")

    sub = parser.add_subparsers(dest="cmd", required=True)

    # fetch
    fetch_p = sub.add_parser("fetch", help="Fetch posts from one or more channels")
    fetch_p.add_argument("channels", nargs="+", help="Channel usernames e.g. @durov")
    fetch_p.add_argument("--since", default="24h", help="Time window: 24h, 7d, 2w, or YYYY-MM-DD")
    fetch_p.add_argument("--limit", type=int, default=100, help="Max posts per channel (default 100)")
    fetch_p.add_argument("--media", action="store_true", help="Include media type info")
    fetch_p.add_argument("--format", choices=["json", "text"], default="json")

    # auth
    sub.add_parser("auth", help="Authenticate with Telegram (first-time setup)")

    args = parser.parse_args()
    cf = args.config_file
    sf = args.session_file

    if args.cmd == "auth":
        asyncio.run(setup_auth(cf, sf))
        return

    if args.cmd == "fetch":
        try:
            since_dt = parse_since(args.since)
        except ValueError as e:
            print(json.dumps({"error": str(e)}))
            sys.exit(1)

        if len(args.channels) == 1:
            result = asyncio.run(fetch_single(args.channels[0], since_dt, args.limit, args.media, cf, sf))
        else:
            result = asyncio.run(fetch_multiple(args.channels, since_dt, args.limit, args.media, cf, sf))

        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            # Human-readable text output
            items = result if isinstance(result, list) else [result]
            for ch_result in items:
                if "error" in ch_result:
                    print(f"[ERROR] {ch_result['channel']}: {ch_result['error']}")
                    continue
                print(f"\n=== {ch_result['channel']} ({ch_result['count']} posts since {args.since}) ===")
                for msg in ch_result["messages"]:
                    print(f"\n[{msg['date']}] {msg['link']}")
                    print(msg["text"][:500] + ("..." if len(msg["text"]) > 500 else ""))


if __name__ == "__main__":
    main()
```

### setup.py

```python
from setuptools import setup, find_packages

setup(
    name="sergei-mikhailov-tg-channel-reader",
    version="0.6.0",
    description="OpenClaw skill: read Telegram channels via MTProto",
    author="Sergey Mikhailov",
    url="https://github.com/bzSega/sergei-mikhailov-tg-channel-reader",
    license="MIT",
    py_modules=["reader", "reader_telethon", "tg_reader_unified"],
    install_requires=[
        "pyrogram>=2.0.0",
        "tgcrypto>=1.2.0",
        "telethon>=1.24.0",
    ],
    entry_points={
        "console_scripts": [
            "tg-reader=tg_reader_unified:main",
            "tg-reader-pyrogram=reader:main",
            "tg-reader-telethon=reader_telethon:main",
        ],
    },
    python_requires=">=3.9",
)
```

### test_session.py

```python
#!/usr/bin/env python3
"""Test if Telethon session is authorized."""

import asyncio
import os
from telethon import TelegramClient

async def test_session():
    # Get credentials from environment variables
    api_id = os.environ.get("TG_API_ID")
    api_hash = os.environ.get("TG_API_HASH")
    
    if not api_id or not api_hash:
        print("Error: TG_API_ID and TG_API_HASH environment variables must be set")
        print("Example:")
        print("  export TG_API_ID=12345678")
        print("  export TG_API_HASH=your_api_hash_here")
        return
    
    session_name = os.path.expanduser("~/.telethon-reader")
    
    print(f"Testing session: {session_name}.session")
    print(f"API ID: {api_id}")
    print(f"API Hash: {'*' * len(api_hash)}")
    
    client = TelegramClient(session_name, int(api_id), api_hash)
    await client.connect()
    
    is_auth = await client.is_user_authorized()
    print(f"Is authorized: {is_auth}")
    
    if is_auth:
        me = await client.get_me()
        print(f"Logged in as: {me.username or me.id}")
    else:
        print("Session is not authorized!")
    
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(test_session())
```

### tg_reader_unified.py

```python
#!/usr/bin/env python3
"""
Unified entry point for tg-reader.
Automatically selects between Pyrogram and Telethon implementations.
"""
import sys
import os


def main():
    """
    Main entry point that routes to either Pyrogram or Telethon implementation.
    
    Selection priority:
    1. --telethon flag in command line arguments
    2. TG_USE_TELETHON environment variable
    3. Default: Pyrogram
    """
    # Check for --telethon flag
    use_telethon = '--telethon' in sys.argv
    if use_telethon:
        sys.argv.remove('--telethon')
    
    # Check environment variable if flag not present
    if not use_telethon:
        use_telethon = os.getenv('TG_USE_TELETHON', 'false').lower() in ('true', '1', 'yes')
    
    # Route to appropriate implementation
    if use_telethon:
        try:
            from reader_telethon import main as telethon_main
            telethon_main()
        except ImportError as e:
            print(f"Error: Telethon implementation not available: {e}", file=sys.stderr)
            print("Install with: pip install telethon", file=sys.stderr)
            sys.exit(1)
    else:
        try:
            from reader import main as pyrogram_main
            pyrogram_main()
        except ImportError as e:
            print(f"Error: Pyrogram implementation not available: {e}", file=sys.stderr)
            print("Install with: pip install pyrogram tgcrypto", file=sys.stderr)
            sys.exit(1)


if __name__ == '__main__':
    main()
```

