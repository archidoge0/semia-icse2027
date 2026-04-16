---
name: android-sms-gateway
description: Self-hosted SMS via Android phone HTTP API. Use when you need to send/receive SMS messages using an Android device as a gateway. Supports popular SMS Gateway apps (SMS Gateway API, SMSGate, etc.). Ideal for security teams wanting full control without third-party SMS providers.
---

# Android SMS Gateway

Self-hosted SMS gateway using an Android phone with HTTP API integration. Full control, no third-party dependencies.

## Overview

This skill enables sending and receiving SMS messages through an Android phone running an SMS Gateway app. The phone exposes a local HTTP API that this skill uses to send messages and check received messages.

### Supported Apps

#### Primary (Original Scripts)
- **SMS Gateway API** (⭐ Recommended) - https://github.com/itsmeichigo/SMSGateway
- **SMSGate** - https://github.com/iamsmgate/smsgate
- **SMS Forwarder** - https://github.com/pppscn/SmsForwarder

#### capcom6/android-sms-gateway (New Scripts)
- **SMS Gateway for Android** - https://github.com/capcom6/android-sms-gateway
  - ✅ End-to-end encryption
  - ✅ Local + Cloud + Private server modes
  - ✅ Multi-device support
  - ✅ Webhooks for incoming messages
  - ✅ Multi-recipient bulk sends

## Quick Start

### Prerequisites

1. Android phone with SMS capability
2. Install SMS Gateway app on the phone
3. Phone and OpenClaw host on same network (or port forwarding)
4. Configure app with API access enabled

### Setup (Once)

```bash
# 1. Install SMS Gateway API app on Android
# Download from: https://github.com/itsmeichigo/SMSGateway/releases

# 2. Configure the app:
# - Enable HTTP API server
# - Set API token/password
# - Note the phone's IP address and port (default: 8080)

# 3. Test connectivity
curl http://PHONE_IP:8080/api/v1/status -H "Authorization: Bearer YOUR_TOKEN"

# 4. Save configuration to TOOLS.md (see Configuration section)
```

## Commands

### Send SMS

```bash
# Basic send
./scripts/send_sms.sh --to "+1234567890" --message "Hello from OpenClaw"

# With config file
./scripts/send_sms.sh --config ~/.openclaw/sms-gateway.json \
  --to "+1234567890" \
  --message "Alert: Security scan complete"

# Via environment variables
export SMS_GATEWAY_URL="http://192.168.1.100:8080"
export SMS_GATEWAY_TOKEN="your-api-token"
./scripts/send_sms.sh --to "+1234567890" --message "Test message"
```

### Check Received Messages

```bash
# List recent received messages
./scripts/receive_sms.sh --limit 10

# Check for new messages since timestamp
./scripts/receive_sms.sh --since "2026-02-22T00:00:00Z"
```

### Check Gateway Status

```bash
# Verify gateway is online
./scripts/check_status.sh
```

### Bulk SMS

```bash
# Send to multiple recipients
./scripts/bulk_sms.sh --recipients "+1234567890,+0987654321" --message "Broadcast message"

# From file (one number per line)
./scripts/bulk_sms.sh --recipients-file ./contacts.txt --message "Alert"
```

## Configuration

### Option 1: Environment Variables

```bash
export SMS_GATEWAY_URL="http://192.168.1.100:8080"
export SMS_GATEWAY_TOKEN="your-api-token"
export SMS_GATEWAY_TIMEOUT="30"
```

### Option 2: Config File

Create `~/.openclaw/sms-gateway.json`:

```json
{
  "gateway_url": "http://192.168.1.100:8080",
  "api_token": "your-api-token",
  "timeout_seconds": 30,
  "default_sender": "+1234567890",
  "retry_count": 3
}
```

### Option 3: Command Line Args

All scripts support `--url` and `--token` flags:

```bash
./scripts/send_sms.sh --url "http://192.168.1.100:8080" --token "token" --to "+1234567890" --message "Hi"
```

---

## capcom6/android-sms-gateway Configuration

### Environment Variables

```bash
export SMS_GATEWAY_URL="http://192.168.1.100:8080"  # Local server
# export SMS_GATEWAY_URL="https://api.sms-gate.app/3rdparty/v1"  # Cloud
export SMS_GATEWAY_USER="your-username"
export SMS_GATEWAY_PASS="your-password"
export SMS_GATEWAY_TIMEOUT="30"
```

### Config File

Create `~/.openclaw/sms-gateway-capcom6.json`:

```json
{
  "gateway_url": "http://192.168.1.100:8080",
  "gateway_user": "your-username",
  "gateway_pass": "your-password",
  "server_mode": "local",
  "timeout_seconds": 30
}
```

### Usage Examples

```bash
# Send SMS
./scripts/send_sms_capcom6.sh --to "+1234567890" --message "Hello"

# Cloud mode
./scripts/send_sms_capcom6.sh --mode cloud --to "+1234567890" --message "Hello"

# Register webhook for incoming SMS
./scripts/register_webhook_capcom6.sh --url "https://your-server.com/webhook"

# Bulk send (multi-recipient in single API call)
./scripts/bulk_sms_capcom6.sh --multi --recipients "+1234567890,+0987654321" --message "Alert"

# Check status
./scripts/check_status_capcom6.sh
```

### Save to TOOLS.md

Add your configuration to `TOOLS.md` for reference:

```markdown
### Android SMS Gateway

- **App:** SMS Gateway API (itsmeichigo/SMSGateway)
- **Phone:** Samsung Galaxy, IP: 192.168.1.100
- **Port:** 8080
- **Token:** Stored in ~/.openclaw/sms-gateway.json (chmod 600)
```

## API Reference

See [references/api_reference.md](references/api_reference.md) for detailed API endpoints for each supported app.

## Security Considerations

### Network Security

- **LAN only:** Keep gateway on local network when possible
- **Firewall:** Restrict access to gateway port
- **HTTPS:** Use HTTPS if exposing externally (requires app support)
- **VPN:** Use VPN for remote access instead of port forwarding

### capcom6-Specific Security

| Feature | Benefit |
|---------|---------|
| **E2E Encryption** | Message content encrypted before API transit |
| **Private Server** | Deploy your own backend (no cloud dependency) |
| **Basic Auth** | Standard HTTP authentication |
| **Webhooks** | Incoming messages pushed directly from device |

**Recommendation:** Use capcom6's private server mode for maximum security:
https://docs.sms-gate.app/getting-started/private-server/

### Authentication

- **Strong tokens:** Use random API tokens (32+ chars)
- **Token rotation:** Rotate tokens periodically
- **File permissions:** `chmod 600 ~/.openclaw/sms-gateway.json`

### Rate Limiting

- **Avoid spam:** Implement sending limits in your workflows
- **Carrier limits:** Respect SMS carrier rate limits (~1 msg/sec)
- **Queue system:** Use queue for bulk sends

## Troubleshooting

### Gateway Not Responding

```bash
# Check phone connectivity
ping PHONE_IP

# Check API endpoint
curl -v http://PHONE_IP:8080/api/v1/status

# Check app is running (on phone)
# - Open SMS Gateway app
# - Verify server is started
# - Check logs in app
```

### Authentication Failed

```bash
# Verify token
curl -v http://PHONE_IP:8080/api/v1/status -H "Authorization: Bearer YOUR_TOKEN"

# Check token format (some apps use different auth headers)
# See references/api_reference.md for app-specific auth
```

### Message Not Sent

```bash
# Check phone signal
# Check SMS balance/plan
# Check app logs
# Verify recipient number format (include country code)
```

## Usage Examples

### Security Alert System

```bash
# Send alert when scan detects issues
./scripts/send_sms.sh --to "+1234567890" \
  --message "🛡️ ALERT: Vulnerability found on 192.168.1.50"
```

### Two-Factor Auth Codes

```bash
# Send 2FA code (integrate with your auth system)
CODE=$(openssl rand -base64 6 | tr -d '/+=' | head -c 6)
./scripts/send_sms.sh --to "$USER_PHONE" \
  --message "Your verification code: $CODE"
```

### Scheduled Reminders

```bash
# Cron job for daily security reminder
# crontab -e
0 9 * * * /path/to/send_sms.sh --to "+1234567890" --message "Daily security check: Review logs"
```

### Monitoring Integration

```bash
# Nagios/Zabbix alert script
#!/bin/bash
STATUS=$1
if [ "$STATUS" != "OK" ]; then
  ./scripts/send_sms.sh --to "+1234567890" --message "MONITOR ALERT: $STATUS"
fi
```

## Scripts

### Original (itsmeichigo/SMSGateway)

- `scripts/send_sms.sh` - Send single SMS
- `scripts/receive_sms.sh` - Fetch received messages
- `scripts/check_status.sh` - Check gateway health
- `scripts/bulk_sms.sh` - Send to multiple recipients

### capcom6/android-sms-gateway

- `scripts/send_sms_capcom6.sh` - Send single SMS
- `scripts/register_webhook_capcom6.sh` - Register webhook for incoming SMS
- `scripts/check_status_capcom6.sh` - Check gateway health
- `scripts/bulk_sms_capcom6.sh` - Send to multiple recipients (supports multi-recipient API)

## References

