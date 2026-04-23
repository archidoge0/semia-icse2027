---
name: netpad
description: "Manage NetPad forms, submissions, users, and RBAC. Use when: (1) Creating forms with custom fields, (2) Submitting data to forms, (3) Querying form submissions, (4) Managing users/groups/roles (RBAC), (5) Installing NetPad apps from marketplace. Requires NETPAD_API_KEY for API, or `netpad login` for CLI."
metadata: {"clawdbot":{"emoji":"📋","requires":{"bins":["curl","jq","netpad"]},"install":[{"id":"cli","kind":"node","package":"@netpad/cli","bins":["netpad"],"label":"Install NetPad CLI (npm)"}],"author":{"name":"Michael Lynn","github":"mrlynn","website":"https://mlynn.org","linkedin":"https://linkedin.com/in/mlynn"}}}
---

# NetPad

Manage forms, submissions, users, and RBAC via CLI and REST API.

## Two Tools

| Tool | Install | Purpose |
|------|---------|---------|
| `netpad` CLI | `npm i -g @netpad/cli` | RBAC, marketplace, packages |
| REST API | curl + API key | Forms, submissions, data |

## Authentication

```bash
export NETPAD_API_KEY="np_live_xxx"  # Production
export NETPAD_API_KEY="np_test_xxx"  # Test (can submit to drafts)
```

All requests use Bearer token:
```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/..."
```

---

## Quick Reference

| Task | Endpoint | Method |
|------|----------|--------|
| List projects | `/projects` | GET |
| List forms | `/forms` | GET |
| Create form | `/forms` | POST |
| Get form | `/forms/{formId}` | GET |
| Update/publish form | `/forms/{formId}` | PATCH |
| Delete form | `/forms/{formId}` | DELETE |
| List submissions | `/forms/{formId}/submissions` | GET |
| Create submission | `/forms/{formId}/submissions` | POST |
| Get submission | `/forms/{formId}/submissions/{id}` | GET |
| Delete submission | `/forms/{formId}/submissions/{id}` | DELETE |

---

## Projects

Forms belong to projects. Get project ID before creating forms.

```bash
# List projects
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/projects" | jq '.data[] | {projectId, name}'
```

---

## Forms

### List Forms

```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms?status=published&pageSize=50"
```

### Create Form

```bash
curl -X POST -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms" \
  -d '{
    "name": "Contact Form",
    "description": "Simple contact form",
    "projectId": "proj_xxx",
    "fields": [
      {"path": "name", "label": "Name", "type": "text", "required": true},
      {"path": "email", "label": "Email", "type": "email", "required": true},
      {"path": "phone", "label": "Phone", "type": "phone"},
      {"path": "message", "label": "Message", "type": "textarea"}
    ]
  }'
```

### Get Form Details

```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}"
```

### Publish Form

```bash
curl -X PATCH -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms/{formId}" \
  -d '{"status": "published"}'
```

### Update Form Fields

```bash
curl -X PATCH -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms/{formId}" \
  -d '{
    "fields": [
      {"path": "name", "label": "Full Name", "type": "text", "required": true},
      {"path": "email", "label": "Email Address", "type": "email", "required": true},
      {"path": "company", "label": "Company", "type": "text"},
      {"path": "role", "label": "Role", "type": "select", "options": [
        {"value": "dev", "label": "Developer"},
        {"value": "pm", "label": "Product Manager"},
        {"value": "exec", "label": "Executive"}
      ]}
    ]
  }'
```

### Delete Form

```bash
curl -X DELETE -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}"
```

---

## Submissions

### Submit Data

```bash
curl -X POST -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions" \
  -d '{
    "data": {
      "name": "John Doe",
      "email": "john@example.com",
      "message": "Hello from the API!"
    }
  }'
```

### List Submissions

```bash
# Recent submissions
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions?pageSize=50"

# With date filter
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions?startDate=2026-01-01T00:00:00Z"

# Sorted ascending
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions?sortOrder=asc"
```

### Get Single Submission

```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions/{submissionId}"
```

### Delete Submission

```bash
curl -X DELETE -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions/{submissionId}"
```

---

## Field Types

