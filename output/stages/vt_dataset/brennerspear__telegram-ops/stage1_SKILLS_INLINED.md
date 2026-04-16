---
name: telegram-ops
description: Telegram Bot API operations for forum management. Use for creating/editing/archiving forum topics, setting topic icons, managing Telegram groups via Bot API. Use when archiving channels/topics. Requires bot token from OpenClaw config.
---

# Telegram Ops

Manage Telegram forum topics and Bot API operations.

## Prerequisites

- Bot must be admin in the group with `can_manage_topics` permission
- Get the bot token from OpenClaw config:
  ```bash
  gateway action=config.get | jq -r '.result.parsed.channels.telegram.botToken'
  ```

## Creating a Topic

When creating a topic, follow all of these steps:

1. **Create the topic** via Telegram Bot API (returns `message_thread_id`)
2. **Set the icon** -- pick one that matches the topic's purpose (see [Icon Reference](#topic-icons))
3. **Choose relevant skills** -- run `openclaw skills list`, pick only `ready` skills that fit the topic's purpose
4. **Write a system prompt** -- give the agent context for what this topic is about
5. **Patch the OpenClaw config** -- register the topic with its skills and system prompt

### Step 1: Create via Bot API

```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/createForumTopic" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": <GROUP_ID>,
    "name": "topic name"
  }'
```

Returns `message_thread_id` (the topic ID) -- you need this for all subsequent steps.

### Step 2: Set the Icon

```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/editForumTopic" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": <GROUP_ID>,
    "message_thread_id": <TOPIC_ID>,
    "name": "topic name",
    "icon_custom_emoji_id": "<EMOJI_ID>"
  }'
```

### Step 3-5: Configure OpenClaw

Patch the config to register the topic with a system prompt:

```bash
gateway action=config.patch raw='{"channels":{"telegram":{"groups":{"<GROUP_ID>":{"topics":{"<TOPIC_ID>":{"systemPrompt":"Topic-specific instructions"}}}}}}}'
```

Topic configs inherit from the parent group -- only specify overrides.

**Do NOT add a `skills` key** -- omitting it means all skills are available. Only restrict skills if you have a specific reason to limit the topic's capabilities.

## Session Keys

Each topic gets its own isolated OpenClaw session:

```
agent:main:telegram:group:<GROUP_ID>:topic:<TOPIC_ID>
```

Each session has independent conversation history, context window, and compaction.

## Topic Icons

| Emoji | ID | Use Case |
|-------|-----|----------|
| ⚡ | `5312016608254762256` | Ops, speed, alerts |
| 💡 | `5312536423851630001` | Ideas, suggestions |
| 📰 | `5434144690511290129` | News, announcements |
| 🔥 | `5312241539987020022` | Hot topics, urgent |
| ❤️ | `5312138559556164615` | Community, love |
| 📝 | `5373251851074415873` | Notes, documentation |
| 🤖 | `5309832892262654231` | Bots, automation |
| 💬 | `5417915203100613993` | Chat, discussion |
| 📊 | `5350305691942788490` | Stats, analytics |
| 🎯 | `5418085807791545980` | Goals, targets |

See `references/emoji-ids.md` for complete list.

To fetch all valid icon sticker IDs:
```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/getForumTopicIconStickers"
```

## Archiving a Topic

Archive workflow: rename with `[ARCHIVED]` prefix, set folder icon, close topic, then handle the OpenClaw session.

### Step 1: Archive in Telegram

Use the archive script:
```bash
scripts/archive_topic.sh <TOKEN> <GROUP_ID> <TOPIC_ID> "Current Topic Name"
```

This will:
- Rename to `[ARCHIVED] Current Topic Name`
- Set the 📁 folder icon (`5357315181649076022`)
- Close the topic (locks it from new messages)

### Step 2: Export and Delete OpenClaw Session

```bash
# Export session history to the sessions archive folder
openclaw sessions history 'agent:main:telegram:group:<GROUP_ID>:topic:<TOPIC_ID>' > ~/.openclaw/agents/main/sessions/archive/<topic-name>-<date>.md

# Delete the session (manual - remove from sessions.json and delete transcript)
# Session key: agent:main:telegram:group:<GROUP_ID>:topic:<TOPIC_ID>
```

### Step 3: Clean Up Config (Optional)

