---
name: zoom-calendar
description: >
  Create Zoom meetings and add them to Google Calendar events with proper conferenceData
  (icon, video entry, notes). Use when creating calendar events with Zoom, adding Zoom to
  existing events, or any Zoom + Google Calendar integration. Requires Zoom Server-to-Server
  OAuth credentials and Google Calendar (gog) auth.
metadata: {"clawdbot":{"emoji":"📹","version":"1.0.0","author":"Leo 🦁","tags":["zoom","calendar","google-calendar","meetings","video-conference","scheduling"],"requires":{"env":["GOG_KEYRING_PASSWORD","GOG_ACCOUNT"],"credentials":[".credentials/zoom.json"]}}}
allowed-tools: [exec]
---

# Zoom + Google Calendar 📹

Create Zoom meetings via API and attach them to Google Calendar events — identical to the Zoom for Google Workspace add-on UI.

## Quick Usage

```bash
bash skills/zoom-calendar/scripts/zoom_meeting.sh <event_id> "Meeting Title" "2026-03-01T11:50:00" 60
```

**Parameters:**
| Param | Description | Example |
|-------|-------------|---------|
| `event_id` | Google Calendar event ID | `dgth9d45bb93a0q7ohfnckq88k` |
| `topic` | Meeting title | `"Team Meeting"` |
| `start_time` | ISO format, no timezone (Jerusalem assumed) | `"2026-03-01T11:50:00"` |
| `duration` | Minutes (optional, default 60) | `45` |

**Output:** Join URL, Meeting ID, Password + event patched automatically.

## Typical Workflow

1. Create calendar event with `gog calendar create`
2. Run `zoom_meeting.sh` with the event ID
3. Done — conferenceData with icon, video link, and notes are set

## Critical Rules

| Rule | Detail |
|------|--------|
| **iconUri** | Use EXACTLY the URL in the script — official Zoom Marketplace icon |
| **entryPoints** | ONLY `video` — no phone, no SIP |
| **`passcode`** | Not `pin` — field name matters |
| **`meetingCode`** | Include the meeting ID here too |
| **notes** | Use `<br />` for line breaks (not `\n`) |
| **description** | Leave empty — don't duplicate info |
| **location** | Leave empty — Zoom link lives in conferenceData |
| **Default** | Do NOT add Zoom unless explicitly requested |

## Auth Setup

### Zoom (Server-to-Server OAuth)

Credentials: `.credentials/zoom.json`
```json
{"account_id": "...", "client_id": "...", "client_secret": "..."}
```

Create at marketplace.zoom.us → Develop → Server-to-Server OAuth.
Scopes: `meeting:write:admin`, `meeting:read:admin`.

### Google Calendar

Uses `gog` CLI auth. The script handles token export + refresh automatically.
Requires: `GOG_KEYRING_PASSWORD` and `GOG_ACCOUNT` env vars.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaharsha",
  "slug": "zoom-calendar",
  "displayName": "Zoom + Google Calendar",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771947001308,
    "commit": "https://github.com/openclaw/skills/commit/f7d645cb2160bd16ff552f58d81d994b613d8a24"
  },
  "history": []
}
```

### scripts/zoom_meeting.sh

```shell
#!/bin/bash
# Create a Zoom meeting and add it to a Google Calendar event
# Usage: zoom_meeting.sh <event_id> <topic> <start_time> <duration_minutes>
# Example: zoom_meeting.sh abc123 "Team Meeting" "2026-03-01T11:50:00" 60

set -euo pipefail

EVENT_ID="${1:?Usage: zoom_meeting.sh <event_id> <topic> <start_time> <duration>}"
TOPIC="${2:?Missing topic}"
START_TIME="${3:?Missing start_time (format: YYYY-MM-DDTHH:MM:SS)}"
DURATION="${4:-60}"

CREDS_FILE="${ZOOM_CREDENTIALS:-$HOME/.openclaw/workspace/.credentials/zoom.json}"

# --- Step 1: Create Zoom Meeting ---
ACCOUNT_ID=$(jq -r '.account_id' "$CREDS_FILE")
CLIENT_ID=$(jq -r '.client_id' "$CREDS_FILE")
CLIENT_SECRET=$(jq -r '.client_secret' "$CREDS_FILE")

ZOOM_TOKEN=$(curl -s -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n "${CLIENT_ID}:${CLIENT_SECRET}" | base64)" \
  -d "grant_type=account_credentials&account_id=${ACCOUNT_ID}" | jq -r '.access_token')

