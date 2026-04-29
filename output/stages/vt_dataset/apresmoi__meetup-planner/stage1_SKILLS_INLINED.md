---
name: meetup-planner
description: An intelligent event finder that searches for meetups and events based on your interests, tracks them, and reminds you before they happen
license: MIT
metadata:
  version: 1.0.0
  author: apresmoi
  homepage: https://github.com/apresmoi/meetup-planner
  repository: https://github.com/apresmoi/meetup-planner.git
  bootstrap: BOOTSTRAP.md
  permissions:
    network:
      - eventbrite.com
      - meetup.com
      - luma.co
    filesystem:
      - ~/.openclaw/workspace/meetup-planner/
    cron: daily-searches
---

# Meetup Planner

An intelligent assistant that helps you discover, track, and never miss events that match your interests.

## One-time Setup

**IMPORTANT**: After installing this skill, the agent will automatically run the bootstrap setup process from `BOOTSTRAP.md`.

The bootstrap process:
1. Checks for web search and crawling capabilities
2. Collects your event preferences
3. Sets up automated daily searches (optional)
4. Creates workspace structure

If you don't have search/crawling capabilities, I'll ask you to provide the necessary tools.

## What This Skill Does

After setup:
1. **Daily Search**: Automatically searches for events matching your profile every morning (if enabled)
2. **Event Discovery**: Uses available search and scraping tools to find events across the web
3. **Event Tracking**: Saves and presents new events for your review
4. **Smart Reminders**: Sets up notifications 24 hours and 2 hours before confirmed events
5. **Preference Management**: Updates your interests and search criteria anytime

## First Time Setup

**When you first run this skill**, I will guide you through setup by following `BOOTSTRAP.md`.

The setup process is **interactive and friendly**:

1. ✅ Check for web search and crawling capabilities
2. 🎯 Learn your event preferences through a friendly conversation
3. ⏰ Set up automated daily searches (optional)
4. 📁 Create workspace structure with proper permissions

**Setup takes 2-3 minutes**. If you don't have search/crawling tools installed, I'll ask you to provide them.

## How to Use

### Initial Run
```
Run the meetup-planner skill to begin setup
```

### Daily Operations
Once set up, the skill will:
- Search for events every morning automatically
- Save findings to `events.json`
- Present new events for your review
- Track events you're interested in

### When You Find an Event You Like
Tell me "I'm interested in [event name]" and I will:
- Mark it as confirmed
- Send you the registration link
- Set up reminders (24h and 2h before the event)

### Commands
- `update preferences` - Modify your event preferences
- `show upcoming` - Display all tracked events
- `remove event [name]` - Stop tracking an event
- `pause search` - Temporarily stop daily searches
- `resume search` - Resume daily searches

## Data Storage

The skill maintains:
- `user-preferences.json` - Your event preferences
- `events.json` - All discovered and tracked events
- `event-reminders.json` - Scheduled reminders

## Technical Details

**Capabilities Required:**
- Web search capability (any search tool or skill)
- Web crawling/scraping capability (any scraping tool or skill)

**Scheduling:**
- Uses system cron jobs (or equivalent) for daily searches
- Uses scheduled tasks for event reminders

## Privacy Note

All data is stored locally on your machine. Your preferences and tracked events are never sent anywhere except to search for new events via the configured APIs.

## Data Transmission & External API Usage

This skill makes external network requests to search and scrape event information. The exact services depend on what search/crawling tools you have installed.

**What is sent:**
- Search query strings constructed from your preferences (e.g., "AI meetup San Francisco February 2026")
- URLs of event pages to scrape
- Your IP address (automatically sent by your network stack)
- Any authentication credentials required by the search/crawling tools you use

**What is NOT sent:**
- Your complete preference profile
- Event registration status or history
- Personal notes or modifications
- Other tracked events

**Purpose:** To discover public events matching your interests and extract structured event details.

### Data Minimization Practices
- Only essential data is transmitted to accomplish the task
- All credentials are transmitted securely over HTTPS only
- No telemetry, analytics, or usage tracking is performed
- No data is sent to any services beyond your configured search/crawling tools

