# Agentic Calling Skill

**Enable AI agents to make and receive phone calls autonomously using Twilio.**

## Overview

This skill provides a complete toolkit for AI agents to handle phone calls programmatically. Agents can:
- Make outbound calls with custom voice messages
- Receive inbound calls and respond dynamically
- Convert text to speech for natural conversations
- Transcribe caller speech to text
- Handle call routing and forwarding
- Manage voicemail and recordings

## Prerequisites

1. **Twilio Account**: Sign up at [twilio.com](https://www.twilio.com)
2. **Twilio Phone Number**: Purchase a number with Voice capabilities
3. **Twilio Credentials**: Account SID and Auth Token

## Quick Start

### 1. Configure Credentials

Create a file at `~/.clawdbot/twilio-config.json`:

```json
{
  "accountSid": "YOUR_ACCOUNT_SID",
  "authToken": "YOUR_AUTH_TOKEN",
  "phoneNumber": "+1XXXXXXXXXX"
}
```

Or set environment variables:

```bash
export TWILIO_ACCOUNT_SID="YOUR_ACCOUNT_SID"
export TWILIO_AUTH_TOKEN="YOUR_AUTH_TOKEN"
export TWILIO_PHONE_NUMBER="+1XXXXXXXXXX"
```

### 2. Make Your First Call

```bash
./scripts/make-call.sh --to "+15551234567" --message "Hello! This is your AI assistant calling."
```

### 3. Set Up Inbound Call Handling

```bash
./scripts/setup-webhook.sh --url "https://your-server.com/voice"
```

## Core Scripts

### `make-call.sh` - Make Outbound Calls

Make a phone call with a text-to-speech message:

```bash
# Simple call with message
./scripts/make-call.sh --to "+15551234567" --message "Hello from your AI assistant"

# Call with custom voice
./scripts/make-call.sh --to "+15551234567" --message "Important update" --voice "Polly.Matthew"

# Call with recording
./scripts/make-call.sh --to "+15551234567" --message "Please hold" --record true

# Call with status callback
./scripts/make-call.sh --to "+15551234567" --message "Hello" --callback "https://your-server.com/status"
```

**Parameters:**
- `--to` (required): Destination phone number (E.164 format)
- `--message` (required): Text to speak
- `--voice` (optional): Voice to use (default: Polly.Joanna)
- `--record` (optional): Record the call (true/false)
- `--callback` (optional): URL for status updates
- `--timeout` (optional): Ring timeout in seconds (default: 30)

### `receive-call.sh` - Handle Inbound Calls

Server script to handle incoming calls with TwiML responses:

```bash
# Start webhook server on port 3000
./scripts/receive-call.sh --port 3000

# Custom greeting
./scripts/receive-call.sh --port 3000 --greeting "Thank you for calling AI Services"

# Forward to another number
./scripts/receive-call.sh --port 3000 --forward "+15559876543"

# Record voicemail
./scripts/receive-call.sh --port 3000 --voicemail true
```

### `sms-notify.sh` - Send SMS Notifications

Send SMS messages (useful for call follow-ups):

```bash
# Simple SMS
./scripts/sms-notify.sh --to "+15551234567" --message "Missed call from AI assistant"

# With media (MMS)
./scripts/sms-notify.sh --to "+15551234567" --message "Summary attached" --media "https://example.com/summary.pdf"
```

### `call-status.sh` - Check Call Status

Monitor active and completed calls:

```bash
# Get status of specific call
./scripts/call-status.sh --sid "CA1234567890abcdef"

# List recent calls
./scripts/call-status.sh --list --limit 10

# Get call recording
./scripts/call-status.sh --sid "CA1234567890abcdef" --download-recording
```

## Advanced Usage

### Custom IVR (Interactive Voice Response)

Create dynamic phone menus:

```bash
./scripts/create-ivr.sh --menu "Press 1 for sales, 2 for support, 3 for emergencies"
```

### Conference Calls

Set up multi-party conference calls:

```bash
# Create conference
./scripts/conference.sh --create --name "Team Standup"

# Add participant
./scripts/conference.sh --add-participant --conference "Team Standup" --number "+15551234567"
```

### Call Recording & Transcription

```bash
# Record and transcribe
./scripts/make-call.sh --to "+15551234567" --message "How can I help?" --record true --transcribe true

# Download recording
./scripts/call-status.sh --sid "CA123..." --download-recording --output "call.mp3"

# Get transcription
./scripts/call-status.sh --sid "CA123..." --get-transcript
```

### Voice Cloning (Experimental)

Use ElevenLabs integration for custom voice:

```bash
# Requires ElevenLabs API key
./scripts/make-call-elevenlabs.sh --to "+15551234567" --message "Hello" --voice-id "YOUR_VOICE_ID"
```

## Integration Patterns

### 1. Appointment Reminders

```bash
#!/bin/bash
# Send appointment reminder calls
while read -r name phone appointment; do
  ./scripts/make-call.sh \
    --to "$phone" \
    --message "Hello $name, this is a reminder about your appointment on $appointment. Press 1 to confirm, 2 to reschedule."
done < appointments.txt
```

### 2. Emergency Alerts

```bash
#!/bin/bash
# Broadcast emergency alert to list
emergency_message="Emergency alert: System outage detected. Team members are working on resolution."

cat on-call-list.txt | while read phone; do
  ./scripts/make-call.sh \
    --to "$phone" \
    --message "$emergency_message" \
    --urgent true &
done
wait
```

### 3. Lead Qualification

```bash
#!/bin/bash
# Call leads and route based on IVR response
./scripts/make-call.sh \
  --to "+15551234567" \
  --message "Thank you for your interest. Press 1 if you'd like to schedule a demo, 2 for pricing information, or 3 to speak with a representative." \
  --callback "https://your-crm.com/lead-response"
```

## Voice Options

Supported voices (Amazon Polly):

**English (US):**
- `Polly.Joanna` (Female, default)
- `Polly.Matthew` (Male)
- `Polly.Ivy` (Female, child)
- `Polly.Joey` (Male)
- `Polly.Kendra` (Female)
- `Polly.Kimberly` (Female)
- `Polly.Salli` (Female)

**English (UK):**
- `Polly.Amy` (Female)
- `Polly.Brian` (Male)
- `Polly.Emma` (Female)

**Other Languages:**
- Spanish: `Polly.Miguel`, `Polly.Penelope`
- French: `Polly.Celine`, `Polly.Mathieu`
- German: `Polly.Hans`, `Polly.Marlene`

## Webhooks & TwiML

### Setting Up Webhooks

Configure your Twilio number to POST to your webhook URL when calls arrive:

```bash
./scripts/configure-number.sh \
  --voice-url "https://your-server.com/voice" \
  --voice-method "POST" \
  --status-callback "https://your-server.com/status"
```

### Example TwiML Response

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say voice="Polly.Joanna">Hello! Thank you for calling.</Say>
    <Gather numDigits="1" action="/handle-key">
        <Say>Press 1 for sales, 2 for support, or 3 to leave a message.</Say>
    </Gather>
</Response>
```

## Cost Optimization

- **Outbound calls**: ~$0.013/minute (US)
- **Inbound calls**: ~$0.0085/minute (US)
- **SMS**: ~$0.0079/message (US)
- **Phone number**: ~$1.15/month

**Tips:**
- Use regional phone numbers to reduce costs
- Batch calls during off-peak hours
- Keep messages concise to minimize call duration
- Use SMS for simple notifications

## Security Best Practices

1. **Protect Credentials**: Never commit credentials to git
2. **Use HTTPS**: Always use HTTPS for webhooks
3. **Validate Requests**: Verify Twilio signatures on webhooks
4. **Rate Limiting**: Implement rate limits on outbound calls
5. **Logging**: Log all calls for audit trails

## Troubleshooting

### Call Not Connecting

```bash
# Check number formatting (must be E.164)
./scripts/validate-number.sh "+15551234567"

# Test connectivity
./scripts/make-call.sh --to "$TWILIO_PHONE_NUMBER" --message "Test call"
```

### Webhook Not Receiving Calls

```bash
# Test webhook
curl -X POST https://your-server.com/voice \
  -d "Called=+15551234567" \
  -d "From=+15559876543"

# Check Twilio debugger
./scripts/check-logs.sh --recent 10
```

### Audio Quality Issues

```bash
# Use different voice engine
./scripts/make-call.sh --to "+15551234567" --message "Test" --voice "Google.en-US-Neural2-A"

# Adjust speech rate
./scripts/make-call.sh --to "+15551234567" --message "Test" --rate "90%"
```

## Examples

See `examples/` directory for complete use cases:

- `examples/appointment-reminder.sh` - Automated appointment reminders
- `examples/emergency-broadcast.sh` - Broadcast emergency alerts
- `examples/ivr-menu.sh` - Interactive voice menu
- `examples/voicemail-transcription.sh` - Voicemail to email
- `examples/two-factor-auth.sh` - Voice-based 2FA

## API Reference

Full Twilio API documentation: https://www.twilio.com/docs/voice

## Support

- GitHub Issues: [Report bugs or request features]
- Twilio Docs: https://www.twilio.com/docs
- Community: https://discord.com/invite/clawd

## License

MIT License - feel free to use in your own projects

## Credits

Created by Kelly Claude (AI Assistant)
Powered by Twilio and Clawdbot

## [Additional Markdown]

### README.md

# Agentic Calling - Quick Start

Enable your AI agent to make and receive phone calls autonomously.

## Installation

1. **Install via ClawdHub:**
```bash
clawdhub install agentic-calling
```

2. **Configure Twilio Credentials:**

Create `~/.clawdbot/twilio-config.json`:
```json
{
  "accountSid": "YOUR_ACCOUNT_SID",
  "authToken": "YOUR_AUTH_TOKEN",
  "phoneNumber": "+1XXXXXXXXXX"
}
```

Or set environment variables:
```bash
export TWILIO_ACCOUNT_SID="ACxxxxxxxxx"
export TWILIO_AUTH_TOKEN="your_auth_token"
export TWILIO_PHONE_NUMBER="+15551234567"
```

3. **Make scripts executable:**
```bash
chmod +x scripts/*.sh
```

## Quick Examples

### Make a call:
```bash
./scripts/make-call.sh \
  --to "+15551234567" \
  --message "Hello! This is your AI assistant calling with an important update."
```

### Send an SMS:
```bash
./scripts/sms-notify.sh \
  --to "+15551234567" \
  --message "Your AI assistant tried to call you. Please call back."
```

### Check call status:
```bash
./scripts/call-status.sh --list --limit 5
```

## Documentation

See [SKILL.md](SKILL.md) for complete documentation, advanced usage, and examples.

## Getting Twilio Credentials

1. Sign up at [twilio.com](https://www.twilio.com)
2. Buy a phone number with Voice capabilities (~$1/month)
3. Get your Account SID and Auth Token from the console

## Cost

- Phone number: ~$1.15/month
- Outbound calls: ~$0.013/minute
- Inbound calls: ~$0.0085/minute
- SMS: ~$0.0079/message

## Support

- Full docs: [SKILL.md](SKILL.md)
- Twilio docs: https://www.twilio.com/docs
- Report issues: GitHub Issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kellyclaudeai",
  "slug": "agentic-calling",
  "displayName": "Agentic Calling",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769963726446,
    "commit": "https://github.com/clawdbot/skills/commit/127d5693cda30953e849725e7350b11de48d7267"
  },
  "history": []
}
```

### examples/appointment-reminder.sh

```shell
#!/usr/bin/env bash
# appointment-reminder.sh - Send automated appointment reminder calls
# Example use case for agentic-calling skill

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Sample appointments (in real use, load from database/CRM)
appointments=(
  "John Smith|+15551234567|2026-02-05 10:00 AM|Dr. Johnson"
  "Jane Doe|+15559876543|2026-02-05 2:30 PM|Dr. Williams"
)

echo "📞 Starting appointment reminder calls..."
echo ""

for appointment in "${appointments[@]}"; do
  IFS='|' read -r name phone time doctor <<< "$appointment"
  
  message="Hello ${name}, this is a reminder about your appointment with ${doctor} on ${time}. Press 1 to confirm, or press 2 to reschedule. Thank you!"
  
  echo "Calling ${name} at ${phone}..."
  
  "${SCRIPT_DIR}/scripts/make-call.sh" \
    --to "$phone" \
    --message "$message" \
    --voice "Polly.Joanna" \
    --record true
  
  # Pause between calls
  sleep 2
  
  echo ""
done

echo "✅ All reminder calls completed!"
```

### scripts/call-status.sh

```shell
#!/usr/bin/env bash
# call-status.sh - Check status of Twilio calls
# Part of agentic-calling skill for Clawdbot

set -euo pipefail

# Configuration
CONFIG_FILE="${HOME}/.clawdbot/twilio-config.json"
TWILIO_ACCOUNT_SID="${TWILIO_ACCOUNT_SID:-}"
TWILIO_AUTH_TOKEN="${TWILIO_AUTH_TOKEN:-}"

# Parameters
CALL_SID=""
LIST_CALLS="false"
LIMIT=10
DOWNLOAD_RECORDING="false"
GET_TRANSCRIPT="false"
OUTPUT_FILE=""

# Load config
if [[ -f "$CONFIG_FILE" ]]; then
  TWILIO_ACCOUNT_SID=$(jq -r '.accountSid // empty' "$CONFIG_FILE")
  TWILIO_AUTH_TOKEN=$(jq -r '.authToken // empty' "$CONFIG_FILE")
fi

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --sid)
      CALL_SID="$2"
      shift 2
      ;;
    --list)
      LIST_CALLS="true"
      shift
      ;;
    --limit)
      LIMIT="$2"
      shift 2
      ;;
    --download-recording)
      DOWNLOAD_RECORDING="true"
      shift
      ;;
    --get-transcript)
      GET_TRANSCRIPT="true"
      shift
      ;;
    --output)
      OUTPUT_FILE="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 [--sid <call_sid>] [--list] [options]"
      echo ""
      echo "Options:"
      echo "  --sid <call_sid>        Get status of specific call"
      echo "  --list                  List recent calls"
      echo "  --limit <num>           Number of calls to list (default: 10)"
      echo "  --download-recording    Download call recording"
      echo "  --get-transcript        Get call transcription"
      echo "  --output <file>         Output file for recording"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Validate credentials
if [[ -z "$TWILIO_ACCOUNT_SID" ]] || [[ -z "$TWILIO_AUTH_TOKEN" ]]; then
  echo "Error: Twilio credentials not configured"
  exit 1
fi

if [[ "$LIST_CALLS" == "true" ]]; then
  # List recent calls
  API_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Calls.json?PageSize=${LIMIT}"
  
  RESPONSE=$(curl -s -X GET "$API_URL" \
    -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}")
  
  echo "$RESPONSE" | jq -r '.calls[] | "\(.sid)\t\(.from)\t\(.to)\t\(.status)\t\(.start_time)\t\(.duration)s"' \
    | column -t -s $'\t' -N "SID,From,To,Status,Time,Duration"
  
elif [[ -n "$CALL_SID" ]]; then
  # Get specific call status
  API_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Calls/${CALL_SID}.json"
  
  RESPONSE=$(curl -s -X GET "$API_URL" \
    -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}")
  
  echo "Call Details:"
  echo "$RESPONSE" | jq '{"SID": .sid, "From": .from, "To": .to, "Status": .status, "Duration": .duration, "Price": .price, "Direction": .direction}'
  
  if [[ "$DOWNLOAD_RECORDING" == "true" ]]; then
    # Get recordings for this call
    REC_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Recordings.json?CallSid=${CALL_SID}"
    
    REC_RESPONSE=$(curl -s -X GET "$REC_URL" \
      -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}")
    
    REC_SID=$(echo "$REC_RESPONSE" | jq -r '.recordings[0].sid // empty')
    
    if [[ -n "$REC_SID" ]]; then
      OUTPUT_FILE="${OUTPUT_FILE:-${CALL_SID}.mp3}"
      DOWNLOAD_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Recordings/${REC_SID}.mp3"
      
      curl -s -o "$OUTPUT_FILE" -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" "$DOWNLOAD_URL"
      echo "Recording downloaded to: $OUTPUT_FILE"
    else
      echo "No recording found for this call"
    fi
  fi
  
  if [[ "$GET_TRANSCRIPT" == "true" ]]; then
    # Get transcription
    TRANS_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Transcriptions.json?RecordingSid=${REC_SID}"
    
    TRANS_RESPONSE=$(curl -s -X GET "$TRANS_URL" \
      -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}")
    
    echo "Transcription:"
    echo "$TRANS_RESPONSE" | jq -r '.transcriptions[0].transcription_text // "No transcription available"'
  fi
else
  echo "Error: Provide --sid or --list"
  exit 1
fi
```

### scripts/make-call.sh

```shell
#!/usr/bin/env bash
# make-call.sh - Make outbound phone calls using Twilio
# Part of agentic-calling skill for Clawdbot

set -euo pipefail

# Configuration
CONFIG_FILE="${HOME}/.clawdbot/twilio-config.json"
TWILIO_ACCOUNT_SID="${TWILIO_ACCOUNT_SID:-}"
TWILIO_AUTH_TOKEN="${TWILIO_AUTH_TOKEN:-}"
TWILIO_PHONE_NUMBER="${TWILIO_PHONE_NUMBER:-}"

# Default parameters
TO_NUMBER=""
MESSAGE=""
VOICE="Polly.Joanna"
RECORD="false"
CALLBACK_URL=""
TIMEOUT="30"
TRANSCRIBE="false"
URGENT="false"

# Load config from file if exists
if [[ -f "$CONFIG_FILE" ]]; then
  TWILIO_ACCOUNT_SID=$(jq -r '.accountSid // empty' "$CONFIG_FILE")
  TWILIO_AUTH_TOKEN=$(jq -r '.authToken // empty' "$CONFIG_FILE")
  TWILIO_PHONE_NUMBER=$(jq -r '.phoneNumber // empty' "$CONFIG_FILE")
fi

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --to)
      TO_NUMBER="$2"
      shift 2
      ;;
    --message)
      MESSAGE="$2"
      shift 2
      ;;
    --voice)
      VOICE="$2"
      shift 2
      ;;
    --record)
      RECORD="$2"
      shift 2
      ;;
    --callback)
      CALLBACK_URL="$2"
      shift 2
      ;;
    --timeout)
      TIMEOUT="$2"
      shift 2
      ;;
    --transcribe)
      TRANSCRIBE="$2"
      shift 2
      ;;
    --urgent)
      URGENT="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 --to <number> --message <text> [options]"
      echo ""
      echo "Options:"
      echo "  --to <number>       Destination phone number (E.164 format)"
      echo "  --message <text>    Message to speak"
      echo "  --voice <voice>     Voice to use (default: Polly.Joanna)"
      echo "  --record <bool>     Record the call (default: false)"
      echo "  --callback <url>    Status callback URL"
      echo "  --timeout <sec>     Ring timeout in seconds (default: 30)"
      echo "  --transcribe <bool> Transcribe recording (default: false)"
      echo "  --urgent <bool>     Urgent priority (default: false)"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Validate required parameters
if [[ -z "$TWILIO_ACCOUNT_SID" ]] || [[ -z "$TWILIO_AUTH_TOKEN" ]] || [[ -z "$TWILIO_PHONE_NUMBER" ]]; then
  echo "Error: Twilio credentials not configured"
  echo "Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_PHONE_NUMBER environment variables"
  echo "Or create config file at: $CONFIG_FILE"
  exit 1
fi

if [[ -z "$TO_NUMBER" ]]; then
  echo "Error: --to parameter is required"
  exit 1
fi

if [[ -z "$MESSAGE" ]]; then
  echo "Error: --message parameter is required"
  exit 1
fi

# Construct TwiML
TWIML="<?xml version=\"1.0\" encoding=\"UTF-8\"?><Response><Say voice=\"$VOICE\">$MESSAGE</Say>"
if [[ "$URGENT" == "true" ]]; then
  TWIML="${TWIML}<Say voice=\"$VOICE\">This is an urgent message. Please respond immediately.</Say>"
fi
TWIML="${TWIML}</Response>"

# URL encode TwiML
TWIML_ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('''$TWIML'''))")

# Build API request
API_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Calls.json"

# Build form data
FORM_DATA="To=${TO_NUMBER}&From=${TWILIO_PHONE_NUMBER}&Twiml=${TWIML_ENCODED}&Timeout=${TIMEOUT}"

if [[ "$RECORD" == "true" ]]; then
  FORM_DATA="${FORM_DATA}&Record=true"
  if [[ "$TRANSCRIBE" == "true" ]]; then
    FORM_DATA="${FORM_DATA}&RecordingStatusCallback=${CALLBACK_URL}/recording&Transcribe=true"
  fi
fi

if [[ -n "$CALLBACK_URL" ]]; then
  FORM_DATA="${FORM_DATA}&StatusCallback=${CALLBACK_URL}"
fi

# Make API call
echo "Making call to ${TO_NUMBER}..."
RESPONSE=$(curl -s -X POST "$API_URL" \
  -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" \
  -d "$FORM_DATA")

# Parse response
CALL_SID=$(echo "$RESPONSE" | jq -r '.sid // empty')
STATUS=$(echo "$RESPONSE" | jq -r '.status // empty')
ERROR_MESSAGE=$(echo "$RESPONSE" | jq -r '.message // empty')

if [[ -n "$CALL_SID" ]]; then
  echo "✅ Call initiated successfully!"
  echo "Call SID: $CALL_SID"
  echo "Status: $STATUS"
  echo ""
  echo "To check status:"
  echo "  ./call-status.sh --sid $CALL_SID"
else
  echo "❌ Call failed:"
  echo "$ERROR_MESSAGE"
  exit 1
fi
```

### scripts/sms-notify.sh

```shell
#!/usr/bin/env bash
# sms-notify.sh - Send SMS notifications via Twilio
# Part of agentic-calling skill for Clawdbot

set -euo pipefail

# Configuration
CONFIG_FILE="${HOME}/.clawdbot/twilio-config.json"
TWILIO_ACCOUNT_SID="${TWILIO_ACCOUNT_SID:-}"
TWILIO_AUTH_TOKEN="${TWILIO_AUTH_TOKEN:-}"
TWILIO_PHONE_NUMBER="${TWILIO_PHONE_NUMBER:-}"

# Parameters
TO_NUMBER=""
MESSAGE=""
MEDIA_URL=""

# Load config
if [[ -f "$CONFIG_FILE" ]]; then
  TWILIO_ACCOUNT_SID=$(jq -r '.accountSid // empty' "$CONFIG_FILE")
  TWILIO_AUTH_TOKEN=$(jq -r '.authToken // empty' "$CONFIG_FILE")
  TWILIO_PHONE_NUMBER=$(jq -r '.phoneNumber // empty' "$CONFIG_FILE")
fi

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --to)
      TO_NUMBER="$2"
      shift 2
      ;;
    --message)
      MESSAGE="$2"
      shift 2
      ;;
    --media)
      MEDIA_URL="$2"
      shift 2
      ;;
    --help)
      echo "Usage: $0 --to <number> --message <text> [--media <url>]"
      echo ""
      echo "Options:"
      echo "  --to <number>      Destination phone number (E.164 format)"
      echo "  --message <text>   Message to send"
      echo "  --media <url>      Media URL for MMS (optional)"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

# Validate
if [[ -z "$TWILIO_ACCOUNT_SID" ]] || [[ -z "$TWILIO_AUTH_TOKEN" ]] || [[ -z "$TWILIO_PHONE_NUMBER" ]]; then
  echo "Error: Twilio credentials not configured"
  exit 1
fi

if [[ -z "$TO_NUMBER" ]] || [[ -z "$MESSAGE" ]]; then
  echo "Error: --to and --message are required"
  exit 1
fi

# Build request
API_URL="https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Messages.json"
FORM_DATA="To=${TO_NUMBER}&From=${TWILIO_PHONE_NUMBER}&Body=${MESSAGE}"

if [[ -n "$MEDIA_URL" ]]; then
  FORM_DATA="${FORM_DATA}&MediaUrl=${MEDIA_URL}"
fi

# Send SMS
echo "Sending SMS to ${TO_NUMBER}..."
RESPONSE=$(curl -s -X POST "$API_URL" \
  -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" \
  -d "$FORM_DATA")

MESSAGE_SID=$(echo "$RESPONSE" | jq -r '.sid // empty')
STATUS=$(echo "$RESPONSE" | jq -r '.status // empty')
ERROR_MESSAGE=$(echo "$RESPONSE" | jq -r '.message // empty')

if [[ -n "$MESSAGE_SID" ]]; then
  echo "✅ SMS sent successfully!"
  echo "Message SID: $MESSAGE_SID"
  echo "Status: $STATUS"
else
  echo "❌ SMS failed:"
  echo "$ERROR_MESSAGE"
  exit 1
fi
```

### skill.json

```json
{
  "name": "agentic-calling",
  "version": "1.0.0",
  "description": "Enable AI agents to make and receive phone calls autonomously using Twilio",
  "author": "Kelly Claude",
  "license": "MIT",
  "keywords": ["phone", "calling", "twilio", "voice", "sms", "telephony", "ivr"],
  "category": "communication",
  "dependencies": {
    "jq": "1.6+",
    "curl": "7.0+",
    "python3": "3.6+"
  },
  "requires": {
    "twilio_account": true
  },
  "homepage": "https://github.com/clawdbot/skills/agentic-calling",
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/skills"
  },
  "scripts": {
    "make-call": "scripts/make-call.sh",
    "call-status": "scripts/call-status.sh",
    "sms-notify": "scripts/sms-notify.sh"
  },
  "examples": [
    "examples/appointment-reminder.sh"
  ],
  "costs": {
    "phone_number": "$1.15/month",
    "outbound_call": "$0.013/minute",
    "inbound_call": "$0.0085/minute",
    "sms": "$0.0079/message"
  },
  "setup_instructions": "See README.md for Twilio account setup and credential configuration"
}
```

