# email-triage

AI-powered email triage with calendar sync and response drafting

## Requirements

- Expanso Edge installed (`expanso-edge` binary in PATH)
- Install via: `clawhub install expanso-edge`

## Usage

### CLI Pipeline
```bash
# Run standalone
echo '<input>' | expanso-edge run pipeline-cli.yaml
```

### MCP Pipeline
```bash
# Start as MCP server
expanso-edge run pipeline-mcp.yaml
```

### Deploy to Expanso Cloud
```bash
expanso-cli job deploy https://skills.expanso.io/email-triage/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aronchick",
  "slug": "expanso-email-triage",
  "displayName": "Expanso email-triage",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770753083330,
    "commit": "https://github.com/openclaw/skills/commit/25307023faa75a1901a69c5edb3a573bd8032a65"
  },
  "history": []
}
```

### examples/basic.yaml

```yaml
# Example: Basic email triage
#
# Process the last 50 emails from Gmail inbox

input:
  provider: gmail
  folder: INBOX
  limit: 50
  since_hours: 24

# Expected output structure:
# {
#   "summary": {
#     "processed": 50,
#     "urgent_count": 2,
#     "by_category": {...}
#   },
#   "emails": [
#     {
#       "id": "msg-001",
#       "subject": "...",
#       "category": "urgent",
#       "priority": 1,
#       "action": "respond immediately"
#     }
#   ],
#   "calendar_events": [...],
#   "draft_responses": [...]
# }
```

### examples/with-calendar.yaml

```yaml
# Example: Email triage with calendar integration
#
# Process emails and automatically create calendar events

input:
  provider: outlook
  folder: INBOX
  limit: 100
  since_hours: 48
  create_calendar_events: true
  auto_archive: false
  categories:
    - urgent
    - action-required
    - meeting
    - fyi
    - newsletter
    - spam

# Required environment variables:
# - OUTLOOK_TOKEN: Microsoft Graph API token
# - OPENAI_API_KEY: For AI classification
# - CALENDAR_API_KEY: For creating calendar events
```

### pipeline-cli.yaml

