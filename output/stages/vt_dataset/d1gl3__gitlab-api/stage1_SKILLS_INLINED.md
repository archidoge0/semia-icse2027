---
name: gitlab-api
description: GitLab API integration for repository operations. Use when working with GitLab repositories for reading, writing, creating, or deleting files, listing projects, managing branches, or any other GitLab repository operations.
---

# GitLab API

Interact with GitLab repositories via the REST API. Supports both GitLab.com and self-hosted instances.

## Setup

Store your GitLab personal access token:

```bash
mkdir -p ~/.config/gitlab
echo "glpat-YOUR_TOKEN_HERE" > ~/.config/gitlab/api_token
```

**Token scopes needed:** `api` or `read_api` + `write_repository`

**Get a token:**
- GitLab.com: https://gitlab.com/-/user_settings/personal_access_tokens
- Self-hosted: https://YOUR_GITLAB/~/-/user_settings/personal_access_tokens

## Configuration

Default instance: `https://gitlab.com`

For self-hosted GitLab, create a config file:

```bash
echo "https://gitlab.example.com" > ~/.config/gitlab/instance_url
```

## Common Operations

### List Projects

```bash
GITLAB_TOKEN=$(cat ~/.config/gitlab/api_token)
GITLAB_URL=$(cat ~/.config/gitlab/instance_url 2>/dev/null || echo "https://gitlab.com")

curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects?owned=true&per_page=20"
```

### Get Project ID

Projects are identified by ID or URL-encoded path (`namespace%2Fproject`).

```bash
# By path
curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects/username%2Frepo"

# Extract ID from response: jq '.id'
```

### Read File

```bash
PROJECT_ID="12345"
FILE_PATH="src/main.py"
BRANCH="main"

curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/files/${FILE_PATH}?ref=$BRANCH" \
  | jq -r '.content' | base64 -d
```

### Create/Update File

```bash
PROJECT_ID="12345"
FILE_PATH="src/new_file.py"
BRANCH="main"
CONTENT=$(echo "print('hello')" | base64)

curl -X POST -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  -H "Content-Type: application/json" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/files/${FILE_PATH}" \
  -d @- <<EOF
{
  "branch": "$BRANCH",
  "content": "$CONTENT",
  "commit_message": "Add new file",
  "encoding": "base64"
}
EOF
```

For updates, use `-X PUT` instead of `-X POST`.

### Delete File

```bash
curl -X DELETE -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  -H "Content-Type: application/json" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/files/${FILE_PATH}" \
  -d '{"branch": "main", "commit_message": "Delete file"}'
```

### List Files in Directory

```bash
curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/tree?path=src&ref=main"
```

### Get Repository Content (Archive)

```bash
curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/archive.tar.gz" \
  -o repo.tar.gz
```

### List Branches

```bash
curl -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/branches"
```

### Create Branch

```bash
curl -X POST -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  -H "Content-Type: application/json" \
  "$GITLAB_URL/api/v4/projects/$PROJECT_ID/repository/branches" \
  -d '{"branch": "feature-xyz", "ref": "main"}'
```

## Helper Script

Use `scripts/gitlab_api.sh` for common operations:

```bash
# List projects
./scripts/gitlab_api.sh list-projects

# Read file
./scripts/gitlab_api.sh read-file <project-id> <file-path> [branch]

# Write file
./scripts/gitlab_api.sh write-file <project-id> <file-path> <content> <commit-msg> [branch]

# Delete file
./scripts/gitlab_api.sh delete-file <project-id> <file-path> <commit-msg> [branch]

# List directory
./scripts/gitlab_api.sh list-dir <project-id> <dir-path> [branch]
```

## Rate Limits

- GitLab.com: 300 requests/minute (authenticated)
- Self-hosted: Configurable by admin

## API Reference

Full API docs: https://docs.gitlab.com/ee/api/api_resources.html

Key endpoints:
- Projects: `/api/v4/projects`
- Repository files: `/api/v4/projects/:id/repository/files`
- Repository tree: `/api/v4/projects/:id/repository/tree`
- Branches: `/api/v4/projects/:id/repository/branches`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "d1gl3",
  "slug": "gitlab-api",
  "displayName": "GitLab API",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770222350977,
    "commit": "https://github.com/clawdbot/skills/commit/ac6875ba361a14545407f7406435f4779987270d"
  },
  "history": []
}
```

### scripts/gitlab_api.sh

```shell
#!/bin/bash
# GitLab API Helper Script
# Usage: See SKILL.md for examples

set -e

# Load config
GITLAB_TOKEN="${GITLAB_TOKEN:-$(cat ~/.config/gitlab/api_token 2>/dev/null)}"
GITLAB_URL="${GITLAB_URL:-$(cat ~/.config/gitlab/instance_url 2>/dev/null || echo "https://gitlab.com")}"

# Ensure URL has https:// prefix
if [[ "$GITLAB_URL" != http* ]]; then
    GITLAB_URL="https://$GITLAB_URL"
fi