- [API Reference](references/api_reference.md) - Detailed API docs for each app
- [SMS Gateway API](https://github.com/itsmeichigo/SMSGateway) - Primary supported app
- [SMSGate](https://github.com/iamsmgate/smsgate) - Alternative app
- [SMS Forwarder](https://github.com/pppscn/SmsForwarder) - Alternative with forwarding

## Notes

- **Message encoding:** Scripts handle UTF-8 for international characters
- **Long messages:** Automatically split for messages > 160 chars (GSM) or > 70 chars (Unicode)
- **Delivery reports:** Some apps support delivery callbacks (see api_reference.md)
- **Dual SIM:** Specify SIM slot if phone has dual SIM (app-dependent)

## [Additional Markdown]

### references/api_reference.md

# SMS Gateway API Reference

Detailed API documentation for supported Android SMS Gateway apps.

---

## SMS Gateway API (itsmeichigo/SMSGateway) ⭐ Recommended

**GitHub:** https://github.com/itsmeichigo/SMSGateway

**Download:** https://github.com/itsmeichigo/SMSGateway/releases

### Base URL

```
http://<PHONE_IP>:8080/api/v1
```

### Authentication

```http
Authorization: Bearer <YOUR_API_TOKEN>
```

Set API token in app settings → Security → API Token

---

### Endpoints

#### GET /status

Check gateway health and status.

**Request:**
```bash
curl http://PHONE_IP:8080/api/v1/status \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response:**
```json
{
  "status": "online",
  "phone_number": "+1234567890",
  "signal_strength": 4,
  "battery_level": 85,
  "pending_messages": 0,
  "app_version": "2.1.0"
}
```

---

#### POST /send

Send an SMS message.

**Request:**
```bash
curl -X POST http://PHONE_IP:8080/api/v1/send \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "phone": "+1234567890",
    "message": "Hello from OpenClaw",
    "sim": 1
  }'
```

**Body Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| phone | string | Yes | Recipient number (with country code) |
| message | string | Yes | Message content |
| sim | integer | No | SIM slot (1 or 2, for dual SIM) |

**Response:**
```json
{
  "success": true,
  "message_id": "msg_abc123",
  "status": "queued",
  "timestamp": "2026-02-22T09:00:00Z"
}
```

**Error Response:**
```json
{
  "success": false,
  "error": "Invalid phone number format",
  "code": "INVALID_PHONE"
}
```

---

#### GET /messages/received

Fetch received SMS messages.

**Request:**
```bash
curl -X GET "http://PHONE_IP:8080/api/v1/messages/received?limit=10&since=2026-02-22T00:00:00Z" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| limit | integer | 10 | Max messages to return |
| since | string | - | ISO 8601 timestamp |
| offset | integer | 0 | Pagination offset |

**Response:**
```json
{
  "messages": [
    {
      "id": "msg_xyz789",
      "from": "+0987654321",
      "message": "Reply message",
      "received_at": "2026-02-22T08:30:00Z",
      "sim": 1,
      "read": false
    }
  ],
  "total": 1,
  "has_more": false
}
```

---

#### GET /messages/sent

Fetch sent SMS history.

**Request:**
```bash
curl -X GET "http://PHONE_IP:8080/api/v1/messages/sent?limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

**Response:**
```json
{
  "messages": [
    {
      "id": "msg_abc123",
      "to": "+1234567890",
      "message": "Hello",
      "sent_at": "2026-02-22T09:00:00Z",
      "status": "delivered",
      "delivered_at": "2026-02-22T09:00:05Z"
    }
  ]
}
```

---

#### DELETE /messages/:id

Delete a message from history.

**Request:**
```bash
curl -X DELETE http://PHONE_IP:8080/api/v1/messages/msg_abc123 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

### Webhooks (Delivery Reports)

Configure webhook URL in app settings for delivery callbacks.

**Webhook Payload:**
```json
{
  "event": "message.delivered",
  "message_id": "msg_abc123",
  "phone": "+1234567890",
  "status": "delivered",
  "timestamp": "2026-02-22T09:00:05Z"
}
```

**Event Types:**
- `message.queued` - Message queued for sending
- `message.sent` - Message sent from phone
- `message.delivered` - Message delivered to recipient
- `message.failed` - Message failed to send

---

## SMSGate

**GitHub:** https://github.com/iamsmgate/smsgate

### Base URL

```
http://<PHONE_IP>:8080
```

### Authentication

```http
X-API-Key: <YOUR_API_KEY>
```

### Endpoints

#### POST /sms/send

```bash
curl -X POST http://PHONE_IP:8080/sms/send \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": "+1234567890",
    "body": "Message text"
  }'
```

**Response:**
```json
{
  "success": true,
  "messageId": "12345"
}
```

#### GET /sms/inbox

```bash
curl -X GET "http://PHONE_IP:8080/sms/inbox?limit=10" \
  -H "X-API-Key: YOUR_KEY"
```

---

## SMS Forwarder

**GitHub:** https://github.com/pppscn/SmsForwarder

### Base URL

```
http://<PHONE_IP>:<PORT>
```

### Authentication

```http
Authorization: Basic <base64(user:pass)>
```

### Endpoints

#### POST /api/v1/send

```bash
curl -X POST http://PHONE_IP:PORT/api/v1/send \
  -H "Authorization: Basic BASE64_CREDENTIALS" \
  -H "Content-Type: application/json" \
  -d '{
    "phoneNumber": "+1234567890",
    "content": "Message text"
  }'
```

---

## Common Error Codes

| Code | Description | Resolution |
|------|-------------|------------|
| 401 | Unauthorized | Check API token/key |
| 400 | Invalid phone format | Use international format (+CountryCode) |
| 403 | Permission denied | Enable SMS permissions in app |
| 408 | Request timeout | Check network connectivity |
| 500 | Internal error | Restart gateway app |
| 503 | Service unavailable | Phone may be offline |

---

## Best Practices

### Phone Number Format

Always use international E.164 format:
- ✅ `+1234567890`
- ✅ `+447911123456`
- ❌ `07911123456`
- ❌ `(123) 456-7890`

### Rate Limiting

- Max ~1 SMS/second to avoid carrier flags
- Implement exponential backoff on failures
- Batch sends with 1-2 second delays

### Message Length

- GSM 7-bit: 160 chars per SMS
- Unicode (emoji, special chars): 70 chars per SMS
- Longer messages auto-split (concatenated SMS)

### Security

1. **Network isolation:** Keep gateway on LAN
2. **Strong tokens:** 32+ character random strings
3. **HTTPS:** Use reverse proxy if exposing externally
4. **Firewall:** Restrict access to gateway port
5. **Monitoring:** Log all API requests

---

## Troubleshooting

### Connection Refused

```bash
# Check phone is reachable
ping PHONE_IP

# Check app is running
# On phone: Open SMS Gateway app, verify server started

# Check port
nmap -p 8080 PHONE_IP
```

### Authentication Failed

```bash
# Verify token matches app settings
curl -v http://PHONE_IP:8080/api/v1/status \
  -H "Authorization: Bearer YOUR_TOKEN"

# Check for typos, trailing spaces
```

### Message Not Delivered

1. Check phone has signal
2. Verify SMS plan/credit
3. Check app logs for errors
4. Verify recipient number format
5. Check carrier spam filters

---

## Alternative Apps

If the recommended app doesn't work for your device, try:

| App | GitHub | Notes |
|-----|--------|-------|
| SMS Gateway API | itsmeichigo/SMSGateway | ⭐ Recommended, active |
| SMSGate | iamsmgate/smsgate | Good alternative |
| SMS Forwarder | pppscn/SmsForwarder | Focus on forwarding |
| KDE Connect | KDE/kdeconnect-android | Limited SMS support |

### references/capcom6_reference.md

# capcom6/android-sms-gateway Quick Reference

## API Differences from itsmeichigo/SMSGateway

| Feature | itsmeichigo | capcom6 |
|---------|-------------|---------|
| **Auth** | Bearer Token | Basic Auth (user:pass) |
| **Send Endpoint** | `/api/v1/send` | `/message` |
| **Receive** | Poll `/api/v1/messages/received` | Webhooks only |
| **Status** | `/api/v1/status` | No dedicated endpoint |
| **Bulk Send** | Individual calls | Multi-recipient in single call |
| **Encryption** | None documented | E2E encryption |
| **Server Modes** | Local only | Local + Cloud + Private |

## capcom6 API Endpoints

### Local Server
```
Base URL: http://<DEVICE_IP>:8080
```

### Cloud Server
```
Base URL: https://api.sms-gate.app/3rdparty/v1
```

### Send SMS
```bash
curl -X POST http://IP:8080/message \
  -u username:password \
  -H "Content-Type: application/json" \
  -d '{
    "textMessage": {"text": "Hello"},
    "phoneNumbers": ["+1234567890"]
  }'
```

### Register Webhook
```bash
curl -X POST http://IP:8080/webhooks \
  -u username:password \
  -H "Content-Type: application/json" \
  -d '{
    "id": "unique-id",
    "url": "https://your-server.com/webhook",
    "event": "sms:received"
  }'
```

### Webhook Payload (Incoming SMS)
```json
{
  "event": "sms:received",
  "payload": {
    "messageId": "msg_12345abcde",
    "message": "Received SMS text",
    "phoneNumber": "+1234567890",
    "simNumber": 1,
    "receivedAt": "2024-06-07T11:41:31.000+07:00"
  }
}
```

## Scripts

| Script | Purpose |
|--------|---------|
| `send_sms_capcom6.sh` | Send single SMS |
| `bulk_sms_capcom6.sh` | Bulk send (use `--multi` for single API call) |
| `register_webhook_capcom6.sh` | Register webhook for incoming SMS |
| `check_status_capcom6.sh` | Check gateway connectivity |

## Configuration

### Environment Variables
```bash
export SMS_GATEWAY_URL="http://192.168.1.100:8080"
export SMS_GATEWAY_USER="username"
export SMS_GATEWAY_PASS="password"
```

### Config File (~/.openclaw/sms-gateway-capcom6.json)
```json
{
  "gateway_url": "http://192.168.1.100:8080",
  "gateway_user": "username",
  "gateway_pass": "password",
  "server_mode": "local"
}
```

## Setup Steps

1. **Install App**
   - Download from: https://github.com/capcom6/android-sms-gateway/releases
   - Install on Android device

2. **Configure App**
   - Open app → Enable Local Server or Cloud Server
   - Note credentials (username/password displayed in app)

3. **Test Connectivity**
   ```bash
   ./scripts/check_status_capcom6.sh
   ```

4. **Send Test SMS**
   ```bash
   ./scripts/send_sms_capcom6.sh --to "+1234567890" --message "Test"
   ```

5. **Setup Webhook (Optional)**
   ```bash
   ./scripts/register_webhook_capcom6.sh --url "https://your-server.com/webhook"
   ```

## Security Best Practices

1. **Use Local Server** when possible (no external dependencies)
2. **Deploy Private Server** for production (https://docs.sms-gate.app/getting-started/private-server/)
3. **Firewall Rules** - Restrict port 8080 to trusted IPs
4. **Strong Credentials** - App generates random credentials by default
5. **HTTPS** - Use private server with TLS for external access


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nadjihamid",
  "slug": "android-sms-gateway",
  "displayName": "Android SMS Gateway",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771821430021,
    "commit": "https://github.com/openclaw/skills/commit/5d0592d9fad1e588c5215a704b41bb4a351d72fa"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "android-sms-gateway",
  "version": "2.0.0",
  "description": "Self-hosted SMS gateway using Android phone HTTP API. Supports capcom6/android-sms-gateway and itsmeichigo/SMSGateway apps.",
  "author": "anonymousClaw",
  "license": "Apache-2.0",
  "keywords": ["sms", "gateway", "android", "notifications", "alerts", "capcom6"],
  "repository": {
    "type": "git",
    "url": "https://github.com/capcom6/android-sms-gateway"
  }
}
```

### scripts/bulk_sms.sh

```shell
#!/usr/bin/env bash
#
# bulk_sms.sh - Send SMS to multiple recipients
#
# Usage:
#   ./bulk_sms.sh --recipients "+1234567890,+0987654321" --message "Broadcast"
#   ./bulk_sms.sh --recipients-file ./contacts.txt --message "Alert"
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
API_TOKEN=""
RECIPIENTS=""
RECIPIENTS_FILE=""
MESSAGE=""
SIM_SLOT=""
DELAY=1  # Delay between messages in seconds

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    cat <<EOF
Send SMS to multiple recipients via Android SMS Gateway

Usage:
  $0 --recipients <numbers> --message <text> [options]
  $0 --recipients-file <file> --message <text> [options]

Options:
  --recipients <nums>    Comma-separated phone numbers (e.g., "+1234567890,+0987654321")
  --recipients-file <f>  File with one number per line
  --message <text>       Message content
  --delay <seconds>      Delay between messages (default: 1)
  --config <file>        Path to config file (JSON)
  --url <url>            Gateway URL (overrides config/env)
  --token <token>        API token (overrides config/env)
  --sim <slot>           SIM slot number (1 or 2)
  --dry-run              Show what would be sent
  --verbose              Show detailed output
  --help                 Show this help

Environment variables:
  SMS_GATEWAY_URL        Gateway base URL
  SMS_GATEWAY_TOKEN      API authentication token
  SMS_GATEWAY_TIMEOUT    Request timeout in seconds

Examples:
  $0 --recipients "+1234567890,+0987654321" --message "Meeting reminder"
  $0 --recipients-file ./team-contacts.txt --message "Security alert"
  $0 --recipients "+1234567890" --message "Test" --dry-run

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

log_progress() {
    local current=$1
    local total=$2
    local percent=$((current * 100 / total))
    echo -ne "${BLUE}[${current}/${total}] (${percent}%)${NC} "
}

# Parse arguments
DRY_RUN=0

while [[ $# -gt 0 ]]; do
    case $1 in
        --recipients)
            RECIPIENTS="$2"
            shift 2
            ;;
        --recipients-file)
            RECIPIENTS_FILE="$2"
            shift 2
            ;;
        --message)
            MESSAGE="$2"
            shift 2
            ;;
        --delay)
            DELAY="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --token)
            API_TOKEN="$2"
            shift 2
            ;;
        --sim)
            SIM_SLOT="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Validate arguments