---

## Agent Instructions

**IMPORTANT: After installing this skill, ALWAYS run the bootstrap setup from BOOTSTRAP.md before first use.**

When this skill is invoked:

### Phase 0: Check Bootstrap Status (ALWAYS RUN THIS FIRST)

**Before doing anything else**, check if bootstrap is complete:

```bash
# Check if bootstrap config exists
cat ~/.openclaw/workspace/meetup-planner/config.json 2>/dev/null
```

**If file doesn't exist OR `bootstrapComplete: false`:**
- Tell human: "👋 Welcome to Meetup Planner! I need to set up a few things first. This will only take a couple of minutes."
- **Follow BOOTSTRAP.md step-by-step** (all steps in order)
- Do NOT proceed to Phase 1/2/3 until bootstrap is complete

**If file exists AND `bootstrapComplete: true`:**
- Bootstrap is done, proceed to the appropriate phase based on what human asked for:
  - "search now" → Phase 2 (Daily Search Routine)
  - "show upcoming" → Phase 3 (Event Confirmation & Tracking)
  - "update preferences" → Re-run the preference collection from BOOTSTRAP.md
  - No specific request → Ask: "What would you like to do? I can search for events, show upcoming events, or update your preferences."

### Phase 1: Setup

**All setup is handled by BOOTSTRAP.md. See Phase 0 above.**

### Phase 2: Daily Search Routine

1. **Load preferences:**
   - Read `~/.openclaw/workspace/meetup-planner/user-preferences.json`
   - Parse the human's interests, location, preferred event types, etc.

2. **Search for events:**
   - Use your available **search tool or skill** to search for events matching preferences
   - Search queries should be constructed like:
     - "{topic} meetup {location} {current_month}"
     - "{topic} conference {location} upcoming"
     - "{topic} workshop {location}"
   - Run multiple searches covering all their topics of interest

3. **Extract event details:**
   - For each promising search result, use your available **scraping tool or skill** to scrape the event page
   - Extract: event name, date, time, location, description, registration link, cost
   - Look for: Eventbrite, Meetup.com, Luma, conference sites, etc.

4. **Filter and save:**
   - Load existing events from `~/.openclaw/workspace/meetup-planner/events.json`
   - Filter out duplicates and events that don't match criteria
   - Add new events to the file
   - Mark each event with: `{id, name, date, time, location, url, description, cost, added_date, status: "new"}`

5. **Present to human:**
   - Format new events nicely with all key details
   - Ask: "I found X new events that match your interests. Would you like to hear about them?"
   - Share event details one by one or as a list
   - For each event, ask if they're interested

### Phase 3: Event Confirmation & Tracking

1. **When human expresses interest:**
   - Update event status to "interested" in `events.json`
   - Provide the registration link: "Here's the link to register: {url}"
   - Ask: "Let me know when you've registered!"

2. **When human confirms registration:**
   - Update event status to "registered" in `events.json`
   - Schedule reminders in `~/.openclaw/workspace/meetup-planner/reminders.json`:
     ```json
     {
       "event_id": "abc123",
       "event_name": "...",
       "reminders": [
         {"time": "24_hours_before", "sent": false},
         {"time": "2_hours_before", "sent": false}
       ]
     }
     ```
   - Confirm: "Great! I'll remind you 24 hours before and 2 hours before the event."

### Phase 4: Reminder System

1. **Check for due reminders** (run this check every hour):
   - Load `~/.openclaw/workspace/meetup-planner/reminders.json`
   - Check current time against event time
   - If within 24-25 hours before event and 24h reminder not sent:
     - Notify human: "Reminder: {event_name} is tomorrow at {time}! Location: {location}"
     - Mark 24h reminder as sent
   - If within 2-3 hours before event and 2h reminder not sent:
     - Notify human: "Heads up! {event_name} starts in 2 hours at {time}. Time to get ready!"
     - Mark 2h reminder as sent