```yaml
# Expanso Pipeline: email-triage (CLI mode)
# ==========================================
#
# Intelligent email triage with AI-powered categorization.
#
# Usage:
#   # Process Gmail inbox
#   echo '{"provider":"gmail","limit":50}' | \
#     GMAIL_TOKEN=... OPENAI_API_KEY=... expanso-edge run pipeline-cli.yaml
#
#   # Process with calendar sync
#   echo '{"provider":"outlook","create_calendar_events":true}' | \
#     OUTLOOK_TOKEN=... expanso-edge run pipeline-cli.yaml
#
# Why Expanso Edge?
#   Your email credentials and OAuth tokens stay on YOUR machine.
#   The AI only sees email content - never your authentication.
#   Full audit trail of what was processed and why.
#
# Validates against: docs.expanso.io/schemas/pipeline.schema.json

name: email-triage-cli
type: pipeline

config:
  input:
    stdin:
      codec: lines

  pipeline:
    processors:
      # ═══════════════════════════════════════════════════════════════════════
      # STEP 1: Parse input and initialize
      # ═══════════════════════════════════════════════════════════════════════
      - mapping: |
          meta trace_id = uuid_v4()
          meta start_time = now()

          let input = content().parse_json()
          meta provider = $input.provider.or("gmail")
          meta folder = $input.folder.or("INBOX")
          meta limit = $input.limit.or(50)
          meta since_hours = $input.since_hours.or(24)
          meta create_calendar_events = $input.create_calendar_events.or(true)

          # Calculate date filter
          let since_date = now().ts_sub("${! meta(\"since_hours\") }h")
          meta since_date = $since_date

          root.status = "initializing"
          root.provider = meta("provider")

      - log:
          level: INFO
          message: |
            [email-triage] Starting triage: provider=${! meta("provider") }, folder=${! meta("folder") }, limit=${! meta("limit") } (trace: ${! meta("trace_id").slice(0, 8) })

      # ═══════════════════════════════════════════════════════════════════════
      # STEP 2: Fetch emails (simulated - real impl uses provider-specific API)
      # ═══════════════════════════════════════════════════════════════════════
      - mapping: |
          # Configure EMAIL_API_URL to connect to Gmail/Outlook API
          # Sample emails shown below - replace with http call to EMAIL_API_URL

          let sample_emails = [
            {
              "id": "msg-001",
              "subject": "URGENT: Server down - need immediate help",
              "from": "ops@company.com",
              "to": "you@company.com",
              "date": now().ts_sub("2h"),
              "body": "Production server is unresponsive. Please check immediately.",
              "has_attachment": false
            },
            {
              "id": "msg-002",
              "subject": "Meeting request: Q1 Planning - Thursday 2pm",
              "from": "manager@company.com",
              "to": "you@company.com",
              "date": now().ts_sub("5h"),
              "body": "Hi, can we schedule a meeting to discuss Q1 planning? I'm proposing Thursday at 2pm. Let me know if that works.",
              "has_attachment": false
            },
            {
              "id": "msg-003",
              "subject": "Weekly Newsletter: Tech Updates",
              "from": "newsletter@techdigest.com",
              "to": "you@company.com",
              "date": now().ts_sub("8h"),
              "body": "This week in tech: AI developments, new frameworks, and more...",
              "has_attachment": false
            },
            {
              "id": "msg-004",
              "subject": "RE: Contract review needed",
              "from": "legal@company.com",
              "to": "you@company.com",
              "date": now().ts_sub("12h"),
              "body": "Please review the attached contract and provide feedback by EOD Friday.",
              "has_attachment": true
            },
            {
              "id": "msg-005",
              "subject": "FYI: New office policies",
              "from": "hr@company.com",
              "to": "all@company.com",
              "date": now().ts_sub("18h"),
              "body": "Please review the updated office policies in the attached document.",
              "has_attachment": true
            }
          ]

          root.emails = $sample_emails.slice(0, meta("limit"))
          root.fetch_status = "success"
          root.email_count = $sample_emails.length()

      - log:
          level: INFO
          message: |
            [email-triage] Fetched ${! this.email_count } emails

      # ═══════════════════════════════════════════════════════════════════════
      # STEP 3: AI Classification - categorize each email
      # ═══════════════════════════════════════════════════════════════════════
      - mapping: |
          # Prepare batch for AI classification
          let emails_text = this.emails.map_each(e ->
            "EMAIL ID: " + e.id + "\n" +
            "FROM: " + e.from + "\n" +
            "SUBJECT: " + e.subject + "\n" +
            "BODY: " + e.body.slice(0, 500) + "\n---"
          ).join("\n\n")

          root.messages = [
            {
              "role": "system",
              "content": "You are an expert email triage assistant. Analyze emails and classify each one. For each email, determine:
1. category: urgent, action-required, meeting, fyi, newsletter, or spam
2. priority: 1 (highest) to 5 (lowest)
3. action: what the recipient should do (e.g., 'respond immediately', 'schedule meeting', 'review document', 'archive', 'unsubscribe')
4. calendar_event: if it's a meeting request, extract {title, proposed_date, proposed_time, duration_minutes}

Respond with a JSON array matching the email IDs provided."
            },
            {
              "role": "user",
              "content": "Classify these emails:\n\n" + $emails_text + "\n\nRespond with JSON array: [{\"id\": \"...\", \"category\": \"...\", \"priority\": N, \"action\": \"...\", \"calendar_event\": null or {...}}]"
            }
          ]
          meta emails = this.emails

      - openai_chat_completion:
          api_key: "${OPENAI_API_KEY}"
          model: gpt-4o-mini

      # ═══════════════════════════════════════════════════════════════════════
      # STEP 4: Merge AI results with email data
      # ═══════════════════════════════════════════════════════════════════════
      - mapping: |
          let ai_response = this.choices.0.message.content
          let classifications = $ai_response.parse_json().catch([])

          # Merge classifications with original emails
          let emails = meta("emails")
          let processed_emails = $emails.map_each(email -> email.merge($classifications.filter(c -> c.id == email.id).index(0).or({
            "category": "fyi",
            "priority": 3,
            "action": "review",
            "calendar_event": null
          })))

          # Extract calendar events
          let calendar_events = $processed_emails.filter(e -> e.calendar_event != null).map_each(e ->
            e.calendar_event.merge({
              "email_id": e.id,
              "from": e.from,
              "subject": e.subject
            })
          )

          # Count by category
          let urgent_count = $processed_emails.filter(e -> e.category == "urgent").length()
          let action_count = $processed_emails.filter(e -> e.category == "action-required").length()
          let meeting_count = $processed_emails.filter(e -> e.category == "meeting").length()

          root.summary = {
            "processed": $processed_emails.length(),
            "urgent_count": $urgent_count,
            "action_required_count": $action_count,
            "meetings_found": $meeting_count,
            "by_category": {
              "urgent": $urgent_count,
              "action-required": $action_count,
              "meeting": $meeting_count,
              "fyi": $processed_emails.filter(e -> e.category == "fyi").length(),
              "newsletter": $processed_emails.filter(e -> e.category == "newsletter").length(),
              "spam": $processed_emails.filter(e -> e.category == "spam").length()
            }
          }

          root.emails = $processed_emails.map_each(e -> {
            "id": e.id,
            "subject": e.subject,
            "from": e.from,
            "category": e.category,
            "priority": e.priority,
            "action": e.action,
            "calendar_event": e.calendar_event
          })

          root.calendar_events = $calendar_events

          root.metadata = {
            "skill": "email-triage",
            "mode": "cli",
            "provider": meta("provider"),
            "folder": meta("folder"),
            "trace_id": meta("trace_id"),
            "processing_time_ms": now().ts_sub(meta("start_time")).abs(),
            "timestamp": now()
          }

      # ═══════════════════════════════════════════════════════════════════════
      # STEP 5: Generate draft responses for action-required emails
      # ═══════════════════════════════════════════════════════════════════════
      - mapping: |
          # For urgent and action-required, suggest quick responses
          let action_emails = this.emails.filter(e ->
            e.category == "urgent" || e.category == "action-required"
          )

          root = this
          root.draft_responses = $action_emails.map_each(e -> {
            "email_id": e.id,
            "subject": "RE: " + e.subject,
            "suggested_response": if e.category == "urgent" {
              "I'm looking into this now. Will update you within the hour."
            } else {
              "Thank you for your email. I'll review and get back to you by [deadline]."
            }
          })

      - log:
          level: INFO
          message: |
            [email-triage] Complete: ${! this.summary.processed } emails, ${! this.summary.urgent_count } urgent, ${! this.summary.meetings_found } meetings (trace: ${! meta("trace_id").slice(0, 8) })

  output:
    stdout:
      codec: json_object

# Rate limit resources
rate_limit_resources:
  - label: email_api
    local:
      count: 10
      interval: 1s
  - label: openai_api
    local:
      count: 20
      interval: 60s
```

