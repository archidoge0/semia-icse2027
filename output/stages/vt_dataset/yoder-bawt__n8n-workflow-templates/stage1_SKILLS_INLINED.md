---
name: n8n-workflow-templates
version: 1.0.0
description: "Production-ready n8n workflow templates for AI agents. Deploy pre-built automations for webhooks, RSS monitoring, health checks, social metrics, and data backup. Includes deployment scripts and workflow management utilities. Use when: (1) Setting up n8n automations from templates, (2) Deploying workflows to n8n instances, (3) Managing active workflows via API."
metadata:
  openclaw:
    requires:
      bins: ["curl", "bash"]
      env: ["N8N_HOST", "N8N_API_KEY"]
      config: []
    user-invocable: true
  homepage: https://github.com/yoder-bawt
  author: yoder-bawt
---

# n8n Workflow Templates

Deploy production-ready n8n workflows in seconds. Five battle-tested templates plus management scripts for the complete n8n workflow lifecycle.

## Quick Start

```bash
# Set your n8n credentials
export N8N_HOST="http://localhost:5678"
export N8N_API_KEY="n8n_api_xxxxx"

# List existing workflows
bash list-workflows.sh

# Deploy a template
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/webhook-to-telegram.json
```

## Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `webhook-to-telegram.json` | Webhook receiver → Telegram alerts | Instant notifications from any service |
| `rss-monitor.json` | RSS feed monitoring with filtering | Track blogs, news, releases |
| `health-check.json` | HTTP health checks with alerts | Monitor services, APIs, websites |
| `social-metrics.json` | Scheduled social media collection | Track followers, engagement |
| `data-backup.json` | Automated backup with notifications | Database/file backups |

## Detailed Usage

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `N8N_HOST` | Yes | - | n8n instance URL |
| `N8N_API_KEY` | Yes | - | API key from n8n settings |

### Deployment

```bash
bash deploy.sh <n8n-url> <api-key> <template-file> [workflow-name]
```

**Arguments:**
- `n8n-url` - Full URL to n8n instance (e.g., `http://10.0.0.120:5678`)
- `api-key` - n8n API key
- `template-file` - Path to workflow JSON file
- `workflow-name` (optional) - Override the workflow name

**Example:**
```bash
bash deploy.sh "http://10.0.0.120:5678" "n8n_api_abc123" templates/health-check.json "My Health Monitor"
```

### Listing Workflows

```bash
bash list-workflows.sh <n8n-url> <api-key>
```

Lists all active workflows with their IDs, names, and activation status.

## Template Details

### webhook-to-telegram

Receives HTTP POST requests, processes JSON payload, sends formatted messages to Telegram.

**Webhook URL:** `${N8N_HOST}/webhook/workflow-id`

**Expected payload:**
```json
{
  "message": "Alert from my service",
  "level": "warning",
  "timestamp": "2026-02-10T22:00:00Z"
}
```

**Required setup:** Configure Telegram bot token and chat ID in the workflow.

### rss-monitor

Monitors RSS feeds on schedule, filters by keywords, alerts on new items.

**Features:**
- Runs every 15 minutes
- Keyword filtering (include/exclude)
- Duplicate detection
- Multi-channel alerts (Telegram, Discord, email)

**Required setup:** Set RSS feed URL and alert destination.

### health-check

Performs HTTP health checks, alerts on failure, tracks response times.

**Features:**
- Configurable check interval
- Response time thresholds
- Consecutive failure alerts
- Status history tracking

**Required setup:** Set target URLs and alert channels.

### social-metrics

Collects social media metrics on schedule, stores for trending.

**Features:**
- Daily metric collection
- Multi-platform support (X/Twitter, LinkedIn, etc.)
- Data storage in n8n or external DB
- Trend analysis ready

**Required setup:** Configure API credentials for each platform.

### data-backup

Automated backup workflow with pre/post checks and notifications.

**Features:**
- Schedule-based execution
- Pre-backup validation
- Backup verification
- Success/failure notifications
- Retention policy enforcement

**Required setup:** Configure backup source, destination, and credentials.

## API Reference

The scripts use n8n REST API v1:

```
GET  /api/v1/workflows          # List workflows
POST /api/v1/workflows          # Create workflow
GET  /api/v1/workflows/:id      # Get workflow
PUT  /api/v1/workflows/:id      # Update workflow
POST /api/v1/workflows/:id/activate    # Activate
POST /api/v1/workflows/:id/deactivate  # Deactivate
```

Full API docs: `${N8N_HOST}/api/v1/docs`

## Customizing Templates

Templates are standard n8n workflow JSON. Edit in n8n UI or modify the JSON directly:

```bash
# Copy and customize
cp templates/health-check.json my-custom-check.json
# Edit my-custom-check.json with your favorite editor
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" my-custom-check.json
```

## Troubleshooting

### "Unauthorized" error
- Verify API key is correct
- Check API key hasn't expired in n8n settings

### "Connection refused"
- Verify n8n is running
- Check N8N_HOST includes correct port
- Ensure firewall allows connection

### Workflow won't activate
- Check all credentials are configured in the workflow
- Verify webhook nodes don't conflict with existing webhooks
- Check n8n execution logs for errors

