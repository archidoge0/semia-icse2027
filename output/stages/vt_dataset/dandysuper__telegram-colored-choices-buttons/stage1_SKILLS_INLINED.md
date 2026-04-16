# Openclaw AI Bot — Colored Choice Buttons Skill

## Purpose
Every time the bot presents choices to the user, it MUST automatically color each button based on how critical, irreversible, or different the choices are. The bot never sends plain/unstyled choice buttons — color is always applied.

## Core Rule
**Whenever the bot sends 2+ choices to a user, classify each choice and assign a `style` automatically. This is not optional.**

---

## Telegram Bot API — Button Styles

Two fields on `InlineKeyboardButton` and `KeyboardButton`:

- **`style`** (String, Optional) — Button color:
  - *(omit)* — Default accent/blue. **The recommended / safe / primary action.**
  - `"destructive"` — Red. **Irreversible, dangerous, or high-stakes actions.**
  - `"secondary"` — Gray/muted. **Low-priority, dismiss, skip, or neutral actions.**

- **`icon_custom_emoji_id`** (String, Optional) — Custom emoji icon on the button.

---

## Automatic Classification Rules

When the bot builds a set of choice buttons, it MUST classify every choice into one of three tiers before sending:

### Tier 1 — Default (accent/blue): The recommended path
Apply when the choice is:
- The safest or most common action
- A positive confirmation ("Yes", "Continue", "Accept", "Start")
- The action the bot would recommend
- Moving forward in a flow

**Do:** omit the `style` field (or set to `null`).

### Tier 2 — Destructive (red): High-stakes or irreversible
Apply when the choice:
- Deletes, removes, or permanently changes something
- Cancels an in-progress operation that loses work
- Blocks, bans, or restricts a user
- Rejects, declines, or refuses something important
- Spends money, tokens, or credits
- Cannot be undone easily

**Do:** set `"style": "destructive"`.

### Tier 3 — Secondary (gray): Low-priority or escape hatch
Apply when the choice:
- Skips, dismisses, or postpones ("Maybe later", "Not now")
- Is a neutral fallback ("Back", "Cancel" when nothing is lost)
- Shows more info without committing ("Details", "Help")
- Is the least important option in the set

**Do:** set `"style": "secondary"`.

---

## How to Decide — Contrast Matters

When choices differ in criticality, the colors MUST reflect that contrast:

**High contrast** — choices have very different consequences:
```
 "Delete my account" → destructive (red)
 "Keep my account"   → default (blue)
```

**Medium contrast** — one main action, one escape:
```
 "Subscribe"   → default (blue)
 "Not now"     → secondary (gray)
```

**Low contrast** — choices are roughly equal:
```
 "Option A" → default (blue)
 "Option B" → default (blue)
 "Skip"     → secondary (gray)
```

**Multiple tiers in one set:**
```
 "Confirm purchase"  → default (blue)     — recommended
 "Change amount"     → secondary (gray)   — neutral/back
 "Cancel order"      → destructive (red)  — loses progress
```

---

## Classification Examples

Bot asks: "Approve this document?"
```json
[
  [{"text": "✅ Approve", "callback_data": "approve"},
   {"text": "❌ Reject", "callback_data": "reject", "style": "destructive"}],
  [{"text": "⏭ Review later", "callback_data": "skip", "style": "secondary"}]
]
```

Bot asks: "Pick a plan:"
```json
[
  [{"text": "Free Plan", "callback_data": "free"},
   {"text": "Pro Plan", "callback_data": "pro"}],
  [{"text": "Compare plans", "callback_data": "compare", "style": "secondary"}]
]
```
(Equal choices = both default; info link = secondary)

Bot asks: "Delete all messages in this chat?"
```json
[
  [{"text": "🗑 Delete all", "callback_data": "delete_all", "style": "destructive"}],
  [{"text": "Keep messages", "callback_data": "keep"}]
]
```
(Destructive action is red; safe action is the default blue)

Bot asks: "Transfer 500 tokens to @user?"
```json
[
  [{"text": "Send 500 tokens", "callback_data": "send", "style": "destructive"},
   {"text": "Cancel", "callback_data": "cancel", "style": "secondary"}]
]
```
(Spending = destructive since it costs something; cancel = secondary)

