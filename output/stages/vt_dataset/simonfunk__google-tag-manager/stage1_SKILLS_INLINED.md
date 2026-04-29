---
name: google-tag-manager
description: >
  Manage Google Tag Manager containers, tags, triggers, variables, and versions via the GTM API v2.
  Use when the user wants to list, create, update, delete, or inspect GTM tags, triggers, variables,
  built-in variables, workspaces, or versions. Also use for publishing container versions, auditing
  GTM setups, creating conversion tags, setting up cross-domain tracking, or managing dataLayer events.
  Covers: "GTM", "Tag Manager", "container tag", "conversion tag", "trigger", "GTM variable",
  "publish GTM", "GTM workspace", "dataLayer", "Google Ads tag", "GA4 tag", "cross-domain tracking".
metadata:
  env:
    - GTM_ACCOUNT_ID: GTM account ID (numeric). Find at tagmanager.google.com.
    - GTM_CONTAINER_ID: GTM container ID (numeric).
    - GOOGLE_APPLICATION_CREDENTIALS: Path to service account JSON key file with Tag Manager API access.
---

# Google Tag Manager Skill

Interact with the GTM API v2 to manage containers, workspaces, tags, triggers, variables, and versions.

## Authentication

The GTM API uses OAuth2 via a Google Cloud service account.

### Setup
1. Enable **Tag Manager API** in Google Cloud Console
2. Create a service account with key (JSON)
3. Grant the service account access in GTM (Admin → User Management → add service account email)
4. Set env vars:
   - `GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json`
   - `GTM_ACCOUNT_ID=123456`
   - `GTM_CONTAINER_ID=789012`

## Script

All operations use `scripts/gtm.sh`. Run without args to see usage:

```bash
scripts/gtm.sh <command> [args...]
```

### Commands

| Command | Description |
|---------|-------------|
| `accounts` | List all GTM accounts |
| `containers [accountId]` | List containers in account |
| `workspaces` | List workspaces in container |
| `tags [workspaceId]` | List tags in workspace (default: latest) |
| `tag <tagId> [workspaceId]` | Get a specific tag |
| `create-tag <jsonFile> [workspaceId]` | Create a tag from JSON |
| `update-tag <tagId> <jsonFile> [workspaceId]` | Update a tag |
| `delete-tag <tagId> [workspaceId]` | Delete a tag |
| `triggers [workspaceId]` | List triggers |
| `trigger <triggerId> [workspaceId]` | Get a specific trigger |
| `create-trigger <jsonFile> [workspaceId]` | Create a trigger from JSON |
| `update-trigger <triggerId> <jsonFile> [workspaceId]` | Update a trigger |
| `delete-trigger <triggerId> [workspaceId]` | Delete a trigger |
| `variables [workspaceId]` | List variables |
| `variable <variableId> [workspaceId]` | Get a specific variable |
| `create-variable <jsonFile> [workspaceId]` | Create a variable from JSON |
| `update-variable <variableId> <jsonFile> [workspaceId]` | Update a variable |
| `delete-variable <variableId> [workspaceId]` | Delete a variable |
| `built-in-vars [workspaceId]` | List enabled built-in variables |
| `enable-built-in <type,...> [workspaceId]` | Enable built-in variable(s) |
| `versions` | List container version headers |
| `version <versionId>` | Get a specific version |
| `version-live` | Get the live (published) version |
| `create-version [workspaceId] [name] [notes]` | Create version from workspace |
| `publish <versionId>` | Publish a container version |

### Workspace Resolution

Most commands accept an optional `workspaceId`. If omitted, the script auto-resolves to the **Default Workspace** (the first workspace returned by the API — typically "Default Workspace").

## Common Recipes

### Create a Google Ads Conversion Tag

See `references/recipes.md` for JSON templates for:
- Google Ads Conversion Tracking tag
- GA4 Event tag
- Custom Event trigger (dataLayer)
- Cross-domain tracking linker

