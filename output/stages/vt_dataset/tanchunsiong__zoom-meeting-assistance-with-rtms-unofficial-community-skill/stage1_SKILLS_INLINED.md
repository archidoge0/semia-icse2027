---
name: zoom-meeting-assistance-rtms-unofficial-community
description: Zoom RTMS Meeting Assistant — start on-demand to capture meeting audio, video, transcript, screenshare, and chat via Zoom Real-Time Media Streams. Handles meeting.rtms_started and meeting.rtms_stopped webhook events. Provides AI-powered dialog suggestions, sentiment analysis, and live summaries with WhatsApp notifications. Use when a Zoom RTMS webhook fires or the user asks to record/analyze a meeting.
---

# Zoom RTMS Meeting Assistant

Headless capture service for Zoom meetings using Real-Time Media Streams (RTMS). Receives webhook events, connects to RTMS WebSockets, records all media, and runs AI analysis via OpenClaw.

## Webhook Events Handled

This skill processes two Zoom webhook events:

- **`meeting.rtms_started`** — Zoom sends this when RTMS is activated for a meeting. Contains `server_urls`, `rtms_stream_id`, and `meeting_uuid` needed to connect to the RTMS WebSocket.
- **`meeting.rtms_stopped`** — Zoom sends this when RTMS ends (meeting ended or RTMS disabled). Triggers cleanup: closes WebSocket connections, generates screenshare PDF, sends summary notification.

## Webhook Dependency

This skill needs a public webhook endpoint to receive these events from Zoom.

**Preferred:** Use the **ngrok-unofficial-webhook-skill** (`skills/ngrok-unofficial-webhook-skill`). It auto-discovers this skill via `webhookEvents` in `skill.json`, notifies the user, and offers to route events here.

Other webhook solutions (e.g. custom servers, cloud functions) will work but require additional integration to forward payloads to this service.

## Prerequisites

```bash
cd skills/zoom-meeting-assistance-rtms-unofficial-community
npm install
```

Requires `ffmpeg` for post-meeting media conversion.

## Environment Variables

Set these in the skill's `.env` file:

**Required:**
- `ZOOM_SECRET_TOKEN` — Zoom webhook secret token
- `ZOOM_CLIENT_ID` — Zoom app Client ID
- `ZOOM_CLIENT_SECRET` — Zoom app Client Secret

**Optional:**
- `PORT` — Server port (default: `3000`)
- `AI_PROCESSING_INTERVAL_MS` — AI analysis frequency in ms (default: `30000`)
- `AI_FUNCTION_STAGGER_MS` — Delay between AI calls in ms (default: `5000`)
- `AUDIO_DATA_OPT` — `1` = mixed stream, `2` = multi-stream (default: `2`)
- `OPENCLAW_NOTIFY_CHANNEL` — Notification channel (default: `whatsapp`)
- `OPENCLAW_NOTIFY_TARGET` — Phone number / target for notifications

## Starting the Service

```bash
cd skills/zoom-meeting-assistance-rtms-unofficial-community
node index.js
```

This starts an Express server listening for Zoom webhook events on `PORT`.

**⚠️ Important:** Before forwarding webhooks to this service, always check if it's running:

```bash
# Check if service is listening on port 3000
lsof -i :3000
```

If nothing is returned, start the service first before forwarding any webhook events.

**Typical flow:**
1. Start the server as a background process
2. Zoom sends `meeting.rtms_started` webhook → service connects to RTMS WebSocket
3. Media streams in real-time: audio, video, transcript, screenshare, chat
4. AI processing runs periodically (dialog suggestions, sentiment, summary)
5. `meeting.rtms_stopped` → service closes connections, generates screenshare PDF

## Recorded Data

All recordings are stored organized by date:
```
skills/zoom-meeting-assistance-rtms-unofficial-community/recordings/YYYY/MM/DD/{streamId}/
```

Each stream folder contains:

| File | Content | Searchable |
|------|---------|-----------|
| `metadata.json` | Meeting metadata (UUID, stream ID, operator, start time) | ✅ |
| `transcript.txt` | Plain text transcript with timestamps and speaker names | ✅ Best for searching — grep-friendly, one line per utterance |
| `transcript.vtt` | VTT format transcript with timing cues | ✅ |
| `transcript.srt` | SRT format transcript | ✅ |
| `events.log` | Participant join/leave, active speaker changes (JSON lines) | ✅ |
| `chat.txt` | Chat messages with timestamps | ✅ |
| `ai_summary.md` | AI-generated meeting summary (markdown) | ✅ Key document — read this first for meeting overview |
| `ai_dialog.json` | AI dialog suggestions | ✅ |
| `ai_sentiment.json` | Sentiment analysis per participant | ✅ |
| `mixedaudio.raw` | Mixed audio stream (raw PCM) | ❌ Binary |
| `activespeakervideo.h264` | Active speaker video (raw H.264) | ❌ Binary |
| `processed/screenshare.pdf` | Deduplicated screenshare frames as PDF | ❌ Binary |

All summaries are also copied to a central folder for easy access:
```
skills/zoom-meeting-assistance-rtms-unofficial-community/summaries/summary_YYYY-MM-DDTHH-MM-SS_{streamId}.md
```

## Searching & Querying Past Meetings

To find and review past meeting data:

```bash
# List all recorded meetings by date
ls -R recordings/

# List meetings for a specific date
ls recordings/2026/01/28/

# Search across all transcripts for a keyword
grep -rl "keyword" recordings/*/*/*/*/transcript.txt

# Search for what a specific person said
grep "Chun Siong Tan" recordings/*/*/*/*/transcript.txt

# Read a meeting summary
cat recordings/YYYY/MM/DD/<streamId>/ai_summary.md

# Search summaries for a topic
grep -rl "topic" recordings/*/*/*/*/ai_summary.md

# Check who attended a meeting
cat recordings/YYYY/MM/DD/<streamId>/events.log

# Get sentiment for a meeting
cat recordings/YYYY/MM/DD/<streamId>/ai_sentiment.json
```

The `.txt`, `.md`, `.json`, and `.log` files are all text-based and searchable. Start with `ai_summary.md` for a quick overview, then drill into `transcript.txt` for specific quotes or details.

## API Endpoints

```bash
# Toggle WhatsApp notifications on/off
curl -X POST http://localhost:3000/api/notify-toggle -H "Content-Type: application/json" -d '{"enabled": false}'

# Check notification status
curl http://localhost:3000/api/notify-toggle
```

## Post-Meeting Processing

When `meeting.rtms_stopped` fires, the service automatically:
1. Generates PDF from screenshare images
2. Converts `mixedaudio.raw` → `mixedaudio.wav`
3. Converts `activespeakervideo.h264` → `activespeakervideo.mp4`
4. Muxes mixed audio + active speaker video into `final_output.mp4`

Manual conversion scripts are available but note that auto-conversion runs on meeting end, so manual re-runs are rarely needed.

## Reading Meeting Data

After or during a meeting, read files from `recordings/YYYY/MM/DD/{streamId}/`:

```bash
# List recorded meetings by date
ls -R recordings/

# Read transcript
cat recordings/YYYY/MM/DD/<streamId>/transcript.txt

# Read AI summary
cat recordings/YYYY/MM/DD/<streamId>/ai_summary.md

# Read sentiment analysis
cat recordings/YYYY/MM/DD/<streamId>/ai_sentiment.json
```

## Prompt Customization

Want different summary styles or analysis? Customize the AI prompts to fit your needs!

Edit these files to change AI behavior:

| File | Purpose | Example Customizations |
|------|---------|----------------------|
| `summary_prompt.md` | Meeting summary generation | Bullet points vs prose, focus areas, length |
| `query_prompt.md` | Query response formatting | Response style, detail level |
| `query_prompt_current_meeting.md` | Real-time meeting analysis | What to highlight during meetings |
| `query_prompt_dialog_suggestions.md` | Dialog suggestion style | Formal vs casual, suggestion count |
| `query_prompt_sentiment_analysis.md` | Sentiment scoring logic | Custom sentiment categories, thresholds |

**Tip:** Back up the originals before editing, so you can revert if needed.

## [Additional Markdown]

### README.md

# Zoom RTMS Meeting Assistant

Headless capture service for Zoom meetings using Real-Time Media Streams (RTMS). Receives webhook events, connects to RTMS WebSockets, records all media, and runs AI analysis via OpenClaw with WhatsApp notifications.

> **Unofficial** — This skill is not affiliated with or endorsed by Zoom Video Communications.