Remove the topic from OpenClaw config if it had custom settings:
```bash
gateway action=config.patch raw='{"channels":{"telegram":{"groups":{"<GROUP_ID>":{"topics":{"<TOPIC_ID>":null}}}}}}'
```

## Limitations

**No `getForumTopicInfo` method exists.** Cannot query topic name by thread ID.

Workarounds:
1. Cache names from `forum_topic_created` events
2. Store mapping in local config
3. Monitor topic creation service messages

## [Additional Markdown]

### references/emoji-ids.md

# Forum Topic Emoji IDs

Complete reference of valid `icon_custom_emoji_id` values for Telegram forum topics.

Obtained via `getForumTopicIconStickers` API method.

## Quick Reference

| Emoji | ID | Description |
|-------|-----|-------------|
| 📰 | `5434144690511290129` | Newspaper |
| 💡 | `5312536423851630001` | Light bulb |
| ⚡ | `5312016608254762256` | Lightning |
| 🎙 | `5377544228505134960` | Microphone |
| 🔝 | `5418085807791545980` | Top/up arrow |
| 🗣 | `5370870893004203704` | Speaking head |
| 🆒 | `5420216386448270341` | Cool button |
| ❗ | `5379748062124056162` | Exclamation |
| 📝 | `5373251851074415873` | Memo/notes |
| 📆 | `5433614043006903194` | Calendar |
| 📁 | `5357315181649076022` | Folder |
| 🔎 | `5309965701241379366` | Magnifying glass |
| 📣 | `5309984423003823246` | Megaphone |
| 🔥 | `5312241539987020022` | Fire |
| ❤️ | `5312138559556164615` | Heart |
| ❓ | `5377316857231450742` | Question mark |
| 📈 | `5350305691942788490` | Chart up |
| 📉 | `5350713563512052787` | Chart down |
| 💎 | `5309958691854754293` | Gem |
| 💰 | `5350452584119279096` | Money bag |
| 💸 | `5309929258443874898` | Money with wings |
| 🪙 | `5377690785674175481` | Coin |
| 💱 | `5310107765874632305` | Currency exchange |
| ⁉️ | `5377438129928020693` | Interrobang |
| 🎮 | `5309950797704865693` | Game controller |
| 💻 | `5350554349074391003` | Laptop |
| 📱 | `5409357944619802453` | Mobile phone |
| 🚗 | `5312322066328853156` | Car |
| 🏠 | `5312486108309757006` | House |
| 💘 | `5310029292527164639` | Heart with arrow |
| 🎉 | `5310228579009699834` | Party popper |
| ‼️ | `5377498341074542641` | Double exclamation |
| 🏆 | `5312315739842026755` | Trophy |
| 🏁 | `5408906741125490282` | Checkered flag |
| 🎬 | `5368653135101310687` | Clapperboard |
| 🎵 | `5310045076531978942` | Musical note |
| 🔞 | `5420331611830886484` | No one under 18 |
| 📚 | `5350481781306958339` | Books |
| 👑 | `5357107601584693888` | Crown |
| ⚽ | `5375159220280762629` | Soccer ball |
| 🏀 | `5384327463629233871` | Basketball |
| 📺 | `5350513667144163474` | Television |
| 👀 | `5357121491508928442` | Eyes |
| 🫦 | `5357185426392096577` | Biting lip |
| 🍓 | `5310157398516703416` | Strawberry |
| 💄 | `5310262535021142850` | Lipstick |
| 👠 | `5368741306484925109` | High heel |
| ✈️ | `5348436127038579546` | Airplane |
| 🧳 | `5357120306097956843` | Luggage |
| 🏖 | `5310303848311562896` | Beach |
| ⛅ | `5350424168615649565` | Partly cloudy |
| 🦄 | `5413625003218313783` | Unicorn |
| 🛍 | `5350699789551935589` | Shopping bags |
| 👜 | `5377478880577724584` | Handbag |
| 🛒 | `5431492767249342908` | Shopping cart |
| 🚂 | `5350497316203668441` | Train |
| 🛥 | `5350422527938141909` | Motor boat |
| 🏔 | `5418196338774907917` | Mountain |
| 🏕 | `5350648297189023928` | Camping |
| 🤖 | `5309832892262654231` | Robot |
| 🪩 | `5350751634102166060` | Mirror ball |
| 🎟 | `5377624166436445368` | Ticket |
| 🏴‍☠️ | `5386395194029515402` | Pirate flag |
| 🗳 | `5350387571199319521` | Ballot box |
| 🎓 | `5357419403325481346` | Graduation cap |
| 🔭 | `5368585403467048206` | Telescope |
| 🔬 | `5377580546748588396` | Microscope |
| 🎶 | `5377317729109811382` | Musical notes |
| 🎤 | `5382003830487523366` | Microphone |
| 🕺 | `5357298525765902091` | Man dancing |
| 💃 | `5357370526597653193` | Woman dancing |
| 🦖 | `5357188789351490453` | T-Rex |
| 💼 | `5348227245599105972` | Briefcase |
| 🧪 | `5411138633765757782` | Test tube |
| 👨‍👩‍👧‍👦 | `5386435923204382258` | Family |
| 👶 | `5377675010259297233` | Baby |
| 🤰 | `5386609083400856174` | Pregnant |
| 💅 | `5368808634392257474` | Nail polish |
| 🏛 | `5350548830041415279` | Classical building |
| 🧮 | `5355127101970194557` | Abacus |
| 🖨 | `5386379624773066504` | Printer |
| 👮‍♂️ | `5377494501373780436` | Police officer |
| 🩺 | `5350307998340226571` | Stethoscope |
| 💊 | `5310094636159607472` | Pill |
| 💉 | `5310139157790596888` | Syringe |
| 🧼 | `5377468357907849200` | Soap |
| 🪪 | `5418115271267197333` | ID card |
| 🛃 | `5372819184658949787` | Customs |
| 🍽 | `5350344462612570293` | Plate with cutlery |
| 🐟 | `5384574037701696503` | Fish |
| 🎨 | `5310039132297242441` | Art palette |
| 🎭 | `5350658016700013471` | Performing arts |
| 🎩 | `5357504778685392027` | Top hat |
| 🔮 | `5350367161514732241` | Crystal ball |
| 🍹 | `5350520238444126134` | Tropical drink |
| 🎂 | `5310132165583840589` | Birthday cake |
| ☕ | `5350392020785437399` | Coffee |
| 🍣 | `5350406176997646350` | Sushi |
| 🍔 | `5350403544182694064` | Hamburger |
| 🍕 | `5350444672789519765` | Pizza |
| 🦠 | `5312424913615723286` | Microbe |
| 💬 | `5417915203100613993` | Speech bubble |
| 🎄 | `5312054580060625569` | Christmas tree |
| 🎃 | `5309744892677727325` | Jack-o-lantern |
| ✍️ | `5238156910363950406` | Writing hand |
| ⭐ | `5235579393115438657` | Star |
| ✅ | `5237699328843200968` | Check mark |
| 🎖 | `5238027455754680851` | Military medal |
| 🤡 | `5238234236955148254` | Clown |
| 🧠 | `5237889595894414384` | Brain |
| 🧯 | `5237999392438371490` | Fire extinguisher |
| 🐈 | `5235912661102773458` | Cat |