| Type | Description | Validation |
|------|-------------|------------|
| `text` | Single line text | minLength, maxLength, pattern |
| `email` | Email address | Built-in validation |
| `phone` | Phone number | Built-in validation |
| `number` | Numeric input | min, max |
| `date` | Date picker | - |
| `select` | Dropdown | options: [{value, label}] |
| `checkbox` | Boolean | - |
| `textarea` | Multi-line text | minLength, maxLength |
| `file` | File upload | - |

### Field Schema

```json
{
  "path": "fieldName",
  "label": "Display Label",
  "type": "text",
  "required": true,
  "placeholder": "Hint text",
  "helpText": "Additional guidance",
  "options": [{"value": "a", "label": "Option A"}],
  "validation": {
    "minLength": 1,
    "maxLength": 500,
    "pattern": "^[A-Z].*",
    "min": 0,
    "max": 100
  }
}
```

---

## Common Patterns

### Create and Publish Form

```bash
# 1. Create draft
RESULT=$(curl -s -X POST -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms" \
  -d '{"name":"Survey","projectId":"proj_xxx","fields":[...]}')
FORM_ID=$(echo $RESULT | jq -r '.data.id')

# 2. Publish
curl -X PATCH -H "Authorization: Bearer $NETPAD_API_KEY" \
  -H "Content-Type: application/json" \
  "https://www.netpad.io/api/v1/forms/$FORM_ID" \
  -d '{"status":"published"}'
```

### Export All Submissions

```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms/{formId}/submissions?pageSize=1000" \
  | jq '.data[].data'
```

### Bulk Submit

```bash
for row in $(cat data.json | jq -c '.[]'); do
  curl -s -X POST -H "Authorization: Bearer $NETPAD_API_KEY" \
    -H "Content-Type: application/json" \
    "https://www.netpad.io/api/v1/forms/{formId}/submissions" \
    -d "{\"data\":$row}"
done
```

### Search Forms

```bash
curl -H "Authorization: Bearer $NETPAD_API_KEY" \
  "https://www.netpad.io/api/v1/forms?search=contact&status=published"
```

---

## Helper Script

Use `scripts/netpad.sh` for common operations:

```bash
# Make executable
chmod +x scripts/netpad.sh

# Usage
./scripts/netpad.sh projects list
./scripts/netpad.sh forms list published
./scripts/netpad.sh forms create "Contact Form" proj_xxx
./scripts/netpad.sh forms publish frm_xxx
./scripts/netpad.sh submissions list frm_xxx
./scripts/netpad.sh submissions create frm_xxx '{"name":"John","email":"john@example.com"}'
./scripts/netpad.sh submissions export frm_xxx > data.jsonl
./scripts/netpad.sh submissions count frm_xxx
```

---

## Rate Limits

| Limit | Value |
|-------|-------|
| Requests/hour | 1,000 |
| Requests/day | 10,000 |

Headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`

---

## Response Format

### Success

```json
{
  "success": true,
  "data": { ... },
  "pagination": {"total": 100, "page": 1, "pageSize": 20, "hasMore": true},
  "requestId": "uuid"
}
```

### Error

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Description",
    "details": {}
  },
  "requestId": "uuid"
}
```

---

## Environment Variables

```bash
# Required for REST API
export NETPAD_API_KEY="np_live_xxx"

# Optional (for local/staging)
export NETPAD_BASE_URL="https://staging.netpad.io/api/v1"
```

---

## NetPad CLI (@netpad/cli)

Install: `npm i -g @netpad/cli`

### Authentication

```bash
netpad login              # Opens browser
netpad whoami             # Check auth status
netpad logout             # Clear credentials
```

### Marketplace & Packages

```bash
# Search for apps
netpad search "helpdesk"

# Install an app
netpad install @netpad/helpdesk-app

# List installed
netpad list

# Create new app scaffold
netpad create-app my-app

# Submit to marketplace
netpad submit ./my-app
```

### RBAC - Users

```bash
# List org members
netpad users list -o org_xxx

# Add user
netpad users add user@example.com -o org_xxx --role member

# Change role
netpad users update user@example.com -o org_xxx --role admin

# Remove user
netpad users remove user@example.com -o org_xxx
```

### RBAC - Groups

```bash
# List groups
netpad groups list -o org_xxx

# Create group
netpad groups create "Engineering" -o org_xxx

# Add user to group
netpad groups add-member grp_xxx user@example.com -o org_xxx

# Delete group
netpad groups delete grp_xxx -o org_xxx
```