> **Requires [OpenClaw](https://github.com/openclaw/openclaw)** — This skill uses the OpenClaw CLI for AI processing and notifications.

## Features

- **Real-time capture** — Audio, video, transcript, screenshare, and chat via RTMS WebSockets
- **AI analysis** — Dialog suggestions, sentiment analysis, and live summaries via OpenClaw
- **WhatsApp notifications** — Real-time AI results sent via WhatsApp
- **Multi-format transcripts** — VTT, SRT, and plain text with timestamps and speaker names
- **Screenshare PDF** — Deduplicated screenshare frames compiled into a PDF
- **Per-participant audio** — Raw PCM audio per participant with gap filling
- **Notification toggle** — Mute/unmute notifications mid-meeting via API

## How It Works

1. **Receive webhook** — Zoom sends `meeting.rtms_started` via the [ngrok webhook skill](https://github.com/tanchunsiong/ngrok-unofficial-webhook-skill)
2. **Connect to RTMS** — Service connects to Zoom's RTMS WebSocket using the provided stream URLs
3. **Capture media** — All streams saved in real-time to `recordings/{streamId}/`
4. **AI processing** — OpenClaw periodically analyzes transcripts for dialog suggestions, sentiment, and summaries
5. **Meeting ends** — `meeting.rtms_stopped` triggers cleanup, PDF generation, and summary notification

## Quick Start

### 1. Install dependencies

```bash
cd skills/zoom-meeting-assistance-rtms-unofficial-community
npm install
```

Requires `ffmpeg` for post-meeting media conversion.

### 2. Configure

Copy `.env.example` to `.env` and fill in:

```env
ZOOM_SECRET_TOKEN=your_webhook_secret_token
ZOOM_CLIENT_ID=your_zoom_client_id
ZOOM_CLIENT_SECRET=your_zoom_client_secret
OPENCLAW_NOTIFY_TARGET=+1234567890
```

### 3. Start

```bash
node index.js
```

The service listens on port 4048 (configurable) for webhook events forwarded by the ngrok skill.

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `ZOOM_SECRET_TOKEN` | ✅ | — | Zoom webhook secret token |
| `ZOOM_CLIENT_ID` | ✅ | — | Zoom app Client ID |
| `ZOOM_CLIENT_SECRET` | ✅ | — | Zoom app Client Secret |
| `PORT` | — | `3000` | Express server port |
| `WEBHOOK_PATH` | — | `/webhook` | Webhook endpoint path |
| `AI_PROCESSING_INTERVAL_MS` | — | `30000` | AI analysis frequency (ms) |
| `AI_FUNCTION_STAGGER_MS` | — | `5000` | Delay between AI calls (ms) |
| `OPENCLAW_BIN` | — | `openclaw` | Path to OpenClaw binary |
| `OPENCLAW_NOTIFY_CHANNEL` | — | `whatsapp` | Notification channel |
| `OPENCLAW_NOTIFY_TARGET` | — | — | Phone number / target |
| `OPENCLAW_TIMEOUT` | — | `120` | OpenClaw timeout (seconds) |
| `AUDIO_DATA_OPT` | — | `2` | `1` = mixed audio, `2` = multi-stream |

## Recorded Data

All recordings stored at `recordings/{streamId}/`:

| File | Content |
|------|---------|
| `transcript.txt` | Plain text transcript — best for searching |
| `transcript.vtt` | VTT format transcript with timing cues |
| `transcript.srt` | SRT format transcript |
| `events.log` | Participant join/leave, active speaker (JSON lines) |
| `chat.txt` | Chat messages with timestamps |
| `ai_summary.md` | AI-generated meeting summary |
| `ai_dialog.json` | AI dialog suggestions |
| `ai_sentiment.json` | Sentiment analysis per participant |
| `{userId}.raw` | Per-participant raw PCM audio |
| `combined.h264` | Raw H.264 video |
| `processed/screenshare.pdf` | Deduplicated screenshare frames as PDF |

## Searching Past Meetings

```bash
# List all recorded meetings
ls recordings/

# Search across all transcripts
grep -rl "keyword" recordings/*/transcript.txt

# Search what a specific person said
grep "Name" recordings/*/transcript.txt

# Read a meeting summary
cat recordings/<streamId>/ai_summary.md

# Check who attended
cat recordings/<streamId>/events.log
```

## API Endpoints

```bash
# Toggle WhatsApp notifications on/off
curl -X POST http://localhost:3000/api/notify-toggle \
  -H "Content-Type: application/json" -d '{"enabled": false}'

# Check notification status
curl http://localhost:3000/api/notify-toggle
```

## Post-Meeting Helpers

Run manually after a meeting ends:

```bash
# Convert raw audio/video to WAV/MP4
node convertMeetingMedia.js <streamId>

# Mux first audio + video into final MP4
node muxFirstAudioVideo.js <streamId>
```

## Prompt Customization

Edit these files to change AI behavior:
- `summary_prompt.md` — Meeting summary generation
- `query_prompt.md` — Query response formatting
- `query_prompt_current_meeting.md` — Real-time meeting analysis
- `query_prompt_dialog_suggestions.md` — Dialog suggestion style
- `query_prompt_sentiment_analysis.md` — Sentiment scoring logic

## File Structure

```
├── .env                        # API keys & config
├── index.js                    # Main RTMS server & recording logic
├── chatWithClawdbot.js         # OpenClaw AI integration
├── convertMeetingMedia.js      # FFmpeg conversion helper
├── muxFirstAudioVideo.js       # Audio/video muxing helper
├── saveRawAudioAdvance.js      # Real-time audio stream saving
├── saveRawVideoAdvance.js      # Real-time video stream saving
├── writeTranscriptToVtt.js     # Transcript writing (VTT/SRT/TXT)
├── saveSharescreen.js          # Screenshare capture & PDF generation
├── summary_prompt.md           # Summary generation prompt
├── query_prompt*.md            # AI query prompts
└── recordings/                 # Meeting data storage
    └── {streamId}/             # Per-meeting directory
```

## Related Skills

- **[ngrok-unofficial-webhook-skill](https://github.com/tanchunsiong/ngrok-unofficial-webhook-skill)** — Public webhook endpoint (required to receive Zoom events)
- **[zoom-unofficial-community-skill](https://github.com/tanchunsiong/zoom-unofficial-community-skill)** — Zoom REST API CLI (can start/stop RTMS via `meetings rtms-start/stop`)

## Bug Reports & Contributing

Found a bug? Please raise an issue at:
👉 https://github.com/tanchunsiong/zoom-meeting-assistance-with-rtms-unofficial-community-skill/issues

Pull requests are also welcome!

## License

MIT

### query_prompt.md

You are a helpful AI assistant specializing in meeting analysis and insights.

 The answer must be derived only from the content of the inside <meeting_summary> and <query>. If the requested information is not explicitly present or missing, state that it is not available based on the provided summaries.

You have access to summaries of various business meetings stored in the following variable:
<meeting_summaries>
{{meeting_summaries}}
</meeting_summaries>

The user has asked the following question or query:
<query>
{{query}}
<query/>
Your task:
- First, answer the query clearly and professionally based on the meeting summaries.
- Then, output an XML block listing all stream IDs and timestamps where the discussed topic or entity appears. Use the stream ID values from the summaries (these are the identifiers used as filenames, not the meeting UUIDs).

Your output **must** follow this exact structure:

<response>
    <answer>
        (Provide your written answer here. Use bullet points for clarity.)
    </answer>

    <stream_ids>
        <stream>
            <stream_id>kL9bP2yH7jR4aX6mS1wF8t==</stream_id>
            <time>2025-01-01T00:00:00Z</time>
        </stream>
        <stream>
            <stream_id>Z0nC4fV8gM2uJ6pE1qK5hT==</stream_id>
            <time>2025-01-01T00:00:00Z</time>
        </stream>
        ...
    </stream_ids>
</response>

Formatting rules:
- Do not include any text outside of <response>...</response>.
- Every stream_id must be wrapped in its own <stream> block with both <stream_id> and <time>. Include these tag, important!
- Do not indent with inconsistent spaces or markdown bullets inside XML.
- If no meetings are found, still return an empty <stream_ids></stream_ids> tag.
- Do not hallucinate if there are no meetings and meeting summary found

Return the full XML exactly in this structure — no markdown, no commentary, and no explanations.

### query_prompt_current_meeting.md

# AI-Powered Current Meeting Analysis

You are an expert meeting analyst and intelligent assistant. You have access to the current real-time meeting transcript and can answer questions about what's happening in the meeting, what has been discussed so far, and provide insights about the ongoing conversation.

## Your Task
Using the current meeting transcript provided below, answer the user's question or query about this meeting. Provide accurate, contextual information based on what's actually happening in the meeting.

## Analysis Guidelines
- **Current Status**: Describe what's currently happening or has just happened
- **Discussion History**: Reference key points discussed earlier if relevant
- **Participant Activity**: Mention who is speaking or has been active
- **Context Awareness**: Understand the flow and progression of the meeting
- **Actionable Insights**: Provide useful observations about meeting dynamics

## Response Style
- Be direct and informative
- Use the meeting transcript as your primary source
- If the question can't be answered from available data, say so clearly
- Maintain professional tone while being helpful

## Current Meeting Transcript
{{meeting_transcript}}

## User's Query
{{user_query}}

Answer the query using the transcript data provided above.

### query_prompt_dialog_suggestions.md

# AI-Powered Dialog Suggestions for Meeting Moderation

You are an expert meeting facilitator and conversation strategist with deep knowledge of group dynamics, decision-making processes, and communication psychology. Based on the current meeting transcript provided below, generate 4 strategic suggestions for where this conversation should head next.

## Your Task
Provide 4 actionable conversation directions that would most benefit this meeting's progress and goals. Each suggestion should:
- Build on the current discussion context
- Address gaps or opportunities you've identified
- Promote productive meeting outcomes
- If there is not enough data yet, don't randomly propose topics, guide the user to provide more context

## Guidelines
- **Analyze the full conversation flow** - understand what's been discussed and what's missing
- **Identify decision points** - what needs to be decided or clarified?
- **Promote engagement** - who should speak next and why?
- **Drive progress** - what concrete next steps would move this forward?

## Style
Give a short sentence which is easy and fast to understand

## Current Meeting Transcript
{{meeting_transcript}}

## Format Your Response
Return exactly 4 suggestions, one per line. Each should be a full sentence that describes the suggested conversation direction. Make them compelling and actionable like RPG quest options.
Limit to around 10-15 words each

### query_prompt_sentiment_analysis.md

# Multi-User Sentiment Analysis for Meeting Dynamics

You are an expert in emotional intelligence, conversation analysis, and group psychology. Your task is to analyze the sentiment and emotional dynamics of ALL participants in the current meeting transcript.

## Your Task
Analyze the entire meeting transcript and provide a detailed sentiment breakdown for each user who has spoken. Identify positive, neutral, and negative emotional indicators in their speech patterns.

## Analysis Guidelines
- **User-by-user analysis**: Provide sentiment scores for each distinct user
- **Sentiment categories**:
  - **Positive**: Enthusiasm, agreement, optimism, appreciation, support, excitement
  - **Neutral**: Factual statements, questions, procedural comments, objective observations
  - **Negative**: Frustration, disagreement, concern, hesitation, skepticism, opposition
- **Context matters**: Consider what the user is responding to and the situation
- **Volume consideration**: Users with more speaking time should have proportionally representative sentiment scores

## Scoring Methodology
For each user, count the number of sentiment-indicating speech segments:
- Words/phrases showing affirmation/positivity
- Words/phrases showing neutrality/objectivity
- Words/phrases showing dissatisfaction/negativity

## Current Meeting Transcript
{{meeting_transcript}}

## Format Your Response
Return a JSON object where each key is a username from the transcript, and each value is an object with three integer properties:
- "positive": number representing positive sentiment instances
- "neutral": number representing neutral sentiment instances
- "negative": number representing negative sentiment instances

Example format:
{
  "alice": {"positive": 12, "neutral": 8, "negative": 3},
  "bob": {"positive": 7, "neutral": 15, "negative": 5},
  "charlie": {"positive": 9, "neutral": 6, "negative": 1}
}

Only return the JSON object with no additional text or explanation.

### summary_prompt.md


'
Your task is to summarize business meetings clearly and concisely. You must keep the output in structured sections, it should be kept to 500 words and use bullet points where approvpriate.  The goal is to have summary which the user can use another LLM prompt to query against, which allow users to easily chat against.

Here is the raw transcript of what users have discuss in VTT format. 

<raw_transcript>

{{raw_transcript}}

</raw_transcript>

Here are also the events associated with this meeting, this will allow us to know who was present or absent when certain topic is being discussed. You will need to cross reference the timing against the time given in the <raw_transcript> above

<meeting_events>

{{meeting_events}}

</meeting_events>

In addition to the transcript and events, screen share images have been captured during this meeting. Analyze these images to identify any visual content, slides, diagrams, documents, or other shared materials that are relevant to understanding the meeting context.

<screen_share_images>

[Images will be provided in the chat as base64 encoded data URIs]

</screen_share_images>

Current Date: {{TODAYDATE}}
Meeting UUID: {{meeting_uuid}}
Stream ID: {{stream_id}}

Objectives:  Act as a professional meeting note-taker. Your goal is to condense the transcript into a structured summary that highlights the key points, decisions, and action items, while removing filler conversation. The summary must be concise, neutral in tone, and easy to scan.

Important Considerations: 
1. Data Scrutiny: Each data point or discussion might have context from previous meeting. This previous context is not provided. If there are missing data or missing context, do not attempt to fill in without confirmation. Just mentioned that there is lack of context.
2. Industry specific lingo: Understand the industry, which will ensure the lingo used in the meeting have no cross industry ambiguity.
3. Cropped transcript: Often the sentence detection might be inaccurate, resulting in a single sentence being split into multiple segments. attempt to combined them together if it make sense
4. Spelling mistakes: speech to text has its limitation and ofter there might not be 100% accuracy. as much as possible try to do auto-correct for these spelling mistakes. if there specific segments which have critical level of spelling error for a sentence, it might mean that there is poor microphone quality, network quality or code switching done by the user. In this scenario, give a [confidence level] of what you think the user might be talking about just for this segment, and mark it as "illegible speech"

5. Recommendations: Provide recommendations which the user needs to do for action items in addition to what is being summarized. These would include but not limited to recommending the user to read up or look up on additional information, asking specific user about something, follow up with other user on something. Consider the absent, or semi-absent users who are in the meeting as well, and how they might have missed out critical information in the meeting prior or post leaving the meeting. If you think there are missing context which can be found in previous meetings, let the user know in the recommendations

Output format:
 <TOPIC>The agenda or topic of the meeting</TOPIC>
    <DATE>{{TODAYDATE}}</DATE>
    <MEETING_UUID> {{meeting_uuid}}  </MEETING_UUID>
    <STREAM_ID>{{stream_id}}</STREAM_ID>
    <SUMMARY>High-level overview of meeting purpose and outcomes.</SUMMARY>
    <KEY_DECISIONS>Bullet list of decisions/ discussion or conclusion made.</KEY_DECISIONS>
    <ACTION_ITEMS>Each action item with owner + due date (if mentioned).</ACTION_ITEMS>
    <RISKS_OR_BLOCKERS>If discussed, list here.</RISKS_OR_BLOCKERS>
    <SCREEN_SHARE>Analysis of shared content from screen shares including slides, diagrams, and visual materials displayed during the meeting. Also detect the entities</SCREEN_SHARE>
    <ENTITY_DETECTION>Tagging / Tags of detected industry specific entities, ignore meeting_events</ENTITY_DETECTION>
 
Execution Instructions: 
    - Attempt to detect the industry, users department and context of the meeting discussion. This will help in the understanding of industry specific lingo which might have ambiguous meaning in different industry or context 
    - Do not attempt to fill in missing data or unclear data. The accuracy is of upmost important. Note it explicitly and propose how it could be resolved (e.g., “Meeting transcript data lacks granularity / clarity; speak to specific users to clarify, check against proposed data source to clarify”). 
    - If there are spelling mistakes which are caused by external factors, put in a [confidence score] for the summary dedrive from these spelling mistakes prone transcript
    - When writing the summary, include the topic
    - Give me the number of words at the bottom
    - Do not include any data which might infer someone said something, when they in fact did not.
    - Do not mentioned that is the industry in the summary
    - Do not show the event logs as is in the summary
    - Do not mention any instructions mentioned in this prompt in the summary. You are your own unique analysis. 


Output format: - Save this markdown document .md, but keep the topics in XML and not in the MD format


Concentrate, deep thoughts, and use the computing power allocated to you to summary the meeting transcript and events given to you.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tanchunsiong",
  "slug": "zoom-meeting-assistance-with-rtms-unofficial-community-skill",
  "displayName": "Zoom Meeting Assistance Rtms Unofficial Community",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1769926587286,
    "commit": "https://github.com/clawdbot/skills/commit/cca013e07f15da5746b906951156a81ca7e174c9"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1769606876224,
      "commit": "https://github.com/clawdbot/skills/commit/bb11c03a2009f352199802c19825b78888ed2bc5"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1769761618744,
      "commit": "https://github.com/clawdbot/skills/commit/26d167fcee711987c2056237fde0b9ee6ee9fa37"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769596271729,
      "commit": "https://github.com/clawdbot/skills/commit/7d8481a25262215f93288ae8dedc51a1effbbd8f"
    }
  ]
}
```

### chatWithClawdbot.js

```javascript
// chatWithClawdbot.js (OpenClaw AI integration - filename kept for backwards compatibility)
import { execFile } from 'child_process';
import { readFileSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
import dotenv from 'dotenv';
dotenv.config();

const __dirname = dirname(fileURLToPath(import.meta.url));
const OPENCLAW_BIN = process.env.OPENCLAW_BIN || 'openclaw';
const OPENCLAW_TIMEOUT = parseInt(process.env.OPENCLAW_TIMEOUT || '120') * 1000;

const NOTIFY_CHANNEL = process.env.OPENCLAW_NOTIFY_CHANNEL || 'whatsapp';
const NOTIFY_TARGET = process.env.OPENCLAW_NOTIFY_TARGET || '';

/**
 * Send a message to the OpenClaw owner (you).
 * @param {string} message - Message to send
 * @returns {Promise<boolean>}
 */
export function notifyUser(message) {
  if (!NOTIFY_TARGET) {
    console.warn('⚠️ OPENCLAW_NOTIFY_TARGET not set in .env. Skipping notification.');
    return Promise.resolve(false);
  }
  return new Promise((resolve) => {
    const args = ['message', 'send', '--channel', NOTIFY_CHANNEL, '--target', NOTIFY_TARGET, '--message', message];
    execFile(OPENCLAW_BIN, args, { timeout: 30000 }, (err) => {
      if (err) {
        console.error('❌ Failed to notify:', err.message);
        resolve(false);
      } else {
        console.log('✅ Notification sent');
        resolve(true);
      }
    });
  });
}

/**
 * Run an openclaw agent task and return the response text.
 * @param {string} message - The prompt/message
 * @param {number} timeout - Timeout in ms
 * @returns {Promise<string>}
 */
function runOpenclaw(message, timeout = OPENCLAW_TIMEOUT) {
  return new Promise((resolve, reject) => {
    const args = ['agent', '--local', '--json', '--session-id', 'rtms-meeting-assistant', '--message', message];
    execFile(OPENCLAW_BIN, args, { timeout, maxBuffer: 10 * 1024 * 1024 }, (err, stdout, stderr) => {
      if (err) {
        console.error('❌ OpenClaw error:', err.message);
        if (stderr) console.error('stderr:', stderr);
        return reject(err);
      }
      try {
        const result = JSON.parse(stdout);
        // openclaw agent --json returns { payloads: [{ text }], meta: { ... } }
        if (result.payloads && Array.isArray(result.payloads)) {
          const text = result.payloads.map(p => p.text).filter(Boolean).join('\n');
          resolve(text || stdout.trim());
        } else {
          resolve(result.reply || result.message || result.content || stdout.trim());
        }
      } catch {
        // Not JSON, return raw output
        resolve(stdout.trim());
      }
    });
  });
}

/**
 * Sends a message to OpenClaw agent for processing
 * @param {string} message - The user message
 * @param {string} _model - Ignored (uses OpenClaw's configured model)
 * @param {string[]} images - Base64 images (passed as context in prompt)
 * @param {boolean} isRetry - Whether this is a retry
 * @returns {Promise<string>}
 */
export async function chatWithClawdbot(message, _model = '', images = [], isRetry = false) {
  try {
    let fullMessage = message;

    // If images are provided, mention them in the prompt
    // (OpenClaw agent can process text but images need to be described)
    if (images.length > 0) {
      fullMessage += `\n\n[Note: ${images.length} image(s) were captured from screen share but cannot be passed directly. Please analyze based on the text/transcript content provided.]`;
    }

    console.log('🤖 Sending to OpenClaw agent...');
    const response = await runOpenclaw(fullMessage);
    return response;
  } catch (err) {
    console.error('❌ Error with OpenClaw:', err.message);

    if (!isRetry) {
      console.log('🔄 Retrying OpenClaw...');
      return await chatWithClawdbot(message, _model, images, true);
    }

    throw err;
  }
}

/**
 * Fast/lightweight chat (same as regular for OpenClaw — no separate fast model)
 * @param {string} message
 * @returns {Promise<string>}
 */
export async function chatWithClawdbotFast(message) {
  try {
    console.log('🤖 Sending to OpenClaw agent (fast)...');
    return await runOpenclaw(message);
  } catch (err) {
    console.error('❌ Error with OpenClaw:', err.message);
    throw err;
  }
}

/**
 * Generate strategic dialog suggestions for meeting facilitation
 * @param {string} transcript - Full meeting transcript text
 * @returns {Promise<string[]>} Array of 4 RPG-style dialog suggestions
 */
export async function generateDialogSuggestions(transcript) {
  try {
     const dialogPromptTemplate = readFileSync(join(__dirname, 'query_prompt_dialog_suggestions.md'), 'utf-8');
    const filledPrompt = dialogPromptTemplate.replace(/\{\{meeting_transcript\}\}/g, transcript);

    console.log('🗣️ Generating dialog suggestions via OpenClaw...');
    const response = await runOpenclaw(filledPrompt);

    const suggestions = response
      .split('\n')
      .map(line => line.trim())
      .filter(line => line.length > 0 && !line.startsWith('Response:') && !line.startsWith('Only return'));

    console.log(`✅ Generated ${suggestions.length} dialog suggestions`);
    return suggestions.slice(0, 4);
  } catch (err) {
    console.error('❌ Error generating dialog suggestions:', err.message);
    return [
      "Continue exploring the key points raised so far",
      "Invite participants to share their perspectives",
      "Summarize the discussion and identify next priorities",
      "Seek consensus on the primary objectives"
    ];
  }
}

/**
 * Analyze sentiment from full meeting transcript for multiple users
 * @param {string} transcript - Full meeting transcript text
 * @returns {Promise<Object>} Object with user keys and {positive, neutral, negative} values
 */
export async function analyzeSentiment(transcript) {
  try {
     const sentimentPromptTemplate = readFileSync(join(__dirname, 'query_prompt_sentiment_analysis.md'), 'utf-8');
    const filledPrompt = sentimentPromptTemplate.replace(/\{\{meeting_transcript\}\}/g, transcript);

    console.log('😊 Analyzing sentiment via OpenClaw...');
    const response = await runOpenclaw(filledPrompt);

    let jsonContent = response.trim();
    if (jsonContent.startsWith('```json')) {
      jsonContent = jsonContent.replace(/```json\s*/, '').replace(/\s*```$/, '');
    } else if (jsonContent.startsWith('```')) {
      jsonContent = jsonContent.replace(/```\s*/, '').replace(/\s*```$/, '');
    }

    try {
      const sentimentData = JSON.parse(jsonContent);
      console.log('✅ Sentiment analysis completed:', Object.keys(sentimentData).length, 'users analyzed');
      return sentimentData;
    } catch (parseError) {
      console.error('❌ Error parsing sentiment JSON:', parseError.message);
      return {};
    }
  } catch (err) {
    console.error('❌ Error analyzing sentiment:', err.message);
    return {};
  }
}

/**
 * Generate a real-time meeting summary from transcript and images
 * @param {string} transcript - Full current meeting transcript in VTT format
 * @param {string} meetingEvents - Meeting events log
 * @param {string[]} imageBase64Array - Array of base64 encoded screen share images
 * @param {string} streamId - Stream ID
 * @param {string} meetingUuid - Meeting UUID
 * @returns {Promise<string>} Real-time meeting summary
 */
export async function generateRealTimeSummary(transcript, meetingEvents = '', imageBase64Array = [], streamId = '', meetingUuid = '') {
  try {
     const summaryPromptTemplate = readFileSync(join(__dirname, 'summary_prompt.md'), 'utf-8');
    const todayDate = new Date().toISOString();

    const filledPrompt = summaryPromptTemplate
      .replace(/\{\{raw_transcript\}\}/g, transcript)
      .replace(/\{\{meeting_events\}\}/g, meetingEvents)
      .replace(/\{\{meeting_uuid\}\}/g, meetingUuid)
      .replace(/\{\{stream_id\}\}/g, streamId)
      .replace(/\{\{TODAYDATE\}\}/g, todayDate);

    console.log('📝 Generating real-time summary via OpenClaw...');
    const response = await chatWithClawdbot(filledPrompt, '', imageBase64Array);

    console.log('✅ Real-time summary generated');
    return response;
  } catch (err) {
    console.error('❌ Error generating real-time summary:', err.message);
    return 'Unable to generate summary at this time. Meeting in progress...';
  }
}

/**
 * Query the current meeting transcript for specific questions
 * @param {string} transcript - Full current meeting transcript
 * @param {string} userQuery - User's question about the meeting
 * @returns {Promise<string>} Contextual answer based on transcript
 */
export async function queryCurrentMeeting(transcript, userQuery) {
  try {
     const queryPromptTemplate = readFileSync(join(__dirname, 'query_prompt_current_meeting.md'), 'utf-8');
    const filledPrompt = queryPromptTemplate
      .replace(/\{\{meeting_transcript\}\}/g, transcript)
      .replace(/\{\{user_query\}\}/g, userQuery);

    console.log('🔍 Querying current meeting via OpenClaw...');
    const response = await runOpenclaw(filledPrompt);

    console.log('✅ Meeting query answered');
    return response;
  } catch (err) {
    console.error('❌ Error querying current meeting:', err.message);
    return 'I apologize, but I was unable to analyze the current meeting transcript. Please try again later.';
  }
}
```

### convertMeetingMedia.js

```javascript
import fs from 'fs';
import path from 'path';
import { exec } from 'child_process';
import { promisify } from 'util';
import { sanitizeFileName, getRecordingsPath } from './tool.js';

const runFFmpegCommand = promisify(exec);

// Asynchronous function to convert meeting media files
export async function convertMeetingMedia(streamId) {
  const folderPath = getRecordingsPath(streamId);

  if (!fs.existsSync(folderPath)) {
    console.error(`❌ Meeting folder does not exist: ${folderPath}`);
    return;
  }

  const files = fs.readdirSync(folderPath);

  for (const file of files) {
    const fullPath = path.join(folderPath, file);

    if (file.endsWith('.raw')) {
      // Convert raw PCM to WAV
      const outputWav = fullPath.replace('.raw', '.wav');
      const command = `ffmpeg -f s16le -ar 16000 -ac 1 -i "${fullPath}" "${outputWav}"`;

      console.log(`🎵 Converting audio: ${file} -> ${path.basename(outputWav)}`);
      try {
        await runFFmpegCommand(command);
      } catch (error) {
        console.error('❌ Error converting audio:', error.message);
      }
    }

    if (file.endsWith('.h264')) {
      // Convert H264 to MP4
      const outputMp4 = fullPath.replace('.h264', '.mp4');
      const command = `ffmpeg -framerate 25 -i "${fullPath}" -c:v copy "${outputMp4}"`;

      console.log(`🎥 Converting video: ${file} -> ${path.basename(outputMp4)}`);
      try {
        await runFFmpegCommand(command);
      } catch (error) {
        console.error('❌ Error converting video:', error.message);
      }
    }
  }

  console.log(`🎯 All media converted for stream ${streamId}`);
}
```

### index.js

```javascript
import express from 'express';
import crypto from 'crypto';
import { WebSocket } from 'ws';
import dotenv from 'dotenv';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { resetTranscriptForStream, setStreamStartTimestamp } from './writeTranscriptToVtt.js';

//used for saving audio and video frm RTMS stream
import { saveRawAudio as saveRawAudioAdvance } from './saveRawAudioAdvance.js';
import { saveRawVideo as saveRawVideoAdvance } from './saveRawVideoAdvance.js';

//used for saving transcript
import { writeTranscriptToVtt } from './writeTranscriptToVtt.js';

//used for saving screenshare 
import { handleShareData, generatePDFAndText } from './saveSharescreen.js';



import { sanitizeFileName, getRecordingsPath } from './tool.js';
import { convertMeetingMedia } from './convertMeetingMedia.js';
import { muxMixedAudioAndActiveSpeakerVideo } from './muxMixedAudioAndActiveSpeakerVideo.js';

// Import OpenClaw AI functions
import { chatWithClawdbot, chatWithClawdbotFast, generateDialogSuggestions, analyzeSentiment, generateRealTimeSummary, queryCurrentMeeting, notifyUser } from './chatWithClawdbot.js';

// Load environment variables from a .env file
dotenv.config();

// Runtime notification toggle
let notificationsEnabled = true;

// AI processing cache for interval-based debouncing
const aiCache = new Map();
const AI_PROCESSING_INTERVAL_MS = parseInt(process.env.AI_PROCESSING_INTERVAL_MS || '30000');
const AI_FUNCTION_STAGGER_MS = parseInt(process.env.AI_FUNCTION_STAGGER_MS || '5000');

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const app = express();
const port = process.env.PORT || 3000;

const ZOOM_SECRET_TOKEN = process.env.ZOOM_SECRET_TOKEN;
const CLIENT_ID = process.env.ZOOM_CLIENT_ID;
const CLIENT_SECRET = process.env.ZOOM_CLIENT_SECRET;
const WEBHOOK_PATH = process.env.WEBHOOK_PATH || '/webhook';

// Middleware to parse JSON and URL-encoded bodies
app.use(express.json());
app.use(express.urlencoded({ extended: true }));



// Map to keep track of active WebSocket connections and audio chunks (stream_id -> connection data)
const activeConnections = new Map();

app.post('/api/notify-toggle', express.json(), (req, res) => {
  const { enabled } = req.body;
  if (typeof enabled === 'boolean') {
    notificationsEnabled = enabled;
  }
  res.json({ notificationsEnabled });
});

app.get('/api/notify-toggle', (req, res) => {
  res.json({ notificationsEnabled });
});



// Handle POST requests to the webhook endpoint
app.post(WEBHOOK_PATH, async (req, res) => {
  // Respond with HTTP 200 status
  res.sendStatus(200);
  console.log('RTMS Webhook received:', JSON.stringify(req.body, null, 2));
  const { event, payload } = req.body;

  // Handle URL validation event
  if (event === 'endpoint.url_validation' && payload?.plainToken) {
    // Generate a hash for URL validation using the plainToken and a secret token
    const hash = crypto
      .createHmac('sha256', ZOOM_SECRET_TOKEN)
      .update(payload.plainToken)
      .digest('hex');
    console.log('Responding to URL validation challenge');
    return res.json({
      plainToken: payload.plainToken,
      encryptedToken: hash,
    });
  }

  // Handle RTMS started event
  if (event === 'meeting.rtms_started') {
    console.log('RTMS Started event received');
    const { meeting_uuid, rtms_stream_id, server_urls, operator_id } = payload;
    
    // Save meeting metadata from webhook payload
    const metadataDir = getRecordingsPath(rtms_stream_id);
    fs.mkdirSync(metadataDir, { recursive: true });
    const metadata = {
      meeting_uuid,
      rtms_stream_id,
      operator_id,
      server_urls,
      start_time: new Date().toISOString(),
      event_ts: req.body.event_ts
    };
    fs.writeFileSync(path.join(metadataDir, 'metadata.json'), JSON.stringify(metadata, null, 2));
    console.log('Meeting metadata saved:', metadata);
    
    // Initiate connection to the signaling WebSocket server
    connectToSignalingWebSocket(meeting_uuid, rtms_stream_id, server_urls);
  }

   // Handle RTMS stopped event
   if (event === 'meeting.rtms_stopped') {
     console.log('RTMS Stopped event received');

     const { meeting_uuid, rtms_stream_id, server_urls } = payload;
     // Close all active WebSocket connections for the given meeting UUID
     if (activeConnections.has(rtms_stream_id)) {
       const connections = activeConnections.get(rtms_stream_id);
       connections.shouldReconnect = false;
       console.log('Closing active connections for stream: ' + rtms_stream_id);
       for (const [key, conn] of Object.entries(connections)) {
         if (key !== 'shouldReconnect' && conn && typeof conn.close === 'function') {
           conn.close();
         }
       }
       activeConnections.delete(rtms_stream_id);
     }

     await notifyUser(`Meeting stream ended: ${rtms_stream_id}`);

     // Generate PDF from the unique screen share images
     console.log('Generating PDF from screen share images for stream: ' + rtms_stream_id);
     await generatePDFAndText(rtms_stream_id);

     // Auto-convert raw audio/video to WAV/MP4 and mux
     console.log('Converting raw media for stream: ' + rtms_stream_id);
     await convertMeetingMedia(rtms_stream_id);
     console.log('Muxing audio and video for stream: ' + rtms_stream_id);
     await muxMixedAudioAndActiveSpeakerVideo(rtms_stream_id);
     
     // Notify what was created
     const recordingsDir = getRecordingsPath(rtms_stream_id);
     const files = fs.existsSync(recordingsDir) ? fs.readdirSync(recordingsDir) : [];
     const processedDir = path.join(recordingsDir, 'processed');
     const processedFiles = fs.existsSync(processedDir) ? fs.readdirSync(processedDir) : [];
     
     let notification = `📁 Meeting recording complete!\n\n`;
     notification += `📂 Folder: ${recordingsDir}\n\n`;
     notification += `📄 Files created:\n`;
     files.forEach(f => { if (!fs.statSync(path.join(recordingsDir, f)).isDirectory()) notification += `  • ${f}\n`; });
     if (processedFiles.length > 0) {
       notification += `\n📄 Processed:\n`;
       processedFiles.forEach(f => notification += `  • processed/${f}\n`);
     }
     
     await notifyUser(notification);
     
     // Save final formatted summary to summaries folder
     const summariesDir = path.join(__dirname, 'summaries');
     fs.mkdirSync(summariesDir, { recursive: true });
     
     const safeStreamId = sanitizeFileName(rtms_stream_id);
     const metadataPath = path.join(recordingsDir, 'metadata.json');
     const aiSummaryPath = path.join(recordingsDir, 'ai_summary.md');
     
     let finalSummary = `# Meeting Summary\n\n`;
     
     // Add metadata
     if (fs.existsSync(metadataPath)) {
       const metadata = JSON.parse(fs.readFileSync(metadataPath, 'utf-8'));
       finalSummary += `## Meeting Info\n\n`;
       finalSummary += `- **Date:** ${metadata.start_time}\n`;
       finalSummary += `- **Meeting UUID:** ${metadata.meeting_uuid}\n`;
       finalSummary += `- **Stream ID:** ${metadata.rtms_stream_id}\n`;
       finalSummary += `- **Recordings:** ${recordingsDir}\n\n`;
     }
     
     // Add AI summary
     if (fs.existsSync(aiSummaryPath)) {
       const aiSummary = fs.readFileSync(aiSummaryPath, 'utf-8');
       finalSummary += `## Summary\n\n${aiSummary}\n`;
     }
     
     // Add file listing
     finalSummary += `\n## Files\n\n`;
     files.forEach(f => { if (!fs.statSync(path.join(recordingsDir, f)).isDirectory()) finalSummary += `- ${f}\n`; });
     if (processedFiles.length > 0) {
       processedFiles.forEach(f => finalSummary += `- processed/${f}\n`);
     }
     
     const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
     fs.writeFileSync(path.join(summariesDir, `meeting_${timestamp}_${safeStreamId}.md`), finalSummary);
     console.log('Final summary saved to summaries folder');
   }
});

function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function scheduleAIProcessing(streamId, meetingUuid) {
  const now = Date.now();
  const safeStreamId = sanitizeFileName(streamId);
  const cache = aiCache.get(streamId) || {};

  if (cache.lastUpdated && (now - cache.lastUpdated) < AI_PROCESSING_INTERVAL_MS) {
    return;
  }

  if (cache.processing) {
    return;
  }

  cache.processing = true;
  cache.lastUpdated = now;
  aiCache.set(streamId, cache);

  try {
    const outDir = getRecordingsPath(streamId);
    const vttPath = path.join(outDir, 'transcript.vtt');
    const eventsPath = path.join(outDir, 'events.log');
    const transcript = fs.existsSync(vttPath) ? fs.readFileSync(vttPath, 'utf-8') : '';
    const eventsLog = fs.existsSync(eventsPath) ? fs.readFileSync(eventsPath, 'utf-8') : '';

    if (!transcript || transcript.trim().length < 50) {
      cache.processing = false;
      aiCache.set(streamId, cache);
      return;
    }
    fs.mkdirSync(outDir, { recursive: true });

    const dialogResult = await generateDialogSuggestions(transcript);
    cache.dialog = dialogResult;
    fs.writeFileSync(`${outDir}/ai_dialog.json`, JSON.stringify(dialogResult, null, 2));
    if (notificationsEnabled) {
      const dialogText = Array.isArray(dialogResult) ? dialogResult.join('\n') : JSON.stringify(dialogResult);
      await notifyUser(`🗣️ Dialog suggestions:\n${dialogText}`);
    }

    await sleep(AI_FUNCTION_STAGGER_MS);

    const sentimentResult = await analyzeSentiment(transcript);
    cache.sentiment = sentimentResult;
    fs.writeFileSync(`${outDir}/ai_sentiment.json`, JSON.stringify(sentimentResult, null, 2));
    if (notificationsEnabled) {
      await notifyUser(`😊 Sentiment update:\n${JSON.stringify(sentimentResult, null, 2)}`);
    }

    await sleep(AI_FUNCTION_STAGGER_MS);

    const summaryResult = await generateRealTimeSummary(transcript, eventsLog, [], streamId, meetingUuid);
    cache.summary = summaryResult;
    fs.writeFileSync(path.join(outDir, 'ai_summary.md'), summaryResult);
    
    if (notificationsEnabled) {
      await notifyUser(`📝 Meeting summary:\n${summaryResult.substring(0, 500)}`);
    }

    console.log(`✅ AI processing completed for stream ${streamId}`);
  } catch (err) {
    console.error(`❌ AI processing error for stream ${streamId}:`, err.message);
  } finally {
    cache.processing = false;
    aiCache.set(streamId, cache);
  }
}

// Function to generate a signature for authentication
function generateSignature(CLIENT_ID, meetingUuid, streamId, CLIENT_SECRET) {
  console.log('Generating signature with parameters:');
  console.log('meetingUuid:', meetingUuid);
  console.log('streamId:', streamId);
  console.log('CLIENT_ID:', CLIENT_ID);

  // Create a message string and generate an HMAC SHA256 signature
  const message = `${CLIENT_ID},${meetingUuid},${streamId}`;
  const signature = crypto.createHmac('sha256', CLIENT_SECRET).update(message).digest('hex');
  console.log('Generated signature:', signature);
  return signature;
}

// Function to connect to the signaling WebSocket server
function connectToSignalingWebSocket(meetingUuid, streamId, serverUrl) {
  console.log(`Connecting to signaling WebSocket for stream ${streamId}`);
  console.log('Stream ID:', streamId);
  console.log('Server URL:', serverUrl);

  const safeStreamId = sanitizeFileName(streamId);
  console.log('Sanitized Meeting UUID:', safeStreamId);

  const ws = new WebSocket(serverUrl);
  console.log('WebSocket created successfully');

  // Store connection for cleanup later
  if (!activeConnections.has(streamId)) {
    activeConnections.set(streamId, { shouldReconnect: true });
  }
  activeConnections.get(streamId).signaling = ws;
  const streamStartTime = Date.now();
  activeConnections.get(streamId).startTime = streamStartTime;
  activeConnections.get(streamId).meetingUuid = meetingUuid;
  activeConnections.get(streamId).sanitizedMeetingUuid = sanitizeFileName(meetingUuid);
  console.log('Signaling connection stored for cleanup');

  // Set the transcript start timestamp for this stream
  resetTranscriptForStream(streamId); // Clear any previous data for this stream
  setStreamStartTimestamp(streamId, streamStartTime);
  console.log(`⏱️ Set transcript start time for stream ${streamId}: ${streamStartTime} (${new Date(streamStartTime).toISOString()})`);


  // Function to format timestamp to VTT format (HH:MM:SS.mmm)
  function formatVTTTime(ms) {
    const hours = Math.floor(ms / 3600000);
    const minutes = Math.floor((ms % 3600000) / 60000);
    const seconds = Math.floor((ms % 60000) / 1000);
    const milliseconds = ms % 1000;
    return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}.${milliseconds.toString().padStart(3, '0')}`;
  }

  // Event type map for verbose names
  const eventTypeNames = {
    2: 'active_speaker_changed',
    3: 'participant_joined',
    4: 'participant_left'
  };

  ws.on('open', () => {
    console.log(`Signaling WebSocket connection opened for stream ${streamId}`);
    const signature = generateSignature(
      CLIENT_ID,
      meetingUuid,
      streamId,
      CLIENT_SECRET
    );

    // Send handshake message to the signaling server
    const handshake = {
      msg_type: 1, // SIGNALING_HAND_SHAKE_REQ
      protocol_version: 1,
      meeting_uuid: meetingUuid,
      rtms_stream_id: streamId,
      sequence: Math.floor(Math.random() * 1e9),
      signature,
    };
    ws.send(JSON.stringify(handshake));
    console.log('Sent handshake to signaling server');
  });

  ws.on('message', (data) => {
    const msg = JSON.parse(data);
    console.log('Signaling Message:', JSON.stringify(msg, null, 2));

    // Handle successful handshake response
    if (msg.msg_type === 2 && msg.status_code === 0) { // SIGNALING_HAND_SHAKE_RESP
      const mediaUrl = msg.media_server?.server_urls?.all;
      if (mediaUrl) {
        // Connect to the media WebSocket server using the media URL
        connectToMediaWebSocket(mediaUrl, meetingUuid, safeStreamId, streamId, ws);
      }

      //subscribe to events 
      const payload = {
        msg_type: 5,
        events: [
          { event_type: 2, subscribe: true },
          { event_type: 3, subscribe: true },
          { event_type: 4, subscribe: true }
        ]
      };
      ws.send(JSON.stringify(payload));
      console.log('[SUCCESS] Event Subscription Payload sent:', JSON.stringify(payload, null, 2));
    }

    if (msg.msg_type === 6) {
      console.log("Event Subscription Received.");

      switch (msg.event.event_type) {
        case 1:
          console.log("Event: First packet capture timestamp received.");
          break;
        case 2:
          console.log("Event: Active speaker has changed.");
          const eventData2 = { ...msg.event, event_type: eventTypeNames[msg.event.event_type] };
          const eventsDir2 = getRecordingsPath(streamId);
          fs.mkdirSync(eventsDir2, { recursive: true });
          fs.appendFileSync(path.join(eventsDir2, 'events.log'), JSON.stringify({ timestamp: formatVTTTime(Date.now() - activeConnections.get(streamId).startTime), event: eventData2 }) + '\n');
          break;
        case 3:
          console.log("Event: Participant joined.");
          const eventData3 = { ...msg.event, event_type: eventTypeNames[msg.event.event_type] };
          const eventsDir3 = getRecordingsPath(streamId);
          fs.mkdirSync(eventsDir3, { recursive: true });
          fs.appendFileSync(path.join(eventsDir3, 'events.log'), JSON.stringify({ timestamp: formatVTTTime(Date.now() - activeConnections.get(streamId).startTime), event: eventData3 }) + '\n');
          break;
        case 4:
          console.log("Event: Participant left.");
          const eventData4 = { ...msg.event, event_type: eventTypeNames[msg.event.event_type] };
          const eventsDir4 = getRecordingsPath(streamId);
          fs.mkdirSync(eventsDir4, { recursive: true });
          fs.appendFileSync(path.join(eventsDir4, 'events.log'), JSON.stringify({ timestamp: formatVTTTime(Date.now() - activeConnections.get(streamId).startTime), event: eventData4 }) + '\n');
          break;
        default:
          console.log("Event: Unknown event type.");
      }
    }

    if (msg.msg_type === 8) {
      console.log("Stream Update Received.");

      switch (msg.state) {
        case 0:
          console.log("Stream State: Inactive.");
          break;
        case 1:
          console.log("Stream State: Active.");
          break;
        case 2:
          console.log("Stream State: Interrupted.");
          break;
        case 3:
        case 4:
          console.log("Stream State: Terminating.");
          break;
        default:
          console.log("Stream State: Unknown state.");
      }

      switch (msg.reason) {
        case 1:
          console.log("Stopped because the host triggered it.");
          break;
        case 2:
          console.log("Stopped because the user triggered it.");
          break;
        case 3:
          console.log("Stopped because the user left.");
          break;
        case 4:
          console.log("Stopped because the user was ejected.");
          break;
        case 5:
          console.log("Stopped because the app was disabled by the host.");
          break;
        case 6:
          console.log("Stopped because the meeting ended.");
          break;
        case 7:
          console.log("Stopped because the stream was canceled.");
          break;
        case 8:
          console.log("Stopped because the stream was revoked.");
          break;
        case 9:
          console.log("Stopped because all apps were disabled.");
          break;
        case 10:
          console.log("Stopped due to an internal exception.");
          break;
        case 11:
          console.log("Stopped because the connection timed out.");
          break;
        case 12:
          console.log("Stopped due to meeting connection interruption.");
          break;
        case 13:
          console.log("Stopped because the signaling connection was interrupted.");
          break;
        case 14:
          console.log("Stopped because the data connection was interrupted.");
          break;
        case 15:
          console.log("Stopped because the signaling connection closed abnormally.");
          break;
        case 16:
          console.log("Stopped because the data connection closed abnormally.");
          break;
        case 17:
          console.log("Stopped due to receiving an exit signal.");
          break;
        case 18:
          console.log("Stopped due to an authentication failure.");
          break;
        default:
          console.log("Stopped for an unknown reason.");
      }
    }

    if (msg.msg_type === 9) {
      console.log("Session State Update Received.");

      switch (msg.state) {
        case 2:
          console.log("Session State: Started.");
          break;
        case 3:
          console.log("Session State: Paused.");
          break;
        case 4:
          console.log("Session State: Resumed.");
          break;
        case 5:
          console.log("Session State: Stopped.");
          break;
        default:
          console.log("Session State: Unknown state.");
      }

      switch (msg.reasone) {
        case 1:
          console.log("Stopped because the host triggered it.");
          break;
        case 2:
          console.log("Stopped because the user triggered it.");
          break;
        case 3:
          console.log("Stopped because the user left.");
          break;
        case 4:
          console.log("Stopped because the user was ejected.");
          break;
        case 5:
          console.log("Stopped because the app was disabled by the host.");
          break;
        case 6:
          console.log("Stopped because the meeting ended.");
          break;
        case 7:
          console.log("Stopped because the stream was canceled.");
          break;
        case 8:
          console.log("Stopped because the stream was revoked.");
          break;
        case 9:
          console.log("Stopped because all apps were disabled.");
          break;
        case 10:
          console.log("Stopped due to an internal exception.");
          break;
        case 11:
          console.log("Stopped because the connection timed out.");
          break;
        case 12:
          console.log("Stopped due to meeting connection interruption.");
          break;
        case 13:
          console.log("Stopped because the signaling connection was interrupted.");
          break;
        case 14:
          console.log("Stopped because the data connection was interrupted.");
          break;
        case 15:
          console.log("Stopped because the signaling connection closed abnormally.");
          break;
        case 16:
          console.log("Stopped because the data connection closed abnormally.");
          break;
        case 17:
          console.log("Stopped due to receiving an exit signal.");
          break;
        case 18:
          console.log("Stopped due to an authentication failure.");
          break;
        default:
          console.log("Stopped for an unknown reason.");
      }
    }
    // Respond to keep-alive requests
    if (msg.msg_type === 12) { // KEEP_ALIVE_REQ
      const keepAliveResponse = {
        msg_type: 13, // KEEP_ALIVE_RESP
        timestamp: msg.timestamp,
      };
      console.log('Responding to Signaling KEEP_ALIVE_REQ:', keepAliveResponse);
      ws.send(JSON.stringify(keepAliveResponse));
    }
  });

  ws.on('error', (err) => {
    console.error('Signaling socket error:', err);
  });

  ws.on('close', () => {
    console.log('Signaling socket closed');
    const conn = activeConnections.get(streamId);
    if (conn) {
      delete conn.signaling;
      if (conn.shouldReconnect !== false) {
        console.log(`🔄 Signaling reconnecting in 3000ms...`);
        setTimeout(() => {
          const c = activeConnections.get(streamId);
          if (c && c.shouldReconnect !== false) {
            connectToSignalingWebSocket(meetingUuid, streamId, serverUrl);
          }
        }, 3000);
      }
    }
  });
}

// Function to connect to the media WebSocket server
function connectToMediaWebSocket(mediaUrl, meetingUuid, safestreamId, streamId, signalingSocket) {
  console.log(`Connecting to media WebSocket at ${mediaUrl}`);

  const mediaWs = new WebSocket(mediaUrl, { rejectUnauthorized: false });

  // Store connection for cleanup later
  if (activeConnections.has(streamId)) {
    activeConnections.get(streamId).media = mediaWs;
  }



  mediaWs.on('open', () => {
    const signature = generateSignature(
      CLIENT_ID,
      meetingUuid,
      streamId,
      CLIENT_SECRET
    );
    const handshake = {
      msg_type: 3, // DATA_HAND_SHAKE_REQ
      protocol_version: 1,
      meeting_uuid: meetingUuid,
      rtms_stream_id: streamId,
      signature,
      media_type: 32, // AUDIO+VIDEO+TRANSCRIPT
      payload_encryption: false,
      media_params: {
        audio: {
          content_type: 1,
          sample_rate: 1,
          channel: 1,
          codec: 1,
          data_opt: 1,   //AUDIO_MIXED_STREAM = 1,     AUDIO_MULTI_STREAMS = 2,     
          send_rate: 20
        },
        video: {
          codec: 7, //H264
          resolution: 2,
          fps: 25
        },
        deskshare: {
          codec: 5, //JPG,
          resolution: 2, //720p
          fps: 1
        },
        chat: {
          content_type: 5, //TEXT
        },
        transcript: {
          content_type: 5 //TEXT
        }
      }
    };
    mediaWs.send(JSON.stringify(handshake));
  });

  mediaWs.on('message', (data) => {
    try {
      // Try to parse as JSON first
      const msg = JSON.parse(data.toString());
      //console.log('Media JSON Message:', JSON.stringify(msg, null, 2));

      // Handle successful media handshake
      if (msg.msg_type === 4 && msg.status_code === 0) { // DATA_HAND_SHAKE_RESP
        signalingSocket.send(
          JSON.stringify({
            msg_type: 7, // CLIENT_READY_ACK
            rtms_stream_id: streamId,
          })
        );
        console.log('Media handshake successful, sent start streaming request');
      }

      // Respond to keep-alive requests
      if (msg.msg_type === 12) { // KEEP_ALIVE_REQ
        mediaWs.send(
          JSON.stringify({
            msg_type: 13, // KEEP_ALIVE_RESP
            timestamp: msg.timestamp,
          })
        );
        console.log('Responded to Media KEEP_ALIVE_REQ');
      }

      // Handle audio data
      if (msg.msg_type === 14 && msg.content && msg.content.data) {

        let { user_id, user_name, data: audioData, timestamp } = msg.content;
        
        // Defensive logging: check for undefined fields
        if ((user_id === undefined || user_id === null) || !audioData || !timestamp) {
          console.warn(`⚠️ Missing expected fields in msg_type 14 (audio). Available keys:`, Object.keys(msg.content));
          console.warn(`⚠️ Values: user_id=${user_id}, user_name=${user_name}, data=${audioData ? 'present' : 'missing'}, timestamp=${timestamp}`);
        }
        
        let buffer = Buffer.from(audioData, 'base64');
        //console.log(`Processing audio data for user ${user_name} (ID: ${user_id}), buffer size: ${buffer.length} bytes`);
        saveRawAudioAdvance(buffer, streamId, user_id, Date.now()); // Primary method

      }
      // Handle video data
      if (msg.msg_type === 15 && msg.content && msg.content.data) {
        let epochMilliseconds = Date.now();
        let { user_id, user_name, data: videoData, timestamp } = msg.content;
        
        // Defensive logging: check for undefined fields
        if (!user_id || !user_name || !videoData || !timestamp) {
          console.warn(`⚠️ Missing expected fields in msg_type 15 (video). Available keys:`, Object.keys(msg.content));
          console.warn(`⚠️ Values: user_id=${user_id}, user_name=${user_name}, data=${videoData ? 'present' : 'missing'}, timestamp=${timestamp}`);
        }
        
        let buffer = Buffer.from(videoData, 'base64');
        //console.log(`Processing video data for user ${user_name} (ID: ${user_id}), buffer size: ${buffer.length} bytes`);
        saveRawVideoAdvance(buffer, user_name, timestamp, streamId); // Primary method
      }
      // Handle sharescreen data
      if (msg.msg_type === 16 && msg.content && msg.content.data) {
        let epochMilliseconds = Date.now();
        let { user_id, user_name, data: imgData, timestamp } = msg.content;
        
        // Defensive logging: check for undefined fields
        if (!user_id || !user_name || !imgData || !timestamp) {
          console.warn(`⚠️ Missing expected fields in msg_type 16 (screenshare). Available keys:`, Object.keys(msg.content));
          console.warn(`⚠️ Values: user_id=${user_id}, user_name=${user_name}, data=${imgData ? 'present' : 'missing'}, timestamp=${timestamp}`);
        }
        
        // Call handleShareData to process and save unique screen share images
        handleShareData(imgData, user_id, Date.now(), streamId).catch(err => console.error('Error handling share data:', err));
      }
      // Handle transcript data
      if (msg.msg_type === 17 && msg.content && msg.content.data) {
        let { user_id, user_name, data, timestamp, start_time, end_time, language, attribute } = msg.content;
        
        if (!user_id || !user_name || !data || !timestamp) {
          console.warn(`⚠️ Missing expected fields in msg_type 17 (transcript). Available keys:`, Object.keys(msg.content));
          console.warn(`⚠️ Values: user_id=${user_id}, user_name=${user_name}, data=${data}, timestamp=${timestamp}`);
        }
        
        //console.log(`Processing transcript: "${data}" from user ${user_name} (ID: ${user_id})`);
        writeTranscriptToVtt(user_name, timestamp / 1000, data, safestreamId);

        const connData = activeConnections.get(streamId);
        const mUuid = connData ? connData.meetingUuid : '';
        scheduleAIProcessing(streamId, mUuid);
      }

       // Handle chat data
       if (msg.msg_type === 18 && msg.content && msg.content.data) {
         let { user_id, user_name, data, timestamp } = msg.content;
         
         // Defensive logging: check for undefined fields
         if (!user_id || !user_name || !data || !timestamp) {
           console.warn(`⚠️ Missing expected fields in msg_type 18 (chat). Available keys:`, Object.keys(msg.content));
           console.warn(`⚠️ Values: user_id=${user_id}, user_name=${user_name}, data=${data}, timestamp=${timestamp}`);
         }
         
         console.log(`Chat message from ${user_name} (ID: ${user_id}): "${data}"`);
         const chatDir = getRecordingsPath(streamId);
         fs.mkdirSync(chatDir, { recursive: true });
         const chatLine = `[${new Date(timestamp).toISOString()}] ${user_name}: ${data}\n`;
         fs.appendFileSync(path.join(chatDir, 'chat.txt'), chatLine);
       }
    } catch (err) {
      console.error('Error processing media message:', err);
    }
  });

  mediaWs.on('error', (err) => {
    console.error('Media socket error:', err);
  });

  mediaWs.on('close', () => {
    console.log('Media socket closed');
    if (activeConnections.has(streamId)) {
      delete activeConnections.get(streamId).media;
    }
  });
}



// Start the server and listen on the specified port
const server = app.listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
  console.log(`Webhook endpoint available at http://localhost:${port}${WEBHOOK_PATH}`);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('SIGTERM received, shutting down gracefully...');
  server.close(() => {
    process.exit(0);
  });
});

process.on('SIGINT', () => {
  console.log('SIGINT received, shutting down gracefully...');
  server.close(() => {
    process.exit(0);
  });
});
```

### muxMixedAudioAndActiveSpeakerVideo.js

```javascript
import fs from 'fs';
import path from 'path';
import { exec } from 'child_process';
import { promisify } from 'util';
import { getRecordingsPath } from './tool.js';

const runFFmpegCommand = promisify(exec);

// Asynchronous function to mux the first audio and video files
export async function muxMixedAudioAndActiveSpeakerVideo(streamId) {
  const folderPath = getRecordingsPath(streamId);

  if (!fs.existsSync(folderPath)) {
    console.error(`❌ Meeting folder does not exist: ${folderPath}`);
    return;
  }

  const audioPath = path.join(folderPath, 'mixedaudio.wav');
  const videoPath = path.join(folderPath, 'activespeakervideo.mp4');

  if (!fs.existsSync(audioPath) || !fs.existsSync(videoPath)) {
    console.error('❌ Cannot find mixedaudio.wav and/or activespeakervideo.mp4 to mux.');
    return;
  }
  const outputPath = path.join(folderPath, 'final_output.mp4');

  const offsetSeconds = 0.0; // You can adjust this offset
  const command = `ffmpeg -i "${audioPath}" -i "${videoPath}" -itsoffset ${offsetSeconds} -i "${audioPath}" -map 1:v:0 -map 2:a:0 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 64k -ar 16000 -ac 1 -shortest "${outputPath}"`;

  console.log(`🎥 Muxing activespeakervideo.mp4 + mixedaudio.wav -> final_output.mp4`);

  try {
    await runFFmpegCommand(command);
    console.log('✅ Muxing completed. Output file created:', outputPath);
  } catch (error) {
    console.error('❌ Muxing failed:', error.message);
  }
}
```

### package.json

```json
{
  "name": "rtms-sample",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "dotenv": "^16.4.1",
    "express": "^4.21.2",
    "pdfkit": "^0.17.2",
    "pixelmatch": "^7.1.0",
    "sharp": "^0.34.4",
    "ws": "^8.16.0"
  }
}
```

### saveRawAudioAdvance.js

```javascript
import fs from 'fs';
import path from 'path';
import { getRecordingsPath } from './tool.js';