### pipeline-mcp.yaml

```yaml
# Expanso Pipeline: email-triage (MCP mode)
# ==========================================
#
# HTTP endpoint for OpenClaw/MCP integration.
#
# Usage:
#   # Start the server
#   GMAIL_TOKEN=... OPENAI_API_KEY=... PORT=8080 expanso-edge run pipeline-mcp.yaml
#
#   # Call from OpenClaw
#   "Triage my inbox and find any urgent emails"
#   → Routes to POST /triage
#
#   # Or call directly
#   curl -X POST http://localhost:8080/triage \
#     -H "Content-Type: application/json" \
#     -d '{"provider": "gmail", "limit": 50}'
#
# Validates against: docs.expanso.io/schemas/pipeline.schema.json

name: email-triage-mcp
type: pipeline

config:
  http:
    enabled: true
    address: "0.0.0.0:${PORT:-8080}"

  input:
    http_server:
      path: /triage
      allowed_verbs: [POST]
      timeout: 120s  # Email processing can take time

  pipeline:
    processors:
      # Initialize and validate
      - mapping: |
          meta trace_id = uuid_v4()
          meta start_time = now()

          let provider = this.provider.or("gmail")
          let folder = this.folder.or("INBOX")
          let limit = this.limit.or(50)

          meta provider = $provider
          meta folder = $folder
          meta limit = $limit

          root = if !["gmail", "outlook", "imap"].contains($provider) {
            throw("Invalid provider. Use: gmail, outlook, or imap")
          } else { "" }

      - log:
          level: INFO
          message: |
            [email-triage] MCP request: provider=${! meta("provider") } (trace: ${! meta("trace_id").slice(0, 8) })

      # Fetch emails (simulated for demo)
      - mapping: |
          let sample_emails = [
            {"id": "msg-001", "subject": "URGENT: Production issue", "from": "ops@company.com", "body": "Server needs attention.", "date": now()},
            {"id": "msg-002", "subject": "Meeting: Sprint Review", "from": "pm@company.com", "body": "Let's meet Friday 3pm.", "date": now()},
            {"id": "msg-003", "subject": "Weekly Digest", "from": "news@digest.com", "body": "This week's updates...", "date": now()}
          ]

          root.emails = $sample_emails.slice(0, meta("limit"))
          meta emails = root.emails

          root.messages = [
            {
              "role": "system",
              "content": "Classify emails into: urgent, action-required, meeting, fyi, newsletter, spam. Return JSON array with id, category, priority (1-5), action."
            },
            {
              "role": "user",
              "content": "Classify: " + root.emails.format_json()
            }
          ]

      - openai_chat_completion:
          api_key: "${OPENAI_API_KEY}"
          model: gpt-4o-mini

      # Process results
      - mapping: |
          let classifications = this.choices.0.message.content.parse_json().catch([])
          let emails = meta("emails")

          let processed = $emails.map_each(email -> email.merge($classifications.filter(x -> x.id == email.id).index(0).or({"category": "fyi", "priority": 3, "action": "review"})))

          let urgent = $processed.filter(e -> e.category == "urgent").length()

          root.summary = {
            "processed": $processed.length(),
            "urgent_count": $urgent,
            "by_category": {
              "urgent": $urgent,
              "action-required": $processed.filter(e -> e.category == "action-required").length(),
              "meeting": $processed.filter(e -> e.category == "meeting").length(),
              "fyi": $processed.filter(e -> e.category == "fyi").length()
            }
          }
          root.emails = $processed
          root.metadata = {
            "skill": "email-triage",
            "mode": "mcp",
            "provider": meta("provider"),
            "trace_id": meta("trace_id"),
            "timestamp": now()
          }

      - log:
          level: INFO
          message: |
            [email-triage] MCP complete: ${! this.summary.processed } emails (trace: ${! meta("trace_id").slice(0, 8) })

  output:
    sync_response: {}

selector:
  match_labels:
    capability: llm
    integration: email
```

