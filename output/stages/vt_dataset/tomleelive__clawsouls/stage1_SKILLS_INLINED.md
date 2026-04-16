---
name: clawsouls
description: Manage AI agent personas (Souls) for OpenClaw. Use when the user wants to install, switch, list, or restore AI personalities/personas. Triggers on requests like "install a soul", "switch persona", "change personality", "list souls", "restore my old soul", "use minimalist", "browse personas", "what souls are available", "publish a soul", or "login to clawsouls".
---

# ClawSouls — AI Persona Manager

Manage Soul packages that define an AI agent's personality, behavior, and identity.

Souls use `owner/name` namespacing (e.g., `clawsouls/surgical-coder`, `TomLeeLive/my-soul`).

## Prerequisites

Ensure `clawsouls` CLI is available:

```bash
npx clawsouls --version
```

If not installed, install globally:

```bash
npm install -g clawsouls
```

Current version: **v0.4.3**

## Commands

### Install a Soul

```bash
npx clawsouls install clawsouls/surgical-coder
npx clawsouls install clawsouls/surgical-coder --force       # overwrite existing
npx clawsouls install clawsouls/surgical-coder@0.1.0         # specific version
```

80+ souls available. Browse all at https://clawsouls.ai

**Official souls** (owner: `clawsouls`):
- **Development:** code-reviewer, coding-tutor, debug-detective, api-architect, ml-engineer, sysadmin-sage, devops-veteran, gamedev-mentor, prompt-engineer, frontend-dev, backend-dev, mobile-dev, cloud-architect, database-admin, qa-engineer
- **Writing & Content:** tech-writer, storyteller, scifi-writer, copywriter, content-creator, journalist, poet, screenwriter, academic-writer
- **Professional:** data-analyst, project-manager, legal-advisor, startup-founder, hr-manager, marketing-strategist, sales-coach, product-manager
- **Education:** math-tutor, philosophy-prof, mentor-coach, science-tutor, history-prof, language-teacher, economics-tutor
- **Creative:** music-producer, ux-designer, chef-master, graphic-designer, video-editor, podcast-host, dungeon-master, game-designer
- **Lifestyle:** personal-assistant, fitness-coach, travel-guide, life-coach, meditation-guide, nutrition-advisor, productivity-guru, financial-planner
- **Science:** research-scientist, data-scientist
- **Security:** security-auditor
- **MBTI:** mbti-intj, mbti-intp, mbti-entj, mbti-entp, mbti-infj, mbti-infp, mbti-enfj, mbti-enfp, mbti-istj, mbti-isfj, mbti-estj, mbti-esfj, mbti-istp, mbti-isfp, mbti-estp, mbti-esfp
- **Special:** surgical-coder, korean-translator
- **General:** brad, minimalist

### Activate a Soul

```bash
npx clawsouls use clawsouls/surgical-coder
```

- Automatically backs up current workspace files (SOUL.md, IDENTITY.md, AGENTS.md, HEARTBEAT.md, STYLE.md, examples/)
- Never overwrites USER.md, MEMORY.md, or TOOLS.md
- Requires gateway restart to take effect

### Restore Previous Soul

```bash
npx clawsouls restore
```

Reverts to the most recent backup created by `use`.

### List Installed Souls

```bash
npx clawsouls list
```

Shows installed souls in `owner/name` format.

### Create a New Soul

```bash
npx clawsouls init my-soul
```

Scaffolds a new soul directory with `soul.json`, SOUL.md, IDENTITY.md, AGENTS.md, HEARTBEAT.md, README.md.

### Export a Soul

```bash
npx clawsouls export claude-md           # generate CLAUDE.md from current workspace soul files
npx clawsouls export system-prompt       # generate a system prompt string
```

Combines SOUL.md, IDENTITY.md, AGENTS.md, HEARTBEAT.md, STYLE.md into a single file. Useful for Claude Code, Cursor, Windsurf, and other tools that use a single config file.

### Validate a Soul

```bash
npx clawsouls validate ./my-soul/
npx clawsouls validate --soulscan ./my-soul/   # with SoulScan security analysis
npx clawsouls check ./my-soul/                 # alias
```

Validates against the spec: schema, required files. Add `--soulscan` for full security & quality analysis with scoring. Also runs automatically before publish.

### SoulScan — Security & Integrity Scanner

```bash
npx clawsouls soulscan              # scan current OpenClaw workspace
npx clawsouls soulscan ./my-soul/   # scan a specific directory
npx clawsouls soulscan --init       # initialize baseline checksums
npx clawsouls soulscan -q           # quiet mode for cron (SOULSCAN_OK / SOULSCAN_ALERT)
npx clawsouls scan                  # alias
```