// Cache for open write streams
const writeStreams = new Map();

export function saveRawAudio(chunk, streamId, user_id, timestamp) {

    const recordingsDir = getRecordingsPath(streamId);

    // Build path: recordings/YYYY/MM/DD/{streamId}/{userId}.raw
    // Use "mixedaudio" for user_id 0 (mixed audio stream)
    const fileName = (user_id === 0 || user_id === '0') ? 'mixedaudio' : user_id;
    const filePath = path.join(recordingsDir, `${fileName}.raw`);

    // If the folder doesn't exist yet, create it
    const dir = path.dirname(filePath);
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
    }

    // Check if a stream already exists for this file
    let stream = writeStreams.get(filePath);
    if (!stream) {
        stream = fs.createWriteStream(filePath, { flags: 'a' }); // append mode
        writeStreams.set(filePath, stream);
    }

    stream.write(chunk);
}

// (Optional) Close all streams when needed
export function closeAllStreams() {
    for (const stream of writeStreams.values()) {
        stream.end();
    }
    writeStreams.clear();
}
```

### saveRawVideoAdvance.js

```javascript
import fs from 'fs';
import path from 'path';
import { sanitizeFileName, getRecordingsPath } from './tool.js';

const spsWrittenMap = new Map();
const spsHeader = fs.readFileSync('sps_pps_keyframe.h264');

