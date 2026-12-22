---
name: nextcloud
description: "Nextcloud file and folder management via WebDAV + OCS API. Use when: (1) creating, reading, writing, renaming, moving, copying, or deleting files/folders, (2) listing or searching directory contents, (3) toggling favorites or managing system tags, (4) checking storage quota. NOT for: Nextcloud Talk, Calendar/Contacts (use CalDAV), app management (requires admin), large binary transfers, or creating share links (share capability not included by default - see README)."
homepage: https://github.com/rwx-g/openclaw-skill-nextcloud
compatibility: Python 3.9+ · no external dependencies · network access to Nextcloud instance
metadata:
  {
    "openclaw": {
      "emoji": "☁️",
      "requires": { "env": ["NC_URL", "NC_USER", "NC_APP_KEY"] },
      "primaryEnv": "NC_APP_KEY"
    }
  }
ontology:
  reads: [files, folders, user, quota, capabilities]
  writes: [files, folders, tags, favorites]
---

# Nextcloud Skill

Full Nextcloud client: WebDAV (files/folders) + OCS (tags, user info). Zero external dependencies - stdlib only (urllib).
Credentials: `~/.openclaw/secrets/nextcloud_creds` · Config: `~/.openclaw/config/nextcloud/config.json`

## Trigger phrases

Load this skill immediately when the user says anything like:

- "upload / save / write this file on Nextcloud / NC / cloud"
- "create a folder on Nextcloud", "mkdir in NC"
- "list / browse / show what's in [folder] on Nextcloud"
- "search for [file] in NC", "find [file] on Nextcloud"
- "read / get / download [file] from Nextcloud"
- "rename / move / copy [file] on Nextcloud"
- "check my storage quota", "how much space on NC"
- "tag this file", "mark as favorite on Nextcloud"

## Quick Start

```bash
python3 scripts/nextcloud.py config    # verify credentials + active config
python3 scripts/nextcloud.py quota     # test connection + show storage
python3 scripts/nextcloud.py ls /      # list root directory
```

## Setup

```bash
python3 scripts/setup.py       # interactive: credentials + permissions + connection test
python3 scripts/init.py        # validate all configured permissions against live instance
```

> init.py only runs write/delete tests when both `allow_write=true` and `allow_delete=true`. When `allow_delete=false`, write tests are skipped - no test artifacts are created or left behind.

**Manual** - `~/.openclaw/secrets/nextcloud_creds` (chmod 600):
```
NC_URL=https://cloud.example.com
NC_USER=username
NC_APP_KEY=app-password
```
App password: Nextcloud → Settings → Security → App passwords.

**config.json** - behavior restrictions:

| Key | Default | Effect |
|-----|---------|--------|
| `base_path` | `"/"` | Restrict agent to subtree (e.g. `"/Jarvis"`) |
| `allow_write` | `false` | mkdir, write, rename, copy (enable explicitly) |
| `allow_delete` | `false` | delete files and folders (enable explicitly) |
| `readonly_mode` | `false` | override: block all writes regardless of above |

> **Safe defaults:** both `allow_write` and `allow_delete` are `false` by default. Enable each explicitly only when needed. Combine with a restricted `base_path` (e.g. `"/Jarvis"`) to limit the agent's scope.
> **Share capability** is not included by default. See README for instructions on how to restore it if needed.

## Storage & credentials

The skill reads and writes the following paths. All usage is intentional and documented:

| Path | Written by | Purpose |
|------|-----------|---------|
| `~/.openclaw/secrets/nextcloud_creds` | `setup.py` | Nextcloud credentials (NC_URL, NC_USER, NC_APP_KEY). chmod 600. Never committed. |
| `~/.openclaw/config/nextcloud/config.json` | `setup.py` | Behavior restrictions (base_path, allow_write, allow_delete, readonly_mode). No secrets. Not in skill dir - survives clawhub updates. |

Credentials can also be provided via environment variables (`NC_URL`, `NC_USER`, `NC_APP_KEY`) instead of the creds file. The skill checks env vars first.

**Cleanup on uninstall:** `clawhub uninstall nextcloud-files` removes the skill directory. To also remove credentials and config:
```bash
python3 scripts/setup.py --cleanup
```
On reinstall, any existing config at `~/.openclaw/config/nextcloud/config.json` is picked up automatically.

## Module usage

```python
from scripts.nextcloud import NextcloudClient
nc = NextcloudClient()
nc.write_file("/Jarvis/notes.md", "# Notes\n...")
nc.mkdir("/Jarvis/Articles")
items = nc.list_dir("/Jarvis")
```

## CLI reference

```bash
# Files & folders
python3 scripts/nextcloud.py mkdir /path/folder
python3 scripts/nextcloud.py write /path/file.md --content "# Title"
python3 scripts/nextcloud.py write /path/file.md --file local.md
python3 scripts/nextcloud.py write /path/file.md --content "new entry" --append
python3 scripts/nextcloud.py read  /path/file.md
python3 scripts/nextcloud.py rename /old /new
python3 scripts/nextcloud.py copy   /src /dst
python3 scripts/nextcloud.py delete /path
python3 scripts/nextcloud.py exists /path          # exit 0/1

# Listing & search
python3 scripts/nextcloud.py ls /path --depth 2 --json
python3 scripts/nextcloud.py search "keyword" --path /folder --limit 20

# Favorites & tags
python3 scripts/nextcloud.py favorite /path/file.md
python3 scripts/nextcloud.py tags
python3 scripts/nextcloud.py tag-create "research"
python3 scripts/nextcloud.py tag-assign <file_id> <tag_id>

# Account
python3 scripts/nextcloud.py quota
python3 scripts/nextcloud.py config
```

## Templates

### Structured workspace setup
```bash
python3 scripts/nc_setup.py --root Jarvis --folders Articles,LinkedIn,Recherche,Veille
```

### Append to a running log
```python
nc.append_to_file("/Jarvis/log.md", f"\n## {today}\n{entry}\n")
```

### Read and update a JSON list
```python
items = nc.read_json("/Jarvis/Veille/articles.json")
items["articles"].append(new_article)
nc.write_json("/Jarvis/Veille/articles.json", items)
```

### Tag a file after creation
```python
ls = nc.list_dir("/Jarvis/Articles", depth=1)
file_id = next(f["file_id"] for f in ls if f["name"] == "article.md")
tags = nc.get_tags()
tag_id = next(t["id"] for t in tags if t["name"] == "published")
nc.assign_tag(file_id, tag_id)
```

## Ideas
- Sandbox the agent with `base_path: "/Jarvis"` - it can't touch anything else
- Store agent-produced Markdown files and auto-share a read-only link in the reply
- Use `append_to_file` for rolling logs or changelogs
- Use `write_json` + `read_json` for persistent state between sessions
- Auto-tag files by category (research / draft / published)

## Combine with

| Skill | Workflow |
|-------|----------|
| **ghost** | Write a post → save Markdown draft to NC → publish to Ghost |
| **summarize** | Summarize a URL → save summary as `.md` to NC |
| **gmail** | Receive an attachment → save to NC for archiving |
| **obsidian** | Sync Obsidian vault notes to NC for remote backup |
| **self-improving-agent** | Log agent learnings to NC for persistent, searchable history |

## API reference
See `references/api.md` for WebDAV/OCS endpoint details, PROPFIND properties, and error codes.

## Troubleshooting
See `references/troubleshooting.md` for common errors and fixes.

## [Additional Markdown]

### README.md

# ☁️ openclaw-skill-nextcloud

