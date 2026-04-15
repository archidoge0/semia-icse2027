---
name: knowledge-management
description: Organize and classify OpenClaw knowledge entries into local folders by content type (Research, Decision, Insight, Lesson, Pattern, Project, Reference, Tutorial).
homepage: https://github.com/ClaireAICodes/openclaw-skill-knowledge-management
metadata: { "openclaw": { "emoji": "📚", "requires": { "bins": ["km"] } } }
---

# Knowledge Management Skill (Local Storage)

Organize your OpenClaw memory files into a structured local knowledge base. Automatically parses `MEMORY.md` and daily memory files, classifies entries by content type, and stores each as a timestamped markdown file in the appropriate folder.

## Available Tools

### Core Commands
- `km sync [options]` - Sync memory entries to local files
- `km classify [options]` - Parse and classify without storing (JSON output)
- `km summarize [options]` - Generate index files for each content type
- `km cleanup [options]` - Remove orphaned files
- `km list_types` - List all available content types

## Setup

No API keys needed! The skill uses two locations:

- **Input Workspace**: Where `MEMORY.md` and `memory/` daily files are read from.
- **Output Directory**: Where organized folders (`Research/`, `Decision/`, etc.) are written.

Both are detected automatically:

### Input Workspace (source files)
1. `OPENCLAWORKSPACE` environment variable
2. `--workspace <path>` CLI argument
3. Current working directory (if it contains `MEMORY.md`)
4. Default: `~/.openclaw/workspace`

### Output Directory (organized files)
1. `--output-dir <path>` CLI argument (relative to workspace or absolute)
2. Default: `<workspace>/memory/KM`

The skill will create the output directory and all content-type folders automatically.

If you want to pre-create:
```bash
mkdir -p ~/.openclaw/workspace/memory/KM/{Research,Decision,Insight,Lesson,Pattern,Project,Reference,Tutorial}
```

## Usage Examples

### Default locations (input at workspace root, output in memory/KM)
```bash
# From any directory (workspace auto-detected)
km sync --days_back 7 --cleanup
```

### Custom input workspace and output directory
```bash
km sync --workspace /custom/input/workspace --output-dir /custom/output/KM --days_back 7
```

### Using environment variables
```bash
export OPENCLAWORKSPACE=/custom/input/workspace
km sync --output-dir /custom/output/KM --days_back 7
```

### Dry run (preview only)
```bash
km sync --dry_run --days_back 1
```

### Classify entries and export JSON
```bash
km classify --days_back 3 > entries.json
```

### Generate index files (default: output directory)
```bash
km summarize
# or specify different location
km summarize --output_dir ~/some/other/folder
```

### Preview orphan cleanup
```bash
km cleanup --dry_run
```

### List content types
```bash
km list_types
```

## Storage Structure

Assuming default configuration:
- Input workspace: `~/.openclaw/workspace`
- Output directory: `~/.openclaw/workspace/memory/KM`

```
~/.openclaw/workspace/
├── MEMORY.md                (source file - you edit this)
├── memory/                  (daily memory files)
│   ├── 2025-02-11.md
│   ├── 2025-02-12.md
│   └── ...
└── memory/KM/               (organized output by the skill)
    ├── local-sync-state.json
    ├── local-sync-log.md
    ├── Research/
    │   ├── 20260215T1448_Title_Here_HASH.md
    │   └── ...
    ├── Decision/
    ├── Insight/
    ├── Lesson/
    ├── Pattern/
    ├── Project/
    ├── Reference/
    ├── Tutorial/
    ├── Research_Index.md
    ├── Decision_Index.md
    └── ... (other index files)
```

### File Naming

Format: `YYYYMMDDTHHMM_Title_With_Underscores_8CHARHASH.md`

The 8-character content hash suffix prevents filename collisions when titles are identical but content differs.

### File Content (YAML Frontmatter)

```markdown
---
title: "Protocol Name"
content_type: "Research"
domain: "OpenClaw"
certainty: "Verified"
impact: "Medium"
confidence_score: 8
tags: ["AI", "Automation"]
source: "MEMORY.md"
source_file: "MEMORY.md"
date: "2026-02-11"
content_hash: "e4b30e75d0f5a662"
---

Entry body content starts here...
```

## How It Works

1. Parses `MEMORY.md` and recent daily `memory/*.md` files
2. Classifies each entry (content type, domain, certainty, impact, tags, confidence)
3. Computes content hash for deduplication
4. Checks sync state (`memory/local-sync-state.json`) to skip already synced entries
5. Writes to appropriate folder with timestamp + hash filename
6. Updates state mapping (hash → filepath)
7. Optional cleanup removes files not in state

## Classification Logic

- **Content Type:** Keyword matching (Research, Lesson, Decision, Pattern, Tutorial, Reference, Insight)
- **Domain:** Contextual inference (AI Models, OpenClaw, Cost, Trading, etc.)
- **Certainty:** Based on language (Verified, Likely, Speculative, Opinion)
- **Impact:** Importance indicators (High, Medium, Low, Negligible)
- **Tags:** Auto-extracted from predefined keyword map
- **Confidence Score:** 1–10 heuristic (source credibility, length, data mentions)

Customize by editing the `EntryClassifier` class in `index-local.js`.

## State Management

`memory/local-sync-state.json` maps content hashes to file paths:

```json
{
  "e4b30e75d0f5a662": "/path/to/Research/202602151440_Title_e4b30e75.md"
}
```

This enables idempotent syncs and fast duplicate detection.

**Do not edit manually** unless recovering from corruption.

## Cron Integration

Automate daily syncs:

