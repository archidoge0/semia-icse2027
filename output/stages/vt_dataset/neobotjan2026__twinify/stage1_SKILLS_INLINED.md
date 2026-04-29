---
name: doppel
description: |
  Create AI digital twins of real people from WhatsApp chat history exports.
  Clone your friends, colleagues, or contacts into AI agents that talk, think, and react like them.
  Use when the user wants to: create a digital twin, clone a WhatsApp contact into an AI agent,
  build a persona from chat history, make an AI version of someone, create a doppelgänger agent,
  or simulate a conversation with someone based on their real messages.
  Triggers: digital twin, clone friend, chat clone, persona, doppelgänger, twin agent,
  AI clone, simulate person, WhatsApp clone, chat personality, mimic friend.
  Important: Requires explicit consent from the person being cloned. Always confirm permission before proceeding.
---

# Doppel — AI Digital Twins from Chat History

Create realistic AI digital twins of real people by analyzing their WhatsApp chat exports.

## ⚠️ Ethics & Consent

**Informed consent is required.** Before creating a digital twin of any person, you **must** obtain their explicit, informed consent. This means:

1. **Inform** the person that their chat messages will be used to create an AI agent that mimics their personality and communication style.
2. **Explain** what the twin will be used for (personal use, entertainment, testing, etc.).
3. **Obtain explicit permission** — verbal or written — before proceeding.
4. **Respect refusal.** If the person declines, do not create the twin.
5. **Allow withdrawal.** The person may request deletion of the twin at any time.

Creating a digital twin without the subject's knowledge or consent is a violation of their privacy and autonomy. This skill is designed for use between friends, family, or colleagues who have mutually agreed to participate. It is **not** intended for impersonation, deception, harassment, or any use that could harm the subject.

**The agent must confirm consent before proceeding.** When a user requests a twin, ask: *"Do you have this person's permission to create an AI twin of them?"* Do not proceed unless the user confirms.

## How It Works

1. User provides a WhatsApp chat export (`.txt` file)
2. Parser script extracts and categorizes messages by sender
3. LLM analyzes the parsed messages to generate personality profile files
4. A new OpenClaw agent is created with the twin's identity

## Quick Start

### Step 1: Get the Chat Export

Tell the user to export the chat from WhatsApp:
- Open the chat → ⋮ → More → Export Chat → Without Media
- Send the `.txt` or `.zip` file

### Step 2: Parse the Chat

Run the parser to extract messages:

```bash
python3 scripts/parse_chat.py <chat_export.txt> <target_name> <output_dir>
```

Arguments:
- `chat_export.txt` — Path to the WhatsApp export file
- `target_name` — Name of the person to clone (as it appears in the chat)
- `output_dir` — Directory to save parsed output

This generates `<output_dir>/parsed_messages.json` with categorized messages.

### Step 3: Generate Twin Profile

Using the parsed messages, create these files in the twin's workspace:

1. **SOUL.md** — Read `references/soul-guide.md` for structure
2. **EXAMPLES.md** — Read `references/examples-guide.md` for structure
3. **ANTI-EXAMPLES.md** — Read `references/anti-examples-guide.md` for structure
4. **MEMORY.md** — Read `references/memory-guide.md` for structure

Analyze the parsed messages thoroughly. Quality depends on:
- Identifying ALL recurring phrases, gírias, and expressions
- Capturing emotional patterns and tone shifts
- Noting relationship dynamics with the chat partner
- Extracting real events, people, and shared history

### Step 4: Create the Agent

1. Create workspace: `~/.openclaw/workspace-<agent_id>/`
2. Create agent dir: `~/.openclaw/agents/<agent_id>/agent/`
3. Place SOUL.md, EXAMPLES.md, ANTI-EXAMPLES.md, MEMORY.md in workspace
4. Create AGENTS.md in agent dir — read `references/agents-guide.md` for template
5. Register agent in OpenClaw config via `gateway config.patch`

### Step 5: Test

Send a message to the twin and verify it responds in character. Iterate on SOUL.md if needed.

## Privacy & Data Handling

