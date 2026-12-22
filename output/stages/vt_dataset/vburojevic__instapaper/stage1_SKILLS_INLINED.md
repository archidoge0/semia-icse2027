---
name: instapaper
description: "Use when operating the instapaper-cli (ip) tool or troubleshooting it: authenticating, listing/exporting/importing bookmarks, bulk mutations, folders/highlights/text, choosing output formats (ndjson/json/plain), cursor-based sync, and interpreting stderr-json/exit codes for automation."
---

# Instapaper CLI

## Overview

Use this skill to handle Instapaper operations via the `ip` CLI (which must be installed and available in `PATH`), especially when you need reliable automation, structured output, or troubleshooting guidance.

## Install the CLI

- Go install: `go install github.com/vburojevic/instapaper-cli/cmd/ip@latest`
- Homebrew: `brew tap vburojevic/tap && brew install instapaper-cli`
- From source: `go build ./cmd/ip` (run as `./ip`)

## Workflow (fast path)

1. Verify setup
   - Ensure `INSTAPAPER_CONSUMER_KEY` and `INSTAPAPER_CONSUMER_SECRET` are set or passed during login.
   - Prefer `--password-stdin` for auth; never store the password.
   - Run `ip doctor --json` (or `ip auth status`) before long jobs.

2. Pick output format for automation
   - Default is `--ndjson` (streaming, one object per line).
   - Use `--json` for single objects or compact arrays.
   - Use `--plain` for stable, line-oriented text.
   - Add `--stderr-json` for structured errors and `--progress-json` for long runs.

3. Read data deterministically
   - Use `list` or `export` with `--cursor`/`--cursor-dir` or `--since/--until` bounds.
   - Use `--updated-since` for incremental sync.
   - Use `--select` for client-side filtering when the API does not support it.

4. Mutate safely
   - Use `--dry-run` or `--idempotent` when possible.
   - For bulk actions, use `--ids` or `--stdin` and consider `--batch`.
   - Deletions require explicit confirmation flags.

5. Handle extras
   - Text view: `ip text` for article HTML.
   - Highlights: `ip highlights list/add/delete`.
   - Folders: `ip folders list/add/delete/order`.

6. Troubleshoot
   - Use `--debug` for request timing and status.
   - Use `--stderr-json` and map `exit_code` to action.

## Command reference

Read these when you need exact flags, formats, or examples:

- `references/commands.md`: command-by-command examples for auth, list/export/import, mutations, folders, highlights, and text.
- `references/output-and-sync.md`: output formats, progress streams, cursor/bounds syntax, and filtering.
- `references/errors.md`: exit codes and structured stderr error codes.

## Guardrails

- Avoid `--format table` for parsing; it is for humans only.
- Use `--output` or `--output-dir` for large exports to avoid stdout pressure.
- Prefer `--password-stdin` on Windows to avoid echoing passwords.

## [Additional Markdown]

### references/commands.md

# Commands (examples)

## Install/build

- Build from repo: `go build ./cmd/ip`
- Run local binary: `./ip ...`
- If installed: `ip ...`

## Auth and config

- Login (stdin password):
  - `printf '%s' "pass" | ip auth login --username "you@example.com" --password-stdin`
  - Add `--no-input` to disable prompts.
- Check auth:
  - `ip auth status` or `ip --json auth status`
- Config:
  - `ip config path`
  - `ip config show`
  - `ip config get defaults.list_limit`
  - `ip config set defaults.list_limit 100`
  - `ip config unset defaults.resolve_final_url`

## List

- Basic:
  - `ip list --folder unread --limit 25`
  - `ip list --folder archive --json`
  - `ip list --ndjson`
- Select fields:
  - `ip list --fields "bookmark_id,title,url" --ndjson`
- Incremental:
  - `ip list --cursor ~/.config/ip/cursor.json`
  - `ip list --cursor-dir ~/.config/ip/cursors`
  - `ip list --since bookmark_id:12345`
  - `ip list --until time:2025-01-01T00:00:00Z`
  - `ip list --updated-since 2025-01-01T00:00:00Z`
- Filter client-side:
  - `ip list --select "starred=1,tag~news"`

## Add

- Add URL:
  - `ip add https://example.com/article --title "Example" --tags "go,readlater" --folder unread`
- Add from stdin:
  - `cat urls.txt | ip add -`

## Export/import

