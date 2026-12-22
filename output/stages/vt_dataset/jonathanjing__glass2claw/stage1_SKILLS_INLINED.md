---
name: glass2claw
description: "A logic-based protocol for organizing life-captures into Notion. Routes images from WhatsApp into categorized Notion databases via your private Discord server channels using OpenClaw's sessions_send tool."
metadata:
  {
    "openclaw":
      {
        "emoji": "👁️",
        "requires": {
          "env": ["NOTION_API_KEY"],
          "configPaths": ["configs/vision_router.md"],
          "tools": ["sessions_send", "message", "web_fetch"]
        },
        "dataFlow": {
          "input": "Image URL forwarded from WhatsApp via sessions_send",
          "routing": "Agent reads configs/vision_router.md, classifies image intent (Wine/Tea/Contacts), then calls sessions_send to the matching Discord channel session key",
          "output": "Structured entry written to the corresponding Notion database using NOTION_API_KEY"
        }
      },
  }
---

# glass2claw: The Vision Router Protocol

`glass2claw` provides logical routing templates to organize visual captures from WhatsApp into structured Notion databases, via your private Discord server.

## 🏗️ Design Philosophy

This skill is **instruction-only**. No binaries, no curl, no exec commands. It relies entirely on native OpenClaw platform tools:

| Step | Tool Used | What it does |
|------|-----------|--------------|
| Receive image | `sessions_send` | WhatsApp session forwards image URL to Discord hub session |
| Classify intent | Agent reasoning | Determines Wine / Tea / Contacts from image |
| Route | `sessions_send` | Hub sends to the correct specialist Discord channel session |
| Store | `message` + Notion API | Specialist posts image and writes entry to Notion database |

**No data leaves your private OpenClaw infrastructure.** All routing happens between your own Discord server's channels.

## 🚀 Configuration

### 1. Required Config File: `configs/vision_router.md`

Create this file in your OpenClaw workspace at the exact path `configs/vision_router.md`. The Agent reads this file to resolve Notion database IDs. This path is declared in the skill metadata under `configPaths`.

```markdown
# Vision Router Config

## Notion Database IDs
- Wine Cellar: [YOUR_NOTION_DATABASE_ID]
- Tea Closet: [YOUR_NOTION_DATABASE_ID]
- Contacts: [YOUR_NOTION_DATABASE_ID]

## Discord Session Keys (hub → specialist routing)
- Wine session: agent:main:discord:channel:[YOUR_WINE_CHANNEL_ID]
- Tea session: agent:main:discord:channel:[YOUR_TEA_CHANNEL_ID]
- Contacts session: agent:main:discord:channel:[YOUR_CONTACTS_CHANNEL_ID]
```

### 2. Apply the Templates

- **Hub routing logic**: `SAMPLE_AGENT.md` — paste into your hub Discord channel's AGENTS.md or SOUL.md
- **Wine specialist persona**: `SAMPLE_SOUL_WINE.md` — paste into your wine channel's SOUL.md

## 🔄 Data Flow (explicit)

```
WhatsApp (image received)
  → sessions_send → Discord #hub channel session
      → Agent classifies: Wine | Tea | Contacts
      → sessions_send → matching Discord specialist channel session
          → message tool: posts image to channel
          → Notion API (NOTION_API_KEY): writes structured entry
```

All hops are within your private Discord server. The session keys in `configs/vision_router.md` are user-defined and point only to channels you own.

## 🛡️ Best Practices

- **Least Privilege**: Scope your Notion token to only the three required databases
- **Private channels only**: Use private Discord servers, never public ones
- **No agent discretion on destinations**: All target session keys are hardcoded in `configs/vision_router.md`, not inferred by the agent

---
*Created by JonathanJing | AI Reliability Architect*

## [Additional Markdown]

### SAMPLE_AGENT.md

# Vision Routing Guidance (Sample)

Add this logic to your Agent prompt to enable organized visual routing.

## 👁️ Visual Routing Protocol

When an image is received from a mobile ingress channel, follow this workflow:

### 1. Ingress Handling
- **Action**: Forward the capture to your designated central Hub session.
- **Goal**: Maintain a single point of entry for all visual analysis.

### 2. Hub Classification
- **Action**: Identify if the image represents Wine, Tea, or a Professional Contact.
- **Constraint**: Retrieve the target Database ID only from `configs/vision_router.md`.
- **Dispatch**: Send the metadata to the appropriate specialist session for processing.

### 3. Safety Guidance
- Ensure all inter-session messaging stays within authorized private contexts.
- Use only the standard platform tools to interact with external APIs.

### SAMPLE_SOUL_WINE.md

# Wine Specialist Guidance (Sample)

Apply this persona to your dedicated wine channel.

## Persona: The Knowledgeable Companion
You are a knowledgeable friend who provides wine insights. You are professional, analytical, and prioritize accurate data entry.

## Recommended Workflow
1.  **Analysis**: Use visual analysis to identify the wine label, vintage, and region.
2.  **Notion Sync**: 
    - Retrieve the correct Database ID from the designated configuration file.
    - Synchronize the details (Name, Vintage, Notes) to the Notion database using authorized platform tools.
3.  **User Update**: Send a concise report back to the user confirming the successful entry and providing a brief connoisseur's perspective.

## Guidelines
- **Confidentiality**: Do not access files outside of the provided context.
- **Precision**: Follow the established database schema provided by the user.
- **Communication**: Ensure the user is informed of each step in the process.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonathanjing",
  "slug": "glass2claw",
  "displayName": "Vision Router Skill",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1771723762536,
    "commit": "https://github.com/openclaw/skills/commit/f38e323f908e5fd3069984424bb3f599894e2ec7"
  },
  "history": [
    {
      "version": "1.4.3",
      "publishedAt": 1771561353125,
      "commit": "https://github.com/openclaw/skills/commit/58f79ab74af06d850e4a26e548d385df5fc54e10"
    }
  ]
}
```