### RBAC - Roles

```bash
# List roles (builtin + custom)
netpad roles list -o org_xxx

# Create custom role
netpad roles create "Reviewer" -o org_xxx --base viewer --description "Can review submissions"

# View role details
netpad roles get role_xxx -o org_xxx

# Delete custom role
netpad roles delete role_xxx -o org_xxx
```

### RBAC - Assignments

```bash
# Assign role to user
netpad assign user user@example.com role_xxx -o org_xxx

# Assign role to group
netpad assign group grp_xxx role_xxx -o org_xxx

# Remove assignment
netpad unassign user user@example.com role_xxx -o org_xxx
```

### RBAC - Permissions

```bash
# List all permissions
netpad permissions list -o org_xxx

# Check user's effective permissions
netpad permissions check user@example.com -o org_xxx
```

---

## References

- `references/api-endpoints.md` — Complete REST API endpoint docs
- `references/cli-commands.md` — Full CLI command reference

---

## Author

**Michael Lynn** — Principal Staff Developer Advocate at MongoDB

- 🌐 Website: [mlynn.org](https://mlynn.org)
- 🐙 GitHub: [@mrlynn](https://github.com/mrlynn)
- 💼 LinkedIn: [linkedin.com/in/mlynn](https://linkedin.com/in/mlynn)

## [Additional Markdown]

### references/api-endpoints.md

# NetPad API v1 - Complete Endpoint Reference

Base URL: `https://www.netpad.io/api/v1`

## Authentication

All endpoints require Bearer token authentication:
```
Authorization: Bearer np_live_xxx
```

| Key Type | Format | Usage |
|----------|--------|-------|
| Live | `np_live_xxx` | Production forms (published only) |
| Test | `np_test_xxx` | Testing (can submit to drafts) |

---

## Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/projects` | List all projects |

### Response: List Projects

```json
{
  "success": true,
  "data": [
    {
      "projectId": "proj_xxx",
      "name": "Project Name",
      "slug": "project-name",
      "description": "Project description",
      "organizationId": "org_xxx",
      "createdAt": "2026-01-01T00:00:00.000Z"
    }
  ],
  "requestId": "uuid"
}
```

---

## Forms

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/forms` | List all forms |
| POST | `/forms` | Create form |
| GET | `/forms/{formId}` | Get form details |
| PATCH | `/forms/{formId}` | Update form |
| DELETE | `/forms/{formId}` | Delete form |

### Query Parameters: List Forms

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| page | int | 1 | Page number |
| pageSize | int | 20 | Items per page (max 100) |
| status | string | - | Filter: `draft` or `published` |
| search | string | - | Search name/description |

### Request: Create Form

```json
{
  "name": "Form Name",
  "description": "Optional description",
  "slug": "url-friendly-slug",
  "projectId": "proj_xxx",
  "fields": [
    {
      "path": "fieldName",
      "label": "Display Label",
      "type": "text",
      "required": true,
      "placeholder": "Hint text",
      "helpText": "Additional guidance",
      "validation": {
        "minLength": 1,
        "maxLength": 500
      }
    }
  ]
}
```

### Request: Update Form

```json
{
  "name": "Updated Name",
  "description": "Updated description",
  "status": "published",
  "fields": [...]
}
```

### Response: Form Detail

```json
{
  "success": true,
  "data": {
    "id": "frm_xxx",
    "slug": "contact-form",
    "name": "Contact Form",
    "description": "A simple contact form",
    "status": "published",
    "responseCount": 42,
    "fields": [...],
    "settings": {
      "submitButtonText": "Submit",
      "successMessage": "Thank you!",
      "redirectUrl": null
    },
    "createdAt": "2026-01-01T00:00:00.000Z",
    "updatedAt": "2026-01-15T00:00:00.000Z",
    "publishedAt": "2026-01-02T00:00:00.000Z"
  },
  "requestId": "uuid"
}
```

---

## Submissions

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/forms/{formId}/submissions` | List submissions |
| POST | `/forms/{formId}/submissions` | Create submission |
| GET | `/forms/{formId}/submissions/{submissionId}` | Get submission |
| DELETE | `/forms/{formId}/submissions/{submissionId}` | Delete submission |

### Query Parameters: List Submissions

| Param | Type | Default | Description |
|-------|------|---------|-------------|
| page | int | 1 | Page number |
| pageSize | int | 20 | Items per page (max 100) |
| startDate | datetime | - | Filter after date |
| endDate | datetime | - | Filter before date |
| sortBy | string | submittedAt | Sort field |
| sortOrder | string | desc | `asc` or `desc` |

### Request: Create Submission

```json
{
  "data": {
    "name": "John Doe",
    "email": "john@example.com",
    "message": "Hello!"
  },
  "metadata": {
    "referrer": "https://example.com",
    "customFields": {
      "campaign": "winter2026"
    }
  }
}
```

### Response: Submission Detail

```json
{
  "success": true,
  "data": {
    "id": "sub_xxx",
    "formId": "frm_xxx",
    "data": {
      "name": "John Doe",
      "email": "john@example.com",
      "message": "Hello!"
    },
    "metadata": {
      "submittedAt": "2026-01-15T12:00:00.000Z",
      "ipAddress": "192.168.1.1",
      "userAgent": "Mozilla/5.0...",
      "referrer": "https://example.com"
    }
  },
  "requestId": "uuid"
}
```

---

## System

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |

### Response: Health Check

```json
{
  "status": "healthy",
  "timestamp": "2026-01-15T12:00:00.000Z",
  "version": "1.0.0",
  "services": {
    "api": {"status": "up", "responseTime": 5},
    "database": {"status": "up", "responseTime": 12}
  }
}
```

---

## Field Types

| Type | HTML Equivalent | Validation Options |
|------|-----------------|-------------------|
| `text` | `<input type="text">` | minLength, maxLength, pattern |
| `email` | `<input type="email">` | Built-in email format |
| `phone` | `<input type="tel">` | Built-in phone format |
| `number` | `<input type="number">` | min, max |
| `date` | `<input type="date">` | - |
| `select` | `<select>` | options array |
| `checkbox` | `<input type="checkbox">` | - |
| `textarea` | `<textarea>` | minLength, maxLength |
| `file` | `<input type="file">` | - |

### Field Options (for select)

```json
{
  "path": "country",
  "label": "Country",
  "type": "select",
  "options": [
    {"value": "us", "label": "United States"},
    {"value": "ca", "label": "Canada"},
    {"value": "uk", "label": "United Kingdom"}
  ]
}
```

### Field Validation

```json
{
  "path": "age",
  "label": "Age",
  "type": "number",
  "validation": {
    "min": 18,
    "max": 120
  }
}
```

```json
{
  "path": "zipcode",
  "label": "ZIP Code",
  "type": "text",
  "validation": {
    "pattern": "^\\d{5}(-\\d{4})?$"
  }
}
```

---

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `INVALID_API_KEY` | 401 | Missing or invalid API key |
| `FORBIDDEN` | 403 | No access to resource |
| `NOT_FOUND` | 404 | Resource doesn't exist |
| `VALIDATION_ERROR` | 400 | Invalid request body |
| `DUPLICATE_SLUG` | 409 | Slug already in use |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `FORM_NOT_PUBLISHED` | 400 | Form is draft (use test key) |

### Error Response Format

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description",
    "details": {
      "field": "email",
      "reason": "Invalid email format"
    }
  },
  "requestId": "uuid"
}
```

---

## Rate Limits

| Limit | Value |
|-------|-------|
| Requests per hour | 1,000 |
| Requests per day | 10,000 |

### Rate Limit Headers

```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1704067200
Retry-After: 3600
```

---

## Pagination

All list endpoints support pagination:

```json
{
  "success": true,
  "data": [...],
  "pagination": {
    "total": 100,
    "page": 1,
    "pageSize": 20,
    "totalPages": 5,
    "hasMore": true
  }
}
```

To iterate all pages:

```bash
page=1
while true; do
  result=$(curl -s -H "Authorization: Bearer $NETPAD_API_KEY" \
    "https://www.netpad.io/api/v1/forms/$FORM_ID/submissions?page=$page&pageSize=100")
  
  echo "$result" | jq -r '.data[]'
  
  hasMore=$(echo "$result" | jq -r '.pagination.hasMore')
  [[ "$hasMore" != "true" ]] && break
  ((page++))
done
```

### references/cli-commands.md

# NetPad CLI Reference (@netpad/cli)

Install: `npm i -g @netpad/cli`

## Commands Overview

| Command | Description |
|---------|-------------|
| `login` | Authenticate with NetPad (browser) |
| `logout` | Clear stored credentials |
| `whoami` | Show current auth status |
| `search` | Search npm for NetPad packages |
| `install` | Install a NetPad app/plugin |
| `list` | List installed packages |
| `create-app` | Scaffold new app package |
| `submit` | Submit to marketplace |
| `users` | Manage org members |
| `groups` | Manage user groups |
| `roles` | Manage roles & permissions |
| `assign` | Assign role to user/group |
| `unassign` | Remove role assignment |
| `permissions` | View/check permissions |

---

## Authentication

```bash
netpad login                    # Opens browser for OAuth
netpad login --api-key np_xxx   # Use API key directly
netpad whoami                   # Show current user/org
netpad logout                   # Clear stored credentials
```

---

## Marketplace

### Search Packages

```bash
netpad search "forms"
netpad search "helpdesk"
netpad search --tag workflow
```

### Install Package

```bash
netpad install @netpad/helpdesk-app
netpad install @netpad/survey-templates
netpad install @scope/package-name
```

### List Installed

```bash
netpad list
netpad list --json
```

### Create New App

```bash
netpad create-app my-app
netpad create-app my-app --template basic
netpad create-app my-app --template workflow
```

### Submit to Marketplace

```bash
netpad submit ./my-app
netpad submit ./my-app --public
netpad submit ./my-app --private
```

---

## RBAC - Users

Manage organization members.

```bash
# List all members
netpad users list -o org_xxx

# List with specific role
netpad users list -o org_xxx --role admin

# Add user to org
netpad users add user@example.com -o org_xxx --role member

# Update user role
netpad users update user@example.com -o org_xxx --role admin

# Remove user from org
netpad users remove user@example.com -o org_xxx
```

### User Roles

| Role | Permissions |
|------|-------------|
| `admin` | Full access, manage members |
| `member` | Create/edit forms, view submissions |
| `viewer` | Read-only access |

---

## RBAC - Groups

Manage user groups/teams for bulk role assignment.

```bash
# List groups
netpad groups list -o org_xxx

# Create group
netpad groups create "Engineering" -o org_xxx
netpad groups create "Marketing" -o org_xxx --description "Marketing team"

# Get group details
netpad groups get grp_xxx -o org_xxx

# Add member to group
netpad groups add-member grp_xxx user@example.com -o org_xxx

# Remove member from group
netpad groups remove-member grp_xxx user@example.com -o org_xxx

# Delete group
netpad groups delete grp_xxx -o org_xxx
```

---

## RBAC - Roles

Manage builtin and custom roles.

### Builtin Roles

| Role | Description |
|------|-------------|
| `org:admin` | Full organization access |
| `org:member` | Standard member access |
| `org:viewer` | Read-only access |
| `project:admin` | Full project access |
| `project:editor` | Edit forms and workflows |
| `project:viewer` | View project content |
| `form:admin` | Manage specific form |
| `form:submitter` | Submit to form only |

### Custom Roles

```bash
# List all roles
netpad roles list -o org_xxx

# Create custom role (inherits from builtin)
netpad roles create "Reviewer" -o org_xxx \
  --base viewer \
  --description "Can review and comment on submissions"

# Create role with specific permissions
netpad roles create "DataExporter" -o org_xxx \
  --permissions "submissions:read,submissions:export"

# Get role details
netpad roles get role_xxx -o org_xxx

# Update role
netpad roles update role_xxx -o org_xxx --description "Updated description"

# Delete custom role
netpad roles delete role_xxx -o org_xxx
```

---

## RBAC - Assignments

Assign roles to users or groups.

```bash
# Assign role to user
netpad assign user user@example.com role_xxx -o org_xxx

# Assign role to group
netpad assign group grp_xxx role_xxx -o org_xxx

# Assign with scope (project-level)
netpad assign user user@example.com role_xxx -o org_xxx --scope project:proj_xxx

# Assign with scope (form-level)
netpad assign user user@example.com role_xxx -o org_xxx --scope form:frm_xxx

# List assignments
netpad assign list -o org_xxx

# Remove assignment
netpad unassign user user@example.com role_xxx -o org_xxx
netpad unassign group grp_xxx role_xxx -o org_xxx
```

---

## RBAC - Permissions

View and check permissions.

```bash
# List all available permissions
netpad permissions list -o org_xxx

# Check user's effective permissions
netpad permissions check user@example.com -o org_xxx

# Check if user can perform action
netpad permissions can user@example.com "forms:create" -o org_xxx

# Check group permissions
netpad permissions check-group grp_xxx -o org_xxx
```

### Permission Format

Permissions follow `resource:action` pattern:

| Permission | Description |
|------------|-------------|
| `forms:create` | Create new forms |
| `forms:read` | View forms |
| `forms:update` | Edit forms |
| `forms:delete` | Delete forms |
| `forms:publish` | Publish/unpublish forms |
| `submissions:read` | View submissions |
| `submissions:create` | Submit to forms |
| `submissions:delete` | Delete submissions |
| `submissions:export` | Export submission data |
| `users:read` | View org members |
| `users:manage` | Add/remove/update members |
| `groups:manage` | Manage groups |
| `roles:manage` | Manage custom roles |
| `settings:manage` | Manage org settings |

---

## Global Options

These options work with most commands:

| Option | Description |
|--------|-------------|
| `-o, --org <orgId>` | Organization ID |
| `--api-url <url>` | Custom API URL |
| `--api-key <key>` | API key (instead of login) |
| `--json` | Output as JSON |
| `-h, --help` | Show help |

---

## Examples

### Onboard New Team Member

```bash
# Add user to org
netpad users add newdev@company.com -o org_xxx --role member

# Add to Engineering group
netpad groups add-member grp_engineering newdev@company.com -o org_xxx

# Give project-specific access
netpad assign user newdev@company.com project:editor -o org_xxx --scope project:proj_xxx
```

### Create Review Workflow

```bash
# Create Reviewer role
netpad roles create "Reviewer" -o org_xxx \
  --base viewer \
  --permissions "submissions:read,forms:read"

# Create Reviewers group
netpad groups create "Reviewers" -o org_xxx

# Assign role to group
netpad assign group grp_reviewers role_reviewer -o org_xxx
```

### Audit Permissions

```bash
# Check what a user can do
netpad permissions check user@example.com -o org_xxx

# List all role assignments
netpad assign list -o org_xxx --json | jq '.[] | {user, role, scope}'
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrlynn",
  "slug": "netpad",
  "displayName": "NetPad - Build forms, workflows and manage MongoDB data",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769886568656,
    "commit": "https://github.com/clawdbot/skills/commit/1876ed828e43f52aa4d7f41196ed951924f51043"
  },
  "history": []
}
```

### scripts/netpad.sh

```shell
#!/bin/bash
# NetPad API CLI Wrapper
# Requires: NETPAD_API_KEY