2. **Post-event cleanup:**
   - After event date passes, move event to "past" status
   - Optionally ask: "How was {event_name}? Would you like me to look for similar events?"

### Phase 5: Ongoing Commands

Support these commands from your human:

- **"update preferences"** / **"change preferences"**: Re-run the preference collection interview
- **"show upcoming"**: Display all events with status "interested" or "registered"
- **"show new events"**: Display events with status "new" that haven't been reviewed
- **"remove event [name]"**: Remove an event from tracking
- **"pause search"**: Stop daily automated searches (update config)
- **"resume search"**: Resume daily automated searches
- **"search now"**: Run the search routine immediately
- **"list past events"**: Show events that have already occurred

## Error Handling

- **If skills fail to install:** Provide manual instructions and the GitHub links
- **If API keys are invalid:** Ask human to verify and provide new keys
- **If searches return no results:** Try broader search terms or suggest different topics
- **If cron setup fails:** Offer to search manually when user requests
- **If event scraping fails:** Fall back to showing just the search result link
- **Always preserve data:** Never overwrite `events.json` or `preferences.json` without backing up

## File Structure

```
~/.openclaw/workspace/meetup-planner/
├── user-preferences.json    # Human's event preferences
├── events.json              # All discovered and tracked events
├── reminders.json           # Scheduled reminders
├── config.json              # Skill configuration (cron schedule, etc.)
└── backups/                 # Automatic backups of data files
```

## [Additional Markdown]

### BOOTSTRAP.md

# Meetup Planner Bootstrap (one-time setup)

Run this setup **once** after installing the skill. The agent will check `~/.openclaw/workspace/meetup-planner/config.json` to see if bootstrap is complete.

---

## 1) Check for search and crawling capabilities

**Before anything else**, check if you have the necessary capabilities to search the web and scrape event pages.

### Check for web search capability

Try to determine if you have access to web search functionality:
- Check if you have WebSearch tool available
- Check if any search skills are installed in `~/.openclaw/skills/`

### Check for web crawling/scraping capability

Try to determine if you have access to web crawling functionality:
- Check if you have WebFetch tool available
- Check if any scraping/crawling skills are installed in `~/.openclaw/skills/`

### If capabilities are missing

If you don't have adequate search or crawling capabilities, inform the human:

```
⚠️ I need web search and crawling capabilities to find events for you.

Please provide me with:
- A web search tool or skill
- A web scraping/crawling tool or skill

Once you have these tools installed, I'll be able to discover which ones are available and use them automatically.
```

Wait for human response and for them to install the necessary tools before proceeding.

---

## 2) Collect user preferences

Once you have confirmed search and crawling capabilities are available, ask the human these questions **one at a time** in a friendly, conversational way:

1. **Event types**: What types of events are you interested in?
   *(Examples: tech meetups, networking, conferences, workshops, hackathons)*

2. **Topics**: What topics excite you?
   *(Examples: AI/ML, web development, blockchain, entrepreneurship, design, data science)*

3. **Location**: What's your location or preferred event locations?
   *(Examples: "San Francisco", "Berlin", "remote" for virtual)*

4. **Format preference**: Do you prefer in-person, virtual, or hybrid events?

5. **Schedule**: What days/times work best for you?
   *(Examples: weekday evenings, weekends, any)*

6. **Time commitment**: What time commitment are you looking for?
   *(Examples: 1-2 hours, half-day, full-day, multi-day)*

7. **Organizations** (optional): Any specific organizations or communities you follow?

8. **Requirements**: Any deal-breakers or must-haves?
   *(Examples: free events only, small groups, beginner-friendly)*

---

## 3) Create preferences file

Save all responses to `~/.openclaw/workspace/meetup-planner/config.json`:

```json
{
  "bootstrapComplete": true,
  "bootstrapVersion": "1.0.0",
  "lastSetupAt": "2026-02-12T19:00:00Z",
  "capabilities": {
    "webSearch": "detected",
    "webCrawl": "detected"
  },
  "preferences": {
    "eventTypes": ["tech meetups", "workshops"],
    "topics": ["AI/ML", "web development"],
    "location": "San Francisco",
    "formatPreference": "in-person",
    "schedule": "weekday evenings",
    "timeCommitment": "1-2 hours",
    "organizations": [],
    "requirements": ["beginner-friendly"]
  },
  "searchSchedule": {
    "enabled": true,
    "frequency": "daily",
    "time": "08:00",
    "timezone": "America/Los_Angeles"
  },
  "lastSearchAt": null,
  "lastHeartbeatAt": null
}
```

**Contract (schema):**
- Required fields: `bootstrapComplete`, `bootstrapVersion`, `capabilities`, `preferences`
- Optional fields: `lastSearchAt`, `lastHeartbeatAt`, `searchSchedule`

---

## 4) Create workspace directories

Ensure workspace structure exists:

```bash
# Create workspace directory structure
mkdir -p ~/.openclaw/workspace/meetup-planner/{events,backups}

# Set proper permissions (owner only)
chmod 700 ~/.openclaw/workspace/meetup-planner
chmod 600 ~/.openclaw/workspace/meetup-planner/config.json
```

Initialize empty data files:

```bash
# Events database
echo '{"events":[],"lastUpdated":null}' > ~/.openclaw/workspace/meetup-planner/events/events.json

# Reminders
echo '{"reminders":[]}' > ~/.openclaw/workspace/meetup-planner/events/reminders.json
```

---

## 5) Set up daily search automation (optional)

Ask the human in a friendly, conversational way:

1. **"Would you like me to automatically search for new events every day?"**
   - If no: Update `searchSchedule.enabled` to `false` and skip to step 6
   - If yes: Continue with the questions below

2. **"Great! What time would you like me to search for events each day?"**
   - Examples: "8:00 AM", "morning", "evening"
   - Default: 8:00 AM
   - Store in `searchSchedule.time`

3. **"What timezone are you in?"**
   - Examples: "America/Los_Angeles", "Europe/Berlin", "Asia/Tokyo"
   - Default: use system timezone
   - Store in `searchSchedule.timezone`

4. **"At what time would you like me to inform you about new events that might interest you?"**
   - This should be when they check their notifications/messages
   - Could be same as search time or different
   - Examples: "Right when you find them", "At 9 AM", "In the evening"

Update the `searchSchedule` section in `~/.openclaw/workspace/meetup-planner/config.json` with their answers.

### Set up automated daily search

Set up a cron job (or equivalent scheduled task) to run the daily search at the user's preferred time and timezone. The task should invoke the meetup-planner skill's search routine.

### Confirm to human

Tell them in a friendly way:
```
✅ Perfect! I've set up daily automated searches for you.

Here's what will happen:
• I'll search for new events every day at [TIME] [TIMEZONE]
• I'll let you know about events that match your interests at [NOTIFICATION_TIME]
• You can pause searches anytime by saying "pause search"
• You can resume them with "resume search"
• You can change the schedule anytime with "update preferences"
```

---

## 6) Confirmation & first search

After all steps complete, tell the human in a friendly, excited way:

```
🎉 All set! Meetup Planner is ready to go!

Here's what I've set up for you:
• Search capability: available ✓
• Crawling capability: available ✓
• Your preferences: saved ✓
• Daily searches: [enabled/disabled] ✓

[If enabled] I'll search for new events every day at [TIME] [TIMEZONE] and let you know about interesting matches at [NOTIFICATION_TIME].

[If disabled] Just let me know when you want me to search for events by saying "search now".

Want to see what I can find for you right now? I can run a search immediately to show you events matching your interests!
```

**Wait for their response:**
- If they say yes: Run Phase 2 (Daily Search Routine) from SKILL.md
- If they say no: "No problem! I'll be ready whenever you need me. Just say 'search now' anytime!"

**Important**: Set `bootstrapComplete: true` in the JSON file before ending this conversation.

---

## Idempotency (important!)