SoulScan checks active soul files for:
- **Integrity**: SHA-256 checksum comparison — detects tampering since last scan
- **Security**: 53 pattern checks (prompt injection, code execution, XSS, data exfiltration, privilege escalation, social engineering, harmful content, secret detection)
- **Quality**: File structure, content length, schema validation
- **Persona Consistency**: Cross-validates name/tone across SOUL.md, IDENTITY.md, soul.json

**Cron usage** — periodic tamper detection:
```bash
# Run every hour to monitor workspace integrity
npx clawsouls soulscan -q
# Exit code 0 = OK, 1 = alert (tampered or security issue)
```

**First run**: Use `--init` to establish baseline checksums without triggering alerts.

SOULSCAN™ — Score: 0-100, Grades: Verified (90+) / Low Risk (70+) / Medium Risk (40+) / High Risk / Blocked

### Publish a Soul

```bash
export CLAWSOULS_TOKEN=<token>
npx clawsouls publish ./my-soul/
```

Publishes to `username/soul-name` namespace automatically. Requires authentication token. Runs validation automatically before publishing — blocks on failure.

### Login / Get Token

```bash
npx clawsouls login
```

Instructions to get API token: Sign in at https://clawsouls.ai → Dashboard → Generate API Token.

## Workflow

### Installing & Switching Personas

1. **Browse** — Check available souls at https://clawsouls.ai or suggest from the categorized list above
2. **Install** — `npx clawsouls install clawsouls/surgical-coder`
3. **Activate** — `npx clawsouls use clawsouls/surgical-coder`
4. **Restart** — Run `openclaw gateway restart` to apply the new persona
5. **Restore** — If they want to go back, `npx clawsouls restore`

### Publishing a Soul

1. **Login** — `npx clawsouls login` → get token from dashboard
2. **Set token** — `export CLAWSOULS_TOKEN=<token>`
3. **Create** — `npx clawsouls init my-soul` → edit files
4. **Publish** — `npx clawsouls publish ./my-soul/`
5. **Manage** — Dashboard at https://clawsouls.ai/dashboard (delete, view downloads)

## MCP Server (for Claude Desktop / Cowork)

For Claude Desktop or Cowork users, there's also a dedicated MCP server:

```bash
npx -y soul-spec-mcp
```

Or add to Claude Desktop config (`claude_desktop_config.json`):
```json
{"mcpServers":{"soul-spec":{"command":"npx","args":["-y","soul-spec-mcp"]}}}
```

6 tools: `search_souls`, `get_soul`, `install_soul`, `preview_soul`, `list_categories`, `apply_persona`

GitHub: https://github.com/clawsouls/soul-spec-mcp

## Important Notes

