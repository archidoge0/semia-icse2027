# Pocket AI Skill

**Voice recording transcription, semantic search, and meeting intelligence across all conversations.**

Pocket AI captures Marc's meetings, calls, and thoughts via a wearable device, then transcribes and indexes everything for semantic search.

## Quick Reference

| What | Value |
|------|-------|
| API Base | `https://public.heypocketai.com/api/v1` |
| API Key | `~/.config/pocket-ai/api_key` |
| Auth | Bearer token |
| Docs | https://docs.heypocketai.com/docs/api |

## Core Capabilities

### 1. Semantic Search (Most Powerful)
Search across ALL recordings by meaning, not just keywords.

```bash
curl -s -X POST \
  -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  -H "Content-Type: application/json" \
  -d '{"query": "Red Run manufacturing decisions"}' \
  "https://public.heypocketai.com/api/v1/public/search"
```

**Returns:**
- `userProfile.dynamicContext[]` — AI-built insights from all recordings
- `relevantMemories[]` — Matching transcripts, action items, meeting sections
- Speaker identification, timestamps, relevance scores

### 2. Action Item Extraction
Pocket AI auto-extracts action items from meetings. Search for them:

```bash
curl -s -X POST \
  -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  -H "Content-Type: application/json" \
  -d '{"query": "action items tasks follow up"}' \
  "https://public.heypocketai.com/api/v1/public/search"
```

### 3. List Tags
```bash
curl -s -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  "https://public.heypocketai.com/api/v1/public/tags"
```

### 4. List Recordings
```bash
curl -s -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  "https://public.heypocketai.com/api/v1/public/recordings"
```

### 5. Get Recording Details
```bash
curl -s -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  "https://public.heypocketai.com/api/v1/public/recordings/{recording_id}"
```

### 6. Download Audio
```bash
curl -s -H "Authorization: Bearer $(cat ~/.config/pocket-ai/api_key)" \
  "https://public.heypocketai.com/api/v1/public/recordings/{recording_id}/audio"
```

---

## High-Value Query Patterns

### Contact Context
*"What has been discussed with [person]?"*
```json
{"query": "conversations with Dylan Acquisition.com"}
{"query": "Adrienne intercompany invoices discussion"}
{"query": "meetings with Charlene"}
```

### Business Decisions
*"What decisions were made about [topic]?"*
```json
{"query": "Red Run manufacturing team restructuring decisions"}
{"query": "entity streamlining strategy"}
{"query": "trading system rules discussed"}
```

### Action Items & Follow-ups
*"What needs to be done?"*
```json
{"query": "action items tasks todo follow up"}
{"query": "scheduled meetings upcoming"}
{"query": "things to review or approve"}
```

### Personal Insights
*"What have I said about [topic]?"*
```json
{"query": "trading psychology patience discipline"}
{"query": "family financial planning kids college"}
{"query": "team performance frustrations"}
```

### Meeting Summaries
*"What happened in [meeting type]?"*
```json
{"query": "Red Run staff meeting summary"}
{"query": "financial review discussion"}
{"query": "geopolitical analysis conversation"}
```

---

## Response Structure

### Search Response
```json
{
  "success": true,
  "data": {
    "userProfile": {
      "dynamicContext": [
        "AI-built insight from recordings...",
        "Another pattern detected..."
      ],
      "staticFacts": []
    },
    "relevantMemories": [
      {
        "content": "Transcript segment or action item...",
        "metadata": {"source": "turbopuffer", "sources": ["transcript_segment", "action_item"]},
        "recordingDate": "2026-01-28 01:16:14",
        "recordingId": "uuid",
        "recordingTitle": "Untitled Recording",
        "relevanceScore": 8.19,
        "speakers": "SPEAKER_00, SPEAKER_01",
        "transcriptionId": "uuid"
      }
    ],
    "total": 8,
    "timing": 490
  }
}
```

### Memory Content Types
- **Transcript segment:** `[timestamp] SPEAKER_XX: actual words spoken`
- **Action item:** `Action item: Do the thing`
- **Meeting section:** `(start-end) Section Title - Summary of what was discussed`

