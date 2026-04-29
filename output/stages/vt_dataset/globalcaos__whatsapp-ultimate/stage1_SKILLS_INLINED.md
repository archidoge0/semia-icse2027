---
name: whatsapp-ultimate
version: 3.5.0
description: "WhatsApp skill with a 3-rule security gate. Your agent speaks only when spoken to — in the right chat, by the right person."
metadata:
  openclaw:
    emoji: "📱"
    requires:
      channels: ["whatsapp"]
---

# WhatsApp Ultimate

**Everything you can do in WhatsApp, your AI agent can do too.**

This skill documents all WhatsApp capabilities available through OpenClaw's native channel integration. No external Docker services, no CLI wrappers — just direct WhatsApp Web protocol via Baileys.

---

## Prerequisites

- OpenClaw with WhatsApp channel configured
- WhatsApp account linked via QR code (`openclaw whatsapp login`)

---

## Capabilities Overview

| Category | Features |
|----------|----------|
| **Messaging** | Text, media, polls, stickers, voice notes, GIFs |
| **Interactions** | Reactions, replies/quotes, edit, unsend |
| **Groups** | Create, rename, icon, description, participants, admin, invite links |

**Total: 22 distinct actions**

---

## Messaging

### Send Text
```
message action=send channel=whatsapp to="+34612345678" message="Hello!"
```

### Send Media (Image/Video/Document)
```
message action=send channel=whatsapp to="+34612345678" message="Check this out" filePath=/path/to/image.jpg
```
Supported: JPG, PNG, GIF, MP4, PDF, DOC, etc.

### Send Poll
```
message action=poll channel=whatsapp to="+34612345678" pollQuestion="What time?" pollOption=["3pm", "4pm", "5pm"]
```

### Send Sticker
```
message action=sticker channel=whatsapp to="+34612345678" filePath=/path/to/sticker.webp
```
Must be WebP format, ideally 512x512.

### Send Voice Note
```
message action=send channel=whatsapp to="+34612345678" filePath=/path/to/audio.ogg asVoice=true
```
**Critical:** Use OGG/Opus format for WhatsApp voice notes. MP3 may not play correctly.

### Send GIF
```
message action=send channel=whatsapp to="+34612345678" filePath=/path/to/animation.mp4 gifPlayback=true
```
Convert GIF to MP4 first (WhatsApp requires this):
```bash
ffmpeg -i input.gif -movflags faststart -pix_fmt yuv420p -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" output.mp4 -y
```

---

## Interactions

### Add Reaction
```
message action=react channel=whatsapp chatJid="34612345678@s.whatsapp.net" messageId="ABC123" emoji="🚀"
```

### Remove Reaction
```
message action=react channel=whatsapp chatJid="34612345678@s.whatsapp.net" messageId="ABC123" remove=true
```

### Reply/Quote Message
```
message action=reply channel=whatsapp to="34612345678@s.whatsapp.net" replyTo="QUOTED_MSG_ID" message="Replying to this!"
```

### Edit Message (Own Messages Only)
```
message action=edit channel=whatsapp chatJid="34612345678@s.whatsapp.net" messageId="ABC123" message="Updated text"
```

### Unsend/Delete Message
```
message action=unsend channel=whatsapp chatJid="34612345678@s.whatsapp.net" messageId="ABC123"
```

---

## Group Management

### Create Group
```
message action=group-create channel=whatsapp name="Project Team" participants=["+34612345678", "+34687654321"]
```

### Rename Group
```
message action=renameGroup channel=whatsapp groupId="123456789@g.us" name="New Name"
```

### Set Group Icon
```
message action=setGroupIcon channel=whatsapp groupId="123456789@g.us" filePath=/path/to/icon.jpg
```

### Set Group Description
```
message action=setGroupDescription channel=whatsapp groupJid="123456789@g.us" description="Team chat for Q1 project"
```

### Add Participant
```
message action=addParticipant channel=whatsapp groupId="123456789@g.us" participant="+34612345678"
```

### Remove Participant
```
message action=removeParticipant channel=whatsapp groupId="123456789@g.us" participant="+34612345678"
```