```bash
openclaw cron add \
  --name "Daily Knowledge Sync" \
  --cron "0 5 * * *" \
  --tz "Asia/Singapore" \
  --session isolated \
  --message "km sync --days_back 7"
```

Note: By default, the skill reads `MEMORY.md` from `~/.openclaw/workspace` and writes organized files to `~/.openclaw/workspace/memory/KM`. Use `--workspace` or `--output-dir` to customize these locations.

## Troubleshooting

**"km: command not found"**
- Run `npm link` in the skill directory, or add `~/workspace/bin` to PATH.

**No entries found**
- Ensure `MEMORY.md` uses `##` section headers and `###` entry titles within recognized sections.

**Files not created**
- Check write permissions; run with `--verbose`.

**Old entries not syncing**
- They may already be in state. Clear `memory/KM/local-sync-state.json` to force re-sync (caution: may duplicate files).

**Duplicate files**
- Run `km cleanup` to remove orphans, then `km sync` to create missing files.

---

**Version:** 2.0.0
**Changed:** 2026-02-15 — Switched from Notion to local storage, added hash suffixes for uniqueness.
**Author:** Claire (OpenClaw Agent)
**License:** MIT

## [Additional Markdown]

### README.md

# Knowledge Management Skill (Local Storage)

Organize your OpenClaw memory files into a structured local knowledge base. Automatically parses `MEMORY.md` and daily memory files, classifies entries by content type, and stores each as a timestamped markdown file in the appropriate folder.

## Setup

No API keys needed! Just ensure your workspace structure exists:

```bash
mkdir -p ~/.openclaw/workspace/{Research,Decision,Insight,Lesson,Pattern,Project,Reference,Tutorial}
```

The skill will create folders automatically if missing.

## Tools

### `km sync`
Extract and store knowledge entries as markdown files.

**Options:**
- `--days_back <num>` (default: 7) — Include N days of daily files
- `--dry_run` — Preview without creating files
- `--limit <num>` — Max entries to process
- `--cleanup` — Delete orphan files (files in folders but not tracked in state)
- `--verbose` — Detailed logs

**Example:**
```bash
km sync --days_back 14 --dry_run
km sync --days_back 7 --cleanup
```

### `km classify`
Parse and classify entries without storing. Outputs JSON with full metadata.

**Options:**
- `--days_back <num>` (default: 0) — 0 = only MEMORY.md, otherwise include daily files

**Example:**
```bash
km classify --days_back 3 > entries.json
```

### `km summarize`
Create index files listing all entries in each content type folder.

**Options:**
- `--output_dir <path>` — Where to write index files (default: workspace root)

**Example:**
```bash
km summarize --output_dir ~/.openclaw/workspace
```

### `km cleanup`
Remove orphaned files (files in content folders that are not tracked in the sync state).

**Options:**
- `--dry_run` — Preview what would be deleted

**Example:**
```bash
km cleanup --dry_run
km cleanup
```

### `km list_types`
List all available content types and their descriptions.

**Example:**
```bash
km list_types
```

## Storage Structure

```
~/.openclaw/workspace/
├── Research/
│   ├── 20260215T1448_OpenClaw_Optimization_Findings_e4b30e75.md
│   └── 20260215T1448_Benchmark_Results_9de25742.md
├── Decision/
│   └── 20260215T1448_Multi_Agent_Architecture_Choice_8fb1b6ab.md
├── Insight/
│   └── 20260215T1448_Cost_Savings_Realization_3c76995.md
├── Lesson/
│   └── 20260215T1448_Security_Misconfiguration_Fix_401aa1e.md
├── Pattern/
│   └── 20260215T1448_Workflow_Automation_Trend_e73f2a4.md
├── Project/
│   └── 20260215T1448_NFT_Liquidity_Skill_Plan_9349f18.md
├── Reference/
│   └── 20260215T1448_OpenClaw_API_Cheatsheet_a70f85d.md
├── Tutorial/
│   └── 20260215T1448_Setup_Automated_Backups_Guide_7a41f8e.md
├── MEMORY.md
├── memory/
│   ├── 2026-02-15.md
│   ├── 2026-02-14.md
│   └── local-sync-state.json   (tracks content_hash → filepath)
└── Research_Index.md
    Decision_Index.md
    Insight_Index.md
    ... (other index files)
```

### Workflow Diagram

```mermaid
flowchart LR
    A[MEMORY.md<br/>Daily memory/*.md] --> B[EntryClassifier<br/>Parse & Classify]
    B --> C{Check State<br/>local-sync-state.json}
    C -->|Already synced| D[Skip]
    C -->|New entry| E[Write .md file<br/>timestamp_title_hash.md]
    E --> F[Update State<br/>content_hash → filepath]
    F --> G[Index Generation<br/>*_Index.md]
    G --> H[Organized Knowledge Base]
```

The diagram shows the complete sync pipeline from source memory files to the final organized folder structure with indexes.

### File Naming

Each entry gets a timestamp prefix with a content hash suffix:
```
YYYYMMDDTHHMM_Title_With_Underscores_HASH.md
```
Example: `202602151440_GitHub_Documentation_Standardization_Protocol_e4b30e75.md`

- Timestamp: `20260215T1440` (compact, sortable)
- Title is sanitized (invalid filesystem chars → `_`, spaces → `_`)
- 8-character content hash suffix prevents collisions when titles are identical
- Ensures chronological sorting while preserving distinct entries

### File Content

Each `.md` file uses YAML frontmatter for metadata:

```markdown
---
title: "GitHub Documentation Standardization Protocol"
content_type: "Research"
domain: "OpenClaw"
certainty: "Verified"
impact: "Medium"
confidence_score: 8
tags: ["AI", "Benchmark", "Automation"]
source: "MEMORY.md"
source_file: "MEMORY.md"
date: "2026-02-11"
content_hash: "e4b30e75d0f5a662"
---

Body content starts here...
```

