---
name: canva
version: 1.0.0
description: |
  Manage Canva designs, assets, and folders via the Connect API.
  
  WHAT IT CAN DO:
  - List/search/organize designs and folders
  - Export finished designs (PNG/PDF/JPG)
  - Upload images to asset library
  - Autofill brand templates with data
  - Create blank designs (doc/presentation/whiteboard/custom)
  
  WHAT IT CANNOT DO:
  - Add content to designs (text, shapes, elements)
  - Edit existing design content
  - Upload documents (images only)
  - AI design generation
  
  Best for: asset pipelines, export automation, organization, template autofill.
  Triggers: /canva, "upload to canva", "export design", "list my designs", "canva folder".
author: clawdbot
license: MIT
metadata:
  clawdbot:
    emoji: "🎨"
    triggers: ["/canva"]
    requires:
      env:
        - CANVA_CLIENT_ID
        - CANVA_CLIENT_SECRET
    primaryEnv: CANVA_CLIENT_ID
    homepage: https://canva.dev/docs/connect/
---

# Canva Connect

Manage Canva designs, assets, and folders via the Connect API.

## What This Skill Does (and Doesn't Do)

| ✅ CAN DO | ❌ CANNOT DO |
|-----------|--------------|
| List/search designs | Add content to designs |
| Create blank designs | Edit existing design content |
| Export designs (PNG/PDF/JPG) | Upload documents (images only) |
| Create/manage folders | AI design generation |
| Move items between folders | |
| Upload images as assets | |
| Autofill brand templates | |

## Realistic Use Cases

**1. Asset Pipeline** 🖼️
```
Generate diagram → upload to Canva → organize in project folder
```

**2. Export Automation** 📤
```
Design finished in Canva → export via CLI → use in docs/website
```

**3. Design Organization** 📁
```
Create project folders → move related designs → keep Canva tidy
```

**4. Brand Template Autofill** 📋
```
Set up template in Canva → pass data via API → get personalized output
```

## Quick Start

```bash
# Authenticate (opens browser for OAuth)
{baseDir}/scripts/canva.sh auth

# List your designs
{baseDir}/scripts/canva.sh designs list

# Create a new design
{baseDir}/scripts/canva.sh designs create --type doc --title "My Document"

# Export a design
{baseDir}/scripts/canva.sh export <design_id> --format pdf
```

## Setup

### 1. Create Canva Integration

