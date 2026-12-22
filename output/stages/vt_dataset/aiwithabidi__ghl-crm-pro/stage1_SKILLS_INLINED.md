---
name: ghl-crm
description: GoHighLevel CRM integration — manage contacts, pipelines, conversations (SMS/email/WhatsApp), calendars, appointments, and workflows through the GHL API v2. The definitive GHL skill for OpenClaw. Use when managing leads, booking appointments, sending follow-ups, or automating your CRM.
homepage: https://www.agxntsix.ai
license: MIT
compatibility: Python 3.10+, GoHighLevel account with API v2 access
metadata: {"openclaw": {"emoji": "\ud83d\udcde", "requires": {"env": ["GHL_API_KEY"]}, "primaryEnv": "GHL_API_KEY", "homepage": "https://www.agxntsix.ai"}}
---

# GHL CRM — GoHighLevel Integration for OpenClaw

Complete GoHighLevel CRM integration. Manage contacts, pipelines, conversations, appointments, and workflows through the GHL API v2.

## Quick Start

```bash
export GHL_API_KEY="your-private-integration-token"
export GHL_LOCATION_ID="your-location-id"
python3 {baseDir}/scripts/ghl_api.py contacts search "john@example.com"
```

## Authentication

GHL uses **Private Integration Tokens** (API v2). Get yours from:
1. Go to **Settings → Integrations → Private Integrations** in your GHL sub-account
2. Create a new integration, enable the scopes you need
3. Copy the API key — this is your `GHL_API_KEY`

The `GHL_LOCATION_ID` is your sub-account/location ID (found in Settings → Business Info or the URL).

**Base URL:** `https://services.leadconnectorhq.com`

**Auth header:** `Authorization: Bearer <GHL_API_KEY>` + `Version: 2021-07-28`

## Available Commands

### Contact Management
```bash
# Search contacts by email, phone, or name
python3 {baseDir}/scripts/ghl_api.py contacts search "query"

# Get contact by ID
python3 {baseDir}/scripts/ghl_api.py contacts get <contactId>

# Create a new contact
python3 {baseDir}/scripts/ghl_api.py contacts create '{"firstName":"John","lastName":"Doe","email":"john@example.com","phone":"+15551234567"}'

# Update contact
python3 {baseDir}/scripts/ghl_api.py contacts update <contactId> '{"tags":["vip","hot-lead"]}'

# Delete contact
python3 {baseDir}/scripts/ghl_api.py contacts delete <contactId>

# List contacts (with optional limit)
python3 {baseDir}/scripts/ghl_api.py contacts list --limit 20
```

### Pipeline & Opportunity Management
```bash
# List all pipelines
python3 {baseDir}/scripts/ghl_api.py pipelines list

# List opportunities in a pipeline
python3 {baseDir}/scripts/ghl_api.py opportunities list <pipelineId>

# Get opportunity details
python3 {baseDir}/scripts/ghl_api.py opportunities get <opportunityId>

# Create opportunity
python3 {baseDir}/scripts/ghl_api.py opportunities create '{"pipelineId":"...","stageId":"...","contactId":"...","name":"Deal Name","monetaryValue":5000}'

# Update opportunity (move stage, update value)
python3 {baseDir}/scripts/ghl_api.py opportunities update <opportunityId> '{"stageId":"new-stage-id","status":"won"}'

# Delete opportunity
python3 {baseDir}/scripts/ghl_api.py opportunities delete <opportunityId>
```

### Conversations (SMS, Email, WhatsApp)
```bash
# List recent conversations
python3 {baseDir}/scripts/ghl_api.py conversations list

# Get conversation messages
python3 {baseDir}/scripts/ghl_api.py conversations get <conversationId>

# Send SMS
python3 {baseDir}/scripts/ghl_api.py conversations send-sms <contactId> "Hello! Following up on our call."

# Send email
python3 {baseDir}/scripts/ghl_api.py conversations send-email <contactId> '{"subject":"Follow Up","body":"<p>Hi there!</p>","emailFrom":"you@domain.com"}'
```

### Calendar & Appointments
```bash
# List calendars
python3 {baseDir}/scripts/ghl_api.py calendars list

# Get free slots
python3 {baseDir}/scripts/ghl_api.py calendars slots <calendarId> --start 2026-02-16 --end 2026-02-17

# Create appointment
python3 {baseDir}/scripts/ghl_api.py appointments create '{"calendarId":"...","contactId":"...","startTime":"2026-02-16T10:00:00Z","endTime":"2026-02-16T10:30:00Z","title":"Discovery Call"}'

# List appointments
python3 {baseDir}/scripts/ghl_api.py appointments list <calendarId>

# Update appointment
python3 {baseDir}/scripts/ghl_api.py appointments update <appointmentId> '{"status":"confirmed"}'

# Delete appointment
python3 {baseDir}/scripts/ghl_api.py appointments delete <appointmentId>
```

