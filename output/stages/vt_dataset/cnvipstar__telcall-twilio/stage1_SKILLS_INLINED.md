---
name: telcall-twilio
description: Make emergency phone calls via Twilio. Use when you need to call someone and play a voice message programmatically (e.g., server down alerts, security notifications).
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["curl", "jq"] },
      },
  }
---

# TelCall Twilio - Emergency Phone Calls

Make phone calls that speak a message to the recipient using Twilio's Voice API.

## Author

- **Name:** Micheal Sun
- **Email:** laosun1985@gmail.com
- **X:** https://x.com/pingfanbufan
- **GitHub:** https://github.com/cnvipstar

## Features

- Make phone calls via Twilio API
- Text-to-speech message delivery (supports multiple languages)
- Simple configuration
- Easy integration with OpenClaw

## Prerequisites

### 1. Twilio Account

1. Visit https://www.twilio.com and sign up
2. During setup, choose:
   - **"With code"** (for full API access)
   - **"Voice"** channel
3. Bind a credit card (required for production use)

### 2. Purchase a Phone Number

1. Go to **Phone Numbers** → **Buy a Number**
2. Select **United States** (easiest, no address verification needed)
3. Filter by **Voice** capability
4. Purchase a local number (~$1/month)

### 3. Get Your Credentials

From the Twilio Console homepage, copy:
- **Account SID** (starts with `AC...`)
- **Auth Token** (click to reveal)

### 4. Verify Your Phone Number (Trial Accounts)

Trial accounts can only call verified numbers:
1. Go to **Phone Numbers** → **Verified Caller IDs**
2. Add your phone number
3. Complete verification via SMS or voice call

**Note:** Upgrade your account ($20 minimum) to call any number without verification.

## Setup

Run the setup script to configure your Twilio credentials:

```bash
bash ~/.openclaw/workspace/telcall-twilio/scripts/setup.sh
```

You will be prompted to enter:
- Account SID
- Auth Token
- Twilio phone number (e.g., `+15551234567`)
- Your phone number (e.g., `+8613812345678`)

## Usage

### Basic Call

```bash
bash ~/.openclaw/workspace/telcall-twilio/scripts/call.sh "Your message here"
```

### With OpenClaw

Simply tell your assistant:
- "Call me: Server is down!"
- "Emergency call: Security breach detected"

The assistant will use this skill to make the call.

## Cost

| Item | Price |
|------|-------|
| US Phone Number | ~$1/month |
| Call to most countries | ~$0.02-0.15/min |
| Text-to-speech | Free (TwiML) |

**Estimated monthly cost:** $2-5 for occasional emergency calls.

## Troubleshooting

### "Number is unverified"

Your account is in trial mode. Either:
1. Verify the destination number in Twilio Console
2. Upgrade your account ($20) to call any number

### Call doesn't go through

1. Check your Twilio number has **Voice** capability
2. Verify your Auth Token is correct
3. Ensure you have account balance

## Files

```
telcall-twilio/
├── SKILL.md           # This file
├── scripts/
│   ├── setup.sh       # Configure credentials
│   └── call.sh        # Make a phone call
└── config/
    └── twilio.json    # Credentials (created by setup.sh)
```

## License

MIT License - Feel free to use and modify.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cnvipstar",
  "slug": "telcall-twilio",
  "displayName": "TelCall Twilio",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771844894091,
    "commit": "https://github.com/openclaw/skills/commit/1fea48a3d90df5c7af4b68aa2cfdc5d59c99ddce"
  },
  "history": []
}
```

### scripts/call.sh

```shell
#!/bin/bash
# Twilio Emergency Call Script
# Author: Micheal Sun
# Usage: call.sh "Your message"

CONFIG_FILE="$HOME/.openclaw/workspace/telcall-twilio/config/twilio.json"

# Check for message argument
if [ -z "$1" ]; then
    echo "Usage: call.sh \"Your message\""
    echo "Example: call.sh \"Server is down, please check!\""
    exit 1
fi

MESSAGE="$1"

# Check if config exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ Configuration not found!"
    echo "Please run setup first:"
    echo "   bash ~/.openclaw/workspace/telcall-twilio/scripts/setup.sh"
    exit 1
fi

# Load configuration
ACCOUNT_SID=$(jq -r '.account_sid' "$CONFIG_FILE")
AUTH_TOKEN=$(jq -r '.auth_token' "$CONFIG_FILE")
FROM_NUMBER=$(jq -r '.from_number' "$CONFIG_FILE")
TO_NUMBER=$(jq -r '.to_number' "$CONFIG_FILE")

