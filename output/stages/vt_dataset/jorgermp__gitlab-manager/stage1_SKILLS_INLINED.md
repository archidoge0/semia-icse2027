---
name: gitlab-manager
description: Manage GitLab repositories, merge requests, and issues via API. Use for tasks like creating repos, reviewing code in MRs, or tracking issues.
---

# GitLab Manager

This skill allows interaction with GitLab.com via the API.

## Prerequisites

- **GITLAB_TOKEN**: A Personal Access Token with `api` scope must be set in the environment.

## Usage

Use the provided Node.js script to interact with GitLab.

### Script Location
`scripts/gitlab_api.js`

### Commands

#### 1. Create Repository
Create a new project in GitLab.
```bash
./scripts/gitlab_api.js create_repo "<name>" "<description>" "<visibility>"
# Visibility: private (default), public, internal
```

#### 2. List Merge Requests
List MRs for a specific project.
```bash
./scripts/gitlab_api.js list_mrs "<project_path>" "[state]"
# Project path: e.g., "jorgermp/my-repo" (will be URL encoded automatically)
# State: opened (default), closed, merged, all
```

#### 3. Comment on Merge Request
Add a comment (note) to a specific MR. Useful for code review.
```bash
./scripts/gitlab_api.js comment_mr "<project_path>" <mr_iid> "<comment_body>"
```

#### 4. Create Issue
Open a new issue.
```bash
./scripts/gitlab_api.js create_issue "<project_path>" "<title>" "<description>"
```

## Examples

**Create a private repo:**
```bash
GITLAB_TOKEN=... ./scripts/gitlab_api.js create_repo "new-tool" "A cool new tool" "private"
```

**Review an MR:**
```bash
# First list to find ID
GITLAB_TOKEN=... ./scripts/gitlab_api.js list_mrs "jorgermp/my-tool" "opened"
# Then comment
GITLAB_TOKEN=... ./scripts/gitlab_api.js comment_mr "jorgermp/my-tool" 1 "Great work, but check indentation."
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jorgermp",
  "slug": "gitlab-manager",
  "displayName": "Gitlab Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769963580953,
    "commit": "https://github.com/clawdbot/skills/commit/190360451daae4b963fe72f15f22c4eaf5ec12e5"
  },
  "history": []
}
```

### scripts/gitlab_api.js

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const GITLAB_API = 'https://gitlab.com/api/v4';
const TOKEN = process.env.GITLAB_TOKEN;

if (!TOKEN) {
  console.error('Error: GITLAB_TOKEN environment variable is required.');
  process.exit(1);
}

const args = process.argv.slice(2);
const command = args[0];

async function request(endpoint, method = 'GET', body = null) {
  const headers = {
    'Private-Token': TOKEN,
    'Content-Type': 'application/json',
  };
  
  const options = { method, headers };
  if (body) options.body = JSON.stringify(body);

  const res = await fetch(`${GITLAB_API}${endpoint}`, options);
  
  if (!res.ok) {
    const err = await res.text();
    throw new Error(`GitLab API Error (${res.status}): ${err}`);
  }
  
  return res.json();
}

async function createRepo(name, description, visibility = 'private') {
  console.log(`Creating repository: ${name}...`);
  const data = await request('/projects', 'POST', {
    name,
    description,
    visibility,
    initialize_with_readme: true
  });
  console.log(`Repository created: ${data.web_url}`);
  return data;
}

async function listMergeRequests(projectId, state = 'opened') {
  console.log(`Listing ${state} MRs for project ${projectId}...`);
  // If projectId is 'jorgermp/repo', we need to URL encode it or use ID
  const id = encodeURIComponent(projectId);
  const data = await request(`/projects/${id}/merge_requests?state=${state}`);
  console.log(JSON.stringify(data, null, 2));
}

async function commentOnMergeRequest(projectId, mrIid, body) {
  console.log(`Commenting on MR #${mrIid} in ${projectId}...`);
  const id = encodeURIComponent(projectId);
  const data = await request(`/projects/${id}/merge_requests/${mrIid}/notes`, 'POST', { body });
  console.log(`Comment added: ${data.web_url}`);
}

async function createIssue(projectId, title, description) {
  console.log(`Creating issue in ${projectId}...`);
  const id = encodeURIComponent(projectId);
  const data = await request(`/projects/${id}/issues`, 'POST', { title, description });
  console.log(`Issue created: ${data.web_url}`);
}

async function main() {
  try {
    switch (command) {
      case 'create_repo':
        await createRepo(args[1], args[2], args[3]);
        break;
      case 'list_mrs':
        await listMergeRequests(args[1], args[2]);
        break;
      case 'comment_mr':
        await commentOnMergeRequest(args[1], args[2], args[3]);
        break;
      case 'create_issue':
        await createIssue(args[1], args[2], args[3]);
        break;
      default:
        console.log(`
Usage:
  gitlab_api.js create_repo <name> [description] [visibility]
  gitlab_api.js list_mrs <project_id_or_path> [state]
  gitlab_api.js comment_mr <project_id_or_path> <mr_iid> <body>
  gitlab_api.js create_issue <project_id_or_path> <title> [description]
        `);
    }
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}

main();
```