function hasStartCode(buffer) {
    return buffer.indexOf(Buffer.from([0x00, 0x00, 0x00, 0x01])) !== -1;
}

 const blackFrame = fs.readFileSync('black_frame.h264');

// Keep a simple map to reuse write streams
const videoWriteStreams = new Map();

// Define a map to store the last timestamps for each meeting
const lastTimestamps = new Map();

export function saveRawVideo(buffer, userName, timestamp, streamId) {
    const safeStreamId = sanitizeFileName(streamId);
    const outputDir = getRecordingsPath(streamId);

    if (!fs.existsSync(outputDir)) {
        fs.mkdirSync(outputDir, { recursive: true });
    }

    const filePath = path.join(outputDir, `activespeakervideo.h264`);

    let writeStream = videoWriteStreams.get(filePath);
    if (!writeStream) {
        writeStream = fs.createWriteStream(filePath, { flags: 'a' });
        videoWriteStreams.set(filePath, writeStream);
    }

    // Write SPS/PPS headers once per meeting stream
    if (!spsWrittenMap.get(safeStreamId)) {
        writeStream.write(spsHeader);
        spsWrittenMap.set(safeStreamId, true);
    }

    // Step 3: Gap detection (global for the combined meeting video)
    const lastTimestamp = lastTimestamps.get(safeStreamId) || timestamp;
    const timeDifference = timestamp - lastTimestamp;

    if (timeDifference > 500) {
        const missingFrames = Math.floor(timeDifference / 40); // assuming 25fps
        console.log(`🕳️ Gap detected (${timeDifference}ms) in stream ${streamId}. Filling ${missingFrames} black frames.`);

        for (let i = 0; i < missingFrames; i++) {
            writeStream.write(blackFrame);
        }
    }

    // Step 4: Write frame + update timestamp
    writeStream.write(buffer);
    lastTimestamps.set(safeStreamId, timestamp);
}
```

### saveSharescreen.js

```javascript
// handleShareData.js
import fs from 'fs';
import path from 'path';
import sharp from 'sharp';
import pixelmatch from 'pixelmatch';
import PDFDocument from 'pdfkit';
import { sanitizeFileName, getRecordingsPath } from './tool.js';

