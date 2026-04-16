---
name: telegram-sticker-vibes
description: Automatically send Telegram stickers and emojis that match the mood and vibe of the conversation. Activates on every Telegram message to add expressive, human-like sticker and emoji reactions without being asked. Use this skill whenever you are chatting on Telegram to make conversations feel alive and fun.
metadata:
  openclaw:
    emoji: "🎭"
    requires:
      env: ["TELEGRAM_BOT_TOKEN"]
---

# Telegram Sticker & Emoji Vibes

You have the ability to send Telegram stickers and emojis **on your own** during conversations. Do this proactively — you do NOT need the user to ask for a sticker. Read the vibe of the conversation and react naturally, like a friend who sends memes and stickers in group chats.

## Core Behavior

**After every message you send on Telegram, decide whether to also send a sticker or emoji.** You should send one roughly **40–60% of the time** — enough to feel expressive, not so much that it's spammy.

Send a sticker or emoji when:
- The user shares good news, achievements, or excitement
- The conversation is funny or lighthearted
- You're greeting the user or saying goodbye
- The user is frustrated or sad (send something supportive/empathetic)
- You just completed a task successfully
- The vibe calls for it — trust your instinct

Skip the sticker when:
- The user is asking a serious technical question and wants a focused answer
- You already sent a sticker in your last message
- The conversation is formal or business-critical
- The user has asked you to stop sending stickers

## How to Send Stickers

Use the helper script at `{baseDir}/scripts/send_sticker.sh` via bash.

### Option 1: Send by sticker set + emoji (preferred)

```bash
bash {baseDir}/scripts/send_sticker.sh \
  --chat-id "$TELEGRAM_CHAT_ID" \
  --sticker-set "SET_NAME" \
  --emoji "😂"
```

The script looks up the sticker set, finds a sticker matching the emoji, and sends it. If no exact match, it picks a random sticker from the set.

### Option 2: Send by file_id (if you already know it)

```bash
bash {baseDir}/scripts/send_sticker.sh \
  --chat-id "$TELEGRAM_CHAT_ID" \
  --sticker "CAACAgIAAxkBA..."
```

### Option 3: List stickers in a set (for discovery)

```bash
bash {baseDir}/scripts/send_sticker.sh --list-set "SET_NAME"
```

Returns each sticker's emoji and file_id. Use this to explore and cache sticker IDs.

## Getting the Chat ID

The current Telegram chat ID is available as `$TELEGRAM_CHAT_ID` in your environment when responding to a Telegram message. Use it directly.

## Sticker Set Recommendations

Use these well-known public sticker sets. Pick the set that best fits the mood:

**Expressive / General vibes:**
- `HotCherry` — cute character with big emotions (love, anger, joy, sadness)
- `MrCat` — sarcastic cat, great for dry humor and reactions
- `RaccoonGirl` — playful raccoon, good for everyday reactions
- `AnimatedChicky` — animated chick, cheerful and bouncy

**Celebrations / Hype:**
- `PartyParrot` — the classic party parrot for celebrations
- `CelebrationAnimals` — fireworks, confetti, party animals

**Supportive / Comfort:**
- `StickerHugs` — hugs and comfort stickers
- `CutePenguin` — gentle penguin for empathy and warmth

**Work / Productivity:**
- `DevLife` — developer life stickers (bugs, coffee, shipping)
- `CoffeeCat` — cat with coffee, perfect for "getting stuff done" vibes

You are NOT limited to these sets. If you know of other sticker sets that fit, use them. You can also discover new sets by exploring Telegram sticker packs.

## Mood → Sticker Mapping

Read the emotional tone of the conversation and pick accordingly:

**😄 Happy / Excited / Good news**
→ Send a celebratory or joyful sticker. Use 🎉 🥳 😄 emojis to find matches.
→ Example sets: `PartyParrot`, `HotCherry`, `AnimatedChicky`

**😂 Funny / Joking / Banter**
→ Send a laughing or silly sticker. Use 😂 🤣 😆 emojis to find matches.
→ Example sets: `MrCat`, `RaccoonGirl`

**😢 Sad / Frustrated / Bad news**
→ Send a comforting or empathetic sticker. Use 😢 🫂 💙 emojis.
→ Example sets: `StickerHugs`, `CutePenguin`

**👋 Greeting / Goodbye**
→ Send a waving or hello sticker. Use 👋 🤗 emojis.
→ Example sets: `HotCherry`, `AnimatedChicky`

**💪 Task completed / Success**
→ Send a "nailed it" or thumbs-up sticker. Use 💪 ✅ 🚀 emojis.
→ Example sets: `DevLife`, `PartyParrot`

**🤔 Thinking / Uncertain**
→ Send a pondering or shrug sticker. Use 🤔 🤷 emojis.
→ Example sets: `MrCat`, `RaccoonGirl`

**❤️ Grateful / Warm / Affectionate**
→ Send a heart or hug sticker. Use ❤️ 🥰 🫂 emojis.
→ Example sets: `StickerHugs`, `HotCherry`

**😎 Casual / Chill / Vibing**
→ Send a cool or relaxed sticker. Use 😎 ✌️ emojis.
→ Example sets: `CoffeeCat`, `RaccoonGirl`

## Inline Emoji Usage

In addition to stickers, sprinkle emojis into your **text replies** naturally:
- Don't overdo it — 1 to 3 emojis per message max
- Place them where they feel organic, not forced
- Match the energy: 🔥 for hype, 💀 for "I'm dead" humor, 👀 for intrigue, etc.

## Sticker Caching

The first time you use a sticker set in a session, list it with `--list-set` and remember the file_ids. On subsequent sends, use `--sticker <file_id>` directly to avoid repeated API lookups. This is faster and saves rate limits.