# Validate configuration
if [ -z "$ACCOUNT_SID" ] || [ -z "$AUTH_TOKEN" ] || [ -z "$FROM_NUMBER" ] || [ -z "$TO_NUMBER" ]; then
    echo "❌ Invalid configuration. Please run setup again."
    exit 1
fi

# Create TwiML with the message
# Language options: en-US, zh-CN, ja-JP, etc.
TWIML="<Response><Say language=\"en-US\" voice=\"alice\">Emergency notification: ${MESSAGE}</Say></Response>"

# URL encode the TwiML
ENCODED_TWIML=$(echo "$TWIML" | jq -sRr @uri)

# Make the call
echo "📞 Initiating phone call..."
echo "   From: $FROM_NUMBER"
echo "   To:   $TO_NUMBER"
echo "   Message: $MESSAGE"
echo ""

RESPONSE=$(curl -s -X POST "https://api.twilio.com/2010-04-01/Accounts/${ACCOUNT_SID}/Calls.json" \
    -u "${ACCOUNT_SID}:${AUTH_TOKEN}" \
    -d "To=${TO_NUMBER}" \
    -d "From=${FROM_NUMBER}" \
    -d "Twiml=${ENCODED_TWIML}")

# Check result
if echo "$RESPONSE" | jq -e '.sid' > /dev/null 2>&1; then
    CALL_SID=$(echo "$RESPONSE" | jq -r '.sid')
    echo "✅ Call initiated successfully!"
    echo "   Call SID: $CALL_SID"
else
    echo "❌ Call failed!"
    ERROR_CODE=$(echo "$RESPONSE" | jq -r '.code // "unknown"')
    ERROR_MSG=$(echo "$RESPONSE" | jq -r '.message // "Unknown error"')
    echo "   Error Code: $ERROR_CODE"
    echo "   Message: $ERROR_MSG"
    
    # Provide helpful hints for common errors
    case "$ERROR_CODE" in
        "21219")
            echo ""
            echo "💡 Hint: Trial accounts can only call verified numbers."
            echo "   Either verify this number in Twilio Console, or upgrade your account."
            ;;
        "21214")
            echo ""
            echo "💡 Hint: The 'From' number may not have Voice capability."
            echo "   Check your Twilio number settings."
            ;;
    esac
    exit 1
fi
```

### scripts/setup.sh

```shell
#!/bin/bash
# Twilio Emergency Call Setup Script
# Author: Micheal Sun

CONFIG_DIR="$HOME/.openclaw/workspace/telcall-twilio/config"
CONFIG_FILE="$CONFIG_DIR/twilio.json"

echo "📞 Twilio Emergency Call - Setup"
echo "=================================="
echo ""

# Create config directory
mkdir -p "$CONFIG_DIR"

# Check if config already exists
if [ -f "$CONFIG_FILE" ]; then
    echo "⚠️  Configuration already exists."
    read -p "Overwrite? (y/N): " overwrite
    if [[ ! "$overwrite" =~ ^[Yy]$ ]]; then
        echo "Setup cancelled."
        exit 0
    fi
fi

echo "Please enter your Twilio credentials:"
echo ""

# Get Account SID
read -p "Account SID (AC...): " account_sid
if [ -z "$account_sid" ]; then
    echo "❌ Account SID is required"
    exit 1
fi

# Get Auth Token
read -p "Auth Token: " auth_token
if [ -z "$auth_token" ]; then
    echo "❌ Auth Token is required"
    exit 1
fi

# Get Twilio phone number
read -p "Twilio Phone Number (e.g., +15551234567): " from_number
if [ -z "$from_number" ]; then
    echo "❌ Twilio phone number is required"
    exit 1
fi

# Get destination phone number
read -p "Your Phone Number (e.g., +8613812345678): " to_number
if [ -z "$to_number" ]; then
    echo "❌ Your phone number is required"
    exit 1
fi

# Save configuration
cat > "$CONFIG_FILE" << EOF
{
    "account_sid": "$account_sid",
    "auth_token": "$auth_token",
    "from_number": "$from_number",
    "to_number": "$to_number"
}
EOF

# Set secure permissions
chmod 600 "$CONFIG_FILE"

echo ""
echo "✅ Configuration saved to: $CONFIG_FILE"
echo ""
echo "📋 Summary:"
echo "   Twilio Number: $from_number"
echo "   Destination:   $to_number"
echo ""
echo "🧪 Test your setup with:"
echo "   bash ~/.openclaw/workspace/telcall-twilio/scripts/call.sh \"Test message\""
```

