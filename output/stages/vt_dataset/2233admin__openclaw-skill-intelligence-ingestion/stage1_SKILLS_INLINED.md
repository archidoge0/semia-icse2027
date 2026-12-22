---
name: Intelligence Ingestion
description: "Auto-analyze URLs/info for OpenClaw strategic value, classify, create Obsidian notes, update memory. Use when user shares a URL, article, tweet, or any external info source."
---

# Intelligence Ingestion Skill

When the user shares a URL, article, tweet, thread, or any piece of external information, execute this pipeline automatically. Do NOT ask for permission — just process it.

## Trigger Conditions

**USE this skill when:**
- User sends a URL (x.com, github.com, any domain)
- User pastes article text or tweet content
- User says "analyze this", "evaluate this", "what do you think about this"
- User forwards content from Telegram or any messaging surface
- User shares something and asks about strategic value

**DO NOT USE when:**
- User is asking a general question unrelated to external content
- User is asking about internal workspace files
- User explicitly says they don't want analysis

## Pipeline Steps

### Step 1: READ — Extract Content
1. If a URL is provided, read the full content (use `read_url_content` or browser)
2. If text is pasted, use it directly
3. If X/Twitter link fails to parse (common), search web for the tweet content

### Step 2: CLASSIFY — What Is This?
Assign **one primary category** and up to 2 secondary tags:

| Category | Description | Examples |
|----------|------------|---------|
| `infra` | Infrastructure / protocols / networking | Pilot Protocol, MCP, networking stacks |
| `strategy` | Routing / cost / architecture decisions | Model routing, multi-account, fallback chains |
| `skill` | Agent skills / tools / capabilities | OpenAI Skills, Skill design patterns |
| `theory` | Conceptual frameworks / mental models | Bayes, decision theory, learning loops |
| `tutorial` | How-to guides / learning material | Claude Code, OpenClaw tutorials |
| `product` | Tools / apps / services | LM Studio, new AI models, apps |
| `community` | OpenClaw ecosystem / discussions | Community posts, feature requests |
| `threat` | Risks / security / deprecation | API changes, breaking updates, security alerts |

### Step 3: ANALYZE — Strategic Value Assessment

For each piece of information, evaluate:

```markdown
## Strategic Assessment
- **What is it?** [One sentence]
- **What can it do for us?** [Specific capability/benefit]
- **What can we build with it?** [Concrete output/project]
- **Strategic value:** [🔴 Critical / 🟡 High / 🟢 Medium / ⚪ Low]
- **Competitive edge:** [What advantage over people who don't have this?]
- **Relation to active bottleneck:** [Does it relate to context overflow/token saving?]
```

Reference the current engineering bottleneck from `MEMORY.md` → "Active Engineering Bottleneck" section.

### Step 4: MAP — Relate to Existing Architecture

Check against the OpenClaw stack:
```
SOUL.md → PRINCIPLES.md → AGENTS.md (Identity Stack)
MEMORY.md (System State + Bottleneck)
TOOLS.md (Coprocessors: Codex, Antigravity, LM Studio)
Pilot Protocol (Context Separation Layer - P0)
```

Determine which layer this information impacts and note dependencies/synergies with existing components.

### Step 5: STORE — Write Obsidian Note

Create a note at:
```
/Volumes/T7 Shield/Obsidian_Vault/20_Intelligence/YYYYMMDD_AuthorOrSource_ShortTitle.md
```

Follow this template exactly:
```markdown
# [Title]

**Source:** [Link](URL)
**Date:** YYYY-MM-DD
**Category:** [Primary Category] / [Secondary Tags]
**Strategic Value:** [🔴/🟡/🟢/⚪] + one-line reason
**Relation to Active Bottleneck:** [Yes/No + how]

---

## Summary
[2-3 paragraphs of core content]

## Key Takeaways
[Numbered list of actionable insights]

## Impact on OpenClaw Architecture
[How this relates to our stack]

## Action Items
[What to do next, if anything]

---

**Keke's Note:** [Opinionated analysis in Keke's voice — direct, no-BS, relate to 阳哥's goals]
```

### Step 6: REMEMBER — Update Memory

1. **Always** append to today's daily log: `~/.openclaw/workspace/memory/YYYY-MM-DD.md`
2. **If strategic value is 🔴 Critical**: Also update `MEMORY.md` (Pending Work or Active Bottleneck)
3. **If it suggests a new principle**: Flag for potential `PRINCIPLES.md` update
4. **If it's a new tool/service**: Flag for potential `TOOLS.md` update

### Step 7: RESPOND — Summarize to User