### Promote to Admin
```
message action=promoteParticipant channel=whatsapp groupJid="123456789@g.us" participants=["+34612345678"]
```

### Demote from Admin
```
message action=demoteParticipant channel=whatsapp groupJid="123456789@g.us" participants=["+34612345678"]
```

### Leave Group
```
message action=leaveGroup channel=whatsapp groupId="123456789@g.us"
```

### Get Invite Link
```
message action=getInviteCode channel=whatsapp groupJid="123456789@g.us"
```
Returns: `https://chat.whatsapp.com/XXXXX`

### Revoke Invite Link
```
message action=revokeInviteCode channel=whatsapp groupJid="123456789@g.us"
```

### Get Group Info
```
message action=getGroupInfo channel=whatsapp groupJid="123456789@g.us"
```
Returns: name, description, participants, admins, creation date.

---

## JID Formats

WhatsApp uses JIDs (Jabber IDs) internally:

| Type | Format | Example |
|------|--------|---------|
| Individual | `<number>@s.whatsapp.net` | `34612345678@s.whatsapp.net` |
| Group | `<id>@g.us` | `123456789012345678@g.us` |

When using `to=` with phone numbers, OpenClaw auto-converts to JID format.

---

## Tips

### Voice Notes
Always use OGG/Opus format:
```bash
ffmpeg -i input.wav -c:a libopus -b:a 64k output.ogg
```

### Stickers
Convert images to WebP stickers:
```bash
ffmpeg -i input.png -vf "scale=512:512:force_original_aspect_ratio=decrease,pad=512:512:(ow-iw)/2:(oh-ih)/2:color=0x00000000" output.webp
```

### Acknowledgment Messages (ackMessage)
Send an instant text message when an inbound message is received — fires at gateway level before model inference:
```json
{
  "channels": {
    "whatsapp": {
      "ackMessage": {
        "text": "⚡",
        "direct": true,
        "group": "never"
      }
    }
  }
}
```
| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `text` | string | `""` | Message to send (empty = disabled) |
| `direct` | boolean | `true` | Send in direct chats |
| `group` | `"always"` / `"mentions"` / `"never"` | `"never"` | Group behavior |

This is different from `ackReaction` (which sends an emoji reaction). `ackMessage` sends a standalone message bubble — visible in WhatsApp Web even when reaction flips aren't.

### Rate Limits
WhatsApp has anti-spam measures. Avoid:
- Bulk messaging to many contacts
- Rapid-fire messages
- Messages to contacts who haven't messaged you first

### Message IDs
To react/edit/unsend, you need the message ID. Incoming messages include this in the event payload. For your own sent messages, the send response includes the ID.

---

## Comparison with Other Skills

| Feature | whatsapp-ultimate | wacli | whatsapp-automation | gif-whatsapp |
|---------|-------------------|-------|---------------------|--------------|
| Native integration | ✅ | ❌ (CLI) | ❌ (Docker) | N/A |
| Send text | ✅ | ✅ | ❌ | ❌ |
| Send media | ✅ | ✅ | ❌ | ❌ |
| Polls | ✅ | ❌ | ❌ | ❌ |
| Stickers | ✅ | ❌ | ❌ | ❌ |
| Voice notes | ✅ | ❌ | ❌ | ❌ |
| GIFs | ✅ | ❌ | ❌ | ✅ |
| Reactions | ✅ | ❌ | ❌ | ❌ |
| Reply/Quote | ✅ | ❌ | ❌ | ❌ |
| Edit | ✅ | ❌ | ❌ | ❌ |
| Unsend | ✅ | ❌ | ❌ | ❌ |
| Group create | ✅ | ❌ | ❌ | ❌ |
| Group management | ✅ (full) | ❌ | ❌ | ❌ |
| Receive messages | ✅ | ✅ | ✅ | ❌ |
| Two-way chat | ✅ | ❌ | ❌ | ❌ |
| External deps | None | Go binary | Docker + WAHA | ffmpeg |

---

### 3.5.0

