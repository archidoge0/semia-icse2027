---
name: phone-calls
description: Make AI-powered phone calls via Bland AI - book restaurants, make appointments, inquire about services. The AI calls on your behalf and reports back with transcripts.
metadata: {"clawdbot":{"emoji":"📞","requires":{"env":["BLAND_API_KEY"]}}}
---

# Phone Calls Skill

Make AI-powered phone calls on behalf of the user — book restaurants, make appointments, inquire about services, etc.

## Provider: Bland AI

**Why Bland AI?**
- Simplest API of all options (Vapi, Retell are more complex)
- Just need `phone_number` + `task` to make a call
- Low latency, natural-sounding voices
- Pay-per-minute, no platform fees
- Self-hosted (data stays secure)

## Setup Required

### 1. Create Bland AI Account
1. Go to https://app.bland.ai
2. Sign up with email
3. Add payment method (or use free trial credits)

### 2. Get API Key
1. Go to https://app.bland.ai/dashboard
2. Click your profile → API Keys
3. Copy your API key

### 3. Configure Clawdbot
Add to your environment or `.env`:
```bash
BLAND_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
```

Or store in `~/.clawd/secrets.json`:
```json
{
  "bland_api_key": "sk-xxxxxxxxxxxxxxxxxxxxxxxx"
}
```

## Usage

### Basic Call
```bash
./phone-call.sh "+447123456789" "Call the restaurant and book a table for 2 at 7pm tonight under the name John"
```

### With Custom Voice
```bash
./phone-call.sh "+447123456789" "Ask about their opening hours" --voice maya
```

### Check Call Status
```bash
./check-call.sh <call_id>
```

## How It Works

1. You provide a phone number and a task/objective
2. Bland AI calls the number with an AI agent
3. The AI follows your instructions naturally
4. You get a transcript and summary after the call

## Example Tasks

**Restaurant Booking:**
```
Call this restaurant and book a table for 4 people on Saturday at 8pm. 
The booking should be under the name "Smith". If they ask for a phone 
number, give them +447123456789.
```

**Appointment Inquiry:**
```
Call this dental office and ask what appointments are available next 
week for a routine checkup. Get at least 3 options if possible.
```

**Service Inquiry:**
```
Call this plumber and ask if they can come out tomorrow to fix a 
leaking tap. Get a quote for the callout fee.
```

## Pricing (Bland AI)

- **Outbound calls:** ~$0.09/minute (US) 
- **Varies by country** — check https://app.bland.ai for current rates
- First calls may have free credits

## Voice Options

Built-in voices:
- `josh` - Male, professional
- `maya` - Female, friendly (default)
- `florian` - Male, European accent
- `derek` - Male, casual
- `june` - Female, professional
- `nat` - Male, natural
- `paige` - Female, upbeat

## Advanced Features

### Voicemail Handling
The AI can detect voicemails and either hang up, leave a message, or ignore.

### Call Recording
Set `record: true` to get a recording URL after the call.

### Webhooks
Get notified when calls complete by setting a webhook URL.

### Conversation Pathways
For complex flows (IVR menus, multi-step processes), create pathways in the Bland dashboard.

## Limitations

- Cannot call emergency services (999, 911, etc.)
- Some numbers may be blocked (DNC lists)
- Rate limited: 1 call per 10 seconds to the same number
- Max call duration: 30 minutes default (configurable)

## Troubleshooting

**"Invalid phone number"**
- Include country code: `+44` for UK, `+1` for US
- Remove spaces and parentheses

**"Insufficient balance"**
- Add credits at https://app.bland.ai/dashboard/billing

**"Rate limit exceeded"**
- Wait a few seconds between calls to the same number

## Files

