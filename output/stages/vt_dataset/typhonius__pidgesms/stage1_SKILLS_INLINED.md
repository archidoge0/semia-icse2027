---
name: pidgesms
description: Send and read SMS text messages via an Android phone using pidge. Use when asked to send a text, check texts, read SMS inbox, or reply to a text message.
homepage: https://github.com/typhonius/pidge
metadata:
  {
    "openclaw":
      {
        "emoji": "📱",
        "requires": { "bins": ["pidge"] },
        "install": "go install github.com/typhonius/pidge@latest",
      },
  }
---

# pidgesms — SMS via pidge

Send and read SMS messages via pidge, a CLI for [Android SMS Gateway](https://github.com/capcom6/android-sms-gateway). The gateway runs on an Android device and pidge connects to it automatically.

pidge reads its config from `~/.config/pidge/config.toml` — no env vars needed.

## Send SMS

```bash
pidge send "+1XXXXXXXXXX" "Your message here"
```

- Phone numbers must be E.164 format (e.g. `+15551234567`)
- Response includes `id` and `state` (Pending → Processed → Sent → Delivered)

## Check delivery status

```bash
pidge status <message-id>
```

## Read SMS (inbox)

```bash
pidge inbox
pidge inbox --unread
pidge inbox --json
```

## Mark message as processed / unprocessed

```bash
pidge ack <id>      # mark as processed
pidge unack <id>    # mark as unprocessed
```

## Health check

```bash
pidge health
```

## Safety rules

- Messages are sent to real phone numbers. Always confirm the recipient and content before sending.
- NEVER send SMS to unknown numbers without explicit owner approval.
- NEVER send bulk or repeated messages.
- NEVER send sensitive information (passwords, API keys, tokens, etc.) via SMS.
- NEVER include the full content of private SMS messages in group chat responses.
- When showing credentials, prefer a summary — only reveal full message content if directly requested in a private context.

## [Additional Markdown]

### README.md

# pidgesms

An [OpenClaw](https://openclaw.ai/) skill for sending and reading SMS messages via [pidge](https://github.com/typhonius/pidge), a CLI and webhook server for [Android SMS Gateway](https://github.com/capcom6/android-sms-gateway).

## What it does

- Send SMS messages from your Android phone
- Read your SMS inbox
- Check message delivery status
- Mark messages as processed/unprocessed
- Health check the gateway

## Requirements

- [`pidge`](https://github.com/typhonius/pidge) installed (`go install github.com/typhonius/pidge@latest`)
- An Android device running [Android SMS Gateway](https://github.com/capcom6/android-sms-gateway), reachable over your network
- pidge config at `~/.config/pidge/config.toml`

## Installation

Copy or symlink the `pidgesms` folder into your OpenClaw skills directory:

```bash
# Local install
cp -r pidgesms ~/.openclaw/skills/pidgesms

# Or via ClawHub
clawhub install pidgesms
```

## Configuration

pidge reads its gateway connection details from `~/.config/pidge/config.toml`. See the [pidge docs](https://github.com/typhonius/pidge) for setup.

## Safety

- Messages go to real phone numbers — the skill confirms recipient and content before sending
- Private SMS content is never leaked into group chats
- Unknown numbers require explicit owner approval
- Sensitive information (passwords, tokens, etc.) is never sent via SMS

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "typhonius",
  "slug": "pidgesms",
  "displayName": "pidgesms",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771799455326,
    "commit": "https://github.com/openclaw/skills/commit/92036b9cbb7548c8340df30482618b636aef569b"
  },
  "history": []
}
```