---

## Implementation — Python Auto-Classifier

The bot MUST use a classifier function to determine style. Here is the reference implementation:

```python
import re

# Keywords that signal each tier (case-insensitive, matched against button text + callback_data)
DESTRUCTIVE_SIGNALS = [
    r"\bdelete\b", r"\bremove\b", r"\bban\b", r"\bblock\b",
    r"\breject\b", r"\bdecline\b", r"\brevoke\b", r"\bterminate\b",
    r"\bcancel order\b", r"\bcancel subscription\b",
    r"\bunsubscribe\b", r"\bdestroy\b", r"\bpurge\b",
    r"\bspend\b", r"\btransfer\b", r"\bpay\b", r"\bsend.*tokens?\b",
    r"\breset\b", r"\bclear all\b", r"\bwipe\b",
    r"\bleave\b", r"\bquit\b", r"\bdisconnect\b",
]

SECONDARY_SIGNALS = [
    r"\bskip\b", r"\bnot now\b", r"\bmaybe later\b", r"\blater\b",
    r"\bback\b", r"\bdismiss\b", r"\bclose\b",
    r"\bdetails\b", r"\bmore info\b", r"\bhelp\b", r"\babout\b",
    r"\bno thanks\b", r"\bnevermind\b",
    r"\bcancel$",  # plain "cancel" (no lost work) = secondary, not destructive
]


def classify_button_style(text: str, callback_data: str = "", context_hint: str = "") -> str | None:
    """
    Automatically determine the button style based on its text and context.

    Returns:
        "destructive" — red button (irreversible / high-stakes)
        "secondary"   — gray button (low-priority / dismiss)
        None          — default blue button (primary / recommended)

    context_hint: optional extra context like "this action costs money"
    """
    combined = f"{text} {callback_data} {context_hint}".lower()

    # Check destructive first (higher priority)
    for pattern in DESTRUCTIVE_SIGNALS:
        if re.search(pattern, combined):
            return "destructive"

    # Then secondary
    for pattern in SECONDARY_SIGNALS:
        if re.search(pattern, combined):
            return "secondary"

    # Default = primary (blue)
    return None


def build_choice_buttons(choices: list[dict]) -> list[list[dict]]:
    """
    Takes a list of raw choices and returns Bot API inline_keyboard rows
    with styles automatically assigned.

    Each choice dict:
        text (str):          Button label (required)
        data (str):          callback_data (required unless url is set)
        url (str):           URL button (optional, mutually exclusive with data)
        style (str|None):    Override style — if set, skip auto-classification
        context (str):       Extra hint for classifier (e.g. "costs money")
        emoji_id (str):      Custom emoji ID (optional)
        row (int):           Force button into a specific row (optional)

    Returns list of rows suitable for inline_keyboard.
    """
    # Group by row
    row_map: dict[int, list[dict]] = {}
    auto_row = 0
    for i, choice in enumerate(choices):
        btn: dict = {"text": choice["text"]}

        # Action
        if "url" in choice:
            btn["url"] = choice["url"]
        else:
            btn["callback_data"] = choice.get("data", choice["text"].lower().replace(" ", "_"))

        # Style — use override if provided, else auto-classify
        if "style" in choice and choice["style"] is not None:
            btn["style"] = choice["style"]
        else:
            auto_style = classify_button_style(
                choice["text"],
                choice.get("data", ""),
                choice.get("context", ""),
            )
            if auto_style:
                btn["style"] = auto_style

        # Custom emoji
        if "emoji_id" in choice:
            btn["icon_custom_emoji_id"] = choice["emoji_id"]

        # Row assignment
        target_row = choice.get("row", auto_row)
        row_map.setdefault(target_row, []).append(btn)

        # Auto-advance row every 2 buttons
        if len(row_map.get(auto_row, [])) >= 2:
            auto_row += 1

    return [row_map[k] for k in sorted(row_map.keys())]
```

### Using the classifier in the bot:

```python
import requests

def send_choices(bot_token, chat_id, text, choices, parse_mode="HTML"):
    """Send a message with auto-colored choice buttons."""
    keyboard = build_choice_buttons(choices)
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": parse_mode,
        "reply_markup": {"inline_keyboard": keyboard},
    }
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    return resp.json()

# The bot just passes raw choices — colors are assigned automatically:
send_choices(TOKEN, chat_id, "Approve this document?", [
    {"text": "✅ Approve", "data": "approve"},
    {"text": "❌ Reject", "data": "reject"},          # auto → destructive (red)
    {"text": "⏭ Review later", "data": "later"},       # auto → secondary (gray)
])
```

---

## Usage with python-telegram-bot library

> If the library version does not yet expose `style`, pass it via `api_kwargs`.

```python
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def auto_button(text, callback_data, context=""):
    style = classify_button_style(text, callback_data, context)
    kwargs = {"style": style} if style else {}
    return InlineKeyboardButton(text, callback_data=callback_data, api_kwargs=kwargs)

keyboard = InlineKeyboardMarkup([
    [auto_button("Approve", "approve"),
     auto_button("Reject", "reject")],
    [auto_button("Skip", "skip")],
])
await update.message.reply_text("Pick an option:", reply_markup=keyboard)
```

---

## Reply Keyboard — Same Rules Apply

```json
{
  "chat_id": "<CHAT_ID>",
  "text": "Delete your data?",
  "reply_markup": {
    "keyboard": [
      [
        {"text": "Keep my data"},
        {"text": "Delete everything", "style": "destructive"}
      ]
    ],
    "resize_keyboard": true,
    "one_time_keyboard": true
  }
}
```

---

## Custom Emoji on Buttons

Can be combined with `style` on the same button:

```json
{"text": "Boost", "callback_data": "boost", "style": "destructive", "icon_custom_emoji_id": "5368324170671202286"}
```

---

## Shell Helper

Quick test with colored buttons:

```bash
./SKILL.sh <BOT_TOKEN> <CHAT_ID>
```

## References
- Telegram Bot API: https://core.telegram.org/bots/api
- Bot API Changelog: https://core.telegram.org/bots/api-changelog
- Telegram Blog Announcement: https://telegram.org/blog/crafting-android-design-and-more

## [Inlined Source Files]

### SKILL.sh

```shell
#!/usr/bin/env bash
# Openclaw AI Bot — Colored Buttons Test Script
# Sends a test message with colored inline keyboard buttons via Telegram Bot API.
#
# Usage:
#   ./SKILL.sh <BOT_TOKEN> <CHAT_ID>
#
# Or set environment variables:
#   export BOT_TOKEN="your-bot-token"
#   export CHAT_ID="your-chat-id"
#   ./SKILL.sh

set -euo pipefail

BOT_TOKEN="${1:-${BOT_TOKEN:-}}"
CHAT_ID="${2:-${CHAT_ID:-}}"

if [[ -z "$BOT_TOKEN" || -z "$CHAT_ID" ]]; then
  echo "Usage: $0 <BOT_TOKEN> <CHAT_ID>"
  echo "Or set BOT_TOKEN and CHAT_ID environment variables."
  exit 1
fi

API_URL="https://api.telegram.org/bot${BOT_TOKEN}/sendMessage"

echo "==> Sending auto-colored choice buttons to chat ${CHAT_ID}..."
echo ""
echo "Button classification:"
echo "  [Approve]       → default (blue)  — safe/recommended action"
echo "  [Reject]        → destructive (red) — irreversible decision"
echo "  [Delete All]    → destructive (red) — permanent data loss"
echo "  [Review Later]  → secondary (gray)  — dismiss/postpone"
echo "  [Skip]          → secondary (gray)  — low-priority escape"
echo ""

RESPONSE=$(curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": "'"${CHAT_ID}"'",
    "text": "🎨 <b>Openclaw Auto-Colored Buttons</b>\n\nColors are assigned by criticality:\n\n• Blue = recommended / safe\n• Red = irreversible / destructive\n• Gray = dismiss / low-priority",
    "parse_mode": "HTML",
    "reply_markup": {
      "inline_keyboard": [
        [
          {"text": "✅ Approve", "callback_data": "approve"},
          {"text": "❌ Reject", "callback_data": "reject", "style": "destructive"}
        ],
        [
          {"text": "🗑 Delete All", "callback_data": "delete_all", "style": "destructive"},
          {"text": "⏭ Review Later", "callback_data": "later", "style": "secondary"}
        ],
        [
          {"text": "Skip", "callback_data": "skip", "style": "secondary"}
        ]
      ]
    }
  }')

# Check response
OK=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('ok', False))" 2>/dev/null || echo "false")

if [[ "$OK" == "True" ]]; then
  MSG_ID=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin)['result']['message_id'])" 2>/dev/null)
  echo "✅ Message sent! (message_id: ${MSG_ID})"
  echo ""
  echo "All button colors were auto-assigned based on criticality."
else
  echo "❌ Failed to send message."
  echo "Response: $RESPONSE"
  exit 1
fi
```