## How It Works

1. **Parse** `MEMORY.md` and recent daily `memory/*.md` files
2. **Classify** each entry: content type, domain, certainty, impact, confidence score, tags
3. **Deduplicate** using content hash (MD5 of title+date+body_snippet)
4. **Check state** — skip already-synced entries
5. **Write file** to appropriate folder with timestamp + hash filename
6. **Update state** — record content_hash → filepath mapping
7. **Cleanup** (optional) — delete files no longer in sync state

## Classification Logic

- **Content Type:** Determined by keywords in title/body (Research, Lesson, Decision, Pattern, Tutorial, Reference, Insight)
- **Domain:** AI Models, OpenClaw, Cost Optimization, Trading, Learning, Process, General
- **Certainty:** Verified, Likely, Speculative, Opinion (based on phrasing)
- **Impact:** High, Medium, Low, Negligible (based on importance indicators)
- **Tags:** Auto-extracted from keyword map (AI, Automation, Cost, OpenRouter, etc.)
- **Confidence Score:** 1-10 based on source, length, data mentions

Customize these in the `EntryClassifier` class in `index-local.js`.

## State Management

The sync state (`memory/local-sync-state.json`) tracks which entries have been exported:

```json
{
  "e4b30e75d0f5a662": "/home/ubuntu/.openclaw/workspace/Research/202602151440_GitHub_Documentation_Standardization_Protocol_e4b30e75.md",
  "a70f85d63fa7f842": "/home/ubuntu/.openclaw/workspace/Reference/202602151440_GitHub_Collaborator_Access_Policy_a70f85d.md"
}
```

This enables:
- Idempotent syncs (no duplicates)
- Fast check before writing
- Easy cleanup of orphaned files

**Do not edit this file manually** unless you know what you're doing.

## Troubleshooting

**"Unknown tool" or "km: command not found"**
- Ensure `~/workspace/bin` is in your PATH, or call via full path: `/home/ubuntu/.openclaw/workspace/bin/km`
- Run `npm link` in the skill directory to register globally

**No entries found**
- Check your `MEMORY.md` structure: must have `##` section headers, then `###` entry titles under recognized sections
- Recognized sections: Research, Lesson, Decision, Pattern, Tutorial, Reference, Insight, etc.

**Files not created**
- Check write permissions on workspace folders
- Run with `--verbose` to see detailed logs
- Use `--dry_run` to see what would happen without writing

**Old entries not syncing**
- They may already be in sync state. Clear `memory/local-sync-state.json` to force full re-sync (will recreate all files with new timestamps)
- Better: Use `--dry_run` first to see skip messages

**Duplicate files with same name**
- This was a known issue (pre-Feb 15 14:50). Re-sync with `--cleanup` to regenerate with hash suffixes.

## Cron Integration

Automate regular syncs to keep your local knowledge base current.

**Via OpenClaw cron:**
```bash
openclaw cron add \
  --name "Local Knowledge Sync" \
  --expr "0 */6 * * *" \
  --sessionTarget isolated \
  --payload '{"kind":"agentTurn","message":"km sync --days_back 7 --cleanup"}'
```

**Via system crontab:**
```bash
0 */6 * * * export WORKSPACE=/home/ubuntu/.openclaw/workspace && /home/ubuntu/.openclaw/workspace/bin/km sync --days_back 7 --cleanup
```

---