- `phone-call.sh` — Make a phone call
- `check-call.sh` — Check call status/transcript
- `bland.sh` — Low-level API wrapper

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dru-ca",
  "slug": "phone-calls-bland",
  "displayName": "AI Phone Calls (Bland AI)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769458951896,
    "commit": "https://github.com/clawdbot/skills/commit/60e89c5433fe0f2cac245acb8b2cb98dec55167e"
  },
  "history": []
}
```

### bland.sh

```shell
#!/bin/bash
# bland.sh - Low-level Bland AI API wrapper
# Usage: ./bland.sh <command> [options]
#
# Commands:
#   call      - Make a call (raw JSON body)
#   status    - Get call status
#   list      - List recent calls
#   analyze   - Analyze a completed call
#   voices    - List available voices
#   balance   - Check account balance

set -e

# Check for help first
COMMAND="${1:-help}"
if [[ "$COMMAND" == "help" || "$COMMAND" == "--help" || "$COMMAND" == "-h" || "$COMMAND" == "voices" || "$COMMAND" == "balance" || "$COMMAND" == "credits" ]]; then
    # These commands don't need API key
    :
else
    # Load API key
    if [[ -z "$BLAND_API_KEY" ]]; then
        if [[ -f ~/.clawd/secrets.json ]]; then
            BLAND_API_KEY=$(jq -r '.bland_api_key // empty' ~/.clawd/secrets.json 2>/dev/null)
        fi
    fi

    if [[ -z "$BLAND_API_KEY" ]]; then
        echo "Error: BLAND_API_KEY not set"
        exit 1
    fi
fi

API_BASE="https://api.bland.ai/v1"

# Helper function for API calls
api_call() {
    local method="$1"
    local endpoint="$2"
    local data="$3"
    
    if [[ -n "$data" ]]; then
        curl -s -X "$method" "$API_BASE$endpoint" \
            -H "Authorization: $BLAND_API_KEY" \
            -H "Content-Type: application/json" \
            -d "$data"
    else
        curl -s -X "$method" "$API_BASE$endpoint" \
            -H "Authorization: $BLAND_API_KEY"
    fi
}

shift || true

case "$COMMAND" in
    call)
        # Make a call with raw JSON
        if [[ -z "$1" ]]; then
            echo "Usage: $0 call '<json_body>'"
            echo ""
            echo "Example:"
            echo '  ./bland.sh call '"'"'{"phone_number": "+447123456789", "task": "Say hello"}'"'"
            exit 1
        fi
        api_call POST "/calls" "$1" | jq .
        ;;
        
    status|get)
        # Get call status
        if [[ -z "$1" ]]; then
            echo "Usage: $0 status <call_id>"
            exit 1
        fi
        api_call GET "/calls/$1" | jq .
        ;;
        
    list)
        # List recent calls
        LIMIT="${1:-10}"
        api_call GET "/calls?limit=$LIMIT" | jq .
        ;;
        
    analyze)
        # Analyze a call with custom prompt
        if [[ -z "$1" ]]; then
            echo "Usage: $0 analyze <call_id> [prompt]"
            exit 1
        fi
        CALL_ID="$1"
        PROMPT="${2:-Summarize this call and extract any important information like dates, times, names, or action items.}"
        
        DATA=$(jq -n --arg prompt "$PROMPT" '{goal: $prompt}')
        api_call POST "/calls/$CALL_ID/analyze" "$DATA" | jq .
        ;;
        
    stop)
        # Stop an ongoing call
        if [[ -z "$1" ]]; then
            echo "Usage: $0 stop <call_id>"
            exit 1
        fi
        api_call POST "/calls/$1/stop" | jq .
        ;;
        
    voices)
        # List available voices (built-in)
        echo "Built-in Voices:"
        echo "  josh     - Male, professional"
        echo "  maya     - Female, friendly (default)"
        echo "  florian  - Male, European accent"
        echo "  derek    - Male, casual"
        echo "  june     - Female, professional"
        echo "  nat      - Male, natural"
        echo "  paige    - Female, upbeat"
        echo ""
        echo "Note: Custom voices can be created in the Bland dashboard"
        ;;
        
    balance|credits)
        # This endpoint may not exist - placeholder
        echo "Check your balance at: https://app.bland.ai/dashboard/billing"
        ;;
        
    help|--help|-h)
        echo "Bland AI API Wrapper"
        echo ""
        echo "Usage: $0 <command> [options]"
        echo ""
        echo "Commands:"
        echo "  call <json>           Make a call with raw JSON body"
        echo "  status <call_id>      Get call status and transcript"
        echo "  list [limit]          List recent calls (default: 10)"
        echo "  analyze <call_id> [prompt]  Analyze a call with AI"
        echo "  stop <call_id>        Stop an ongoing call"
        echo "  voices                List available voices"
        echo "  balance               Check account balance"
        echo "  help                  Show this help"
        ;;
        
    *)
        echo "Unknown command: $COMMAND"
        echo "Run '$0 help' for usage"
        exit 1
        ;;