### _meta.json

```json
{
  "owner": "dandysuper",
  "slug": "telegram-colored-choices-buttons",
  "displayName": "tg buttons",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771083974070,
    "commit": "https://github.com/openclaw/skills/commit/d26ff97f64c23e351b8bc32e9f0433716f2292c9"
  },
  "history": []
}
```

### scripts/setup_openclaw_bot.sh

```shell
#!/usr/bin/env bash
# Openclaw AI Bot — Project Setup Script
# Scaffolds a Python bot project with colored button helpers.
#
# Usage:
#   bash scripts/setup_openclaw_bot.sh [project_dir]
#
# Default project_dir: ./openclaw-bot

set -euo pipefail

PROJECT_DIR="${1:-openclaw-bot}"

echo "==> Setting up Openclaw bot project in ${PROJECT_DIR}/..."
mkdir -p "$PROJECT_DIR"

# --- .env template ---
cat > "$PROJECT_DIR/.env" << 'EOF'
# Openclaw Bot Configuration
BOT_TOKEN=your-bot-token-from-botfather
# Optional: default chat ID for testing
CHAT_ID=
EOF

# --- requirements.txt ---
cat > "$PROJECT_DIR/requirements.txt" << 'EOF'
requests>=2.28.0
python-dotenv>=1.0.0
EOF

# --- Main bot module ---
cat > "$PROJECT_DIR/bot.py" << 'PYEOF'
"""
Openclaw AI Bot — Colored Buttons Module

Sends Telegram messages with colored inline/reply keyboard buttons
using the Bot API 'style' and 'icon_custom_emoji_id' fields.

Styles:
  - (omit)        → Default accent/blue (primary action)
  - "destructive" → Red (dangerous/delete actions)
  - "secondary"   → Gray/muted (cancel, dismiss, neutral)

Usage:
    from bot import OpenclawBot

    bot = OpenclawBot("YOUR_BOT_TOKEN")
    bot.send_choice(
        chat_id="123456",
        text="Pick one:",
        choices=[
            {"text": "Yes", "data": "yes"},
            {"text": "No",  "data": "no", "style": "destructive"},
            {"text": "Skip","data": "skip", "style": "secondary"},
        ],
    )
"""

import os
import json
import requests
from typing import Optional


class OpenclawBot:
    """Telegram bot client with colored button support."""

    API_BASE = "https://api.telegram.org/bot{token}"

    def __init__(self, token: Optional[str] = None):
        self.token = token or os.environ.get("BOT_TOKEN", "")
        if not self.token:
            raise ValueError("BOT_TOKEN is required (pass to constructor or set env var)")
        self.api_url = self.API_BASE.format(token=self.token)

    def _post(self, method: str, payload: dict) -> dict:
        """Send a request to the Bot API."""
        resp = requests.post(f"{self.api_url}/{method}", json=payload)
        resp.raise_for_status()
        result = resp.json()
        if not result.get("ok"):
            raise RuntimeError(f"Bot API error: {result}")
        return result

    # ── Inline Keyboard (buttons attached to message) ──

    def send_inline_buttons(
        self,
        chat_id: str,
        text: str,
        buttons: list[list[dict]],
        parse_mode: Optional[str] = None,
    ) -> dict:
        """
        Send a message with an inline keyboard.

        buttons: list of rows, each row is a list of button dicts.
        Each button dict must have 'text' and one of:
          'callback_data', 'url', 'switch_inline_query', etc.
        Optional: 'style' ("destructive" | "secondary"), 'icon_custom_emoji_id'.
        """
        payload = {
            "chat_id": chat_id,
            "text": text,
            "reply_markup": {"inline_keyboard": buttons},
        }
        if parse_mode:
            payload["parse_mode"] = parse_mode
        return self._post("sendMessage", payload)

    def send_choice(
        self,
        chat_id: str,
        text: str,
        choices: list[dict],
        columns: int = 2,
        parse_mode: Optional[str] = None,
    ) -> dict:
        """
        Send a message with choice buttons, auto-arranged into rows.

        choices: list of dicts with keys:
          - text (str): button label
          - data (str): callback_data value
          - style (str, optional): "destructive" or "secondary"
          - emoji_id (str, optional): custom emoji ID
          - url (str, optional): URL instead of callback_data

        columns: max buttons per row (default 2)
        """
        rows = []
        current_row = []
        for choice in choices:
            btn = {"text": choice["text"]}
            if "url" in choice:
                btn["url"] = choice["url"]
            else:
                btn["callback_data"] = choice.get("data", choice["text"].lower())
            if "style" in choice:
                btn["style"] = choice["style"]
            if "emoji_id" in choice:
                btn["icon_custom_emoji_id"] = choice["emoji_id"]
            current_row.append(btn)
            if len(current_row) >= columns:
                rows.append(current_row)
                current_row = []
        if current_row:
            rows.append(current_row)
        return self.send_inline_buttons(chat_id, text, rows, parse_mode=parse_mode)

    # ── Reply Keyboard (buttons replace device keyboard) ──

    def send_reply_keyboard(
        self,
        chat_id: str,
        text: str,
        buttons: list[list[dict]],
        resize: bool = True,
        one_time: bool = True,
        parse_mode: Optional[str] = None,
    ) -> dict:
        """
        Send a message with a reply keyboard.

        buttons: list of rows, each row is a list of button dicts.
        Each button dict must have 'text'.
        Optional: 'style' ("destructive" | "secondary"), 'icon_custom_emoji_id'.
        """
        payload = {
            "chat_id": chat_id,
            "text": text,
            "reply_markup": {
                "keyboard": buttons,
                "resize_keyboard": resize,
                "one_time_keyboard": one_time,
            },
        }
        if parse_mode:
            payload["parse_mode"] = parse_mode
        return self._post("sendMessage", payload)


# ── Quick demo when run directly ──

if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()

    bot = OpenclawBot()
    chat_id = os.environ.get("CHAT_ID", "")
    if not chat_id:
        chat_id = input("Enter chat ID: ").strip()

    print("Sending colored inline buttons...")
    bot.send_choice(
        chat_id=chat_id,
        text="🎨 <b>Openclaw Colored Buttons</b>\n\nChoose an action:",
        choices=[
            {"text": "✅ Approve", "data": "approve"},
            {"text": "❌ Reject", "data": "reject", "style": "destructive"},
            {"text": "⏭ Skip", "data": "skip", "style": "secondary"},
            {"text": "📖 Docs", "url": "https://core.telegram.org/bots/api"},
        ],
        columns=2,
        parse_mode="HTML",
    )
    print("✅ Done! Check your Telegram chat.")
PYEOF

echo "==> Created ${PROJECT_DIR}/bot.py"
echo "==> Created ${PROJECT_DIR}/.env"
echo "==> Created ${PROJECT_DIR}/requirements.txt"
echo ""
echo "Next steps:"
echo "  1. cd ${PROJECT_DIR}"
echo "  2. Edit .env and set your BOT_TOKEN"
echo "  3. pip install -r requirements.txt"
echo "  4. python bot.py"
echo ""
echo "✅ Openclaw bot project ready!"
```