**Version:** 2.0.0
**Changed:** 2026-02-15 — Switched from Notion to local file storage, added hash suffixes for filename uniqueness
**Author:** Claire (OpenClaw Agent)
**License:** MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "claireaicodes",
  "slug": "knowledge-management",
  "displayName": "Knowledge Management",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771999153373,
    "commit": "https://github.com/openclaw/skills/commit/0cb22bfa8de2eb3fcaa7371f9a09874f12cbd2c6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771390666328,
      "commit": "https://github.com/openclaw/skills/commit/a452767727c014842b29b0d4a46fffb0bf480714"
    }
  ]
}
```

### index-local.js

```javascript
#!/usr/bin/env node
/**
 * Knowledge Management Skill — Local Storage Mode
 * Parses memory files, classifies entries, and stores them as .md files in type folders.
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// ============ CONFIGURATION ============
function resolveWorkspace() {
  // Priority 1: CLI argument (explicit override)
  const workspaceArgIdx = process.argv.indexOf('--workspace');
  if (workspaceArgIdx !== -1 && workspaceArgIdx + 1 < process.argv.length) {
    return path.resolve(process.argv[workspaceArgIdx + 1]);
  }

  // Priority 2: Environment variable
  if (process.env.OPENCLAW_WORKSPACE) {
    return path.resolve(process.env.OPENCLAW_WORKSPACE);
  }

  // Priority 3: Current directory IF it looks like a workspace (contains MEMORY.md or memory/)
  const cwd = process.cwd();
  if (cwd) {
    try {
      if (fs.existsSync(path.join(cwd, 'MEMORY.md')) || fs.existsSync(path.join(cwd, 'memory'))) {
        return cwd;
      }
    } catch (e) {
      // ignore and fall through
    }
  }

  // Priority 4: Hardcoded default (maintains backward compatibility for cron)
  return path.resolve('/home/ubuntu/.openclaw/workspace');
}

const WORKSPACE = resolveWorkspace();
const MEMORY_DIR = path.join(WORKSPACE, 'memory');
const MEMORY_FILE = path.join(WORKSPACE, 'MEMORY.md');

// Determine output directory for organized KM files (default: workspace/memory/KM)
function resolveOutputDir() {
  // CLI override: --output-dir <path>
  const outArgIdx = process.argv.indexOf('--output-dir');
  if (outArgIdx !== -1 && outArgIdx + 1 < process.argv.length) {
    const outPath = process.argv[outArgIdx + 1];
    return path.isAbsolute(outPath) ? outPath : path.resolve(WORKSPACE, outPath);
  }
  // Default: memory/KM inside workspace
  return path.join(WORKSPACE, 'memory', 'KM');
}

const OUTPUT_DIR = resolveOutputDir();
const STATE_FILE = path.join(OUTPUT_DIR, 'local-sync-state.json');
const SYNC_LOG = path.join(OUTPUT_DIR, 'local-sync-log.md');

// Content type folders (relative to workspace)
const CONTENT_TYPES = ['Research', 'Decision', 'Insight', 'Lesson', 'Pattern', 'Project', 'Reference', 'Tutorial'];

// ============ LOGGING ============
function log(level, message) {
  const timestamp = new Date().toISOString().replace('T', ' ').substring(0, 19) + ' UTC';
  console.log(`[${level}] ${timestamp} - ${message}`);
}

function info(msg) { log('INFO', msg); }
function error(msg) { log('ERROR', msg); }
function warning(msg) { log('WARN', msg); }
function debug(msg) { if (process.argv.includes('--verbose')) log('DEBUG', msg); }

// ============ MEMORY PARSER (unchanged) ============
class MemoryParser {
  constructor(workspace) {
    this.workspace = workspace;
    this.memoryDir = path.join(workspace, 'memory');
  }

  parseMemoryFile() {
    const entries = [];
    if (!fs.existsSync(MEMORY_FILE)) {
      warning(`MEMORY.md not found`);
      return entries;
    }

    const content = fs.readFileSync(MEMORY_FILE, 'utf-8');
    const lines = content.split('\n');

    let currentSection = null;
    let currentEntry = null;
    let entryBuffer = [];

    for (const line of lines) {
      if (line.startsWith('## ')) {
        if (currentEntry && entryBuffer.length) {
          currentEntry.body = entryBuffer.join('\n').trim();
          entries.push(currentEntry);
          entryBuffer = [];
        }

        const sectionTitle = line.slice(3).trim();
        if (['Standard', 'Protocol', 'Lesson', 'Framework', 'Decision', 'Insight', 'Pattern', 'Research'].some(kw => sectionTitle.includes(kw))) {
          currentSection = sectionTitle;
        } else {
          currentSection = null;
        }
        continue;
      }

      if (line.startsWith('### ') && currentSection) {
        if (currentEntry && entryBuffer.length) {
          currentEntry.body = entryBuffer.join('\n').trim();
          entries.push(currentEntry);
          entryBuffer = [];
        }

        const entryTitle = line.slice(4).trim();
        currentEntry = {
          title: entryTitle,
          source: 'MEMORY.md',
          section: currentSection,
          file: 'MEMORY.md'
        };
        continue;
      }

      if (currentEntry !== null) {
        entryBuffer.push(line);
      }
    }

    if (currentEntry && entryBuffer.length) {
      currentEntry.body = entryBuffer.join('\n').trim();
      entries.push(currentEntry);
    }

    info(`Parsed ${entries.length} entries from MEMORY.md`);
    return entries;
  }

  parseDailyFiles(daysBack = 7) {
    const entries = [];
    const today = new Date().toDateString();

    for (let i = 0; i < daysBack; i++) {
      const date = new Date();
      date.setDate(date.getDate() - i);
      const dateStr = date.toISOString().split('T')[0];
      const filePath = path.join(this.memoryDir, `${dateStr}.md`);

      if (!fs.existsSync(filePath)) continue;

      const content = fs.readFileSync(filePath, 'utf-8');
      const lines = content.split('\n');

      let currentSection = null;
      let currentEntry = null;
      let entryBuffer = [];

      for (const line of lines) {
        if (line.startsWith('## ')) {
          if (currentEntry && entryBuffer.length) {
            currentEntry.body = entryBuffer.join('\n').trim();
            entries.push(currentEntry);
            entryBuffer = [];
          }

          const sectionTitle = line.slice(3).trim();
          if (['research', 'finding', 'lesson', 'decision', 'insight', 'pattern', 'key takeaway', 'benchmark'].some(kw => sectionTitle.toLowerCase().includes(kw))) {
            currentSection = sectionTitle;
          } else {
            currentSection = null;
          }
          continue;
        }

        if (line.startsWith('### ') && currentSection) {
          if (currentEntry && entryBuffer.length) {
            currentEntry.body = entryBuffer.join('\n').trim();
            entries.push(currentEntry);
            entryBuffer = [];
          }

          const entryTitle = line.slice(4).trim();
          currentEntry = {
            title: entryTitle,
            source: 'daily',
            file: `${dateStr}.md`,
            date: dateStr,
            section: currentSection
          };
          continue;
        }

        if (currentEntry !== null) {
          entryBuffer.push(line);
        }
      }

      if (currentEntry && entryBuffer.length) {
        currentEntry.body = entryBuffer.join('\n').trim();
        entries.push(currentEntry);
      }
    }

    info(`Parsed ${entries.length} entries from daily files (last ${daysBack} days)`);
    return entries;
  }

  extractAllEntries(daysBack = 7) {
    const allEntries = [...this.parseMemoryFile(), ...this.parseDailyFiles(daysBack)];

    // Deduplicate by content hash
    const seen = new Set();
    const uniqueEntries = [];
    for (const entry of allEntries) {
      const contentHash = crypto.createHash('md5').update(`${entry.title}|${entry.date || ''}|${(entry.body || '').slice(0, 200)}`).digest('hex').slice(0, 16);
      if (!seen.has(contentHash)) {
        seen.add(contentHash);
        entry.content_hash = contentHash;
        uniqueEntries.push(entry);
      }
    }

    info(`Total unique knowledge entries: ${uniqueEntries.length}`);
    return uniqueEntries;
  }
}

// ============ CLASSIFIER (unchanged) ============
class EntryClassifier {
  constructor() {
    this.TYPE_KEYWORDS = {
      'Research': ['research', 'benchmark', 'analysis', 'comparison', 'technical deep dive', 'performance', 'detailed breakdown'],
      'Lesson': ['lesson', 'learned', 'mistake', 'error', 'issue', 'problem', 'fixed', 'resolved', 'blocker'],
      'Decision': ['decision', 'choose', 'selected', 'opted', 'concluded', 'determined', 'agreed', 'strategy'],
      'Pattern': ['pattern', 'trend', 'recurring', 'common', 'usually', 'typically', 'observation'],
      'Tutorial': ['how to', 'tutorial', 'guide', 'step', 'instruction', 'walkthrough', 'setup', 'configure'],
      'Reference': ['reference', 'cheatsheet', 'spec', 'specification', 'documentation', 'api', 'quick reference'],
      'Insight': ['insight', 'realized', 'noticed', 'observed', 'thought', 'idea', 'aha', 'epiphany']
    };

    this.DOMAIN_KEYWORDS = {
      'AI Models': ['model', 'llm', 'gpt', 'claude', 'gemini', 'stepflash', 'deepseek', 'mimo', 'devstral', 'openrouter', 'free tier', 'notion'],
      'OpenClaw': ['openclaw', 'agent', 'workflow', 'skill', 'tool', 'automation', 'sync', 'database'],
      'Cost Optimization': ['cost', 'price', '$', 'budget', 'free', 'tier', 'routing', 'saving', 'optimization', 'value'],
      'Trading': ['trading', 'invest', 'stock', 'crypto', 'nft', 'web3', 'defi', 'bitcoin', 'ethereum'],
      'Learning': ['learn', 'study', 'japanese', 'language', 'course', 'tutorial', 'duolingo'],
      'Process': ['process', 'workflow', 'method', 'procedure', 'system', 'framework']
    };

    this.CERTAINTY_PHRASES = {
      'Verified': ['proven', 'confirmed', 'tested', 'verified', 'measured', 'data shows', 'benchmark result'],
      'Likely': ['likely', 'probably', 'most likely', 'seems', 'appears', 'suggest'],
      'Speculative': ['maybe', 'might', 'could', 'possibly', 'hypothesis', 'guess', 'uncertain'],
      'Opinion': ['i think', 'believe', 'feel', 'in my view', 'personally', 'prefer']
    };

    this.IMPACT_INDICATORS = {
      'High': ['critical', 'important', 'must', 'essential', 'key', 'major', 'significant', 'game changer'],
      'Medium': ['relevant', 'useful', 'helpful', 'worth', 'good', 'beneficial'],
      'Low': ['minor', 'small', 'slight', 'marginal', 'nice to have'],
      'Negligible': ['negligible', 'tiny', 'minimal', 'barely', 'insignificant']
    };
  }

  classifyType(title, body) {
    const text = (title + ' ' + body).toLowerCase();
    for (const [ctype, keywords] of Object.entries(this.TYPE_KEYWORDS)) {
      if (keywords.some(kw => text.includes(kw))) return ctype;
    }
    return 'Insight';
  }

  classifyDomain(title, body) {
    const text = (title + ' ' + body).toLowerCase();
    for (const [domain, keywords] of Object.entries(this.DOMAIN_KEYWORDS)) {
      if (keywords.some(kw => text.includes(kw))) return domain;
    }
    return 'General';
  }

  classifyCertainty(body) {
    const text = body.toLowerCase();
    for (const [certainty, phrases] of Object.entries(this.CERTAINTY_PHRASES)) {
      if (phrases.some(phrase => text.includes(phrase))) return certainty;
    }
    return 'Verified';
  }

  classifyImpact(title, body) {
    const text = (title + ' ' + body).toLowerCase();
    for (const [impact, indicators] of Object.entries(this.IMPACT_INDICATORS)) {
      if (indicators.some(ind => text.includes(ind))) return impact;
    }
    return 'Medium';
  }

  extractTags(title, body, section) {
    const tags = [];
    const text = (title + ' ' + body + ' ' + section).toLowerCase();

    const keywordMap = {
      'AI': ['ai', 'artificial intelligence', 'ml', 'machine learning', 'model'],
      'OpenRouter': ['openrouter', 'router', 'provider', 'stepfun', 'moonshot', 'xiaomi', 'mistral'],
      'FreeTier': ['free', 'free tier', 'no cost'],
      'Benchmark': ['benchmark', 'test', 'score', 'performance', 'swe-bench', 'aime'],
      'Cost': ['cost', 'price', '$', 'pricing', 'budget', 'optimization'],
      'Automation': ['automation', 'auto', 'script', 'workflow', 'agent', 'tool'],
      'Coding': ['code', 'programming', 'development', 'swe', 'coding'],
      'Notion': ['notion', 'database', 'knowledge base', 'sync'],
      'Decision': ['decision', 'choose', 'selected', 'strategy']
    };

    for (const [tag, words] of Object.entries(keywordMap)) {
      if (words.some(w => text.includes(w))) tags.push(tag);
    }

    return [...new Set(tags)].slice(0, 7);
  }

  estimateConfidence(title, body, source) {
    let score = 7;
    if (source === 'MEMORY.md') score += 1;
    if ((body || '').length > 500) score += 1;
    if (['data', 'benchmark', 'measured', 'tested'].some(w => (body || '').toLowerCase().includes(w))) score += 1;
    return Math.min(10, Math.max(1, score));
  }

  classify(entry) {
    const { title, body } = entry;
    const meta = {
      content_type: this.classifyType(title, body),
      domain: this.classifyDomain(title, body),
      certainty: this.classifyCertainty(body),
      impact: this.classifyImpact(title, body),
      confidence_score: this.estimateConfidence(title, body, entry.source),
      tags: this.extractTags(title, body, entry.section || ''),
      source: entry.source || 'Manual'
    };
    entry.metadata = meta;
    return entry;
  }
}

// ============ LOCAL STORAGE MANAGER ============
class LocalStorageManager {
  constructor(workspace) {
    this.workspace = workspace;
    this.state = this.loadState();
  }

  loadState() {
    try {
      if (fs.existsSync(STATE_FILE)) {
        return JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
      }
    } catch (e) {
      warning(`Failed to load state: ${e.message}`);
    }
    return {};
  }

  saveState() {
    try {
      fs.mkdirSync(MEMORY_DIR, { recursive: true });
      fs.writeFileSync(STATE_FILE, JSON.stringify(this.state, null, 2));
    } catch (e) {
      error(`Failed to save state: ${e.message}`);
    }
  }

  logAction(action, details) {
    const timestamp = new Date().toISOString().replace('T', ' ').substring(0, 19) + ' UTC';
    const logEntry = `- ${timestamp}: ${action} - ${details}\n`;
    fs.mkdirSync(MEMORY_DIR, { recursive: true });
    fs.appendFileSync(SYNC_LOG, logEntry);
    info(`${action}: ${details}`);
  }

  // Sanitize filename: remove invalid chars, limit length, replace spaces
  sanitizeFilename(name) {
    return name
      .replace(/[<>:"/\\|?*\x00-\x1F]/g, '_')  // Replace invalid filesystem chars
      .replace(/\s+/g, '_')                     // Replace spaces with underscores
      .substring(0, 100);                       // Limit length
  }

  // Create timestamp prefix: YYYYMMDDTHHMM
  timestampPrefix() {
    const now = new Date();
    return now.toISOString().slice(0, 16).replace(/[-:T]/g, '');
  }

  // Build markdown file content
  buildMarkdown(entry) {
    const { title, body, source, file, date, section, content_hash, metadata } = entry;
    const { content_type, domain, certainty, impact, confidence_score, tags, source: meta_source } = metadata;

    // YAML frontmatter style metadata block
    const metaBlock = `---
title: "${title}"
content_type: "${content_type}"
domain: "${domain}"
certainty: "${certainty}"
impact: "${impact}"
confidence_score: ${confidence_score}
tags: [${tags.map(t => `"${t}"`).join(', ')}]
source: "${meta_source}"
source_file: "${file || 'unknown'}"
date: "${date || new Date().toISOString().split('T')[0]}"
content_hash: "${content_hash}"
---

`;

    return metaBlock + body;
  }

  storeEntry(entry, dryRun = false) {
    // Classify entry if not already classified
    const processedEntry = entry.metadata ? entry : this.ensureMetadata(entry);
    const meta = processedEntry.metadata;
    const content_hash = processedEntry.content_hash;

    // Check if already synced
    if (this.state[content_hash]) {
      const existingPath = this.state[content_hash];
      info(`SKIP (already synced): ${processedEntry.title} -> ${existingPath}`);
      return existingPath;
    }

    // Determine target folder (create if missing)
    const folderName = meta.content_type;
    const folderPath = path.join(this.workspace, folderName);
    if (!fs.existsSync(folderPath)) {
      fs.mkdirSync(folderPath, { recursive: true });
      info(`Created folder: ${folderPath}`);
    }

    // Build filename: timestamp + title + content_hash prefix to avoid collisions
    const ts = this.timestampPrefix();
    const safeTitle = this.sanitizeFilename(processedEntry.title);
    const hashPrefix = processedEntry.content_hash.slice(0, 8); // first 8 chars of hash
    const filename = `${ts}_${safeTitle}_${hashPrefix}.md`;
    const filepath = path.join(folderPath, filename);

    if (dryRun) {
      this.logAction('DRY-RUN', `Would create: ${filename} (${meta.content_type})`);
      info(`  Title: ${processedEntry.title}`);
      info(`  Domain: ${meta.domain}, Confidence: ${meta.confidence_score}, Impact: ${meta.impact}`);
      info(`  Tags: ${meta.tags.join(', ')}`);
      info(`  Body length: ${(processedEntry.body || '').length}`);
      return null;
    }

    // Write file
    const content = this.buildMarkdown(processedEntry);
    fs.writeFileSync(filepath, content, 'utf-8');
    this.logAction('CREATED', `${filename} (${meta.content_type})`);

    // Update state
    this.state[content_hash] = filepath;
    this.saveState();

    return filepath;
  }

  ensureMetadata(entry) {
    if (!entry.metadata) {
      // Should have been classified already, but safeguard
      const classifier = new EntryClassifier();
      entry = classifier.classify(entry);
    }
    return entry;
  }

  cleanupOrphans(dryRun = false) {
    info('Scanning for orphan files...');

    // Build set of all files under content type folders
    const allFiles = new Set();
    for (const ct of CONTENT_TYPES) {
      const folder = path.join(this.workspace, ct);
      if (fs.existsSync(folder)) {
        const files = fs.readdirSync(folder).filter(f => f.endsWith('.md'));
        for (const f of files) {
          allFiles.add(path.join(folder, f));
        }
      }
    }

    // Files tracked in state
    const trackedFiles = new Set(Object.values(this.state));

    // Orphans = files on disk not in state
    const orphanFiles = [...allFiles].filter(f => !trackedFiles.has(f));

    info(`Found ${allFiles.size} knowledge files on disk`);
    info(`State tracks ${trackedFiles.size} files`);
    info(`Found ${orphanFiles.length} orphan files to archive`);

    if (dryRun) {
      info('DRY-RUN: would delete these files:');
      for (const f of orphanFiles) info(`  - ${f}`);
      return;
    }

    for (const f of orphanFiles) {
      try {
        fs.unlinkSync(f);
        this.logAction('ARCHIVED_ORPHAN', `deleted ${f}`);
      } catch (e) {
        error(`Error deleting ${f}: ${e}`);
        this.logAction('ARCHIVE_ERROR', `file ${f}: ${e.message}`);
      }
    }
  }

  /**
   * Generate index files for each content type folder.
   * Each index lists all entry files with metadata and links.
   */
  generateIndex(outputDir = null) {
    const targetDir = outputDir || this.workspace;
    info(`Generating index files in ${targetDir}`);

    // Ensure target directory exists
    fs.mkdirSync(targetDir, { recursive: true });

    // For each content type, create an index
    for (const ct of CONTENT_TYPES) {
      const folderPath = path.join(this.workspace, ct);
      if (!fs.existsSync(folderPath)) {
        debug(`Skipping ${ct}: folder not found`);
        continue;
      }

      const files = fs.readdirSync(folderPath)
        .filter(f => f.endsWith('.md'))
        .sort((a, b) => {
          // Sort by timestamp prefix (filename starts with YYYYMMDDTHHMM)
          return a.localeCompare(b);
        });

      if (files.length === 0) {
        debug(`Skipping ${ct}: no markdown files`);
        continue;
      }

      // Build index content
      let content = `# ${ct} Knowledge Index\n\n`;
      content += `**Generated:** ${new Date().toISOString().replace('T', ' ').substring(0, 19)} UTC\n`;
      content += `**Total Entries:** ${files.length}\n\n`;
      content += `---\n\n`;
      content += `## Entries\n\n`;
      content += `| File | Title | Domain | Confidence | Impact | Tags |\n`;
      content += `|------|-------|--------|------------|--------|------|\n`;

      for (const file of files) {
        const filepath = path.join(folderPath, file);
        let entryData = { title: file, domain: '-', confidence: '-', impact: '-', tags: '-' };

        try {
          const contentText = fs.readFileSync(filepath, 'utf-8');
          // Parse YAML frontmatter
          const frontmatterMatch = contentText.match(/^---\n([\s\S]*?)\n---/);
          if (frontmatterMatch) {
            const fm = frontmatterMatch[1];
            const titleMatch = fm.match(/^title:\s*"([^"]+)"/m);
            const domainMatch = fm.match(/^domain:\s*"([^"]+)"/m);
            const confidenceMatch = fm.match(/^confidence_score:\s*(\d+)/m);
            const impactMatch = fm.match(/^impact:\s*"([^"]+)"/m);
            const tagsMatch = fm.match(/^tags:\s*\[([\s\S]*?)\]/m);

            if (titleMatch) entryData.title = titleMatch[1];
            if (domainMatch) entryData.domain = domainMatch[1];
            if (confidenceMatch) entryData.confidence = confidenceMatch[1];
            if (impactMatch) entryData.impact = impactMatch[1];
            if (tagsMatch) {
              try {
                const tagsArray = eval(`[${tagsMatch[1]}]`); // Safe since we control the format
                entryData.tags = tagsArray.join(', ');
              } catch (e) {
                entryData.tags = tagsMatch[1];
              }
            }
          }
        } catch (e) {
          // Use filename if can't parse
        }

        // Create relative link from workspace
        const relPath = path.relative(this.workspace, filepath);
        content += `| [${file}](${relPath}) | ${entryData.title} | ${entryData.domain} | ${entryData.confidence} | ${entryData.impact} | ${entryData.tags} |\n`;
      }

      content += `\n---\n\n*Last updated: ${new Date().toISOString().replace('T', ' ').substring(0, 19)} UTC*\n`;

      // Write index file
      const indexFilename = `${ct}_Index.md`;
      const indexPath = path.join(targetDir, indexFilename);
      fs.writeFileSync(indexPath, content, 'utf-8');
      info(`Created index: ${indexFilename} (${files.length} entries)`);
    }

    info('Index generation complete!');
  }
}