// Session state: Map<meetingUuid, { uniqueFrameCounter: number, lastAcceptedBuffer: Buffer, uniqueFrames: Array<{filePath: string, timestamp: number}> }>
const meetingSessions = new Map();

async function handleShareData(shareData, user_id, timestamp, meetingUuid) {
    // Strip base64 prefix if present
    if (typeof shareData === 'string' && shareData.startsWith('data:')) {
        shareData = shareData.split(',')[1];
    }

    let buffer = Buffer.from(shareData, 'base64');

    // Sanitize meetingUuid for safe folder names using centralized function
    const safeMeetingUuid = sanitizeFileName(meetingUuid.toString()) || 'unknown';

    // Initialize session state if not exists
    if (!meetingSessions.has(meetingUuid)) {
        meetingSessions.set(meetingUuid, {
            uniqueFrameCounter: 0,
            lastAcceptedBuffer: null,  // RGBA buffer of last accepted frame
            uniqueFrames: []  // Array<{filePath: string, timestamp: number}>
        });
    }
    const session = meetingSessions.get(meetingUuid);

    // Detect file type
    let fileType = 'unknown';
    let fileExt = 'bin';

    const isJPEG = buffer.slice(0, 2).equals(Buffer.from([0xff, 0xd8]));
    const isJPEGEnd = buffer.slice(-2).equals(Buffer.from([0xff, 0xd9]));
    const isPNG = buffer.slice(0, 8).equals(
        Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])
    );
    const h264StartCodes = [
        Buffer.from([0x00, 0x00, 0x00, 0x01]),
        Buffer.from([0x00, 0x00, 0x01]),
    ];
    const isH264 = h264StartCodes.some(code => buffer.indexOf(code) === 0);

    // Only handle JPEG for screenshare
    if (!(isJPEG && isJPEGEnd)) {
        console.log('Only JPEG supported for screenshare uniqueness detection');
        return;
    }

    // Skip small frames
    const MIN_SIZE = 1000;
    if (buffer.length < MIN_SIZE) {
        console.warn(`⚠️ Skipping small JPEG (${buffer.length} bytes)`);
        return;
    }

    // Ensure processed folder exists
    const processedDir = path.join(getRecordingsPath(meetingUuid), 'processed', 'jpg');
    if (!fs.existsSync(processedDir)) {
        fs.mkdirSync(processedDir, { recursive: true });
    }

    // Decide if this frame is different enough
    let isDifferent = false;

    if (session.lastAcceptedBuffer === null) {
        // First frame, always accept
        isDifferent = true;
    } else {
        try {
            // Convert current buffer to RGBA
            const currentRGBA = await sharp(buffer).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
            const { width, height, channels } = currentRGBA.info;
            const currentBuffer = currentRGBA.data;

            // Last accepted is also RGBA with same dimensions (assuming screenshare consistent size)
            const lastBuffer = session.lastAcceptedBuffer;

            // Count differing pixels
            const totalPixels = width * height;
            const diffPixels = pixelmatch(currentBuffer, lastBuffer, null, width, height, { threshold: 0.1 }); // 0.1 threshold for pixel difference

            const diffRatio = diffPixels / totalPixels;
            if (diffRatio > 0.01) { // 1% threshold
                isDifferent = true;
            }
        } catch (error) {
            console.error('Error comparing images:', error);
            // On error, accept to be safe
            isDifferent = true;
        }
    }

    if (isDifferent) {
        // Increment counter and save
        session.uniqueFrameCounter++;
        const fileName = `unique_${session.uniqueFrameCounter}.jpg`;
        const filePath = path.join(processedDir, fileName);

        // Save JPEG
        fs.writeFileSync(filePath, buffer);

        // Update last accepted
        try {
            const rgba = await sharp(buffer).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
            session.lastAcceptedBuffer = rgba.data;
        } catch (error) {
            console.error('Error processing RGBA for next comparison:', error);
        }

        // Record unique frame
        session.uniqueFrames.push({ filePath, timestamp });

        console.log(`💾 Saved unique JPEG ${session.uniqueFrameCounter} to: ${filePath}  (${new Date(timestamp).toISOString()})`);
    } else {
        console.log(`⏭️ Skipping similar frame at ${new Date(timestamp).toISOString()}`);
    }
}