if [[ -z "$MESSAGE" ]]; then
    log_error "Missing required argument: --message"
    usage
fi

if [[ -z "$RECIPIENTS" && -z "$RECIPIENTS_FILE" ]]; then
    log_error "Must specify --recipients or --recipients-file"
    usage
fi

if [[ -n "$RECIPIENTS" && -n "$RECIPIENTS_FILE" ]]; then
    log_error "Cannot specify both --recipients and --recipients-file"
    usage
fi

# Load configuration
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$API_TOKEN" ]]; then
                API_TOKEN=$(jq -r '.api_token // empty' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$API_TOKEN" ]]; then
        API_TOKEN="${SMS_GATEWAY_TOKEN:-}"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$API_TOKEN" ]]; then
        log_error "API token not configured"
        exit 1
    fi
}

# Get recipient list
get_recipients() {
    local numbers=()
    
    if [[ -n "$RECIPIENTS_FILE" ]]; then
        if [[ ! -f "$RECIPIENTS_FILE" ]]; then
            log_error "Recipients file not found: $RECIPIENTS_FILE"
            exit 1
        fi
        
        while IFS= read -r line || [[ -n "$line" ]]; do
            # Skip empty lines and comments
            line=$(echo "$line" | sed 's/#.*//' | tr -d '[:space:]')
            if [[ -n "$line" ]]; then
                numbers+=("$line")
            fi
        done < "$RECIPIENTS_FILE"
    else
        # Parse comma-separated list
        IFS=',' read -ra numbers <<< "$RECIPIENTS"
    fi
    
    # Validate and clean numbers
    local valid_numbers=()
    for num in "${numbers[@]}"; do
        # Basic validation: should start with + or contain digits
        if [[ "$num" =~ ^\+?[0-9]+$ ]]; then
            # Ensure starts with +
            if [[ ! "$num" =~ ^\+ ]]; then
                num="+$num"
            fi
            valid_numbers+=("$num")
        else
            log_warn "Invalid number format: $num (skipping)"
        fi
    done
    
    if [[ ${#valid_numbers[@]} -eq 0 ]]; then
        log_error "No valid recipients found"
        exit 1
    fi
    
    printf '%s\n' "${valid_numbers[@]}"
}

# Send single SMS
send_single() {
    local to="$1"
    local message="$2"
    
    local url="${GATEWAY_URL}/api/v1/send"
    local auth_header="Authorization: Bearer ${API_TOKEN}"
    
    local payload="{\"phone\":\"${to}\",\"message\":\"${message}\""
    if [[ -n "$SIM_SLOT" ]]; then
        payload="${payload},\"sim\":${SIM_SLOT}"
    fi
    payload="${payload}}"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -H "$auth_header" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        return 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    
    if [[ "$http_code" == "200" || "$http_code" == "201" ]]; then
        return 0
    else
        return 1
    fi
}

# Main
main() {
    load_config
    
    # Get recipient list
    mapfile -t recipients < <(get_recipients)
    local total=${#recipients[@]}
    
    log_info "Preparing to send to $total recipient(s)"
    
    if [[ "$DRY_RUN" == "1" ]]; then
        echo ""
        echo "[DRY RUN] Would send to:"
        for num in "${recipients[@]}"; do
            echo "  - $num"
        done
        echo ""
        echo "Message: $MESSAGE"
        echo ""
        log_info "Dry run complete"
        exit 0
    fi
    
    # Send messages
    local sent=0
    local failed=0
    
    echo ""
    for i in "${!recipients[@]}"; do
        local num="${recipients[$i]}"
        local current=$((i + 1))
        
        log_progress "$current" "$total"
        
        if send_single "$num" "$MESSAGE"; then
            echo -e "${GREEN}✓${NC} $num"
            ((sent++))
        else
            echo -e "${RED}✗${NC} $num"
            ((failed++))
        fi
        
        # Delay between messages (except after last)
        if [[ $i -lt $((total - 1)) && "$DELAY" -gt 0 ]]; then
            sleep "$DELAY"
        fi
    done
    
    echo ""
    log_info "Bulk send complete: $sent sent, $failed failed"
    
    if [[ $failed -gt 0 ]]; then
        exit 1
    fi
}

main "$@"
```

### scripts/bulk_sms_capcom6.sh

```shell
#!/usr/bin/env bash
#
# bulk_sms_capcom6.sh - Send SMS to multiple recipients (capcom6/android-sms-gateway)
#
# Usage:
#   ./bulk_sms_capcom6.sh --recipients "+1234567890,+0987654321" --message "Broadcast"
#   ./bulk_sms_capcom6.sh --recipients-file ./contacts.txt --message "Alert"
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
GATEWAY_USER=""
GATEWAY_PASS=""
RECIPIENTS=""
RECIPIENTS_FILE=""
MESSAGE=""
SIM_SLOT=""
DELAY=1  # Delay between messages in seconds
SERVER_MODE="local"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
    cat <<EOF
Send SMS to multiple recipients via capcom6/android-sms-gateway

Usage:
  $0 --recipients <numbers> --message <text> [options]
  $0 --recipients-file <file> --message <text> [options]

Options:
  --recipients <nums>    Comma-separated phone numbers (e.g., "+1234567890,+0987654321")
  --recipients-file <f>  File with one number per line
  --message <text>       Message content
  --delay <seconds>      Delay between messages (default: 1)
  --config <file>        Path to config file (JSON)
  --url <gateway-url>    Gateway URL (overrides config/env)
  --user <username>      Basic auth username
  --pass <password>      Basic auth password
  --mode <local|cloud>   Server mode: local or cloud
  --sim <slot>           SIM slot number (1 or 2)
  --dry-run              Show what would be sent
  --verbose              Show detailed output
  --help                 Show this help

Environment variables:
  SMS_GATEWAY_URL        Gateway base URL
  SMS_GATEWAY_USER       Basic auth username
  SMS_GATEWAY_PASS       Basic auth password
  SMS_GATEWAY_TIMEOUT    Request timeout in seconds

Examples:
  $0 --recipients "+1234567890,+0987654321" --message "Meeting reminder"
  $0 --recipients-file ./team-contacts.txt --message "Security alert"
  $0 --mode cloud --recipients "+1234567890" --message "Test" --dry-run

⚠️  Note: capcom6 API supports multiple phone numbers in a single request!
   For bulk sends, consider using the multi-recipient format instead of
   sending individual messages.

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

log_progress() {
    local current=$1
    local total=$2
    local percent=$((current * 100 / total))
    echo -ne "${BLUE}[${current}/${total}] (${percent}%)${NC} "
}

# Parse arguments
DRY_RUN=0
MULTI_RECIPIENT=0  # Use capcom6's multi-recipient feature

while [[ $# -gt 0 ]]; do
    case $1 in
        --recipients)
            RECIPIENTS="$2"
            shift 2
            ;;
        --recipients-file)
            RECIPIENTS_FILE="$2"
            shift 2
            ;;
        --message)
            MESSAGE="$2"
            shift 2
            ;;
        --delay)
            DELAY="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --user)
            GATEWAY_USER="$2"
            shift 2
            ;;
        --pass)
            GATEWAY_PASS="$2"
            shift 2
            ;;
        --mode)
            SERVER_MODE="$2"
            shift 2
            ;;
        --sim)
            SIM_SLOT="$2"
            shift 2
            ;;
        --multi)
            MULTI_RECIPIENT=1
            shift
            ;;
        --dry-run)
            DRY_RUN=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Validate arguments