set -euo pipefail

BASE_URL="${NETPAD_BASE_URL:-https://www.netpad.io/api/v1}"

# Check credentials
if [[ -z "${NETPAD_API_KEY:-}" ]]; then
    echo "Error: NETPAD_API_KEY must be set" >&2
    echo "  export NETPAD_API_KEY=np_live_xxx" >&2
    exit 1
fi

# API request helper
api() {
    local method="$1"
    endpoint="$2"
    data="${3:-}"
    
    local args=(
        --silent
        --header "Authorization: Bearer ${NETPAD_API_KEY}"
        --header "Content-Type: application/json"
        -X "$method"
    )
    
    if [[ -n "$data" ]]; then
        args+=(--data "$data")
    fi
    
    curl "${args[@]}" "${BASE_URL}${endpoint}"
}

# Commands
case "${1:-help}" in
    projects)
        case "${2:-list}" in
            list)
                api GET "/projects" | jq '.data[] | {projectId, name, slug}'
                ;;
            *)
                echo "Usage: $0 projects list"
                ;;
        esac
        ;;
        
    forms)
        case "${2:-list}" in
            list)
                status="${3:-}"
                endpoint="/forms"
                [[ -n "$status" ]] && endpoint="${endpoint}?status=${status}"
                api GET "$endpoint" | jq '.data[] | {id, name, slug, status, responseCount}'
                ;;
            get)
                api GET "/forms/${3:?Form ID required}" | jq '.'
                ;;
            create)
                name="${3:?Name required}"
                project_id="${4:?Project ID required}"
                description="${5:-}"
                api POST "/forms" "{\"name\":\"$name\",\"projectId\":\"$project_id\",\"description\":\"$description\"}" | jq '.'
                ;;
            publish)
                api PATCH "/forms/${3:?Form ID required}" '{"status":"published"}' | jq '.data | {id, name, status}'
                ;;
            unpublish)
                api PATCH "/forms/${3:?Form ID required}" '{"status":"draft"}' | jq '.data | {id, name, status}'
                ;;
            delete)
                api DELETE "/forms/${3:?Form ID required}"
                echo "Form deleted"
                ;;
            add-field)
                form_id="${3:?Form ID required}"
                fpath="${4:?Field path required}"
                label="${5:?Field label required}"
                ftype="${6:-text}"
                freq="${7:-false}"
                # Get current form, add field, update
                current=$(api GET "/forms/${form_id}")
                fields=$(echo "$current" | jq ".data.fields + [{\"path\":\"$path\",\"label\":\"$label\",\"type\":\"$type\",\"required\":$required}]")
                api PATCH "/forms/${form_id}" "{\"fields\":$fields}" | jq '.data.fields[-1]'
                ;;
            *)
                echo "Usage: $0 forms [list|get|create|publish|unpublish|delete|add-field] [args]"
                echo ""
                echo "Commands:"
                echo "  list [status]              List forms (optional: draft|published)"
                echo "  get <form-id>              Get form details"
                echo "  create <name> <project-id> Create new form"
                echo "  publish <form-id>          Publish form"
                echo "  unpublish <form-id>        Unpublish form (set to draft)"
                echo "  delete <form-id>           Delete form"
                echo "  add-field <form-id> <path> <label> [type] [required]"
                ;;
        esac
        ;;
        
    submissions)
        case "${2:-list}" in
            list)
                form_id="${3:?Form ID required}"
                limit="${4:-20}"
                api GET "/forms/${form_id}/submissions?pageSize=${limit}" | jq '.data[] | {id, data, submittedAt: .metadata.submittedAt}'
                ;;
            get)
                api GET "/forms/${3:?Form ID required}/submissions/${4:?Submission ID required}" | jq '.'
                ;;
            create)
                form_id="${3:?Form ID required}"
                data="${4:?JSON data required}"
                api POST "/forms/${form_id}/submissions" "{\"data\":$data}" | jq '.'
                ;;
            delete)
                api DELETE "/forms/${3:?Form ID required}/submissions/${4:?Submission ID required}"
                echo "Submission deleted"
                ;;
            export)
                form_id="${3:?Form ID required}"
                api GET "/forms/${form_id}/submissions?pageSize=1000" | jq -r '.data[].data | @json'
                ;;
            count)
                form_id="${3:?Form ID required}"
                api GET "/forms/${form_id}/submissions" | jq '.pagination.total'
                ;;
            *)
                echo "Usage: $0 submissions [list|get|create|delete|export|count] [args]"
                echo ""
                echo "Commands:"
                echo "  list <form-id> [limit]     List submissions (default: 20)"
                echo "  get <form-id> <sub-id>     Get submission details"
                echo "  create <form-id> <json>    Submit data (JSON object)"
                echo "  delete <form-id> <sub-id>  Delete submission"
                echo "  export <form-id>           Export all submissions as JSON lines"
                echo "  count <form-id>            Get submission count"
                ;;
        esac
        ;;
        
    health)
        api GET "/health" | jq '.'
        ;;
        
    help|*)
        echo "NetPad CLI Wrapper"
        echo ""
        echo "Usage: $0 <command> [subcommand] [args]"
        echo ""
        echo "Commands:"
        echo "  projects    Manage projects"
        echo "  forms       Manage forms"
        echo "  submissions Manage form submissions"
        echo "  health      Check API health"
        echo ""
        echo "Environment:"
        echo "  NETPAD_API_KEY     API key (required)"
        echo "  NETPAD_BASE_URL    Base URL (default: https://www.netpad.io/api/v1)"
        echo ""
        echo "Examples:"
        echo "  $0 projects list"
        echo "  $0 forms list published"
        echo "  $0 forms create 'Contact Form' proj_xxx"
        echo "  $0 forms publish frm_xxx"
        echo "  $0 submissions list frm_xxx"
        echo "  $0 submissions create frm_xxx '{\"name\":\"John\",\"email\":\"john@example.com\"}'"
        echo "  $0 submissions export frm_xxx > data.jsonl"
        ;;
esac
```