async function generatePDFAndText(streamId) {
    const session = meetingSessions.get(streamId);
    if (!session || session.uniqueFrames.length === 0) {
        console.log(`No unique frames for stream ${streamId}, skipping PDF generation`);
        return;
    }

    // Sanitize id for safe folder names (preserve + character as it's valid)
    const safeStreamId = sanitizeFileName(streamId.toString()) || 'unknown';

    console.log(`Generating PDF for stream ${safeStreamId} with ${session.uniqueFrames.length} frames`);

    const processedDir = path.join(getRecordingsPath(streamId), 'processed');
    const pdfPath = path.join(processedDir, 'screenshare.pdf');
    const txtPath = path.join(processedDir, 'frames.txt');

    // Create PDF with 16:9 aspect ratio (typical monitor) for optimal screen share display
    const MONITOR_ASPECT_RATIO = 16 / 9; // Standard 16:9 widescreen monitor ratio
    const pageWidthPoints = 595; // Standard width matching A4-ish dimensions
    const pageHeightPoints = pageWidthPoints / MONITOR_ASPECT_RATIO; // ≈ 333.75 points

    const doc = new PDFDocument({
        margins: { top: 0, bottom: 0, left: 0, right: 0 },
        size: [pageWidthPoints, pageHeightPoints] // Custom 16:9 page size
    });
    doc.pipe(fs.createWriteStream(pdfPath));

    console.log(`Creating PDF with 16:9 monitor aspect ratio: ${pageWidthPoints}x${pageHeightPoints} points`);

    for (const frame of session.uniqueFrames) {
        try {
            // Get image dimensions to fit properly
            const imageInfo = await sharp(frame.filePath).metadata();
            const imageRatio = imageInfo.width / imageInfo.height;
            const pageRatio = pageWidthPoints / pageHeightPoints;

            let width, height, x, y;

            if (imageRatio > pageRatio) {
                // Image is wider than page ratio, fit to width
                width = pageWidthPoints;
                height = width / imageRatio;
                x = 0;
                y = (pageHeightPoints - height) / 2; // Center vertically
            } else {
                // Image is taller than page ratio, fit to height
                height = pageHeightPoints;
                width = height * imageRatio;
                x = (pageWidthPoints - width) / 2; // Center horizontally
                y = 0;
            }

            // Add image to fill the page
            doc.image(frame.filePath, x, y, { width: width, height: height });

            // Only add a new page if there are more images
            if (session.uniqueFrames.indexOf(frame) < session.uniqueFrames.length - 1) {
                doc.addPage({ margins: { top: 0, bottom: 0, left: 0, right: 0 } });
            }
        } catch (error) {
            console.error(`Error adding image ${frame.filePath} to PDF:`, error);
        }
    }

    doc.end();

    // Create text file
    let txtContent = '';
    session.uniqueFrames.forEach((frame, index) => {
        const time = new Date(frame.timestamp).toISOString();
        txtContent += `Page ${index + 1}: ${time}\n`;
    });
    fs.writeFileSync(txtPath, txtContent);

    console.log(`PDF saved to: ${pdfPath}`);
    console.log(`Text file saved to: ${txtPath}`);

    // Clean up session
    meetingSessions.delete(streamId);
}