if [[ -z "$MESSAGE" ]]; then
    log_error "Missing required argument: --message"
    usage
fi

if [[ -z "$RECIPIENTS" && -z "$RECIPIENTS_FILE" ]]; then
    log_error "Must specify --recipients or --recipients-file"
    usage
fi

if [[ -n "$RECIPIENTS" && -n "$RECIPIENTS_FILE" ]]; then
    log_error "Cannot specify both --recipients and --recipients-file"
    usage
fi

# Load configuration
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_USER" ]]; then
                GATEWAY_USER=$(jq -r '.gateway_user // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_PASS" ]]; then
                GATEWAY_PASS=$(jq -r '.gateway_pass // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$SERVER_MODE" || "$SERVER_MODE" == "local" ]]; then
                SERVER_MODE=$(jq -r '.server_mode // "local"' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        GATEWAY_USER="${SMS_GATEWAY_USER:-}"
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        GATEWAY_PASS="${SMS_GATEWAY_PASS:-}"
    fi
    
    # Set default URL based on mode
    if [[ "$SERVER_MODE" == "cloud" ]]; then
        GATEWAY_URL="https://api.sms-gate.app/3rdparty/v1"
        log_verbose "Using cloud server mode"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        log_error "Username not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        log_error "Password not configured"
        exit 1
    fi
}

# Get recipient list
get_recipients() {
    local numbers=()
    
    if [[ -n "$RECIPIENTS_FILE" ]]; then
        if [[ ! -f "$RECIPIENTS_FILE" ]]; then
            log_error "Recipients file not found: $RECIPIENTS_FILE"
            exit 1
        fi
        
        while IFS= read -r line || [[ -n "$line" ]]; do
            # Skip empty lines and comments
            line=$(echo "$line" | sed 's/#.*//' | tr -d '[:space:]')
            if [[ -n "$line" ]]; then
                numbers+=("$line")
            fi
        done < "$RECIPIENTS_FILE"
    else
        # Parse comma-separated list
        IFS=',' read -ra numbers <<< "$RECIPIENTS"
    fi
    
    # Validate and clean numbers
    local valid_numbers=()
    for num in "${numbers[@]}"; do
        # Basic validation: should start with + or contain digits
        if [[ "$num" =~ ^\+?[0-9]+$ ]]; then
            # Ensure starts with +
            if [[ ! "$num" =~ ^\+ ]]; then
                num="+$num"
            fi
            valid_numbers+=("$num")
        else
            log_warn "Invalid number format: $num (skipping)"
        fi
    done
    
    if [[ ${#valid_numbers[@]} -eq 0 ]]; then
        log_error "No valid recipients found"
        exit 1
    fi
    
    printf '%s\n' "${valid_numbers[@]}"
}

# Send SMS to multiple recipients in single request (capcom6 feature!)
send_sms_multi() {
    local -a phones=("$@")
    local url="${GATEWAY_URL}/message"
    
    # Build phone numbers JSON array
    local phones_json=""
    for phone in "${phones[@]}"; do
        if [[ -n "$phones_json" ]]; then
            phones_json="${phones_json},"
        fi
        phones_json="${phones_json}\"${phone}\""
    done
    
    # Build payload for capcom6 multi-recipient
    # Format: {"textMessage": {"text": "..."}, "phoneNumbers": ["+1234", "+5678"]}
    local payload="{\"textMessage\":{\"text\":\"${MESSAGE}\"},\"phoneNumbers\":[${phones_json}]}"
    if [[ -n "$SIM_SLOT" ]]; then
        payload="${payload},\"simSlot\":${SIM_SLOT}"
    fi
    payload="${payload}}"
    
    log_verbose "POST $url"
    log_verbose "Payload: $payload"
    
    if [[ "${DRY_RUN:-0}" == "1" ]]; then
        echo "[DRY RUN] Would send to ${#phones[@]} recipients:"
        for phone in "${phones[@]}"; do
            echo "  - $phone"
        done
        echo "  Message: $MESSAGE"
        return 0
    fi
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        return 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    
    if [[ "$http_code" == "200" || "$http_code" == "201" || "$http_code" == "202" ]]; then
        return 0
    else
        return 1
    fi
}

# Send single SMS (fallback)
send_single() {
    local to="$1"
    local url="${GATEWAY_URL}/message"
    
    local payload="{\"textMessage\":{\"text\":\"${MESSAGE}\"},\"phoneNumbers\":[\"${to}\"]}"
    if [[ -n "$SIM_SLOT" ]]; then
        payload="${payload},\"simSlot\":${SIM_SLOT}"
    fi
    payload="${payload}}"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        return 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    
    if [[ "$http_code" == "200" || "$http_code" == "201" || "$http_code" == "202" ]]; then
        return 0
    else
        return 1
    fi
}

# Main
main() {
    load_config
    
    # Get recipient list
    mapfile -t recipients < <(get_recipients)
    local total=${#recipients[@]}
    
    log_info "Preparing to send to $total recipient(s)"
    log_verbose "Server mode: $SERVER_MODE"
    log_verbose "Multi-recipient mode: $MULTI_RECIPIENT"
    
    if [[ "$DRY_RUN" == "1" ]]; then
        echo ""
        echo "[DRY RUN] Would send to:"
        for num in "${recipients[@]}"; do
            echo "  - $num"
        done
        echo ""
        echo "Message: $MESSAGE"
        echo ""
        log_info "Dry run complete"
        exit 0
    fi
    
    # capcom6 supports multiple recipients in single request!
    if [[ "$MULTI_RECIPIENT" == "1" ]]; then
        log_info "Using multi-recipient mode (single API call)"
        if send_sms_multi "${recipients[@]}"; then
            log_info "✓ Bulk send complete: $total sent"
            exit 0
        else
            log_error "❌ Bulk send failed"
            exit 1
        fi
    fi
    
    # Individual sends (fallback or for better error tracking)
    local sent=0
    local failed=0
    
    echo ""
    for i in "${!recipients[@]}"; do
        local num="${recipients[$i]}"
        local current=$((i + 1))
        
        log_progress "$current" "$total"
        
        if send_single "$num" "$MESSAGE"; then
            echo -e "${GREEN}✓${NC} $num"
            ((sent++))
        else
            echo -e "${RED}✗${NC} $num"
            ((failed++))
        fi
        
        # Delay between messages (except after last)
        if [[ $i -lt $((total - 1)) && "$DELAY" -gt 0 ]]; then
            sleep "$DELAY"
        fi
    done
    
    echo ""
    log_info "Bulk send complete: $sent sent, $failed failed"
    
    if [[ $failed -gt 0 ]]; then
        exit 1
    fi
}

main "$@"
```

### scripts/check_status.sh

```shell
#!/usr/bin/env bash
#
# check_status.sh - Check Android SMS Gateway health status
#
# Usage:
#   ./check_status.sh
#   ./check_status.sh --json
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-10}"
CONFIG_FILE=""
GATEWAY_URL=""
API_TOKEN=""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
    cat <<EOF
Check Android SMS Gateway health status

Usage:
  $0 [options]

Options:
  --config <file>      Path to config file (JSON)
  --url <url>          Gateway URL (overrides config/env)
  --token <token>      API token (overrides config/env)
  --json               Output as JSON
  --verbose            Show detailed output
  --help               Show this help

Environment variables:
  SMS_GATEWAY_URL      Gateway base URL
  SMS_GATEWAY_TOKEN    API authentication token
  SMS_GATEWAY_TIMEOUT  Request timeout in seconds

Exit codes:
  0 - Gateway is healthy
  1 - Gateway is unreachable or error
  2 - Gateway returned error status

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
JSON_OUTPUT=0

while [[ $# -gt 0 ]]; do
    case $1 in
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --token)
            API_TOKEN="$2"
            shift 2
            ;;
        --json)
            JSON_OUTPUT=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Load configuration
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$API_TOKEN" ]]; then
                API_TOKEN=$(jq -r '.api_token // empty' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$API_TOKEN" ]]; then
        API_TOKEN="${SMS_GATEWAY_TOKEN:-}"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$API_TOKEN" ]]; then
        log_error "API token not configured"
        exit 1
    fi
}

# Check gateway status
check_status() {
    local url="${GATEWAY_URL}/api/v1/status"
    local auth_header="Authorization: Bearer ${API_TOKEN}"
    
    log_verbose "GET $url"
    
    local start_time=$(date +%s%N)
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X GET "$url" \
        -H "$auth_header" \
        -H "Accept: application/json" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "❌ Gateway unreachable at $GATEWAY_URL"
        if [[ "$JSON_OUTPUT" == "1" ]]; then
            echo '{"status":"unreachable","error":"Connection failed"}'
        fi
        exit 1
    }
    
    local end_time=$(date +%s%N)
    local latency=$(( (end_time - start_time) / 1000000 )) # Convert to ms
    
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    log_verbose "HTTP $http_code (${latency}ms)"
    
    if [[ "$http_code" != "200" ]]; then
        log_error "❌ Gateway returned HTTP $http_code"
        if [[ "$JSON_OUTPUT" == "1" ]]; then
            echo "{\"status\":\"error\",\"http_code\":$http_code}"
        fi
        exit 2
    fi
    
    # Parse response
    local status="unknown"
    local phone_number=""
    local signal_strength=""
    local sms_count=""
    
    if command -v jq &> /dev/null; then
        status=$(echo "$body" | jq -r '.status // .state // "unknown"' 2>/dev/null || echo "unknown")
        phone_number=$(echo "$body" | jq -r '.phone_number // .number // ""' 2>/dev/null || echo "")
        signal_strength=$(echo "$body" | jq -r '.signal_strength // .signal // ""' 2>/dev/null || echo "")
        sms_count=$(echo "$body" | jq -r '.pending_messages // .sms_count // ""' 2>/dev/null || echo "")
    fi
    
    # Output
    if [[ "$JSON_OUTPUT" == "1" ]]; then
        echo "{\"status\":\"$status\",\"latency_ms\":$latency,\"phone_number\":\"$phone_number\",\"signal\":\"$signal_strength\"}"
    else
        echo ""
        echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
        echo -e "${BLUE}║${NC}  🛡️  Android SMS Gateway Status    ${BLUE}║${NC}"
        echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
        echo ""
        
        if [[ "$status" == "online" || "$status" == "running" || "$status" == "ok" ]]; then
            echo -e "  Status:        ${GREEN}● Online${NC}"
        else
            echo -e "  Status:        ${YELLOW}● $status${NC}"
        fi
        
        echo -e "  URL:           $GATEWAY_URL"
        echo -e "  Latency:       ${latency}ms"
        
        if [[ -n "$phone_number" ]]; then
            echo -e "  Phone:         $phone_number"
        fi
        if [[ -n "$signal_strength" ]]; then
            echo -e "  Signal:        $signal_strength"
        fi
        if [[ -n "$sms_count" ]]; then
            echo -e "  Pending SMS:   $sms_count"
        fi
        
        echo ""
        log_info "Gateway is healthy"
    fi
    
    exit 0
}

# Main
main() {
    load_config
    check_status
}

main "$@"
```

### scripts/check_status_capcom6.sh

```shell
#!/usr/bin/env bash
#
# check_status_capcom6.sh - Check capcom6/android-sms-gateway health status
#
# Usage:
#   ./check_status_capcom6.sh
#   ./check_status_capcom6.sh --json
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-10}"
CONFIG_FILE=""
GATEWAY_URL=""
GATEWAY_USER=""
GATEWAY_PASS=""
SERVER_MODE="local"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
    cat <<EOF
Check capcom6/android-sms-gateway health status

Usage:
  $0 [options]

Options:
  --config <file>      Path to config file (JSON)
  --url <gateway-url>  Gateway URL (overrides config/env)
  --user <username>    Basic auth username
  --pass <password>    Basic auth password
  --mode <local|cloud> Server mode: local or cloud
  --json               Output as JSON
  --verbose            Show detailed output
  --help               Show this help

Environment variables:
  SMS_GATEWAY_URL      Gateway base URL
  SMS_GATEWAY_USER     Basic auth username
  SMS_GATEWAY_PASS     Basic auth password
  SMS_GATEWAY_TIMEOUT  Request timeout in seconds

Exit codes:
  0 - Gateway is healthy
  1 - Gateway is unreachable or error
  2 - Gateway returned error status

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
JSON_OUTPUT=0

while [[ $# -gt 0 ]]; do
    case $1 in
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --user)
            GATEWAY_USER="$2"
            shift 2
            ;;
        --pass)
            GATEWAY_PASS="$2"
            shift 2
            ;;
        --mode)
            SERVER_MODE="$2"
            shift 2
            ;;
        --json)
            JSON_OUTPUT=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Load configuration
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_USER" ]]; then
                GATEWAY_USER=$(jq -r '.gateway_user // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_PASS" ]]; then
                GATEWAY_PASS=$(jq -r '.gateway_pass // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$SERVER_MODE" || "$SERVER_MODE" == "local" ]]; then
                SERVER_MODE=$(jq -r '.server_mode // "local"' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        GATEWAY_USER="${SMS_GATEWAY_USER:-}"
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        GATEWAY_PASS="${SMS_GATEWAY_PASS:-}"
    fi
    
    # Set default URL based on mode
    if [[ "$SERVER_MODE" == "cloud" ]]; then
        GATEWAY_URL="https://api.sms-gate.app/3rdparty/v1"
        log_verbose "Using cloud server mode"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        log_error "Username not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        log_error "Password not configured"
        exit 1
    fi
}

# Check gateway status
# Note: capcom6 API doesn't have a dedicated /status endpoint
# We'll test connectivity by making a minimal request
check_status() {
    # Try to get device info or test connectivity
    # capcom6 doesn't have a status endpoint, so we test the message endpoint
    local url="${GATEWAY_URL}/message"
    
    log_verbose "Testing connectivity to $url"
    
    local start_time=$(date +%s%N)
    
    # Make a minimal OPTIONS or GET request to test connectivity
    # Since POST requires a body, we'll just test TCP connectivity
    local response
    local http_code
    
    # Test with a HEAD request first (if supported)
    response=$(curl -s -w "\n%{http_code}" \
        -I "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "❌ Gateway unreachable at $GATEWAY_URL"
        if [[ "$JSON_OUTPUT" == "1" ]]; then
            echo '{"status":"unreachable","error":"Connection failed"}'
        fi
        exit 1
    }
    
    local end_time=$(date +%s%N)
    local latency=$(( (end_time - start_time) / 1000000 )) # Convert to ms
    
    http_code=$(echo "$response" | tail -n1)
    
    log_verbose "HTTP $http_code (${latency}ms)"
    
    # 405 Method Not Allowed is OK - means server is up but doesn't support HEAD
    # 401/403 means server is up but auth might be wrong
    # 200/201 means server is fully functional
    if [[ "$http_code" =~ ^(200|201|204|405|401|403)$ ]]; then
        if [[ "$JSON_OUTPUT" == "1" ]]; then
            echo "{\"status\":\"online\",\"latency_ms\":$latency,\"mode\":\"$SERVER_MODE\"}"
        else
            echo ""
            echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
            echo -e "${BLUE}║${NC}  🛡️  Android SMS Gateway Status    ${BLUE}║${NC}"
            echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
            echo ""
            echo -e "  Status:        ${GREEN}● Online${NC}"
            echo -e "  URL:           $GATEWAY_URL"
            echo -e "  Mode:          $SERVER_MODE"
            echo -e "  Latency:       ${latency}ms"
            echo -e "  Auth:          Basic (${GATEWAY_USER})"
            echo ""
            
            if [[ "$http_code" == "401" || "$http_code" == "403" ]]; then
                echo -e "  ${YELLOW}⚠ Auth may be incorrect${NC}"
            fi
            
            log_info "Gateway is reachable"
        fi
        exit 0
    else
        log_error "❌ Gateway returned HTTP $http_code"
        if [[ "$JSON_OUTPUT" == "1" ]]; then
            echo "{\"status\":\"error\",\"http_code\":$http_code,\"latency_ms\":$latency}"
        fi
        exit 2
    fi
}

# Alternative: Check local server status (device must have local server enabled)
check_local_server() {
    local url="${GATEWAY_URL}/"
    
    log_verbose "Checking local server at $url"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X GET "$url" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "❌ Local server not responding"
        exit 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    
    if [[ "$http_code" == "200" || "$http_code" == "401" ]]; then
        log_info "✓ Local server is running"
        exit 0
    else
        log_error "❌ Local server returned HTTP $http_code"
        exit 1
    fi
}

# Main
main() {
    load_config
    check_status
}

main "$@"
```

### scripts/receive_sms.sh

```shell
#!/usr/bin/env bash
#
# receive_sms.sh - Fetch received SMS messages from Android SMS Gateway
#
# Usage:
#   ./receive_sms.sh --limit 10
#   ./receive_sms.sh --since "2026-02-22T00:00:00Z"
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
API_TOKEN=""
LIMIT=10
SINCE=""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    cat <<EOF
Fetch received SMS messages from Android SMS Gateway

Usage:
  $0 [options]

Options:
  --limit <n>          Number of messages to fetch (default: 10)
  --since <timestamp>  Fetch messages since ISO 8601 timestamp
  --config <file>      Path to config file (JSON)
  --url <url>          Gateway URL (overrides config/env)
  --token <token>      API token (overrides config/env)
  --json               Output as JSON
  --verbose            Show detailed output
  --help               Show this help

Environment variables:
  SMS_GATEWAY_URL      Gateway base URL
  SMS_GATEWAY_TOKEN    API authentication token
  SMS_GATEWAY_TIMEOUT  Request timeout in seconds

Examples:
  $0 --limit 20
  $0 --since "2026-02-22T08:00:00Z"
  $0 --json --limit 5

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
JSON_OUTPUT=0

while [[ $# -gt 0 ]]; do
    case $1 in
        --limit)
            LIMIT="$2"
            shift 2
            ;;
        --since)
            SINCE="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --token)
            API_TOKEN="$2"
            shift 2
            ;;
        --json)
            JSON_OUTPUT=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Load configuration (same as send_sms.sh)
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        log_verbose "Loading config from: $CONFIG_FILE"
        
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$API_TOKEN" ]]; then
                API_TOKEN=$(jq -r '.api_token // empty' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$API_TOKEN" ]]; then
        API_TOKEN="${SMS_GATEWAY_TOKEN:-}"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$API_TOKEN" ]]; then
        log_error "API token not configured"
        exit 1
    fi
}

# Fetch received messages
fetch_messages() {
    local url="${GATEWAY_URL}/api/v1/messages/received"
    local auth_header="Authorization: Bearer ${API_TOKEN}"
    local query_params="limit=${LIMIT}"
    
    if [[ -n "$SINCE" ]]; then
        query_params="${query_params}&since=${SINCE}"
    fi
    
    log_verbose "GET ${url}?${query_params}"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X GET "${url}?${query_params}" \
        -H "$auth_header" \
        -H "Accept: application/json" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "Failed to connect to gateway"
        exit 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    log_verbose "HTTP $http_code"
    
    if [[ "$http_code" != "200" ]]; then
        log_error "Gateway returned HTTP $http_code"
        exit 1
    fi
    
    # Output
    if [[ "$JSON_OUTPUT" == "1" ]]; then
        echo "$body"
    else
        # Pretty print
        if command -v jq &> /dev/null; then
            local messages=$(echo "$body" | jq -r '.messages // .data // []' 2>/dev/null)
            local count=$(echo "$messages" | jq 'length')
            
            if [[ "$count" == "0" ]]; then
                log_info "No messages found"
                return 0
            fi
            
            log_info "Found $count message(s):"
            echo ""
            
            echo "$messages" | jq -r '.[] | "📱 From: \(.from // .sender)\n📅 Time: \(.received_at // .timestamp)\n💬 Message: \(.message // .text)\n---"'
        else
            echo "$body"
        fi
    fi
}

# Main
main() {
    load_config
    fetch_messages
}

main "$@"
```

### scripts/register_webhook_capcom6.sh

```shell
#!/usr/bin/env bash
#
# register_webhook_capcom6.sh - Register webhook for incoming SMS (capcom6/android-sms-gateway)
#
# Usage:
#   ./register_webhook_capcom6.sh --url "https://your-server.com/webhook"
#   ./register_webhook_capcom6.sh --list
#   ./register_webhook_capcom6.sh --delete "webhook-id"
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
GATEWAY_USER=""
GATEWAY_PASS=""
WEBHOOK_URL=""
WEBHOOK_ID=""
WEBHOOK_EVENT="sms:received"
SERVER_MODE="local"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
    cat <<EOF
Manage webhooks for capcom6/android-sms-gateway

Usage:
  $0 --url <webhook-url> [options]    Register new webhook
  $0 --list                           List registered webhooks
  $0 --delete <webhook-id>            Delete a webhook

Options:
  --url <url>             Webhook URL to register (for incoming SMS)
  --event <event>         Event type: sms:received, mms:received, message:status (default: sms:received)
  --id <webhook-id>       Webhook ID (for deletion)
  --list                  List all registered webhooks
  --config <file>         Path to config file (JSON)
  --url <gateway-url>     Gateway URL (overrides config/env)
  --user <username>       Basic auth username
  --pass <password>       Basic auth password
  --mode <local|cloud>    Server mode: local or cloud
  --timeout <seconds>     Request timeout (default: 30)
  --verbose               Show detailed output
  --help                  Show this help

Environment variables:
  SMS_GATEWAY_URL         Gateway base URL
  SMS_GATEWAY_USER        Basic auth username
  SMS_GATEWAY_PASS        Basic auth password
  SMS_GATEWAY_TIMEOUT     Request timeout in seconds

Examples:
  # Register webhook for incoming SMS
  $0 --url "https://your-server.com/sms-webhook"
  
  # Register for MMS events
  $0 --url "https://your-server.com/mms-webhook" --event "mms:received"
  
  # List webhooks
  $0 --list
  
  # Delete webhook
  $0 --delete "webhook-123"
  
  # Cloud mode
  $0 --mode cloud --url "https://your-server.com/webhook"

Notes:
  - Webhook URL must be publicly accessible (HTTPS recommended)
  - For testing, use https://webhook.site to get a temporary URL
  - Webhooks are transmitted directly from the device
  - Local and Cloud mode webhooks are independent

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
ACTION=""
LIST_WEBHOOKS=0

while [[ $# -gt 0 ]]; do
    case $1 in
        --url)
            if [[ -z "$ACTION" ]]; then
                ACTION="register"
            fi
            WEBHOOK_URL="$2"
            shift 2
            ;;
        --event)
            WEBHOOK_EVENT="$2"
            shift 2
            ;;
        --id)
            WEBHOOK_ID="$2"
            shift 2
            ;;
        --delete)
            ACTION="delete"
            WEBHOOK_ID="$2"
            shift 2
            ;;
        --list)
            ACTION="list"
            LIST_WEBHOOKS=1
            shift
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --gateway-url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --user)
            GATEWAY_USER="$2"
            shift 2
            ;;
        --pass)
            GATEWAY_PASS="$2"
            shift 2
            ;;
        --mode)
            SERVER_MODE="$2"
            shift 2
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Load configuration
load_config() {
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        log_verbose "Loading config from: $CONFIG_FILE"
        
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_USER" ]]; then
                GATEWAY_USER=$(jq -r '.gateway_user // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_PASS" ]]; then
                GATEWAY_PASS=$(jq -r '.gateway_pass // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$SERVER_MODE" || "$SERVER_MODE" == "local" ]]; then
                SERVER_MODE=$(jq -r '.server_mode // "local"' "$CONFIG_FILE")
            fi
        fi
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        GATEWAY_USER="${SMS_GATEWAY_USER:-}"
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        GATEWAY_PASS="${SMS_GATEWAY_PASS:-}"
    fi
    
    # Set default URL based on mode
    if [[ "$SERVER_MODE" == "cloud" ]]; then
        GATEWAY_URL="https://api.sms-gate.app/3rdparty/v1"
        log_verbose "Using cloud server mode"
    fi
    
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        log_error "Username not configured"
        exit 1
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        log_error "Password not configured"
        exit 1
    fi
}

# Register webhook
register_webhook() {
    if [[ -z "$WEBHOOK_URL" ]]; then
        log_error "Webhook URL required for registration"
        exit 1
    fi
    
    local url="${GATEWAY_URL}/webhooks"
    local webhook_id="${WEBHOOK_ID:-webhook_$(date +%s)_$$}"
    
    local payload="{\"id\":\"${webhook_id}\",\"url\":\"${WEBHOOK_URL}\",\"event\":\"${WEBHOOK_EVENT}\"}"
    
    log_info "Registering webhook..."
    log_verbose "POST $url"
    log_verbose "Payload: $payload"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "Failed to connect to gateway"
        exit 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    log_verbose "HTTP $http_code"
    
    if [[ "$http_code" == "200" || "$http_code" == "201" ]]; then
        log_info "✓ Webhook registered successfully"
        echo ""
        echo "  Webhook ID:  $webhook_id"
        echo "  URL:         $WEBHOOK_URL"
        echo "  Event:       $WEBHOOK_EVENT"
        echo ""
        echo "  Test by sending an SMS to the device."
        echo "  Payload will be POSTed to your webhook URL."
    else
        log_error "Failed to register webhook (HTTP $http_code)"
        log_error "Response: $body"
        exit 1
    fi
}

# List webhooks
list_webhooks() {
    # Note: capcom6 API may not have a list endpoint
    # This is a placeholder - adjust based on actual API
    log_warn "Webhook listing not supported by capcom6 API"
    log_info "Check your device app for registered webhooks"
    exit 0
}

# Delete webhook
delete_webhook() {
    if [[ -z "$WEBHOOK_ID" ]]; then
        log_error "Webhook ID required for deletion"
        exit 1
    fi
    
    local url="${GATEWAY_URL}/webhooks/${WEBHOOK_ID}"
    
    log_info "Deleting webhook: $WEBHOOK_ID"
    log_verbose "DELETE $url"
    
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X DELETE "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "Failed to connect to gateway"
        exit 1
    }
    
    http_code=$(echo "$response" | tail -n1)
    
    log_verbose "HTTP $http_code"
    
    if [[ "$http_code" == "200" || "$http_code" == "204" ]]; then
        log_info "✓ Webhook deleted successfully"
    else
        log_error "Failed to delete webhook (HTTP $http_code)"
        exit 1
    fi
}

# Main
main() {
    load_config
    
    if [[ -z "$ACTION" ]]; then
        log_error "No action specified. Use --url, --list, or --delete"
        usage
    fi
    
    case $ACTION in
        register)
            register_webhook
            ;;
        list)
            list_webhooks
            ;;
        delete)
            delete_webhook
            ;;
        *)
            log_error "Unknown action: $ACTION"
            usage
            ;;
    esac
}