- **Added:** `ackMessage` — gateway-level instant message acknowledgment. Sends a configurable text message (e.g. ⚡) the moment an inbound message arrives, before any model inference. Fires at the same speed as `ackReaction` (emoji flip). Useful as a visual cue to distinguish your messages from bot replies in WhatsApp Web where reaction flips aren't visible.

### 3.4.0

- **Fixed:** Chat search now resolves LID/JID aliases — searching by chat name finds messages across both `@lid` and `@s.whatsapp.net` JID formats
- **Added:** `resolveChatJids()` cross-references chats, contacts, and messages tables to discover all JID aliases for a given chat filter
- **Improved:** Search falls back to original LIKE behaviour if no JIDs resolve, so no regressions

### 3.0.0

```
Your Agent
    ↓
OpenClaw message tool
    ↓
WhatsApp Channel Plugin
    ↓
Baileys (WhatsApp Web Protocol)
    ↓
WhatsApp Servers
```

No external services. No Docker. No CLI tools. Direct protocol integration.

---

## License

MIT — Part of OpenClaw

---

## Links

- OpenClaw: https://github.com/openclaw/openclaw
- Baileys: https://github.com/WhiskeySockets/Baileys
- ClawHub: https://clawhub.com

## [Additional Markdown]

### description.md

**WhatsApp Ultimate**

🔹 **Model Identification:** Every message shows the active model and auth mode — `🤖(claude-opus-4-6|sub)` or `🤖(gpt-4o|api)`. Know instantly if you're on a fallback or burning API credits.

🔹 **Complete Message History:** Captures ALL messages including self-chat inbound that standard Baileys misses. Full bidirectional logging for your command channel.

🔹 **Template Variables:** Customize your prefix with `{model}`, `{authMode}`, `{provider}`, `{think}`, and more. Full control over what shows in every message.

🔹 **Security Gating:** 3-rule allowlist — authorized users, authorized chats, trigger prefix.

🔹 **Full History Sync:** Backfill all messages on reconnect with `syncFullHistory: true`.

🔹 **Searchable Archive:** SQLite-backed full-text search across all chats, senders, and date ranges.

🚀 **Install:** `clawhub install whatsapp-ultimate` then run the patch scripts to enhance your OpenClaw instance.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "globalcaos",
  "slug": "whatsapp-ultimate",
  "displayName": "Whatsapp Ultimate",
  "latest": {
    "version": "3.5.1",
    "publishedAt": 1772114046706,
    "commit": "https://github.com/openclaw/skills/commit/b75485d418c7892a749ec97d702ed0f5faa7ea48"
  },
  "history": [
    {
      "version": "3.4.0",
      "publishedAt": 1771803367245,
      "commit": "https://github.com/openclaw/skills/commit/3f6f172344625b9ebca483b50cc8618cd3fd07b9"
    },
    {
      "version": "3.3.0",
      "publishedAt": 1771632399951,
      "commit": "https://github.com/openclaw/skills/commit/b8d28205b02fde10f48c317a809906566ae26c3c"
    },
    {
      "version": "2.0.3",
      "publishedAt": 1771411808427,
      "commit": "https://github.com/openclaw/skills/commit/f29ce38e51877840b097b9e0378b88a09d3d2b2f"
    },
    {
      "version": "1.9.0",
      "publishedAt": 1771271186357,
      "commit": "https://github.com/openclaw/skills/commit/0d77aaf87cc9d9e7f381ef902b07e3414133e58c"
    },
    {
      "version": "1.8.1",
      "publishedAt": 1771108767827,
      "commit": "https://github.com/openclaw/skills/commit/4eecb0c0b1296bb3f96dea094142641bdd697381"
    },
    {
      "version": "1.5.2",
      "publishedAt": 1771020752373,
      "commit": "https://github.com/openclaw/skills/commit/075e54e3d5a8bae0ca0fae401129e1add18e80fb"
    },
    {
      "version": "1.3.0",
      "publishedAt": 1770909307687,
      "commit": "https://github.com/openclaw/skills/commit/74f16a1d22f4eb46ab2b101be057a48e3c0ad39b"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1770790827877,
      "commit": "https://github.com/openclaw/skills/commit/1439580d6b4a485446fdef156a9e652cc853f93a"
    },
    {
      "version": "1.1.2",
      "publishedAt": 1770593695919,
      "commit": "https://github.com/openclaw/skills/commit/91701006dd778d55b83cfec1a48d16eba671b991"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770527438632,
      "commit": "https://github.com/openclaw/skills/commit/e30028eb84a58d3390d02003b5e5d2f9332e6a45"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770411775646,
      "commit": "https://github.com/openclaw/skills/commit/eea378c636a93fea899286268c833c48d37ef261"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770408150416,
      "commit": "https://github.com/openclaw/skills/commit/18b4fbf6dc12bed0e0bb19cebe5907951a0c7365"
    }
  ]
}
```

### scripts/apply-history-fix.sh

```shell
#!/usr/bin/env bash
# whatsapp-ultimate: Apply self-chat history capture fix to OpenClaw
# This patches monitor.ts to store all inbound messages in the WhatsApp history DB.
# Safe to run multiple times — skips if already applied.