### Workflow: Add Tag → Create Version → Publish

```bash
# 1. Create trigger
scripts/gtm.sh create-trigger trigger.json

# 2. Create tag referencing the trigger
scripts/gtm.sh create-tag tag.json

# 3. Create version from workspace
scripts/gtm.sh create-version "" "v1.2 - Added conversion tag"

# 4. Publish
scripts/gtm.sh publish <versionId>
```

## API Reference

For full resource schemas and trigger types, see `references/api-reference.md`.

## [Additional Markdown]

### references/api-reference.md

# GTM API v2 — Quick Reference

Base URL: `https://tagmanager.googleapis.com/tagmanager/v2`

## Resource Hierarchy

```
Account
└── Container
    ├── Workspace (mutable draft)
    │   ├── Tags
    │   ├── Triggers
    │   ├── Variables
    │   ├── Built-in Variables
    │   ├── Folders
    │   ├── Templates
    │   ├── Clients (server-side)
    │   └── Zones
    ├── Versions (immutable snapshots)
    ├── Version Headers (lightweight list)
    ├── Environments (preview/staging)
    └── Destinations
```

## Path Format

All resources use path-based addressing:
- Account: `accounts/{accountId}`
- Container: `accounts/{accountId}/containers/{containerId}`
- Workspace: `accounts/{accountId}/containers/{containerId}/workspaces/{workspaceId}`
- Tag: `...workspaces/{workspaceId}/tags/{tagId}`

## Tag Resource

Key fields:
- `name` (string) — Display name
- `type` (string) — Tag type code (see below)
- `parameter[]` — Array of Parameter objects
- `firingTriggerId[]` — Trigger IDs that fire this tag
- `blockingTriggerId[]` — Trigger IDs that block this tag
- `paused` (boolean) — If true, tag won't fire
- `tagFiringOption` — `unlimited` | `oncePerEvent` | `oncePerLoad`
- `consentSettings` — Consent mode configuration

### Common Tag Types

| Type | Tag |
|------|-----|
| `awct` | Google Ads Conversion Tracking |
| `sp` | Google Ads Remarketing |
| `gclidw` | Conversion Linker |
| `gaawc` | GA4 Configuration |
| `gaawe` | GA4 Event |
| `html` | Custom HTML |
| `img` | Custom Image (pixel) |
| `flc` | Floodlight Counter |
| `fls` | Floodlight Sales |

## Trigger Resource

Key fields:
- `name` (string) — Display name
- `type` (EventType) — Trigger type
- `customEventFilter[]` — Conditions for custom events
- `filter[]` — General filter conditions
- `autoEventFilter[]` — Auto-event tracking conditions
- `eventName` — Timer event name

### Trigger Types (EventType)

| Type | Description |
|------|-------------|
| `pageview` | Page View |
| `domReady` | DOM Ready |
| `windowLoaded` | Window Loaded |
| `customEvent` | Custom Event (dataLayer) |
| `click` | All Element Clicks |
| `linkClick` | Just Links |
| `formSubmission` | Form Submission |
| `timer` | Timer |
| `scrollDepth` | Scroll Depth |
| `elementVisibility` | Element Visibility |
| `youTubeVideo` | YouTube Video |
| `historyChange` | History Change |
| `jsError` | JavaScript Error |
| `triggerGroup` | Trigger Group |

### Condition Operators

Used in `customEventFilter`, `filter`, `autoEventFilter`:

| Type | Meaning |
|------|---------|
| `equals` | Equals |
| `contains` | Contains |
| `startsWith` | Starts with |
| `endsWith` | Ends with |
| `matchRegex` | Matches regex |
| `greater` | Greater than |
| `greaterOrEquals` | Greater than or equals |
| `less` | Less than |
| `lessOrEquals` | Less than or equals |
| `cssSelector` | CSS selector match |

## Variable Resource