main "$@"
```

### scripts/send_sms.sh

```shell
#!/usr/bin/env bash
#
# send_sms.sh - Send SMS via Android SMS Gateway
#
# Usage:
#   ./send_sms.sh --to "+1234567890" --message "Hello"
#   ./send_sms.sh --config ~/.openclaw/sms-gateway.json --to "+1234567890" --message "Hello"
#
# Environment variables:
#   SMS_GATEWAY_URL   - Gateway base URL (e.g., http://192.168.1.100:8080)
#   SMS_GATEWAY_TOKEN - API authentication token
#   SMS_GATEWAY_TIMEOUT - Request timeout in seconds (default: 30)
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
API_TOKEN=""
TO=""
MESSAGE=""
SIM_SLOT=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

usage() {
    cat <<EOF
Send SMS via Android SMS Gateway

Usage:
  $0 --to <number> --message <text> [options]
  $0 --config <file> --to <number> --message <text>

Options:
  --to <number>        Recipient phone number (include country code, e.g., +1234567890)
  --message <text>     Message content
  --config <file>      Path to config file (JSON)
  --url <url>          Gateway URL (overrides config/env)
  --token <token>      API token (overrides config/env)
  --sim <slot>         SIM slot number (1 or 2, for dual SIM phones)
  --timeout <seconds>  Request timeout (default: 30)
  --dry-run            Show request without sending
  --verbose            Show detailed output
  --help               Show this help

Environment variables:
  SMS_GATEWAY_URL      Gateway base URL
  SMS_GATEWAY_TOKEN    API authentication token
  SMS_GATEWAY_TIMEOUT  Request timeout in seconds

Examples:
  $0 --to "+1234567890" --message "Hello from OpenClaw"
  $0 --config ~/.openclaw/sms-gateway.json --to "+1234567890" --message "Alert"
  SMS_GATEWAY_URL="http://192.168.1.100:8080" $0 --to "+1234567890" --message "Test"

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --to)
            TO="$2"
            shift 2
            ;;
        --message)
            MESSAGE="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --token)
            API_TOKEN="$2"
            shift 2
            ;;
        --sim)
            SIM_SLOT="$2"
            shift 2
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Validate required arguments
if [[ -z "$TO" ]]; then
    log_error "Missing required argument: --to"
    usage