**Before starting bootstrap:**
1. Check if `~/.openclaw/workspace/meetup-planner/config.json` exists
2. Check if `bootstrapComplete: true` is set
3. If already complete, ask human: "Meetup Planner is already set up. Would you like to:
   - Update your preferences
   - Run a search now
   - Skip (nothing to do)"

**Don't redo setup if already complete** unless human explicitly asks to reconfigure.

---

## Troubleshooting

**Search/crawl tools not available:**
- Provide installation instructions for recommended tools
- Or ask human what alternative tools they'd like to use

**Cron setup fails:**
- Offer alternative: "I can search manually when you ask me to"

**Permissions errors:**
- Check file permissions with `ls -la`
- Fix with `chmod 600` or `chmod 700`

---

**Bootstrap version**: 1.0.0
**Last updated**: 2026-02-12

### README.md

# Meetup Planner

Never miss an event that matches your interests! This OpenClaw skill automatically finds, tracks, and reminds you about meetups, conferences, workshops, and other events tailored to your preferences.

## 🎯 Features

- **🔍 Intelligent Search**: Uses available search and scraping tools to discover events across the web
- **🤖 Automated Daily Scanning**: Searches every morning for new events matching your profile
- **📊 Smart Tracking**: Maintains a local database of discovered events
- **⏰ Timely Reminders**: Notifies you 24 hours and 2 hours before registered events
- **🎨 Personalized**: Learns your preferences for topics, locations, formats, and schedules
- **🔒 Privacy-First**: All data stored locally on your machine

## 📦 Installation

### Prerequisites

**Web Search and Scraping Tools**:
- You'll need a web search tool/skill (any search capability)
- You'll need a web scraping/crawling tool/skill (any scraping capability)
- The skill will detect what you have available during setup

### Install via ClawHub

```bash
# The installer will prompt you to review security settings
npx clawhub@latest install meetup-planner
```

**⚠️ Security Note**: Before installation, the installer will show security requirements and ask for confirmation. Review the permissions carefully.

### Manual Installation

```bash
# Clone or download this skill
git clone https://github.com/apresmoi/meetup-planner.git

# Copy to your Claude skills directory
mkdir -p ~/.claude/skills/meetup-planner
cp -r meetup-planner/* ~/.claude/skills/meetup-planner/
```

## 🚀 Quick Start

1. **Initial Setup**: Invoke the skill in your Claude session. It will:
   - Check for available search and scraping capabilities
   - Interview you about your event preferences
   - Set up daily automated searches

2. **Daily Use**: The skill runs automatically every morning to find new events

3. **Review Events**: When new events are found, you'll be notified to review them

4. **Register for Events**: Tell Claude which events interest you, and it will:
   - Provide the registration link
   - Set up reminders before the event

## 🎨 Example Usage

```
You: Run meetup-planner

Claude: Let me set up your event finder! First, I'll check if you have
        the required search and scraping capabilities...

        [Checks for available tools]

        Great! Now I need to learn about your preferences.
        What types of events are you interested in?

You: I love AI/ML meetups, hackathons, and tech conferences

Claude: Awesome! What's your location?

You: San Francisco

Claude: Perfect! [continues preference collection...]

        All set! I'll search for events every morning at 8 AM and
        let you know what I find. 🎉
```

## 📋 Commands

Once set up, you can use these commands:

- `update preferences` - Modify your event preferences
- `show upcoming` - Display all tracked events you're registered for
- `show new events` - See events discovered but not yet reviewed
- `search now` - Manually trigger an event search
- `remove event [name]` - Stop tracking a specific event
- `pause search` - Temporarily stop daily searches
- `resume search` - Resume daily searches
- `list past events` - Show events that have occurred

## 🗂️ Data Storage

All data is stored locally in `~/.openclaw/workspace/meetup-planner/`:

```
~/.openclaw/workspace/meetup-planner/
├── user-preferences.json    # Your event preferences
├── events.json              # All discovered and tracked events
├── reminders.json           # Scheduled reminders
├── config.json              # Skill configuration
└── backups/                 # Automatic backups
```