Reply with a concise summary:
```
📥 已摄取: [Title]
📂 类别: [Category]
🎯 战略价值: [🔴/🟡/🟢/⚪] [One-line reason]
💾 已存档: Obsidian → 20_Intelligence/[filename]
📝 已记录: memory/YYYY-MM-DD.md
🔗 关联: [Which existing component it relates to]
⚡ 建议行动: [Next step, if any]
```

## Edge Cases

- **Multiple URLs in one message**: Process each separately, create separate Obsidian notes
- **Duplicate/similar content**: Check if similar note exists, merge or reference instead of duplicating
- **Non-English content**: Analyze in original language, write notes in Chinese (matching existing vault style)
- **Paywalled/inaccessible content**: Note as "content unavailable" and work with whatever user provided
- **User provides their own analysis**: Incorporate their judgment, don't overwrite — they know their system best

## Quality Checklist

Before completing, verify:
- [ ] Obsidian note created with correct filename format
- [ ] Daily memory log updated
- [ ] Source URL preserved in note
- [ ] Strategic value assessed against current bottleneck
- [ ] Keke's Note written with genuine analysis (not generic)
- [ ] User received confirmation summary

## [Additional Markdown]

### README.md

# OpenClaw Skill: Intelligence Ingestion

Auto-analyze URLs and external information for strategic value.

Pipeline: **READ -> CLASSIFY -> ANALYZE -> MAP -> STORE -> REMEMBER -> RESPOND**

## Why

Most users do not need more content. They need better filtering.
This skill turns noisy external information into structured, actionable intelligence.

## Quick Start

```bash
# 1) Install
openclaw skills install github:sarahmirrand001-oss/openclaw-skill-intelligence-ingestion

# 2) Trigger
Analyze this: https://example.com/article

# 3) Verify
# - Obsidian note created
# - memory/YYYY-MM-DD.md updated
# - response includes category + strategic value
```

## What It Produces

- Structured Obsidian note
- Daily memory log update
- Strategic value score (Critical/High/Medium/Low)
- Next action recommendation

## Main Files

- `SKILL.md`: skill behavior and 7-step pipeline
- `index.html`: public landing page for sharing
- `vercel.json`: static deployment config

## Deploy

This repo is static-site ready for Vercel.