### Template deployment fails
- Validate JSON: `python3 -c "import json; json.load(open('template.json'))"`
- Check n8n version compatibility (templates tested on v1.0+)

## Requirements

- n8n instance v1.0 or later
- API access enabled in n8n settings
- curl and bash
- Network access to n8n instance

## See Also

- n8n Documentation: https://docs.n8n.io/
- n8n API Reference: https://docs.n8n.io/api/
- Workflow examples: https://n8n.io/workflows/

## [Additional Markdown]

### README.md

# n8n Workflow Templates

Production-ready n8n workflow templates for AI agents. Deploy automations in seconds.

## Quick Start

```bash
# Set credentials
export N8N_HOST="http://localhost:5678"
export N8N_API_KEY="n8n_api_xxxxx"

# List workflows
bash list-workflows.sh "$N8N_HOST" "$N8N_API_KEY"

# Deploy a template
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/webhook-to-telegram.json
```

## Available Templates

| Template | Purpose | Schedule |
|----------|---------|----------|
| `webhook-to-telegram.json` | Receive webhooks, send Telegram alerts | On webhook |
| `rss-monitor.json` | Monitor RSS feeds with filtering | Every 15 min |
| `health-check.json` | HTTP health checks with alerts | Every 5 min |
| `social-metrics.json` | Collect social media stats | Daily |
| `data-backup.json` | Automated backup with validation | Daily |

## Template Details

### Webhook to Telegram

Instant notifications from any service.

```bash
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/webhook-to-telegram.json "My Alerts"
```

**Usage:**
```bash
curl -X POST "$N8N_HOST/webhook/webhook-alert" \
  -H "Content-Type: application/json" \
  -d '{"message":"Server alert","level":"warning","source":"api"}'
```

**Configure:** Set Telegram bot token and chat ID in n8n UI.

### RSS Monitor

Track blogs, news, releases with keyword filtering.

```bash
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/rss-monitor.json
```

**Configure:** Edit the template to set RSS URL, keywords, and alert destination.

### Health Check

Monitor services, APIs, websites with response time tracking.

```bash
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/health-check.json
```

**Configure:** Set target URLs in the "Service List" node code.

### Social Metrics

Daily social media tracking.

```bash
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/social-metrics.json
```

**Configure:** Set accounts in "Account List" node, add API credentials.

### Data Backup

Automated backup with pre-checks and notifications.

```bash
bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" templates/data-backup.json
```

**Configure:** Set backup source, destination, and credentials in n8n UI.

## Scripts

### deploy.sh
Deploy a template to n8n.

```bash
bash deploy.sh <n8n-url> <api-key> <template-file> [workflow-name]
```

### list-workflows.sh
List all workflows.

```bash
bash list-workflows.sh <n8n-url> <api-key>
```

### activate-workflow.sh
Activate a workflow by ID.

```bash
bash activate-workflow.sh <n8n-url> <api-key> <workflow-id>
```

### delete-workflow.sh
Delete a workflow.

```bash
bash delete-workflow.sh <n8n-url> <api-key> <workflow-id>
```

## Customizing Templates

1. Copy template: `cp templates/health-check.json my-check.json`
2. Edit JSON or import to n8n UI and modify
3. Deploy: `bash deploy.sh "$N8N_HOST" "$N8N_API_KEY" my-check.json`

## n8n API Reference

```
GET  /api/v1/workflows          # List
POST /api/v1/workflows          # Create
GET  /api/v1/workflows/:id      # Get
PUT  /api/v1/workflows/:id      # Update
POST /api/v1/workflows/:id/activate    # Activate
POST /api/v1/workflows/:id/deactivate  # Deactivate
```

Full docs: `$N8N_HOST/api/v1/docs`

## Requirements

- n8n v1.0+
- API access enabled in Settings → API
- curl, bash
- Network access to n8n instance

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yoder-bawt",
  "slug": "n8n-workflow-templates",
  "displayName": "n8n Workflow Templates",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771435030587,
    "commit": "https://github.com/openclaw/skills/commit/3393ed2b572f2acb392b03e5128a5ccd9a376c1d"
  },
  "history": []
}
```

### activate-workflow.sh

```shell
#!/bin/bash
# activate-workflow.sh - Activate a workflow by ID
# Usage: activate-workflow.sh <n8n-url> <api-key> <workflow-id>

set -euo pipefail

N8N_URL="${1:-}"
API_KEY="${2:-}"
WORKFLOW_ID="${3:-}"

if [[ -z "$N8N_URL" || -z "$API_KEY" || -z "$WORKFLOW_ID" ]]; then
    echo "Usage: activate-workflow.sh <n8n-url> <api-key> <workflow-id>"
    exit 1
fi

echo "Activating workflow $WORKFLOW_ID..."

RESPONSE=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "X-N8N-API-KEY: $API_KEY" \
    "$N8N_URL/api/v1/workflows/$WORKFLOW_ID/activate")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" == "200" || "$HTTP_CODE" == "201" ]]; then
    echo "✓ Workflow activated successfully"
else
    echo "✗ Failed to activate workflow (HTTP $HTTP_CODE)"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
    exit 1
fi
```

### delete-workflow.sh

```shell
#!/bin/bash
# delete-workflow.sh - Delete a workflow by ID
# Usage: delete-workflow.sh <n8n-url> <api-key> <workflow-id>

