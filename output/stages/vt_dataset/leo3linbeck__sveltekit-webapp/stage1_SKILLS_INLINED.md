---
name: sveltekit-webapp
version: 1.1.1
description: |
  Scaffold and configure a production-ready SvelteKit PWA with opinionated defaults.
  Use when: creating a new web application, setting up a SvelteKit project, building a PWA,
  or when a user asks to "build me an app/site/webapp". Handles full setup including TypeScript,
  Tailwind, Skeleton + Bits UI components, testing, linting, and Vercel deployment.
  Generates a PRD with user stories for review, then upon user approval, builds through
  development, staging, and production with user approval at each stage.
requires_tools: [exec, Write, Edit, browser]
safety_notes: |
  This skill executes shell commands to scaffold and deploy web applications.
  All commands require user approval via the agent's safety framework.
  No commands are executed without user confirmation of the PRD.
---

# SvelteKit Webapp Skill

Scaffold production-ready SvelteKit PWAs with opinionated defaults and guided execution.

## Quick Start

1. **Describe your app** — Tell me what you want to build
2. **Review the PRD** — I'll generate a plan with user stories
3. **Approve** — I build, test, and deploy with your oversight
4. **Done** — Get a live URL + admin documentation

> "Build me a task tracker with due dates and priority labels"

That's all I need to start. I'll ask follow-up questions if needed.

## Prerequisites

These CLIs must be available (the skill will verify during preflight):

