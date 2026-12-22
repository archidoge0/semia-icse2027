---
name: fathom
description: Access Fathom AI meeting recordings, transcripts, summaries, and action items via the Fathom API. Use when the user asks about meeting notes, call summaries, action items from calls, follow-ups from meetings, or anything related to Fathom recordings. Also use for syncing Fathom data with calendars or building meeting accountability workflows.
---

# Fathom

Pull meeting recordings, transcripts, summaries, and action items from Fathom AI Notetaker.

## Setup

Store the API key in `~/.openclaw/secrets/fathom.env`:
```
FATHOM_API_KEY=your-api-key-here
FATHOM_WEBHOOK_SECRET=your-webhook-secret-here
```

Get API key from Fathom: Settings → Integrations → API → Generate Key.

## API Reference

Base URL: `https://api.fathom.ai/external/v1`
Auth header: `X-Api-Key: <FATHOM_API_KEY>`

### List Meetings

```bash
curl "https://api.fathom.ai/external/v1/meetings?limit=20" \
  -H "X-Api-Key: $FATHOM_API_KEY"
```

Key query params:
- `limit` (1-100, default 10)
- `created_after` / `created_before` (ISO 8601)
- `recorded_by[]` (email filter)
- `include_transcript=true` (include full transcript)
- `include_action_items=true` (include action items)
- `include_summary=true` (include AI summary)

Response shape:
```json
{
  "items": [{
    "title": "Meeting Name",
    "meeting_title": "Calendar Event Name",
    "url": "https://fathom.video/calls/123",
    "share_url": "https://fathom.video/share/abc",
    "created_at": "2026-02-17T20:00:00Z",
    "scheduled_start_time": "...",
    "scheduled_end_time": "...",
    "recording_start_time": "...",
    "recording_end_time": "...",
    "recording_id": 123,
    "transcript": "...",
    "default_summary": "...",
    "action_items": ["..."],
    "calendar_invitees": [{"name": "...", "email": "...", "is_external": true}],
    "recorded_by": {"name": "...", "email": "..."}
  }],
  "next_cursor": "..."
}
```

### Pagination

Use `next_cursor` from response as `cursor` param in next request.

### Matching Fathom to Calendar

Match by time overlap (recording_start_time within event window ± 15 min) or by title similarity. The `calendar_invitees` field shows who was invited; `is_external` flags non-org attendees.

## Common Workflows

### Pull action items from recent calls

```bash
source ~/.openclaw/secrets/fathom.env
curl -s "https://api.fathom.ai/external/v1/meetings?include_action_items=true&limit=20" \
  -H "X-Api-Key: $FATHOM_API_KEY"
```

### Get full transcript for a specific date range

```bash
curl -s "https://api.fathom.ai/external/v1/meetings?include_transcript=true&created_after=2026-02-17T00:00:00Z&created_before=2026-02-18T00:00:00Z" \
  -H "X-Api-Key: $FATHOM_API_KEY"
```

### Filter to external meetings only

After fetching, filter meetings where at least one `calendar_invitees` entry has `is_external: true`, or check the `calendar_invitees_domains_type` field for `"one_or_more_external"`.

### Sync script (calendar + Fathom → database)

See `scripts/sync-fathom.js` for a complete local sync script that:
1. Refreshes Google OAuth token
2. Pulls Google Calendar events for a date range
3. Pulls Fathom meetings with action items
4. Matches Fathom recordings to calendar events
5. Upserts everything to Supabase (or any database)

Adapt the database layer to your needs.

## Webhooks

Fathom can POST to your endpoint when recordings complete. Verify with `FATHOM_WEBHOOK_SECRET`. Use this for real-time sync instead of polling.

## Tips

- Action items from Fathom are AI-generated — review for accuracy
- `recorded_by` shows who ran the Fathom bot, not necessarily the meeting organizer
- Duplicate recordings happen when multiple team members run Fathom on the same call — deduplicate by matching `scheduled_start_time` + similar titles
- The API returns meetings from all team members if using a team API key

## [Additional Markdown]

### references/api-endpoints.md

# Fathom API Endpoints

Base: `https://api.fathom.ai/external/v1`

## GET /meetings

List meetings with optional filters.

| Param | Type | Description |
|-------|------|-------------|
| limit | int | 1-100 (default 10) |
| cursor | string | Pagination cursor from previous response |
| created_after | ISO 8601 | Filter by creation date |
| created_before | ISO 8601 | Filter by creation date |
| recorded_by[] | email | Filter by recorder |
| include_transcript | bool | Include full transcript |
| include_action_items | bool | Include AI action items |
| include_summary | bool | Include AI summary |