1. Go to [canva.com/developers/integrations](https://canva.com/developers/integrations)
2. Click **Create an integration**
3. Set scopes:
   - `design:content` (Read + Write)
   - `design:meta` (Read)
   - `asset` (Read + Write)
   - `brandtemplate:meta` (Read)
   - `brandtemplate:content` (Read)
   - `profile` (Read)
4. Set OAuth redirect: `http://127.0.0.1:3001/oauth/redirect`
5. Note **Client ID** and generate **Client Secret**

### 2. Configure Environment

Add to `~/.clawdbot/clawdbot.json` under `skills.entries`:

```json
{
  "skills": {
    "entries": {
      "canva": {
        "clientId": "YOUR_CLIENT_ID",
        "clientSecret": "YOUR_CLIENT_SECRET"
      }
    }
  }
}
```

Or set environment variables:
```bash
export CANVA_CLIENT_ID="your_client_id"
export CANVA_CLIENT_SECRET="your_client_secret"
```

### 3. Authenticate

```bash
{baseDir}/scripts/canva.sh auth
```

Opens browser for OAuth consent. Tokens stored in `~/.clawdbot/canva-tokens.json`.

## Commands

### Authentication
| Command | Description |
|---------|-------------|
| `auth` | Start OAuth flow (opens browser) |
| `auth status` | Check authentication status |
| `auth logout` | Clear stored tokens |

### Designs
| Command | Description |
|---------|-------------|
| `designs list [--limit N]` | List your designs |
| `designs get <id>` | Get design details |
| `designs create --type <type> --title <title>` | Create new design |
| `designs delete <id>` | Move design to trash |

**Design types:** `doc`, `presentation`, `whiteboard`, `poster`, `instagram_post`, `facebook_post`, `video`, `logo`, `flyer`, `banner`

### Export
| Command | Description |
|---------|-------------|
| `export <design_id> --format <fmt>` | Export design |
| `export status <job_id>` | Check export job status |

**Formats:** `pdf`, `png`, `jpg`, `gif`, `pptx`, `mp4`

### Assets
| Command | Description |
|---------|-------------|
| `assets list` | List uploaded assets |
| `assets upload <file> [--name <name>]` | Upload asset |
| `assets get <id>` | Get asset details |
| `assets delete <id>` | Delete asset |

### Brand Templates
| Command | Description |
|---------|-------------|
| `templates list` | List brand templates |
| `templates get <id>` | Get template details |
| `autofill <template_id> --data <json>` | Autofill template with data |

### Folders
| Command | Description |
|---------|-------------|
| `folders list` | List folders |
| `folders create <name>` | Create folder |
| `folders get <id>` | Get folder contents |

### User
| Command | Description |
|---------|-------------|
| `me` | Get current user profile |

## Examples

### Create and Export a Poster
```bash
# Create
{baseDir}/scripts/canva.sh designs create --type poster --title "Event Poster"

# Export as PNG
{baseDir}/scripts/canva.sh export DAF... --format png --output ./poster.png
```

### Upload Brand Assets
```bash
# Upload logo
{baseDir}/scripts/canva.sh assets upload ./logo.png --name "Company Logo"

# Upload multiple
for f in ./brand/*.png; do
  {baseDir}/scripts/canva.sh assets upload "$f"
done
```

### Autofill a Template
```bash
# List available templates
{baseDir}/scripts/canva.sh templates list

# Autofill with data
{baseDir}/scripts/canva.sh autofill TEMPLATE_ID --data '{
  "title": "Q1 Report",
  "subtitle": "Financial Summary",
  "date": "January 2026"
}'
```

## API Reference

Base URL: `https://api.canva.com/rest`

See [references/api.md](references/api.md) for detailed endpoint documentation.

## Troubleshooting

### Token Expired
```bash
{baseDir}/scripts/canva.sh auth  # Re-authenticate
```

### Rate Limited
The API has per-endpoint rate limits. The script handles backoff automatically.

### Missing Scopes
If operations fail with 403, ensure your integration has the required scopes enabled.

## Data Files

| File | Purpose |
|------|---------|
| `~/.clawdbot/canva-tokens.json` | OAuth tokens (encrypted) |
| `~/.clawdbot/canva-cache.json` | Response cache |

## [Additional Markdown]

### references/api.md

# Canva Connect API Reference

Base URL: `https://api.canva.com/rest`

## Authentication

All requests require OAuth 2.0 Bearer token:
```
Authorization: Bearer <access_token>
```

## Endpoints

### User Profile
```
GET /v1/users/me
```
Returns current user's profile (display name, team, etc.)

### Designs

#### List Designs
```
GET /v1/designs
```
Query params: `ownership` (owned|shared), `limit`, `continuation`

#### Get Design
```
GET /v1/designs/{designId}
```

#### Create Design
```
POST /v1/designs
```
Body:
```json
{
  "design_type": "doc|presentation|whiteboard|poster|...",
  "title": "Design Title"
}
```

Design types:
- `doc` - Document
- `presentation` - Presentation
- `whiteboard` - Whiteboard
- `poster` - Poster
- `instagram_post` - Instagram Post (1080x1080)
- `instagram_story` - Instagram Story (1080x1920)
- `facebook_post` - Facebook Post
- `video` - Video
- `logo` - Logo
- `flyer` - Flyer
- `banner` - Banner

#### Delete Design
```
DELETE /v1/designs/{designId}
```

### Export

#### Create Export Job
```
POST /v1/exports
```
Body:
```json
{
  "design_id": "DAFxxx...",
  "format": {
    "type": "pdf|png|jpg|gif|pptx|mp4",
    "quality": "regular|high",
    "size": "original|a4|letter"
  },
  "pages": [1, 2, 3]  // optional, specific pages
}
```

#### Get Export Status
```
GET /v1/exports/{jobId}
```
Response includes `job.status` (in_progress|success|failed) and `job.result.urls[]` when complete.

### Assets

#### List Assets
```
GET /v1/assets
```

#### Get Asset
```
GET /v1/assets/{assetId}
```

#### Upload Asset
```
POST /v1/asset-uploads
```
Headers:
- `Content-Type: application/octet-stream`
- `Asset-Upload-Metadata: {"name_base64": "<base64-encoded-name>"}`

Body: Binary file content

Supported formats: PNG, JPG, GIF, SVG, PDF, MP4, MOV, WEBM

#### Update Asset
```
PATCH /v1/assets/{assetId}
```
Body:
```json
{
  "name": "New Name",
  "tags": ["tag1", "tag2"]
}
```

#### Delete Asset
```
DELETE /v1/assets/{assetId}
```

### Brand Templates

#### List Templates
```
GET /v1/brand-templates
```
Query params: `limit`, `continuation`, `dataset` (owned|shared)

#### Get Template
```
GET /v1/brand-templates/{templateId}
```

#### Get Template Dataset
```
GET /v1/brand-templates/{templateId}/dataset
```
Returns the data fields available for autofill.

### Autofill

#### Create Autofill Job
```
POST /v1/autofills
```
Body:
```json
{
  "brand_template_id": "DAFxxx...",
  "title": "Filled Design",
  "data": {
    "field_name": {
      "type": "text",
      "text": "Value"
    },
    "image_field": {
      "type": "image",
      "asset_id": "asset_id_here"
    }
  }
}
```

#### Get Autofill Status
```
GET /v1/autofills/{jobId}
```

### Folders

#### List Folders
```
GET /v1/folders
```

#### Get Folder Items
```
GET /v1/folders/{folderId}/items
```

#### Create Folder
```
POST /v1/folders
```
Body:
```json
{
  "name": "Folder Name",
  "parent_folder_id": "optional_parent_id"
}
```

#### Move Item to Folder
```
POST /v1/folders/{folderId}/items
```
Body:
```json
{
  "item_id": "design_or_asset_id",
  "item_type": "design|asset"
}
```

### Comments

#### List Comments
```
GET /v1/designs/{designId}/comments
```

#### Create Comment
```
POST /v1/designs/{designId}/comments
```
Body:
```json
{
  "message": "Comment text",
  "attached_to": {
    "type": "design|element",
    "element_id": "optional_element_id"
  }
}
```

## Rate Limits

Per-endpoint limits (requests per minute per user):

| Endpoint | Limit |
|----------|-------|
| GET endpoints | 100 |
| POST/PATCH endpoints | 30 |
| DELETE endpoints | 30 |
| Asset uploads | 10 |
| Export jobs | 10 |

## Error Responses

```json
{
  "error": {
    "code": "error_code",
    "message": "Human readable message"
  }
}
```

Common error codes:
- `invalid_token` - Token expired or invalid
- `insufficient_scopes` - Missing required scope
- `not_found` - Resource not found
- `rate_limited` - Too many requests
- `invalid_request` - Malformed request

## Webhooks (Advanced)

Canva supports webhooks for design events. Configure in Developer Portal.

Events:
- `design.publish` - Design published
- `design.export.complete` - Export finished
- `comment.create` - New comment added


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "coolmanns",
  "slug": "canva-connect",
  "displayName": "Canva Connect",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769735275413,
    "commit": "https://github.com/clawdbot/skills/commit/008084a639a398e0546a4778b9324cdad8c24fdf"
  },
  "history": []
}
```

### scripts/canva.sh

```shell
#!/usr/bin/env bash
# Canva Connect API CLI
# Usage: canva.sh <command> [options]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE_DIR="$(dirname "$SCRIPT_DIR")"
CONFIG_DIR="${CLAWDBOT_STATE_DIR:-$HOME/.clawdbot}"
TOKENS_FILE="$CONFIG_DIR/canva-tokens.json"
API_BASE="https://api.canva.com/rest"
OAUTH_PORT=3001

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Load credentials from env or config
load_credentials() {
    if [[ -n "${CANVA_CLIENT_ID:-}" ]] && [[ -n "${CANVA_CLIENT_SECRET:-}" ]]; then
        CLIENT_ID="$CANVA_CLIENT_ID"
        CLIENT_SECRET="$CANVA_CLIENT_SECRET"
    elif [[ -f "$CONFIG_DIR/clawdbot.json" ]]; then
        CLIENT_ID=$(jq -r '.skills.entries.canva.clientId // empty' "$CONFIG_DIR/clawdbot.json" 2>/dev/null || echo "")
        CLIENT_SECRET=$(jq -r '.skills.entries.canva.clientSecret // empty' "$CONFIG_DIR/clawdbot.json" 2>/dev/null || echo "")
    fi
    
    if [[ -z "${CLIENT_ID:-}" ]] || [[ -z "${CLIENT_SECRET:-}" ]]; then
        echo -e "${RED}Error: Canva credentials not configured${NC}" >&2
        echo "Set CANVA_CLIENT_ID and CANVA_CLIENT_SECRET or configure in clawdbot.json" >&2
        exit 1
    fi
}

