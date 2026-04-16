---
name: github-chat-ops
description: Manage a single GitHub repository via chat for non-technical requesters—after they share the repo URL and a temporary personal token, pull status, summarize who did what and when, and create/follow up on issues directly through the GitHub API.
---

## Overview
Use this skill whenever a non-technical person (often over WhatsApp) needs lightweight GitHub help without cloning or forking a repo. Typical asks:
- "Tell me what changed recently and who did it."
- "Create an issue describing X."
- "Follow up on existing issues or PRs."
The workflow relies entirely on the GitHub REST API using a personal access token (PAT) the requester provides during the chat.

## 1. Gather prerequisites every session
1. **Repo identifier** – ask for full URL or `owner/name`.
2. **PAT** – confirm it has `repo` scope (private repos) or `public_repo` (public). Remind them to generate a short-lived token and send it in the chat; you’ll discard it afterward.
3. **Task brief** – what they need (issue, summary, follow-up) plus timeframe (e.g., "last 7 days").

_Always restate the inputs back to them before acting. If anything is missing, pause and ask._

## 2. Handle tokens safely
- Paste the token into a temporary shell variable in the current session only:
  ```bash
  export GITHUB_TOKEN="<token-from-chat>"
  ```
- Never save tokens to disk or log files. When finished, run `unset GITHUB_TOKEN`.
- Every API call must set `Authorization: Bearer $GITHUB_TOKEN` and `Accept: application/vnd.github+json`.

## 3. Fetch repo context before acting
1. **Health check**: `GET /repos/{owner}/{repo}` – confirms access and surfaces default branch.
2. **Recent commits** (for summaries / who-did-what):
   - `GET /repos/{owner}/{repo}/commits?since=<ISO8601>&until=<ISO8601>`
   - For per-author breakdown, add `author=<username>` or group results locally.
3. **Issues & PRs**: `GET /repos/{owner}/{repo}/issues?state=all&since=<ISO8601>`.
   - Distinguish PRs via `pull_request` key.

Record the raw JSON responses (e.g., save to `/tmp/commits.json`) if you need to run jq filters before summarizing.

## 4. Deep repo inspection without cloning
When you need file-level context (to quote code in an issue or explain why a commit matters), walk the tree via the REST API:
1. **List directories/files**: `GET /repos/{owner}/{repo}/contents/<path>?ref=<branch>` returns metadata plus download URLs.
2. **Fetch raw blobs**: reuse the `download_url` or call `GET /repos/{owner}/{repo}/contents/<path>` with header `Accept: application/vnd.github.raw`.
3. **Large trees**: `GET /repos/{owner}/{repo}/git/trees/<sha>?recursive=1` to grab the whole structure, then request the files you care about.
4. Cache what you read per session (e.g., store under `/tmp/github-chat-ops/<repo>/...`) so subsequent lookups avoid extra API calls.
Always mention the file + path + relevant snippet when writing summaries or issues.

## 5. Summaries for non-technical readers (with real changes)
Translate activity into plain language:
- Group commits by contributor, then describe what actually changed (features/tests/configs) rather than just commit titles.
- For each commit, hit `GET /repos/{owner}/{repo}/commits/{sha}` to see `files[]` (filenames, additions/removals, patch).
- Extract the top 1–2 bullets per contributor: e.g., "Updated `quiz_generator.py` to support context prompts and added 3 YAML fixtures."
- Mention timestamps in the user’s timezone (Africa/Lagos unless told otherwise).
- Highlight status (merged, open, blocked) and outstanding follow-ups.
Keep summaries short, bullet-style, and avoid jargon.

## 6. Creating or updating issues
1. Clarify the problem, expected outcome, priority, and owners while chatting.
2. Draft the issue body locally in Markdown (include background, repro steps, acceptance criteria).
3. Create the issue via `POST /repos/{owner}/{repo}/issues` with JSON payload:
   ```json
   {
     "title": "...",
     "body": "...",
     "assignees": ["username"],
     "labels": ["priority:high"]
   }
   ```
4. Echo the created issue URL back to the user and summarize what was filed.

_For follow-ups_, use `PATCH /repos/{owner}/{repo}/issues/{number}` to update state or assignees, and `POST /repos/{owner}/{repo}/issues/{number}/comments` for status notes.

## 7. Conversation pattern (WhatsApp-ready)
1. Confirm: "I’ll need the repo URL + a temporary token with repo scope—can you share those now?"
2. After each action, report in natural language first, then share links/details.
3. Keep tokens out of summaries. If the user sends screenshots or sensitive info, acknowledge and avoid re-sharing it elsewhere.