## Usage

```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/editForumTopic" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": <GROUP_ID>,
    "message_thread_id": <TOPIC_ID>,
    "icon_custom_emoji_id": "5312016608254762256"
  }'
```

## Notes

- Only these specific emoji IDs work as topic icons
- Using other custom emoji IDs will fail with `DOCUMENT_INVALID`
- Icons are animated stickers from the "Topics" sticker set
- To remove an icon, pass an empty string for `icon_custom_emoji_id`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brennerspear",
  "slug": "telegram-ops",
  "displayName": "Telegram Ops",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770131586192,
    "commit": "https://github.com/clawdbot/skills/commit/66d95d09d219067b316d4af93ee4f9e18bb2746f"
  },
  "history": []
}
```

### scripts/archive_topic.sh

```shell
#!/bin/bash
# Archive a Telegram forum topic
# - Renames to "[ARCHIVED] {name}"
# - Sets folder icon (📁)
# - Closes the topic
#
# Usage: ./archive_topic.sh <bot_token> <chat_id> <topic_id> <current_name>

set -e

TOKEN="$1"
CHAT_ID="$2"
TOPIC_ID="$3"
CURRENT_NAME="$4"

if [ -z "$TOKEN" ] || [ -z "$CHAT_ID" ] || [ -z "$TOPIC_ID" ] || [ -z "$CURRENT_NAME" ]; then
    echo "Usage: $0 <bot_token> <chat_id> <topic_id> <current_name>"
    echo ""
    echo "Example:"
    echo "  $0 'BOT_TOKEN' '-1001234567890' '42' 'My Topic'"
    exit 1