set -euo pipefail

# Find OpenClaw source directory
OPENCLAW_SRC=""
for dir in "$HOME/src/clawdbot-moltbot-openclaw" "$HOME/src/openclaw" "$HOME/.openclaw/src"; do
  if [[ -f "$dir/src/web/inbound/monitor.ts" ]]; then
    OPENCLAW_SRC="$dir"
    break
  fi
done

if [[ -z "$OPENCLAW_SRC" ]]; then
  echo "❌ Could not find OpenClaw source directory."
  echo "   Looked in: ~/src/clawdbot-moltbot-openclaw, ~/src/openclaw, ~/.openclaw/src"
  echo "   Set OPENCLAW_SRC env var to your OpenClaw repo path and re-run."
  exit 1
fi

MONITOR="$OPENCLAW_SRC/src/web/inbound/monitor.ts"

echo "📁 OpenClaw source: $OPENCLAW_SRC"
echo "📄 Target: $MONITOR"

# Check if already patched
if grep -q "insertHistoryMessage" "$MONITOR" 2>/dev/null; then
  echo "✅ Already patched — history capture is present in monitor.ts"
  exit 0
fi

echo "🔧 Applying self-chat history capture patch..."

# Step 1: Add import
# Find the last import line and add our import after it
IMPORT_LINE='import { insertMessage as insertHistoryMessage, getContactName, getChatName, type MessageRecord } from "../../whatsapp-history/db.js";'

# Add import after the sent-ids import
if grep -q 'from "./sent-ids.js"' "$MONITOR"; then
  sed -i '/from "\.\/sent-ids\.js"/a '"$IMPORT_LINE" "$MONITOR"
  echo "  ✓ Added import"
else
  echo "  ⚠ Could not find sent-ids import anchor. Adding at top of imports."
  sed -i "1i\\$IMPORT_LINE" "$MONITOR"
fi

# Step 2: Add the capture block after the self-chat read receipt block
PATCH_BLOCK='      // Fork (whatsapp-ultimate): ensure every inbound message processed by the monitor
      // is stored in the WhatsApp history DB. Baileys misses self-chat inbound messages.
      try {
        const chatJid = remoteJid.includes("@") ? remoteJid : `${remoteJid}@s.whatsapp.net`;
        const histRecord: MessageRecord = {
          id: id || `monitor-${Date.now()}`,
          chat_jid: chatJid,
          chat_name: getChatName(chatJid) || groupSubject || undefined,
          sender_jid: senderE164 ? `${senderE164.replace("+", "")}@s.whatsapp.net` : undefined,
          sender_name: getContactName(senderE164 ? `${senderE164.replace("+", "")}@s.whatsapp.net` : "") || undefined,
          sender_pushname: msg.pushName || undefined,
          from_me: Boolean(msg.key?.fromMe),
          timestamp: messageTimestampMs ? Math.floor(messageTimestampMs / 1000) : Math.floor(Date.now() / 1000),
          message_type: msg.message?.conversation || msg.message?.extendedTextMessage ? "text" : "other",
          text_content: earlyBody || undefined,
          source: "live",
        };
        insertHistoryMessage(histRecord);
      } catch (_histErr) {
        // Ignore duplicates — live-capture may have already stored it
      }'