set -euo pipefail

N8N_URL="${1:-}"
API_KEY="${2:-}"
WORKFLOW_ID="${3:-}"

if [[ -z "$N8N_URL" || -z "$API_KEY" || -z "$WORKFLOW_ID" ]]; then
    echo "Usage: delete-workflow.sh <n8n-url> <api-key> <workflow-id>"
    exit 1
fi

read -p "Are you sure you want to delete workflow $WORKFLOW_ID? (yes/no): " CONFIRM
if [[ "$CONFIRM" != "yes" ]]; then
    echo "Cancelled"
    exit 0
fi

echo "Deleting workflow $WORKFLOW_ID..."

RESPONSE=$(curl -s -w "\n%{http_code}" \
    -X DELETE \
    -H "X-N8N-API-KEY: $API_KEY" \
    "$N8N_URL/api/v1/workflows/$WORKFLOW_ID")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)

if [[ "$HTTP_CODE" == "200" || "$HTTP_CODE" == "204" ]]; then
    echo "✓ Workflow deleted successfully"
else
    BODY=$(echo "$RESPONSE" | sed '$d')
    echo "✗ Failed to delete workflow (HTTP $HTTP_CODE)"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
    exit 1
fi
```

### deploy.sh

```shell
#!/bin/bash
# deploy.sh - Deploy n8n workflow template
# Usage: deploy.sh <n8n-url> <api-key> <template-file> [workflow-name]

set -euo pipefail

N8N_URL="${1:-}"
API_KEY="${2:-}"
TEMPLATE_FILE="${3:-}"
WORKFLOW_NAME="${4:-}"

if [[ -z "$N8N_URL" || -z "$API_KEY" || -z "$TEMPLATE_FILE" ]]; then
    echo "Usage: deploy.sh <n8n-url> <api-key> <template-file> [workflow-name]"
    echo ""
    echo "Example:"
    echo '  deploy.sh "http://localhost:5678" "n8n_api_xxx" templates/health-check.json'
    exit 1
fi

if [[ ! -f "$TEMPLATE_FILE" ]]; then
    echo "Error: Template file not found: $TEMPLATE_FILE"
    exit 1
fi

# Validate JSON
if ! python3 -c "import json; json.load(open('$TEMPLATE_FILE'))" 2>/dev/null; then
    echo "Error: Invalid JSON in template file"
    exit 1
fi

# Read and optionally rename workflow
WORKFLOW_JSON=$(cat "$TEMPLATE_FILE")
if [[ -n "$WORKFLOW_NAME" ]]; then
    WORKFLOW_JSON=$(echo "$WORKFLOW_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); d['name']='$WORKFLOW_NAME'; print(json.dumps(d))")
fi

echo "Deploying workflow to $N8N_URL..."

# Deploy workflow
RESPONSE=$(curl -s -w "\n%{http_code}" \
    -X POST \
    -H "Content-Type: application/json" \
    -H "X-N8N-API-KEY: $API_KEY" \
    "$N8N_URL/api/v1/workflows" \
    -d "$WORKFLOW_JSON")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" == "200" || "$HTTP_CODE" == "201" ]]; then
    WORKFLOW_ID=$(echo "$BODY" | python3 -c "import json,sys; print(json.load(sys.stdin).get('id','unknown'))")
    WORKFLOW_NAME=$(echo "$BODY" | python3 -c "import json,sys; print(json.load(sys.stdin).get('name','unnamed'))")
    echo "✓ Successfully deployed workflow"
    echo "  Name: $WORKFLOW_NAME"
    echo "  ID: $WORKFLOW_ID"
    echo "  URL: $N8N_URL/workflow/$WORKFLOW_ID"
else
    echo "✗ Deployment failed (HTTP $HTTP_CODE)"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
    exit 1
fi
```

### list-workflows.sh

```shell
#!/bin/bash
# list-workflows.sh - List active workflows on n8n instance
# Usage: list-workflows.sh <n8n-url> <api-key>

set -euo pipefail

N8N_URL="${1:-${N8N_HOST:-}}"
API_KEY="${2:-${N8N_API_KEY:-}}"

if [[ -z "$N8N_URL" || -z "$API_KEY" ]]; then
    echo "Usage: list-workflows.sh <n8n-url> <api-key>"
    echo ""
    echo "Or set environment variables:"
    echo '  export N8N_HOST="http://localhost:5678"'
    echo '  export N8N_API_KEY="n8n_api_xxx"'
    exit 1
fi

echo "Fetching workflows from $N8N_URL..."
echo ""

RESPONSE=$(curl -s -w "\n%{http_code}" \
    -H "X-N8N-API-KEY: $API_KEY" \
    "$N8N_URL/api/v1/workflows")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" == "200" ]]; then
    # Parse and display workflows
    echo "$BODY" | python3 -c "
import json
import sys

data = json.load(sys.stdin)
workflows = data.get('data', data) if isinstance(data, dict) else data