## Response Fields

### Meeting Object
- `title` — Fathom-generated title
- `meeting_title` — Calendar event title
- `url` — Link to Fathom call page
- `share_url` — Public shareable link
- `recording_id` — Unique recording ID
- `recording_start_time` / `recording_end_time` — Actual recording times
- `scheduled_start_time` / `scheduled_end_time` — Calendar event times
- `transcript` — Full transcript (if requested)
- `transcript_language` — e.g. "en"
- `default_summary` — AI-generated summary (if requested)
- `action_items` — AI-generated action items (if requested)
- `calendar_invitees` — Array of {name, email, email_domain, is_external, matched_speaker_display_name}
- `calendar_invitees_domains_type` — "internal_only" | "one_or_more_external"
- `recorded_by` — {name, email, email_domain, team}
- `crm_matches` — CRM integration matches (if configured)

### Pagination
- `next_cursor` — Pass as `cursor` param for next page
- `limit` — Echoed back


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lauren-hayes-ai",
  "slug": "fathom-meetings",
  "displayName": "Fathom",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771396003028,
    "commit": "https://github.com/openclaw/skills/commit/d2e7e1986a7f6084dc8530729469b36330a0ebf7"
  },
  "history": []
}
```

### scripts/sync-fathom.js

```javascript
#!/usr/bin/env node
// Local sync script — runs on the Mac, pushes data to Supabase
// Reads Google Calendar + Fathom API, writes to Supabase

const fs = require('fs');
const path = require('path');

const SECRETS = path.join(process.env.HOME, '.openclaw/secrets');
const FATHOM_API_KEY = fs.readFileSync(path.join(SECRETS, 'fathom.env'), 'utf8')
  .split('\n').find(l => l.startsWith('FATHOM_API_KEY='))?.split('=').slice(1).join('=') || '';

const SUPABASE_URL = 'https://uypqzwazexgweazdauvj.supabase.co';
const SUPABASE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InV5cHF6d2F6ZXhnd2VhemRhdXZqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3MTM4ODQ5MiwiZXhwIjoyMDg2OTY0NDkyfQ.OSPNdNn9DpekNRCqB-t1Efe8IkX0U881gsUqnqWs8hk';

const GOOGLE_CREDS = JSON.parse(fs.readFileSync(path.join(SECRETS, 'google-oauth.json'), 'utf8'));
const GOOGLE_TOKEN = JSON.parse(fs.readFileSync(path.join(SECRETS, 'google-tokens-daniel.json'), 'utf8'));

async function supabaseRequest(method, table, body, query = '') {
  const url = `${SUPABASE_URL}/rest/v1/${table}${query}`;
  const headers = {
    'apikey': SUPABASE_KEY,
    'Authorization': `Bearer ${SUPABASE_KEY}`,
    'Content-Type': 'application/json',
    'Prefer': method === 'POST' ? 'return=representation' : 'return=representation',
  };
  if (method === 'PATCH' || method === 'DELETE') {
    // need Prefer header for updates
  }
  const res = await fetch(url, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok) {
    const text = await res.text();
    console.error(`Supabase ${method} ${table} error:`, res.status, text);
    return null;
  }
  const text = await res.text();
  return text ? JSON.parse(text) : null;
}

async function refreshGoogleToken() {
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: GOOGLE_CREDS.client_id,
      client_secret: GOOGLE_CREDS.client_secret,
      refresh_token: GOOGLE_TOKEN.refresh_token,
      grant_type: 'refresh_token',
    }),
  });
  if (!res.ok) throw new Error(`Token refresh failed: ${res.status}`);
  const data = await res.json();
  return data.access_token;
}

async function getCalendarEvents(dateStr, accessToken) {
  const timeMin = `${dateStr}T00:00:00-08:00`;
  const timeMax = `${dateStr}T23:59:59-08:00`;
  const url = `https://www.googleapis.com/calendar/v3/calendars/primary/events?timeMin=${encodeURIComponent(timeMin)}&timeMax=${encodeURIComponent(timeMax)}&singleEvents=true&orderBy=startTime&maxResults=50`;
  const res = await fetch(url, { headers: { Authorization: `Bearer ${accessToken}` } });
  if (!res.ok) {
    console.error('Calendar API error:', res.status, await res.text());
    return [];
  }
  const data = await res.json();
  return (data.items || []).filter(e => e.start?.dateTime); // skip all-day events
}