fi

if [[ -z "$MESSAGE" ]]; then
    log_error "Missing required argument: --message"
    usage
fi

# Load configuration
load_config() {
    # Priority: CLI args > config file > environment variables
    
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        log_verbose "Loading config from: $CONFIG_FILE"
        
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$API_TOKEN" ]]; then
                API_TOKEN=$(jq -r '.api_token // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$TIMEOUT" ]]; then
                TIMEOUT=$(jq -r '.timeout_seconds // 30' "$CONFIG_FILE")
            fi
        else
            log_warn "jq not found, cannot parse config file. Using env/CLI args only."
        fi
    fi
    
    # Fall back to environment variables
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$API_TOKEN" ]]; then
        API_TOKEN="${SMS_GATEWAY_TOKEN:-}"
    fi
    
    # Validate we have required config
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured. Set SMS_GATEWAY_URL env var, use --url, or provide --config"
        exit 1
    fi
    
    if [[ -z "$API_TOKEN" ]]; then
        log_error "API token not configured. Set SMS_GATEWAY_TOKEN env var, use --token, or provide --config"
        exit 1
    fi
}

# Send SMS via SMS Gateway API (itsmeichigo/SMSGateway)
send_sms_gateway_api() {
    local to="$1"
    local message="$2"
    local sim_slot="$3"
    
    local url="${GATEWAY_URL}/api/v1/send"
    local auth_header="Authorization: Bearer ${API_TOKEN}"
    
    # Build JSON payload
    local payload="{\"phone\":\"${to}\",\"message\":\"${message}\""
    if [[ -n "$sim_slot" ]]; then
        payload="${payload},\"sim\":${sim_slot}"
    fi
    payload="${payload}}"
    
    log_verbose "POST $url"
    log_verbose "Payload: $payload"
    
    if [[ "${DRY_RUN:-0}" == "1" ]]; then
        echo "[DRY RUN] Would send:"
        echo "  URL: $url"
        echo "  To: $to"
        echo "  Message: $message"
        echo "  Payload: $payload"
        return 0
    fi
    
    # Send request
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -H "$auth_header" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "Failed to connect to gateway at $GATEWAY_URL"
        exit 1
    }
    
    # Extract HTTP code (last line) and body (everything else)
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    log_verbose "HTTP $http_code"
    log_verbose "Response: $body"
    
    # Check response
    if [[ "$http_code" == "200" || "$http_code" == "201" ]]; then
        # Parse response for message ID
        local message_id=""
        if command -v jq &> /dev/null; then
            message_id=$(echo "$body" | jq -r '.message_id // .id // "unknown"' 2>/dev/null || echo "unknown")
        fi
        log_info "SMS sent successfully (ID: $message_id)"
        echo "$message_id"
    else
        log_error "Gateway returned HTTP $http_code"
        if command -v jq &> /dev/null; then
            local error_msg=$(echo "$body" | jq -r '.error // .message // "Unknown error"' 2>/dev/null || echo "$body")
            log_error "Error: $error_msg"
        else
            log_error "Response: $body"
        fi
        exit 1
    fi
}