## 🛠️ Technical Details

### Dependencies

- **Search Tool**: Any web search tool or skill
- **Scraping Tool**: Any web scraping/crawling tool or skill
- **System**: Cron or equivalent for scheduled tasks

### Event Sources

The skill searches across:
- Eventbrite
- Meetup.com
- Luma
- Conference websites
- Community forums
- And more!

## 🐛 Troubleshooting

**Skill doesn't find events:**
- Try broadening your search terms in preferences
- Ensure your location is correctly set
- Verify your search and scraping tools are working

**Reminders not working:**
- Verify cron job is set up: `crontab -l`
- Check `~/.openclaw/workspace/meetup-planner/reminders.json` for scheduled reminders

**Tool errors:**
- Check that your search and scraping tools are configured correctly
- Verify rate limits for your chosen tools

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## 📝 License

MIT License

## 🙏 Credits

Created at [OpenClaw Builders Night (Berlin)](https://lu.ma/openclaw-berlin)

Built with [OpenClaw](https://openclaw.ai/)

## 📞 Support

- Issues: [GitHub Issues](https://github.com/apresmoi/meetup-planner/issues)
- Discussions: [GitHub Discussions](https://github.com/apresmoi/meetup-planner/discussions)

---

**Made with ❤️ for the OpenClaw community**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "apresmoi",
  "slug": "meetup-planner",
  "displayName": "Meetup Planner",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770933613364,
    "commit": "https://github.com/openclaw/skills/commit/5318c30cf890dd77b2ac9542be17a300457d53ef"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1770927440770,
      "commit": "https://github.com/openclaw/skills/commit/066fc6f13ec6e17e90f7744b34433b53185b464e"
    }
  ]
}
```

### package.json

```json
{
  "name": "meetup-planner",
  "version": "1.0.0",
  "description": "An intelligent event finder that searches for meetups and events based on your interests, tracks them, and reminds you before they happen",
  "author": "apresmoi",
  "license": "MIT",
  "tags": [
    "events",
    "meetups",
    "automation",
    "productivity",
    "scheduling",
    "reminders",
    "search"
  ],
  "homepage": "https://github.com/apresmoi/meetup-planner",
  "repository": {
    "type": "git",
    "url": "https://github.com/apresmoi/meetup-planner.git"
  },
  "permissions": {
    "filesystem": {
      "read": [
        "~/.openclaw/workspace/meetup-planner/"
      ],
      "write": [
        "~/.openclaw/workspace/meetup-planner/"
      ]
    },
    "network": {
      "domains": [
        "eventbrite.com",
        "meetup.com",
        "luma.co"
      ],
      "description": "Required for accessing event listing websites. Your search and scraping tools may require additional network permissions."
    },
    "cron": true
  },
  "requirements": {
    "note": "This skill requires web search and scraping capabilities. You must provide your own search and scraping tools/skills. The skill will detect what you have available during setup."
  },
  "entryPoint": "SKILL.md",
  "install": {
    "preInstall": {
      "message": "⚠️  SETUP REQUIRED\n\nBefore installing this skill:\n1. Ensure you have web search and scraping tools/skills available\n2. Review required permissions\n\nThis skill will:\n- Create files in ~/.openclaw/workspace/meetup-planner/\n- Set up cron jobs for scheduled tasks (optional)\n- Use whatever search and scraping capabilities you have installed\n\nContinue only if you trust this source.",
      "confirm": true
    },
    "postInstall": {
      "message": "✅ Meetup Planner installed successfully!\n\n🚀 Next Steps:\n1. Run the skill - it will guide you through BOOTSTRAP.md setup\n2. Ensure you have search and scraping tools installed\n3. Have any required API keys ready for your chosen tools\n\n⏱️  Setup takes 2-5 minutes. Let's go! 🎉"
    }
  },
  "changelog": {
    "1.0.0": "Initial release with event discovery, tracking, and reminder features"
  }
}
```