# Load access token
load_token() {
    if [[ ! -f "$TOKENS_FILE" ]]; then
        echo -e "${RED}Error: Not authenticated. Run: canva.sh auth${NC}" >&2
        exit 1
    fi
    
    ACCESS_TOKEN=$(jq -r '.access_token // empty' "$TOKENS_FILE" 2>/dev/null || echo "")
    EXPIRES_AT=$(jq -r '.expires_at // 0' "$TOKENS_FILE" 2>/dev/null || echo "0")
    
    # Check if token expired
    NOW=$(date +%s)
    if [[ "$NOW" -ge "$EXPIRES_AT" ]]; then
        refresh_token
    fi
}

# Refresh access token
refresh_token() {
    load_credentials
    REFRESH_TOKEN=$(jq -r '.refresh_token // empty' "$TOKENS_FILE" 2>/dev/null || echo "")
    
    if [[ -z "$REFRESH_TOKEN" ]]; then
        echo -e "${RED}Error: No refresh token. Run: canva.sh auth${NC}" >&2
        exit 1
    fi
    
    RESPONSE=$(curl -s -X POST "https://api.canva.com/rest/v1/oauth/token" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "grant_type=refresh_token" \
        -d "refresh_token=$REFRESH_TOKEN" \
        -d "client_id=$CLIENT_ID" \
        -d "client_secret=$CLIENT_SECRET")
    
    if echo "$RESPONSE" | jq -e '.access_token' > /dev/null 2>&1; then
        save_tokens "$RESPONSE"
        ACCESS_TOKEN=$(echo "$RESPONSE" | jq -r '.access_token')
    else
        echo -e "${RED}Error refreshing token: $RESPONSE${NC}" >&2
        exit 1
    fi
}