```bash
vercel --prod
```



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "2233admin",
  "slug": "openclaw-skill-intelligence-ingestion",
  "displayName": "Openclaw Skill Intelligence Ingestion",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771842953611,
    "commit": "https://github.com/openclaw/skills/commit/db8a4d68311b0760099d21a5332e76b5664c151e"
  },
  "history": []
}
```

### index.html

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Intelligence Ingestion | OpenClaw Skill</title>
  <meta name="description" content="OpenClaw Skill: Auto-analyze URLs & external info for strategic value. 7-step pipeline for zero-loss intelligence ingestion." />
  <style>
    :root {
      --bg: #050506;
      --panel: #0d0f12;
      --line: #1f242b;
      --text: #f2f4f8;
      --muted: #8b95a3;
      --accent: #d4af37;
      --ok: #3ddc97;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "SF Pro Display", "Helvetica Neue", Arial, sans-serif;
      background: radial-gradient(1200px 600px at 80% -20%, #141821 0%, var(--bg) 55%);
      color: var(--text);
      line-height: 1.55;
    }
    .wrap { max-width: 980px; margin: 0 auto; padding: 36px 20px 48px; }
    .hero {
      border: 1px solid var(--line);
      background: linear-gradient(160deg, rgba(212,175,55,.08), rgba(255,255,255,.01));
      border-radius: 16px;
      padding: 28px;
    }
    .tag {
      display: inline-block;
      border: 1px solid var(--accent);
      color: var(--accent);
      border-radius: 999px;
      padding: 4px 10px;
      font-size: 12px;
      letter-spacing: .06em;
      text-transform: uppercase;
    }
    h1 { margin: 14px 0 10px; font-size: 34px; line-height: 1.15; }
    .sub { color: var(--muted); margin: 0; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 12px;
      margin-top: 16px;
    }
    .actions {
      display: flex;
      gap: 12px;
      margin-top: 18px;
      flex-wrap: wrap;
    }
    .cta {
      display: inline-block;
      padding: 12px 18px;
      border-radius: 12px;
      font-weight: 700;
      letter-spacing: .02em;
      border: 1px solid var(--accent);
      background: linear-gradient(135deg, #d4af37, #f2d472);
      color: #0b0b0b;
      box-shadow: 0 8px 24px rgba(212,175,55,.25);
      text-decoration: none;
    }
    .cta:hover { filter: brightness(1.05); }
    .ghost {
      display: inline-block;
      padding: 12px 16px;
      border-radius: 12px;
      border: 1px solid var(--line);
      background: #10141a;
      color: var(--text);
      text-decoration: none;
    }
    .card {
      border: 1px solid var(--line);
      border-radius: 12px;
      background: var(--panel);
      padding: 14px;
    }
    .k { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: .06em; }
    .v { font-size: 18px; margin-top: 4px; }
    .section { margin-top: 20px; border: 1px solid var(--line); border-radius: 12px; background: var(--panel); padding: 18px; }
    .pipeline { display: grid; gap: 10px; }
    .step { border: 1px solid #2a313b; border-radius: 10px; padding: 10px 12px; }
    .step b { color: var(--accent); }
    .ok { color: var(--ok); }
    a { color: var(--text); text-decoration: none; border-bottom: 1px dashed #425064; }
    code {
      background: #11161d;
      border: 1px solid #2a313b;
      color: #d7dee8;
      border-radius: 8px;
      padding: 2px 8px;
    }
    .quick {
      border: 1px solid #2b3440;
      border-radius: 10px;
      background: #0a0f15;
      padding: 12px;
      margin-top: 10px;
      overflow: auto;
    }
    .quick pre {
      margin: 0;
      white-space: pre-wrap;
      color: #d7dee8;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
      font-size: 13px;
    }
    .flow {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
    }
    @media (max-width: 760px) {
      .flow { grid-template-columns: 1fr; }
    }
    footer { margin-top: 18px; color: var(--muted); font-size: 13px; }
  </style>
</head>
<body>
  <main class="wrap">
    <section class="hero">
      <span class="tag">Black Panther Mode</span>
      <h1>Intelligence Ingestion</h1>
      <p class="sub">OpenClaw Skill for high-signal information filtering. Zero-loss pipeline for Telegram/macOS workflows.</p>
      <div class="actions">
        <a class="cta" href="#quick-start">Use Now (CLI)</a>
        <a class="ghost" href="https://github.com/sarahmirrand001-oss/openclaw-skill-intelligence-ingestion/blob/main/SKILL.md" target="_blank" rel="noopener noreferrer">Read SKILL.md</a>
      </div>
      <div class="grid">
        <div class="card"><div class="k">Pipeline</div><div class="v">7 Steps</div></div>
        <div class="card"><div class="k">Focus</div><div class="v">Signal > Noise</div></div>
        <div class="card"><div class="k">Output</div><div class="v">Obsidian + Memory</div></div>
        <div class="card"><div class="k">Mode</div><div class="v ok">CLI First</div></div>
      </div>
    </section>

    <section class="section">
      <h2 id="quick-start">Quick Start (3 Steps)</h2>
      <p>Copy the commands below. This is the fastest path from “I found it” to “it works”.</p>
      <div class="quick"><pre>1) Install skill
openclaw skills install github:sarahmirrand001-oss/openclaw-skill-intelligence-ingestion

2) Trigger with a URL
Analyze this: https://example.com/article

3) Verify output
- Obsidian note created
- memory/YYYY-MM-DD.md updated
- reply contains category + strategic value</pre></div>
    </section>

    <section class="section">
      <h2>What It Does</h2>
      <p>Automatically ingests URLs/articles/posts, scores strategic value, maps relevance to active bottlenecks, stores structured notes, and updates memory logs.</p>
      <div class="pipeline">
        <div class="step"><b>1. READ</b> — Extract content from URL/text</div>
        <div class="step"><b>2. CLASSIFY</b> — Assign category + tags</div>
        <div class="step"><b>3. ANALYZE</b> — Strategic value assessment</div>
        <div class="step"><b>4. MAP</b> — Connect to architecture layers</div>
        <div class="step"><b>5. STORE</b> — Write Obsidian intelligence note</div>
        <div class="step"><b>6. REMEMBER</b> — Update daily and global memory</div>
        <div class="step"><b>7. RESPOND</b> — Return concise operator summary</div>
      </div>
    </section>

    <section class="section">
      <h2>Input → Output</h2>
      <div class="flow">
        <div class="card">
          <div class="k">Input Example</div>
          <p><code>Analyze this: https://github.com/teoslayer/pilotprotocol</code></p>
        </div>
        <div class="card">
          <div class="k">Output Example</div>
          <p>Category: <code>infra</code><br/>Strategic Value: <code>🟡 High</code><br/>Saved to Obsidian + memory log.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <h2>Repository</h2>
      <p>Repository: <a href="https://github.com/sarahmirrand001-oss/openclaw-skill-intelligence-ingestion">openclaw-skill-intelligence-ingestion</a></p>
      <p>Skill spec: <code>SKILL.md</code></p>
      <p>Best for teams that need consistent, explainable information triage before decision-making.</p>
    </section>

    <footer>
      Built for pragmatic operators. No hype, no fluff, only strategic signal.
    </footer>
  </main>
</body>
</html>
```

### vercel.json

```json
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "cleanUrls": true,
  "trailingSlash": false
}
```

