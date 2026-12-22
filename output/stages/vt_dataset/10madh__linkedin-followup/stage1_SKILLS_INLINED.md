---
name: linkedin-followup
description: Manage LinkedIn outreach leads from Google Sheets — search by name, read live conversation threads, update status, and send contextual follow-up messages. Use after linkedin-dm to move leads through the pipeline (Sent → Replied → Call Scheduled → Demo Done → Closed).
metadata:
  {
    "openclaw": {
      "emoji": "🔁",
      "requires": { "bins": ["gog"] },
      "skills": ["gog"],
      "tags": ["linkedin", "crm", "outreach", "sales", "follow-up"]
    }
  }
---

# linkedin-followup

Manage ongoing LinkedIn conversations from a central Google Sheet CRM. Read threads, draft context-aware replies, send messages, and keep the sheet updated — all from one skill.

---

## Pre-flight Checklist

Before doing anything:

1. **Sheet ID** — Confirm the CRM sheet ID (from `linkedin-dm` setup). Default: `1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM`, tab: `Sheet1` (or `Outreach` if renamed).
2. **gog auth** — Run `gog auth list`. If no tokens: see [gog auth setup](#gog-auth-setup) below.
3. **Browser** — Open the openclaw browser profile and confirm LinkedIn is logged in. Navigate to `/feed/` first.
4. **Mode** — Identify which mode the user wants (see [Modes](#modes)).

---

## Sheet Schema

The CRM sheet uses these columns (A–P):

| Col | Field | Notes |
|---|---|---|
| A | Date Sent | ISO date |
| B | Person Name | Full name |
| C | Role / Title | |
| D | Company | |
| E | LinkedIn URL | Profile URL |
| F | Relationship Hook | Hook used in opener |
| G | Opener Sent | Message 1 text |
| H | Pitch Sent | Message 2 text |
| I | Campaign | Batch label |
| J | Status | Current pipeline stage |
| K | Notes | Context and history |
| L | Last Updated | ISO timestamp |
| M | Last Reply Date | When they last replied |
| N | Last Reply (preview) | First 200 chars of their last reply |
| O | Conversation Log | Full thread (see format below) |
| P | Next Action | What to do next (agent or human) |

**Status values:**
`Sent` → `Replied` → `Call Scheduled` → `Demo Done` → `Follow Up Sent` → `No Response` → `Closed Won` → `Closed Lost`

**Conversation Log format** (column O):
```
[2026-02-13 17:05 SENT] Hey Rishabh, we both had stints at CRED...
[2026-02-13 17:05 SENT] I'm building an AI calling agent...
[2026-02-15 09:30 RECEIVED] Hey! Sounds interesting, tell me more.
[2026-02-15 09:45 SENT] Happy to show you a live demo — are you free Thursday?
```

If columns M–P don't exist yet, add them first:
```bash
gog sheets update <SHEET_ID> "Sheet1!M1:P1" \
  --values-json '[["Last Reply Date","Last Reply (preview)","Conversation Log","Next Action"]]' \
  --input USER_ENTERED
```

---

## Modes

### Mode 1 — Quick Status Update

User says: *"Mark Rishabh as Replied"* or *"Rishabh got back to me, he's interested"*

1. **Find the row** — Search the sheet for the person:
   ```bash
   gog sheets get <SHEET_ID> "Sheet1!A:P" --json
   ```
   Match by name (col B) or LinkedIn URL (col E). Get the row number.

2. **Update status** (col J) and last updated (col L):
   ```bash
   gog sheets update <SHEET_ID> "Sheet1!J<ROW>:L<ROW>" \
     --values-json '[["Replied","","<ISO_TIMESTAMP>"]]' \
     --input USER_ENTERED
   ```

3. If the user provides reply content, also update:
   - Col M: Last Reply Date
   - Col N: Last Reply preview (first 200 chars)
   - Col O: Append to Conversation Log
   - Col P: Next Action (what should happen next)

4. Confirm update to user.

---

### Mode 2 — Full Follow-up (Read + Draft + Send)

User says: *"Follow up with Rishabh"* or *"Send a follow-up to everyone who replied"*

#### Step 1 — Load the person's data from sheet

```bash
gog sheets get <SHEET_ID> "Sheet1!A:P" --json
```
Find their row. Load: Name, Company, Role, LinkedIn URL, Opener Sent, Pitch Sent, Status, Notes, Conversation Log, Next Action.

#### Step 2 — Navigate to their LinkedIn profile

**Always go to feed first** (anti-detection):
```
https://www.linkedin.com/feed/
```
Wait 2–4 seconds. Then navigate to their profile URL (col E).

#### Step 3 — Open message thread and read conversation

Click the **Message** button on their profile. Wait for the conversation bubble to load.

Scrape the full thread with JavaScript:
```javascript
const events = Array.from(document.querySelectorAll('.msg-s-message-list__event'));
const messages = [];
events.forEach(el => {
  const groups = el.querySelectorAll('.msg-s-event-listitem');
  groups.forEach(g => {
    const nameEl = g.closest('.msg-s-message-group')?.querySelector('.msg-s-message-group__profile-link');
    const bodyEl = g.querySelector('.msg-s-event-listitem__body');
    const timeEl = g.closest('.msg-s-message-group')?.querySelector('.msg-s-message-group__timestamp');
    if (bodyEl?.textContent?.trim()) {
      messages.push({
        sender: nameEl?.textContent?.trim() || 'unknown',
        time: timeEl?.textContent?.trim() || '',
        text: bodyEl.textContent.trim()
      });
    }
  });
});
return JSON.stringify(messages);
```

If the thread is empty or not loading, scroll up in the conversation bubble to load older messages.

#### Step 4 — Analyse the conversation

With the full thread loaded + their profile data, determine:

- **What did they say last?** — Identify the most recent message from them.
- **What's the intent?** — Interested / wants more info / asked a question / cold / objection / not interested.
- **What's the right next message?** — See [Response Playbook](#response-playbook) below.
- **Tone** — Mirror their tone (casual vs formal, brief vs detailed).

#### Step 5 — Draft the follow-up

Write a response that:
- **Directly addresses** what they said last
- **Doesn't re-pitch** unless they asked for it
- **Moves toward a specific action** (demo, call, intro, forward to team)
- Is **brief** — 2–4 sentences max
- Feels human, not templated

Show the draft to the user and ask for approval before sending:

> **Draft reply to [Name]:**
> [message]
>
> Send this? (y / edit / skip)

#### Step 6 — Send the message

Same JS evaluate method as linkedin-dm:
```javascript
const active = document.querySelector('.msg-overlay-conversation-bubble--is-active .msg-form__contenteditable');
if (active) { active.focus(); document.execCommand('insertText', false, '<message>'); }
```
Then find and click Send.

#### Step 7 — Update the sheet

After sending:
```bash
gog sheets update <SHEET_ID> "Sheet1!J<ROW>:P<ROW>" \
  --values-json '[["<new_status>","<last_reply_date>","<last_reply_preview>","<updated_conversation_log>","<next_action>","<ISO_TIMESTAMP>"]]' \
  --input USER_ENTERED
```

---

### Mode 3 — Batch Review

User says: *"Who needs a follow-up?"* or *"Check my outreach"*

1. Load all rows from the sheet.
2. Filter by status and time:
   - **`Sent` older than 3 days** → candidate for "No Response" or gentle follow-up
   - **`Replied`** → needs a response
   - **`Follow Up Sent` older than 5 days** → consider "No Response"
   - **`Call Scheduled`** → check if call happened, update status
3. Present a table of candidates:
   ```
   Name             Status    Last Updated    Suggested Action
   Rishabh Nayan    Replied   2026-02-14      Reply to their message
   Shorya Saini     Sent      2026-02-10      Follow-up nudge (4 days)
   Shantam Mohata   Sent      2026-02-13      Too soon (today)
   ```
4. User picks who to action, then enter Mode 2 for each.

---

## Response Playbook

Use these as a guide — always adapt to the actual conversation:

| They said | Intent | Your move |
|---|---|---|
| "Sounds interesting, tell me more" | Curious | Short explanation + offer a specific demo slot |
| "How does it work?" | Exploring | 2-line description + invite to a 15-min call |
| "We already use [X]" | Objection | Acknowledge, explain differentiation, offer demo |
| "Send me more details" | Soft interest | Share a Loom/deck/link + follow up in 2 days |
| "Not relevant right now" | Soft no | Respect it, leave door open: "No worries, I'll ping you in a few months" |
| "Who else is using it?" | Trust-building | Share a relevant use case, offer intro to a user |
| [No reply in 4 days] | Silence | Light nudge: "Hey [Name], just checking — any thoughts?" |
| [No reply in 8 days] | Cold | One final message, then mark No Response |

---

## Anti-Detection Rules

Same rules as linkedin-dm:
- Always go to `/feed/` before navigating to a profile
- Wait 2–4 seconds after loading feed
- Max **15–20 messages per session** (combined sends across follow-ups)
- Space out follow-ups: don't ping multiple people in rapid succession
- Natural delays between typing and sending (1–2 seconds)

---

## gog Auth Setup

If `gog auth list` returns empty, the user needs to set up Google OAuth credentials:

1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a project (or select existing)
3. Enable **Google Sheets API** (APIs & Services → Library)
4. Create OAuth credentials: APIs & Services → Credentials → Create → OAuth client ID → Desktop App
5. Download `client_secret_<id>.json`
6. Run:
   ```bash
   gog auth credentials set /path/to/client_secret.json
   gog auth add your@gmail.com --services sheets
   ```
7. A browser window will open — log in and grant access
8. Verify: `gog auth list`

**Fallback (no gog):** All sheet reads/writes can be done manually via browser — open the sheet in the openclaw browser and update cells directly. Less automated but functional.

---

## Session Limits

- Max 15–20 follow-up messages per session
- Log every send immediately to sheet (don't batch)
- If gog is unavailable, log to local `linkedin_followup_log.json` and sync to sheet next session

## [Additional Markdown]

### references/browser-workflow.md

# LinkedIn Follow-up — Browser Workflow

Browser profile: `openclaw` (isolated, LinkedIn logged in)

---

## Setup

1. Open snapshot to confirm LinkedIn is loaded:
   ```
   browser action=tabs profile=openclaw
   ```

2. If no LinkedIn tab is open:
   ```
   browser action=open profile=openclaw targetUrl=https://www.linkedin.com/feed/
   ```

3. Always start on feed before visiting any profile.

---

## Step 1 — Load Conversation Thread

### 1a. Navigate to feed (mandatory)
```
browser action=navigate profile=openclaw targetUrl=https://www.linkedin.com/feed/
```
Wait 2–4 seconds.

### 1b. Navigate to their profile
```
browser action=navigate profile=openclaw targetUrl=<linkedin_url_from_sheet>
```
Wait for profile to load.

### 1c. Click Message button
```
browser action=snapshot profile=openclaw  ← find the "Message" button ref
browser action=act profile=openclaw request={"kind":"click","ref":"<message_button_ref>"}
```

### 1d. Wait for conversation to load
```
browser action=act request={"kind":"wait","timeMs":2000}
```

---

## Step 2 — Scrape the Conversation Thread

Use JavaScript to extract all messages from the active bubble:

```javascript
const events = Array.from(document.querySelectorAll('.msg-s-message-list__event'));
const messages = [];
events.forEach(el => {
  const groups = el.querySelectorAll('.msg-s-event-listitem');
  groups.forEach(g => {
    const nameEl = g.closest('.msg-s-message-group')?.querySelector('.msg-s-message-group__profile-link');
    const bodyEl = g.querySelector('.msg-s-event-listitem__body');
    const timeEl = g.closest('.msg-s-message-group')?.querySelector('.msg-s-message-group__timestamp');
    if (bodyEl?.textContent?.trim()) {
      messages.push({
        sender: nameEl?.textContent?.trim() || 'unknown',
        time:   timeEl?.textContent?.trim() || '',
        text:   bodyEl.textContent.trim()
      });
    }
  });
});
return JSON.stringify(messages);
```

Run via:
```
browser action=act request={"kind":"evaluate","fn":"() => { /* paste JS above */ }"}
```

**If no messages returned:** The bubble may not be in active state. Try:
```javascript
// Check if conversation bubble is open
document.querySelector('.msg-overlay-conversation-bubble--is-active')?.textContent?.length
```

If still nothing, navigate directly to LinkedIn Messaging:
```
https://www.linkedin.com/messaging/?search=<name>
```

### Identify sender direction
After scraping, classify each message:
- Sender name matches "Madhur" → `SENT`
- Any other name → `RECEIVED`

---

## Step 3 — Read the Last Received Message

After scraping, identify the most recent message where sender is NOT Madhur.
This is the message to respond to.

Show to agent context:
```
Last received from [Name] at [time]:
"[message text]"
```

---

## Step 4 — Send the Follow-up

### 4a. Focus the compose field
```javascript
// Option A: Active bubble compose field
const active = document.querySelector('.msg-overlay-conversation-bubble--is-active .msg-form__contenteditable');
if (active) { active.focus(); return 'focused'; }

// Option B: If no active bubble, click Message button again first
```

### 4b. Type the message
```javascript
const active = document.querySelector('.msg-overlay-conversation-bubble--is-active .msg-form__contenteditable');
if (active) {
  active.focus();
  document.execCommand('insertText', false, '<drafted_message>');
  return 'typed';
}
```

### 4c. Confirm message content is correct (screenshot before sending)
```
browser action=screenshot profile=openclaw
```

### 4d. Send
```javascript
const btns = Array.from(document.querySelectorAll('button'));
const btn = btns.find(b =>
  b.textContent.trim() === 'Send' &&
  !b.disabled &&
  b.closest('.msg-overlay-conversation-bubble--is-active')
);
if (btn) { btn.click(); return 'sent'; }
return 'send button not found or disabled';
```

---

## Step 5 — Close the Bubble (optional)

After sending, close the conversation bubble to prevent stacking:
```javascript
const closeBtn = document.querySelector('.msg-overlay-conversation-bubble--is-active button[data-control-name="overlay.close_conversation_window"]')
  || Array.from(document.querySelectorAll('button')).find(b =>
      b.getAttribute('aria-label')?.includes('Close') &&
      b.closest('.msg-overlay-conversation-bubble--is-active')
    );
if (closeBtn) closeBtn.click();
```

---

## Step 6 — Update Sheet via gog

After confirmed send, update the row immediately. Get current conversation log (col O), append new entry, write back:

```bash
# Get current row data
gog sheets get <SHEET_ID> "Sheet1!A<ROW>:P<ROW>" --json

# Build updated values
# Update cols J (status), L (last updated), M (last reply date), N (last reply preview), O (conv log), P (next action)
gog sheets update <SHEET_ID> "Sheet1!J<ROW>" \
  --values-json '[["<new_status>"]]' --input USER_ENTERED

gog sheets update <SHEET_ID> "Sheet1!L<ROW>:P<ROW>" \
  --values-json '[["<ISO_TIMESTAMP>","<last_reply_date>","<last_reply_preview>","<updated_conv_log>","<next_action>"]]' \
  --input USER_ENTERED
```

---

## Common Issues

### Conversation not loading
- Ensure bubble is in active state (check for `--is-active` class)
- Try clicking Message button again
- If multiple bubbles are stacked, close others first

### Messages scraper returns empty
- Thread might use different DOM structure on newer LinkedIn versions
- Fallback: take a screenshot and read visually, then log manually

### Send button stays disabled
- Message field might not have focus
- Try `active.dispatchEvent(new Event('input', {bubbles: true}))` after inserting text

### gog update fails
- Check `gog auth list` — token may have expired
- Re-auth: `gog auth add your@gmail.com --services sheets --force-consent`
- Fallback: open sheet in browser and update manually

---

## Conversation Log Format

Append new entries to the existing log in col O:
```
[YYYY-MM-DD HH:MM SENT] <your message>
[YYYY-MM-DD HH:MM RECEIVED] <their message>
```

Example full log:
```
[2026-02-13 17:05 SENT] Hey Rishabh, we both had stints at CRED — small world! Congrats on the move to Google, well deserved.
[2026-02-13 17:05 SENT] I'm building an AI calling agent — give it a number + brief context, it handles the call end-to-end. Useful for follow-ups, research calls, vendor check-ins. Happy to show you a demo if it resonates.
[2026-02-15 09:30 RECEIVED] Hey Madhur! Sounds cool, how does it work exactly?
[2026-02-15 09:45 SENT] It works by...
```

When updating col O via gog, the entire log string is written back (old + new entries appended). Keep the format consistent so the follow-up skill can parse it in future sessions.

### references/sheet-schema.md

# CRM Sheet Schema

Sheet: **LinkedIn Outreach CRM**
ID: `1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM`
Tab: `Sheet1` (rename to `Outreach` when possible)

---

## Full Column Layout (A–P)

| Col | Field             | Written by         | Updated by         |
|-----|-------------------|--------------------|--------------------|
| A   | Date Sent         | linkedin-dm        | —                  |
| B   | Person Name       | linkedin-dm        | —                  |
| C   | Role / Title      | linkedin-dm        | linkedin-followup  |
| D   | Company           | linkedin-dm        | linkedin-followup  |
| E   | LinkedIn URL      | linkedin-dm        | —                  |
| F   | Relationship Hook | linkedin-dm        | —                  |
| G   | Opener Sent       | linkedin-dm        | —                  |
| H   | Pitch Sent        | linkedin-dm        | —                  |
| I   | Campaign          | linkedin-dm        | —                  |
| J   | Status            | linkedin-dm (Sent) | linkedin-followup  |
| K   | Notes             | linkedin-dm        | linkedin-followup  |
| L   | Last Updated      | linkedin-dm        | linkedin-followup  |
| M   | Last Reply Date   | —                  | linkedin-followup  |
| N   | Last Reply (200c) | —                  | linkedin-followup  |
| O   | Conversation Log  | —                  | linkedin-followup  |
| P   | Next Action       | —                  | linkedin-followup  |

---

## Adding Columns M–P (one-time setup)

Run once to add the new column headers:
```bash
gog sheets update 1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM "Sheet1!M1:P1" \
  --values-json '[["Last Reply Date","Last Reply (preview)","Conversation Log","Next Action"]]' \
  --input USER_ENTERED
```

---

## Status Lifecycle

```
Sent
 ├── Replied           ← they responded
 │    ├── Call Scheduled
 │    │    ├── Demo Done
 │    │    │    ├── Closed Won
 │    │    │    └── Closed Lost
 │    │    └── No Response (post-call)
 │    └── Follow Up Sent
 │         └── No Response
 └── No Response       ← never replied after follow-ups
```

---

## Querying the Sheet

### Get all rows as JSON
```bash
gog sheets get 1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM "Sheet1!A:P" --json
```

### Find rows needing follow-up (parse JSON output)
Filter by:
- `status == "Sent"` AND `lastUpdated < (today - 3 days)`
- `status == "Replied"` (needs response)
- `status == "Follow Up Sent"` AND `lastUpdated < (today - 5 days)`

### Update a single cell
```bash
# Update status in row 5
gog sheets update 1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM "Sheet1!J5" \
  --values-json '[["Replied"]]' --input USER_ENTERED
```

### Update multiple cells in a row (e.g. row 5, cols J–P)
```bash
gog sheets update 1eEZDGcr1dIbSC782mNkxvD7pVrF8rOFySWCVZ1RXkhM "Sheet1!J5:P5" \
  --values-json '[["Replied","2026-02-15","2026-02-15T09:30:00","Hey Madhur! Sounds cool, how does it work...","[2026-02-13 17:05 SENT] Hey Rishabh...\n[2026-02-15 09:30 RECEIVED] Hey Madhur!...","Demo offer pending"]]' \
  --input USER_ENTERED
```

---

## Reading Row Numbers

The JSON output from `gog sheets get` is 0-indexed. Row 1 in the sheet = index 0 in JSON (header). So:
- Row 2 (first data row) = JSON index 1
- Row N in sheet = JSON index N-1
- Sheet row number = JSON index + 1

When updating, use the **sheet row number** (e.g. `Sheet1!J2` = row 2 = first data row).

---

## Conversation Log Tips

- Stored as a multi-line string in col O
- Use `\n` as line separator when writing via gog
- When reading, split on `\n` to parse individual entries
- Entries format: `[YYYY-MM-DD HH:MM SENT/RECEIVED] message text`
- Keep entries under 5000 chars total per cell (Google Sheets cell limit is 50,000 chars, but keep it readable)
- For very long threads, truncate old SENT messages after 30 days but keep all RECEIVED messages

---

## Next Action Field (Col P)

Free-text notes for what should happen next. Examples:
- `Demo offer pending — waiting for reply`
- `Scheduled call 2026-02-20 3pm`
- `Sent Loom video — follow up in 2 days`
- `Not interested — archive`
- `Referred to their colleague Priya Singh`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "10madh",
  "slug": "linkedin-followup",
  "displayName": "LinkedIn Follow-up",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770985509296,
    "commit": "https://github.com/openclaw/skills/commit/4af6fc24e60bf4ac048cdab26a09b6534f498acb"
  },
  "history": []
}
```