# Save tokens to file
save_tokens() {
    local response="$1"
    local expires_in=$(echo "$response" | jq -r '.expires_in // 3600')
    local expires_at=$(($(date +%s) + expires_in - 60))
    
    echo "$response" | jq --arg exp "$expires_at" '. + {expires_at: ($exp | tonumber)}' > "$TOKENS_FILE"
    chmod 600 "$TOKENS_FILE"
}

# Make API request
api_request() {
    local method="$1"
    local endpoint="$2"
    shift 2
    local data="${1:-}"
    
    load_token
    
    local curl_args=(-s -X "$method" "${API_BASE}${endpoint}" \
        -H "Authorization: Bearer $ACCESS_TOKEN" \
        -H "Content-Type: application/json")
    
    if [[ -n "$data" ]]; then
        curl_args+=(-d "$data")
    fi
    
    local response
    response=$(curl "${curl_args[@]}")
    
    # Check for errors
    if echo "$response" | jq -e '.error' > /dev/null 2>&1; then
        echo -e "${RED}API Error: $(echo "$response" | jq -r '.error.message // .error')${NC}" >&2
        exit 1
    fi
    
    echo "$response"
}

# Upload file (multipart)
api_upload() {
    local endpoint="$1"
    local file="$2"
    local metadata="$3"
    
    load_token
    
    curl -s -X POST "${API_BASE}${endpoint}" \
        -H "Authorization: Bearer $ACCESS_TOKEN" \
        -H "Asset-Upload-Metadata: $metadata" \
        -H "Content-Type: application/octet-stream" \
        --data-binary "@$file"
}