if [ -z "$ZOOM_TOKEN" ] || [ "$ZOOM_TOKEN" = "null" ]; then
  echo "ERROR: Failed to get Zoom access token" >&2
  exit 1
fi

ZOOM_RESPONSE=$(curl -s -X POST "https://api.zoom.us/v2/users/me/meetings" \
  -H "Authorization: Bearer $ZOOM_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"topic\": \"$TOPIC\",
    \"type\": 2,
    \"start_time\": \"$START_TIME\",
    \"duration\": $DURATION,
    \"timezone\": \"Asia/Jerusalem\",
    \"settings\": {
      \"host_video\": true,
      \"participant_video\": true,
      \"join_before_host\": true
    }
  }")

JOIN_URL=$(echo "$ZOOM_RESPONSE" | jq -r '.join_url')
MEETING_ID=$(echo "$ZOOM_RESPONSE" | jq -r '.id')
PASSWORD=$(echo "$ZOOM_RESPONSE" | jq -r '.password')

if [ -z "$JOIN_URL" ] || [ "$JOIN_URL" = "null" ]; then
  echo "ERROR: Failed to create Zoom meeting" >&2
  echo "$ZOOM_RESPONSE" >&2
  exit 1
fi

echo "Zoom meeting created: $JOIN_URL (ID: $MEETING_ID, Pass: $PASSWORD)"

# --- Step 2: Get Google Calendar access token ---
export GOG_KEYRING_PASSWORD="${GOG_KEYRING_PASSWORD:-openclaw-leo-2026}"
export GOG_ACCOUNT="${GOG_ACCOUNT:-me@shahar.sh}"

GOG_TOKEN_FILE=$(mktemp)
gog auth tokens export "$GOG_ACCOUNT" --out "$GOG_TOKEN_FILE" --overwrite 2>/dev/null

REFRESH_TOKEN=$(jq -r '.refresh_token' "$GOG_TOKEN_FILE")
GCAL_CLIENT_ID=$(jq -r '.client_id' /root/.config/gogcli/credentials.json)
GCAL_CLIENT_SECRET=$(jq -r '.client_secret' /root/.config/gogcli/credentials.json)
rm -f "$GOG_TOKEN_FILE"

ACCESS_TOKEN=$(curl -s -X POST "https://oauth2.googleapis.com/token" \
  -d "client_id=$GCAL_CLIENT_ID" \
  -d "client_secret=$GCAL_CLIENT_SECRET" \
  -d "refresh_token=$REFRESH_TOKEN" \
  -d "grant_type=refresh_token" | jq -r '.access_token')

if [ -z "$ACCESS_TOKEN" ] || [ "$ACCESS_TOKEN" = "null" ]; then
  echo "ERROR: Failed to get Google access token" >&2
  exit 1
fi

# --- Step 3: Patch Google Calendar event with conferenceData ---
PATCH_RESULT=$(curl -s -X PATCH \
  "https://www.googleapis.com/calendar/v3/calendars/primary/events/${EVENT_ID}?conferenceDataVersion=1" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{
    \"conferenceData\": {
      \"conferenceSolution\": {
        \"key\": {\"type\": \"addOn\"},
        \"name\": \"Zoom Meeting\",
        \"iconUri\": \"https://lh3.googleusercontent.com/pw/AM-JKLUkiyTEgH-6DiQP85RGtd_BORvAuFnS9katNMgwYQBJUTiDh12qtQxMJFWYH2Dj30hNsNUrr-kzKMl7jX-Qd0FR7JmVSx-Fhruf8xTPPI-wdsMYez6WJE7tz7KmqsORKBEnBTiILtMJXuMvphqKdB9X=s128-no\"
      },
      \"conferenceId\": \"${MEETING_ID}\",
      \"entryPoints\": [{
        \"entryPointType\": \"video\",
        \"uri\": \"${JOIN_URL}\",
        \"label\": \"Join Zoom Meeting\",
        \"meetingCode\": \"${MEETING_ID}\",
        \"passcode\": \"${PASSWORD}\"
      }],
      \"notes\": \"Meeting host: me@shahar.sh<br /><br />Join Zoom Meeting:<br />${JOIN_URL}\"
    }
  }")

ERROR=$(echo "$PATCH_RESULT" | jq -r '.error.message // empty')
if [ -n "$ERROR" ]; then
  echo "ERROR: Failed to patch calendar event: $ERROR" >&2
  exit 1
fi

echo "SUCCESS: Zoom added to calendar event $EVENT_ID"
echo "Join URL: $JOIN_URL"
echo "Meeting ID: $MEETING_ID"
echo "Password: $PASSWORD"
```