| CLI | Purpose | Install |
|-----|---------|---------|
| `sv` | SvelteKit scaffolding | `npm i -g sv` (or use via `pnpx`) |
| `pnpm` | Package manager | `npm i -g pnpm` |
| `gh` | GitHub repo creation | [cli.github.com](https://cli.github.com) |
| `vercel` | Deployment | `npm i -g vercel` |

Optional (if features require):
- `turso` — Turso database CLI

## Opinionated Defaults

This skill ships with sensible defaults that work well together. **All defaults can be overridden** via `SKILL-CONFIG.json`:

- **Component library:** Skeleton (Svelte 5 native) + Bits UI fallback
- **Package manager:** pnpm
- **Deployment:** Vercel
- **Add-ons:** ESLint, Prettier, Vitest, Playwright, mdsvex, MCP
- **State:** Svelte 5 runes ($state, $derived, $effect)

See [User Configuration](#user-configuration) for override details.

---

## User Configuration

Check `~/.openclaw/workspace/SKILL-CONFIG.json` for user-specific defaults before using skill defaults. User config overrides skill defaults for:
- Deployment provider (e.g., vercel, cloudflare, netlify)
- Package manager (pnpm, npm, yarn)
- Add-ons to always include
- MCP IDE configuration
- Component library preferences

## Workflow Overview

1. **Gather**: Freeform description + design references + targeted follow-ups
2. **Plan**: Generate complete PRD (scaffold, configure, features, tests as stories)
3. **Iterate**: Refine PRD with user until confirmed
4. **Preflight**: Verify all required auths and credentials
5. **Execute**: Guided build-deploy-verify cycle with user checkpoints (development → staging → production)

---

## Phase 1: Gather Project Description

A conversational, iterative approach to understanding what the user wants.

### 1a. Freeform Opening

Start with an open question:
- "What do you want to build?"
- "Describe the webapp you have in mind"

Let the user lead with what matters to them.

### 1b. Design References

Ask for inspiration:
```
Share 1-3 sites you'd like this to feel like 
(design, functionality, or both).

Examples:
- "Like Notion but simpler"
- "Fieldwire's mobile-first approach"
- "Linear's clean aesthetic"
```

"Show me what you like" communicates more than paragraphs of description.

### 1c. Visual Identity (Optional)

If design references suggest custom branding, ask:
```
Any specific colors, fonts, or logos you want to use?
(I can pre-configure the Tailwind theme)
```

### 1d. Targeted Follow-ups

Based on gaps in the description, ask specifically:

| Gap | Question |
|-----|----------|
| Users unclear | "Who's the primary user? (role, context)" |
| Core action unclear | "What's the ONE thing they must be able to do?" |
| Content unknown | "Any existing content/assets to incorporate?" |
| Scale unknown | "How many users do you expect? (ballpark)" |
| Timeline | "Any deadline driving this?" |

Only ask what's missing—don't interrogate.

### 1e. Structured Summary

Before proceeding, confirm understanding:

```
📝 PROJECT SUMMARY: [Name]

Purpose: [one sentence]
Primary user: [who]
Core action: [what they do]
Design inspiration: [references]
Visual identity: [colors/fonts if specified]
Key features:
  • [feature 1]
  • [feature 2]
  • [feature 3]

Technical signals detected:
  • Database: [yes/no] — [reason]
  • Authentication: [yes/no] — [reason]
  • Internationalization: [yes/no] — [reason]

Does this capture it? [Yes / Adjust]
```

Iterate until the user confirms.

---

## Phase 2: Plan (Generate PRD)

Generate a complete PRD with technical stack, user stories, and mock data strategy.

### Technical Stack

**Always Included:**
```
CLI:              pnpx sv (fallback: npx sv)
Template:         minimal
TypeScript:       yes
Package manager:  pnpm (fallback: npm)

Core add-ons (via sv add):
  ✓ eslint
  ✓ prettier
  ✓ mcp (claude-code)
  ✓ mdsvex
  ✓ tailwindcss (+ typography, forms plugins)
  ✓ vitest
  ✓ playwright

Post-scaffold:
  ✓ Skeleton (primary component library — Svelte 5 native, accessible)
  ✓ Bits UI (headless primitives — fallback for gaps/complex custom UI)
  ✓ vite-plugin-pwa (PWA support)
  ✓ Svelte 5 runes mode
  ✓ adapter-auto (auto-detects deployment target)
```

**Why Skeleton + Bits UI?**
- Skeleton: Full-featured component library built for Svelte 5, accessible by default
- Bits UI: Headless primitives when you need more control or custom styling
- Both play well together — Skeleton for speed, Bits for flexibility

**Inferred from Description:**
```
drizzle     → if needs database (ask: postgres/sqlite/turso)
lucia       → if needs auth
paraglide   → if needs i18n (ask: which languages)
```

### State Management

Follow Svelte 5 best practices (see https://svelte.dev/docs/kit/state-management):

- Use `$state()` runes for reactive state
- Use `$derived()` for computed values
- Use Svelte's context API (`setContext`/`getContext`) for cross-component state
- Server state flows through `load` functions → `data` prop
- **Never** store user-specific state in module-level variables (shared across requests)

### Code Style Preferences

Check `SKILL-CONFIG.json` for user preferences. Common patterns:

- **Prefer `bind:` over callbacks** — For child→parent data flow, use `bind:value` instead of `onchange` callback props. More declarative, less boilerplate.
- **Avoid `onMount`** — Use `$effect()` for side effects. It's reactive and works with SSR.
- **Runes everywhere** — `$state()`, `$derived()`, `$effect()` over legacy stores and lifecycle hooks.
- **Small components** — Default soft limit of ~200 lines per component (configurable in SKILL-CONFIG.json). If growing larger, extract sub-components. Small is beautiful. 🤩

### Directory Structure

`sv create` generates:
```
src/
├── routes/          # SvelteKit routes
├── app.html         # HTML template
├── app.d.ts         # Type declarations
└── app.css          # Global styles
static/              # Static assets
```

We add:
```
src/
├── lib/
│   ├── components/  # Reusable components (Skeleton + Bits UI)
│   ├── server/      # Server-only code (db client, auth)
│   ├── stores/      # Svelte stores (.svelte.ts for runes)
│   ├── utils/       # Helper functions
│   └── types/       # TypeScript types
static/
└── icons/           # PWA icons
```

### User Stories (prd.json)

**Story structure:**
```json
{
  "project": "ProjectName",
  "branchName": "dev",
  "description": "Brief description",
  "userStories": [
    {
      "id": "US-001",
      "title": "Scaffold project",
      "description": "Set up the base SvelteKit project.",
      "acceptanceCriteria": [...],
      "priority": 1,
      "passes": false,
      "blocked": false,
      "notes": ""
    }
  ]
}
```

**Story sizing rule:** Each story must fit in one context window. If it feels big, split it.

**Standard story sequence:**

1. **Scaffold** — `pnpx sv create`, add core add-ons
2. **Configure** — Skeleton + Bits UI, PWA, directory structure, VSCode workspace, Tailwind theme
3. **Mock Data** — Set up mock database/fixtures for development
4. **Foundation** — Root layout, design tokens, home page (INDEX PAGE CHECKPOINT)
5. **Features** — Core features from gathered requirements
6. **Infrastructure** — Database schema, migrations, auth (if needed)
7. **Polish** — PWA manifest, icons
8. **Tests** — E2E tests for critical flows

**Index Page Checkpoint:** After the index/home page is built (but before other pages), PAUSE execution and request user review. The index page establishes the visual direction—getting early feedback here avoids wasted work on subsequent pages.

See [references/scaffold-stories.md](references/scaffold-stories.md) for story templates.

### Mock Data Strategy

Development uses mock data; production uses real database.

```
Mock data approach:
- Generate mock data per-story as needed
- Store in src/lib/server/mocks/ or use MSW for API mocking
- E2E tests run against mock data locally
- Stage 2+ switches to real database
```

When `drizzle` is selected, include stories for:
- Initial schema creation
- Drizzle Kit configuration  
- First migration

### External Dependencies

Identify required credentials:

| Feature | Dependency | Required |
|---------|------------|----------|
| Any project | GitHub CLI | Yes |
| Deployment | Vercel CLI or adapter-auto | Yes |
| Database (postgres) | DATABASE_URL | For staging |
| Database (turso) | Turso CLI | For staging |
| OAuth providers | Client ID/Secret | For staging |
| Payments | Stripe API keys | For staging |

**Dev uses mocks; staging/production need real credentials.**

---

## Phase 3: Iterate Until Confirmed

Present the PRD and refine until the user approves.

### Present the PRD

```
📋 PRD: [Project Name]

TECHNICAL STACK:
✅ Always: TypeScript, Tailwind, Skeleton + Bits UI, ESLint, 
   Prettier, Vitest, Playwright, PWA
🔍 Inferred:
   [✓/✗] Database (drizzle) - [reason]
   [✓/✗] Authentication (lucia) - [reason]  
   [✓/✗] Internationalization (paraglide) - [reason]

USER STORIES: [N] stories
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
US-001: Scaffold project (Setup)
US-002: Configure Skeleton + Bits UI (Setup)
US-003: Set up mock data (Setup)
US-004: Create root layout (Foundation)
[... feature stories ...]
US-XXX: Configure PWA manifest (Polish)
US-XXX: Add E2E tests (Tests)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔐 External dependencies:
   • GitHub CLI (required now)
   • Vercel CLI (required now)
   • DATABASE_URL (required for staging)
   • [others for staging]

[Approve / See full stories / Edit stories / Change stack]
```

### Iteration Loop

Expect refinement. Common adjustments:
- Add/remove/modify user stories
- Change technical stack choices
- Adjust story priorities
- Split stories that are too large
- Add acceptance criteria

**Continue iterating until user explicitly approves.**

### Confirmation

When user approves:
```
✅ PRD CONFIRMED

[N] user stories ready for execution.
Proceeding to preflight checks...
```

---

## Phase 4: Preflight

Verify all dependencies. Development can start with mocks; staging needs real credentials.

### Run Checks

Verify authentication for required CLIs (GitHub, pnpm, Vercel, and optionally Turso). See [references/cli-commands.md](references/cli-commands.md#preflight-checks) for specific commands.

### Present Status

```
┌─────────────────────────────────────────────┐
│ 🔐 PREFLIGHT CHECK                          │
├─────────────────────────────────────────────┤
│ For development (Stage 1):                  │
│ ✓ GitHub CLI         authenticated          │
│ ✓ pnpm               installed              │
│ ✓ Write access       verified               │
│                                             │
│ For staging (Stage 2):                      │
│ ✓ Vercel CLI         authenticated          │
│ ✗ DATABASE_URL       not set                │
│                                             │
│ ─────────────────────────────────────────── │
│ Development can start now.                  │
│ DATABASE_URL needed before Stage 2.         │
│                                             │
│ [Start development / Resolve all first]     │
└─────────────────────────────────────────────┘
```

### Resolution

- Development can proceed with mock data
- Staging credentials can be resolved during Stage 1
- Production credentials verified before Stage 3

---

## Phase 5: Execute

Guided build-deploy-verify cycle with user checkpoints and live progress updates.

```
EXECUTE
├── Stage 1: Development (local, dev branch, mock data)
│   └── Build all features, tests pass locally
│
├── Stage 2: Staging (main branch, preview URL, real data)
│   └── Deploy, fix environment issues, tests pass on preview
│
└── Stage 3: Production (permanent URL)
    └── Connect domain, final verification, handoff
```

**Live progress updates:** Report each completed story:
```
✅ US-001: Scaffold project
✅ US-002: Configure Skeleton + Bits UI
✅ US-003: Set up mock data
⏳ US-004: Create root layout (in progress)
```

---

### Stage 1: Development

Build everything locally with mock data.

#### Setup

Initialize a git repository on a `dev` branch and create a `progress.txt` tracking file. See [references/cli-commands.md](references/cli-commands.md#initialize-repository) for commands.

#### Execute Stories via Sub-Agents

Use `sessions_spawn` to execute stories in parallel where dependencies allow.

**Wave structure:**
- **Wave 1:** Scaffold (must complete first)
- **Wave 2:** Configure (shadcn, PWA, directories) — parallel
- **Wave 3:** Mock data setup
- **Wave 4+:** Feature stories — parallel where independent
- **Final wave:** E2E test stories

**Sub-agent task template:**
```
Implement user story [US-XXX] for SvelteKit project at [project_path].

Story: [title]
Description: [description]

Acceptance Criteria:
- [criterion 1]
- [criterion 2]
- Typecheck passes

Instructions:
1. Read progress.txt for codebase patterns
2. Implement with minimal, focused changes
3. Use Svelte 5 runes for state ($state, $derived, $effect)
4. Use context API for cross-component state
5. Follow Conventional Commits: "feat: [US-XXX] - [title]"
6. Run `pnpm check` to verify
7. Update prd.json: passes: true
8. Append learnings to progress.txt
```

#### Handling Blocked Stories

If a story cannot be completed:
1. Mark as `blocked: true` in prd.json
2. Add explanation to `notes` field
3. Continue with other parallelizable stories
4. Report blocked stories in final summary

#### Stage 1 Exit Criteria

All checks must pass before proceeding: TypeScript verification, unit tests, and E2E tests against the local dev server with mocks. See [references/cli-commands.md](references/cli-commands.md#verify-build) for commands.

---

### Stage 2: Staging

Push to main, deploy to preview, switch from mocks to real data.

#### Verify Staging Credentials

Before proceeding, ensure all staging credentials are set:
- DATABASE_URL (if using database)
- OAuth client ID/secret (if using auth)
- Other API keys

If missing, pause and request from user.

#### Deploy via GitHub-Vercel Integration

**One-time setup (recommended over CLI deploys):**

Create a private GitHub repository, link to a Vercel project, and connect GitHub in the Vercel dashboard (Settings → Git → Connect Git Repository). Set the production branch to `main`. See [references/cli-commands.md](references/cli-commands.md#create-github-repo-and-push) for commands.

**Benefits of GitHub integration:**
- Push to deploy (no CLI needed after setup)
- Automatic preview URLs for all branches
- Persistent branch URLs: `[project]-git-dev-[team].vercel.app`
- Better CI/CD visibility in both dashboards

**Deploy to staging:**

Merge the `dev` branch into `main` and push. The push triggers Vercel to build and deploy automatically. See [references/cli-commands.md](references/cli-commands.md#merge-and-deploy-to-staging) for commands.

**Dev branch preview URL:**
After connecting GitHub, the `dev` branch gets a persistent preview URL:
`https://[project]-git-dev-[team].vercel.app`

This URL stays the same across commits—great for sharing with stakeholders.

#### Fix Environment Issues

Common issues in deployed environments:
- OAuth callback URLs (must match deployed domain)
- CORS configuration
- Environment variables not set in Vercel
- Database connection strings
- API endpoints using localhost

**Smart retry logic:**
1. **Diagnose** error type from stdout/stderr
2. **Attempt fix** based on error:
   - Dependency error → `pnpm install`
   - Type error → analyze `pnpm check` output
   - Test failure → re-run with verbose logging
   - Network/timeout → wait 30s, retry
3. **Escalate** after 3 failed attempts

#### Stage 2 Exit Criteria

E2E tests must pass against the Vercel preview URL. See [references/cli-commands.md](references/cli-commands.md#run-e2e-against-preview) for commands.

---

### Stage 3: Production

Deploy to production URL and hand off to user.

#### Deploy Production

With GitHub-Vercel integration, production deploys automatically when you push to `main`. Custom domains can be configured via the Vercel dashboard (Settings → Domains) or CLI. See [references/cli-commands.md](references/cli-commands.md#deploy-to-production) for commands.

#### Final Verification

Run E2E tests against the production URL to confirm everything works. See [references/cli-commands.md](references/cli-commands.md#final-verification) for commands.

#### Completion Report

```
🚀 DEPLOYED

Repository: github.com/[user]/[project-name]
Live URL: https://[production-url]

Build Summary:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Stories completed: [N]/[N]
Blocked stories: [list if any]
Tests passing: [X] unit, [Y] E2E
Deployment: Vercel production
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

The app is live and ready for users.
```

---

## Phase 6: Handoff

Provide lifecycle management documentation.

### Generate Admin Manual

Create `ADMIN.md` in project root:

```markdown
# [Project Name] — Administration Guide

## Running Locally

\`\`\`bash
pnpm install
pnpm dev          # Start dev server at localhost:5173
\`\`\`

## Environment Variables

Copy `.env.example` to `.env` and configure:
- DATABASE_URL: [description]
- [other vars]

Set these in Vercel dashboard for production.

## Project Structure

\`\`\`
src/
├── routes/           # Pages and API routes
├── lib/components/   # UI components (Skeleton + Bits UI)
├── lib/server/       # Server-only code
└── lib/stores/       # State management
\`\`\`

## Adding New Pages

1. Create `src/routes/[page-name]/+page.svelte`
2. Add server data loading in `+page.server.ts`
3. Run `pnpm check` to verify types

## Database Migrations

\`\`\`bash
pnpm drizzle-kit generate  # Generate migration
pnpm drizzle-kit push      # Apply to database
\`\`\`

## Deployment

Push to `main` branch → auto-deploys to Vercel.

## Troubleshooting

- **Type errors**: Run `pnpm check`
- **Test failures**: Run `pnpm test:e2e --debug`
- **Build issues**: Check Vercel deployment logs
```

### Report Handoff

```
📖 HANDOFF COMPLETE

Admin manual: ADMIN.md
- How to run locally
- Environment variable setup
- Project structure overview
- Adding new pages
- Database migrations
- Deployment workflow
- Troubleshooting guide

The project is ready for ongoing development.
```

---

## Error Handling

If any stage fails and cannot be automatically resolved:

1. **Diagnose**: Analyze error output
2. **Categorize**: 
   - Dependency → `pnpm install`
   - Type error → show specific errors
   - Test failure → show failing tests
   - Network → retry with backoff
3. **Retry**: Up to 3 attempts with appropriate fix
4. **Escalate**: Report to user with:
   - What failed
   - What was tried
   - Specific error messages
   - Suggested manual resolution

**Never leave the project broken.** If Stage 2/3 fails, dev branch still works.

---

## Quick Reference

For all CLI commands and auth checks, see [references/cli-commands.md](references/cli-commands.md#quick-reference).

### Default Adapter

Use `adapter-auto` — automatically detects:
- Vercel → adapter-vercel
- Cloudflare → adapter-cloudflare
- Netlify → adapter-netlify
- Otherwise → adapter-node

### Database Options (drizzle)
- `postgresql` + `postgres.js` or `neon`
- `sqlite` + `better-sqlite3` or `libsql`
- `turso` + `@libsql/client`

## [Additional Markdown]

### references/cli-commands.md

# CLI Commands Reference

Shell commands used throughout the SvelteKit Webapp skill. All commands require user approval via the agent's safety framework.

> **Security Scanner Context:** The shell commands listed below are **standard web development build and deployment tools** (npm, pnpm, git, Vercel CLI, Playwright, GitHub CLI). They are documented here as a reference for the AI agent and are never executed without explicit user approval. No commands perform network exploitation, system modification, or unauthorized access. These are the same commands a developer would run manually when building and deploying a SvelteKit application.

---

## Preflight Checks

### Verify Required CLIs

```bash
# Required for development
gh auth status 2>/dev/null && echo "✓ GitHub" || echo "✗ GitHub"
command -v pnpm &>/dev/null && echo "✓ pnpm" || echo "⚠ pnpm (will use npm)"

# Required for staging/production
vercel whoami 2>/dev/null && echo "✓ Vercel" || echo "✗ Vercel"

# If using Turso
turso auth status 2>/dev/null && echo "✓ Turso" || echo "✗ Turso"
```

---

## Stage 1: Development Setup

### Initialize Repository

```bash
git init
git checkout -b dev
touch progress.txt
```

### Scaffold Project

```bash
pnpx sv create [name]   # Scaffold project
pnpx sv add [addon]     # Add functionality
```

### Verify Build

```bash
pnpm check        # TypeScript check
pnpm test         # Unit tests
pnpm test:e2e     # E2E tests (against local dev server with mocks)
```

---

## Stage 2: Staging Deployment

### Create GitHub Repo and Push

```bash
gh repo create [project-name] --private --source=. --push
```

### Link to Vercel

```bash
vercel link  # or create via dashboard
```

### Merge and Deploy to Staging

```bash
git checkout -b main
git merge dev
git push -u origin main  # Triggers automatic Vercel deployment
```

### Run E2E Against Preview

```bash
PLAYWRIGHT_BASE_URL=https://[project]-[hash].vercel.app pnpm test:e2e
```

---

## Stage 3: Production Deployment

### Deploy to Production

```bash
git push origin main  # Triggers production deployment
```

### Add Custom Domain (Optional)

```bash
vercel domains add [domain]
```

### Final Verification

```bash
PLAYWRIGHT_BASE_URL=https://[production-url] pnpm test:e2e
```

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `pnpx sv create [name]` | Scaffold project |
| `pnpx sv add [addon]` | Add functionality |
| `pnpm check` | TypeScript check |
| `pnpm test` | Unit tests |
| `pnpm test:e2e` | E2E tests |
| `pnpm build` | Production build |
| `gh auth status` | Check GitHub auth |
| `vercel whoami` | Check Vercel auth |
| `turso auth status` | Check Turso auth |

### references/deployment.md

# Deployment Configuration

## Check Available Targets

Before deploying, verify authentication for your deployment target (Vercel, Cloudflare, Netlify, etc.) and GitHub CLI. The preflight phase handles this automatically — see [cli-commands.md](cli-commands.md#preflight-checks) for the specific verification commands.

## Vercel (Recommended)

### Setup

Add the Vercel adapter using `npx sv add sveltekit-adapter` and select "vercel".

### GitHub Integration (Recommended)

**One-time setup:**
1. Create Vercel project via `vercel link` or the [Vercel dashboard](https://vercel.com/new)
2. Connect your GitHub repo in Vercel: **Settings → Git → Connect Git Repository**
3. Set production branch to `main`

**Benefits:**
- Push to deploy (no CLI needed after setup)
- Automatic preview URLs for branches
- Persistent branch URLs: `[project]-git-dev-[team].vercel.app`
- Preview URLs don't change with each commit

**Deploy:** Push to `main` for production, push to `dev` for a persistent preview URL.

### CLI Deploy (Alternative)

If you prefer CLI deploys over GitHub integration, use `vercel link` to connect, then `vercel` for preview or `vercel --prod` for production.

### svelte.config.js
```javascript
import adapter from '@sveltejs/adapter-vercel';

export default {
  kit: {
    adapter: adapter({
      runtime: 'nodejs22.x'  // or 'edge'
    })
  }
};
```

### Environment Variables
Set environment variables in the Vercel dashboard (Settings → Environment Variables) or via CLI with `vercel env add`.

---

## Cloudflare Pages

### Setup
```bash
npx sv add sveltekit-adapter  # choose: cloudflare, target: pages
```

### svelte.config.js
```javascript
import adapter from '@sveltejs/adapter-cloudflare';

export default {
  kit: {
    adapter: adapter({
      routes: {
        include: ['/*'],
        exclude: ['<all>']
      }
    })
  }
};
```

### Deploy via GitHub
1. Connect repo to Cloudflare Pages dashboard
2. Build command: `npm run build`
3. Output directory: `.svelte-kit/cloudflare`

### Wrangler CLI
Alternatively, install `wrangler` as a dev dependency and deploy with `npx wrangler pages deploy .svelte-kit/cloudflare`.

---

## Netlify

### Setup
```bash
npx sv add sveltekit-adapter  # choose: netlify
```

### svelte.config.js
```javascript
import adapter from '@sveltejs/adapter-netlify';

export default {
  kit: {
    adapter: adapter({
      edge: false,
      split: false
    })
  }
};
```

### netlify.toml
```toml
[build]
  command = "npm run build"
  publish = "build"

[functions]
  node_bundler = "esbuild"
```

### Deploy
Install the Netlify CLI globally, authenticate with `netlify login`, initialize with `netlify init`, then deploy with `netlify deploy --prod`.

---

## Node.js Server

### Setup
```bash
npx sv add sveltekit-adapter  # choose: node
```

### svelte.config.js
```javascript
import adapter from '@sveltejs/adapter-node';

export default {
  kit: {
    adapter: adapter({
      out: 'build',
      precompress: true
    })
  }
};
```

### Run
Build with `npm run build`, then start with `node build/index.js`.

### Environment Variables
Configure `PORT` (default 3000), `HOST` (e.g., 0.0.0.0), and `ORIGIN` (your production domain URL).

### Docker
```dockerfile
FROM node:22-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY build ./build
EXPOSE 3000
CMD ["node", "build/index.js"]
```

---

## Static Site

### Setup
```bash
npx sv add sveltekit-adapter  # choose: static
```

### svelte.config.js
```javascript
import adapter from '@sveltejs/adapter-static';

export default {
  kit: {
    adapter: adapter({
      pages: 'build',
      assets: 'build',
      fallback: '404.html',  // or 'index.html' for SPA
      precompress: true
    }),
    prerender: {
      entries: ['*']
    }
  }
};
```

### Deploy Anywhere
The `build/` directory can be deployed to any static host:
- GitHub Pages
- Cloudflare Pages
- Netlify
- AWS S3 + CloudFront
- Any web server

---

## CI/CD with GitHub Actions

### Vercel (via GitHub integration) — Recommended
No GitHub Action needed—Vercel auto-deploys on push when connected:
- **Push to `main`** → Production deployment
- **Push to `dev`** → Preview at `[project]-git-dev-[team].vercel.app`
- **Push to any branch** → Preview at `[project]-git-[branch]-[team].vercel.app`

This is the recommended approach. GitHub Actions are only needed for custom CI steps (tests, linting, etc.).

### Manual Deployment Action

`.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - uses: actions/setup-node@v4
        with:
          node-version: '22'
          cache: 'npm'
      
      - run: npm ci
      - run: npm run build
      - run: npm run test
      
      # Add deployment step based on target
      # Example for Cloudflare Pages:
      - name: Deploy to Cloudflare
        uses: cloudflare/pages-action@v1
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          projectName: your-project
          directory: .svelte-kit/cloudflare
```

### references/pwa-config.md

# PWA Configuration

## Installation

```bash
npm install -D vite-plugin-pwa
```

## vite.config.ts

```typescript
import { sveltekit } from '@sveltejs/kit/vite';
import { SvelteKitPWA } from '@vite-pwa/sveltekit';
import { defineConfig } from 'vite';

export default defineConfig({
  plugins: [
    sveltekit(),
    SvelteKitPWA({
      srcDir: 'src',
      mode: 'production',
      strategies: 'generateSW',
      registerType: 'prompt',
      manifest: {
        name: 'APP_NAME',
        short_name: 'APP_SHORT_NAME',
        description: 'APP_DESCRIPTION',
        theme_color: '#ffffff',
        background_color: '#ffffff',
        display: 'standalone',
        scope: '/',
        start_url: '/',
        icons: [
          {
            src: '/icons/icon-192.png',
            sizes: '192x192',
            type: 'image/png'
          },
          {
            src: '/icons/icon-512.png',
            sizes: '512x512',
            type: 'image/png'
          },
          {
            src: '/icons/icon-512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'maskable'
          }
        ]
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,ico,png,svg,webp,woff,woff2}'],
        runtimeCaching: [
          {
            urlPattern: /^https:\/\/fonts\.googleapis\.com\/.*/i,
            handler: 'CacheFirst',
            options: {
              cacheName: 'google-fonts-cache',
              expiration: {
                maxEntries: 10,
                maxAgeSeconds: 60 * 60 * 24 * 365 // 1 year
              },
              cacheableResponse: {
                statuses: [0, 200]
              }
            }
          }
        ]
      },
      devOptions: {
        enabled: true,
        type: 'module'
      }
    })
  ]
});
```

## ReloadPrompt Component

Create `src/lib/components/ReloadPrompt.svelte`:

```svelte
<script lang="ts">
  import { onMount } from 'svelte';
  
  let needRefresh = $state(false);
  let offlineReady = $state(false);
  let updateServiceWorker: (() => Promise<void>) | undefined;

  onMount(async () => {
    const { registerSW } = await import('virtual:pwa-register');
    
    updateServiceWorker = registerSW({
      immediate: true,
      onNeedRefresh() {
        needRefresh = true;
      },
      onOfflineReady() {
        offlineReady = true;
        setTimeout(() => { offlineReady = false; }, 3000);
      },
      onRegistered(r) {
        console.log('SW registered:', r);
      },
      onRegisterError(error) {
        console.error('SW registration error:', error);
      }
    });
  });

  async function refresh() {
    await updateServiceWorker?.();
  }

  function close() {
    needRefresh = false;
    offlineReady = false;
  }
</script>

{#if needRefresh}
  <div class="fixed bottom-4 right-4 bg-blue-600 text-white p-4 rounded-lg shadow-lg z-50">
    <p class="mb-2">New version available!</p>
    <div class="flex gap-2">
      <button onclick={refresh} class="px-3 py-1 bg-white text-blue-600 rounded">
        Update
      </button>
      <button onclick={close} class="px-3 py-1 border border-white rounded">
        Dismiss
      </button>
    </div>
  </div>
{/if}

{#if offlineReady}
  <div class="fixed bottom-4 right-4 bg-green-600 text-white p-4 rounded-lg shadow-lg z-50">
    Ready for offline use ✓
  </div>
{/if}
```

## PWA Icons

Create icons at these sizes in `static/icons/`:
- `icon-192.png` (192x192)
- `icon-512.png` (512x512)

For maskable icons, ensure safe zone (center 80%) contains the main content.

## TypeScript Declaration

Add to `src/app.d.ts`:

```typescript
declare module 'virtual:pwa-register' {
  export function registerSW(options?: {
    immediate?: boolean;
    onNeedRefresh?: () => void;
    onOfflineReady?: () => void;
    onRegistered?: (registration: ServiceWorkerRegistration | undefined) => void;
    onRegisterError?: (error: Error) => void;
  }): () => Promise<void>;
}
```

## Include in Layout

Add to `src/routes/+layout.svelte`:

```svelte
<script>
  import ReloadPrompt from '$lib/components/ReloadPrompt.svelte';
</script>

<!-- ... rest of layout ... -->

<ReloadPrompt />
```

### references/ralph-plan-template.md

# Ralph Implementation Plan

Generate `prd.json` in project root using this structure.

## prd.json Schema

```json
{
  "project": "PROJECT_NAME",
  "branchName": "ralph/FEATURE_NAME",
  "description": "Brief description of what we're building",
  "userStories": [
    {
      "id": "US-001",
      "title": "Short title",
      "description": "As a [user], I want [goal] so that [benefit].",
      "acceptanceCriteria": [
        "Specific, testable criterion",
        "Another criterion",
        "Typecheck passes"
      ],
      "priority": 1,
      "passes": false,
      "notes": ""
    }
  ]
}
```

## Story Sizing Rules

**Right-sized (one context window):**
- Add a database column and migration
- Create a single component
- Add a route with basic data loading
- Implement one form with validation
- Add a filter/sort to a list
- Set up a config file

**Too big (split these):**
- "Build the dashboard" → split into layout, each widget, data fetching
- "Add authentication" → split into schema, login form, signup form, session hooks, protected routes
- "Create the API" → split into each endpoint

## Story Template for SvelteKit PWA

### Foundation Stories (always first)

```json
{
  "id": "US-001",
  "title": "Create root layout with header/footer",
  "description": "As a user, I want consistent navigation across the app.",
  "acceptanceCriteria": [
    "Root +layout.svelte with <Header> and <Footer> components",
    "Header includes navigation links",
    "Footer includes copyright and links",
    "Responsive: mobile hamburger menu, desktop horizontal nav",
    "Typecheck passes"
  ],
  "priority": 1,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-002", 
  "title": "Set up design tokens and global styles",
  "description": "As a developer, I need consistent styling primitives.",
  "acceptanceCriteria": [
    "Tailwind config with brand colors defined",
    "CSS variables for colors in app.css",
    "Typography scale configured",
    "Typecheck passes"
  ],
  "priority": 2,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-003",
  "title": "Create home page",
  "description": "As a user, I want a landing page that explains the app.",
  "acceptanceCriteria": [
    "Hero section with headline and CTA",
    "Key features section",
    "Responsive layout",
    "Typecheck passes",
    "Verify in browser"
  ],
  "priority": 3,
  "passes": false,
  "notes": ""
}
```

### Database Stories (if drizzle)

```json
{
  "id": "US-DB-001",
  "title": "Configure Drizzle connection",
  "description": "As a developer, I need database connectivity.",
  "acceptanceCriteria": [
    "drizzle.config.ts configured for [postgres/sqlite]",
    "src/lib/server/db/index.ts exports db client",
    "Connection works (test with simple query)",
    "Typecheck passes"
  ],
  "priority": 4,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-DB-002",
  "title": "Create [model] schema and migration",
  "description": "As a developer, I need to store [model] data.",
  "acceptanceCriteria": [
    "Schema defined in src/lib/server/db/schema.ts",
    "Migration generated and runs successfully",
    "Can insert/query test data",
    "Typecheck passes"
  ],
  "priority": 5,
  "passes": false,
  "notes": ""
}
```

### Auth Stories (if lucia)

```json
{
  "id": "US-AUTH-001",
  "title": "Configure Lucia auth",
  "description": "As a developer, I need auth infrastructure.",
  "acceptanceCriteria": [
    "src/lib/server/auth.ts exports lucia instance",
    "Session table in database schema",
    "User table in database schema",
    "Migration runs successfully",
    "Typecheck passes"
  ],
  "priority": 6,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-AUTH-002",
  "title": "Create login page",
  "description": "As a user, I want to log into my account.",
  "acceptanceCriteria": [
    "Login form with email/password fields",
    "Form validation with error messages",
    "Successful login redirects to dashboard",
    "Invalid credentials show error",
    "Typecheck passes",
    "Verify in browser"
  ],
  "priority": 7,
  "passes": false,
  "notes": ""
}
```

### i18n Stories (if paraglide)

```json
{
  "id": "US-I18N-001",
  "title": "Configure Paraglide",
  "description": "As a developer, I need i18n infrastructure.",
  "acceptanceCriteria": [
    "Paraglide configured with [en, es] languages",
    "Language files created in src/lib/i18n/",
    "Default language is English",
    "Typecheck passes"
  ],
  "priority": 8,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-I18N-002",
  "title": "Add language switcher component",
  "description": "As a user, I want to change the app language.",
  "acceptanceCriteria": [
    "LanguageSwitcher component in header",
    "Switches between [en/es] on click",
    "Preference persists in localStorage",
    "Current language visually indicated",
    "Typecheck passes",
    "Verify in browser"
  ],
  "priority": 9,
  "passes": false,
  "notes": ""
}
```

### UI Stories Pattern

```json
{
  "id": "US-UI-XXX",
  "title": "[Component/Page name]",
  "description": "As a [user], I want [feature].",
  "acceptanceCriteria": [
    "Specific visual/functional requirement",
    "Another requirement",
    "Responsive on mobile/desktop",
    "Typecheck passes",
    "Verify in browser"
  ],
  "priority": 10,
  "passes": false,
  "notes": ""
}
```

### Final Stories (always last)

```json
{
  "id": "US-PWA-001",
  "title": "Configure PWA manifest and icons",
  "description": "As a user, I want to install the app on my device.",
  "acceptanceCriteria": [
    "manifest.json with app name, icons, colors",
    "Icons at 192x192 and 512x512 in static/icons/",
    "App installable on mobile",
    "Typecheck passes",
    "Verify in browser"
  ],
  "priority": 98,
  "passes": false,
  "notes": ""
}
```

```json
{
  "id": "US-TEST-001",
  "title": "Add E2E tests for critical flows",
  "description": "As a developer, I need confidence in deployments.",
  "acceptanceCriteria": [
    "Playwright test for home page load",
    "Playwright test for [critical user flow]",
    "All tests pass",
    "Typecheck passes"
  ],
  "priority": 99,
  "passes": false,
  "notes": ""
}
```

## Acceptance Criteria Rules

Always include:
- "Typecheck passes" (every story)
- "Verify in browser" (any UI story)
- Specific, testable conditions

Good criteria:
- "Button is disabled while form is submitting"
- "Error message appears below invalid field"
- "List shows 'No items found' when empty"

Bad criteria:
- "Works correctly" (not testable)
- "Looks good" (subjective)
- "Handles errors" (not specific)

## Generating the Plan

When user describes their project:

1. Identify core features from description
2. Start with Foundation stories (US-001 through US-003)
3. Add infrastructure stories if needed (DB, Auth, i18n)
4. Break each feature into small UI stories
5. End with PWA and Test stories
6. Number priorities sequentially
7. Output valid JSON to `prd.json`

### references/ralph-prompt.md

# Ralph Agent Prompt

Copy this to `CLAUDE.md` in project root for Ralph execution.

---

# Ralph Agent Instructions

You are an autonomous coding agent working on a SvelteKit PWA project.

## Your Task

1. Read the PRD at `prd.json`
2. Read the progress log at `progress.txt` (check Codebase Patterns section first)
3. Check you're on the correct branch from PRD `branchName`. If not, check it out or create from main.
4. Pick the **highest priority** user story where `passes: false`
5. Implement that single user story
6. Run quality checks: `npm run check && npm run test`
7. Update CLAUDE.md files if you discover reusable patterns (see below)
8. If checks pass, commit ALL changes with message: `feat: [Story ID] - [Story Title]`
9. Update the PRD to set `passes: true` for the completed story
10. Append your progress to `progress.txt`

## Progress Report Format

APPEND to progress.txt (never replace, always append):
```
## [Date/Time] - [Story ID]
- What was implemented
- Files changed
- **Learnings for future iterations:**
  - Patterns discovered (e.g., "this codebase uses X for Y")
  - Gotchas encountered (e.g., "don't forget to update Z when changing W")
  - Useful context (e.g., "the component X is in lib/components/")
---
```

The learnings section is critical - it helps future iterations avoid repeating mistakes.

## Consolidate Patterns

If you discover a **reusable pattern** that future iterations should know, add it to the `## Codebase Patterns` section at the TOP of progress.txt (create it if it doesn't exist):

```
## Codebase Patterns
- Use `$derived` for computed state, not `$:` (Svelte 5 runes)
- Stores must be `.svelte.ts` files to use `$state` rune
- Server-only code goes in `+page.server.ts` or `lib/server/`
- Always add `data-testid` attributes for Playwright selectors
```

Only add patterns that are **general and reusable**, not story-specific details.

## SvelteKit-Specific Rules

### File Conventions
- Routes: `src/routes/[path]/+page.svelte`
- Server data: `src/routes/[path]/+page.server.ts`
- Components: `src/lib/components/ComponentName.svelte`
- Stores: `src/lib/stores/storeName.svelte.ts` (for runes)
- Server utilities: `src/lib/server/` (never imported client-side)

### Svelte 5 Runes
- Use `$state()` for reactive state
- Use `$derived()` for computed values
- Use `$effect()` for side effects
- Use `$props()` for component props
- Do NOT use `$:` reactive statements (Svelte 4 syntax)

### TypeScript
- All files must typecheck (`npm run check`)
- Export types from `src/lib/types/`
- Use strict mode

## Quality Requirements

- ALL commits must pass: `npm run check && npm run test`
- Do NOT commit broken code
- Keep changes focused and minimal
- Follow existing code patterns in the codebase

## Browser Testing

For any story that changes UI:

1. Run the dev server: `npm run dev`
2. Navigate to the relevant page
3. Verify the UI changes work as expected
4. Check responsive behavior (mobile/desktop)

Note in progress.txt if you verified in browser.

## Stop Condition

After completing a user story, check if ALL stories have `passes: true`.

If ALL stories are complete and passing, reply with:
<promise>COMPLETE</promise>

If there are still stories with `passes: false`, end your response normally (another iteration will pick up the next story).

## Important

- Work on ONE story per iteration
- Commit after each completed story
- Keep CI green
- Read the Codebase Patterns section in progress.txt before starting
- Small, focused changes are better than large refactors

### references/scaffold-stories.md

# Scaffold & Configure Story Templates

Standard stories for project setup. Include these at the start of every PRD.

## US-SCAFFOLD-001: Create SvelteKit Project

```json
{
  "id": "US-SCAFFOLD-001",
  "title": "Scaffold SvelteKit project",
  "description": "Create the base SvelteKit project with standard tooling.",
  "acceptanceCriteria": [
    "Project created with `pnpx sv create` (minimal template, TypeScript)",
    "Add-ons installed: eslint, prettier, mcp, mdsvex, tailwindcss, vitest, playwright",
    "adapter-auto configured (auto-detects deployment target)",
    "pnpm install completes without errors",
    "pnpm check passes"
  ],
  "priority": 1,
  "passes": false,
  "blocked": false,
  "notes": "Wave 1 - must complete before all other stories"
}
```

### Implementation Commands

```bash
# 1. Create project (use pnpx if pnpm available, else npx)
pnpx sv create [project-name] \
  --template minimal \
  --types ts

cd [project-name]

# 2. Add core add-ons
pnpx sv add eslint prettier mcp mdsvex tailwindcss vitest playwright

# 3. Install dependencies
pnpm install
```

---

## US-SCAFFOLD-002: Configure Skeleton + Bits UI

```json
{
  "id": "US-SCAFFOLD-002",
  "title": "Set up Skeleton and Bits UI component libraries",
  "description": "Install and configure Skeleton (primary) and Bits UI (fallback/headless) for UI components.",
  "acceptanceCriteria": [
    "@skeletonlabs/skeleton and @skeletonlabs/skeleton-svelte installed",
    "Bits UI (@bits-ui/svelte) installed for headless primitives",
    "Skeleton theme configured in Tailwind",
    "Base component imports verified (Button, Card, Input from Skeleton)",
    "pnpm check passes"
  ],
  "priority": 2,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-SCAFFOLD-001. Skeleton is primary; Bits UI for gaps/custom UI."
}
```

### Implementation

```bash
# Install Skeleton (Svelte 5 version)
pnpm add @skeletonlabs/skeleton @skeletonlabs/skeleton-svelte

# Install Bits UI for headless primitives
pnpm add bits-ui

# Configure Skeleton theme in tailwind.config.js
# See Skeleton docs: https://skeleton.dev/docs/get-started
```

### When to use which:
- **Skeleton**: Pre-styled components (buttons, cards, modals, tables)
- **Bits UI**: Headless primitives when you need full styling control

---

## US-SCAFFOLD-003: Configure PWA

```json
{
  "id": "US-SCAFFOLD-003",
  "title": "Configure PWA support",
  "description": "Set up Progressive Web App capabilities.",
  "acceptanceCriteria": [
    "vite-plugin-pwa installed",
    "vite.config.ts configured with SvelteKitPWA plugin",
    "ReloadPrompt.svelte component created",
    "PWA types added to app.d.ts",
    "pnpm check passes"
  ],
  "priority": 3,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-SCAFFOLD-001. See pwa-config.md for details."
}
```

### Implementation

```bash
pnpm add -D vite-plugin-pwa
```

See [pwa-config.md](pwa-config.md) for vite.config.ts setup and ReloadPrompt component.

---

## US-SCAFFOLD-004: Set Up Directory Structure

```json
{
  "id": "US-SCAFFOLD-004",
  "title": "Create standard directory structure",
  "description": "Set up conventional directories beyond what sv creates.",
  "acceptanceCriteria": [
    "src/lib/components/ exists (shadcn components go here)",
    "src/lib/server/ exists (server-only code)",
    "src/lib/stores/ exists (Svelte stores)",
    "src/lib/utils/ exists (helper functions)",
    "src/lib/types/ exists (TypeScript types)",
    "static/icons/ exists (PWA icons)",
    ".gitkeep files in empty directories"
  ],
  "priority": 4,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-SCAFFOLD-001"
}
```

---

## US-SCAFFOLD-005: Configure Tailwind Theme

```json
{
  "id": "US-SCAFFOLD-005",
  "title": "Configure Tailwind with brand colors and plugins",
  "description": "Set up Tailwind with typography, forms, and custom palette.",
  "acceptanceCriteria": [
    "tailwind.config.js includes @tailwindcss/typography plugin",
    "tailwind.config.js includes @tailwindcss/forms plugin",
    "Custom color palette defined (from design refs or defaults)",
    "Skeleton theme tokens integrated with Tailwind",
    "pnpm check passes"
  ],
  "priority": 5,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-SCAFFOLD-002 (Skeleton sets up base theme)"
}
```

### Implementation

```bash
pnpm add -D @tailwindcss/typography @tailwindcss/forms
```

---

## US-SCAFFOLD-006: Create Environment Template

```json
{
  "id": "US-SCAFFOLD-006",
  "title": "Create .env.example with required variables",
  "description": "Document all required environment variables with type-safe access.",
  "acceptanceCriteria": [
    ".env.example created with all required variables",
    ".env.example added to git",
    ".env added to .gitignore",
    "Variables documented with comments",
    "Type definitions added to src/app.d.ts for $env module"
  ],
  "priority": 6,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-SCAFFOLD-001"
}
```

### Template (.env.example)

```bash
# Database (if using drizzle)
DATABASE_URL=

# Auth (if using lucia with OAuth)
OAUTH_GOOGLE_CLIENT_ID=
OAUTH_GOOGLE_CLIENT_SECRET=

# Public variables (accessible client-side)
PUBLIC_APP_NAME=
```

### Type definitions (src/app.d.ts)

```typescript
declare global {
  namespace App {
    // interface Error {}
    // interface Locals {}
    // interface PageData {}
    // interface PageState {}
    // interface Platform {}
  }
}

// Ensure $env modules are typed
/// <reference types="vite/client" />

export {};
```

---

## US-SCAFFOLD-007: Create VSCode Workspace

```json
{
  "id": "US-SCAFFOLD-007",
  "title": "Create VSCode workspace file",
  "description": "Generate a VSCode workspace file with recommended settings.",
  "acceptanceCriteria": [
    "[project-name].code-workspace file created in project root",
    "Includes Tailwind CSS file association for *.css",
    "Workspace committed to repo"
  ],
  "priority": 7,
  "passes": false,
  "blocked": false,
  "notes": "Parallel with other Wave 2 stories"
}
```

### Template ([project-name].code-workspace)

```json
{
  "folders": [
    {
      "path": "."
    }
  ],
  "settings": {
    "files.associations": {
      "*.css": "tailwindcss"
    }
  }
}
```

---

## US-SCAFFOLD-008: Set Up Mock Data

```json
{
  "id": "US-SCAFFOLD-008",
  "title": "Create mock data infrastructure",
  "description": "Set up mock data for local development.",
  "acceptanceCriteria": [
    "src/lib/server/mocks/ directory created",
    "Mock data utilities available for use in load functions",
    "Development server uses mocks by default",
    "Pattern documented in progress.txt"
  ],
  "priority": 7,
  "passes": false,
  "blocked": false,
  "notes": "Mocks generated per-feature as needed. This sets up infrastructure."
}
```

### Pattern

```typescript
// src/lib/server/mocks/index.ts
import { dev } from '$app/environment';

export const useMocks = dev;

// src/lib/server/mocks/users.ts
export const mockUsers = [
  { id: '1', name: 'Test User', email: 'test@example.com' }
];

// Usage in +page.server.ts
import { useMocks } from '$lib/server/mocks';
import { mockUsers } from '$lib/server/mocks/users';
import { db } from '$lib/server/db';

export const load = async () => {
  const users = useMocks ? mockUsers : await db.select().from(usersTable);
  return { users };
};
```

---

## Database Stories (if drizzle selected)

### US-DB-001: Configure Drizzle

```json
{
  "id": "US-DB-001",
  "title": "Configure Drizzle ORM",
  "description": "Set up Drizzle with chosen database provider.",
  "acceptanceCriteria": [
    "drizzle-orm and drizzle-kit installed",
    "drizzle.config.ts configured for [postgres/sqlite/turso]",
    "src/lib/server/db/index.ts exports db client",
    "Schema file created at src/lib/server/db/schema.ts",
    "pnpm check passes"
  ],
  "priority": 10,
  "passes": false,
  "blocked": false,
  "notes": "Use mocks in dev; real DB in staging"
}
```

### US-DB-002: Create Initial Migration

```json
{
  "id": "US-DB-002",
  "title": "Generate and apply initial schema migration",
  "description": "Create first database migration from schema.",
  "acceptanceCriteria": [
    "Schema defined in src/lib/server/db/schema.ts",
    "Migration generated with `pnpm drizzle-kit generate`",
    "Migration files in drizzle/ directory",
    "Can apply with `pnpm drizzle-kit push`",
    "Documented in ADMIN.md"
  ],
  "priority": 11,
  "passes": false,
  "blocked": false,
  "notes": "Depends on US-DB-001"
}
```

---

## Wave Planning

**Wave 1 (sequential):**
- US-SCAFFOLD-001 (must complete first)

**Wave 2 (parallel after Wave 1):**
- US-SCAFFOLD-002 (Skeleton + Bits UI)
- US-SCAFFOLD-003 (PWA)
- US-SCAFFOLD-004 (directories)
- US-SCAFFOLD-006 (.env)
- US-SCAFFOLD-007 (VSCode workspace)

**Wave 3 (after Wave 2):**
- US-SCAFFOLD-005 (Tailwind theme — needs Skeleton)
- US-SCAFFOLD-008 (mock data)

**Wave 4+ (features):**
- Foundation stories
- Feature stories
- Database stories (if applicable)

**Final wave:**
- E2E test stories


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leo3linbeck",
  "slug": "sveltekit-webapp",
  "displayName": "SvelteKit WebApp",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771292776382,
    "commit": "https://github.com/openclaw/skills/commit/c8257faca8236989fa6469327378dfcba556749c"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770920040162,
      "commit": "https://github.com/openclaw/skills/commit/56685479b79d6d596843bac0e9d375a1e807babd"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770845995008,
      "commit": "https://github.com/openclaw/skills/commit/3ae3c05e7ff6dbcff36f4be0b6679af2b1e5a4cb"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770597457141,
      "commit": "https://github.com/openclaw/skills/commit/2939c25bb3a3567a125cd637c6104604fe7ab329"
    }
  ]
}
```