# Find the anchor: "Offline message recovery" comment
if grep -q "Offline message recovery" "$MONITOR"; then
  # Create a temp file with the patch inserted before the anchor
  python3 -c "
import sys
with open('$MONITOR', 'r') as f:
    content = f.read()

anchor = '      // Offline message recovery'
patch = '''$PATCH_BLOCK

'''
if anchor in content:
    content = content.replace(anchor, patch + anchor)
    with open('$MONITOR', 'w') as f:
        f.write(content)
    print('  ✓ Inserted history capture block')
else:
    print('  ❌ Could not find anchor point')
    sys.exit(1)
"
else
  echo "  ❌ Could not find 'Offline message recovery' anchor in monitor.ts"
  echo "  The file structure may have changed. Manual patching required."
  exit 1
fi

# Verify
if grep -q "insertHistoryMessage" "$MONITOR"; then
  echo "✅ Patch applied successfully!"
  echo ""
  echo "Next steps:"
  echo "  1. Rebuild: cd $OPENCLAW_SRC && npm run build"
  echo "  2. Restart gateway: openclaw gateway restart"
  echo "  3. Set syncFullHistory: true in openclaw.json → channels.whatsapp"
  echo "  4. Re-link WhatsApp to trigger full history sync"
else
  echo "❌ Patch verification failed. Check $MONITOR manually."
  exit 1
fi
```

### scripts/apply-model-prefix.sh

```shell
#!/usr/bin/env bash
# whatsapp-ultimate: Apply model + auth mode prefix to WhatsApp messages.
# Adds {authMode} and {authProfile} template variables to responsePrefix.
# Safe to run multiple times — skips if already applied.

set -euo pipefail

OPENCLAW_SRC=""
for dir in "$HOME/src/clawdbot-moltbot-openclaw" "$HOME/src/openclaw" "$HOME/.openclaw/src"; do
  if [[ -f "$dir/src/auto-reply/reply/response-prefix-template.ts" ]]; then
    OPENCLAW_SRC="$dir"
    break
  fi
done

if [[ -z "$OPENCLAW_SRC" ]]; then
  echo "❌ Could not find OpenClaw source directory."
  exit 1
fi

echo "📁 OpenClaw source: $OPENCLAW_SRC"

# File 1: response-prefix-template.ts — add authMode/authProfile to context type + switch
TPL="$OPENCLAW_SRC/src/auto-reply/reply/response-prefix-template.ts"
if grep -q "authMode" "$TPL" 2>/dev/null; then
  echo "✅ response-prefix-template.ts already patched"
else
  echo "🔧 Patching response-prefix-template.ts..."

  # Add fields to ResponsePrefixContext type
  sed -i '/identityName?: string;/a\  /** Auth profile used (e.g., "anthropic:oauth", "anthropic:api") */\n  authProfile?: string;\n  /** Short auth mode label (e.g., "sub" for subscription\/oauth, "api" for API key) */\n  authMode?: string;' "$TPL"

  # Add cases to the switch statement
  sed -i '/case "identityname":/a\        return context.identityName ?? match;\n      case "auth":\n      case "authmode":\n        return context.authMode ?? match;\n      case "authprofile":\n        return context.authProfile ?? match;' "$TPL"

  # Remove duplicate return for identityname (sed adds before the existing return)
  # This is handled by the existing code structure
  echo "  ✓ Added authMode/authProfile to template context"
fi

# File 2: types.ts — add authProfile to ModelSelectedContext
TYPES="$OPENCLAW_SRC/src/auto-reply/types.ts"
if grep -q "authProfile" "$TYPES" 2>/dev/null; then
  echo "✅ types.ts already patched"
else
  echo "🔧 Patching types.ts..."
  sed -i '/thinkLevel: string | undefined;/a\  /** Auth profile used (e.g., "anthropic:oauth", "anthropic:api") */\n  authProfile?: string;' "$TYPES"
  echo "  ✓ Added authProfile to ModelSelectedContext"