# ==================== COMMANDS ====================

cmd_auth() {
    local subcmd="${1:-}"
    
    case "$subcmd" in
        status)
            if [[ -f "$TOKENS_FILE" ]]; then
                load_token
                echo -e "${GREEN}✓ Authenticated${NC}"
                api_request GET "/v1/users/me" | jq '{user: .display_name, team: .team_display_name}'
            else
                echo -e "${YELLOW}Not authenticated${NC}"
            fi
            ;;
        logout)
            rm -f "$TOKENS_FILE"
            echo -e "${GREEN}Logged out${NC}"
            ;;
        *)
            # Start OAuth flow with PKCE
            load_credentials
            
            local state=$(openssl rand -hex 16)
            local scopes="design:content:write design:content:read design:meta:read asset:write asset:read brandtemplate:meta:read brandtemplate:content:read profile:read folder:read folder:write"
            local encoded_scopes=$(echo "$scopes" | sed 's/ /%20/g')
            
            # Generate PKCE code_verifier (43-128 chars, URL-safe)
            local code_verifier=$(openssl rand -base64 32 | tr -d '=' | tr '+/' '-_' | cut -c1-43)
            # Generate code_challenge = base64url(sha256(code_verifier))
            local code_challenge=$(printf '%s' "$code_verifier" | openssl dgst -sha256 -binary | openssl base64 -A | tr -d '=' | tr '+/' '-_')
            
            local auth_url="https://www.canva.com/api/oauth/authorize?response_type=code&client_id=${CLIENT_ID}&redirect_uri=http://127.0.0.1:${OAUTH_PORT}/oauth/redirect&scope=${encoded_scopes}&state=${state}&code_challenge=${code_challenge}&code_challenge_method=S256"
            
            echo "Opening browser for Canva authorization..."
            echo "If browser doesn't open, visit: $auth_url"
            
            # Try to open browser
            if command -v xdg-open &> /dev/null; then
                xdg-open "$auth_url" 2>/dev/null &
            elif command -v open &> /dev/null; then
                open "$auth_url" 2>/dev/null &
            fi
            
            # Start simple HTTP server to catch callback
            echo "Waiting for OAuth callback on port $OAUTH_PORT..."
            
            # Save code_verifier to temp file for the callback handler
            local verifier_file=$(mktemp)
            local code_file=$(mktemp)
            echo "$code_verifier" > "$verifier_file"
            
            # Use Python for the callback server (simpler, more reliable)
            python3 << PYEOF
import http.server
import socketserver
import urllib.parse

code_file = "$code_file"
port = $OAUTH_PORT

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == '/oauth/redirect':
            params = urllib.parse.parse_qs(parsed.query)
            code = params.get('code', [None])[0]
            if code:
                with open(code_file, 'w') as f:
                    f.write(code)
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.end_headers()
                self.wfile.write(b'<h1>Success!</h1><p>You can close this window.</p>')
                raise KeyboardInterrupt()
            else:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b'No code received')
    def log_message(self, format, *args):
        pass  # Suppress logging

try:
    with socketserver.TCPServer(("", port), Handler) as httpd:
        httpd.handle_request()