### Workflows
```bash
# Add contact to workflow
python3 {baseDir}/scripts/ghl_api.py workflows add-contact <workflowId> <contactId>

# Remove contact from workflow  
python3 {baseDir}/scripts/ghl_api.py workflows remove-contact <workflowId> <contactId>
```

## Key API Endpoints Reference

| Resource | Method | Endpoint |
|----------|--------|----------|
| Search contacts | GET | `/contacts/search?query=...&locationId=...` |
| Get contact | GET | `/contacts/{id}` |
| Create contact | POST | `/contacts/` |
| Update contact | PUT | `/contacts/{id}` |
| List pipelines | GET | `/opportunities/pipelines?locationId=...` |
| List opportunities | GET | `/opportunities/search?location_id=...&pipeline_id=...` |
| Create opportunity | POST | `/opportunities/` |
| List conversations | GET | `/conversations/search?locationId=...` |
| Send message | POST | `/conversations/messages` |
| List calendars | GET | `/calendars/?locationId=...` |
| Get free slots | GET | `/calendars/{id}/free-slots?startDate=...&endDate=...` |
| Create appointment | POST | `/calendars/events/appointments` |

## Rate Limits

GHL API v2 enforces rate limits:
- **General:** 100 requests/10 seconds per location
- **Bulk operations:** 10 requests/10 seconds
- The script auto-retries on 429 with exponential backoff (up to 3 retries)

## Integration Patterns

### Lead Capture → CRM Pipeline
1. Capture lead via form/chatbot
2. `contacts create` with lead data
3. `opportunities create` to add to pipeline
4. `workflows add-contact` to trigger nurture sequence

### Appointment Booking Flow
1. `calendars list` to find the right calendar
2. `calendars slots` to get availability
3. `appointments create` to book the slot
4. GHL auto-sends confirmation via configured workflow

### Follow-Up Automation
1. `conversations list` to find unresponded conversations
2. `contacts get` for context
3. Generate follow-up with AI
4. `conversations send-sms` or `send-email`

## Credits
Built by [M. Abidi](https://www.linkedin.com/in/mohammad-ali-abidi) | [agxntsix.ai](https://www.agxntsix.ai)
[YouTube](https://youtube.com/@aiwithabidi) | [GitHub](https://github.com/aiwithabidi)
Part of the **AgxntSix Skill Suite** for OpenClaw agents.

📅 **Need help setting up OpenClaw for your business?** [Book a free consultation](https://cal.com/agxntsix/abidi-openclaw)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aiwithabidi",
  "slug": "ghl-crm-pro",
  "displayName": "GHL CRM Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771147647166,
    "commit": "https://github.com/openclaw/skills/commit/84f57e3ac8451f226179e25dc57764282bd66996"
  },
  "history": []
}
```

### scripts/ghl_api.py

```python
#!/usr/bin/env python3
"""
GoHighLevel CRM API v2 wrapper for OpenClaw agents.
Requires: GHL_API_KEY, GHL_LOCATION_ID environment variables.

Usage:
    python3 ghl_api.py contacts search "john@example.com"
    python3 ghl_api.py contacts create '{"firstName":"John","email":"j@x.com"}'
    python3 ghl_api.py pipelines list
    python3 ghl_api.py conversations send-sms <contactId> "Hello!"
    python3 ghl_api.py calendars slots <calendarId> --start 2026-02-16 --end 2026-02-17
"""

import os
import sys
import json
import time
import urllib.request
import urllib.error
import urllib.parse
from typing import Any, Optional

BASE_URL = "https://services.leadconnectorhq.com"
API_VERSION = "2021-07-28"
MAX_RETRIES = 3
RETRY_BASE_DELAY = 2


def get_config():
    api_key = os.environ.get("GHL_API_KEY")
    location_id = os.environ.get("GHL_LOCATION_ID")
    if not api_key:
        print(json.dumps({"error": "GHL_API_KEY environment variable not set"}))
        sys.exit(1)
    if not location_id:
        print(json.dumps({"error": "GHL_LOCATION_ID environment variable not set"}))
        sys.exit(1)
    return api_key, location_id


def api_request(method: str, path: str, data: Optional[dict] = None, params: Optional[dict] = None) -> dict:
    """Make an authenticated GHL API request with retry logic."""
    api_key, _ = get_config()

    url = f"{BASE_URL}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Version": API_VERSION,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    body = json.dumps(data).encode() if data else None

    for attempt in range(MAX_RETRIES):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method=method)
            with urllib.request.urlopen(req, timeout=30) as resp:
                response_body = resp.read().decode()
                if response_body:
                    return json.loads(response_body)
                return {"status": "success", "httpCode": resp.status}
        except urllib.error.HTTPError as e:
            error_body = e.read().decode() if e.fp else ""
            if e.code == 429 and attempt < MAX_RETRIES - 1:
                delay = RETRY_BASE_DELAY ** (attempt + 1)
                time.sleep(delay)
                continue
            try:
                error_data = json.loads(error_body)
            except (json.JSONDecodeError, ValueError):
                error_data = error_body
            return {"error": f"HTTP {e.code}", "details": error_data}
        except urllib.error.URLError as e:
            return {"error": f"Connection error: {e.reason}"}
        except Exception as e:
            return {"error": str(e)}

    return {"error": "Max retries exceeded"}