---

## Integration Points

### Athena (Family Agent)
- Query meeting context to understand Marc's bandwidth
- "Is Marc free?" → Check if recent recordings show heavy commitments
- Feed meeting insights into scheduling decisions

### Daily Briefings
- Pull action items from yesterday's meetings
- Summarize key decisions made
- Flag urgent follow-ups

### Task Management
- Auto-surface action items as potential tasks
- Cross-reference with existing todo lists
- Track what's been mentioned but not yet acted on

### Operations Channel
- Post important decisions to #operations
- Alert on critical discussions (team changes, financial decisions)

---

## Tags (Marc's Categories)

Current tags: `ai`, `business`, `call`, `economy`, `finance`, `game`, `geopolitics`, `hockey`, `outlook`, `personal`, `sales`, `summary`, `test`, `victory`, `weather`, `work`

Use tags to filter or categorize queries.

---

## Heartbeat Integration

During heartbeats, optionally check for new action items:

```python
# Check for recent action items (last 24h)
query = "action items from today"
# Parse response for new follow-ups
# Surface anything urgent
```

---

## Privacy & Security

- All recordings encrypted end-to-end
- Stored on US servers
- API key should remain in `~/.config/pocket-ai/api_key`
- Never log full transcripts to public channels

---

## Troubleshooting

**Empty recordings list?**
- Recordings may need device sync before API access
- Use search endpoint instead (works with synced transcripts)

**Auth errors?**
- Check Bearer token format: `Authorization: Bearer pk_xxx`
- Verify key in `~/.config/pocket-ai/api_key`

**Search returns nothing?**
- Try broader query terms
- Check if recordings have been synced recently

---

## Helper Scripts

### search.sh
```bash
#!/bin/bash
# Usage: ./search.sh "your query"
API_KEY=$(cat ~/.config/pocket-ai/api_key)
curl -s -X POST \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query\": \"$1\"}" \
  "https://public.heypocketai.com/api/v1/public/search"
```

### Python Helper
See `pocket_api.py` for full Python integration.

## [Additional Markdown]

### README.md

# Pocket AI Integration for OpenClaw

**Turn your voice recordings into actionable intelligence.**

Pocket AI is a wearable voice recorder that captures meetings, calls, and conversations. This skill integrates it with your AI agent, giving you semantic search across all recordings, automatic action item extraction, and meeting context awareness.

## What You Get

### 🔍 Semantic Search
Query your recordings by meaning, not keywords:
- "What did I discuss about the merger?"
- "Find conversations with the legal team"
- "What decisions were made about hiring?"

### ✅ Action Item Extraction
Automatically surfaces follow-ups from meetings:
- Tasks mentioned in conversations
- Commitments made to others
- Deadlines discussed

### 🧠 Dynamic Profile
AI builds context from your conversations:
- Current priorities and frustrations
- Team dynamics and relationships
- Strategic focus areas

### 📅 Meeting Context
Know what happened in any meeting:
- Full transcript segments
- Speaker identification
- Section summaries

## Who This Is For

**Attorneys**
- Client call documentation
- Deposition transcripts
- Case strategy discussions
- Billable time tracking
- Compliance audit trails

**Entrepreneurs**
- Team meeting notes
- Investor call follow-ups
- Operational decision tracking
- "He said / she said" elimination
- Decision audit trails

**Executives**
- Board meeting context
- 1:1 conversation history
- Strategic discussion recall
- Delegation tracking

## Requirements