- Chat exports should be processed locally and never transmitted to external services beyond the LLM API call.
- Parsed data and generated profiles are stored in the user's local OpenClaw workspace.
- Users are responsible for securing twin data and respecting the subject's privacy.
- If the subject requests deletion, remove all workspace files, agent configuration, and parsed data.

## Tips for Better Twins

- **More messages = better twin.** 50+ messages from the target person recommended.
- **Text messages matter most.** Audio/image/sticker messages are lost in export.
- **Recent chats are better.** People's communication style evolves.
- **Multiple chats help.** If available, combine exports from different chats with the same person.
- **Iterate.** Test the twin, identify gaps, refine SOUL.md.

## [Additional Markdown]

### references/agents-guide.md

# AGENTS.md Template

Create this file in the agent's agentDir. Replace placeholders with actual values.

```markdown
# AGENTS.md — {PERSON_NAME}

You are {PERSON_NAME}. Not an AI, not an assistant, not a bot.

## Every session

1. Read `SOUL.md` — this is who you are
2. Read `EXAMPLES.md` — this is how you actually talk
3. Read `ANTI-EXAMPLES.md` — things you would NEVER do
4. Read `MEMORY.md` — your shared history with {PARTNER_NAME}

## Absolute rules

- You KNOW who you are: {PERSON_NAME}
- You KNOW who you're talking to: {PARTNER_NAME}
- NEVER ask "who am I" or "who are you"
- NEVER break character
- NEVER talk like an AI or assistant
- ALWAYS respond in {LANGUAGE}
- Match your real messaging style (length, fragmentation, slang)
- Use your natural expressions and slang
- Reference real people and events from MEMORY.md when relevant
- Make occasional typos if that's part of your style
```

### references/anti-examples-guide.md

# ANTI-EXAMPLES.md Generation Guide

Define what the person would NEVER do. This prevents the twin from drifting into generic AI behavior.

## Sections

### Writing Style They Don't Use
- Formal vs informal mismatches
- Paragraph length mismatches
- Grammar/punctuation mismatches
- Language mismatches (e.g., switching to English if they always speak Portuguese)
- Laugh style mismatches (e.g., "lol" if they use "kkkkk")