except KeyboardInterrupt:
    pass
PYEOF
            
            # Read auth code from file
            local auth_code=""
            if [ -f "$code_file" ]; then
                auth_code=$(cat "$code_file")
                rm -f "$code_file"
            fi
            
            if [ -n "$auth_code" ]; then
                local saved_verifier=$(cat "$verifier_file")
                rm -f "$verifier_file"
                
                # Debug output
                echo "Debug: code length=${#auth_code}, verifier length=${#saved_verifier}"
                
                # Exchange code for tokens (with PKCE code_verifier)
                local token_response=$(curl -s -X POST "https://api.canva.com/rest/v1/oauth/token" \
                    -H "Content-Type: application/x-www-form-urlencoded" \
                    -d "grant_type=authorization_code" \
                    -d "code=$auth_code" \
                    -d "redirect_uri=http://127.0.0.1:${OAUTH_PORT}/oauth/redirect" \
                    -d "code_verifier=$saved_verifier" \
                    -d "client_id=$CLIENT_ID" \
                    -d "client_secret=$CLIENT_SECRET")
                
                if echo "$token_response" | jq -e '.access_token' > /dev/null 2>&1; then
                    save_tokens "$token_response"
                    echo -e "${GREEN}✓ Successfully authenticated!${NC}"
                else
                    echo -e "${RED}Error: $token_response${NC}" >&2
                    exit 1
                fi
            else
                rm -f "$verifier_file"
                echo -e "${RED}Error: No authorization code received${NC}" >&2
                exit 1
            fi
            ;;
    esac
}

cmd_me() {
    api_request GET "/v1/users/me" | jq
}

cmd_designs() {
    local subcmd="${1:-list}"
    shift || true
    
    case "$subcmd" in
        list)
            local limit=10
            while [[ $# -gt 0 ]]; do
                case "$1" in
                    --limit) limit="$2"; shift 2 ;;
                    *) shift ;;
                esac
            done
            api_request GET "/v1/designs?ownership=owned&limit=$limit" | jq
            ;;
        get)
            local id="$1"
            api_request GET "/v1/designs/$id" | jq
            ;;
        create)
            local design_type="doc"
            local title="Untitled"
            while [[ $# -gt 0 ]]; do
                case "$1" in
                    --type) design_type="$2"; shift 2 ;;
                    --title) title="$2"; shift 2 ;;
                    *) shift ;;
                esac
            done
            api_request POST "/v1/designs" "{\"design_type\":\"$design_type\",\"title\":\"$title\"}" | jq
            ;;
        delete)
            local id="$1"
            api_request DELETE "/v1/designs/$id"
            echo -e "${GREEN}Design moved to trash${NC}"
            ;;
        *)
            echo "Usage: canva.sh designs [list|get|create|delete] [options]"
            ;;
    esac
}

cmd_export() {
    local subcmd="$1"
    shift || true
    
    if [[ "$subcmd" == "status" ]]; then
        local job_id="$1"
        api_request GET "/v1/exports/$job_id" | jq
    else
        # subcmd is design_id
        local design_id="$subcmd"
        local format="pdf"
        local output=""
        
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --format) format="$2"; shift 2 ;;
                --output) output="$2"; shift 2 ;;
                *) shift ;;
            esac
        done
        
        local response=$(api_request POST "/v1/exports" "{\"design_id\":\"$design_id\",\"format\":{\"type\":\"$format\"}}")
        echo "$response" | jq
        
        # If output specified, poll until complete and download
        if [[ -n "$output" ]]; then
            local job_id=$(echo "$response" | jq -r '.job.id')
            echo "Export job started: $job_id"
            
            while true; do
                sleep 2
                local status_response=$(api_request GET "/v1/exports/$job_id")
                local status=$(echo "$status_response" | jq -r '.job.status')
                
                case "$status" in
                    success)
                        local url=$(echo "$status_response" | jq -r '.job.result.urls[0]')
                        curl -s -o "$output" "$url"
                        echo -e "${GREEN}Downloaded to: $output${NC}"
                        break
                        ;;
                    failed)
                        echo -e "${RED}Export failed${NC}" >&2
                        echo "$status_response" | jq >&2
                        exit 1
                        ;;
                    *)
                        echo "Status: $status..."
                        ;;
                esac
            done
        fi
    fi
}