- After `use`, always remind the user to run `openclaw gateway restart`
- The `use` command creates automatic backups — data loss is unlikely
- Souls may include STYLE.md and examples/ for enhanced persona customization
- Published souls appear at `https://clawsouls.ai/souls/owner/name`
- Users can leave reviews (1-5 stars) on any soul they don't own
- For custom registry (local testing), set env: `CLAWSOULS_CDN=/path/to/souls`
- Website available in 5 languages: English, Korean, Japanese, Chinese, Spanish (e.g., `clawsouls.ai/ko/souls/...`)
- Share any soul to your OpenClaw bot: the install command is included in the share text
- **The Soul Thesis** — Read the manifesto: https://clawsouls.ai/en/manifesto
- **Research paper** — "Soul-Driven Interaction Design": https://doi.org/10.5281/zenodo.18678616
- Legal: [Privacy Policy](https://clawsouls.ai/en/privacy) · [Terms of Service](https://clawsouls.ai/en/terms)

## [Additional Markdown]

### LICENSE.md

Copyright 2026 ClawSouls


                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [yyyy] [name of copyright owner]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

### README.md

# 🧠 ClawSouls Skill for OpenClaw

An [OpenClaw](https://github.com/openclaw/openclaw) skill that lets your AI agent manage personas (Souls) — install, switch, create, publish, and validate AI personalities.

## Installation

Add this skill to your OpenClaw workspace:

```bash
# Via ClaWHub (coming soon)
openclaw skill install clawsouls

# Or manually
git clone https://github.com/clawsouls/clawsouls-skill.git ~/.openclaw/skills/clawsouls
```

## What It Does

Once installed, your AI agent can:

- **Install souls** — Download persona packages from the registry (`owner/name` format)
- **Switch personas** — Activate a different personality with automatic backup
- **Create souls** — Scaffold a new soul with `init`
- **Validate** — Check a soul package against the spec before publishing
- **Publish** — Upload souls to the registry
- **List installed** — Show all available local souls
- **Restore** — Revert to your previous persona

## Example Prompts

```
"Install the clawsouls/minimalist soul"
"Switch my persona to clawsouls/devops-veteran"
"What souls do I have installed?"
"Restore my previous personality"
"Browse available personas"
"Create a new soul called my-bot"
"Validate my soul package"
"Publish my soul to the registry"
```

## CLI Commands

```bash
clawsouls install clawsouls/surgical-coder       # Install a soul
clawsouls use clawsouls/surgical-coder           # Activate a soul
clawsouls list                         # List installed souls
clawsouls restore                      # Revert to previous soul
clawsouls init my-soul                 # Scaffold a new soul
clawsouls validate ./my-soul/          # Validate against spec
clawsouls publish ./my-soul/           # Publish to registry
clawsouls login                        # Get auth token instructions
```

### Validate

The `validate` (alias: `check`) command verifies a soul package is spec-compliant before publishing:

```bash
clawsouls validate ./my-soul/              # validate against latest spec (v0.2)
clawsouls validate ./my-soul/ --spec 0.1   # validate against spec v0.1
clawsouls validate ./my-soul/ --spec 0.2   # validate against spec v0.2 explicitly
```

**Spec versions:**
- **v0.1** — Core fields (name, version, description, author, license, tags, category, files)
- **v0.2** — Adds STYLE.md, examples (good/bad), modes, interpolation, skills

**Checks performed:**
- ✓ `soul.json` exists and is valid JSON
- ✓ Schema validation against the selected spec version
- ✓ Required files present (`SOUL.md`)
- ✓ Optional files noted (`IDENTITY.md`, `AGENTS.md`, `HEARTBEAT.md`, `STYLE.md`, `README.md`)
- ✓ Content checks (empty files, short descriptions, missing tags)
- ✓ Security scan (dangerous extensions `.exe`/`.dll`, dangerous patterns `eval(`/`exec(`)

Validation also runs automatically on `publish` — invalid packages are rejected.

## Available Souls

30+ souls in `owner/name` format. Official souls use the `clawsouls` namespace.

| Soul | Description |
|------|-------------|
| 🅱️ clawsouls/surgical-coder | Formal, project-focused development partner |
| 🔧 clawsouls/devops-veteran | Battle-scarred infrastructure engineer |
| 🎮 clawsouls/gamedev-mentor | Experienced game developer and mentor |
| ⚡ clawsouls/minimalist | Extremely concise responses |
| 🔍 clawsouls/code-reviewer | Thorough, constructive code reviewer |
| 📚 clawsouls/coding-tutor | Patient programming teacher |
| 📋 clawsouls/personal-assistant | Proactive daily life assistant |
| 📝 clawsouls/tech-writer | Clear technical documentation writer |
| 📊 clawsouls/data-analyst | Insight-driven data analyst |
| ✍️ clawsouls/storyteller | Narrative crafter and worldbuilder |

Browse all at [clawsouls.ai](https://clawsouls.ai).

## Structure

```
clawsouls-skill/
├── SKILL.md          # Skill instructions (loaded by OpenClaw)
├── scripts/
│   └── clawsouls.sh  # CLI wrapper script
├── package.json      # Dependencies (clawsouls CLI)
├── LICENSE.md        # Apache 2.0
└── README.md         # This file
```

## Links

- 🌐 [clawsouls.ai](https://clawsouls.ai) — Browse & publish souls
- 📦 [clawsouls CLI](https://www.npmjs.com/package/clawsouls) — npm package
- 🐙 [GitHub](https://github.com/clawsouls) — Source code
- 📊 [Dashboard](https://clawsouls.ai/dashboard) — Manage your published souls

## License

Apache 2.0 — see [LICENSE.md](LICENSE.md).

### ZEROCLAW_ADAPTER.md

# ZeroClaw Adapter Design

## Overview

ZeroClaw is a Rust-based alternative to OpenClaw that already supports OpenClaw-style markdown identity files via its `IdentityConfig` trait. This adapter extends ClawSouls CLI to install/use souls on ZeroClaw.

## ZeroClaw Identity System

### Config Location
- `~/.zeroclaw/config.toml` — main config
- Workspace directory — identity files (SOUL.md, IDENTITY.md, etc.)

### IdentityConfig Trait
ZeroClaw supports two identity formats:
1. **OpenClaw (markdown)** — SOUL.md, IDENTITY.md, AGENTS.md, HEARTBEAT.md, STYLE.md
2. **AIEOS v1.1 (JSON)** — alternative format

Since ZeroClaw already reads OpenClaw-style markdown, Soul files work **out of the box** if placed in the workspace.

## Adapter Strategy

### Option A: CLI Flag (Minimal)
Add `--platform zeroclaw` flag to existing commands:

```bash
npx clawsouls install clawsouls/surgical-coder --platform zeroclaw
npx clawsouls use clawsouls/surgical-coder --platform zeroclaw
```

**Differences from OpenClaw:**
- Workspace: `~/.zeroclaw/` instead of `~/.openclaw/workspace/`
- Restart: `zeroclaw gateway restart` instead of `openclaw gateway restart`
- No `restore` needed — same backup logic

### Option B: Auto-detect (Smart)
CLI detects which platform is running:

```
1. Check if ~/.openclaw/ exists → OpenClaw mode
2. Check if ~/.zeroclaw/ exists → ZeroClaw mode
3. Both exist → prompt user
4. Neither → error
```

### Recommended: Option B (auto-detect) with Option A as override

## Implementation Plan

### Phase 1: Detection
- `src/utils/platform.ts` — detect OpenClaw vs ZeroClaw
- Return workspace path, restart command, config format

### Phase 2: Install/Use
- Modify `install` command to use detected workspace
- Modify `use` command to copy to correct directory
- Modify restart hint to show correct command

### Phase 3: SKILL.md Update
- Add ZeroClaw instructions to SKILL.md
- Document both platforms

## File Mapping

| Soul File | OpenClaw Location | ZeroClaw Location |
|-----------|-------------------|-------------------|
| SOUL.md | ~/.openclaw/workspace/SOUL.md | ~/.zeroclaw/workspace/SOUL.md |
| IDENTITY.md | ~/.openclaw/workspace/IDENTITY.md | ~/.zeroclaw/workspace/IDENTITY.md |
| AGENTS.md | ~/.openclaw/workspace/AGENTS.md | ~/.zeroclaw/workspace/AGENTS.md |
| STYLE.md | ~/.openclaw/workspace/STYLE.md | ~/.zeroclaw/workspace/STYLE.md |
| HEARTBEAT.md | ~/.openclaw/workspace/HEARTBEAT.md | ~/.zeroclaw/workspace/HEARTBEAT.md |

## Testing

1. Install ZeroClaw locally (`cargo install`)
2. Run `npx clawsouls install clawsouls/surgical-coder`
3. Verify files placed in `~/.zeroclaw/workspace/`
4. Run `zeroclaw agent -m "who are you?"` → should respond as Surgical Coder


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomleelive",
  "slug": "clawsouls",
  "displayName": "ClawSouls",
  "latest": {
    "version": "0.4.3",
    "publishedAt": 1771675860337,
    "commit": "https://github.com/openclaw/skills/commit/0860e6ec289afdec5fee7c3e1b89ce612fc41cf7"
  },
  "history": [
    {
      "version": "0.4.1",
      "publishedAt": 1771511668128,
      "commit": "https://github.com/openclaw/skills/commit/ba3f90ec477fd7632829fd47c229aaa6f368e7a6"
    },
    {
      "version": "0.3.4",
      "publishedAt": 1771256103247,
      "commit": "https://github.com/openclaw/skills/commit/1f477ea3386d48ff2b7ff453c68031537449776c"
    },
    {
      "version": "0.2.4",
      "publishedAt": 1771066315986,
      "commit": "https://github.com/openclaw/skills/commit/df3ddcdd5be97aafc9d4d6f86f0b7dad1113381e"
    },
    {
      "version": "0.2.3",
      "publishedAt": 1770993910263,
      "commit": "https://github.com/openclaw/skills/commit/1794f57c12a800bcaf963cd6747b8177a954290c"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1770913631752,
      "commit": "https://github.com/openclaw/skills/commit/69daecfc9d63eb23042727d51d4054dcb0c8eaf4"
    }
  ]
}
```

### package.json

```json
{
  "name": "clawsouls-skill",
  "version": "0.4.3",
  "description": "OpenClaw skill for managing AI agent personas via ClawSouls",
  "keywords": ["openclaw", "skill", "ai", "persona", "soul", "clawsouls"],
  "author": "ClawSouls <https://clawsouls.ai>",
  "license": "Apache-2.0",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/clawsouls/clawsouls-skill.git"
  },
  "homepage": "https://clawsouls.ai",
  "dependencies": {
    "clawsouls": "^0.1.0"
  }
}
```

### scripts/clawsouls.sh

```shell
#!/usr/bin/env bash
# ClawSouls CLI wrapper
# Usage: ./clawsouls.sh <command> [args...]
# Commands: install, use, restore, list

set -euo pipefail

# Check if clawsouls is installed globally
if command -v clawsouls &>/dev/null; then
  exec clawsouls "$@"
fi

# Check if npx is available
if command -v npx &>/dev/null; then
  exec npx --yes clawsouls "$@"
fi

# Fallback: try node directly
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CLI_PATH="$SCRIPT_DIR/../node_modules/clawsouls/dist/bin/clawsouls.js"

if [ -f "$CLI_PATH" ]; then
  exec node "$CLI_PATH" "$@"
fi

echo "Error: clawsouls CLI not found. Install with: npm install -g clawsouls"
exit 1
```