// ============ MAIN ORCHESTRATOR ============
class LocalOrchestrator {
  constructor(parser, classifier, storage) {
    this.parser = parser;
    this.classifier = classifier;
    this.storage = storage;
  }

  sync(daysBack = 7, dryRun = false, limit = null, cleanup = false) {
    info('='.repeat(60));
    info(`Starting local sync: days_back=${daysBack}, dry_run=${dryRun}, limit=${limit || 'none'}, cleanup=${cleanup}`);
    info('='.repeat(60));

    const entries = this.parser.extractAllEntries(daysBack);
    const entriesToProcess = limit ? entries.slice(0, limit) : entries;

    info(`Processing ${entriesToProcess.length} entries...`);

    const stats = { created: 0, updated: 0, failed: 0 };
    for (let i = 0; i < entriesToProcess.length; i++) {
      const entry = entriesToProcess[i];
      info(`[${i + 1}/${entriesToProcess.length}] Processing: ${entry.title || 'Unknown'}`);
      try {
        // Classify if not yet
        const processedEntry = entry.metadata ? entry : this.classifier.classify(entry);
        const filepath = this.storage.storeEntry(processedEntry, dryRun);
        if (filepath) {
          stats.created++;
        } else {
          stats.failed++;
        }
      } catch (e) {
        error(`Error processing entry: ${e.message}`);
        stats.failed++;
      }
    }

    if (cleanup && !dryRun) {
      this.storage.cleanupOrphans(false);
    } else if (cleanup && dryRun) {
      this.storage.cleanupOrphans(true);
    }

    info('='.repeat(60));
    info('Sync completed!');
    info(`  Created: ${stats.created}`);
    info(`  Updated: ${stats.updated}`);
    info(`  Failed:  ${stats.failed}`);
    info('='.repeat(60));
  }
}