# Main
main() {
    log_verbose "Starting SMS send"
    log_verbose "To: $TO"
    log_verbose "Message length: ${#MESSAGE} chars"
    
    # Load configuration
    load_config
    
    log_verbose "Gateway URL: $GATEWAY_URL"
    log_verbose "Timeout: ${TIMEOUT}s"
    
    # Check message length
    if [[ ${#MESSAGE} -gt 160 ]]; then
        log_warn "Message is ${#MESSAGE} chars - will be split into multiple SMS"
    fi
    
    # Send via SMS Gateway API (primary supported app)
    send_sms_gateway_api "$TO" "$MESSAGE" "$SIM_SLOT"
}

main "$@"
```

### scripts/send_sms_capcom6.sh

```shell
#!/usr/bin/env bash
#
# send_sms_capcom6.sh - Send SMS via capcom6/android-sms-gateway
#
# Usage:
#   ./send_sms_capcom6.sh --to "+1234567890" --message "Hello"
#   ./send_sms_capcom6.sh --config ~/.openclaw/sms-gateway.json --to "+1234567890" --message "Hello"
#
# Environment variables:
#   SMS_GATEWAY_URL   - Gateway base URL (e.g., http://192.168.1.100:8080)
#   SMS_GATEWAY_USER  - Basic auth username
#   SMS_GATEWAY_PASS  - Basic auth password
#   SMS_GATEWAY_TIMEOUT - Request timeout in seconds (default: 30)
#

set -euo pipefail

# Defaults
TIMEOUT="${SMS_GATEWAY_TIMEOUT:-30}"
CONFIG_FILE=""
GATEWAY_URL=""
GATEWAY_USER=""
GATEWAY_PASS=""
TO=""
MESSAGE=""
SIM_SLOT=""
SERVER_MODE="local"  # local | cloud

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

usage() {
    cat <<EOF
Send SMS via capcom6/android-sms-gateway

Usage:
  $0 --to <number> --message <text> [options]
  $0 --config <file> --to <number> --message <text>

Options:
  --to <number>        Recipient phone number (include country code, e.g., +1234567890)
  --message <text>     Message content
  --config <file>      Path to config file (JSON)
  --url <url>          Gateway URL (overrides config/env)
  --user <username>    Basic auth username (overrides config/env)
  --pass <password>    Basic auth password (overrides config/env)
  --sim <slot>         SIM slot number (1 or 2, for dual SIM phones)
  --mode <local|cloud> Server mode: local (device) or cloud (api.sms-gate.app)
  --timeout <seconds>  Request timeout (default: 30)
  --dry-run            Show request without sending
  --verbose            Show detailed output
  --help               Show this help

Environment variables:
  SMS_GATEWAY_URL      Gateway base URL
  SMS_GATEWAY_USER     Basic auth username
  SMS_GATEWAY_PASS     Basic auth password
  SMS_GATEWAY_TIMEOUT  Request timeout in seconds

Examples:
  # Local server mode
  $0 --to "+1234567890" --message "Hello from OpenClaw"
  
  # Cloud server mode
  $0 --mode cloud --to "+1234567890" --message "Hello"
  
  # With config file
  $0 --config ~/.openclaw/sms-gateway.json --to "+1234567890" --message "Alert"

EOF
    exit 1
}

log_info() {
    echo -e "${GREEN}[INFO]${NC} $*"
}

log_warn() {
    echo -e "${YELLOW}[WARN]${NC} $*"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $*" >&2
}

log_verbose() {
    if [[ "${VERBOSE:-0}" == "1" ]]; then
        echo -e "${YELLOW}[DEBUG]${NC} $*"
    fi
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --to)
            TO="$2"
            shift 2
            ;;
        --message)
            MESSAGE="$2"
            shift 2
            ;;
        --config)
            CONFIG_FILE="$2"
            shift 2
            ;;
        --url)
            GATEWAY_URL="$2"
            shift 2
            ;;
        --user)
            GATEWAY_USER="$2"
            shift 2
            ;;
        --pass)
            GATEWAY_PASS="$2"
            shift 2
            ;;
        --sim)
            SIM_SLOT="$2"
            shift 2
            ;;
        --mode)
            SERVER_MODE="$2"
            shift 2
            ;;
        --timeout)
            TIMEOUT="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=1
            shift
            ;;
        --verbose)
            VERBOSE=1
            shift
            ;;
        --help)
            usage
            ;;
        *)
            log_error "Unknown option: $1"
            usage
            ;;
    esac