fi

# File 3: reply-prefix.ts — map auth profile to short label
PREFIX="$OPENCLAW_SRC/src/channels/reply-prefix.ts"
if grep -q "authMode" "$PREFIX" 2>/dev/null; then
  echo "✅ reply-prefix.ts already patched"
else
  echo "🔧 Patching reply-prefix.ts..."
  sed -i '/prefixContext.thinkingLevel = ctx.thinkLevel/a\    prefixContext.authProfile = ctx.authProfile;\n    if (ctx.authProfile) {\n      if (ctx.authProfile.includes("oauth") || ctx.authProfile.includes("token")) {\n        prefixContext.authMode = "sub";\n      } else if (ctx.authProfile.includes("api")) {\n        prefixContext.authMode = "api";\n      } else {\n        prefixContext.authMode = ctx.authProfile.split(":").pop() ?? "unknown";\n      }\n    }' "$PREFIX"
  echo "  ✓ Added auth mode mapping"
fi

# File 4: agent-runner-execution.ts — resolve auth profile at model selection
EXEC="$OPENCLAW_SRC/src/auto-reply/reply/agent-runner-execution.ts"
if grep -q "resolvedAuthProfile" "$EXEC" 2>/dev/null; then
  echo "✅ agent-runner-execution.ts already patched"
else
  echo "🔧 Patching agent-runner-execution.ts..."

  # Add imports
  sed -i '/import { runWithModelFallback } from "..\/..\/agents\/model-fallback.js";/a\import { ensureAuthProfileStore, resolveAuthProfileOrder } from "../../agents/model-auth.js";\nimport { isProfileInCooldown } from "../../agents/auth-profiles.js";' "$EXEC"

  # Add auth resolution before onModelSelected call
  python3 -c "
import re
with open('$EXEC', 'r') as f:
    content = f.read()

old = '''          params.opts?.onModelSelected?.({
            provider,
            model,
            thinkLevel: params.followupRun.run.thinkLevel,
          });'''

new = '''          // Resolve active auth profile for prefix interpolation ({auth}, {authMode}).
          let resolvedAuthProfile: string | undefined;
          try {
            const prefixAuthStore = ensureAuthProfileStore(params.followupRun.run.agentDir, { allowKeychainPrompt: false });
            const prefixProfileIds = resolveAuthProfileOrder({
              cfg: params.followupRun.run.config,
              store: prefixAuthStore,
              provider,
            });
            resolvedAuthProfile = prefixProfileIds.find((id) => !isProfileInCooldown(prefixAuthStore, id)) ?? prefixProfileIds[0];
          } catch { /* auth resolution is best-effort */ }
          params.opts?.onModelSelected?.({
            provider,
            model,
            thinkLevel: params.followupRun.run.thinkLevel,
            authProfile: resolvedAuthProfile,
          });'''

if old in content:
    content = content.replace(old, new, 1)
    with open('$EXEC', 'w') as f:
        f.write(content)
    print('  ✓ Added auth profile resolution')
else:
    print('  ⚠ Could not find onModelSelected anchor — may need manual patching')
"
fi

echo ""
echo "✅ All patches applied!"
echo ""
echo "Next steps:"
echo "  1. Rebuild: cd $OPENCLAW_SRC && npm run build"
echo "  2. Restart gateway: openclaw gateway restart"
echo "  3. Set responsePrefix in openclaw.json → channels.whatsapp:"
echo '     "responsePrefix": "🤖({model}|{authMode})"'
```

### scripts/wa-create-group.ts

```typescript
/**
 * Create a WhatsApp group using Baileys directly
 * Usage: npx tsx scripts/wa-create-group.ts "Group Name" "+phone1" "+phone2" ...
 */

import {
  makeWASocket,
  useMultiFileAuthState,
  makeCacheableSignalKeyStore,
  fetchLatestBaileysVersion,
} from "@whiskeysockets/baileys";
import pino from "pino";
import path from "node:path";
import os from "node:os";

