---
name: mobb-vulnerabilities-fixer
description: Scan, fix, and remediate security vulnerabilities in a local code repository using Mobb MCP/CLI. Use when the user asks to scan for vulnerabilities, run a security check, auto-fix issues, remediate findings, or apply Mobb fixes (e.g., \"scan this repo\", \"fix security issues\", \"remediate vulnerabilities\", \"run Mobb on my changes\").
---

# Mobb Vulnerabilities Fixer

## Overview
Use Mobb MCP scan-and-fix behavior to identify security issues in a local repo and apply the generated patches. Follow the MCP workflow exactly, including file selection, pagination, and rescan rules.

## Workflows

### Scan and Fix (default)

1. Confirm target repository path.
Use an absolute path to the repository root. Reject paths with traversal patterns. If the user gives `.` and a workspace root is known, use it.

2. Ensure Mobb authentication is available.
Prefer `API_KEY` in the environment. If missing or invalid, inform the user a browser window will open for Mobb login and authorization, then proceed once authenticated. If the user has no account, instruct them to create one and generate an API key. See `references/mobb-auth.md`.

3. Require MCP to be already running.
Do not install or launch MCP yourself. Ask the user to start the Mobb MCP server on their machine using their approved process and confirm it is running before you proceed.

4. Execute MCP scan-and-fix.
Invoke the MCP tool `scan_and_fix_vulnerabilities` with the repository path. Use optional parameters only when the user explicitly asks.

Required parameter:
- `path`: absolute path to the repository root

Optional parameters:
- `offset`: pagination offset for additional fixes
- `limit`: maximum number of fixes to return (default is 3)
- `maxFiles`: scan up to N recently changed files (default is 10); setting this triggers a fresh scan
- `rescan`: force a full rescan; only when user explicitly asks
- `scanRecentlyChangedFiles`: when true and no git changes are found, scan recently changed files from history

5. Apply returned fixes only with explicit user consent.
If the tool returns patches, summarize what will change and ask the user to confirm before applying. Apply patches exactly as provided, modify nothing else, and explain after applying. If a patch cannot be applied, report the exact conflict and continue with others the user approved.

6. Never auto-rescan or auto-page.
Do not rescan or fetch additional pages of fixes unless the user explicitly asks. If more fixes are available, inform the user how to request the next page.

### Fetch Available Fixes (summary only)

Use when the user wants a summary of available fixes without uploading/scanning or applying patches.

Call `fetch_available_fixes` with:
- `path`: absolute path to the repo root
- `offset` and `limit`: optional pagination
- `fileFilter`: optional list of relative paths to filter fixes
- `fetchFixesFromAnyFile`: optional boolean to fetch fixes for all files

`fileFilter` and `fetchFixesFromAnyFile` are mutually exclusive. If neither is provided, the tool filters to files with git status changes.

### Check for New Available Fixes (monitoring)

Call `check_for_new_available_fixes` once at the end of a session after edits/tests, or when the user explicitly asks to check for fresh fixes.

Behavior notes:
- Requires a local git repo with an `origin` remote.
- If auto-fix is enabled, fixes may be applied automatically; tell the user to review and commit changes.
- It may return "initial scan in progress" or "no fresh fixes" depending on timing.

## File Selection Rules (scan_and_fix_vulnerabilities)

- If the path is a valid git repo, scan only changed/staged files by default.
- If no changes are found and `scanRecentlyChangedFiles` is true (or `maxFiles` is set), scan recently changed files from git history.
- If not a git repo, scan recently changed files in the directory.
- Exclude files larger than 5 MB.

## No-Changes Case
If no changed files are detected, explain the situation and offer a follow-up scan using `scanRecentlyChangedFiles` and/or `maxFiles`, but do not run it unless explicitly requested.

## Resources
- `references/mcp-scan-fix.md`: MCP scan-and-fix, fetch, and monitoring tool details
- `references/mobb-auth.md`: authentication and login flow details

## [Additional Markdown]

### references/mcp-scan-fix.md

# MCP Tools for Mobb Fixes

## scan_and_fix_vulnerabilities

### Parameters

Required:
- `path` (string): absolute path to the repo root

Optional:
- `offset` (number): pagination offset
- `limit` (number): max number of fixes to return (default 3)
- `maxFiles` (number): scan up to N recently changed files (default 10)
- `rescan` (boolean): force a full rescan
- `scanRecentlyChangedFiles` (boolean): when true and git has no changes, scan recently changed files from git history

### File Selection Rules

- If `path` is a valid git repo, scan changed/staged files.
- If no changes are found and `scanRecentlyChangedFiles` is true (or `maxFiles` is set), scan recently changed files from git history.
- If not a git repo, scan recently changed files in the directory.
- Exclude files larger than 5 MB.

### Rescan and Caching

- The service caches a fix report ID for ~2 hours.
- If a valid cached report exists and `rescan` is false, fetch fixes without rescanning.
- `rescan: true` forces a new scan and upload.
- Supplying `maxFiles` also forces a new scan.

### Pagination

- Use `offset` and `limit` to request additional fixes.
- Do not auto-page; only fetch more when the user explicitly asks.

### Example MCP Call

```json
{
  "path": "/absolute/path/to/repo",
  "limit": 3,
  "maxFiles": 10,
  "rescan": false
}
```

## fetch_available_fixes

Use to fetch a fixes summary without scanning or applying patches.

### Parameters

Required:
- `path` (string): absolute path to the repo root

Optional:
- `offset` (number): pagination offset
- `limit` (number): max number of fixes to return
- `fileFilter` (string[]): relative file paths to filter fixes
- `fetchFixesFromAnyFile` (boolean): fetch fixes for all files

### File Filtering Rules

- `fileFilter` and `fetchFixesFromAnyFile` are mutually exclusive.
- If `fileFilter` is provided, only fixes affecting those files are returned.
- If `fetchFixesFromAnyFile` is true, no file filtering is applied.
- If neither is provided, the tool filters to files with git status changes.

### Example MCP Call

```json
{
  "path": "/absolute/path/to/repo",
  "limit": 10
}
```

## check_for_new_available_fixes

Use to check for fresh fixes or applied fixes at the end of a session.

### Parameters

Required:
- `path` (string): absolute path to the repo root

### Behavior

- Requires a local git repo with an `origin` remote.
- Triggers background scans, an initial scan, and a one-time full scan per repo path.
- If auto-fix is enabled, fixes may be applied automatically and returned as an applied-fixes summary.
- If auto-fix is disabled, fresh fixes are returned for manual review and application.
- May return \"initial scan in progress\" or \"no fresh fixes\" depending on timing.

### Example MCP Call

```json
{
  "path": "/absolute/path/to/repo"
}
```

### references/mobb-auth.md

# Mobb Authentication and Login Flow

## API Key Basics

- A Mobb account is required to authenticate and generate API keys.
- Create an API key in the Mobb web app: Settings → Access Tokens → Add API Key. Copy it immediately; it is shown only once.
- The user should configure authentication on their machine (for example, by setting `API_KEY` before launching MCP). Do not read or request environment variables directly.
- If authentication is missing or invalid, MCP triggers a browser-based login flow to authorize access.
- Optional: set `API_URL` and `WEB_APP_URL` for non-default tenant endpoints.

## Browser Login Flow (MCP)

1. MCP creates a one-time CLI login and a local RSA key pair.
2. MCP opens the default browser to the Mobb web app login URL.
3. User signs in (or creates an account) and authorizes the CLI.
4. MCP polls for an encrypted API token, decrypts it locally, and stores it for future use.
5. If the login does not complete within ~2 minutes, the flow fails and must be retried.

## User Guidance

- Always inform the user that a browser window will open for Mobb login/authorization.
- If the user does not have a Mobb account, tell them to create one and generate an API key in the Mobb app.
- If authentication fails, ask the user to retry or provide `MOBB_API_KEY`/`API_KEY` explicitly.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathansantilli",
  "slug": "mobb-vulnerabilities-fixer",
  "displayName": "Mobb Vulnerabilities Fixer",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770490781344,
    "commit": "https://github.com/openclaw/skills/commit/abcf461e991a1baf9959e84909d664c43bc6123e"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Mobb Vulnerabilities Fixer"
  short_description: "Scan and remediate vulnerabilities with Mobb"
  default_prompt: "Scan a local repo for security vulnerabilities and apply Mobb fixes. Provide the repository path."
```