esac
```

### check-call.sh

```shell
#!/bin/bash
# check-call.sh - Check the status of a Bland AI phone call
# Usage: ./check-call.sh <call_id> [options]

set -e

# Check for help flag first
for arg in "$@"; do
    if [[ "$arg" == "--help" || "$arg" == "-h" ]]; then
        echo "Usage: $0 <call_id> [options]"
        echo ""
        echo "Options:"
        echo "  --json    Output raw JSON"
        echo "  --help    Show this help"
        exit 0
    fi
done

# Load API key
if [[ -z "$BLAND_API_KEY" ]]; then
    if [[ -f ~/.clawd/secrets.json ]]; then
        BLAND_API_KEY=$(jq -r '.bland_api_key // empty' ~/.clawd/secrets.json 2>/dev/null)
    fi
fi

if [[ -z "$BLAND_API_KEY" ]]; then
    echo "Error: BLAND_API_KEY not set"
    exit 1
fi

# Parse arguments
CALL_ID=""
JSON_OUTPUT="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        --json)
            JSON_OUTPUT="true"
            shift
            ;;
        --help|-h)
            # Handled at top of script
            exit 0
            ;;
        *)
            CALL_ID="$1"
            shift
            ;;
    esac
done

if [[ -z "$CALL_ID" ]]; then
    echo "Error: Call ID required"
    echo "Usage: $0 <call_id>"
    exit 1
fi

# Get call details
RESPONSE=$(curl -s -X GET "https://api.bland.ai/v1/calls/$CALL_ID" \
    -H "Authorization: $BLAND_API_KEY")

# Check for errors
if echo "$RESPONSE" | jq -e '.error' > /dev/null 2>&1; then
    echo "Error: $(echo "$RESPONSE" | jq -r '.error')"
    exit 1
fi

if [[ "$JSON_OUTPUT" == "true" ]]; then
    echo "$RESPONSE"
    exit 0
fi

# Parse and display results
COMPLETED=$(echo "$RESPONSE" | jq -r '.completed // false')
STATUS=$(echo "$RESPONSE" | jq -r '.status // "unknown"')
DURATION=$(echo "$RESPONSE" | jq -r '.call_length // 0')
TO_NUMBER=$(echo "$RESPONSE" | jq -r '.to // "unknown"')
ANSWERED=$(echo "$RESPONSE" | jq -r '.answered_by // "unknown"')

echo "📱 Call Status"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Call ID:     $CALL_ID"
echo "To:          $TO_NUMBER"
echo "Status:      $STATUS"
echo "Completed:   $COMPLETED"
echo "Duration:    ${DURATION}s"
echo "Answered by: $ANSWERED"
echo ""

# Show transcript if available
TRANSCRIPT=$(echo "$RESPONSE" | jq -r '.concatenated_transcript // empty')
if [[ -n "$TRANSCRIPT" && "$TRANSCRIPT" != "null" ]]; then
    echo "📝 Transcript"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "$TRANSCRIPT"
    echo ""