done

# Validate required arguments
if [[ -z "$TO" ]]; then
    log_error "Missing required argument: --to"
    usage
fi

if [[ -z "$MESSAGE" ]]; then
    log_error "Missing required argument: --message"
    usage
fi

# Load configuration
load_config() {
    # Priority: CLI args > config file > environment variables
    
    if [[ -n "$CONFIG_FILE" && -f "$CONFIG_FILE" ]]; then
        log_verbose "Loading config from: $CONFIG_FILE"
        
        if command -v jq &> /dev/null; then
            if [[ -z "$GATEWAY_URL" ]]; then
                GATEWAY_URL=$(jq -r '.gateway_url // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_USER" ]]; then
                GATEWAY_USER=$(jq -r '.gateway_user // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$GATEWAY_PASS" ]]; then
                GATEWAY_PASS=$(jq -r '.gateway_pass // empty' "$CONFIG_FILE")
            fi
            if [[ -z "$SERVER_MODE" || "$SERVER_MODE" == "local" ]]; then
                SERVER_MODE=$(jq -r '.server_mode // "local"' "$CONFIG_FILE")
            fi
            if [[ -z "$TIMEOUT" ]]; then
                TIMEOUT=$(jq -r '.timeout_seconds // 30' "$CONFIG_FILE")
            fi
        else
            log_warn "jq not found, cannot parse config file. Using env/CLI args only."
        fi
    fi
    
    # Fall back to environment variables
    if [[ -z "$GATEWAY_URL" ]]; then
        GATEWAY_URL="${SMS_GATEWAY_URL:-}"
    fi
    if [[ -z "$GATEWAY_USER" ]]; then
        GATEWAY_USER="${SMS_GATEWAY_USER:-}"
    fi
    if [[ -z "$GATEWAY_PASS" ]]; then
        GATEWAY_PASS="${SMS_GATEWAY_PASS:-}"
    fi
    
    # Set default URL based on mode
    if [[ "$SERVER_MODE" == "cloud" ]]; then
        GATEWAY_URL="https://api.sms-gate.app/3rdparty/v1"
        log_verbose "Using cloud server mode"
    fi
    
    # Validate we have required config
    if [[ -z "$GATEWAY_URL" ]]; then
        log_error "Gateway URL not configured. Set SMS_GATEWAY_URL env var, use --url, or provide --config"
        exit 1
    fi
    
    if [[ -z "$GATEWAY_USER" ]]; then
        log_error "Username not configured. Set SMS_GATEWAY_USER env var, use --user, or provide --config"
        exit 1
    fi
    
    if [[ -z "$GATEWAY_PASS" ]]; then
        log_error "Password not configured. Set SMS_GATEWAY_PASS env var, use --pass, or provide --config"
        exit 1
    fi
}

# Send SMS via capcom6/android-sms-gateway API
send_sms() {
    local to="$1"
    local message="$2"
    local sim_slot="$3"
    
    # capcom6 uses /message endpoint (no /api/v1 prefix)
    local url="${GATEWAY_URL}/message"
    
    # Build JSON payload for capcom6 API
    # Format: {"textMessage": {"text": "..."}, "phoneNumbers": ["+1234567890"]}
    local payload="{\"textMessage\":{\"text\":\"${message}\"},\"phoneNumbers\":[\"${to}\"]"
    if [[ -n "$sim_slot" ]]; then
        payload="${payload},\"simSlot\":${sim_slot}"
    fi
    payload="${payload}}"
    
    log_verbose "POST $url"
    log_verbose "Payload: $payload"
    
    if [[ "${DRY_RUN:-0}" == "1" ]]; then
        echo "[DRY RUN] Would send:"
        echo "  URL: $url"
        echo "  To: $to"
        echo "  Message: $message"
        echo "  Payload: $payload"
        echo "  Auth: ${GATEWAY_USER}:****"
        return 0
    fi
    
    # Send request with Basic Auth
    local response
    local http_code
    
    response=$(curl -s -w "\n%{http_code}" \
        -X POST "$url" \
        -u "${GATEWAY_USER}:${GATEWAY_PASS}" \
        -H "Content-Type: application/json" \
        -d "$payload" \
        --max-time "$TIMEOUT" \
        2>/dev/null) || {
        log_error "Failed to connect to gateway at $GATEWAY_URL"
        exit 1
    }
    
    # Extract HTTP code (last line) and body (everything else)
    http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    log_verbose "HTTP $http_code"
    log_verbose "Response: $body"
    
    # Check response
    if [[ "$http_code" == "200" || "$http_code" == "201" || "$http_code" == "202" ]]; then
        # Parse response for message ID
        local message_id=""
        local status=""
        if command -v jq &> /dev/null; then
            message_id=$(echo "$body" | jq -r '.id // .messageId // .message_id // "unknown"' 2>/dev/null || echo "unknown")
            status=$(echo "$body" | jq -r '.status // "sent"' 2>/dev/null || echo "sent")
        fi
        log_info "SMS sent successfully (ID: $message_id, Status: $status)"
        echo "$message_id"
    else
        log_error "Gateway returned HTTP $http_code"
        if command -v jq &> /dev/null; then
            local error_msg=$(echo "$body" | jq -r '.error // .message // .errorMessage // "Unknown error"' 2>/dev/null || echo "$body")
            log_error "Error: $error_msg"
        else
            log_error "Response: $body"
        fi
        exit 1
    fi
}

# Main
main() {
    log_verbose "Starting SMS send (capcom6/android-sms-gateway)"
    log_verbose "To: $TO"
    log_verbose "Message length: ${#MESSAGE} chars"
    log_verbose "Server mode: $SERVER_MODE"
    
    # Load configuration
    load_config
    
    log_verbose "Gateway URL: $GATEWAY_URL"
    log_verbose "Timeout: ${TIMEOUT}s"
    
    # Check message length
    if [[ ${#MESSAGE} -gt 160 ]]; then
        log_warn "Message is ${#MESSAGE} chars - will be split into multiple SMS"
    fi
    
    # Send via capcom6 API
    send_sms "$TO" "$MESSAGE" "$SIM_SLOT"
}

main "$@"
```