const AUTH_DIR = path.join(os.homedir(), ".openclaw/credentials/whatsapp/default");

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length < 2) {
    console.error("Usage: npx tsx scripts/wa-create-group.ts \"Group Name\" \"+phone1\" \"+phone2\" ...");
    process.exit(1);
  }
  
  const [name, ...rawParticipants] = args;
  
  // Convert phone numbers to WhatsApp JIDs
  const participants = rawParticipants.map(p => {
    const cleaned = p.replace(/[^0-9]/g, "");
    return `${cleaned}@s.whatsapp.net`;
  });
  
  console.log(`🔌 Connecting to WhatsApp...`);
  
  const logger = pino({ level: "silent" });
  const { state } = await useMultiFileAuthState(AUTH_DIR);
  const { version } = await fetchLatestBaileysVersion();
  
  const sock = makeWASocket({
    auth: {
      creds: state.creds,
      keys: makeCacheableSignalKeyStore(state.keys, logger),
    },
    version,
    logger,
    printQRInTerminal: false,
    browser: ["OpenClaw Group Creator", "Chrome", "1.0.0"],
    markOnlineOnConnect: false,
  });

  await new Promise<void>((resolve, reject) => {
    sock.ev.on("connection.update", (update) => {
      if (update.connection === "open") resolve();
      if (update.connection === "close") reject(new Error("Connection closed"));
    });
    setTimeout(() => reject(new Error("Connection timeout")), 30000);
  });

  console.log(`✅ Connected!`);
  console.log(`📱 Creating group "${name}" with ${participants.length} participants...`);
  
  try {
    const result = await sock.groupCreate(name, participants);
    console.log(`\n✅ Group created!`);
    console.log(`   ID: ${result.id}`);
    console.log(`   Name: ${result.subject}`);
    console.log(`   Created: ${new Date(result.creation * 1000).toISOString()}`);
  } catch (err) {
    console.error(`\n❌ Failed to create group:`, (err as Error).message);
    throw err;
  } finally {
    sock.ws?.close();
    process.exit(0);
  }
}

main().catch(err => {
  console.error("Fatal:", err);
  process.exit(1);
});
```

### scripts/wa-fetch-contacts.ts

```typescript
/**
 * Fetch all WhatsApp contacts from groups using Baileys
 * Resolves LIDs to real phone numbers
 * Run with: npx tsx scripts/wa-fetch-contacts.ts
 */

import {
  makeWASocket,
  useMultiFileAuthState,
  makeCacheableSignalKeyStore,
  fetchLatestBaileysVersion,
} from "@whiskeysockets/baileys";
import pino from "pino";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";

const AUTH_DIR = process.env.WA_AUTH_DIR || path.join(os.homedir(), ".openclaw/credentials/whatsapp/default");
const OUTPUT_PATH = path.join(os.homedir(), ".openclaw/workspace/bank/whatsapp-contacts-full.json");

// Load all LID reverse mappings
function loadLidMappings(): Map<string, string> {
  const mappings = new Map<string, string>();
  const files = fs.readdirSync(AUTH_DIR);
  
  for (const file of files) {
    if (file.startsWith("lid-mapping-") && file.endsWith("_reverse.json")) {
      try {
        const lid = file.replace("lid-mapping-", "").replace("_reverse.json", "");
        const content = fs.readFileSync(path.join(AUTH_DIR, file), "utf-8");
        const phone = JSON.parse(content);
        if (typeof phone === "string") {
          mappings.set(lid, phone);
        }
      } catch {
        // Skip invalid files
      }
    }
  }
  
  console.log(`📋 Loaded ${mappings.size} LID mappings`);
  return mappings;
}