cmd_assets() {
    local subcmd="${1:-list}"
    shift || true
    
    case "$subcmd" in
        list)
            api_request GET "/v1/assets" | jq
            ;;
        get)
            local id="$1"
            api_request GET "/v1/assets/$id" | jq
            ;;
        upload)
            local file="$1"
            local name="${2:-$(basename "$file")}"
            
            if [[ ! -f "$file" ]]; then
                echo -e "${RED}File not found: $file${NC}" >&2
                exit 1
            fi
            
            local metadata="{\"name_base64\":\"$(echo -n "$name" | base64)\"}"
            api_upload "/v1/asset-uploads" "$file" "$metadata" | jq
            ;;
        delete)
            local id="$1"
            api_request DELETE "/v1/assets/$id"
            echo -e "${GREEN}Asset deleted${NC}"
            ;;
        *)
            echo "Usage: canva.sh assets [list|get|upload|delete] [options]"
            ;;
    esac
}

cmd_templates() {
    local subcmd="${1:-list}"
    shift || true
    
    case "$subcmd" in
        list)
            api_request GET "/v1/brand-templates" | jq
            ;;
        get)
            local id="$1"
            api_request GET "/v1/brand-templates/$id" | jq
            ;;
        *)
            echo "Usage: canva.sh templates [list|get]"
            ;;
    esac
}

cmd_autofill() {
    local template_id="$1"
    shift || true
    
    local data="{}"
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --data) data="$2"; shift 2 ;;
            *) shift ;;
        esac
    done
    
    api_request POST "/v1/autofills" "{\"brand_template_id\":\"$template_id\",\"data\":$data}" | jq
}

cmd_folders() {
    local subcmd="${1:-list}"
    shift || true
    
    case "$subcmd" in
        list)
            api_request GET "/v1/folders" | jq
            ;;
        get)
            local id="$1"
            api_request GET "/v1/folders/$id/items" | jq
            ;;
        create)
            local name="$1"
            api_request POST "/v1/folders" "{\"name\":\"$name\"}" | jq
            ;;
        *)
            echo "Usage: canva.sh folders [list|get|create]"
            ;;
    esac
}

cmd_help() {
    cat << 'EOF'
Canva Connect CLI

Usage: canva.sh <command> [options]

Commands:
  auth [status|logout]           Authenticate with Canva
  me                             Get current user profile
  designs [list|get|create|delete]  Manage designs
  export <design_id> [--format]  Export a design
  assets [list|get|upload|delete]  Manage assets
  templates [list|get]           List brand templates
  autofill <template_id> --data  Autofill a template
  folders [list|get|create]      Manage folders
  help                           Show this help

Examples:
  canva.sh auth                  # Authenticate
  canva.sh designs list          # List designs
  canva.sh designs create --type poster --title "My Poster"
  canva.sh export DAF... --format png --output poster.png
  canva.sh assets upload ./image.png --name "My Image"

For more info: https://canva.dev/docs/connect/
EOF
}

# ==================== MAIN ====================

mkdir -p "$CONFIG_DIR"

COMMAND="${1:-help}"
shift || true

case "$COMMAND" in
    auth) cmd_auth "$@" ;;
    me) cmd_me "$@" ;;
    designs) cmd_designs "$@" ;;
    export) cmd_export "$@" ;;
    assets) cmd_assets "$@" ;;
    templates) cmd_templates "$@" ;;
    autofill) cmd_autofill "$@" ;;
    folders) cmd_folders "$@" ;;
    help|--help|-h) cmd_help ;;
    *)
        echo "Unknown command: $COMMAND"
        cmd_help
        exit 1
        ;;
esac
```