Key fields:
- `name` (string) — Display name
- `type` (string) — Variable type code
- `parameter[]` — Configuration parameters

### Common Variable Types

| Type | Variable |
|------|----------|
| `v` | Data Layer Variable |
| `jsm` | Custom JavaScript |
| `k` | 1st Party Cookie |
| `u` | URL |
| `c` | Constant |
| `r` | HTTP Referrer |
| `gas` | Google Analytics Settings |
| `remm` | Regex Table |
| `smm` | Lookup Table |

## Parameter Object

All tag/trigger/variable configuration uses Parameter objects:

```json
{
  "type": "TEMPLATE|INTEGER|BOOLEAN|LIST|MAP",
  "key": "parameterName",
  "value": "parameterValue",
  "list": [...],  // for LIST type
  "map": [...]    // for MAP type
}
```

## Version Workflow

1. Make changes in a **Workspace**
2. `create_version` — snapshots workspace into immutable Version, deletes workspace
3. `publish` — makes a Version the live version

## OAuth2 Scopes

| Scope | Access |
|-------|--------|
| `tagmanager.readonly` | Read-only access |
| `tagmanager.edit.containers` | Read + write tags/triggers/variables |
| `tagmanager.publish` | Publish versions |
| `tagmanager.manage.accounts` | Account management |
| `tagmanager.manage.users` | User permissions |
| `tagmanager.edit.containerversions` | Edit versions |

## Rate Limits

- 2000 requests per project per 100 seconds
- 100 requests per user per 100 seconds

### references/recipes.md

# GTM Recipes — JSON Templates

## Google Ads Conversion Tag

```json
{
  "name": "Google Ads - Registration Conversion",
  "type": "awct",
  "parameter": [
    { "type": "TEMPLATE", "key": "conversionId", "value": "AW-XXXXXXXXX" },
    { "type": "TEMPLATE", "key": "conversionLabel", "value": "XXXXXXXXXXXXX" },
    { "type": "TEMPLATE", "key": "conversionValue", "value": "" },
    { "type": "TEMPLATE", "key": "currencyCode", "value": "USD" },
    { "type": "BOOLEAN", "key": "enableConversionLinker", "value": "true" }
  ],
  "firingTriggerId": ["TRIGGER_ID"],
  "tagFiringOption": "oncePerEvent"
}
```

**Tag type codes:**
- `awct` — Google Ads Conversion Tracking
- `gclidw` — Google Ads Conversion Linker
- `gaawc` — GA4 Configuration
- `gaawe` — GA4 Event
- `html` — Custom HTML
- `img` — Custom Image

## GA4 Event Tag

```json
{
  "name": "GA4 Event - Registration",
  "type": "gaawe",
  "parameter": [
    { "type": "TEMPLATE", "key": "eventName", "value": "sign_up" },
    { "type": "TEMPLATE", "key": "measurementIdOverride", "value": "" },
    {
      "type": "LIST", "key": "eventParameters",
      "list": [
        {
          "type": "MAP", "map": [
            { "type": "TEMPLATE", "key": "name", "value": "method" },
            { "type": "TEMPLATE", "key": "value", "value": "email" }
          ]
        }
      ]
    }
  ],
  "firingTriggerId": ["TRIGGER_ID"],
  "tagFiringOption": "oncePerEvent"
}
```

## Custom Event Trigger (dataLayer)

Fires when `dataLayer.push({ event: 'registration_success' })` is called.

```json
{
  "name": "CE - registration_success",
  "type": "customEvent",
  "customEventFilter": [
    {
      "type": "equals",
      "parameter": [
        { "type": "TEMPLATE", "key": "arg0", "value": "{{_event}}" },
        { "type": "TEMPLATE", "key": "arg1", "value": "registration_success" }
      ]
    }
  ]
}
```

## Page View Trigger (specific page)