fi

# Show summary if available
SUMMARY=$(echo "$RESPONSE" | jq -r '.summary // empty')
if [[ -n "$SUMMARY" && "$SUMMARY" != "null" ]]; then
    echo "📋 Summary"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "$SUMMARY"
    echo ""
fi

# Show recording URL if available
RECORDING=$(echo "$RESPONSE" | jq -r '.recording_url // empty')
if [[ -n "$RECORDING" && "$RECORDING" != "null" ]]; then
    echo "🎙️ Recording: $RECORDING"
    echo ""
fi

# Show any error info
ERROR=$(echo "$RESPONSE" | jq -r '.error_message // empty')
if [[ -n "$ERROR" && "$ERROR" != "null" ]]; then
    echo "⚠️ Error: $ERROR"
fi
```

### phone-call.sh

```shell
#!/bin/bash
# phone-call.sh - Make an AI phone call via Bland AI
# Usage: ./phone-call.sh <phone_number> <task> [options]
#
# Examples:
#   ./phone-call.sh "+447123456789" "Book a table for 2 at 7pm"
#   ./phone-call.sh "+14155551234" "Ask about opening hours" --voice josh
#   ./phone-call.sh "+447123456789" "Make appointment" --record --wait

set -e

# Check for help flag first (before API key check)
for arg in "$@"; do
    if [[ "$arg" == "--help" || "$arg" == "-h" ]]; then
        echo "Usage: $0 <phone_number> <task> [options]"
        echo ""
        echo "Arguments:"
        echo "  phone_number    Phone number in E.164 format (+447123456789)"
        echo "  task            Instructions for the AI agent"
        echo ""
        echo "Options:"
        echo "  --voice NAME          Voice to use (default: maya)"
        echo "                        Options: josh, maya, florian, derek, june, nat, paige"
        echo "  --first-sentence STR  Exact first sentence for the AI to say"
        echo "  --record              Record the call"
        echo "  --wait-greeting       Wait for the other party to speak first"
        echo "  --max-duration MIN    Maximum call duration in minutes (default: 30)"
        echo "  --language CODE       Language code (default: en)"
        echo "  --wait                Wait for call to complete and show transcript"
        echo "  --help                Show this help"
        exit 0
    fi
done

# Load API key from environment or secrets file
if [[ -z "$BLAND_API_KEY" ]]; then
    if [[ -f ~/.clawd/secrets.json ]]; then
        BLAND_API_KEY=$(jq -r '.bland_api_key // empty' ~/.clawd/secrets.json 2>/dev/null)
    fi
fi

if [[ -z "$BLAND_API_KEY" ]]; then
    echo "Error: BLAND_API_KEY not set"
    echo "Set it in your environment or in ~/.clawd/secrets.json"
    exit 1
fi

# Parse arguments
PHONE_NUMBER=""
TASK=""
VOICE="maya"
FIRST_SENTENCE=""
RECORD="false"
WAIT_FOR_GREETING="false"
MAX_DURATION="30"
LANGUAGE="en"
WAIT_FOR_COMPLETION="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        --voice)
            VOICE="$2"
            shift 2
            ;;
        --first-sentence)
            FIRST_SENTENCE="$2"
            shift 2
            ;;
        --record)
            RECORD="true"
            shift
            ;;
        --wait-greeting)
            WAIT_FOR_GREETING="true"
            shift
            ;;
        --max-duration)
            MAX_DURATION="$2"
            shift 2
            ;;
        --language)
            LANGUAGE="$2"
            shift 2
            ;;
        --wait)
            WAIT_FOR_COMPLETION="true"
            shift
            ;;
        --help|-h)
            echo "Usage: $0 <phone_number> <task> [options]"
            echo ""
            echo "Arguments:"
            echo "  phone_number    Phone number in E.164 format (+447123456789)"
            echo "  task            Instructions for the AI agent"
            echo ""
            echo "Options:"
            echo "  --voice NAME          Voice to use (default: maya)"
            echo "                        Options: josh, maya, florian, derek, june, nat, paige"
            echo "  --first-sentence STR  Exact first sentence for the AI to say"
            echo "  --record              Record the call"
            echo "  --wait-greeting       Wait for the other party to speak first"
            echo "  --max-duration MIN    Maximum call duration in minutes (default: 30)"
            echo "  --language CODE       Language code (default: en)"
            echo "  --wait                Wait for call to complete and show transcript"
            echo "  --help                Show this help"
            exit 0
            ;;
        *)
            if [[ -z "$PHONE_NUMBER" ]]; then
                PHONE_NUMBER="$1"
            elif [[ -z "$TASK" ]]; then
                TASK="$1"
            fi
            shift
            ;;
    esac