- Pocket AI device (https://heypocket.com)
- OpenClaw agent infrastructure
- Pocket AI API key (from device app settings)

## Installation

1. Get your API key from Pocket AI app → Settings → API
2. Store the key:
   ```bash
   mkdir -p ~/.config/pocket-ai
   echo "pk_your_key_here" > ~/.config/pocket-ai/api_key
   chmod 600 ~/.config/pocket-ai/api_key
   ```
3. Copy skill files to your OpenClaw workspace:
   ```bash
   cp -r pocket-ai ~/.openclaw/workspace/skills/
   ```

## Usage

### Command Line
```bash
# Search recordings
./search.sh "team restructuring decisions"

# Get action items
python3 pocket_api.py
```

### Python Integration
```python
from pocket_api import PocketAI

pocket = PocketAI()

# Search any topic
results = pocket.search("investor meeting outcomes")

# Get action items
items = pocket.get_action_items()

# Daily briefing data
briefing = pocket.daily_briefing_data()
```

### Agent Integration
Your agent can now query Pocket AI during conversations:
- "What did I discuss with [name]?"
- "What action items from yesterday?"
- "What's my current focus based on recent meetings?"

## Files Included

| File | Purpose |
|------|---------|
| `SKILL.md` | Full documentation |
| `pocket_api.py` | Python module |
| `search.sh` | CLI search script |
| `examples.md` | Query templates |
| `README.md` | This file |

## Privacy & Security

- All recordings are encrypted end-to-end
- API key stays on your local machine
- No data leaves your infrastructure
- Pocket AI stores data on US servers

## Support

- Pocket AI docs: https://docs.heypocketai.com
- OpenClaw community: https://discord.com/invite/clawd
- Issues: Contact skill author

## License

MIT License — use freely, attribution appreciated.

---

Built by the Theiler Agent Army. Part of the As Above operational intelligence stack.

### examples.md

# Pocket AI Usage Examples

## Quick Queries (Copy-Paste Ready)

### 1. What action items do I have?
```bash
API_KEY=$(cat ~/.config/pocket-ai/api_key)
curl -s -X POST -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "action items tasks todo follow up"}' \
  "https://public.heypocketai.com/api/v1/public/search" | \
  python3 -c "import sys,json; d=json.load(sys.stdin); [print(f'• {l.split(\"Action item:\")[1].strip()}') for m in d.get('data',{}).get('relevantMemories',[]) for l in m.get('content','').split('\n') if 'Action item:' in l]"
```

### 2. What did I discuss about Red Run?
```bash
curl -s -X POST -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "Red Run manufacturing team decisions"}' \
  "https://public.heypocketai.com/api/v1/public/search"
```

### 3. What's my current mental state / priorities?
```bash
curl -s -X POST -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "priorities focus frustrations challenges"}' \
  "https://public.heypocketai.com/api/v1/public/search" | \
  python3 -c "import sys,json; d=json.load(sys.stdin); [print(f'• {c[:150]}...') for c in d.get('data',{}).get('userProfile',{}).get('dynamicContext',[])[:5]]"
```

### 4. Find conversations with a specific person
```bash
curl -s -X POST -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "conversations with Dylan Acquisition.com"}' \
  "https://public.heypocketai.com/api/v1/public/search"
```

### 5. Get trading insights I've mentioned
```bash
curl -s -X POST -H "Authorization: Bearer $API_KEY" -H "Content-Type: application/json" \
  -d '{"query": "trading psychology patience discipline strategy"}' \
  "https://public.heypocketai.com/api/v1/public/search"
```

---

## Python Examples

### Get daily briefing data
```python
from pocket_api import PocketAI

pocket = PocketAI()
briefing = pocket.daily_briefing_data()

print("=== ACTION ITEMS ===")
for item in briefing["action_items"]:
    print(f"☐ {item}")

print("\n=== KEY DECISIONS ===")
for decision in briefing["key_decisions"]:
    print(f"📌 {decision['content'][:100]}...")

print("\n=== CURRENT FOCUS ===")
for insight in briefing["profile_insights"][:3]:
    print(f"• {insight}")
```

### Search for a topic
```python
from pocket_api import PocketAI

pocket = PocketAI()

# Find all discussions about team restructuring
results = pocket.search_topic("team restructuring firing hiring")

for memory in pocket.get_memories("team changes", limit=5):
    print(f"{memory['date']}: {memory['content'][:150]}...")
```

### Cross-reference with tasks
```python
from pocket_api import PocketAI

pocket = PocketAI()

# Get action items from recordings
recording_items = pocket.get_action_items()

# Compare with existing task list
existing_tasks = ["Print W-2 forms", "Review QuickBooks", "Schedule Charlene meeting"]

new_items = [item for item in recording_items if item not in existing_tasks]
print("NEW ACTION ITEMS FROM MEETINGS:")
for item in new_items:
    print(f"  ☐ {item}")
```

---

## Integration Patterns

### Heartbeat Check (every 4 hours)
```python
# During heartbeat, check for new action items
from pocket_api import PocketAI

pocket = PocketAI()
action_items = pocket.get_action_items()

urgent_keywords = ["urgent", "ASAP", "today", "immediately", "deadline"]
urgent_items = [
    item for item in action_items 
    if any(kw in item.lower() for kw in urgent_keywords)
]

if urgent_items:
    # Alert Marc about urgent items
    print("🚨 URGENT ACTION ITEMS:")
    for item in urgent_items:
        print(f"  • {item}")
```

### Athena Context Injection
```python
# Before Athena schedules, understand Marc's bandwidth
from pocket_api import PocketAI

pocket = PocketAI()
profile = pocket.get_user_profile("busy schedule meetings workload")

# Check for administrative overload
overload_signals = [p for p in profile if "overload" in p.lower() or "swamped" in p.lower()]
if overload_signals:
    print("⚠️ Marc showing signs of overload - schedule carefully")
```

### Daily Briefing Generation
```python
from pocket_api import PocketAI
from datetime import datetime

pocket = PocketAI()

briefing = f"""
# Daily Briefing - {datetime.now().strftime('%Y-%m-%d')}

## Action Items from Recent Meetings
"""

for item in pocket.get_action_items()[:10]:
    briefing += f"- [ ] {item}\n"

briefing += "\n## Current Focus Areas\n"
for insight in pocket.get_user_profile()[:5]:
    briefing += f"- {insight}\n"

print(briefing)
```

---

## Common Queries by Category

### Business Operations
- `"Red Run entities streamlining strategy"`
- `"manufacturing team performance issues"`
- `"intercompany invoices setup"`
- `"QuickBooks accounting review"`

### Trading & Investing
- `"trading psychology rules discipline"`
- `"market timing patience strategy"`
- `"crypto positions decisions"`
- `"macro economic outlook"`

### Family & Personal
- `"family financial planning kids college"`
- `"529 Roth IRA investment"`
- `"hockey schedule games"`
- `"vehicle maintenance truck issues"`

### Team & People
- `"employee performance frustrations"`
- `"hiring firing team changes"`
- `"meetings scheduled with"`
- `"Charlene Adrienne Dylan conversations"`

### Administrative
- `"W-2 1099 tax documents"`
- `"license renewals deadlines"`
- `"administrative tasks overdue"`
- `"paperwork filing requirements"`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "asabovetech",
  "slug": "pocket-ai",
  "displayName": "Pocket AI Integration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771459571477,
    "commit": "https://github.com/openclaw/skills/commit/e6787733d301e4f9cddc152e6579ed874a1ceb8d"
  },
  "history": []
}
```

### manifest.json

```json
{
  "name": "pocket-ai",
  "version": "1.0.0",
  "displayName": "Pocket AI Integration",
  "description": "Turn voice recordings into actionable intelligence with semantic search, action item extraction, and meeting context awareness.",
  "author": "Theiler Agent Army",
  "license": "MIT",
  "homepage": "https://asabove.tech",
  "repository": "https://github.com/asabove/pocket-ai-skill",
  "keywords": [
    "voice",
    "transcription",
    "meetings",
    "action-items",
    "semantic-search",
    "pocket-ai",
    "attorneys",
    "entrepreneurs",
    "productivity"
  ],
  "categories": [
    "productivity",
    "voice",
    "business",
    "legal"
  ],
  "targetAudience": [
    "Attorneys",
    "Entrepreneurs",
    "Executives",
    "Consultants",
    "Founders"
  ],
  "requirements": {
    "device": "Pocket AI (heypocket.com)",
    "platform": "OpenClaw",
    "apiKey": "Pocket AI API key (pk_xxx)"
  },
  "capabilities": [
    "Semantic search across all recordings",
    "Automatic action item extraction",
    "Dynamic user profile from conversations",
    "Meeting transcript retrieval",
    "Speaker identification",
    "Contact context queries",
    "Daily briefing data generation"
  ],
  "files": [
    "SKILL.md",
    "README.md",
    "pocket_api.py",
    "search.sh",
    "examples.md",
    "manifest.json"
  ],
  "pricing": {
    "model": "one-time",
    "amount": 49,
    "currency": "USD",
    "notes": "One-time purchase, lifetime updates"
  },
  "support": {
    "documentation": "https://docs.heypocketai.com",
    "community": "https://discord.com/invite/clawd",
    "email": "marc@asabove.tech"
  },
  "changelog": {
    "1.0.0": {
      "date": "2026-02-18",
      "changes": [
        "Initial release",
        "Full API integration",
        "Python module with PocketAI class",
        "CLI search script",
        "Comprehensive examples"
      ]
    }
  }
}
```

### pocket_api.py

```python
#!/usr/bin/env python3
"""
Pocket AI API Client
====================
Python integration for Pocket AI voice transcription and semantic search.

Usage:
    from pocket_api import PocketAI
    
    pocket = PocketAI()
    
    # Semantic search
    results = pocket.search("Red Run manufacturing decisions")
    
    # Get action items
    action_items = pocket.get_action_items()
    
    # Get user profile insights
    profile = pocket.get_user_profile("business strategy")
    
    # List tags
    tags = pocket.list_tags()
"""