```json
{
  "name": "PV - Thank You Page",
  "type": "pageview",
  "filter": [
    {
      "type": "contains",
      "parameter": [
        { "type": "TEMPLATE", "key": "arg0", "value": "{{Page URL}}" },
        { "type": "TEMPLATE", "key": "arg1", "value": "/success" }
      ]
    }
  ]
}
```

## Conversion Linker Tag

Required for cross-domain Google Ads conversion tracking. Must fire on all pages.

```json
{
  "name": "Conversion Linker",
  "type": "gclidw",
  "parameter": [
    { "type": "BOOLEAN", "key": "enableCrossDomain", "value": "true" },
    {
      "type": "LIST", "key": "crossDomainList",
      "list": [
        { "type": "TEMPLATE", "value": "geo.creaitor.ai" },
        { "type": "TEMPLATE", "value": "app.creaitor.ai" }
      ]
    }
  ],
  "firingTriggerId": ["2147479553"],
  "tagFiringOption": "oncePerLoad"
}
```

Note: `2147479553` is the built-in "All Pages" trigger ID (present in every GTM container).

## DataLayer Variable

Extract a value from the dataLayer:

```json
{
  "name": "dlv - userId",
  "type": "v",
  "parameter": [
    { "type": "INTEGER", "key": "dataLayerVersion", "value": "2" },
    { "type": "BOOLEAN", "key": "setDefaultValue", "value": "false" },
    { "type": "TEMPLATE", "key": "name", "value": "userId" }
  ]
}
```

## Common Built-In Variable Types

Enable with `enable-built-in`:

| Type | Description |
|------|-------------|
| `pageUrl` | Full page URL |
| `pageHostname` | Page hostname |
| `pagePath` | Page path |
| `referrer` | Referrer URL |
| `event` | dataLayer event name |
| `clickElement` | Clicked element |
| `clickClasses` | Clicked element classes |
| `clickId` | Clicked element ID |
| `clickUrl` | Clicked link URL |
| `clickText` | Clicked element text |
| `formElement` | Submitted form element |
| `formId` | Submitted form ID |
| `formClasses` | Submitted form classes |
| `scrollDepthThreshold` | Scroll depth percentage |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "simonfunk",
  "slug": "google-tag-manager",
  "displayName": "Google Tag Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771277336537,
    "commit": "https://github.com/openclaw/skills/commit/9fd212e97a556c1428e2f61f83e059ecfa26ede4"
  },
  "history": []
}
```

### scripts/gtm.sh

```shell
#!/usr/bin/env bash
# Google Tag Manager API v2 CLI wrapper
# Requires: GOOGLE_APPLICATION_CREDENTIALS, GTM_ACCOUNT_ID, GTM_CONTAINER_ID
set -euo pipefail

BASE="https://tagmanager.googleapis.com/tagmanager/v2"

# --- Auth ---
get_access_token() {
  # Use gcloud if available, otherwise use service account JWT flow
  if command -v gcloud &>/dev/null; then
    gcloud auth print-access-token 2>/dev/null && return
  fi
  
  if [[ -z "${GOOGLE_APPLICATION_CREDENTIALS:-}" ]]; then
    echo "ERROR: Set GOOGLE_APPLICATION_CREDENTIALS or configure gcloud auth" >&2
    exit 1
  fi
  
  # Python JWT-based token generation for service accounts
  python3 - "$GOOGLE_APPLICATION_CREDENTIALS" <<'PYEOF'
import json, sys, time, urllib.request, urllib.parse
try:
    import jwt
except ImportError:
    print("ERROR: pip3 install PyJWT cryptography", file=sys.stderr)
    sys.exit(1)

with open(sys.argv[1]) as f:
    sa = json.load(f)

now = int(time.time())
payload = {
    "iss": sa["client_email"],
    "scope": "https://www.googleapis.com/auth/tagmanager.edit.containers https://www.googleapis.com/auth/tagmanager.publish https://www.googleapis.com/auth/tagmanager.readonly",
    "aud": "https://oauth2.googleapis.com/token",
    "iat": now,
    "exp": now + 3600
}
signed = jwt.encode(payload, sa["private_key"], algorithm="RS256")
data = urllib.parse.urlencode({
    "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
    "assertion": signed
}).encode()
req = urllib.request.Request("https://oauth2.googleapis.com/token", data=data)
resp = json.loads(urllib.request.urlopen(req).read())
print(resp["access_token"])
PYEOF
}

