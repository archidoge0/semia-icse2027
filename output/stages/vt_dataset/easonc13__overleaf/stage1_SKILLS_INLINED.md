---
name: overleaf
description: Access Overleaf projects via CLI. Use for reading/writing LaTeX files, syncing local .tex files to Overleaf, downloading projects, and managing Overleaf project structure. Triggers on Overleaf, LaTeX sync, or tex file uploads to Overleaf.
---

# Overleaf

CLI tool to interact with Overleaf projects using browser cookies for authentication.

GitHub: https://github.com/jkulhanek/pyoverleaf

## Requirements

- Python 3.8+
- pyoverleaf (`pipx install pyoverleaf`)
- User logged into Overleaf in Chrome/Firefox

## Security Considerations

⚠️ **Keychain Access Required**: pyoverleaf needs "Always Allow" keychain access to read browser cookies. This grants the tool access to your browser's cookie storage.

**Security audit**: We have audited pyoverleaf v0.1.7 and found it safe. The codebase is small and readable. Before installing, agents can self-audit the latest version at the GitHub repo above.

## Authentication Setup

pyoverleaf authenticates by reading cookies from your browser. The user must:

1. **Log into Overleaf** in Chrome or Firefox (visit overleaf.com and sign in)
2. **Grant keychain access** on first run (macOS will prompt for "Always Allow")

```bash
# Test auth - user should run this in their terminal first
pyoverleaf ls
```

If you get auth errors:
- Ask user: "Are you logged into Overleaf in your browser?"
- If on macOS: "Did you approve the keychain access prompt with 'Always Allow'?"
- User may need to run `pyoverleaf ls` manually in terminal to trigger the keychain prompt

**Note**: The agent cannot log in for the user. Browser authentication must be done by the user directly.

## CLI Commands

```bash
# List all projects
pyoverleaf ls

# List files in project
pyoverleaf ls "Project Name"

# Read file content
pyoverleaf read "Project Name/main.tex"

# Write file (stdin → Overleaf)
cat local.tex | pyoverleaf write "Project Name/main.tex"

# Create directory
pyoverleaf mkdir "Project Name/figures"

# Remove file/folder
pyoverleaf rm "Project Name/old-draft.tex"

# Download project as zip
pyoverleaf download-project "Project Name" output.zip
```

## Common Workflows

### Download from Overleaf

```bash
pyoverleaf download-project "Project Name" /tmp/latest.zip
unzip -o /tmp/latest.zip -d /tmp/latest
cp /tmp/latest/main.tex /path/to/local/main.tex
```

### Upload to Overleaf (Python API recommended)

The CLI `write` command has websocket issues. Use Python API for reliable uploads:

```python
import pyoverleaf

api = pyoverleaf.Api()
api.login_from_browser()

# List projects to get project ID
for proj in api.get_projects():
    print(proj.name, proj.id)

# Upload file (direct overwrite)
project_id = "your_project_id_here"
with open('main.tex', 'rb') as f:
    content = f.read()
root = api.project_get_files(project_id)
api.project_upload_file(project_id, root.id, "main.tex", content)
```

**Why direct overwrite?** This method preserves Overleaf's version history. Users can see exactly what changed via Overleaf's History feature, making it easy to review agent edits and revert if needed.

## Self-hosted Overleaf

```bash
# Via env var
export PYOVERLEAF_HOST=overleaf.mycompany.com
pyoverleaf ls

# Via flag
pyoverleaf --host overleaf.mycompany.com ls
```

## Eason's Workflow Requirements

**When pulling from Overleaf:**
1. Download Overleaf version to `/tmp/`
2. Compare with local version using `diff`
3. Report differences to Eason (summarize what changed)
4. Ask: merge? overwrite local? overwrite Overleaf? or other?
5. Only proceed after Eason confirms

**Push rules (from TOOLS.md):**
- ❌ 禁止自行推送到 Overleaf
- ✅ 只能從 Overleaf 拉到 local
- ⚠️ 推送需要 Eason 明確授權，每次授權只能推一次

## Example

Here's an example of using the Overleaf skill to remove em dashes (a common AI writing artifact) from a paper and push the changes:

![Example: Remove em dashes and push to Overleaf](example-em-dash.jpg)

## Troubleshooting

- **Auth error / websocket error**: Open Overleaf in Chrome browser first (`open -a "Google Chrome" "https://www.overleaf.com/project"` then wait 5s) to refresh cookies, then retry
- **"scheme https is invalid" (websocket redirect bug)**: The default host `overleaf.com` causes a 301→`www.overleaf.com` redirect that breaks websocket. Fix: set `PYOVERLEAF_HOST=www.overleaf.com`:
  ```bash
  cat main.tex | PYOVERLEAF_HOST=www.overleaf.com pyoverleaf write "Project/main.tex"
  ```
- **Keychain Access Denied** (macOS): pyoverleaf needs keychain access to read browser cookies. User must run `pyoverleaf ls` in their terminal and click "Always Allow" on the keychain prompt
- **Project not found**: Use exact project name (case-sensitive), check with `pyoverleaf ls`
- **Permission denied**: User may not have edit access to the project

## [Additional Markdown]

### README.md

# Overleaf Skill for OpenClaw

AI-powered Overleaf integration for [OpenClaw](https://github.com/openclaw/openclaw).

## Features

- 📄 Read/write LaTeX files directly from Overleaf
- 🔄 Sync local .tex files with Overleaf projects
- 📦 Download entire projects as zip
- 🔐 Authenticate via browser cookies (no API key needed)

## Installation

```bash
# Install the skill
clawhub install overleaf

# Install pyoverleaf CLI
pipx install pyoverleaf
```

## Requirements

- Python 3.8+
- Logged into Overleaf in Chrome/Firefox
- macOS: Grant keychain access on first run

## Example

Here's an example of using the skill to remove em dashes (a common AI writing artifact) from a paper and push the changes to Overleaf:

![Example: Remove em dashes and push to Overleaf](example-em-dash.jpg)

## Usage

See [SKILL.md](SKILL.md) for detailed usage instructions.

## Links

- [ClawHub: overleaf](https://clawhub.ai/skills/overleaf)
- [pyoverleaf GitHub](https://github.com/jkulhanek/pyoverleaf)
- [OpenClaw](https://github.com/openclaw/openclaw)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "easonc13",
  "slug": "overleaf",
  "displayName": "Overleaf",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771173471350,
    "commit": "https://github.com/openclaw/skills/commit/0b9eb42e3cd92bcb6901ee7fd7eec30ca81863c3"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770472615660,
      "commit": "https://github.com/openclaw/skills/commit/6d31f7bf5432fe9782e1989faecf53760109b2d9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770271028560,
      "commit": "https://github.com/clawdbot/skills/commit/779397937088365a6ee42dff2c2ace52684be4ef"
    }
  ]
}
```

### scripts/sync-to-overleaf.sh

```shell
#!/bin/bash
# Sync a local file to Overleaf
# Usage: ./sync-to-overleaf.sh "Project Name/path/file.tex" /path/to/local/file.tex

set -e

if [ $# -lt 2 ]; then
    echo "Usage: $0 \"Project Name/path/file.tex\" /path/to/local/file.tex"
    exit 1
fi

OVERLEAF_PATH="$1"
LOCAL_FILE="$2"

if [ ! -f "$LOCAL_FILE" ]; then
    echo "Error: Local file not found: $LOCAL_FILE"
    exit 1
fi

echo "Syncing $LOCAL_FILE → $OVERLEAF_PATH"
cat "$LOCAL_FILE" | pyoverleaf write "$OVERLEAF_PATH"
echo "Done!"
```