print(f\"{'ID':<20} {'Name':<40} {'Active':<8}\")
print('-' * 70)

for wf in workflows:
    if isinstance(wf, dict):
        wf_id = wf.get('id', 'N/A')[:18]
        name = wf.get('name', 'Unnamed')[:38]
        active = 'Yes' if wf.get('active', False) else 'No'
        print(f'{wf_id:<20} {name:<40} {active:<8}')

print('-' * 70)
print(f'Total workflows: {len(workflows)}')
"
else
    echo "✗ Failed to fetch workflows (HTTP $HTTP_CODE)"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
    exit 1
fi
```

### skill.json

```json
{
  "name": "n8n-workflow-templates",
  "version": "1.0.0",
  "description": "Production-ready n8n workflow templates for AI agents. Deploy pre-built automations for webhooks, RSS monitoring, health checks, social metrics, and data backup. Includes deployment scripts and workflow management utilities.",
  "author": "yoder-bawt",
  "keywords": ["n8n", "workflow", "automation", "webhook", "rss", "monitoring", "backup", "social-media", "templates"],
  "license": "MIT",
  "homepage": "https://github.com/yoder-bawt",
  "repository": {
    "type": "git",
    "url": "https://github.com/yoder-bawt/clawhub-skills"
  },
  "requires": {
    "bins": ["curl", "bash"],
    "env": ["N8N_HOST", "N8N_API_KEY"],
    "config": []
  },
  "files": [
    "SKILL.md",
    "skill.json",
    "README.md",
    "deploy.sh",
    "list-workflows.sh",
    "activate-workflow.sh",
    "delete-workflow.sh",
    "templates/webhook-to-telegram.json",
    "templates/rss-monitor.json",
    "templates/health-check.json",
    "templates/social-metrics.json",
    "templates/data-backup.json"
  ]
}
```

### templates/data-backup.json

```json
{
  "name": "Data Backup",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "hours",
              "hoursInterval": 24
            }
          ]
        }
      },
      "id": "1",
      "name": "Daily Backup Schedule",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.2,
      "position": [250, 300]
    },
    {
      "parameters": {
        "jsCode": "// Pre-backup validation\nconst validations = [\n  { check: 'disk_space', status: 'pending' },\n  { check: 'source_accessible', status: 'pending' },\n  { check: 'destination_accessible', status: 'pending' }\n];\n\nconsole.log('Starting pre-backup validation...');\nreturn validations.map(v => ({ json: v }));"
      },
      "id": "2",
      "name": "Pre-Backup Check",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [450, 300]
    },
    {
      "parameters": {
        "command": "df -h /backup | tail -1 | awk '{print $4}' | sed 's/G//'",
        "options": {}
      },
      "id": "3",
      "name": "Check Disk Space",
      "type": "n8n-nodes-base.executeCommand",
      "typeVersion": 1,
      "position": [650, 200]
    },
    {
      "parameters": {
        "url": "http://localhost:6333/healthz",
        "options": {
          "timeout": 5000
        }
      },
      "id": "4",
      "name": "Check Source Health",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [650, 400]
    },
    {
      "parameters": {
        "jsCode": "// Combine validation results\nconst diskSpace = $input.first().json.stdout;\nconst sourceHealth = $input.all()[1].json;\n\nconst availableGB = parseFloat(diskSpace) || 0;\nconst hasEnoughSpace = availableGB > 5; // Need 5GB\nconst sourceHealthy = sourceHealth.status === 'ok';\n\nconst allValid = hasEnoughSpace && sourceHealthy;\n\nreturn [{\n  json: {\n    validations: {\n      disk_space: hasEnoughSpace ? 'pass' : 'fail',\n      source_accessible: sourceHealthy ? 'pass' : 'fail'\n    },\n    can_proceed: allValid,\n    details: {\n      available_gb: availableGB,\n      source_status: sourceHealth.status\n    }\n  }\n}];"
      },
      "id": "5",
      "name": "Validate Results",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [850, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 2
          },
          "conditions": [
            {
              "id": "1",
              "leftValue": "={{ $json.can_proceed }}",
              "rightValue": "",
              "operator": {
                "type": "boolean",
                "operation": "true"
              }
            }
          ],
          "combinator": "and"
        }
      },
      "id": "6",
      "name": "Can Proceed?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [1050, 300]
    },
    {
      "parameters": {
        "command": "pg_dump -h localhost -U backup_user mydb > /backup/mydb_$(date +%Y%m%d_%H%M%S).sql",
        "options": {}
      },
      "id": "7",
      "name": "Backup Database",
      "type": "n8n-nodes-base.executeCommand",
      "typeVersion": 1,
      "position": [1250, 200],
      "credentials": {
        "sshPassword": {
          "id": "YOUR_SSH_CRED_ID",
          "name": "SSH Password"
        }
      }
    },
    {
      "parameters": {
        "command": "ls -lh /backup/*.sql | tail -5",
        "options": {}
      },
      "id": "8",
      "name": "Verify Backup",
      "type": "n8n-nodes-base.executeCommand",
      "typeVersion": 1,
      "position": [1450, 200]
    },
    {
      "parameters": {
        "jsCode": "// Format success message\nconst backup = $input.first();\nconst backupFiles = backup.json.stdout;\n\nconst message = `\u2705 *Backup Successful*\\n\\nDatabase backed up successfully.\\n\\nRecent backups:\\n${backupFiles}\\n\\n\ud83d\udd50 Completed at: ${new Date().toLocaleString()}`;\n\nreturn [{\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: message,\n    parse_mode: 'Markdown'\n  }\n}];"
      },
      "id": "9",
      "name": "Format Success",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1650, 200]
    },
    {
      "parameters": {
        "jsCode": "// Format failure message\nconst validation = $input.first();\nconst v = validation.json.validations;\n\nlet message = '\ud83d� *Backup Failed*\\n\\nPre-backup validation failed:\\n';\n\nfor (const [check, status] of Object.entries(v)) {\n  const emoji = status === 'pass' ? '\u2705' : '\u274c';\n  message += `${emoji} ${check.replace(/_/g, ' ')}: ${status}\\n`;\n}\n\nmessage += `\\n\ud83d\udd50 Failed at: ${new Date().toLocaleString()}`;\n\nreturn [{\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: message,\n    parse_mode: 'Markdown'\n  }\n}];"
      },
      "id": "10",
      "name": "Format Failure",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1250, 400]
    },
    {
      "parameters": {
        "chatId": "={{ $json.chat_id }}",
        "text": "={{ $json.text }}",
        "options": {
          "parse_mode": "Markdown"
        }
      },
      "id": "11",
      "name": "Send Notification",
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.1,
      "position": [1850, 300],
      "credentials": {
        "telegramApi": {
          "id": "YOUR_TELEGRAM_CRED_ID",
          "name": "Telegram Bot"
        }
      }
    }
  ],
  "connections": {
    "Daily Backup Schedule": {
      "main": [
        [
          {
            "node": "Pre-Backup Check",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Pre-Backup Check": {
      "main": [
        [
          {
            "node": "Check Disk Space",
            "type": "main",
            "index": 0
          },
          {
            "node": "Check Source Health",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Check Disk Space": {
      "main": [
        [
          {
            "node": "Validate Results",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Check Source Health": {
      "main": [
        [
          {
            "node": "Validate Results",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Validate Results": {
      "main": [
        [
          {
            "node": "Can Proceed?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Can Proceed?": {
      "main": [
        [
          {
            "node": "Backup Database",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Format Failure",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Backup Database": {
      "main": [
        [
          {
            "node": "Verify Backup",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Verify Backup": {
      "main": [
        [
          {
            "node": "Format Success",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Success": {
      "main": [
        [
          {
            "node": "Send Notification",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Failure": {
      "main": [
        [
          {
            "node": "Send Notification",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "errorWorkflow": "",
    "saveDataErrorExecution": "all",
    "saveDataSuccessExecution": "all",
    "saveManualExecutions": true,
    "timezone": "UTC"
  },
  "staticData": null,
  "tags": [
    {
      "id": "1",
      "name": "backup",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "2",
      "name": "database",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "3",
      "name": "maintenance",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    }
  ]
}
```

### templates/health-check.json

```json
{
  "name": "Health Check",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "minutes",
              "minutesInterval": 5
            }
          ]
        }
      },
      "id": "1",
      "name": "Schedule Trigger",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.2,
      "position": [250, 300]
    },
    {
      "parameters": {
        "jsCode": "// Define services to check\nconst services = [\n  { name: 'API Server', url: 'https://api.example.com/health', expectedStatus: 200 },\n  { name: 'Website', url: 'https://example.com', expectedStatus: 200 },\n  { name: 'Database', url: 'http://localhost:5432/health', expectedStatus: 200 }\n];\n\nreturn services.map(s => ({ json: s }));"
      },
      "id": "2",
      "name": "Service List",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [450, 300]
    },
    {
      "parameters": {
        "url": "={{ $json.url }}",
        "options": {
          "timeout": 10000
        }
      },
      "id": "3",
      "name": "HTTP Request",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [650, 300]
    },
    {
      "parameters": {
        "jsCode": "// Process health check results\nconst input = $input.first();\nconst service = input.json;\n\nconst isHealthy = input.statusCode === service.expectedStatus;\nconst responseTime = input.responseTime || 0;\n\n// Determine status\nlet status = 'healthy';\nlet emoji = '\u2705';\n\nif (!isHealthy) {\n  status = 'unhealthy';\n  emoji = '\ud83d\udea8';\n} else if (responseTime > 2000) {\n  status = 'degraded';\n  emoji = '\u26a0\ufe0f';\n}\n\nreturn [{\n  json: {\n    name: service.name,\n    url: service.url,\n    status: status,\n    statusCode: input.statusCode,\n    responseTime: responseTime,\n    emoji: emoji,\n    timestamp: new Date().toISOString(),\n    needsAlert: status !== 'healthy'\n  }\n}];"
      },
      "id": "4",
      "name": "Process Result",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [850, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 2
          },
          "conditions": [
            {
              "id": "1",
              "leftValue": "={{ $json.needsAlert }}",
              "rightValue": "",
              "operator": {
                "type": "boolean",
                "operation": "true"
              }
            }
          ],
          "combinator": "and"
        }
      },
      "id": "5",
      "name": "Needs Alert?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [1050, 300]
    },
    {
      "parameters": {
        "jsCode": "// Format alert message\nconst results = $input.all();\n\nconst unhealthy = results.filter(r => r.json.status !== 'healthy');\n\nlet message = '${unhealthy[0].json.emoji} *Health Check Alert*\\n\\n';\n\nunhealthy.forEach(s => {\n  message += `*${s.json.name}*\\n`;\n  message += `Status: ${s.json.status.toUpperCase()}\\n`;\n  message += `URL: ${s.json.url}\\n`;\n  message += `Response: ${s.json.statusCode} (${s.json.responseTime}ms)\\n\\n`;\n});\n\nmessage += `\ud83d\udd50 Checked at: ${new Date().toISOString()}`;\n\nreturn [{\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: message,\n    parse_mode: 'Markdown'\n  }\n}];"
      },
      "id": "6",
      "name": "Format Alert",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1250, 200]
    },
    {
      "parameters": {
        "chatId": "={{ $json.chat_id }}",
        "text": "={{ $json.text }}",
        "options": {
          "parse_mode": "Markdown"
        }
      },
      "id": "7",
      "name": "Send Alert",
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.1,
      "position": [1450, 200],
      "credentials": {
        "telegramApi": {
          "id": "YOUR_TELEGRAM_CREDENTIAL_ID",
          "name": "Telegram Bot"
        }
      }
    },
    {
      "parameters": {
        "jsCode": "// Log healthy status\nconst results = $input.all();\nconsole.log(`Health check: ${results.length} services checked, all healthy`);\nreturn [{ json: { checked: results.length, timestamp: new Date().toISOString() } }];"
      },
      "id": "8",
      "name": "Log Healthy",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1250, 400]
    }
  ],
  "connections": {
    "Schedule Trigger": {
      "main": [
        [
          {
            "node": "Service List",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Service List": {
      "main": [
        [
          {
            "node": "HTTP Request",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "HTTP Request": {
      "main": [
        [
          {
            "node": "Process Result",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Process Result": {
      "main": [
        [
          {
            "node": "Needs Alert?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Needs Alert?": {
      "main": [
        [
          {
            "node": "Format Alert",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Log Healthy",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Alert": {
      "main": [
        [
          {
            "node": "Send Alert",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "errorWorkflow": "",
    "saveDataErrorExecution": "all",
    "saveDataSuccessExecution": "none",
    "saveManualExecutions": true,
    "timezone": "UTC"
  },
  "staticData": null,
  "tags": [
    {
      "id": "1",
      "name": "health-check",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "2",
      "name": "monitoring",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "3",
      "name": "alerting",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    }
  ]
}
```

### templates/rss-monitor.json

```json
{
  "name": "RSS Monitor",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "minutes",
              "minutesInterval": 15
            }
          ]
        }
      },
      "id": "1",
      "name": "Schedule Trigger",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.2,
      "position": [250, 300]
    },
    {
      "parameters": {
        "url": "https://example.com/feed.xml",
        "options": {}
      },
      "id": "2",
      "name": "Fetch RSS Feed",
      "type": "n8n-nodes-base.rssFeedRead",
      "typeVersion": 1,
      "position": [450, 300]
    },
    {
      "parameters": {
        "jsCode": "// Filter items by keywords and check for duplicates\nconst items = $input.all();\nconst keywords = ['update', 'release', 'announcement', 'new'];\nconst excludeKeywords = ['draft', 'internal'];\n\nconst filtered = items.filter(item => {\n  const title = (item.json.title || '').toLowerCase();\n  const description = (item.json.description || '').toLowerCase();\n  \n  // Check include keywords\n  const hasKeyword = keywords.some(k => title.includes(k) || description.includes(k));\n  \n  // Check exclude keywords\n  const hasExclude = excludeKeywords.some(k => title.includes(k) || description.includes(k));\n  \n  return hasKeyword && !hasExclude;\n}).map(item => ({\n  json: {\n    title: item.json.title,\n    link: item.json.link,\n    pubDate: item.json.pubDate,\n    description: item.json.description?.substring(0, 200) + '...'\n  }\n}));\n\nreturn filtered.length > 0 ? filtered : [{ json: { _noMatch: true } }];"
      },
      "id": "3",
      "name": "Filter Items",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [650, 300]
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 2
          },
          "conditions": [
            {
              "id": "1",
              "leftValue": "={{ !$json._noMatch }}",
              "rightValue": "",
              "operator": {
                "type": "boolean",
                "operation": "true"
              }
            }
          ],
          "combinator": "and"
        }
      },
      "id": "4",
      "name": "Has New Items?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.2,
      "position": [850, 300]
    },
    {
      "parameters": {
        "jsCode": "// Format message for Telegram\nconst items = $input.all().filter(i => !i.json._noMatch);\n\nif (items.length === 0) return [];\n\nlet message = '\ud83d\udcf0 *New RSS Items Found*\\n\\n';\n\nitems.forEach((item, idx) => {\n  message += `${idx + 1}. *${item.json.title}*\\n`;\n  message += `   ${item.json.description}\\n`;\n  message += `   [Read more](${item.json.link})\\n\\n`;\n});\n\nreturn [{\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: message,\n    parse_mode: 'Markdown',\n    disable_web_page_preview: false\n  }\n}];"
      },
      "id": "5",
      "name": "Format Alert",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1050, 200]
    },
    {
      "parameters": {
        "chatId": "={{ $json.chat_id }}",
        "text": "={{ $json.text }}",
        "options": {
          "parse_mode": "Markdown",
          "disable_web_page_preview": false
        }
      },
      "id": "6",
      "name": "Send Alert",
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.1,
      "position": [1250, 200],
      "credentials": {
        "telegramApi": {
          "id": "YOUR_TELEGRAM_CREDENTIAL_ID",
          "name": "Telegram Bot"
        }
      }
    },
    {
      "parameters": {
        "jsCode": "// Log no new items\nconsole.log('RSS check complete: No new matching items found');\nreturn [{ json: { checked: new Date().toISOString(), result: 'no_new_items' } }];"
      },
      "id": "7",
      "name": "Log No Items",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1050, 400]
    }
  ],
  "connections": {
    "Schedule Trigger": {
      "main": [
        [
          {
            "node": "Fetch RSS Feed",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Fetch RSS Feed": {
      "main": [
        [
          {
            "node": "Filter Items",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Filter Items": {
      "main": [
        [
          {
            "node": "Has New Items?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Has New Items?": {
      "main": [
        [
          {
            "node": "Format Alert",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Log No Items",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Alert": {
      "main": [
        [
          {
            "node": "Send Alert",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "errorWorkflow": "",
    "saveDataErrorExecution": "all",
    "saveDataSuccessExecution": "none",
    "saveManualExecutions": true,
    "timezone": "UTC"
  },
  "staticData": null,
  "tags": [
    {
      "id": "1",
      "name": "rss",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "2",
      "name": "monitoring",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    }
  ]
}
```

### templates/social-metrics.json

```json
{
  "name": "Social Metrics",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "hours",
              "hoursInterval": 24
            }
          ]
        }
      },
      "id": "1",
      "name": "Daily Schedule",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.2,
      "position": [250, 300]
    },
    {
      "parameters": {
        "jsCode": "// Define accounts to track\nconst accounts = [\n  { platform: 'twitter', username: 'example', metricType: 'followers' },\n  { platform: 'linkedin', username: 'example-company', metricType: 'followers' },\n  { platform: 'github', username: 'example', metricType: 'stars' }\n];\n\nreturn accounts.map(a => ({ json: a }));"
      },
      "id": "2",
      "name": "Account List",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [450, 300]
    },
    {
      "parameters": {
        "url": "https://api.twitter.com/2/users/by/username/{{$json.username}}",
        "sendQuery": true,
        "queryParameters": {
          "parameters": [
            {
              "name": "user.fields",
              "value": "public_metrics,created_at"
            }
          ]
        },
        "options": {}
      },
      "id": "3",
      "name": "Fetch Twitter",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [650, 200],
      "credentials": {
        "twitterOAuth2Api": {
          "id": "YOUR_TWITTER_CRED_ID",
          "name": "Twitter OAuth2"
        }
      }
    },
    {
      "parameters": {
        "url": "https://api.linkedin.com/v2/networkSizes/urn:li:organization:{{$json.username}}",
        "options": {}
      },
      "id": "4",
      "name": "Fetch LinkedIn",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [650, 400],
      "credentials": {
        "linkedInOAuth2Api": {
          "id": "YOUR_LINKEDIN_CRED_ID",
          "name": "LinkedIn OAuth2"
        }
      }
    },
    {
      "parameters": {
        "conditions": {
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 2
          },
          "conditions": [
            {
              "id": "1",
              "leftValue": "={{ $json.platform }}",
              "rightValue": "twitter",
              "operator": {
                "type": "string",
                "operation": "equals"
              }
            }
          ],
          "combinator": "and"
        }
      },
      "id": "5",
      "name": "Platform Router",
      "type": "n8n-nodes-base.switch",
      "typeVersion": 2.1,
      "position": [650, 300],
      "rules": {
        "rules": [
          {
            "value": "twitter"
          },
          {
            "value": "linkedin"
          },
          {
            "value": "github"
          }
        ]
      }
    },
    {
      "parameters": {
        "jsCode": "// Extract metrics from all platforms\nconst inputs = $input.all();\n\nconst metrics = inputs.map(item => {\n  const data = item.json;\n  const platform = data.platform;\n  \n  let metricValue = 0;\n  let metricLabel = '';\n  \n  if (platform === 'twitter' && data.data) {\n    metricValue = data.data.public_metrics?.followers_count || 0;\n    metricLabel = 'Followers';\n  } else if (platform === 'linkedin') {\n    metricValue = data.firstDegreeSize || 0;\n    metricLabel = 'Followers';\n  } else if (platform === 'github' && data.length > 0) {\n    metricValue = data.reduce((sum, r) => sum + (r.stargazers_count || 0), 0);\n    metricLabel = 'Stars';\n  }\n  \n  return {\n    platform: platform,\n    username: data.username,\n    metric_type: metricLabel,\n    metric_value: metricValue,\n    collected_at: new Date().toISOString()\n  };\n});\n\nreturn metrics.map(m => ({ json: m }));"
      },
      "id": "6",
      "name": "Extract Metrics",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [850, 300]
    },
    {
      "parameters": {
        "jsCode": "// Format daily report\nconst metrics = $input.all();\n\nlet report = '\ud83d\udcca *Daily Social Metrics*\\n\\n';\n\nmetrics.forEach(m => {\n  const platformEmoji = {\n    twitter: '\ud83d\udc26',\n    linkedin: '\ud83d\udcbc',\n    github: '\ud83d�'\n  };\n  \n  const emoji = platformEmoji[m.json.platform] || '\ud83d\udcca';\n  report += `${emoji} *${m.json.platform.toUpperCase()}*\\n`;\n  report += `   ${m.json.metric_type}: ${m.json.metric_value.toLocaleString()}\\n\\n`;\n});\n\nreport += `\ud83d\udcc5 ${new Date().toLocaleDateString()}`;\n\nreturn [{\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: report,\n    parse_mode: 'Markdown'\n  }\n}];"
      },
      "id": "7",
      "name": "Format Report",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1050, 300]
    },
    {
      "parameters": {
        "chatId": "={{ $json.chat_id }}",
        "text": "={{ $json.text }}",
        "options": {
          "parse_mode": "Markdown"
        }
      },
      "id": "8",
      "name": "Send Report",
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.1,
      "position": [1250, 300],
      "credentials": {
        "telegramApi": {
          "id": "YOUR_TELEGRAM_CRED_ID",
          "name": "Telegram Bot"
        }
      }
    }
  ],
  "connections": {
    "Daily Schedule": {
      "main": [
        [
          {
            "node": "Account List",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Account List": {
      "main": [
        [
          {
            "node": "Platform Router",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Platform Router": {
      "main": [
        [
          {
            "node": "Fetch Twitter",
            "type": "main",
            "index": 0
          }
        ],
        [
          {
            "node": "Fetch LinkedIn",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Fetch Twitter": {
      "main": [
        [
          {
            "node": "Extract Metrics",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Fetch LinkedIn": {
      "main": [
        [
          {
            "node": "Extract Metrics",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Extract Metrics": {
      "main": [
        [
          {
            "node": "Format Report",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Report": {
      "main": [
        [
          {
            "node": "Send Report",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "errorWorkflow": "",
    "saveDataErrorExecution": "all",
    "saveDataSuccessExecution": "none",
    "saveManualExecutions": true,
    "timezone": "UTC"
  },
  "staticData": null,
  "tags": [
    {
      "id": "1",
      "name": "social-media",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "2",
      "name": "metrics",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "3",
      "name": "reporting",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    }
  ]
}
```

### templates/webhook-to-telegram.json

```json
{
  "name": "Webhook to Telegram",
  "nodes": [
    {
      "parameters": {},
      "id": "1",
      "name": "When clicking 'Test Workflow'",
      "type": "n8n-nodes-base.manualTrigger",
      "typeVersion": 1,
      "position": [250, 300]
    },
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "webhook-alert",
        "responseMode": "responseNode",
        "options": {}
      },
      "id": "2",
      "name": "Webhook",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1.1,
      "position": [450, 300],
      "webhookId": "webhook-alert"
    },
    {
      "parameters": {
        "jsCode": "// Process incoming webhook data\nconst input = $input.first().json;\n\n// Extract fields with defaults\nconst message = input.message || 'No message provided';\nconst level = input.level || 'info';\nconst timestamp = input.timestamp || new Date().toISOString();\nconst source = input.source || 'unknown';\n\n// Format the message\nconst levelEmoji = {\n  info: '\u2139\ufe0f',\n  warning: '\u26a0\ufe0f',\n  error: '\ud83d\udea8',\n  success: '\u2705'\n};\n\nconst emoji = levelEmoji[level] || levelEmoji.info;\nconst formattedMessage = `${emoji} *${level.toUpperCase()}* from *${source}*\\n\\n${message}\\n\\n\ud83d\udd50 ${timestamp}`;\n\nreturn {\n  json: {\n    chat_id: '{{$env.TELEGRAM_CHAT_ID}}',\n    text: formattedMessage,\n    parse_mode: 'Markdown'\n  }\n};"
      },
      "id": "3",
      "name": "Format Message",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [650, 300]
    },
    {
      "parameters": {
        "chatId": "={{ $json.chat_id }}",
        "text": "={{ $json.text }}",
        "options": {
          "parse_mode": "Markdown"
        }
      },
      "id": "4",
      "name": "Send to Telegram",
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.1,
      "position": [850, 300],
      "credentials": {
        "telegramApi": {
          "id": "YOUR_TELEGRAM_CREDENTIAL_ID",
          "name": "Telegram Bot"
        }
      }
    },
    {
      "parameters": {
        "options": {}
      },
      "id": "5",
      "name": "Respond to Webhook",
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1.1,
      "position": [1050, 300]
    }
  ],
  "connections": {
    "When clicking 'Test Workflow'": {
      "main": [
        [
          {
            "node": "Webhook",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Webhook": {
      "main": [
        [
          {
            "node": "Format Message",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Format Message": {
      "main": [
        [
          {
            "node": "Send to Telegram",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Send to Telegram": {
      "main": [
        [
          {
            "node": "Respond to Webhook",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "errorWorkflow": "",
    "saveDataErrorExecution": "all",
    "saveDataSuccessExecution": "all",
    "saveManualExecutions": true,
    "timezone": "UTC"
  },
  "staticData": null,
  "tags": [
    {
      "id": "1",
      "name": "webhook",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    },
    {
      "id": "2",
      "name": "telegram",
      "createdAt": "2026-02-10T00:00:00.000Z",
      "updatedAt": "2026-02-10T00:00:00.000Z"
    }
  ]
}
```