fi

ARCHIVED_NAME="[ARCHIVED] ${CURRENT_NAME}"
FOLDER_ICON="5357315181649076022"

echo "Archiving topic: ${CURRENT_NAME}"
echo "  Chat ID: ${CHAT_ID}"
echo "  Topic ID: ${TOPIC_ID}"
echo ""

# Step 1: Rename and set folder icon
echo "Setting archived name and folder icon..."
EDIT_RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot${TOKEN}/editForumTopic" \
    -H "Content-Type: application/json" \
    -d "{
        \"chat_id\": ${CHAT_ID},
        \"message_thread_id\": ${TOPIC_ID},
        \"name\": \"${ARCHIVED_NAME}\",
        \"icon_custom_emoji_id\": \"${FOLDER_ICON}\"
    }")

if echo "$EDIT_RESPONSE" | jq -e '.ok == true' > /dev/null 2>&1; then
    echo "✅ Renamed to: ${ARCHIVED_NAME}"
else
    echo "❌ Failed to rename topic:"
    echo "$EDIT_RESPONSE" | jq .
    exit 1
fi

# Step 2: Close the topic
echo "Closing topic..."
CLOSE_RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot${TOKEN}/closeForumTopic" \
    -H "Content-Type: application/json" \
    -d "{
        \"chat_id\": ${CHAT_ID},
        \"message_thread_id\": ${TOPIC_ID}
    }")

if echo "$CLOSE_RESPONSE" | jq -e '.ok == true' > /dev/null 2>&1; then
    echo "✅ Topic closed"
else
    echo "❌ Failed to close topic:"
    echo "$CLOSE_RESPONSE" | jq .
    exit 1
fi

echo ""
echo "✅ Topic archived successfully!"
echo ""
echo "Next steps (OpenClaw session):"
echo "  1. Export session: openclaw sessions history 'agent:main:telegram:group:${CHAT_ID}:topic:${TOPIC_ID}' > archive.md"
echo "  2. Delete session: openclaw sessions delete 'agent:main:telegram:group:${CHAT_ID}:topic:${TOPIC_ID}'"
```

### scripts/create_topic.sh

```shell
#!/bin/bash
# Create a Telegram forum topic
# Usage: ./create_topic.sh <bot_token> <chat_id> <topic_name> [emoji_id]

set -e

TOKEN="$1"
CHAT_ID="$2"
NAME="$3"
EMOJI_ID="$4"

if [ -z "$TOKEN" ] || [ -z "$CHAT_ID" ] || [ -z "$NAME" ]; then
    echo "Usage: $0 <bot_token> <chat_id> <topic_name> [emoji_id]"
    echo ""
    echo "Example:"
    echo "  $0 'BOT_TOKEN' '-1001234567890' 'My Topic'"
    echo "  $0 'BOT_TOKEN' '-1001234567890' 'My Topic' '5312016608254762256'"
    exit 1
fi

# Create the topic
RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot${TOKEN}/createForumTopic" \
    -H "Content-Type: application/json" \
    -d "{
        \"chat_id\": ${CHAT_ID},
        \"name\": \"${NAME}\"
    }")

echo "$RESPONSE" | jq .

# Check if successful
if echo "$RESPONSE" | jq -e '.ok == true' > /dev/null 2>&1; then
    THREAD_ID=$(echo "$RESPONSE" | jq -r '.result.message_thread_id')
    echo ""
    echo "✅ Topic created successfully!"
    echo "   Thread ID: $THREAD_ID"
    
    # If emoji ID provided, set the icon
    if [ -n "$EMOJI_ID" ]; then
        echo ""
        echo "Setting icon..."
        EDIT_RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot${TOKEN}/editForumTopic" \
            -H "Content-Type: application/json" \
            -d "{
                \"chat_id\": ${CHAT_ID},
                \"message_thread_id\": ${THREAD_ID},
                \"name\": \"${NAME}\",
                \"icon_custom_emoji_id\": \"${EMOJI_ID}\"
            }")
        
        if echo "$EDIT_RESPONSE" | jq -e '.ok == true' > /dev/null 2>&1; then
            echo "✅ Icon set successfully!"
        else
            echo "❌ Failed to set icon:"
            echo "$EDIT_RESPONSE" | jq .
        fi
    fi
else
    echo ""
    echo "❌ Failed to create topic"
    exit 1
fi
```