if [ -z "$GITLAB_TOKEN" ]; then
    echo "Error: GitLab token not found" >&2
    echo "Set GITLAB_TOKEN env var or create ~/.config/gitlab/api_token" >&2
    exit 1
fi

API_BASE="$GITLAB_URL/api/v4"

# Helper: URL encode
urlencode() {
    echo "$1" | jq -sRr @uri
}

# Command: list-projects
cmd_list_projects() {
    curl -s -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
        "$API_BASE/projects?owned=true&per_page=50" \
        | jq -r '.[] | "\(.id)\t\(.path_with_namespace)\t\(.web_url)"'
}

# Command: read-file <project-id> <file-path> [branch]
cmd_read_file() {
    local project_id="$1"
    local file_path="$2"
    local branch="${3:-main}"
    
    if [ -z "$project_id" ] || [ -z "$file_path" ]; then
        echo "Usage: read-file <project-id> <file-path> [branch]" >&2
        exit 1
    fi
    
    local encoded_path=$(urlencode "$file_path")
    
    curl -s -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
        "$API_BASE/projects/$project_id/repository/files/$encoded_path?ref=$branch" \
        | jq -r '.content' | base64 -d
}

# Command: write-file <project-id> <file-path> <content> <commit-msg> [branch]
cmd_write_file() {
    local project_id="$1"
    local file_path="$2"
    local content="$3"
    local commit_msg="$4"
    local branch="${5:-main}"
    
    if [ -z "$project_id" ] || [ -z "$file_path" ] || [ -z "$content" ] || [ -z "$commit_msg" ]; then
        echo "Usage: write-file <project-id> <file-path> <content> <commit-msg> [branch]" >&2
        exit 1
    fi
    
    local encoded_path=$(urlencode "$file_path")
    local encoded_content=$(echo -n "$content" | base64)
    
    # Check if file exists
    if curl -s -f -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
        "$API_BASE/projects/$project_id/repository/files/$encoded_path?ref=$branch" \
        >/dev/null 2>&1; then
        # Update existing file
        local method="PUT"
    else
        # Create new file
        local method="POST"
    fi
    
    curl -s -X "$method" -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
        -H "Content-Type: application/json" \
        "$API_BASE/projects/$project_id/repository/files/$encoded_path" \
        -d @- <<EOF | jq -r '.file_path + " " + .branch'
{
  "branch": "$branch",
  "content": "$encoded_content",
  "commit_message": "$commit_msg",
  "encoding": "base64"
}
EOF
}

# Command: delete-file <project-id> <file-path> <commit-msg> [branch]
cmd_delete_file() {
    local project_id="$1"
    local file_path="$2"
    local commit_msg="$3"
    local branch="${4:-main}"
    
    if [ -z "$project_id" ] || [ -z "$file_path" ] || [ -z "$commit_msg" ]; then
        echo "Usage: delete-file <project-id> <file-path> <commit-msg> [branch]" >&2
        exit 1
    fi
    
    local encoded_path=$(urlencode "$file_path")
    
    curl -s -X DELETE -H "PRIVATE-TOKEN: $GITLAB_TOKEN" \
        -H "Content-Type: application/json" \
        "$API_BASE/projects/$project_id/repository/files/$encoded_path" \
        -d @- <<EOF | jq -r '"Deleted: " + .file_path'
{
  "branch": "$branch",
  "commit_message": "$commit_msg"
}
EOF
}

# Command: list-dir <project-id> <dir-path> [branch]
cmd_list_dir() {
    local project_id="$1"
    local dir_path="$2"
    local branch="${3:-main}"
    
    if [ -z "$project_id" ]; then
        echo "Usage: list-dir <project-id> <dir-path> [branch]" >&2
        exit 1
    fi
    
    local url="$API_BASE/projects/$project_id/repository/tree?ref=$branch&per_page=100"
    if [ -n "$dir_path" ]; then
        url="$url&path=$(urlencode "$dir_path")"
    fi
    
    curl -s -H "PRIVATE-TOKEN: $GITLAB_TOKEN" "$url" \
        | jq -r '.[] | "\(.type)\t\(.path)"'
}

# Main dispatcher
COMMAND="${1:-}"
shift || true

case "$COMMAND" in
    list-projects)
        cmd_list_projects "$@"
        ;;
    read-file)
        cmd_read_file "$@"
        ;;
    write-file)
        cmd_write_file "$@"
        ;;
    delete-file)
        cmd_delete_file "$@"
        ;;
    list-dir)
        cmd_list_dir "$@"
        ;;
    *)
        echo "Usage: $0 <command> [args...]" >&2
        echo "" >&2
        echo "Commands:" >&2
        echo "  list-projects" >&2
        echo "  read-file <project-id> <file-path> [branch]" >&2
        echo "  write-file <project-id> <file-path> <content> <commit-msg> [branch]" >&2
        echo "  delete-file <project-id> <file-path> <commit-msg> [branch]" >&2
        echo "  list-dir <project-id> <dir-path> [branch]" >&2
        exit 1
        ;;
esac
```