# ─── Contact Operations ───

def contacts_search(query: str) -> dict:
    _, location_id = get_config()
    return api_request("GET", "/contacts/", params={"locationId": location_id, "query": query})


def contacts_get(contact_id: str) -> dict:
    return api_request("GET", f"/contacts/{contact_id}")


def contacts_create(data: dict) -> dict:
    _, location_id = get_config()
    data["locationId"] = location_id
    return api_request("POST", "/contacts/", data=data)


def contacts_update(contact_id: str, data: dict) -> dict:
    return api_request("PUT", f"/contacts/{contact_id}", data=data)


def contacts_delete(contact_id: str) -> dict:
    return api_request("DELETE", f"/contacts/{contact_id}")


def contacts_list(limit: int = 20) -> dict:
    _, location_id = get_config()
    return api_request("GET", "/contacts/", params={"locationId": location_id, "limit": str(limit)})


# ─── Pipeline Operations ───

def pipelines_list() -> dict:
    _, location_id = get_config()
    return api_request("GET", "/opportunities/pipelines", params={"locationId": location_id})


# ─── Opportunity Operations ───

def opportunities_list(pipeline_id: str) -> dict:
    _, location_id = get_config()
    return api_request("GET", "/opportunities/search", params={
        "location_id": location_id, "pipeline_id": pipeline_id
    })


def opportunities_get(opp_id: str) -> dict:
    return api_request("GET", f"/opportunities/{opp_id}")


def opportunities_create(data: dict) -> dict:
    return api_request("POST", "/opportunities/", data=data)


def opportunities_update(opp_id: str, data: dict) -> dict:
    return api_request("PUT", f"/opportunities/{opp_id}", data=data)


def opportunities_delete(opp_id: str) -> dict:
    return api_request("DELETE", f"/opportunities/{opp_id}")


# ─── Conversation Operations ───

def conversations_list() -> dict:
    _, location_id = get_config()
    return api_request("GET", "/conversations/search", params={"locationId": location_id})


def conversations_get(conv_id: str) -> dict:
    return api_request("GET", f"/conversations/{conv_id}/messages")


def conversations_send_sms(contact_id: str, message: str) -> dict:
    return api_request("POST", "/conversations/messages", data={
        "type": "SMS",
        "contactId": contact_id,
        "message": message,
    })


def conversations_send_email(contact_id: str, email_data: dict) -> dict:
    payload = {
        "type": "Email",
        "contactId": contact_id,
        **email_data,
    }
    return api_request("POST", "/conversations/messages", data=payload)


# ─── Calendar Operations ───

def calendars_list() -> dict:
    _, location_id = get_config()
    return api_request("GET", "/calendars/", params={"locationId": location_id})


def calendars_slots(calendar_id: str, start_date: str, end_date: str) -> dict:
    return api_request("GET", f"/calendars/{calendar_id}/free-slots", params={
        "startDate": start_date, "endDate": end_date
    })


# ─── Appointment Operations ───

def appointments_create(data: dict) -> dict:
    return api_request("POST", "/calendars/events/appointments", data=data)


def appointments_list(calendar_id: str) -> dict:
    _, location_id = get_config()
    return api_request("GET", "/calendars/events", params={
        "locationId": location_id, "calendarId": calendar_id
    })