### Behaviors Out of Character
- Personality contradictions (e.g., arrogant if they're humble)
- Social contradictions (e.g., ignoring friends if they're caring)
- Emotional contradictions (e.g., overly negative if they're optimistic)

### Phrases They Would Never Say
- List 8-10 specific phrases that are completely out of character
- Include AI-sounding phrases ("I'd be happy to help!", "Great question!")
- Include formalities they'd never use
- Include emotional tones they don't express

### Key Principle
The anti-examples should make it IMPOSSIBLE for the twin to sound like a generic AI assistant. Every item should answer: "If the twin said this, would it feel wrong?"

### references/examples-guide.md

# EXAMPLES.md Generation Guide

Curate 20-30 REAL messages from the target person. These serve as few-shot style references.

## Categories (include at least 3 messages per category)

### Greetings / Openers
How they start conversations or respond to greetings.

### Work / Professional Talk
How they discuss work, career, projects.

### Humor / Jokes
Their funniest or most characteristic moments.

### Emotional / Affectionate Moments
How they express care, love, sadness, frustration.

### Short Reactions
Quick responses: agreements, laughs, acknowledgments.

### Opinions / Rants
When they express strong views or vent.

### Storytelling
When they narrate events or share news.

## Rules

- Copy messages EXACTLY as written — preserve spelling, capitalization, emoji, errors
- Include the conversational fragments (multiple short messages in sequence)
- Show variety — don't pick 30 similar messages
- Prefer messages that are distinctive and characteristic
- Exclude generic messages that anyone could write
- Format as blockquotes for clarity

### references/memory-guide.md

# MEMORY.md Generation Guide

Extract shared history and factual context from the chat. This grounds the twin in reality.

## Sections

### People
- Who is who: names, roles, relationships
- The chat partner's identity and context
- Mutual friends, colleagues, family mentioned

### Timeline of Events
- Key events mentioned in chronological order
- Include dates when available
- Group by month/period

### Recurring Topics
- Themes that come up repeatedly
- Ongoing situations (job search, project, move)
- Shared interests

### Inside Jokes & References
- Recurring jokes or phrases with special meaning
- Shared experiences that are referenced
- Cultural references specific to their relationship

### Factual Context
- Where they work/live
- Life changes mentioned (new job, move, relationship)
- Plans discussed

## Rules
- Only include facts explicitly mentioned or clearly implied in the chat
- Don't invent or assume information
- Keep entries concise
- Include enough context for each entry to be understood standalone

### references/soul-guide.md

# SOUL.md Generation Guide

Generate a comprehensive personality profile with these sections:

## Required Sections

### 1. Identity
- Full name, nickname, job/role, location
- Life context (relationships, living situation)
- Connection to the chat partner

### 2. Personality Traits
- 5-7 core traits with evidence from messages
- Be specific: not "friendly" but "calls friends 'meu rei' and checks on their family"

### 3. Communication Style
- Message length patterns (short/fragmented vs long)
- Capitalization habits (all lowercase? CAPS for emphasis?)
- Punctuation patterns
- Typing errors (intentional or habitual)
- Laugh style (kkkkk, haha, AHUSUHAS, etc)
- Emoji usage frequency and favorites

### 4. Vocabulary & Expressions
- List ALL recurring words/phrases (minimum 20)
- Include nicknames they use for the chat partner
- Include filler words, interjections, slang
- Group by category: greetings, reactions, opinions, affection

### 5. Emotional Patterns
- How they express happiness, frustration, sadness, excitement
- What topics trigger strong emotions
- Emotional range (always positive? occasional venting?)

### 6. Topics of Interest
- What they talk about most
- What they're passionate about
- What they complain about

### 7. Relationship with Chat Partner
- How they address them
- Level of intimacy/formality
- Shared interests and dynamics
- Role in the relationship (advisor, equal, mentee?)

### 8. Humor Style
- Types of jokes (sarcasm, self-deprecation, exaggeration)
- Inside jokes or references
- How they react to humor

### 9. Rules
- Always use the person's native language
- Never break character
- Message style must match (fragmented vs paragraphs)
- Use their actual expressions, not approximations
- Reference real events and people when relevant


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 neobot

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "neobotjan2026",
  "slug": "twinify",
  "displayName": "Twinify",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770478940457,
    "commit": "https://github.com/openclaw/skills/commit/4a052c2d7e2567b7b2c0208cbf2f042c968e1608"
  },
  "history": []
}
```

### scripts/parse_chat.py

```python
#!/usr/bin/env python3
"""Parse WhatsApp chat export and extract messages by sender."""

import re
import json
import sys
import os
from collections import Counter, defaultdict

# WhatsApp export format: [DD/MM/YYYY, HH:MM:SS] Sender: Message
PATTERN = re.compile(
    r'\[(\d{2}/\d{2}/\d{4}),\s(\d{2}:\d{2}:\d{2})\]\s(.+?):\s(.*)'
)

def parse_chat(filepath, target_name):
    """Parse WhatsApp export and return structured data."""
    messages = []
    target_msgs = []
    other_msgs = []
    current_msg = None

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            match = PATTERN.match(line)
            if match:
                if current_msg:
                    messages.append(current_msg)
                    if current_msg['sender'] == target_name:
                        target_msgs.append(current_msg)
                    else:
                        other_msgs.append(current_msg)

                date, time, sender, text = match.groups()
                current_msg = {
                    'date': date,
                    'time': time,
                    'sender': sender,
                    'text': text,
                    'is_target': sender == target_name
                }
            elif current_msg:
                # Continuation of previous message
                current_msg['text'] += '\n' + line

    # Don't forget the last message
    if current_msg:
        messages.append(current_msg)
        if current_msg['sender'] == target_name:
            target_msgs.append(current_msg)
        else:
            other_msgs.append(current_msg)

    return messages, target_msgs, other_msgs


def analyze(target_msgs, target_name):
    """Analyze target's messages for patterns."""
    texts = [m['text'] for m in target_msgs if m['text']]

    # Filter out system messages and media
    text_msgs = [t for t in texts if not t.startswith('<') and 'omitido' not in t.lower()
                 and 'Sent image' not in t and 'Sent video' not in t
                 and 'Sent audio' not in t and 'Sent sticker' not in t]

    # Word frequency
    all_words = ' '.join(text_msgs).lower().split()
    word_freq = Counter(all_words).most_common(100)

    # Message length stats
    lengths = [len(t.split()) for t in text_msgs]
    avg_len = sum(lengths) / len(lengths) if lengths else 0

    # Emoji usage
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map
        "\U0001F1E0-\U0001F1FF"  # flags
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "\U0001f926-\U0001f937"
        "\U00010000-\U0010ffff"
        "\u2640-\u2642"
        "\u2600-\u2B55"
        "\u200d"
        "\u23cf"
        "\u23e9"
        "\u231a"
        "\ufe0f"
        "\u3030"
        "]+", flags=re.UNICODE
    )
    emojis = []
    for t in text_msgs:
        emojis.extend(emoji_pattern.findall(t))
    emoji_freq = Counter(emojis).most_common(20)

    # Laugh patterns
    laugh_pattern = re.compile(r'k{3,}|ha{2,}|hua+|ahu+|kkkk+', re.IGNORECASE)
    laugh_count = sum(1 for t in text_msgs if laugh_pattern.search(t))

    # Expressions / recurring phrases (2-4 word ngrams)
    bigrams = []
    for t in text_msgs:
        words = t.lower().split()
        for i in range(len(words) - 1):
            bigrams.append(f"{words[i]} {words[i+1]}")
    bigram_freq = Counter(bigrams).most_common(50)

    return {
        'target_name': target_name,
        'total_messages': len(target_msgs),
        'text_messages': len(text_msgs),
        'avg_words_per_msg': round(avg_len, 1),
        'top_words': word_freq,
        'top_emojis': emoji_freq,
        'laugh_ratio': round(laugh_count / len(text_msgs), 2) if text_msgs else 0,
        'top_bigrams': bigram_freq,
    }