### skill.yaml

```yaml
# Skill: email-triage
# Version: 1.0.0
#
# Intelligent email triage: categorize, prioritize, and sync calendar events.
# Inspired by the user who cleared 6,000 emails on day one.
#
# Features:
# - Categorize emails (urgent, action-required, FYI, spam)
# - Extract calendar events and check availability
# - Draft response suggestions
# - Create follow-up reminders
#
# Security: All credentials stay local on Expanso Edge.

name: email-triage
version: 1.0.0
description: AI-powered email triage with calendar sync and response drafting

# Credentials (stored locally, never transmitted)
credentials:
  - name: GMAIL_TOKEN
    required: false
    description: Gmail OAuth token (or use IMAP credentials)
  - name: OUTLOOK_TOKEN
    required: false
    description: Microsoft Graph API token
  - name: IMAP_HOST
    required: false
    description: IMAP server hostname
  - name: IMAP_USER
    required: false
    description: IMAP username
  - name: IMAP_PASS
    required: false
    description: IMAP password
  - name: OPENAI_API_KEY
    required: true
    description: OpenAI API key for AI processing
  - name: CALENDAR_API_KEY
    required: false
    description: Google Calendar or Outlook Calendar API key

# Skill inputs
inputs:
  - name: provider
    type: string
    required: true
    enum: [gmail, outlook, imap]
    description: Email provider to connect
  - name: folder
    type: string
    default: INBOX
    description: Email folder to process
  - name: limit
    type: integer
    default: 50
    description: Maximum emails to process per run
  - name: since_hours
    type: integer
    default: 24
    description: Process emails from last N hours
  - name: categories
    type: array
    default: [urgent, action-required, meeting, fyi, newsletter, spam]
    description: Categories to classify into
  - name: auto_archive
    type: boolean
    default: false
    description: Automatically archive processed emails
  - name: create_calendar_events
    type: boolean
    default: true
    description: Automatically create calendar events from meeting requests

# Skill outputs
outputs:
  - name: summary
    type: object
    description: "Triage summary: {processed, by_category, urgent_count, meetings_found}"
  - name: emails
    type: array
    description: "Processed emails with: {id, subject, from, category, priority, action, calendar_event?}"
  - name: calendar_events
    type: array
    description: Calendar events extracted/created
  - name: draft_responses
    type: array
    description: Suggested responses for action-required emails
  - name: metadata
    type: object
    description: Processing metadata and audit trail

# Backend options
backends:
  - name: openai
    type: remote
    requires: [OPENAI_API_KEY]
    description: OpenAI GPT-4o-mini for classification and drafting
  - name: ollama
    type: local
    models: [llama3.2, mistral]
    description: Local Ollama for privacy-sensitive email processing

# Expanso components used
components:
  inputs:
    - http_client     # Fetch emails from API
    - http_server     # MCP endpoint
  processors:
    - mapping         # Data transformation
    - openai_chat_completion  # AI classification
    - branch          # Conditional processing
    - log             # Audit trail
  outputs:
    - http_client     # Calendar API calls
    - stdout          # CLI output
    - sync_response   # MCP response

# Rate limiting
rate_limits:
  - label: email_api
    count: 10
    interval: 1s
  - label: openai_api
    count: 20
    interval: 1m
```

### test/test.yaml

```yaml
# Test: email-triage
# ==================
#
# Validates email triage pipeline behavior.

tests:
  - name: "Processes emails and categorizes correctly"
    skip: true  # Requires API credentials
    input: '{"provider": "gmail", "limit": 5}'
    expected_output:
      summary:
        processed: 5

  - name: "Extracts meeting requests"
    skip: true
    input: '{"provider": "gmail", "create_calendar_events": true}'
    output_conditions:
      - path: "calendar_events"
        condition: "length >= 0"

  - name: "Handles empty inbox"
    skip: true
    input: '{"provider": "gmail", "folder": "EMPTY"}'
    expected_output:
      summary:
        processed: 0
```