done

if [[ -z "$PHONE_NUMBER" ]] || [[ -z "$TASK" ]]; then
    echo "Error: Phone number and task are required"
    echo "Usage: $0 <phone_number> <task> [options]"
    exit 1
fi

# Validate phone number format (basic check)
if [[ ! "$PHONE_NUMBER" =~ ^\+[0-9]{10,15}$ ]]; then
    echo "Warning: Phone number should be in E.164 format (+447123456789)"
fi

# Build request body
REQUEST_BODY=$(jq -n \
    --arg phone "$PHONE_NUMBER" \
    --arg task "$TASK" \
    --arg voice "$VOICE" \
    --arg first_sentence "$FIRST_SENTENCE" \
    --argjson record "$RECORD" \
    --argjson wait_greeting "$WAIT_FOR_GREETING" \
    --argjson max_duration "$MAX_DURATION" \
    --arg language "$LANGUAGE" \
    '{
        phone_number: $phone,
        task: $task,
        voice: $voice,
        record: $record,
        wait_for_greeting: $wait_greeting,
        max_duration: $max_duration,
        language: $language
    } + (if $first_sentence != "" then {first_sentence: $first_sentence} else {} end)')

# Make the API call
echo "📞 Initiating call to $PHONE_NUMBER..."
echo "📝 Task: $TASK"
echo ""

RESPONSE=$(curl -s -X POST "https://api.bland.ai/v1/calls" \
    -H "Authorization: $BLAND_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$REQUEST_BODY")

# Check for errors
STATUS=$(echo "$RESPONSE" | jq -r '.status // "error"')
if [[ "$STATUS" == "error" ]]; then
    ERROR_MSG=$(echo "$RESPONSE" | jq -r '.message // "Unknown error"')
    echo "❌ Error: $ERROR_MSG"
    exit 1
fi

CALL_ID=$(echo "$RESPONSE" | jq -r '.call_id // empty')

if [[ -z "$CALL_ID" ]]; then
    echo "❌ Error: No call ID returned"
    echo "$RESPONSE" | jq .
    exit 1
fi

echo "✅ Call initiated!"
echo "📱 Call ID: $CALL_ID"
echo ""

# If --wait flag, poll for completion
if [[ "$WAIT_FOR_COMPLETION" == "true" ]]; then
    echo "⏳ Waiting for call to complete..."
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    
    while true; do
        sleep 5
        CALL_STATUS=$("$SCRIPT_DIR/check-call.sh" "$CALL_ID" --json 2>/dev/null || echo '{}')
        COMPLETED=$(echo "$CALL_STATUS" | jq -r '.completed // false')
        
        if [[ "$COMPLETED" == "true" ]]; then
            echo ""
            echo "📋 Call completed!"
            "$SCRIPT_DIR/check-call.sh" "$CALL_ID"
            break
        fi
        
        echo -n "."
    done
else
    echo "💡 Check status with: ./check-call.sh $CALL_ID"
fi
```