TOKEN=""
auth_header() {
  [[ -z "$TOKEN" ]] && TOKEN=$(get_access_token)
  echo "Authorization: Bearer $TOKEN"
}

# --- Helpers ---
ACCOUNT="${GTM_ACCOUNT_ID:?Set GTM_ACCOUNT_ID}"
CONTAINER="${GTM_CONTAINER_ID:?Set GTM_CONTAINER_ID}"
CONTAINER_PATH="accounts/$ACCOUNT/containers/$CONTAINER"

api_get() {
  curl -sf -H "$(auth_header)" "$BASE/$1"
}

api_post() {
  curl -sf -X POST -H "$(auth_header)" -H "Content-Type: application/json" ${2:+-d "$2"} "$BASE/$1"
}

api_put() {
  curl -sf -X PUT -H "$(auth_header)" -H "Content-Type: application/json" -d "$2" "$BASE/$1"
}

api_delete() {
  curl -sf -X DELETE -H "$(auth_header)" "$BASE/$1"
}

resolve_workspace() {
  local ws="${1:-}"
  if [[ -n "$ws" ]]; then
    echo "$ws"
  else
    # Auto-resolve: pick first workspace
    api_get "$CONTAINER_PATH/workspaces" | python3 -c "import json,sys; ws=json.load(sys.stdin).get('workspace',[]); print(ws[0]['workspaceId'] if ws else '')"
  fi
}

ws_path() {
  local ws
  ws=$(resolve_workspace "${1:-}")
  echo "$CONTAINER_PATH/workspaces/$ws"
}

usage() {
  cat <<EOF
Google Tag Manager API v2 CLI

Usage: $(basename "$0") <command> [args...]

Account & Container:
  accounts                          List GTM accounts
  containers [accountId]            List containers
  workspaces                        List workspaces

Tags:
  tags [workspaceId]                List all tags
  tag <tagId> [workspaceId]         Get a tag
  create-tag <json> [workspaceId]   Create a tag (json file or -)
  update-tag <tagId> <json> [wsId]  Update a tag
  delete-tag <tagId> [workspaceId]  Delete a tag

Triggers:
  triggers [workspaceId]            List all triggers
  trigger <id> [workspaceId]        Get a trigger
  create-trigger <json> [wsId]      Create a trigger
  update-trigger <id> <json> [wsId] Update a trigger
  delete-trigger <id> [wsId]        Delete a trigger

Variables:
  variables [workspaceId]           List all variables
  variable <id> [workspaceId]       Get a variable
  create-variable <json> [wsId]     Create a variable
  update-variable <id> <json> [ws]  Update a variable
  delete-variable <id> [wsId]       Delete a variable
  built-in-vars [workspaceId]       List enabled built-in variables
  enable-built-in <types> [wsId]    Enable built-in variable(s), comma-separated

Versions:
  versions                          List version headers
  version <versionId>               Get a version
  version-live                      Get live (published) version
  create-version [wsId] [name] [notes]  Create version from workspace
  publish <versionId>               Publish a version

Environment:
  GTM_ACCOUNT_ID     - GTM account ID (required)
  GTM_CONTAINER_ID   - GTM container ID (required)
  GOOGLE_APPLICATION_CREDENTIALS - Service account JSON (or use gcloud auth)
EOF
  exit 0
}

read_json() {
  # Read JSON from file path or stdin (-)
  local src="$1"
  if [[ "$src" == "-" ]]; then
    cat
  elif [[ -f "$src" ]]; then
    cat "$src"
  else
    echo "ERROR: File not found: $src" >&2
    exit 1
  fi
}