async function getFathomMeetings(daysBack = 7) {
  const params = new URLSearchParams({ limit: '50' });
  const createdAfter = new Date();
  createdAfter.setDate(createdAfter.getDate() - daysBack);
  params.set('created_after', createdAfter.toISOString());
  
  const res = await fetch(`https://api.fathom.ai/external/v1/meetings?${params}`, {
    headers: { 'X-Api-Key': FATHOM_API_KEY },
  });
  if (!res.ok) {
    console.error('Fathom API error:', res.status, await res.text());
    return [];
  }
  const data = await res.json();
  return data.items || [];
}

async function getFathomMeetingDetail(meetingUrl) {
  // Extract the call ID from the URL
  const match = meetingUrl.match(/calls\/(\d+)/);
  if (!match) return null;
  
  // The API uses the meeting list endpoint with filters, or we fetch with include params
  const res = await fetch(`https://api.fathom.ai/external/v1/meetings?include_action_items=true&include_summary=true&limit=1`, {
    headers: { 'X-Api-Key': FATHOM_API_KEY },
  });
  // Actually, let's get details from the share URL approach or just re-fetch with params
  return null;
}

function matchFathomToCalEvent(fathomMeetings, calEvent) {
  const eventStart = new Date(calEvent.start.dateTime).getTime();
  const eventEnd = new Date(calEvent.end.dateTime).getTime();
  const buffer = 15 * 60 * 1000;
  
  for (const fm of fathomMeetings) {
    const fStart = new Date(fm.recording_start_time || fm.scheduled_start_time).getTime();
    if (fStart >= eventStart - buffer && fStart <= eventEnd + buffer) return fm;
    
    // Title matching fallback
    const fTitle = (fm.title || fm.meeting_title || '').toLowerCase();
    const eTitle = (calEvent.summary || '').toLowerCase();
    if (fTitle && eTitle && (fTitle.includes(eTitle) || eTitle.includes(fTitle))) return fm;
  }
  return null;
}