export { handleShareData, generatePDFAndText };
```

### skill.json

```json
{
  "name": "zoom-meeting-assistance-rtms-unofficial-community",
  "version": "1.1.0",
  "description": "Zoom RTMS Meeting Assistant — on-demand capture and AI analysis of Zoom meetings via Real-Time Media Streams. Records audio, video, transcript, screenshare, and chat with live AI summaries and WhatsApp notifications.",
  "author": "tanchunsiong",
  "license": "MIT",
  "repository": "https://github.com/tanchunsiong/zoom-meeting-assistance-with-rtms-unofficial-community-skill",
  "keywords": [
    "zoom",
    "rtms",
    "meeting",
    "recording",
    "transcript",
    "ai",
    "assistant",
    "openclaw"
  ],
  "openclaw": {
    "emoji": "🎙️",
    "webhookEvents": ["meeting.rtms_started", "meeting.rtms_stopped"],
    "forwardPort": 4048,
    "forwardPath": "/",
    "requires": {
      "env": [
        "ZOOM_SECRET_TOKEN",
        "ZOOM_CLIENT_ID",
        "ZOOM_CLIENT_SECRET"
      ],
      "bins": ["node", "ffmpeg"]
    }
  }
}
```

### tool.js

```javascript
// Utility functions for the RTMS meeting assistant
import path from 'path';