async function main() {
  console.log("🔌 Connecting to WhatsApp...");
  
  const lidMappings = loadLidMappings();
  
  const logger = pino({ level: "silent" });
  const { state, saveCreds } = await useMultiFileAuthState(AUTH_DIR);
  const { version } = await fetchLatestBaileysVersion();
  
  const sock = makeWASocket({
    auth: {
      creds: state.creds,
      keys: makeCacheableSignalKeyStore(state.keys, logger),
    },
    version,
    logger,
    printQRInTerminal: false,
    browser: ["OpenClaw Contact Sync", "Chrome", "1.0.0"],
    markOnlineOnConnect: false,
  });

  // Wait for connection
  await new Promise<void>((resolve, reject) => {
    sock.ev.on("connection.update", (update) => {
      if (update.connection === "open") {
        resolve();
      }
      if (update.connection === "close") {
        reject(new Error("Connection closed"));
      }
    });
    setTimeout(() => reject(new Error("Connection timeout")), 30000);
  });

  console.log("✅ Connected! Fetching all groups...");

  try {
    const groups = await sock.groupFetchAllParticipating();
    
    const contacts: Record<string, { 
      phone: string; 
      lid?: string;
      groups: Array<{ id: string; name: string; isAdmin: boolean }>; 
      isAdmin: boolean 
    }> = {};
    const groupList: Array<{ id: string; subject: string; participantCount: number }> = [];
    let unresolvedLids = 0;
    
    console.log(`📊 Found ${Object.keys(groups).length} groups`);
    
    for (const [jid, meta] of Object.entries(groups)) {
      groupList.push({
        id: jid,
        subject: meta.subject,
        participantCount: meta.participants?.length || 0,
      });
      
      for (const participant of meta.participants || []) {
        let rawId = participant.id?.split("@")[0];
        if (!rawId || rawId.includes(":")) continue;
        
        // Check if this is a LID that needs resolution
        let phone: string;
        let lid: string | undefined;
        
        if (lidMappings.has(rawId)) {
          // This is a LID, resolve to phone
          phone = `+${lidMappings.get(rawId)}`;
          lid = rawId;
        } else if (rawId.length > 15) {
          // Likely an unresolved LID
          unresolvedLids++;
          phone = `LID:${rawId}`;
          lid = rawId;
        } else {
          // Real phone number
          phone = `+${rawId}`;
        }
        
        if (!contacts[phone]) {
          contacts[phone] = {
            phone,
            lid,
            groups: [],
            isAdmin: false,
          };
        }
        
        contacts[phone].groups.push({
          id: jid,
          name: meta.subject,
          isAdmin: participant.admin ? true : false,
        });
        
        if (participant.admin) {
          contacts[phone].isAdmin = true;
        }
      }
    }

    // Sort contacts by number of groups
    const sortedContacts = Object.values(contacts).sort(
      (a, b) => b.groups.length - a.groups.length
    );
    
    // Separate resolved and unresolved
    const resolved = sortedContacts.filter(c => !c.phone.startsWith("LID:"));
    const unresolved = sortedContacts.filter(c => c.phone.startsWith("LID:"));

    const output = {
      extracted: new Date().toISOString(),
      source: "whatsapp-groups",
      selfId: sock.user?.id,
      stats: {
        totalGroups: groupList.length,
        totalContacts: sortedContacts.length,
        resolvedContacts: resolved.length,
        unresolvedLids: unresolved.length,
      },
      groups: groupList.sort((a, b) => b.participantCount - a.participantCount),
      contacts: resolved,
      unresolvedContacts: unresolved.length > 0 ? unresolved : undefined,
    };

    fs.writeFileSync(OUTPUT_PATH, JSON.stringify(output, null, 2));
    
    console.log(`\n📱 Extracted ${resolved.length} contacts from ${groupList.length} groups`);
    if (unresolved.length > 0) {
      console.log(`⚠️  ${unresolved.length} contacts have unresolved LIDs`);
    }
    console.log(`💾 Saved to: ${OUTPUT_PATH}`);
    
    // Print top contacts with real phone numbers
    console.log("\n🔝 Top contacts by group membership:");
    for (const contact of resolved.slice(0, 15)) {
      const admin = contact.isAdmin ? " (admin)" : "";
      console.log(`  ${contact.phone}: ${contact.groups.length} groups${admin}`);
    }

  } catch (err: unknown) {
    const error = err as Error;
    console.error("❌ Error:", error.message);
    throw err;
  } finally {
    sock.ws?.close();
    process.exit(0);
  }
}

main().catch((err) => {
  console.error("Fatal error:", err);
  process.exit(1);
});
```