- Export (default ndjson):
  - `ip export --cursor ~/.config/ip/cursor.json`
  - `ip export --cursor-dir ~/.config/ip/cursors`
  - `ip export --fields "bookmark_id,title,url" --ndjson`
  - `ip export --output-dir ./exports --cursor-dir ~/.config/ip/cursors`
- Import:
  - `ip import --input urls.txt --input-format plain`
  - `ip import --input bookmarks.ndjson --input-format ndjson --progress-json`

## Mutations

- Archive/star/move:
  - `ip archive 123456`
  - `ip unarchive 123456`
  - `ip star 123456`
  - `ip unstar 123456`
  - `ip move --folder "Work" 123456`
- Delete (requires confirmation):
  - `ip delete 123456 --yes-really-delete`
  - `ip delete 123456 --confirm 123456`
- Bulk:
  - `ip archive --ids 1,2,3`
  - `printf "10\n11\n12\n" | ip unarchive --stdin`
  - `ip archive --ids 1,2,3 --batch 2`
- Safe modes:
  - `ip --dry-run archive 123456`
  - `ip --idempotent highlights add 123456 --text "Some quote"`

## Text view

- `ip text 123456 --out article.html`
- `ip text 123456 --out article.html --open`
- `printf "1\n2\n3\n" | ip text --stdin --out ./articles`

## Progress

- `ip progress 123456 --progress 0.5 --timestamp 1700000000`

## Folders

- `ip folders list`
- `ip folders add "New Folder"`
- `ip folders delete "New Folder" --yes`
- Reorder:
  - `ip folders order "100:1,200:2,300:3"`

## Highlights

- `ip highlights list 123456`
- `ip highlights add 123456 --text "Some quote" --position 0`
- `ip highlights delete 98765`

## Health/verify/doctor

- `ip health`
- `ip verify`
- `ip doctor --json`

## Schemas

- `ip schema bookmarks`
- `ip schema auth`


### references/errors.md

# Errors and exit codes

## Exit codes

- `0` success
- `1` generic failure
- `2` invalid usage
- `10` rate limited
- `11` premium required
- `12` application suspended
- `13` invalid request
- `14` server error

## Structured error codes (stderr JSON)

When using `--stderr-json`, errors include a stable `code` and `exit_code`:

- `rate_limited`, `premium_required`, `app_suspended`
- `invalid_request`, `server_error`, `api_error`
- `auth_error`, `config_error`
- `timeout`, `network_error`
- `invalid_usage`, `unknown`


### references/output-and-sync.md

# Output, progress, and sync

## Output formats

- `--ndjson` (default): one JSON object per line, best for streaming.
- `--json`: single JSON object or array, best for short outputs.
- `--plain`: stable, tab-delimited text for simple pipes.
- `--format table`: human-readable only; avoid for parsing.

Use `--output <file>` to write results. Use `-` for stdout.
Use `--output-dir <dir>` (export only) to write per-page NDJSON files.

## Structured stderr and progress

- `--stderr-json`: structured errors with `code` and `exit_code`.
- `--progress-json`: emit progress events on stderr for long operations (e.g., import/export).
- `--verbose`: summary counts on stderr while keeping stdout clean.

## Cursors and bounds

- `--cursor <file>`: store/read paging cursor in a file.
- `--cursor-dir <dir>`: per-folder/tag cursor files.

Bounds formats for `--since`/`--until`:

- `bookmark_id:<id>` (default when no prefix)
- `time:<rfc3339|unix>`
- `progress_timestamp:<rfc3339|unix>`

Use `--updated-since <rfc3339>` for incremental updates.

## Client-side filtering

`--select` format: comma-separated filters, `<field><op><value>`

- Operators: `=`, `!=`, `~` (contains, case-insensitive)
- Fields: `bookmark_id`, `time`, `progress`, `progress_timestamp`, `starred`, `title`, `url`, `description`, `tags`

Example:

- `--select "starred=1,tag~news"`



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vburojevic",
  "slug": "instapaper",
  "displayName": "Instapaper",
  "latest": {
    "version": "0.2.9",
    "publishedAt": 1768935038098,
    "commit": "https://github.com/clawdbot/skills/commit/7c6847aa54e62509281e385dc830792ffbd796a4"
  },
  "history": [
    {
      "version": "0.2.7",
      "publishedAt": 1768932062082,
      "commit": "https://github.com/clawdbot/skills/commit/8a353cf0249e1437d85181db60f4471f31a7571f"
    }
  ]
}
```