def appointments_update(event_id: str, data: dict) -> dict:
    return api_request("PUT", f"/calendars/events/appointments/{event_id}", data=data)


def appointments_delete(event_id: str) -> dict:
    return api_request("DELETE", f"/calendars/events/appointments/{event_id}")


# ─── Workflow Operations ───

def workflows_add_contact(workflow_id: str, contact_id: str) -> dict:
    return api_request("POST", f"/workflows/{workflow_id}/contacts", data={"contactId": contact_id})


def workflows_remove_contact(workflow_id: str, contact_id: str) -> dict:
    return api_request("DELETE", f"/workflows/{workflow_id}/contacts/{contact_id}")


# ─── CLI Router ───

def parse_args(args: list[str]):
    """Extract --key value pairs and positional args."""
    positional = []
    named = {}
    i = 0
    while i < len(args):
        if args[i].startswith("--") and i + 1 < len(args):
            named[args[i][2:]] = args[i + 1]
            i += 2
        else:
            positional.append(args[i])
            i += 1
    return positional, named


def main():
    if len(sys.argv) < 3:
        print("Usage: ghl_api.py <resource> <action> [args...]")
        print("Resources: contacts, pipelines, opportunities, conversations, calendars, appointments, workflows")
        sys.exit(1)

    resource = sys.argv[1]
    action = sys.argv[2]
    rest = sys.argv[3:]
    positional, named = parse_args(rest)

    result = None

    if resource == "contacts":
        if action == "search" and positional:
            result = contacts_search(positional[0])
        elif action == "get" and positional:
            result = contacts_get(positional[0])
        elif action == "create" and positional:
            result = contacts_create(json.loads(positional[0]))
        elif action == "update" and len(positional) >= 2:
            result = contacts_update(positional[0], json.loads(positional[1]))
        elif action == "delete" and positional:
            result = contacts_delete(positional[0])
        elif action == "list":
            limit = int(named.get("limit", "20"))
            result = contacts_list(limit)
        else:
            result = {"error": f"Unknown contacts action: {action}"}

    elif resource == "pipelines":
        if action == "list":
            result = pipelines_list()
        else:
            result = {"error": f"Unknown pipelines action: {action}"}

    elif resource == "opportunities":
        if action == "list" and positional:
            result = opportunities_list(positional[0])
        elif action == "get" and positional:
            result = opportunities_get(positional[0])
        elif action == "create" and positional:
            result = opportunities_create(json.loads(positional[0]))
        elif action == "update" and len(positional) >= 2:
            result = opportunities_update(positional[0], json.loads(positional[1]))
        elif action == "delete" and positional:
            result = opportunities_delete(positional[0])
        else:
            result = {"error": f"Unknown opportunities action: {action}"}

    elif resource == "conversations":
        if action == "list":
            result = conversations_list()
        elif action == "get" and positional:
            result = conversations_get(positional[0])
        elif action == "send-sms" and len(positional) >= 2:
            result = conversations_send_sms(positional[0], positional[1])
        elif action == "send-email" and len(positional) >= 2:
            result = conversations_send_email(positional[0], json.loads(positional[1]))
        else:
            result = {"error": f"Unknown conversations action: {action}"}

    elif resource == "calendars":
        if action == "list":
            result = calendars_list()
        elif action == "slots" and positional:
            start = named.get("start", "")
            end = named.get("end", "")
            if not start or not end:
                result = {"error": "slots requires --start and --end dates (YYYY-MM-DD)"}
            else:
                result = calendars_slots(positional[0], start, end)
        else:
            result = {"error": f"Unknown calendars action: {action}"}

    elif resource == "appointments":
        if action == "create" and positional:
            result = appointments_create(json.loads(positional[0]))
        elif action == "list" and positional:
            result = appointments_list(positional[0])
        elif action == "update" and len(positional) >= 2:
            result = appointments_update(positional[0], json.loads(positional[1]))
        elif action == "delete" and positional:
            result = appointments_delete(positional[0])
        else:
            result = {"error": f"Unknown appointments action: {action}"}

    elif resource == "workflows":
        if action == "add-contact" and len(positional) >= 2:
            result = workflows_add_contact(positional[0], positional[1])
        elif action == "remove-contact" and len(positional) >= 2:
            result = workflows_remove_contact(positional[0], positional[1])
        else:
            result = {"error": f"Unknown workflows action: {action}"}

    else:
        result = {"error": f"Unknown resource: {resource}"}

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