// ============ MAIN ============
function main() {
  const args = parseArgs(process.argv.slice(2));

  if (args.verbose) {
    // verbose logging enabled via log function check
  }

  // Initialize components
  const parser = new MemoryParser(WORKSPACE);
  const classifier = new EntryClassifier();
  const storage = new LocalStorageManager(OUTPUT_DIR);
  const orchestrator = new LocalOrchestrator(parser, classifier, storage);

  switch (args.tool) {
    case 'sync':
      orchestrator.sync(
        args.days_back || 7,
        args.dry_run || false,
        args.limit || null,
        args.cleanup || false
      );
      return { success: true };

    case 'classify':
      const entries = parser.extractAllEntries(args.days_back || 0);
      const classified = entries.map(e => classifier.classify(e));
      console.log(JSON.stringify(classified, null, 2));
      return { success: true, count: classified.length };

    case 'list_types':
      console.log(`Available content types: ${CONTENT_TYPES.join(', ')}`);
      return { success: true };

    case 'cleanup':
      const dryRunCleanup = args.dry_run || false;
      storage.cleanupOrphans(dryRunCleanup);
      return { success: true };

    case 'summarize':
      const outputDir = args.output_dir || OUTPUT_DIR;
      storage.generateIndex(outputDir);
      return { success: true };

    case 'query':
      return { success: true, message: 'Query not yet implemented' };

    default:
      // If no tool specified or unknown, show help
      if (!args.tool) {
        console.log(`
Knowledge Management Skill (Local Storage)
Usage: km <tool> [options]

Input Workspace (where MEMORY.md and memory/ live) - detected automatically:
  1. OPENCLAWORKSPACE environment variable
  2. --workspace <path> CLI argument
  3. Current working directory (pwd) - 'cd /path/to/workspace && km ...'
  4. Default: ~/.openclaw/workspace

Output Directory (where Research/, Decision/, etc. are stored):
  --output-dir <path>  - Override default output location
                       - Default: <workspace>/memory/KM
                       - Can be absolute or relative to workspace

Tools:
  sync       - Sync memory entries to output directory
  classify   - Parse and classify without storing (JSON output)
  summarize  - Generate index files in output directory
  cleanup    - Remove orphaned files from output directory
  list_types - List all available content types

Global Options:
  --workspace <path>   - Input workspace (where source files are)
  --output-dir <path>  - Output directory for organized files (default: memory/KM)

Options (sync):
  --days_back <num>  - How many days of daily files to include (default: 7)
  --dry_run          - Preview without creating files
  --limit <num>      - Max entries to process
  --cleanup          - Archive orphan files after sync

Options (classify):
  --days_back <num>  - 0 = only MEMORY.md, otherwise include daily files

Options (summarize):
  --output_dir <path> - Override where to write index files (default: output dir)

Options (cleanup):
  --dry_run          - Preview what would be deleted

Examples:
  # Use default locations (input at workspace root, output in memory/KM)
  km sync --days_back 7 --cleanup

  # Custom input and output
  km sync --workspace /custom/input --output-dir /custom/output

  # Dry run
  km sync --dry_run --days_back 1

  # Classify entries
  km classify --days_back 3 > entries.json

  # Generate indexes
  km summarize

  # Cleanup orphans
  km cleanup --dry_run

  # List content types
  km list_types
`);
        return { success: true };
      }
      error(`Unknown tool: ${args.tool}`);
      return { error: `Unknown tool: ${args.tool}` };
  }
}