async function syncDay(dateStr, accessToken, fathomMeetings) {
  console.log(`Syncing ${dateStr}...`);
  
  // Upsert calendar day
  const existingDays = await supabaseRequest('GET', 'calendar_days', null, `?date=eq.${dateStr}&select=*`);
  let dayId;
  if (existingDays && existingDays.length > 0) {
    dayId = existingDays[0].id;
    await supabaseRequest('PATCH', 'calendar_days', { synced_at: new Date().toISOString() }, `?id=eq.${dayId}`);
  } else {
    const result = await supabaseRequest('POST', 'calendar_days', { date: dateStr, synced_at: new Date().toISOString() });
    if (!result || !result[0]) { console.error('Failed to create day', dateStr); return; }
    dayId = result[0].id;
  }
  
  // Get calendar events
  const calEvents = await getCalendarEvents(dateStr, accessToken);
  console.log(`  ${calEvents.length} calendar events`);
  
  // Filter Fathom meetings for this date
  const dayFathom = fathomMeetings.filter(fm => {
    const d = (fm.recording_start_time || fm.scheduled_start_time || '').split('T')[0];
    return d === dateStr;
  });
  console.log(`  ${dayFathom.length} Fathom recordings`);
  
  const processedFathomIds = new Set();
  
  for (const event of calEvents) {
    const title = event.summary || 'Untitled';
    const startTime = event.start.dateTime;
    const endTime = event.end.dateTime;
    const attendees = (event.attendees || []).map(a => ({ name: a.displayName || '', email: a.email || '' }));
    
    const fathomMatch = matchFathomToCalEvent(dayFathom, event);
    if (fathomMatch) processedFathomIds.add(fathomMatch.url);
    
    // Check if meeting exists
    const existing = await supabaseRequest('GET', 'meetings', null, 
      `?calendar_day_id=eq.${dayId}&title=eq.${encodeURIComponent(title)}&start_time=eq.${encodeURIComponent(startTime)}&select=id`);
    
    const meetingData = {
      calendar_day_id: dayId,
      title,
      start_time: startTime,
      end_time: endTime,
      attendees: JSON.stringify(attendees),
      has_recording: !!fathomMatch,
      fathom_recording_url: fathomMatch?.url || null,
      fathom_share_url: fathomMatch?.share_url || null,
      synced_at: new Date().toISOString(),
    };
    
    let meetingId;
    if (existing && existing.length > 0) {
      meetingId = existing[0].id;
      await supabaseRequest('PATCH', 'meetings', meetingData, `?id=eq.${meetingId}`);
    } else {
      const result = await supabaseRequest('POST', 'meetings', meetingData);
      if (result && result[0]) meetingId = result[0].id;
    }
    
    // Insert action items from Fathom
    if (meetingId && fathomMatch && fathomMatch.action_items) {
      for (const item of fathomMatch.action_items) {
        const desc = typeof item === 'string' ? item : (item.text || item.description || '');
        if (!desc) continue;
        
        const existingItem = await supabaseRequest('GET', 'action_items', null,
          `?meeting_id=eq.${meetingId}&description=eq.${encodeURIComponent(desc)}&select=id`);
        if (!existingItem || existingItem.length === 0) {
          await supabaseRequest('POST', 'action_items', {
            meeting_id: meetingId,
            description: desc,
            owner: typeof item === 'object' ? (item.assignee || item.owner || null) : null,
            deadline: typeof item === 'object' ? (item.due_date || item.deadline || null) : null,
            status: 'open',
          });
        }
      }
    }
    
    console.log(`  Meeting: ${title} ${fathomMatch ? '(recorded)' : '(no recording)'}`);
  }
  
  // Handle Fathom-only recordings not matched to calendar
  for (const fm of dayFathom) {
    if (processedFathomIds.has(fm.url)) continue;
    const title = fm.title || fm.meeting_title || 'Fathom Recording';
    const startTime = fm.recording_start_time || fm.scheduled_start_time;
    const endTime = fm.recording_end_time || fm.scheduled_end_time || startTime;
    const attendees = (fm.calendar_invitees || []).map(a => ({ name: a.name || '', email: a.email || '' }));
    
    const existing = await supabaseRequest('GET', 'meetings', null,
      `?calendar_day_id=eq.${dayId}&title=eq.${encodeURIComponent(title)}&select=id`);
    
    if (!existing || existing.length === 0) {
      const result = await supabaseRequest('POST', 'meetings', {
        calendar_day_id: dayId,
        title,
        start_time: startTime,
        end_time: endTime,
        attendees: JSON.stringify(attendees),
        has_recording: true,
        fathom_recording_url: fm.url || null,
        fathom_share_url: fm.share_url || null,
        synced_at: new Date().toISOString(),
      });
      
      if (result && result[0] && fm.action_items) {
        for (const item of fm.action_items) {
          const desc = typeof item === 'string' ? item : (item.text || item.description || '');
          if (!desc) continue;
          await supabaseRequest('POST', 'action_items', {
            meeting_id: result[0].id,
            description: desc,
            owner: typeof item === 'object' ? (item.assignee || item.owner || null) : null,
            deadline: typeof item === 'object' ? (item.due_date || item.deadline || null) : null,
            status: 'open',
          });
        }
      }
      console.log(`  Fathom-only: ${title}`);
    }
  }
}

async function main() {
  console.log('Starting Action Tracker sync...');
  
  // Refresh Google token
  const accessToken = await refreshGoogleToken();
  console.log('Google token refreshed');
  
  // Get all Fathom meetings (with action items)
  // We need to re-fetch with action items included
  const params = new URLSearchParams({ limit: '50', include_action_items: 'true', include_summary: 'true' });
  const createdAfter = new Date();
  createdAfter.setDate(createdAfter.getDate() - 7);
  params.set('created_after', createdAfter.toISOString());
  
  const res = await fetch(`https://api.fathom.ai/external/v1/meetings?${params}`, {
    headers: { 'X-Api-Key': FATHOM_API_KEY },
  });
  let fathomMeetings = [];
  if (res.ok) {
    const data = await res.json();
    fathomMeetings = data.items || [];
    console.log(`Fetched ${fathomMeetings.length} Fathom meetings`);
  } else {
    console.error('Fathom error:', res.status, await res.text());
  }
  
  // Sync each day
  const today = new Date();
  for (let i = 0; i < 7; i++) {
    const d = new Date(today);
    d.setDate(d.getDate() - i);
    const dateStr = d.toISOString().split('T')[0];
    await syncDay(dateStr, accessToken, fathomMeetings);
  }
  
  console.log('Sync complete!');
}

main().catch(console.error);
```