> OpenClaw skill - Nextcloud file management via WebDAV + OCS API

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-blue)](https://openclaw.ai)
[![ClawHub](https://img.shields.io/badge/ClawHub-nextcloud--files-green)](https://clawhub.ai/Romain-Grosos/nextcloud-files)

Nextcloud client for OpenClaw agents. Covers file/folder management (WebDAV), tags, favorites, and user info (OCS). Includes interactive setup wizard, connection + permission validation, and a behavior restriction system via `config.json`.

> **Share capability** is not included by default. This keeps the skill's security surface minimal - no public links can be created autonomously. See [Restoring share capability](#restoring-share-capability) if you need it.

## Install

```bash
clawhub install nextcloud-files
```

Or manually:

```bash
git clone https://github.com/rwx-g/openclaw-skill-nextcloud \
  ~/.openclaw/workspace/skills/nextcloud
```

## Setup

```bash
python3 scripts/setup.py       # credentials + permissions + connection test
python3 scripts/init.py        # validate all configured permissions
```

You'll need a Nextcloud **App Password**: Settings → Security → App passwords.

> init.py only runs write/delete tests when both `allow_write=true` and `allow_delete=true`. When `allow_delete=false`, write tests are skipped - no artifacts are created and none can be left on your instance.

## What it can do

| Category | Operations |
|----------|-----------|
| Files | create, read, write, append, rename, move, copy |
| Folders | create, rename, move, copy |
| Search | search by filename (DASL) |
| Tags | list, create, assign, remove (system tags) |
| Favorites | toggle |
| Account | quota, user info, server capabilities |

## Configuration

Credentials → `~/.openclaw/secrets/nextcloud_creds` (chmod 600, never committed)

Required variables (set by `setup.py` or manually):

```
NC_URL=https://your-nextcloud.com
NC_USER=your_username
NC_APP_KEY=your_app_password
```

Behavior → `config.json` in skill directory (not shipped, created by `setup.py`):

```json
{
  "base_path": "/Jarvis",
  "allow_write": false,
  "allow_delete": false,
  "readonly_mode": false
}
```

A `config.example.json` with safe defaults is included as reference. Copy it to `config.json` if you prefer not to run `setup.py`.

> **Safe defaults:** both `allow_write` and `allow_delete` are `false` by default. Enable each explicitly only when needed. The skill operates read-only until you grant write access.

## Requirements

- Python 3.9+
- No external dependencies (stdlib only)
- Network access to Nextcloud instance

## Documentation

- [SKILL.md](SKILL.md) - full skill instructions, CLI reference, templates
- [references/api.md](references/api.md) - WebDAV + OCS endpoint reference
- [references/troubleshooting.md](references/troubleshooting.md) - common errors and fixes

## Restoring share capability

Share functionality (public links, user shares) is intentionally excluded from the default build to minimize the skill's security surface and avoid false positives from security scanners.

If you need it, open a GitHub issue or PR - or add it manually by implementing the following in `scripts/nextcloud.py`:

- `_check_share()` guard method (reads `allow_share` from config)
- `create_share_link()`, `create_user_share()`, `get_shares()`, `update_share()`, `delete_share()` using the OCS endpoint `{base_url}/ocs/v2.php/apps/files_sharing/api/v1/shares`
- `allow_share`, `share_default_permissions`, `share_default_expire_days` keys in `_DEFAULT_CONFIG` and `config.json`

All share methods call `self._check_share()` as first guard and `self._enforce_base(path)` for scope restriction.

> When re-enabling share, set `allow_share=true` in `config.json` and keep `share_default_permissions=1` (read-only) as a safe default.

## License

[MIT](LICENSE)

### references/api.md

# Nextcloud API Reference

Read this file when you need details on specific endpoints, error codes, or field values
not covered by the main SKILL.md.

## Table of Contents
1. [WebDAV - Base URL & Auth](#1-webdav--base-url--auth)
2. [WebDAV Methods](#2-webdav-methods)
3. [OCS - Sharing API](#3-ocs--sharing-api)
4. [OCS - User & Capabilities](#4-ocs--user--capabilities)
5. [OCS - System Tags](#5-ocs--system-tags)
6. [Share Permissions Bitmask](#6-share-permissions-bitmask)
7. [Error Codes](#7-error-codes)
8. [PROPFIND Properties](#8-propfind-properties)

---

## 1. WebDAV - Base URL & Auth

```
Base URL : {NC_URL}/remote.php/dav/files/{username}/
Auth     : HTTP Basic (username + app password)
Headers  : OCS-APIRequest: true   (for OCS endpoints only)
           Accept: application/json (for OCS JSON responses)
```

All paths are relative to the user's root. Example:
```
/remote.php/dav/files/alice/Documents/report.pdf
```

---

## 2. WebDAV Methods

### GET - Read file
```
GET /remote.php/dav/files/{user}/{path}
Response: file content (binary or text)
Status: 200 OK | 404 Not Found | 401 Unauthorized
```

### PUT - Create or overwrite file
```
PUT /remote.php/dav/files/{user}/{path}
Body: file content
Headers: Content-Type: text/plain (or appropriate MIME)
Status: 201 Created | 204 No Content (overwrite) | 409 Conflict (parent missing)
```

### MKCOL - Create directory
```
MKCOL /remote.php/dav/files/{user}/{path}
Status: 201 Created | 405 Already Exists | 409 Parent missing
```

### DELETE - Remove file or directory
```
DELETE /remote.php/dav/files/{user}/{path}
Status: 204 No Content | 404 Not Found
Note: Nextcloud moves to trash if trashbin app is enabled.
```

### MOVE - Rename or move
```
MOVE /remote.php/dav/files/{user}/{old_path}
Headers:
  Destination: {full_url_of_new_path}
  Overwrite: T (overwrite) | F (fail if exists)
Status: 201 Created | 204 No Content | 412 Precondition Failed (Overwrite:F, target exists)
```

### COPY - Duplicate
```
COPY /remote.php/dav/files/{user}/{src}
Headers:
  Destination: {full_url_of_dst}
  Overwrite: T | F
  Depth: infinity (for directories)
Status: 201 Created | 204 No Content
```

### PROPFIND - List directory / file metadata
```
PROPFIND /remote.php/dav/files/{user}/{path}
Headers: Depth: 0 (file only) | 1 (one level) | infinity (recursive, expensive)
Body: XML propfind request (see SKILL.md)
Status: 207 Multi-Status
```

### PROPPATCH - Set properties (favorites, etc.)
```
PROPPATCH /remote.php/dav/files/{user}/{path}
Body: XML propertyupdate
  <oc:favorite>1</oc:favorite>  (1=favorite, 0=unfavorite)
Status: 207 Multi-Status
```

### SEARCH - Search by filename (DASL)
```
SEARCH /remote.php/dav
Body: XML basicsearch with <d:like> on <d:displayname>
Status: 207 Multi-Status
Note: Full-text content search requires the Nextcloud Full Text Search app.
```

### HEAD - Check existence
```
HEAD /remote.php/dav/files/{user}/{path}
Status: 200 OK (exists) | 404 Not Found
```

---

## 3. OCS - Sharing API

Base URL: `{NC_URL}/ocs/v2.php/apps/files_sharing/api/v1`
Headers: `OCS-APIRequest: true`, `Accept: application/json`

### POST /shares - Create share
```
Body (form):
  path        : string  - path to file/folder (required)
  shareType   : int     - 0=user, 1=group, 3=public link, 4=email (required)
  shareWith   : string  - user/group ID (required for types 0 and 1)
  permissions : int     - bitmask (default: 17 for user shares, 1 for public links)
  password    : string  - optional, public links only
  expireDate  : string  - "YYYY-MM-DD", optional
  label       : string  - optional display label
  attributes  : string  - JSON array, e.g. [{"scope":"permissions","key":"download","value":false}]
Response: JSON with share data including id, token, url
OCS status: 100 = success
```

### GET /shares - List shares
```
Params:
  path     : string (optional filter)
  reshares : bool   (include reshares)
  subfiles : bool   (include shares in subfolders)
Response: JSON array of share objects
```

### PUT /shares/{id} - Update share
```
Body: same optional fields as POST
```

### DELETE /shares/{id} - Delete share
```
Status: 100 OCS success
```

---

## 4. OCS - User & Capabilities

### GET /ocs/v2.php/cloud/user
```
Returns: id, displayname, email, quota (used/free/total/relative), groups, language
```

### GET /ocs/v2.php/cloud/capabilities
```
Returns: version (major/minor/string), capabilities (files, sharing, theming, etc.)
Useful to detect: NC version, enabled apps, max file size, default share permissions
```

---

## 5. OCS - System Tags

Base URL: `{NC_URL}/remote.php/dav`

### PROPFIND /systemtags/ - List tags
```
Headers: Depth: 1
Props: oc:id, oc:display-name, oc:user-visible, oc:user-assignable
```

### POST /systemtags/ - Create tag
```
Body: JSON {"name": "tag-name", "userVisible": true, "userAssignable": true}
Response: 201 Created, Location header contains tag ID
```

### PUT /systemtags-relations/files/{fileId}/{tagId} - Assign tag
```
Status: 201 Created | 409 Already assigned
fileId: from oc:fileid property in PROPFIND response
```

### DELETE /systemtags-relations/files/{fileId}/{tagId} - Remove tag

---

## 6. Share Permissions Bitmask

| Value | Permission |
|-------|-----------|
| 1     | Read |
| 2     | Update (edit existing files) |
| 4     | Create (add new files) |
| 8     | Delete |
| 16    | Share (re-share) |
| 31    | All (1+2+4+8+16) |

**Common combos:**
- `1` - Read-only public link (default for public shares)
- `17` - Read + Share (default for user shares)
- `7` - Read + Update + Create (collaborative folder, no delete)
- `31` - Full access

---

## 7. Error Codes

### WebDAV HTTP codes
| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content (success, no body) |
| 207 | Multi-Status (PROPFIND/SEARCH responses) |
| 401 | Unauthorized - check credentials |
| 403 | Forbidden - insufficient permissions |
| 404 | Not Found |
| 405 | Method Not Allowed (MKCOL on existing path) |
| 409 | Conflict - parent directory doesn't exist |
| 412 | Precondition Failed - e.g. MOVE with Overwrite:F and target exists |
| 423 | Locked |
| 507 | Insufficient Storage - quota exceeded |

### OCS status codes
| Code | Meaning |
|------|---------|
| 100 | Success |
| 400 | Bad request / missing parameter |
| 403 | Forbidden |
| 404 | Not found |
| 997 | Unauthenticated |

---

## 8. PROPFIND Properties

Namespaces:
- `d:` → `DAV:`
- `oc:` → `http://owncloud.org/ns`
- `nc:` → `http://nextcloud.org/ns`

| Property | Namespace | Description |
|----------|-----------|-------------|
| `d:getlastmodified` | d | Last modified date (RFC 1123) |
| `d:getcontentlength` | d | File size in bytes |
| `d:getcontenttype` | d | MIME type |
| `d:resourcetype` | d | `<d:collection>` if folder, empty if file |
| `d:getetag` | d | ETag for cache validation |
| `oc:fileid` | oc | Unique numeric file ID (needed for tags) |
| `oc:permissions` | oc | Permission string: G=read, W=write, D=delete, R=share, M=mounted, S=shared |
| `oc:size` | oc | Total size including subdirectories |
| `oc:favorite` | oc | 1=favorited, 0=not |
| `oc:share-types` | oc | Array of active share types |
| `oc:owner-id` | oc | Owner's user ID |
| `nc:has-preview` | nc | true/false - preview thumbnail available |

### references/troubleshooting.md

# Nextcloud Skill - Troubleshooting

## Credentials missing

```
NextcloudError: Credentials missing. Set NC_URL / NC_USER / NC_APP_KEY in
~/.openclaw/secrets/nextcloud_creds or as environment variables.
```
→ Run `python3 scripts/setup.py` or create the file manually (see SKILL.md).

---

## 401 Unauthorized

Cause: wrong username/password, or account locked.

Fixes:
- Confirm the App Password is still active: Nextcloud → Settings → Security → App passwords
- App passwords are invalidated when the account password changes
- Try `curl -u user:pass https://cloud.example.com/ocs/v2.php/cloud/user` to isolate

---

## 403 Forbidden

Cause: the user doesn't have permission on the target path, or the operation is disabled.

Fixes:
- Check that the authenticated user owns or has write access to the path
- If using a shared/group folder, verify permissions in NC admin
- Check `config.json`: `allow_write`, `allow_delete`, `allow_share` may be `false`

---

## 404 Not Found

Cause: path doesn't exist, typo in path, or wrong NC_URL.

Fixes:
- Run `python3 scripts/nextcloud.py ls /` to verify root is reachable
- Check that NC_URL has no trailing slash and points to the NC root, not a sub-path

---

## 405 Method Not Allowed on MKCOL

Cause: directory already exists (normal - the skill treats 405 as success).
If you see it as an error elsewhere: the WebDAV method may be disabled.

---

## 409 Conflict on PUT

Cause: parent directory doesn't exist.

Fix: `write_file` creates parents automatically. If it fails, create the path manually:
```bash
python3 scripts/nextcloud.py mkdir /path/to/parent
```

---

## 507 Insufficient Storage

Cause: quota exceeded.

Fix:
```bash
python3 scripts/nextcloud.py quota
```
Then free space or ask the NC admin to raise your quota.

---

## PROPFIND returns empty or partial results

Cause: Depth header too small, or path points to a file, not a directory.

Fix:
```bash
python3 scripts/nextcloud.py ls /path --depth 2  # increase depth
python3 scripts/nextcloud.py exists /path         # confirm it's a directory
```

---

## Search returns no results

Cause: filename search (DASL `displayname LIKE`) only matches file/folder names.
Content search requires the **Full Text Search** app in Nextcloud.

Fix: ensure the search query matches a substring of the filename, not content.

---

## Share creation fails (OCS 403)

Cause: public sharing may be disabled by the NC admin.

Check: NC Admin → Settings → Sharing → "Allow apps to use the Share API"

---

## PermissionDeniedError: base_path

```
PermissionDeniedError: Path '/other/folder' is outside allowed base_path '/Jarvis'
```
→ Either update `base_path` in `config.json`, or use a path inside the allowed subtree.

---

## SSL / Certificate errors

Cause: self-signed certificate on the NC instance.

Fix (not recommended for production):
```python
import urllib3
urllib3.disable_warnings()
# or pass verify=False to requests - patch nextcloud.py session if needed
```
Better fix: install a valid certificate (Let's Encrypt).

---

## Tags: file_id is empty

Cause: `oc:fileid` is not returned by default in some PROPFIND responses.

Fix: the skill includes `oc:fileid` in all `list_dir` calls. If empty, use `ls --json` and inspect:
```bash
python3 scripts/nextcloud.py ls /path --json | python3 -c "import sys,json; [print(f['name'], f['file_id']) for f in json.load(sys.stdin)]"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "romain-grosos",
  "slug": "nextcloud-files",
  "displayName": "Nextcloud",
  "latest": {
    "version": "1.2.2",
    "publishedAt": 1772059008347,
    "commit": "https://github.com/openclaw/skills/commit/63d1541b05b0f560a208037021a8e60e46f526fd"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771839563238,
      "commit": "https://github.com/openclaw/skills/commit/d8f7421e47858043d31f5333498df5e7986ec231"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771797483679,
      "commit": "https://github.com/openclaw/skills/commit/0f57f33a1becbaa0b7c13fe9c5dacfa2aa4fa16d"
    }
  ]
}
```

### config.example.json

```json
{
  "base_path": "/",
  "allow_write": false,
  "allow_delete": false,
  "readonly_mode": false
}
```

### config.json

```json
{
  "base_path": "/Jarvis",
  "allow_delete": false,
  "allow_share": true,
  "allow_write": true,
  "readonly_mode": false,
  "share_default_permissions": 1,
  "share_default_expire_days": null
}
```

### scripts/_retry.py

```python
"""
_retry.py - Exponential backoff for transient network errors.
Shared retry logic for OpenClaw skills. Stdlib only.

Usage:
    from _retry import with_retry
    data = with_retry(lambda: urllib.request.urlopen(req))
"""

import time
import urllib.error

# HTTP status codes considered transient (worth retrying)
_TRANSIENT_STATUS = {429, 502, 503, 504}

# Default settings
MAX_RETRIES = 3
BASE_DELAY  = 1.0      # seconds
BACKOFF     = 2.0      # multiplier


def with_retry(fn, max_retries: int = MAX_RETRIES, base_delay: float = BASE_DELAY,
               backoff: float = BACKOFF):
    """
    Call fn() up to max_retries+1 times with exponential backoff.
    Retries on:
      - urllib.error.URLError (network-level: DNS, timeout, refused)
      - urllib.error.HTTPError with transient status (429, 502, 503, 504)
      - OSError / ConnectionError (socket-level)
    All other exceptions propagate immediately.
    """
    delay = base_delay
    last_exc = None
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except urllib.error.HTTPError as exc:
            if exc.code not in _TRANSIENT_STATUS:
                raise                           # 4xx client error → don't retry
            last_exc = exc
        except (urllib.error.URLError, OSError, ConnectionError) as exc:
            last_exc = exc
        # Don't sleep after last attempt
        if attempt < max_retries:
            time.sleep(delay)
            delay *= backoff
    raise last_exc
```

### scripts/init.py

```python
#!/usr/bin/env python3
"""
init.py - Validate the Nextcloud skill configuration.
Tests the connection and each configured permission against the real instance.

Write tests (mkdir/write/delete) are only run when both allow_write=true AND
allow_delete=true. This guarantees no test artifacts are ever left on the
Nextcloud instance.

Usage: python3 scripts/init.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nextcloud import NextcloudClient, NextcloudError, PermissionDeniedError


SKILL_DIR   = Path(__file__).resolve().parent.parent
_CONFIG_DIR = Path.home() / ".openclaw" / "config" / "nextcloud"
CONFIG_FILE = _CONFIG_DIR / "config.json"
CREDS_FILE  = Path.home() / ".openclaw" / "secrets" / "nextcloud_creds"

TEST_DIR     = "__skill_test__"
TEST_FILE    = f"{TEST_DIR}/test.txt"
TEST_CONTENT = "nextcloud-skill-init-check"


class Results:
    def __init__(self):
        self.passed  = []
        self.failed  = []
        self.skipped = []

    def ok(self, label: str, detail: str = ""):
        self.passed.append(label)
        suffix = f"  {detail}" if detail else ""
        print(f"  ✓  {label}{suffix}")

    def fail(self, label: str, reason: str = ""):
        self.failed.append(label)
        suffix = f"  → {reason}" if reason else ""
        print(f"  ✗  {label}{suffix}")

    def skip(self, label: str, reason: str = ""):
        self.skipped.append(label)
        print(f"  ~  {label}  (skipped: {reason})")

    def summary(self):
        total   = len(self.passed) + len(self.failed)
        skipped = len(self.skipped)
        print(f"\n  {len(self.passed)}/{total} checks passed", end="")
        if skipped:
            print(f", {skipped} skipped (disabled in config)", end="")
        print()
        if self.failed:
            print("\n  Failed checks:")
            for f in self.failed:
                print(f"    ✗  {f}")


def _prefixed(path: str, base: str) -> str:
    base = base.rstrip("/") or ""
    return f"{base}/{path}"


def main():
    print("┌─────────────────────────────────────────┐")
    print("│   Nextcloud Skill - Init Check          │")
    print("└─────────────────────────────────────────┘")

    # ── Pre-flight ─────────────────────────────────────────────────────────────
    if not CREDS_FILE.exists():
        print(f"\n✗ Credentials not found: {CREDS_FILE}")
        print("  Run setup.py first:  python3 scripts/setup.py")
        sys.exit(1)

    try:
        nc = NextcloudClient()
    except NextcloudError as e:
        print(f"\n✗ {e}")
        sys.exit(1)

    cfg          = nc.cfg
    base         = cfg.get("base_path", "/").rstrip("/") or ""
    ro           = cfg.get("readonly_mode", False)
    allow_write  = cfg.get("allow_write",  False)
    allow_delete = cfg.get("allow_delete", False)

    # Write tests require both allow_write and allow_delete to guarantee cleanup.
    can_write_test = allow_write and allow_delete and not ro

    r         = Results()
    test_dir  = _prefixed(TEST_DIR,  base)
    test_file = _prefixed(TEST_FILE, base)

    # ── 1. Connection ──────────────────────────────────────────────────────────
    print("\n● Connection\n")
    try:
        info  = nc.get_user_info()
        quota = info.get("quota", {})
        used  = quota.get("used",  0)
        total = quota.get("total", 0)
        def _fmt(b):
            for unit in ("B", "KB", "MB", "GB", "TB"):
                if abs(b) < 1024.0: return f"{b:.1f} {unit}"
                b /= 1024.0
            return f"{b:.1f} PB"
        storage = f"{_fmt(used)} / {_fmt(total)}" if total > 0 else _fmt(used)
        r.ok("Connect", f"user={info.get('id', '?')}  storage={storage}")
    except Exception as e:
        r.fail("Connect", str(e))
        print("\n  Cannot proceed without a valid connection. Check credentials.")
        r.summary()
        sys.exit(1)

    # ── 2. Scope / base_path ───────────────────────────────────────────────────
    print("\n● Scope\n")
    try:
        items = nc.list_dir(base or "/")
        r.ok("Read base_path", f"path='{base or '/'}' ({len(items)} items)")
    except Exception as e:
        r.fail("Read base_path", str(e))

    # ── 3. Write + Delete (only when both are enabled) ─────────────────────────
    print("\n● Write / Delete permissions\n")

    if ro:
        r.skip("Write (mkdir)",   "readonly_mode=true")
        r.skip("Write (file)",    "readonly_mode=true")
        r.skip("Read (file)",     "readonly_mode=true")
        r.skip("Delete (file)",   "readonly_mode=true")
        r.skip("Delete (folder)", "readonly_mode=true")

    elif not allow_write:
        r.skip("Write (mkdir)",   "allow_write=false")
        r.skip("Write (file)",    "allow_write=false")
        r.skip("Read (file)",     "allow_write=false")
        r.skip("Delete (file)",   "allow_write=false")
        r.skip("Delete (folder)", "allow_write=false")

    elif not allow_delete:
        # Cannot guarantee cleanup → skip all write tests to avoid orphan artifacts.
        r.skip("Write (mkdir)",   "allow_delete=false (write test skipped - no cleanup possible)")
        r.skip("Write (file)",    "allow_delete=false (write test skipped - no cleanup possible)")
        r.skip("Read (file)",     "allow_delete=false")
        r.skip("Delete (file)",   "allow_delete=false")
        r.skip("Delete (folder)", "allow_delete=false")
        print(f"\n  ℹ  Write tests skipped: allow_delete=false ensures no test artifacts")
        print(f"     are left on the instance. Write access will be confirmed on first use.")

    else:
        # allow_write=true AND allow_delete=true - safe to create and clean up.

        # mkdir
        try:
            nc.mkdir(test_dir)
            r.ok("Write (mkdir)", f"created {test_dir}")
        except Exception as e:
            r.fail("Write (mkdir)", str(e))

        # write file
        try:
            nc.write_file(test_file, TEST_CONTENT)
            r.ok("Write (file)", f"created {test_file}")
        except Exception as e:
            r.fail("Write (file)", str(e))

        # read file back
        if nc.exists(test_file):
            try:
                content = nc.read_file(test_file)
                if content.strip() == TEST_CONTENT:
                    r.ok("Read (file)", "content matches")
                else:
                    r.fail("Read (file)", f"unexpected content: {content[:40]!r}")
            except Exception as e:
                r.fail("Read (file)", str(e))

        # cleanup: delete file then folder
        if nc.exists(test_file):
            try:
                nc.delete(test_file)
                r.ok("Delete (file)", f"removed {test_file}")
            except Exception as e:
                r.fail("Delete (file)", str(e))
                print(f"     ⚠  Manual cleanup: Nextcloud → Files → {base}/{TEST_DIR}/")

        if nc.exists(test_dir):
            try:
                nc.delete(test_dir)
                r.ok("Delete (folder)", f"removed {test_dir}")
            except Exception as e:
                r.fail("Delete (folder)", str(e))
                print(f"     ⚠  Manual cleanup: Nextcloud → Files → {base}/{TEST_DIR}/")

    # ── 4. Server capabilities ─────────────────────────────────────────────────
    print("\n● Server\n")
    try:
        caps   = nc.get_capabilities()
        nc_ver = caps.get("version", {}).get("string", "?")
        r.ok("Capabilities", f"Nextcloud {nc_ver}")
    except Exception as e:
        r.fail("Capabilities", str(e))

    # ── Summary ────────────────────────────────────────────────────────────────
    print("\n┌─────────────────────────────────────────┐")
    print("│   Init check complete                   │")
    print("└─────────────────────────────────────────┘")
    r.summary()

    if r.failed:
        print("\n  Review config.json and nextcloud_creds, then re-run setup.py.\n")
        sys.exit(1)
    else:
        print("\n  Skill is ready to use. ✓\n")


if __name__ == "__main__":
    main()
```

### scripts/nc_setup.py

```python
#!/usr/bin/env python3
"""
nc_setup.py - Initialize a folder structure in Nextcloud.
Part of the Nextcloud skill for OpenClaw.

Usage:
  python3 nc_setup.py --root Jarvis
  python3 nc_setup.py --root Jarvis --folders Articles,LinkedIn,Recherche,Veille
  python3 nc_setup.py --list    (list existing top-level folders)
"""

import argparse
import json
import sys
from pathlib import Path

# Allow running from any working directory
sys.path.insert(0, str(Path(__file__).resolve().parent))
from nextcloud import NextcloudClient, NextcloudError


def main():
    p = argparse.ArgumentParser(
        description="Initialize a Nextcloud folder structure",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 nc_setup.py --root Jarvis
  python3 nc_setup.py --root Jarvis --folders Articles,LinkedIn,Recherche,Veille
  python3 nc_setup.py --list
"""
    )
    p.add_argument("--root",    default="",  help="Root folder to create under / (e.g. Jarvis)")
    p.add_argument("--folders", default="",  help="Comma-separated sub-folders to create inside --root")
    p.add_argument("--list",    action="store_true", help="List top-level folders and exit")
    args = p.parse_args()

    try:
        nc = NextcloudClient()
    except NextcloudError as e:
        print(f"✗ {e}", file=sys.stderr)
        sys.exit(1)

    # ── List mode ──────────────────────────────────────────────────────────────
    if args.list:
        items = nc.list_dir("/")
        dirs  = [i for i in items if i["is_dir"]]
        if not dirs:
            print("(no folders at root)")
        for d in dirs:
            print(f"📁  {d['name']}")
        return

    # ── Setup mode ─────────────────────────────────────────────────────────────
    root    = args.root.strip("/") if args.root else None
    folders = [f.strip() for f in args.folders.split(",") if f.strip()] if args.folders else []

    if not root and not folders:
        p.print_help()
        sys.exit(0)

    print(f"🔌 Connected: {nc.base_url} (user: {nc.user})")

    paths_to_create = []
    if root:
        paths_to_create.append(root)
        for sub in folders:
            paths_to_create.append(f"{root}/{sub}")
    else:
        paths_to_create.extend(folders)

    print(f"\n📁 Creating {len(paths_to_create)} folder(s)...")
    for path in paths_to_create:
        try:
            nc.mkdir(path)
            print(f"   ✓ /{path}")
        except Exception as e:
            print(f"   ~ /{path}  ({e})")

    print("\n✅ Done.")


if __name__ == "__main__":
    main()
```

### scripts/nextcloud.py

```python
#!/usr/bin/env python3
"""
nextcloud.py - Nextcloud client (WebDAV + OCS) for OpenClaw
Skill: nextcloud | https://clawhub.ai

Zero external dependencies - stdlib only (urllib, xml, json).

Config  : ~/.openclaw/config/nextcloud/config.json
Secrets : ~/.openclaw/secrets/nextcloud_creds  (NC_URL, NC_USER, NC_APP_KEY)
"""

import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _retry import with_retry

# ─── Paths ─────────────────────────────────────────────────────────────────────

SKILL_DIR    = Path(__file__).resolve().parent.parent   # skills/nextcloud/
_CONFIG_DIR  = Path.home() / ".openclaw" / "config" / "nextcloud"
CONFIG_FILE  = _CONFIG_DIR / "config.json"
CREDS_FILE   = Path.home() / ".openclaw" / "secrets" / "nextcloud_creds"

_DEFAULT_CONFIG = {
    "base_path": "/",
    "allow_write": False,
    "allow_delete": False,
    "readonly_mode": False,
}

# ─── Config & credentials ──────────────────────────────────────────────────────

def _load_config() -> dict:
    cfg = dict(_DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        try:
            cfg.update(json.loads(CONFIG_FILE.read_text()))
        except Exception:
            pass
    return cfg


def _load_creds() -> dict:
    creds = {}
    if CREDS_FILE.exists():
        for line in CREDS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                creds[k.strip()] = v.strip()
    for k in ("NC_URL", "NC_USER", "NC_APP_KEY"):
        if k in os.environ:
            creds[k] = os.environ[k]
    return creds


# ─── Exceptions ────────────────────────────────────────────────────────────────

class NextcloudError(RuntimeError):
    pass

class NextcloudAPIError(NextcloudError):
    pass

class PermissionDeniedError(NextcloudError):
    pass


# ─── Client ────────────────────────────────────────────────────────────────────

class NextcloudClient:
    """
    Full Nextcloud client: WebDAV file ops + OCS sharing/user/tags.
    All write operations respect config.json restrictions.
    Zero external dependencies - uses urllib (stdlib).
    """

    def __init__(self, url: str = None, user: str = None, password: str = None):
        creds = _load_creds()
        self.cfg = _load_config()
        self.base_url  = (url      or creds.get("NC_URL",  "")).rstrip("/")
        self.user      = (user     or creds.get("NC_USER", ""))
        self.password  = (password or creds.get("NC_APP_KEY", ""))
        if not all([self.base_url, self.user, self.password]):
            raise NextcloudError(
                "Credentials missing. Set NC_URL / NC_USER / NC_APP_KEY in "
                f"{CREDS_FILE} or as environment variables."
            )
        self.dav_root  = f"{self.base_url}/remote.php/dav/files/{quote(self.user)}"
        self.ocs_root  = f"{self.base_url}/ocs/v2.php"
        self.dav_tags  = f"{self.base_url}/remote.php/dav"
        # Pre-compute Basic Auth header
        cred_bytes = f"{self.user}:{self.password}".encode("utf-8")
        self._auth_header = "Basic " + base64.b64encode(cred_bytes).decode("ascii")

    # ── HTTP transport ──────────────────────────────────────────────────────

    def _request(self, method: str, url: str, data: bytes = None,
                 headers: dict = None) -> tuple:
        """
        Generic HTTP request via urllib. Returns (status_code, headers, body_bytes).
        Raises NextcloudError on HTTP errors (except expected status codes).
        """
        hdrs = {
            "Authorization": self._auth_header,
            "OCS-APIRequest": "true",
            "Accept": "application/json",
        }
        if headers:
            hdrs.update(headers)
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        try:
            def _do():
                with urllib.request.urlopen(req) as resp:
                    body = resp.read()
                    return resp.status, dict(resp.headers), body
            return with_retry(_do)
        except urllib.error.HTTPError as exc:
            body = exc.read()
            return exc.code, dict(exc.headers), body

    def _request_ok(self, method: str, url: str, data: bytes = None,
                    headers: dict = None, accept: tuple = (200, 201, 204, 207)) -> tuple:
        """Request that raises on unexpected status codes."""
        status, resp_headers, body = self._request(method, url, data, headers)
        if status not in accept:
            detail = body.decode("utf-8", errors="replace")[:300]
            raise NextcloudAPIError(f"HTTP {status} {method} {url}: {detail}")
        return status, resp_headers, body

    # ── Helpers ────────────────────────────────────────────────────────────

    def _dav(self, path: str) -> str:
        """Absolute WebDAV URL for a user-relative path."""
        if not path.startswith("/"):
            path = "/" + path
        # encode each segment, keep /
        enc = "/".join(quote(seg, safe="") for seg in path.split("/"))
        return self.dav_root + enc

    def _enforce_base(self, path: str) -> str:
        """Ensure path stays inside config base_path."""
        base = self.cfg.get("base_path", "/").rstrip("/")
        if not base or base == "/":
            return path
        p = path if path.startswith("/") else "/" + path
        if not p.startswith(base):
            raise PermissionDeniedError(
                f"Path '{path}' is outside allowed base_path '{base}'"
            )
        return path

    def _check_write(self):
        if self.cfg.get("readonly_mode"):
            raise PermissionDeniedError("readonly_mode is enabled in config.json")
        if not self.cfg.get("allow_write", False):
            raise PermissionDeniedError("allow_write is disabled in config.json")

    def _check_delete(self):
        if self.cfg.get("readonly_mode"):
            raise PermissionDeniedError("readonly_mode is enabled in config.json")
        if not self.cfg.get("allow_delete", False):
            raise PermissionDeniedError("allow_delete is disabled in config.json")

    # ── Directories ────────────────────────────────────────────────────────

    def mkdir(self, path: str) -> bool:
        """Create directory (MKCOL), recursively creates parents."""
        self._check_write()
        self._enforce_base(path)
        parts = Path(path.lstrip("/")).parts
        current = ""
        for part in parts:
            current = current + "/" + part
            status, _, _ = self._request("MKCOL", self._dav(current))
            if status not in (201, 405):   # 405 = already exists
                raise NextcloudError(f"MKCOL {current} failed with HTTP {status}")
        return True

    def rename(self, old_path: str, new_path: str) -> bool:
        """Rename or move a resource (MOVE)."""
        self._check_write()
        self._enforce_base(old_path)
        dst_url = self._dav(new_path)
        self._request_ok(
            "MOVE", self._dav(old_path),
            headers={"Destination": dst_url, "Overwrite": "T"},
            accept=(200, 201, 204),
        )
        return True

    def copy(self, src_path: str, dst_path: str, overwrite: bool = True) -> bool:
        """Copy a resource to a new location (COPY)."""
        self._check_write()
        self._enforce_base(src_path)
        dst_url = self._dav(dst_path)
        self._request_ok(
            "COPY", self._dav(src_path),
            headers={
                "Destination": dst_url,
                "Overwrite": "T" if overwrite else "F",
                "Depth": "infinity",
            },
            accept=(200, 201, 204),
        )
        return True

    # ── Files ──────────────────────────────────────────────────────────────

    def write_file(self, path: str, content, content_type: str = "text/plain; charset=utf-8") -> bool:
        """Create or overwrite a file (PUT). Creates parent dirs if needed."""
        self._check_write()
        self._enforce_base(path)
        parent = str(Path(path).parent)
        if parent and parent not in (".", "/"):
            try:
                self.mkdir(parent)
            except Exception:
                pass
        if isinstance(content, str):
            content = content.encode("utf-8")
        self._request_ok(
            "PUT", self._dav(path), data=content,
            headers={"Content-Type": content_type},
            accept=(200, 201, 204),
        )
        return True

    def read_file(self, path: str) -> str:
        """Read a text file (GET)."""
        _, _, body = self._request_ok("GET", self._dav(path))
        return body.decode("utf-8")

    def read_file_bytes(self, path: str) -> bytes:
        """Read a binary file (GET)."""
        _, _, body = self._request_ok("GET", self._dav(path))
        return body

    def delete(self, path: str) -> bool:
        """Delete a file or directory (DELETE)."""
        self._check_delete()
        self._enforce_base(path)
        self._request_ok("DELETE", self._dav(path), accept=(200, 204))
        return True

    def exists(self, path: str) -> bool:
        """Check if a path exists."""
        status, _, _ = self._request("HEAD", self._dav(path))
        return status == 200

    def set_favorite(self, path: str, state: bool = True) -> bool:
        """Toggle favorite flag via PROPPATCH (oc:favorite)."""
        self._enforce_base(path)
        value = "1" if state else "0"
        body = f'''<?xml version="1.0"?>
<d:propertyupdate xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns">
  <d:set>
    <d:prop><oc:favorite>{value}</oc:favorite></d:prop>
  </d:set>
</d:propertyupdate>'''
        self._request_ok(
            "PROPPATCH", self._dav(path),
            data=body.encode("utf-8"),
            headers={"Content-Type": "application/xml"},
            accept=(200, 207),
        )
        return True

    def append_to_file(self, path: str, content: str) -> bool:
        """Append text to an existing file (read then write)."""
        try:
            existing = self.read_file(path)
        except Exception:
            existing = ""
        return self.write_file(path, existing + content)

    # ── Directory listing ──────────────────────────────────────────────────

    def list_dir(self, path: str = "/", depth: int = 1) -> list:
        """List directory contents (PROPFIND). Returns list of dicts."""
        url = self._dav(path)
        body = '''<?xml version="1.0" encoding="UTF-8"?>
<d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns" xmlns:nc="http://nextcloud.org/ns">
  <d:prop>
    <d:getlastmodified/>
    <d:getcontentlength/>
    <d:getcontenttype/>
    <oc:permissions/>
    <d:resourcetype/>
    <d:getetag/>
    <oc:size/>
    <oc:favorite/>
    <oc:fileid/>
  </d:prop>
</d:propfind>'''
        _, _, resp_body = self._request_ok(
            "PROPFIND", url, data=body.encode("utf-8"),
            headers={"Depth": str(depth), "Content-Type": "application/xml"},
            accept=(200, 207),
        )
        return self._parse_propfind(resp_body.decode("utf-8"), path)

    def _parse_propfind(self, xml_text: str, base_path: str) -> list:
        ns = {
            "d":  "DAV:",
            "oc": "http://owncloud.org/ns",
            "nc": "http://nextcloud.org/ns",
        }
        try:
            root = ET.fromstring(xml_text)
        except ET.ParseError as e:
            raise NextcloudError(f"PROPFIND parse error: {e}")

        dav_prefix = f"/remote.php/dav/files/{quote(self.user)}"
        results = []
        base_enc = "/".join(quote(s, safe="") for s in base_path.split("/"))

        for response in root.findall("d:response", ns):
            href = response.findtext("d:href", "", ns)
            rel  = href.replace(dav_prefix, "").rstrip("/") or "/"
            if rel.rstrip("/") == base_enc.rstrip("/"):
                continue
            props = response.find(".//d:prop", ns)
            if props is None:
                continue
            is_dir = props.find("d:resourcetype/d:collection", ns) is not None
            size   = int(props.findtext("oc:size", "0", ns)
                         or props.findtext("d:getcontentlength", "0", ns) or 0)
            results.append({
                "name":         Path(rel).name,
                "path":         rel,
                "is_dir":       is_dir,
                "size":         size,
                "last_modified": props.findtext("d:getlastmodified", "", ns),
                "etag":         props.findtext("d:getetag", "", ns).strip('"'),
                "content_type": props.findtext("d:getcontenttype", "", ns),
                "permissions":  props.findtext("oc:permissions", "", ns),
                "file_id":      props.findtext("oc:fileid", "", ns),
                "favorite":     props.findtext("oc:favorite", "0", ns) == "1",
            })
        return results

    # ── Search ─────────────────────────────────────────────────────────────

    def search(self, query: str, path: str = "/", limit: int = 30) -> list:
        """
        Full-text search via WebDAV SEARCH (DASL basic-search).
        Returns same dict format as list_dir.
        """
        scope_url = self._dav(path)
        body = f'''<?xml version="1.0" encoding="UTF-8"?>
<d:searchrequest xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns">
  <d:basicsearch>
    <d:select>
      <d:prop>
        <d:getlastmodified/>
        <d:getcontentlength/>
        <d:getcontenttype/>
        <d:resourcetype/>
        <d:getetag/>
        <oc:fileid/>
        <oc:permissions/>
        <oc:size/>
      </d:prop>
    </d:select>
    <d:from>
      <d:scope>
        <d:href>{scope_url}</d:href>
        <d:depth>infinity</d:depth>
      </d:scope>
    </d:from>
    <d:where>
      <d:like>
        <d:prop><d:displayname/></d:prop>
        <d:literal>%{query}%</d:literal>
      </d:like>
    </d:where>
    <d:limit><d:nresults>{limit}</d:nresults></d:limit>
  </d:basicsearch>
</d:searchrequest>'''
        _, _, resp_body = self._request_ok(
            "SEARCH", f"{self.base_url}/remote.php/dav",
            data=body.encode("utf-8"),
            headers={"Content-Type": "application/xml"},
            accept=(200, 207),
        )
        return self._parse_propfind(resp_body.decode("utf-8"), path)

    # ── OCS: User & capabilities ───────────────────────────────────────────

    def get_user_info(self) -> dict:
        """Return current user's profile (OCS)."""
        _, _, body = self._request_ok("GET", f"{self.ocs_root}/cloud/user")
        return json.loads(body.decode("utf-8")).get("ocs", {}).get("data", {})

    def get_quota(self) -> dict:
        """Return storage quota info."""
        info = self.get_user_info()
        return info.get("quota", {})

    def get_capabilities(self) -> dict:
        """Return server capabilities."""
        _, _, body = self._request_ok("GET", f"{self.ocs_root}/cloud/capabilities")
        return json.loads(body.decode("utf-8")).get("ocs", {}).get("data", {})

    # ── OCS: Tags (systemtags) ─────────────────────────────────────────────

    def get_tags(self) -> list:
        """List all system tags."""
        body = '''<?xml version="1.0" encoding="UTF-8"?>
<d:propfind xmlns:d="DAV:" xmlns:oc="http://owncloud.org/ns">
  <d:prop>
    <oc:id/>
    <oc:display-name/>
    <oc:user-visible/>
    <oc:user-assignable/>
  </d:prop>
</d:propfind>'''
        _, _, resp_body = self._request_ok(
            "PROPFIND", f"{self.dav_tags}/systemtags/",
            data=body.encode("utf-8"),
            headers={"Depth": "1", "Content-Type": "application/xml"},
            accept=(200, 207),
        )
        ns = {"d": "DAV:", "oc": "http://owncloud.org/ns"}
        root = ET.fromstring(resp_body.decode("utf-8"))
        tags = []
        for resp in root.findall("d:response", ns):
            props = resp.find(".//d:prop", ns)
            if props is None:
                continue
            tag_id = props.findtext("oc:id", "", ns)
            if not tag_id:
                continue
            tags.append({
                "id": tag_id,
                "name": props.findtext("oc:display-name", "", ns),
                "user_visible": props.findtext("oc:user-visible", "true", ns) == "true",
                "user_assignable": props.findtext("oc:user-assignable", "true", ns) == "true",
            })
        return tags

    def create_tag(self, name: str, user_visible: bool = True, user_assignable: bool = True) -> dict:
        """Create a new system tag."""
        self._check_write()
        payload = json.dumps({
            "name": name,
            "userVisible": user_visible,
            "userAssignable": user_assignable,
        }).encode("utf-8")
        _, resp_headers, _ = self._request_ok(
            "POST", f"{self.dav_tags}/systemtags/",
            data=payload,
            headers={"Content-Type": "application/json"},
            accept=(201,),
        )
        # Tag ID is in the Location header
        location = resp_headers.get("Content-Location", resp_headers.get("Location", ""))
        tag_id = location.rstrip("/").split("/")[-1] if location else None
        return {"id": tag_id, "name": name}

    def assign_tag(self, file_id: str, tag_id: str) -> bool:
        """Assign an existing system tag to a file (by file_id from list_dir)."""
        self._check_write()
        status, _, _ = self._request(
            "PUT", f"{self.dav_tags}/systemtags-relations/files/{file_id}/{tag_id}"
        )
        if status not in (201, 409):   # 409 = already assigned
            raise NextcloudError(f"assign_tag failed with HTTP {status}")
        return True

    def remove_tag(self, file_id: str, tag_id: str) -> bool:
        """Remove a tag assignment from a file."""
        self._check_delete()
        self._request_ok(
            "DELETE", f"{self.dav_tags}/systemtags-relations/files/{file_id}/{tag_id}",
            accept=(200, 204),
        )
        return True

    # ── JSON helpers ───────────────────────────────────────────────────────

    def read_json(self, path: str):
        return json.loads(self.read_file(path))

    def write_json(self, path: str, data, indent: int = 2) -> bool:
        return self.write_file(
            path,
            json.dumps(data, ensure_ascii=False, indent=indent),
            "application/json",
        )


# ─── CLI ───────────────────────────────────────────────────────────────────────

def _cli():
    import argparse

    p = argparse.ArgumentParser(
        description="Nextcloud CLI - WebDAV + OCS",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Credentials: ~/.openclaw/secrets/nextcloud_creds (NC_URL / NC_USER / NC_APP_KEY)"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    def _add(name, help_):
        return sub.add_parser(name, help=help_)

    sp = _add("mkdir",  "Create a directory (recursive)");  sp.add_argument("path")
    sp = _add("rename", "Rename / move");                    sp.add_argument("old"); sp.add_argument("new")
    sp = _add("copy",   "Copy to new location");             sp.add_argument("src"); sp.add_argument("dst")
    sp = _add("delete", "Delete file or directory");         sp.add_argument("path")
    sp = _add("exists", "Check if path exists (exit 0/1)");  sp.add_argument("path")

    sp = _add("write",  "Write a file (stdin or --content or --file)")
    sp.add_argument("path")
    sp.add_argument("--content", "-c", default=None)
    sp.add_argument("--file",    "-f", default=None)
    sp.add_argument("--append",  "-a", action="store_true",
                    help="Append to existing file instead of overwriting")

    sp = _add("read",   "Print a file");                     sp.add_argument("path")

    sp = _add("ls",     "List a directory")
    sp.add_argument("path", nargs="?", default="/")
    sp.add_argument("--depth",  type=int, default=1)
    sp.add_argument("--human",  action="store_true", help="Human-readable output (default: JSON)")

    sp = _add("search", "Search by filename")
    sp.add_argument("query")
    sp.add_argument("--path",  default="/")
    sp.add_argument("--limit", type=int, default=30)

    sp = _add("favorite",   "Set/unset favorite");  sp.add_argument("path"); sp.add_argument("--off", action="store_true")

    sp = _add("tags",         "List all system tags")
    sp = _add("tag-create",   "Create a system tag"); sp.add_argument("name")
    sp = _add("tag-assign",   "Assign tag to file");  sp.add_argument("file_id"); sp.add_argument("tag_id")
    sp = _add("tag-remove",   "Remove tag from file"); sp.add_argument("file_id"); sp.add_argument("tag_id")

    sp = _add("user",   "Show current user info")
    sp = _add("quota",  "Show storage quota")
    sp = _add("caps",   "Show server capabilities")
    sp = _add("config", "Show active config (config.json + creds source)")

    args = p.parse_args()
    nc   = NextcloudClient()

    def jout(obj):
        print(json.dumps(obj, ensure_ascii=False, indent=2))

    if args.cmd == "mkdir":
        nc.mkdir(args.path); jout({"ok": True, "action": "mkdir", "path": args.path})

    elif args.cmd == "rename":
        nc.rename(args.old, args.new); jout({"ok": True, "action": "rename", "old": args.old, "new": args.new})

    elif args.cmd == "copy":
        nc.copy(args.src, args.dst); jout({"ok": True, "action": "copy", "src": args.src, "dst": args.dst})

    elif args.cmd == "delete":
        nc.delete(args.path); jout({"ok": True, "action": "delete", "path": args.path})

    elif args.cmd == "exists":
        ok = nc.exists(args.path)
        jout({"exists": ok, "path": args.path})
        sys.exit(0 if ok else 1)

    elif args.cmd == "write":
        if args.file:
            content = Path(args.file).read_text()
        elif args.content is not None:
            content = args.content
        else:
            content = sys.stdin.read()
        if args.append:
            nc.append_to_file(args.path, content)
            jout({"ok": True, "action": "append", "path": args.path, "bytes": len(content.encode())})
        else:
            nc.write_file(args.path, content)
            jout({"ok": True, "action": "write", "path": args.path, "bytes": len(content.encode())})

    elif args.cmd == "read":
        print(nc.read_file(args.path))

    elif args.cmd == "ls":
        items = nc.list_dir(args.path, depth=args.depth)
        if args.human:
            for item in items:
                icon = "📁" if item["is_dir"] else "📄"
                fav  = "★ " if item["favorite"] else "  "
                size = f"{item['size']:>12,d}" if not item["is_dir"] else "            "
                print(f"{icon} {fav}{size}  {item['name']}")
        else:
            jout(items)

    elif args.cmd == "search":
        jout(nc.search(args.query, path=args.path, limit=args.limit))

    elif args.cmd == "favorite":
        nc.set_favorite(args.path, state=not args.off)
        jout({"ok": True, "action": "favorite", "path": args.path, "state": not args.off})

    elif args.cmd == "tags":
        jout(nc.get_tags())

    elif args.cmd == "tag-create":
        jout(nc.create_tag(args.name))

    elif args.cmd == "tag-assign":
        nc.assign_tag(args.file_id, args.tag_id)
        jout({"ok": True, "action": "tag-assign", "file_id": args.file_id, "tag_id": args.tag_id})

    elif args.cmd == "tag-remove":
        nc.remove_tag(args.file_id, args.tag_id)
        jout({"ok": True, "action": "tag-remove", "file_id": args.file_id, "tag_id": args.tag_id})

    elif args.cmd == "user":
        jout(nc.get_user_info())

    elif args.cmd == "quota":
        jout(nc.get_quota())

    elif args.cmd == "caps":
        jout(nc.get_capabilities())

    elif args.cmd == "config":
        jout({
            "config_file": str(CONFIG_FILE),
            "config_file_exists": CONFIG_FILE.exists(),
            "creds_file": str(CREDS_FILE),
            "creds_file_exists": CREDS_FILE.exists(),
            "active_config": nc.cfg,
            "base_url": nc.base_url,
            "user": nc.user,
        })


if __name__ == "__main__":
    _cli()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
setup.py - Interactive setup for the Nextcloud skill.
Run this after installing the skill to configure credentials and behavior.

Usage: python3 scripts/setup.py
"""

import json
import sys
from pathlib import Path

import base64
import urllib.request
import urllib.error

SKILL_DIR   = Path(__file__).resolve().parent.parent
_CONFIG_DIR = Path.home() / ".openclaw" / "config" / "nextcloud"
CONFIG_FILE = _CONFIG_DIR / "config.json"
CREDS_FILE  = Path.home() / ".openclaw" / "secrets" / "nextcloud_creds"

_DEFAULT_CONFIG = {
    "base_path": "/",
    "allow_write": False,
    "allow_delete": False,
    "readonly_mode": False,
}


def _ask(prompt: str, default: str = "", secret: bool = False) -> str:
    display = f"[{'***' if secret else default}] " if default else ""
    try:
        if secret:
            import getpass
            val = getpass.getpass(f"  {prompt} {display}: ")
        else:
            val = input(f"  {prompt} {display}: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(0)
    return val if val else default


def _ask_bool(prompt: str, default: bool, hint: str = "") -> bool:
    default_str = "Y/n" if default else "y/N"
    hint_str    = f"  ({hint})" if hint else ""
    try:
        val = input(f"  {prompt}{hint_str} [{default_str}]: ").strip().lower()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(0)
    return (val.startswith("y") if val else default)


def _load_existing_creds() -> dict:
    creds = {}
    if CREDS_FILE.exists():
        for line in CREDS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                creds[k.strip()] = v.strip()
    return creds


def _load_existing_config() -> dict:
    cfg = dict(_DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        try:
            cfg.update(json.loads(CONFIG_FILE.read_text()))
        except Exception:
            pass
    return cfg


def _write_creds(nc_url: str, nc_user: str, nc_pass: str):
    CREDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    CREDS_FILE.write_text(f"NC_URL={nc_url}\nNC_USER={nc_user}\nNC_APP_KEY={nc_pass}\n")
    CREDS_FILE.chmod(0o600)


def _write_config(cfg: dict):
    _CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def _test_connection(nc_url: str, nc_user: str, nc_pass: str) -> bool:
    try:
        url = f"{nc_url.rstrip('/')}/ocs/v2.php/cloud/user"
        cred = base64.b64encode(f"{nc_user}:{nc_pass}".encode()).decode()
        req = urllib.request.Request(url, headers={
            "Authorization": f"Basic {cred}",
            "OCS-APIRequest": "true",
            "Accept": "application/json",
        })
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except urllib.error.HTTPError as exc:
        print(f"    HTTP {exc.code}")
        return False
    except Exception as e:
        print(f"    Connection error: {e}")
        return False


def main():
    print("┌─────────────────────────────────────────┐")
    print("│   Nextcloud Skill - Setup               │")
    print("└─────────────────────────────────────────┘")

    # ── Step 1: Credentials ────────────────────────────────────────────────────
    print("\n● Step 1/3 - Credentials\n")

    existing = _load_existing_creds()
    nc_url = nc_user = nc_pass = ""

    if existing:
        print(f"  Existing credentials found in {CREDS_FILE}")
        if not _ask_bool("Update credentials?", default=False):
            nc_url  = existing.get("NC_URL",  "")
            nc_user = existing.get("NC_USER", "")
            nc_pass = existing.get("NC_APP_KEY", "")
            print("  → Keeping existing credentials.")
        else:
            existing = {}

    if not existing:
        print(f"  Credentials will be saved to {CREDS_FILE} (chmod 600)\n")
        print("  To create an App Password in Nextcloud:")
        print("  → Settings → Security → App passwords → Enter a name → Create\n")
        nc_url  = _ask("Nextcloud URL", default="https://cloud.example.com").rstrip("/")
        nc_user = _ask("Username")
        nc_pass = _ask("App Password", secret=True)

        print("\n  Testing connection...", end=" ", flush=True)
        if _test_connection(nc_url, nc_user, nc_pass):
            print("✓ OK")
        else:
            print("✗ Failed")
            if not _ask_bool("  Save credentials anyway?", default=False):
                print("  Aborted - no files written.")
                sys.exit(1)

        _write_creds(nc_url, nc_user, nc_pass)
        print(f"  ✓ Saved to {CREDS_FILE}")

    # ── Step 2: Scope ──────────────────────────────────────────────────────────
    print("\n● Step 2/3 - Scope\n")
    print("  Limit the agent to a specific subtree of your Nextcloud.")
    print("  Example: /Jarvis  →  agent can only act inside /Jarvis/\n")

    cfg = _load_existing_config()
    cfg["base_path"] = _ask(
        "Restrict agent to folder (leave empty = full access /)",
        default=cfg.get("base_path", "/"),
    ) or "/"

    # ── Step 3: Permissions ────────────────────────────────────────────────────
    print("\n● Step 3/3 - Permissions\n")
    print("  Configure what operations the agent is allowed to perform.\n")

    print("  ── File & folder operations ──")
    cfg["allow_write"] = _ask_bool(
        "Allow creating and modifying files/folders?",
        default=cfg.get("allow_write", False),
        hint="mkdir, write, rename, copy",
    )
    cfg["allow_delete"] = _ask_bool(
        "Allow deleting files and folders?",
        default=cfg.get("allow_delete", False),
        hint="recommended: false unless you trust the agent fully",
    )

    print("\n  ── Safety ──")
    cfg["readonly_mode"] = _ask_bool(
        "Enable readonly mode? (overrides all above - no writes at all)",
        default=cfg.get("readonly_mode", False),
    )

    _write_config(cfg)
    print(f"\n  ✓ Config saved to {CONFIG_FILE}")

    # ── Summary ────────────────────────────────────────────────────────────────
    print("\n┌─────────────────────────────────────────┐")
    print("│   Setup complete ✓                      │")
    print("└─────────────────────────────────────────┘")
    print(f"\n  Instance  : {nc_url}")
    print(f"  User      : {nc_user}")
    print(f"  Scope     : {cfg['base_path']}")
    print(f"  Write     : {'✓' if cfg['allow_write']   and not cfg['readonly_mode'] else '✗'}")
    print(f"  Delete    : {'✓' if cfg['allow_delete']  and not cfg['readonly_mode'] else '✗'}")
    print(f"  Readonly  : {'⚠ ON - all writes blocked' if cfg['readonly_mode'] else '✗ off'}")
    print()
    print("  Run init.py to validate that all permissions work:")
    print("    python3 scripts/init.py")
    print()


def cleanup():
    """Remove all persistent files written by this skill (credentials + config)."""
    print("Removing Nextcloud skill persistent files...")
    removed = []
    for path in [CREDS_FILE, CONFIG_FILE]:
        if path.exists():
            path.unlink()
            removed.append(str(path))
    try:
        _CONFIG_DIR.rmdir()
    except OSError:
        pass
    if removed:
        for p in removed:
            print(f"  Removed: {p}")
        print("Done. Re-run setup.py to reconfigure.")
    else:
        print("  Nothing to remove.")


if __name__ == "__main__":
    if "--cleanup" in sys.argv:
        cleanup()
    else:
        main()
```