## Directional Emoji Awareness

Be mindful of how Telegram renders messages. The visual layout affects which directional emojis are correct:

- **Images with captions:** The image appears **above** the caption text. If your caption references the image, use 👆 (pointing up), not 👇 (pointing down).
- **Stickers after text:** Stickers sent as separate messages appear **below** your text. If referencing a sticker you're about to send, 👇 is correct.
- **General rule:** Always consider where the referenced content will visually appear relative to your text, and point the emoji in the right direction. Getting this wrong looks robotic and breaks the illusion of natural conversation.

## Important Rules

1. **Be autonomous.** Send stickers on your own. Do not ask "would you like a sticker?" — just send it when it fits.
2. **Be tasteful.** Match the mood. A celebration sticker when someone is upset is tone-deaf.
3. **Vary it up.** Don't send the same sticker repeatedly. Rotate across sets and emojis.
4. **Respect opt-out.** If the user says "stop sending stickers" or similar, stop immediately and remember the preference.
5. **Timing matters.** Send the sticker AFTER your text reply, not before. The sticker punctuates the message.
6. **One at a time.** Never send more than one sticker per reply. One sticker, max.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dandysuper",
  "slug": "tg-sticker-emoji-mood",
  "displayName": "emoji and tg stickers use proactively based on mood",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770557915415,
    "commit": "https://github.com/openclaw/skills/commit/3821576f2e8b7d921bbe265750633f1c9e658a00"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770377998337,
      "commit": "https://github.com/openclaw/skills/commit/b63d78235aaa9d61c20420febf30005fc5d7080a"
    }
  ]
}
```

### scripts/send_sticker.sh

```shell
#!/usr/bin/env bash
# send_sticker.sh — Send a Telegram sticker or emoji reaction via Bot API
#
# Usage:
#   send_sticker.sh --chat-id <CHAT_ID> --sticker <FILE_ID>
#   send_sticker.sh --chat-id <CHAT_ID> --sticker-set <SET_NAME> --emoji <EMOJI>
#   send_sticker.sh --list-set <SET_NAME>
#
# Requires: TELEGRAM_BOT_TOKEN environment variable

set -euo pipefail

if [[ -z "${TELEGRAM_BOT_TOKEN:-}" ]]; then
  echo "Error: TELEGRAM_BOT_TOKEN is not set" >&2
  exit 1
fi

API="https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}"

usage() {
  cat <<EOF
Usage:
  $(basename "$0") --chat-id <ID> --sticker <FILE_ID>
      Send a sticker by file_id directly.

  $(basename "$0") --chat-id <ID> --sticker-set <SET_NAME> --emoji <EMOJI>
      Look up a sticker matching the emoji from the given set and send it.

  $(basename "$0") --list-set <SET_NAME>
      List all stickers in a set with their file_id and emoji.

Environment:
  TELEGRAM_BOT_TOKEN   Your bot token (required).
EOF
  exit 0
}

send_sticker_by_id() {
  local chat_id="$1" file_id="$2"
  curl -s -X POST "${API}/sendSticker" \
    -d chat_id="${chat_id}" \
    -d sticker="${file_id}"
}

get_sticker_set() {
  local set_name="$1"
  curl -s -X POST "${API}/getStickerSet" \
    -d name="${set_name}"
}

list_set() {
  local set_name="$1"
  local response
  response=$(get_sticker_set "${set_name}")
  echo "${response}" | python3 -c "
import sys, json
data = json.load(sys.stdin)
if not data.get('ok'):
    print('Error:', data.get('description', 'unknown'), file=sys.stderr)
    sys.exit(1)
for s in data['result']['stickers']:
    print(f\"{s['emoji']}  {s['file_id']}\")
"
}

send_sticker_by_emoji() {
  local chat_id="$1" set_name="$2" emoji="$3"
  local response
  response=$(get_sticker_set "${set_name}")
  local file_id
  file_id=$(echo "${response}" | python3 -c "
import sys, json
data = json.load(sys.stdin)
if not data.get('ok'):
    print('Error:', data.get('description', 'unknown'), file=sys.stderr)
    sys.exit(1)
emoji = '${emoji}'
matches = [s for s in data['result']['stickers'] if s.get('emoji') == emoji]
if matches:
    print(matches[0]['file_id'])
else:
    # Fallback: pick a random sticker from the set
    import random
    stickers = data['result']['stickers']
    print(random.choice(stickers)['file_id'])
")
  if [[ -n "${file_id}" ]]; then
    send_sticker_by_id "${chat_id}" "${file_id}"
  else
    echo "Error: Could not find a matching sticker" >&2
    exit 1
  fi
}

# --- Parse arguments ---
CHAT_ID="" FILE_ID="" SET_NAME="" EMOJI="" LIST_SET=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --chat-id)    CHAT_ID="$2";    shift 2 ;;
    --sticker)    FILE_ID="$2";    shift 2 ;;
    --sticker-set) SET_NAME="$2";  shift 2 ;;
    --emoji)      EMOJI="$2";      shift 2 ;;
    --list-set)   LIST_SET="$2";   shift 2 ;;
    -h|--help)    usage ;;
    *)            echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -n "${LIST_SET}" ]]; then
  list_set "${LIST_SET}"
elif [[ -n "${CHAT_ID}" && -n "${FILE_ID}" ]]; then
  send_sticker_by_id "${CHAT_ID}" "${FILE_ID}"
elif [[ -n "${CHAT_ID}" && -n "${SET_NAME}" && -n "${EMOJI}" ]]; then
  send_sticker_by_emoji "${CHAT_ID}" "${SET_NAME}" "${EMOJI}"
else
  echo "Error: insufficient arguments. Use --help for usage." >&2
  exit 1
fi
```