// ============ HELPERS ============
function parseArgs(argv) {
  const args = { tool: null };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2).replace(/-/g, '_');
      if (argv[i + 1] && !argv[i + 1].startsWith('--')) {
        args[key] = isNaN(argv[i + 1]) ? argv[i + 1] : parseInt(argv[i + 1], 10);
        i++;
      } else {
        args[key] = true;
      }
    } else if (!args.tool) {
      args.tool = arg;
    }
  }
  return args;
}

// ============ ENTRY POINT ============
if (require.main === module) {
  const result = main();
  if (result?.error) process.exit(1);
  if (result?.success) process.exit(0);
}

module.exports = { MemoryParser, EntryClassifier, LocalStorageManager, LocalOrchestrator };
```

### package.json

```json
{
  "name": "openclaw-skill-knowledge-management",
  "version": "2.1.0",
  "description": "Knowledge management skill — sync memory files to local organized folders with intelligent classification",
  "main": "index-local.js",
  "bin": {
    "km": "./index-local.js"
  },
  "scripts": {
    "start": "node index-local.js",
    "sync": "node index-local.js sync",
    "classify": "node index-local.js classify",
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["openclaw", "skill", "knowledge", "sync", "memory", "local"],
  "author": "Phil & Claire",
  "license": "MIT",
  "dependencies": {},
  "openclaw": {
    "skill": true
  }
}
```