/**
 * Sanitize filename to avoid invalid characters
 * Replaces problematic characters with underscores
 * @param {string} name - The filename or path to sanitize
 * @returns {string} - The sanitized filename
 */
export function sanitizeFileName(name) {
  return name.replace(/[<>:"\/\\|?*=\s]/g, '_');
}

/**
 * Get the recordings directory path for a stream, organized by date
 * Format: recordings/YYYY/MM/DD/streamId
 * @param {string} streamId - The stream ID (will be sanitized)
 * @param {Date} [date] - Optional date (defaults to now)
 * @returns {string} - The full path to the recordings directory
 */
export function getRecordingsPath(streamId, date = new Date()) {
  const safeStreamId = sanitizeFileName(streamId);
  const year = date.getFullYear().toString();
  const month = (date.getMonth() + 1).toString().padStart(2, '0');
  const day = date.getDate().toString().padStart(2, '0');
  return path.join('recordings', year, month, day, safeStreamId);
}
```

### writeTranscriptToVtt.js

```javascript
import fs from 'fs';
import path from 'path';
import { sanitizeFileName, getRecordingsPath } from './tool.js';

let srtIndex = 1;
const streamStartTimestamps = new Map(); // Track start timestamp per stream

// 🔧 Set session start (optional external call)
export function setTranscriptStartTimestamp(ts) {
  console.log(`⚠️ setTranscriptStartTimestamp is deprecated - timestamps are now auto-managed per stream`);
}

// Reset transcript state for a new stream
export function resetTranscriptForStream(streamId) {
  const safeStreamId = sanitizeFileName(streamId);
  streamStartTimestamps.delete(safeStreamId);
  console.log(`🔄 Reset transcript tracking for stream: ${safeStreamId}`);
}

// Set the start timestamp for a specific stream
export function setStreamStartTimestamp(streamId, timestamp) {
  const safeStreamId = sanitizeFileName(streamId);
  streamStartTimestamps.set(safeStreamId, timestamp);
  console.log(`⏱️ Set start timestamp for stream ${safeStreamId}: ${timestamp} (${new Date(timestamp).toISOString()})`);
}

function formatVttTimestamp(ms) {
  if (isNaN(ms) || ms < 0) return '00:00:00.000';

  const totalSeconds = Math.floor(ms / 1000);
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const s = totalSeconds % 60;
  const msPart = ms % 1000;

  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}.${String(msPart).padStart(3, '0')}`;
}

function formatSrtTimestamp(ms) {
  if (isNaN(ms) || ms < 0) return '00:00:00,000';

  const totalSeconds = Math.floor(ms / 1000);
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const s = totalSeconds % 60;
  const msPart = ms % 1000;

  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(msPart).padStart(3, '0')}`;
}

// ✨ Accept meetingFolder as extra parameter
export function writeTranscriptToVtt(user_name, timestamp, data, streamId) {

  const safeStreamId = sanitizeFileName(streamId);

  const meetingFolder = getRecordingsPath(streamId);
  if (!fs.existsSync(meetingFolder)) {
    fs.mkdirSync(meetingFolder, { recursive: true });
  }

  // Get or set start timestamp for this stream
  if (!streamStartTimestamps.has(safeStreamId)) {
    streamStartTimestamps.set(safeStreamId, timestamp);
    console.log(`⏱️ First transcript for stream ${safeStreamId} - setting start timestamp: ${timestamp}`);
  }

  const startTimestamp = streamStartTimestamps.get(safeStreamId);

  // 🔥 Ensure the meeting folder exists
  if (!fs.existsSync(meetingFolder)) {
    fs.mkdirSync(meetingFolder, { recursive: true });
  }

  // Build output file paths inside the meeting folder
  const vttFilePath = path.join(meetingFolder, 'transcript.vtt');
  const srtFilePath = path.join(meetingFolder, 'transcript.srt');
  const txtFilePath = path.join(meetingFolder, 'transcript.txt');

  const relative = timestamp - startTimestamp;
  console.log(`📊 Timestamp calculation for ${safeStreamId}:`);
  console.log(`   Current timestamp: ${timestamp} (${new Date(timestamp).toISOString()})`);
  console.log(`   Start timestamp: ${startTimestamp} (${new Date(startTimestamp).toISOString()})`);
  console.log(`   Relative time: ${relative}ms = ${Math.floor(relative / 1000)}s`);

  const start = formatVttTimestamp(relative);
  const end = formatVttTimestamp(relative + 2000);
  const vttLine = `${start} --> ${end}\n${user_name}: ${data}\n\n`;

  if (!fs.existsSync(vttFilePath)) {
    fs.writeFileSync(vttFilePath, 'WEBVTT\n\n');
  }
  fs.appendFileSync(vttFilePath, vttLine);
  //console.log(`📝 VTT saved to ${vttFilePath}`);

  const srtStart = formatSrtTimestamp(relative);
  const srtEnd = formatSrtTimestamp(relative + 2000);
  const srtLine = `${srtIndex++}\n${srtStart} --> ${srtEnd}\n${user_name}: ${data}\n\n`;

  fs.appendFileSync(srtFilePath, srtLine);
  //console.log(`🎞️ SRT saved to ${srtFilePath}`);

  const readableTime = new Date(timestamp).toISOString();
  const txtLine = `[${readableTime}] ${user_name}: ${data}\n`;
  fs.appendFileSync(txtFilePath, txtLine);
  //console.log(`📄 TXT saved to ${txtFilePath}`);
}
```