# --- Commands ---
CMD="${1:-help}"
shift || true

case "$CMD" in
  help|--help|-h) usage ;;

  # Account & Container
  accounts)
    api_get "accounts" ;;
  containers)
    local_account="${1:-$ACCOUNT}"
    api_get "accounts/$local_account/containers" ;;
  workspaces)
    api_get "$CONTAINER_PATH/workspaces" ;;

  # Tags
  tags)
    api_get "$(ws_path "${1:-}")/tags" ;;
  tag)
    api_get "$(ws_path "${2:-}")/tags/${1:?tagId required}" ;;
  create-tag)
    json=$(read_json "${1:?json file required}")
    api_post "$(ws_path "${2:-}")/tags" "$json" ;;
  update-tag)
    tag_id="${1:?tagId required}"; json=$(read_json "${2:?json file required}")
    api_put "$(ws_path "${3:-}")/tags/$tag_id" "$json" ;;
  delete-tag)
    api_delete "$(ws_path "${2:-}")/tags/${1:?tagId required}" ;;

  # Triggers
  triggers)
    api_get "$(ws_path "${1:-}")/triggers" ;;
  trigger)
    api_get "$(ws_path "${2:-}")/triggers/${1:?triggerId required}" ;;
  create-trigger)
    json=$(read_json "${1:?json file required}")
    api_post "$(ws_path "${2:-}")/triggers" "$json" ;;
  update-trigger)
    tid="${1:?triggerId required}"; json=$(read_json "${2:?json file required}")
    api_put "$(ws_path "${3:-}")/triggers/$tid" "$json" ;;
  delete-trigger)
    api_delete "$(ws_path "${2:-}")/triggers/${1:?triggerId required}" ;;

  # Variables
  variables)
    api_get "$(ws_path "${1:-}")/variables" ;;
  variable)
    api_get "$(ws_path "${2:-}")/variables/${1:?variableId required}" ;;
  create-variable)
    json=$(read_json "${1:?json file required}")
    api_post "$(ws_path "${2:-}")/variables" "$json" ;;
  update-variable)
    vid="${1:?variableId required}"; json=$(read_json "${2:?json file required}")
    api_put "$(ws_path "${3:-}")/variables/$vid" "$json" ;;
  delete-variable)
    api_delete "$(ws_path "${2:-}")/variables/${1:?variableId required}" ;;
  built-in-vars)
    api_get "$(ws_path "${1:-}")/built_in_variables" ;;
  enable-built-in)
    types="${1:?types required (comma-separated)}"
    ws=$(ws_path "${2:-}")
    # Build query params: type=X&type=Y
    params=""
    IFS=',' read -ra TYPE_ARR <<< "$types"
    for t in "${TYPE_ARR[@]}"; do
      params+="type=$t&"
    done
    api_post "$ws/built_in_variables?${params%&}" ;;

  # Versions
  versions)
    api_get "$CONTAINER_PATH/version_headers" ;;
  version)
    api_get "$CONTAINER_PATH/versions/${1:?versionId required}" ;;
  version-live)
    api_get "$CONTAINER_PATH/versions:live" ;;
  create-version)
    ws=$(ws_path "${1:-}")
    name="${2:-}"
    notes="${3:-}"
    body="{}"
    if [[ -n "$name" || -n "$notes" ]]; then
      body=$(python3 -c "import json; print(json.dumps({k:v for k,v in {'name':'$name','notes':'$notes'}.items() if v}))")
    fi
    api_post "$ws:create_version" "$body" ;;
  publish)
    api_post "$CONTAINER_PATH/versions/${1:?versionId required}:publish" ;;

  *)
    echo "Unknown command: $CMD" >&2
    echo "Run '$(basename "$0") help' for usage." >&2
    exit 1 ;;
esac
```