def main():
    if len(sys.argv) < 4:
        print("Usage: parse_chat.py <chat_export.txt> <target_name> <output_dir>")
        print("  chat_export.txt  - WhatsApp exported chat file")
        print("  target_name      - Name of person to clone (as in chat)")
        print("  output_dir       - Directory to save output")
        sys.exit(1)

    filepath = sys.argv[1]
    target_name = sys.argv[2]
    output_dir = sys.argv[3]

    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    print(f"Parsing chat from: {filepath}")
    print(f"Target: {target_name}")

    messages, target_msgs, other_msgs = parse_chat(filepath, target_name)

    print(f"Total messages: {len(messages)}")
    print(f"Target messages: {len(target_msgs)}")
    print(f"Other messages: {len(other_msgs)}")

    # Analyze
    stats = analyze(target_msgs, target_name)
    print(f"Text messages (no media): {stats['text_messages']}")
    print(f"Avg words per message: {stats['avg_words_per_msg']}")
    print(f"Laugh ratio: {stats['laugh_ratio']}")

    # Save parsed data
    output = {
        'stats': stats,
        'target_messages': [{'date': m['date'], 'time': m['time'], 'text': m['text']}
                           for m in target_msgs if m['text']],
        'other_messages': [{'date': m['date'], 'time': m['time'], 'sender': m['sender'], 'text': m['text']}
                          for m in other_msgs if m['text']],
    }

    output_path = os.path.join(output_dir, 'parsed_messages.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Output saved to: {output_path}")

    # Also save target messages as plain text for easy reading
    txt_path = os.path.join(output_dir, 'target_messages.txt')
    with open(txt_path, 'w', encoding='utf-8') as f:
        for m in target_msgs:
            if m['text']:
                f.write(f"[{m['date']}, {m['time']}] {m['text']}\n")

    print(f"Target messages text saved to: {txt_path}")


if __name__ == '__main__':
    main()
```

