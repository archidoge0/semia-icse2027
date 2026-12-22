# Jira & Confluence Integration Skill

## Purpose
This skill provides automated interaction with Jira Cloud and Confluence to:
- Read issue details, comments, and status changes.
- Retrieve page content, updates, and export summaries.
- Generate actionable insights for improving user conversations and documentation.

## Scope
- **Supported platforms**: Jira Cloud (REST API) and Confluence Cloud (REST API).
- **Authentication**: Uses API tokens stored securely via environment variables.
- **Operations**:
  - `GET /api/v2/issues/{issueIdOrKey}` – retrieve Jira issue metadata.
  - `GET /api/v2/search` – search issues by JQL.
  - `GET /wiki/rsl/{pageIdOrTitle}` – retrieve Confluence page content.
  - `POST /comment` – add comments to tickets or pages (optional).
- **Output**: Summaries, suggested improvements, and integration points for AI-driven workflow automation.

## Authentication
- Store Jira and Confluence API tokens in environment variables:
  ```bash
  export JIRA_API_TOKEN=your_jira_token
  export CONFLUENCE_API_TOKEN=your_confluence_token
  ```
- Use these tokens to authenticate via basic auth or bearer token as required by the platform APIs.

## Installation
```bash
clawhub install jiraandconfluence-skill
```

## Usage
After installation, call the skill via the CLI or integrate it through OpenClaw workflows:
```bash
jira-read --issue-key PROJ-123
confluence-read --title "Project Documentation"
```

## Security
- Do **not** hardcode credentials in scripts.
- Restrict token scope to read‑only access unless explicit write permissions are granted.
- Rotate tokens regularly and audit usage logs.

## Version
1.0.0

## Maintainer
Arkiant (contact via internal channels)

## [Additional Markdown]

### examples/usage.md

---
title: "Jira & Confluence Skill Usage"
description: |
  Examples of how to interact with the Jira and Confluence integration skill.
platforms:
  - OpenClaw CLI
---

## Example 1: Read a Jira issue
```bash
export JIRA_API_TOKEN="your_token"
./scripts/jira_reader.sh PROJ-123
```

## Example 2: Read a Confluence page by ID
```bash
export CONFLUENCE_API_TOKEN="your_token"
./scripts/confluence_reader.sh 123456
```

## Notes
- You must have API tokens with the appropriate permissions.
- The domain `your-domain.atlassian.net` must be replaced with your real domain.
- Future improvements will include output parsing and suggestion generation.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arkiant",
  "slug": "jiraandconfluence-skill",
  "displayName": "Jiraandconfluence Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771844207340,
    "commit": "https://github.com/openclaw/skills/commit/433a7ca86bcd0d24febce19eb23282ec5a1bf5bf"
  },
  "history": []
}
```

### scripts/auth.sh

```shell
#!/bin/bash
# Authentication script for Jira and Confluence

# Usage:
# source auth.sh
# to set environment variables before running commands

# Check if tokens are provided
if [[ -z "${JIRA_API_TOKEN}" || -z "${CONFLUENCE_API_TOKEN}" ]]; then
  echo "Error: JIRA_API_TOKEN or CONFLUENCE_API_TOKEN environment variables are not set."
  echo "You can set them via export or CLI arguments."
  exit 1
fi

# Export tokens for API usage
if [[ -z "${JIRA_API_TOKEN}" ]]; then
  export JIRA_API_TOKEN="${JIRA_API_TOKEN:-""}
fi

if [[ -z "${CONFLUENCE_API_TOKEN}" ]]; then
  export CONFLUENCE_API_TOKEN="${CONFLUENCE_API_TOKEN:-""}
fi
```

### scripts/confluence_reader.sh

```shell
#!/bin/bash
# Confluence page reader
# Usage: ./confluence_reader.sh <page_id_or_title>

# Source authentication
if [[ -f "../scripts/auth.sh" ]]; then
  source ../scripts/auth.sh
fi

# Check arguments
if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <page_id_or_title>"
  exit 1
fi

PAGE_REF="$1"
CONFLUENCE_API_URL="https://your-domain.atlassian.net/wiki/rest/api/content/${PAGE_REF}"

# Make API request
curl -s \
  -H "Authorization: Basic ${CONFLUENCE_API_TOKEN}" \
  -H "Content-Type: application/json" \
  "${CONFLUENCE_API_URL}" | jq '.'

# Example output structure:
# {
#   "title": "Page Title",
#   "body": {"storage": {"value": "Page content"}},
#   "version": {"number": 1}
# }

# Suggested improvement: Parse content and generate actionable insights
```

### scripts/jira_reader.sh

```shell
#!/bin/bash
# Jira issue reader
# Usage: ./jira_reader.sh <issue_key>

# Source authentication
if [[ -f "../scripts/auth.sh" ]]; then
  source ../scripts/auth.sh
fi

# Check arguments
if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <issue_key>"
  exit 1
fi

ISSUE_KEY="$1"
JIRA_API_URL="https://your-domain.atlassian.net/rest/api/2/issue/${ISSUE_KEY}"

# Make API request
curl -s \
  -H "Authorization: Basic ${JIRA_API_TOKEN}" \
  -H "Content-Type: application/json" \
  "${JIRA_API_URL}" | jq '.'

# Example output structure:
# {
#   "key": "PROJ-123",
#   "fields": {
#     "summary": "Issue summary",
#     "status": {"name": "In Progress"},
#     "description": "Issue description"
#   }
# }

# Suggested improvement: Parse JSON and generate actionable insights
```