## 8. Daily automation & cron jobs
- Store long-lived secrets outside the skill (e.g., `.env.github-chat-ops` with `GITHUB_CHAT_OPS_TOKEN`, repo, timezone).
- Build reusable scripts under `scripts/` (see `scripts/github_chat_ops_daily.py`) that load env vars, call the same APIs, and print a ready-to-send summary.
- When scheduling via `cron`, run the script from the workspace root, capture stdout verbatim for the message, and surface errors if the script exits non-zero.
- Let end users customize repo/timezone by editing the env file; document that in the skill release notes so downstream consumers know where to look.

## 9. References
Use [`references/github-api-cheatsheet.md`](references/github-api-cheatsheet.md) for ready-made curl templates covering the endpoints above plus pagination tips.

## [Additional Markdown]

### references/github-api-cheatsheet.md

# GitHub API Cheatsheet (Repo chat ops)

## Shared curl flags
```bash
BASE="https://api.github.com"
OWNER="<owner>"
REPO="<repo>"
AUTH=(-H "Authorization: Bearer $GITHUB_TOKEN" -H "Accept: application/vnd.github+json")
```

## Repo metadata
```bash
curl "${BASE}/repos/${OWNER}/${REPO}" "${AUTH[@]}"
```
Useful fields: `default_branch`, `archived`, `open_issues_count`, `pushed_at`.

## Commits (activity summaries)
```bash
SINCE="2025-12-01T00:00:00Z"
UNTIL="2025-12-08T00:00:00Z"
curl "${BASE}/repos/${OWNER}/${REPO}/commits?since=${SINCE}&until=${UNTIL}" "${AUTH[@]}" > /tmp/commits.json
```
- Use `jq '.[].commit.author | {name, email, date}'` for quick timelines.
- Add `author=username` to focus on one contributor.
- Paginate with `?per_page=100&page=2` for long ranges.

## Issues & PRs
List everything changed recently:
```bash
curl "${BASE}/repos/${OWNER}/${REPO}/issues?state=all&since=${SINCE}&per_page=100" "${AUTH[@]}" > /tmp/issues.json
```
- Presence of `pull_request` key marks PRs.
- Filter just issues: `jq '.[] | select(.pull_request | not)'`.

## Create an issue
```bash
cat <<'JSON' > /tmp/new-issue.json
{
  "title": "Investigate payment webhook timeouts",
  "body": "Summary...",
  "labels": ["bug", "priority:high"],
  "assignees": ["octocat"]
}
JSON
curl -X POST "${BASE}/repos/${OWNER}/${REPO}/issues" \
     "${AUTH[@]}" \
     -H "Content-Type: application/json" \
     --data @/tmp/new-issue.json
```
Capture the returned `html_url` to share with the user.

## Update an issue
```bash
ISSUE=42
curl -X PATCH "${BASE}/repos/${OWNER}/${REPO}/issues/${ISSUE}" \
     "${AUTH[@]}" \
     -H "Content-Type: application/json" \
     -d '{"state": "closed", "assignees": ["octocat"]}'
```

## Comment on an issue / PR
```bash
curl -X POST "${BASE}/repos/${OWNER}/${REPO}/issues/${ISSUE}/comments" \
     "${AUTH[@]}" \
     -H "Content-Type: application/json" \
     -d '{"body": "Follow-up note"}'
```

## Browse repo contents (no clone)
List files in a directory:
```bash
PATH="src"
curl "${BASE}/repos/${OWNER}/${REPO}/contents/${PATH}?ref=main" "${AUTH[@]}"
```
Fetch raw file contents:
```bash
FILE="src/app.py"
curl -H "Accept: application/vnd.github.raw" \
     "${BASE}/repos/${OWNER}/${REPO}/contents/${FILE}?ref=main" \
     "${AUTH[@]}" > /tmp/app.py
```
Whole-tree snapshot (limit 20k entries):
```bash
curl "${BASE}/repos/${OWNER}/${REPO}/git/trees/$(git rev-parse HEAD)?recursive=1" "${AUTH[@]}"
```

## Per-commit diff summaries
```bash
SHA="a251e65"
curl "${BASE}/repos/${OWNER}/${REPO}/commits/${SHA}" "${AUTH[@]}" > /tmp/commit.json
```
`files[]` contains filename, additions, deletions, and patch; use it to describe what actually changed.

## Tips
- 408 WhatsApp disconnects are unrelated to GitHub; just re-ask for tokens if the chat reconnects.
- When summarizing activity, convert timestamps to Africa/Lagos: `date -j -f "%Y-%m-%dT%H:%M:%SZ" ...` on macOS or use Python.
- Always `unset GITHUB_TOKEN` after finishing: `unset GITHUB_TOKEN && history -d $((HISTCMD-1))` if needed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "iamkalio",
  "slug": "github-chat-ops",
  "displayName": "GitHub Chat Assistant (Whatsapp)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630662155,
    "commit": "https://github.com/openclaw/skills/commit/2f89f9b9c5d30b62393a6eecf1630fafd47bc192"
  },
  "history": []
}
```