import os
import json
import requests
from pathlib import Path
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta


class PocketAI:
    """Client for Pocket AI Public API."""
    
    BASE_URL = "https://public.heypocketai.com/api/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Pocket AI client.
        
        Args:
            api_key: API key (pk_xxx). If not provided, reads from ~/.config/pocket-ai/api_key
        """
        if api_key:
            self.api_key = api_key
        else:
            key_path = Path.home() / ".config" / "pocket-ai" / "api_key"
            if key_path.exists():
                self.api_key = key_path.read_text().strip()
            else:
                raise ValueError(f"No API key provided and {key_path} not found")
        
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        })
    
    def search(self, query: str) -> Dict[str, Any]:
        """
        Semantic search across all recordings.
        
        Args:
            query: Natural language search query
            
        Returns:
            Full API response with userProfile and relevantMemories
        """
        response = self.session.post(
            f"{self.BASE_URL}/public/search",
            json={"query": query}
        )
        response.raise_for_status()
        return response.json()
    
    def get_action_items(self, query: str = "action items tasks todo follow up") -> List[str]:
        """
        Extract action items from recordings.
        
        Args:
            query: Search query for action items (default covers common patterns)
            
        Returns:
            List of action item strings
        """
        results = self.search(query)
        action_items = []
        
        if "data" in results and "relevantMemories" in results["data"]:
            for memory in results["data"]["relevantMemories"]:
                content = memory.get("content", "")
                for line in content.split("\n"):
                    if "Action item:" in line:
                        item = line.split("Action item:")[1].strip()
                        if item and item not in action_items:
                            action_items.append(item)
        
        return action_items
    
    def get_user_profile(self, query: str = "business") -> List[str]:
        """
        Get AI-built user profile insights.
        
        Args:
            query: Query to contextualize profile retrieval
            
        Returns:
            List of dynamic context insights
        """
        results = self.search(query)
        
        if "data" in results and "userProfile" in results["data"]:
            return results["data"]["userProfile"].get("dynamicContext", [])
        
        return []
    
    def get_memories(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get relevant memories (transcript segments, meeting sections).
        
        Args:
            query: Search query
            limit: Maximum number of memories to return
            
        Returns:
            List of memory objects with content, date, speakers, etc.
        """
        results = self.search(query)
        memories = []
        
        if "data" in results and "relevantMemories" in results["data"]:
            for memory in results["data"]["relevantMemories"][:limit]:
                memories.append({
                    "content": memory.get("content", ""),
                    "date": memory.get("recordingDate", ""),
                    "title": memory.get("recordingTitle", ""),
                    "speakers": memory.get("speakers", ""),
                    "score": memory.get("relevanceScore", 0),
                    "recording_id": memory.get("recordingId", "")
                })
        
        return memories
    
    def list_tags(self) -> List[Dict[str, Any]]:
        """
        List all tags/categories.
        
        Returns:
            List of tag objects with id, name, usage_count
        """
        response = self.session.get(f"{self.BASE_URL}/public/tags")
        response.raise_for_status()
        data = response.json()
        
        if "data" in data:
            return data["data"]
        return []
    
    def list_recordings(self, page: int = 1, limit: int = 20) -> Dict[str, Any]:
        """
        List recordings with pagination.
        
        Args:
            page: Page number
            limit: Results per page
            
        Returns:
            Response with data and pagination info
        """
        response = self.session.get(
            f"{self.BASE_URL}/public/recordings",
            params={"page": page, "limit": limit}
        )
        response.raise_for_status()
        return response.json()
    
    def get_recording(self, recording_id: str) -> Dict[str, Any]:
        """
        Get details for a specific recording.
        
        Args:
            recording_id: UUID of the recording
            
        Returns:
            Recording details
        """
        response = self.session.get(f"{self.BASE_URL}/public/recordings/{recording_id}")
        response.raise_for_status()
        return response.json()
    
    def search_contact(self, name: str) -> List[Dict[str, Any]]:
        """
        Find all mentions of a contact/person.
        
        Args:
            name: Person's name or identifier
            
        Returns:
            List of relevant memories mentioning the person
        """
        return self.get_memories(f"conversations with {name} discussions")
    
    def search_topic(self, topic: str) -> Dict[str, Any]:
        """
        Search for discussions on a specific topic.
        
        Args:
            topic: Topic to search for
            
        Returns:
            Full search results including profile context
        """
        return self.search(f"{topic} discussion decisions strategy")
    
    def get_meeting_summary(self, date: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get meeting summaries for a date.
        
        Args:
            date: Date string (e.g., "2026-02-18") or None for recent
            
        Returns:
            List of meeting section summaries
        """
        query = f"meeting summary {date}" if date else "meeting summary today"
        return self.get_memories(query)
    
    def daily_briefing_data(self) -> Dict[str, Any]:
        """
        Get all data needed for a daily briefing.
        
        Returns:
            Dict with action_items, key_decisions, and profile_insights
        """
        return {
            "action_items": self.get_action_items(),
            "key_decisions": self.get_memories("decisions made agreed decided", limit=5),
            "profile_insights": self.get_user_profile()[:10],  # Top 10 insights
            "recent_meetings": self.get_meeting_summary()
        }


# Command-line interface
if __name__ == "__main__":
    import sys
    
    pocket = PocketAI()
    
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        print(f"Searching: {query}\n")
        
        results = pocket.search(query)
        
        # Print user profile insights
        if "data" in results and "userProfile" in results["data"]:
            context = results["data"]["userProfile"].get("dynamicContext", [])
            if context:
                print("=== User Profile Insights ===")
                for insight in context[:5]:
                    print(f"• {insight[:200]}...")
                print()
        
        # Print relevant memories
        if "data" in results and "relevantMemories" in results["data"]:
            memories = results["data"]["relevantMemories"]
            print(f"=== {len(memories)} Relevant Memories ===")
            for m in memories[:5]:
                print(f"\n📅 {m.get('recordingDate', 'Unknown date')}")
                print(f"👥 {m.get('speakers', 'Unknown')}")
                content = m.get("content", "")[:300]
                print(f"📝 {content}...")
    else:
        # Demo: show action items
        print("=== Today's Action Items ===")
        for item in pocket.get_action_items():
            print(f"☐ {item}")
        
        print("\n=== Your Tags ===")
        for tag in pocket.list_tags():
            print(f"• {tag['name']} ({tag['usage_count']} recordings)")
```

### search.sh

```shell
#!/bin/bash
# Pocket AI Semantic Search
# Usage: ./search.sh "your query here"

API_KEY=$(cat ~/.config/pocket-ai/api_key)
QUERY="${1:-meeting}"

curl -s -X POST \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\"}" \
  "https://public.heypocketai.com/api/v1/public/search" | jq '.'
```

