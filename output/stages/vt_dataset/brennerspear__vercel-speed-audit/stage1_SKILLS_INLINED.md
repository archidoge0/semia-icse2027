---
name: vercel-speed-audit
description: Optimize Vercel build and deploy speed — audit checklist for new and existing projects.
---

# Vercel Speed Audit Skill

Optimize Vercel build and deploy speed for any project. Run as a checklist when starting new projects or auditing existing ones.

## When to Use

- **New project setup** — configure optimal defaults from day one
- **Build times creeping up** — audit and fix performance regressions
- **Deploy queue bottlenecks** — eliminate waiting on concurrent builds
- **Production incidents** — use instant rollback instead of waiting for a new build
- **Cost optimization** — balance speed vs spend on build infrastructure

## Triage First (Don't Blindly Run All 10)

Before running the full checklist, **measure and assess**:

```bash
# 1. Check current build times
cd <project> && npx vercel ls --limit 5

# 2. Check team/plan tier
npx vercel team ls
```

**Decision tree:**

| Build Time | Action |
|-----------|--------|
| **< 20s** | Only do items 0, 1, 3-5, 10. Skip GitHub Actions (#8), skip barrel file audit (#6) unless codebase is large. |
| **20-60s** | Do items 0-7, 10. GitHub Actions (#8) is optional. |
| **60s+** | Do everything. GitHub Actions (#8) becomes high-value. |

**Auth-gated app?** (All pages behind login)
→ **Skip ISR (#9)** entirely. ISR caches one response for all users — incompatible with per-user content.

**Framework:**
→ SvelteKit: Also read `docs/sveltekit.md` — includes adapter-vercel switch, prerendering, $env tips.
→ Next.js/Nuxt/Other: `docs/general.md` covers framework-agnostic items.

## Checklist (Ordered by Impact)

| # | Optimization | Impact | CLI-checkable? | Plan Required |
|---|-------------|--------|:-:|:-:|
| **0** | **Use explicit adapter** (e.g., `adapter-vercel` not `adapter-auto`) | Faster, no detection overhead | ✅ Check config | Any |
| **1** | **Turbo Build Machines** | 50-70% faster builds | ❌ Dashboard only | Pro+ |
| **2** | **On-Demand Concurrent Builds** | Eliminates deploy queue | ❌ Dashboard only | Pro+ |
| **3** | **Prerender Static Pages** | Fewer functions, faster TTFB | ✅ Audit code | Any |
| **4** | **Ignored Build Step** | Skip irrelevant builds | ✅ Check vercel.json | Any |
| **5** | **Prioritize Production Builds** | Prod deploys go first | ❌ Dashboard only | Pro+ |
| **6** | **Eliminate Barrel Files** | 10-30% build speedup | ✅ Audit code | Any |
| **7** | **Audit & Trim Dependencies** | Faster install + bundle | ✅ Run depcheck | Any |
| **8** | **GitHub Actions + `--prebuilt`** | Full cache control, skip Vercel build | ✅ Add workflow | Any |
| **9** | **ISR for Dynamic Pages** | Fewer cold starts | ✅ Audit routes | Any |
| **10** | **Instant Rollback** | Zero-downtime recovery | ✅ `vercel rollback` | Hobby: last only; Pro+: any |

**Pro plan items (#1, #2, #5):** If not on Pro, check team plan first. These are the highest-impact free wins on Pro.

## Dashboard Links (Can't Check via CLI)

For a team called `<team-slug>`:
- **Turbo machines:** `https://vercel.com/<team-slug>/<project>/settings` → General → Build Machine
- **Concurrent builds:** `https://vercel.com/teams/<team-slug>/settings` → Build Queue
- **Prioritize prod:** `https://vercel.com/<team-slug>/<project>/settings` → Git → Production prioritization

## Docs

- **[docs/checklist.md](docs/checklist.md)** — Full detailed checklist with how-to for each item
- **[docs/sveltekit.md](docs/sveltekit.md)** — SvelteKit-specific optimizations
- **[docs/general.md](docs/general.md)** — Framework-agnostic Vercel optimizations
- **[docs/github-actions-prebuilt.md](docs/github-actions-prebuilt.md)** — GitHub Actions + `vercel deploy --prebuilt` guide

## Lessons Learned

Real-world findings from running all 10 checks on a SvelteKit project with 16-18s builds:

1. **Half the checklist was overkill** — builds were already fast. Triage step now prevents wasted effort.
2. **ISR is irrelevant for auth-gated apps** — every page served per-user content. Added decision tree.
3. **`adapter-auto` → `adapter-vercel` was a missed win** — not in original 10 but came up in dep audit. Now item #0.
4. **Dashboard-only settings are the highest-impact items** (Turbo, concurrent, priority) but can't be verified via CLI. Added direct links.
5. **GitHub Actions + prebuilt only worth it at 60s+** — for fast builds, the Vercel Git integration is simpler and equally fast.
6. **The dep audit found the project was already lean** (11 deps, 84MB node_modules, 472K client bundle). Only one unused dep (clsx).
7. **Team/plan tier gates most high-impact items** — checking plan should be step 1.

## Quick Start

1. **Triage:** Measure build times + check plan tier
2. **Run applicable items** from the checklist based on decision tree
3. If SvelteKit, also review `docs/sveltekit.md`
4. Track findings in a report file (e.g., `vercel-speed-report.md`)
5. For complex CI needs, follow `docs/github-actions-prebuilt.md`

## [Additional Markdown]

### docs/checklist.md

# Vercel Speed Optimization — Detailed Checklist

---

## 1. Turbo Build Machines

**What:** Vercel offers upgraded build infrastructure with more CPU and RAM. Turbo machines use higher-spec hardware that dramatically reduces build times.

**Why it matters:** Build time is the single biggest contributor to deploy latency. A 50-70% reduction means a 3-minute build drops to ~1 minute.

**How to check:**
- Go to Project → Settings → General → Build & Development Settings
- Check "Build Machine" setting — if it says "Standard", you're leaving speed on the table
- Compare recent build times in the Deployments tab

**How to implement:**
1. Project Settings → General → Build Machine → select **Turbo**
2. No code changes required
3. Monitor the next few builds to confirm improvement

**Expected impact:** 50-70% faster builds. This is the single highest-ROI change.

**Cost:** Turbo is included on Pro plans. On Enterprise, check your contract. Turbo builds consume more "build minutes" per wall-clock minute (typically 2x multiplier on usage).

---

## 2. On-Demand Concurrent Builds

**What:** By default, Vercel queues builds — only one runs at a time per project. Concurrent builds let multiple deployments build simultaneously.

**Why it matters:** In active development with multiple PRs, builds stack up. A 3-build queue means the last PR waits 9+ minutes before its deploy even starts.

**How to check:**
- Look at the Deployments tab — if you see "Queued" status on deployments, you're being bottlenecked
- Settings → General → check concurrent build limits

**How to implement:**
1. Go to Team Settings → Billing → look for Concurrent Builds add-on
2. On Pro: purchase additional concurrent build slots ($50/slot/month)
3. On Enterprise: request increase from your account team

**Expected impact:** Eliminates queue wait times entirely. Doesn't make individual builds faster, but dramatically improves throughput during active development.

**Cost:** $50/additional concurrent build slot/month on Pro.

---

## 3. Prerender Static Pages

**What:** Mark pages that don't need server-side rendering as static/prerendered. They become static HTML files instead of serverless functions.

**Why it matters:**
- Fewer serverless functions = faster builds (less to bundle/deploy)
- Static pages serve from CDN edge = instant TTFB
- No cold starts for prerendered pages
- Reduced function count keeps you under limits

**How to check:**
- Review your routes — any page that shows the same content for all users is a candidate
- Check your build output for function count vs static file count
- Look for pages that fetch data at build time only (docs, marketing, blog posts)

**How to implement:**
- Framework-specific (see `sveltekit.md` for SvelteKit)
- General principle: add `export const prerender = true` or equivalent
- For pages with dynamic data that changes infrequently, use ISR instead (item #9)

**Expected impact:** Each prerendered page = one fewer serverless function. For content-heavy sites, this can reduce function count by 50-90%.

---

## 4. Ignored Build Step

**What:** Configure Vercel to skip builds entirely when changes don't affect the project. Uses a script or folder-based check to decide whether to build.

**Why it matters:** In monorepos or when non-code files change (README, docs, CI configs), running a full build wastes time and build minutes.

**How to check:**
- Look at recent deployments — how many were triggered by changes that didn't affect the app?
- Check if you're in a monorepo with other projects

**How to implement:**
1. Project Settings → Git → Ignored Build Step
2. Options:
   - **Folder-based:** Use Vercel's built-in `git diff` — only builds if files in specified folders changed
   - **Custom script:** Write a bash script that exits `0` to skip or `1` to build
   ```bash
   #!/bin/bash
   # .vercel/ignore-build.sh
   # Skip build if only docs changed
   git diff HEAD^ HEAD --quiet -- src/ package.json svelte.config.js
   ```
3. Or use the `vercel.json` `ignoreCommand`:
   ```json
   {
     "ignoreCommand": "git diff HEAD^ HEAD --quiet -- src/ static/ package.json"
   }
   ```

**Expected impact:** Eliminates unnecessary builds entirely. In monorepos, can skip 30-60% of triggered builds.

---

## 5. Prioritize Production Builds

**What:** Configure Vercel to prioritize production (main branch) builds over preview deployments.

**Why it matters:** When the build queue is busy, you want production deploys to jump the line. A hotfix shouldn't wait behind 5 preview deploys.

**How to check:**
- Team Settings → check if production prioritization is enabled
- Look at deployment history — are production deploys getting queued behind previews?

**How to implement:**
1. Team Settings → General → Enable "Prioritize Production Builds"
2. This is a team-level setting, not per-project
3. On Pro plan, this is available by default

**Expected impact:** Production deploys go to the front of the queue. Combined with concurrent builds (#2), production deploys should never wait.

---

## 6. Eliminate Barrel Files

**What:** Barrel files are `index.ts` files that re-export from multiple modules (`export * from './Button'`). Bundlers must parse the entire barrel to resolve any single import.

**Why it matters:** Barrel files defeat tree-shaking and force the bundler to load entire module graphs. Importing one util from a barrel file can pull in hundreds of modules during build analysis.

**How to check:**
- Search for `index.ts` or `index.js` files that only contain re-exports
- Look for import patterns like `import { something } from '@/components'` (importing from a directory index)
- Run a build with `--debug` or timing output to identify slow modules

**How to implement:**
1. Replace barrel imports with direct imports:
   ```typescript
   // Before (barrel)
   import { Button, Input, Modal } from '@/components'

   // After (direct)
   import { Button } from '@/components/Button'
   import { Input } from '@/components/Input'
   import { Modal } from '@/components/Modal'
   ```
2. Delete barrel `index.ts` files or convert them to explicit named exports
3. Use ESLint rule `no-barrel-files` or similar to prevent reintroduction
4. For libraries you don't control, check if they offer deep import paths

**Expected impact:** 10-30% build speedup depending on how many barrel files exist. Largest impact in projects with big component libraries.

---

## 7. Audit & Trim Dependencies

**What:** Review `node_modules` for unnecessary, duplicate, or oversized packages. Remove what you don't need, replace heavy packages with lighter alternatives.

**Why it matters:**
- Install time is part of every build (often 30-60 seconds)
- Large `node_modules` = more to cache/restore
- Unused dependencies still get installed and can slow bundling
- Duplicate packages (different versions of same lib) waste time

**How to check:**
```bash
# Check total node_modules size
du -sh node_modules

# Find largest packages
du -sh node_modules/* | sort -rh | head -20

# Check for duplicates
npx depcheck        # Find unused dependencies
npx npm-check       # Interactive update/remove
```

**How to implement:**
1. Run `npx depcheck` and remove unused packages
2. Check for lighter alternatives:
   - `moment` → `date-fns` or `dayjs`
   - `lodash` → `lodash-es` (tree-shakeable) or native methods
   - `axios` → native `fetch`
3. Pin dependencies to avoid unnecessary resolution
4. Use `pnpm` for faster installs and deduplication (if not already)

**Expected impact:** 10-40% faster install step. Varies wildly by project.

---

## 8. GitHub Actions + `--prebuilt` Deploy Pattern

**What:** Build your project in GitHub Actions (where you control caching and parallelism) then deploy the pre-built output to Vercel using `vercel deploy --prebuilt`.

**Why it matters:**
- Full control over build caching (GitHub Actions cache is more flexible)
- Can run tests, linting, and build in parallel
- Build on faster/custom runners if needed
- Avoid Vercel's build queue entirely — you're deploying already-built output
- Can use CI cache across branches (Vercel cache is per-branch)

**How to check:**
- Are you currently using Vercel's built-in Git integration for builds?
- Do your builds have a significant install/cache-restore step?
- Do you need custom CI steps before deploying?

**How to implement:**
See [docs/github-actions-prebuilt.md](github-actions-prebuilt.md) for the full guide with workflow YAML.

**Expected impact:** 30-60% faster end-to-end deploy time when combined with aggressive caching. Biggest wins in monorepos and projects with expensive test suites.

---

## 9. ISR for Cacheable Dynamic Pages

**What:** Incremental Static Regeneration (ISR) lets you serve cached responses for dynamic pages, regenerating them in the background after a configured interval.

**Why it matters:**
- Pages that change infrequently (product pages, user profiles, dashboards) don't need to render on every request
- ISR gives you the speed of static with the freshness of dynamic
- Reduces serverless function invocations = lower cost and fewer cold starts

**How to check:**
- Review your routes — which dynamic pages could tolerate 60s/5min/1hr staleness?
- Check your serverless function invocation count in Vercel dashboard
- Look for pages where users wouldn't notice a 60-second delay in content updates

**How to implement:**
- Framework-specific (see `sveltekit.md` for SvelteKit ISR config)
- General principle: add ISR config to route handlers with an appropriate revalidation interval
- Start conservative (60s) and increase as you gain confidence

**Expected impact:** 80-95% reduction in function invocations for ISR-enabled routes. Dramatic improvement in TTFB for cached responses.

---

## 10. Instant Rollback

**What:** Vercel's Instant Rollback lets you revert to a previous deployment in seconds, without triggering a new build.

**Why it matters:**
- Bad deploy? Rollback in <1 second instead of waiting 2-5 minutes for a revert build
- No build queue, no build time — it's literally re-pointing the production alias
- Critical for incidents where every second of downtime matters

**How to check:**
- Ensure your team knows this feature exists (it's often forgotten in incident response)
- Test it once on a non-critical deploy to build muscle memory
- Verify your previous deployments are still available (Vercel retains them)

**How to implement:**
1. Go to Deployments → find the last known-good deployment
2. Click the three-dot menu → "Promote to Production"
3. Or use CLI: `vercel promote <deployment-url>`
4. The rollback is instant — no build, no wait

**Best practices:**
- Document the rollback procedure in your incident response runbook
- Set up Vercel deployment protection rules so only certain team members can promote
- Consider automating rollback triggers (e.g., if error rate spikes post-deploy)

**Expected impact:** Recovery time drops from minutes to seconds. Not a build speed optimization per se, but eliminates the need for emergency rebuilds.

### docs/general.md

# Framework-Agnostic Vercel Optimizations

Optimizations that apply to any project deployed on Vercel, regardless of framework.

---

## Build Cache Mechanics

Vercel caches `node_modules` and framework-specific build caches between deployments.

### How It Works

1. **Dependency cache:** `node_modules` is cached based on lockfile hash (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`)
2. **Build cache:** Framework build outputs (`.next/cache`, `.svelte-kit`, `.nuxt`) are cached between deploys
3. **Cache scope:** Caches are per-project, per-branch (production branch has its own cache)
4. **Cache invalidation:** Changing the lockfile invalidates the dependency cache; some framework caches auto-invalidate on config changes

### Optimizing Cache Hit Rate

- **Pin dependency versions** — avoid `^` ranges that cause unnecessary lockfile churn
- **Use `pnpm`** — faster installs and better deduplication than npm
- **Don't `npm ci --force`** — this invalidates the entire cache
- **Keep lockfiles stable** — separate dependency update PRs from feature work

### Cache Debugging

In Vercel build logs, look for:
- `"Cache found"` → cache hit, fast install
- `"Cache not found"` → full install, slower
- `"Cache expired"` → forced invalidation

### Force Cache Clear

If builds are broken due to stale cache:
- Redeploy with "Clear Cache and Deploy" option in the Vercel dashboard
- Or use: `vercel --force`

---

## Machine Tiers & Pricing

Vercel offers different build machine tiers with varying performance.

### Available Tiers

| Tier | vCPUs | RAM | Speed | Availability |
|------|-------|-----|-------|-------------|
| **Standard** | 4 vCPU | 8 GB | Baseline | All plans |
| **Turbo** | 16 vCPU | 32 GB | 50-70% faster | Pro & Enterprise |

### Cost Implications

- **Hobby:** Standard only, 6,000 build minutes/month
- **Pro ($20/user/month):**
  - Standard: included in base plan
  - Turbo: consumes build minutes at 2x rate (1 wall-minute = 2 build-minutes)
  - Base: 24,000 build minutes/month
  - Additional: $10 per 1,000 minutes
- **Enterprise:** Custom pricing, typically includes Turbo

### When Turbo Doesn't Help

Turbo machines won't help if your build bottleneck is:
- Network I/O (fetching data from external APIs during build)
- Vercel's internal deploy step (uploading artifacts)
- Queue wait time (need concurrent builds instead)

### Recommendation

Always enable Turbo on Pro/Enterprise. The 2x minute multiplier is almost always worth the 50-70% wall-clock speedup. A 3-minute build at 2x rate = 6 build-minutes but only 1.5 minutes of waiting.

---

## Concurrent Builds

### Default Behavior

- **Hobby:** 1 concurrent build
- **Pro:** 1 concurrent build (upgradeable)
- **Enterprise:** Custom

### Adding Concurrent Builds

- Pro plan: $50/additional slot/month
- Each slot allows one more simultaneous build across all team projects

### How Queuing Works

When all build slots are busy:
1. New builds enter a FIFO queue
2. Production builds can be prioritized (see setting below)
3. Queued builds show "Queued" status in dashboard
4. There's no timeout — builds wait indefinitely

### Cancellation Strategy

Reduce queue pressure by canceling redundant builds:

```json
// vercel.json
{
  "autoCancel": true
}
```

This cancels in-progress preview builds when a new commit is pushed to the same branch. Production builds are never auto-canceled.

---

## Preview Deploy Management

Preview deploys (one per PR/branch) can consume significant build resources.

### Reducing Preview Deploy Overhead

1. **Auto-cancel redundant previews** — enable in `vercel.json` (see above)
2. **Ignored Build Step** — skip builds for non-code changes
3. **Limit preview branches** — use Vercel's Git configuration to only build specific branches:
   ```json
   // vercel.json
   {
     "git": {
       "deploymentEnabled": {
         "main": true,
         "staging": true,
         "feature/*": true,
         "docs/*": false
       }
     }
   }
   ```
4. **Comment-triggered deploys** — use GitHub Actions to only deploy previews when requested (via `/deploy` comment)

### Preview Protection

Password-protect previews to prevent unauthorized access without blocking builds:

```json
// vercel.json
{
  "deploymentProtection": {
    "preview": "standard_protection"
  }
}
```

---

## Edge Config

Vercel Edge Config is a global, low-latency key-value data store.

### What It Is

- Ultra-fast reads (~1ms) from the edge
- Ideal for feature flags, A/B test configs, redirect maps, maintenance mode toggles
- Changes propagate globally in ~seconds (no redeploy needed)

### Why It Matters for Speed

- **No redeploy for config changes** — toggle features without building
- **No function invocation** — Edge Config reads don't count as function calls
- **Sub-millisecond reads** — faster than hitting a database or API

### Setup

```bash
# Install the SDK
npm install @vercel/edge-config

# Create an Edge Config in dashboard: Storage → Edge Config → Create
```

### Usage

```typescript
import { get } from '@vercel/edge-config';

// In any server-side code or middleware
const isMaintenanceMode = await get('maintenance_mode');
const featureFlags = await get('feature_flags');
```

### Use Cases for Build Speed

- **Feature flags** — deploy code behind flags, enable later without redeploy
- **Redirect maps** — update redirects without rebuilding
- **Kill switches** — disable features instantly during incidents
- **Gradual rollouts** — percentage-based feature rollouts without any builds

---

## Environment Variables Best Practices

### Build-Time vs Runtime

| Type | When Resolved | Example |
|------|--------------|---------|
| Build-time | During `vercel build` | `NEXT_PUBLIC_*`, `$env/static/*` |
| Runtime | On each request | `process.env.*`, `$env/dynamic/*` |

### Recommendations

- Use build-time env vars for anything that doesn't change between deploys (API URLs, public keys, feature flags)
- Use runtime env vars only for secrets that rotate or values that need to change without rebuilding
- Build-time vars enable dead-code elimination and smaller bundles

### Vercel-Specific

```bash
# Set env var for all environments
vercel env add MY_VAR production preview development

# IMPORTANT: Use printf, not echo (echo adds trailing newline)
printf 'my-value' | vercel env add MY_VAR production
```

---

## Output File Tracing

Vercel uses NFT (Node File Trace) to determine which files each serverless function needs. Smaller traces = faster deploys.

### How to Optimize

1. **Avoid dynamic requires** — `require(variable)` forces inclusion of everything in the directory
2. **Use specific imports** — `import { specific } from 'package/specific'` instead of `import package from 'package'`
3. **External packages** — for Next.js, use `outputFileTracingExcludes` to exclude unnecessary files:
   ```javascript
   // next.config.js
   module.exports = {
     outputFileTracingExcludes: {
       '/api/*': ['./node_modules/@swc/**'],
     },
   };
   ```

### Debugging Trace Size

Check `.vercel/output/functions/` after building locally with `vercel build` to see function sizes.

---

## Monorepo Optimization

### Turborepo Integration

If using a monorepo with Turborepo:

```json
// turbo.json
{
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": [".svelte-kit/**", ".next/**", "dist/**"]
    }
  }
}
```

Vercel detects Turborepo and uses Remote Caching automatically on Pro/Enterprise plans.

### Root Directory Configuration

Set the correct root directory for your app in Vercel project settings:
- Project Settings → General → Root Directory
- This ensures Vercel only installs and builds the relevant workspace

### Ignored Build Step for Monorepos

Use `npx turbo-ignore` as your ignored build step — it checks if the current app or its dependencies changed:

```json
// vercel.json (in the app directory)
{
  "ignoreCommand": "npx turbo-ignore"
}
```

### docs/github-actions-prebuilt.md

# GitHub Actions + `vercel deploy --prebuilt` Guide

Build in GitHub Actions, deploy pre-built output to Vercel. Full control over caching, testing, and parallelism.

---

## Why This Pattern?

| Aspect | Vercel Native Build | GitHub Actions + Prebuilt |
|--------|-------------------|--------------------------|
| **Cache control** | Vercel-managed, per-branch | Full control, cross-branch |
| **Parallelism** | Sequential (build then deploy) | Parallel (test + build + lint) |
| **Build machines** | Standard or Turbo | GitHub-hosted or self-hosted runners |
| **Queue** | Shared build queue | No queue (unlimited Actions concurrency) |
| **Custom steps** | Limited (build command only) | Anything you want |
| **Cost** | Build minutes | GitHub Actions minutes (2,000 free/month) |

---

## Prerequisites

1. **Vercel CLI** installed in CI
2. **Vercel project linked** (you'll need project ID and org ID)
3. **Vercel token** for authentication

### Getting Credentials

```bash
# Install Vercel CLI locally
npm i -g vercel

# Link your project (creates .vercel/project.json)
vercel link

# Get your token from https://vercel.com/account/tokens
# Create a token with appropriate scope
```

You'll need these as GitHub secrets:
- `VERCEL_TOKEN` — your Vercel API token
- `VERCEL_ORG_ID` — from `.vercel/project.json`
- `VERCEL_PROJECT_ID` — from `.vercel/project.json`

---

## Production Deploy Workflow

```yaml
# .github/workflows/deploy-production.yml
name: Deploy to Production

on:
  push:
    branches: [main]

concurrency:
  group: production-deploy
  cancel-in-progress: false  # Don't cancel production deploys

env:
  VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}
  VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'
      - run: pnpm install --frozen-lockfile
      - run: pnpm test
      - run: pnpm lint

  deploy:
    runs-on: ubuntu-latest
    needs: test  # Only deploy if tests pass
    steps:
      - uses: actions/checkout@v4

      - uses: pnpm/action-setup@v4

      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'

      - name: Install dependencies
        run: pnpm install --frozen-lockfile

      - name: Install Vercel CLI
        run: pnpm add -g vercel

      - name: Pull Vercel environment
        run: vercel pull --yes --environment=production --token=${{ secrets.VERCEL_TOKEN }}

      - name: Build project
        run: vercel build --prod --token=${{ secrets.VERCEL_TOKEN }}

      - name: Deploy prebuilt output
        run: |
          DEPLOY_URL=$(vercel deploy --prebuilt --prod --token=${{ secrets.VERCEL_TOKEN }})
          echo "Deployed to: $DEPLOY_URL"
          echo "DEPLOY_URL=$DEPLOY_URL" >> $GITHUB_ENV
```

---

## Preview Deploy Workflow

```yaml
# .github/workflows/deploy-preview.yml
name: Deploy Preview

on:
  pull_request:
    types: [opened, synchronize, reopened]

concurrency:
  group: preview-${{ github.head_ref }}
  cancel-in-progress: true  # Cancel outdated preview builds

env:
  VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}
  VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: pnpm/action-setup@v4

      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'

      - name: Install dependencies
        run: pnpm install --frozen-lockfile

      - name: Install Vercel CLI
        run: pnpm add -g vercel

      - name: Pull Vercel environment
        run: vercel pull --yes --environment=preview --token=${{ secrets.VERCEL_TOKEN }}

      - name: Build project
        run: vercel build --token=${{ secrets.VERCEL_TOKEN }}

      - name: Deploy prebuilt output
        id: deploy
        run: |
          DEPLOY_URL=$(vercel deploy --prebuilt --token=${{ secrets.VERCEL_TOKEN }})
          echo "url=$DEPLOY_URL" >> $GITHUB_OUTPUT

      - name: Comment PR with deploy URL
        uses: actions/github-script@v7
        with:
          script: |
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: `🚀 Preview deployed: ${{ steps.deploy.outputs.url }}`
            });
```

---

## Advanced: Parallel Test + Build

Run tests and build simultaneously, only deploy if both pass:

```yaml
# .github/workflows/deploy-parallel.yml
name: Parallel Test & Deploy

on:
  push:
    branches: [main]

env:
  VERCEL_ORG_ID: ${{ secrets.VERCEL_ORG_ID }}
  VERCEL_PROJECT_ID: ${{ secrets.VERCEL_PROJECT_ID }}

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'
      - run: pnpm install --frozen-lockfile
      - run: pnpm test

  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'
      - run: pnpm install --frozen-lockfile
      - run: pnpm lint

  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: 'pnpm'
      - run: pnpm install --frozen-lockfile

      - name: Install Vercel CLI
        run: pnpm add -g vercel

      - name: Pull Vercel environment
        run: vercel pull --yes --environment=production --token=${{ secrets.VERCEL_TOKEN }}

      - name: Build project
        run: vercel build --prod --token=${{ secrets.VERCEL_TOKEN }}

      - name: Upload build artifact
        uses: actions/upload-artifact@v4
        with:
          name: vercel-output
          path: .vercel/output
          retention-days: 1

  deploy:
    runs-on: ubuntu-latest
    needs: [test, lint, build]  # All three must pass
    steps:
      - uses: actions/checkout@v4

      - name: Install Vercel CLI
        run: npm i -g vercel

      - name: Download build artifact
        uses: actions/download-artifact@v4
        with:
          name: vercel-output
          path: .vercel/output

      - name: Deploy prebuilt output
        run: |
          DEPLOY_URL=$(vercel deploy --prebuilt --prod --token=${{ secrets.VERCEL_TOKEN }})
          echo "Deployed to: $DEPLOY_URL"
```

---

## Caching Strategies

### pnpm Store Cache

The `actions/setup-node` with `cache: 'pnpm'` handles basic dependency caching. For more control:

```yaml
- name: Get pnpm store directory
  id: pnpm-cache
  run: echo "STORE_PATH=$(pnpm store path)" >> $GITHUB_OUTPUT

- uses: actions/cache@v4
  with:
    path: ${{ steps.pnpm-cache.outputs.STORE_PATH }}
    key: ${{ runner.os }}-pnpm-store-${{ hashFiles('**/pnpm-lock.yaml') }}
    restore-keys: |
      ${{ runner.os }}-pnpm-store-
```

### Framework Build Cache

Cache framework-specific build artifacts across runs:

```yaml
# SvelteKit
- uses: actions/cache@v4
  with:
    path: .svelte-kit
    key: ${{ runner.os }}-sveltekit-${{ hashFiles('src/**', 'svelte.config.js') }}
    restore-keys: |
      ${{ runner.os }}-sveltekit-

# Next.js
- uses: actions/cache@v4
  with:
    path: .next/cache
    key: ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-${{ hashFiles('src/**') }}
    restore-keys: |
      ${{ runner.os }}-nextjs-${{ hashFiles('**/package-lock.json') }}-
```

---

## Disabling Vercel's Git Integration

When using GitHub Actions for builds, you should disable Vercel's automatic Git-triggered builds to avoid duplicate deployments.

### Option 1: Disable in Vercel Dashboard

Project Settings → Git → uncheck "Auto-deploy" for all branches.

### Option 2: Ignored Build Step (Safer)

Keep the Git integration but skip all builds:

```json
// vercel.json
{
  "ignoreCommand": "exit 0"
}
```

This way Vercel still creates deployment records but doesn't run builds. Your GitHub Actions handle the actual building and deploying.

### Option 3: Selective

Only disable for specific branches:

```json
{
  "git": {
    "deploymentEnabled": {
      "main": false,
      "feature/*": false
    }
  }
}
```

---

## Troubleshooting

### "No Output Directory" Error

Make sure `vercel build` completed successfully and `.vercel/output/` exists before running `vercel deploy --prebuilt`.

### Environment Variables Missing

`vercel pull` downloads env vars into `.vercel/.env.*` files. Make sure this step runs before `vercel build`.

### Token Permissions

Create a Vercel token with sufficient scope:
- For personal projects: any token works
- For team projects: token must belong to a team member with deploy permissions
- Scope the token to the specific team if possible

### Build Output Too Large

GitHub Actions artifacts have a 500MB limit (10GB for paid plans). If your `.vercel/output` is huge:
- Check for unnecessary files in the output
- Use `.vercelignore` to exclude test fixtures, docs, etc.
- Consider if all routes need to be serverless functions (prerender more)

### Concurrent Deployments

Use GitHub Actions `concurrency` groups to prevent race conditions:

```yaml
concurrency:
  group: deploy-${{ github.ref }}
  cancel-in-progress: true  # For previews
  # cancel-in-progress: false  # For production
```

### docs/sveltekit.md

# SvelteKit-Specific Vercel Optimizations

Optimizations that are specific to SvelteKit projects deployed on Vercel.

---

## adapter-vercel Configuration

The `@sveltejs/adapter-vercel` package controls how SvelteKit outputs are mapped to Vercel's infrastructure.

### Basic Setup

```javascript
// svelte.config.js
import adapter from '@sveltejs/adapter-vercel';

export default {
  kit: {
    adapter: adapter({
      // Runtime: 'nodejs22.x' recommended for latest features
      runtime: 'nodejs22.x',

      // Split routes into separate serverless functions
      // true = one function per route (better cold starts, more granular)
      // false = single function for all routes (simpler, shared cold starts)
      split: false,

      // Memory allocation (MB) — lower = cheaper, higher = faster
      memory: 1024,

      // Max execution duration (seconds)
      maxDuration: 10,

      // Regions — deploy functions close to your users/database
      regions: ['iad1'], // US East (default)

      // ISR configuration (see ISR section below)
      isr: false,
    })
  }
};
```

### Route-Level Configuration

Override adapter settings per-route using `+server.js` or `+page.server.js`:

```typescript
// src/routes/api/heavy-computation/+server.ts
export const config = {
  runtime: 'nodejs22.x',
  memory: 3008,      // More memory for heavy routes
  maxDuration: 30,    // Longer timeout
  regions: ['iad1'],
};
```

### Split vs Single Function

| Setting | Pros | Cons |
|---------|------|------|
| `split: false` (default) | Shared warm instances, simpler | One cold start affects all routes |
| `split: true` | Granular scaling, independent cold starts | More functions to manage, more cold starts initially |

**Recommendation:** Start with `split: false`. Switch to `split: true` if you have routes with very different resource needs (e.g., a heavy API endpoint vs lightweight pages).

---

## Prerendering

SvelteKit has first-class prerendering support. Every page that can be prerendered should be.

### Page-Level Prerendering

```typescript
// src/routes/about/+page.ts
export const prerender = true;
```

### Layout-Level Prerendering

Apply to all child routes:

```typescript
// src/routes/(marketing)/+layout.ts
export const prerender = true;
```

### Global Prerender Default

```typescript
// src/routes/+layout.ts
// Prerender everything by default, opt-out where needed
export const prerender = true;
```

Then opt out for dynamic routes:

```typescript
// src/routes/dashboard/+page.ts
export const prerender = false;
```

### Prerender Crawling

SvelteKit crawls your prerendered pages for links and prerenders those too. Configure in `svelte.config.js`:

```javascript
export default {
  kit: {
    prerender: {
      // Crawl links found in prerendered pages
      crawl: true,
      // Explicit entries to start crawling from
      entries: ['/', '/about', '/blog'],
      // Handle HTTP errors during prerendering
      handleHttpError: 'warn', // or 'fail'
    }
  }
};
```

### What to Prerender

✅ **Prerender these:**
- Marketing/landing pages
- Blog posts and documentation
- About, contact, terms, privacy pages
- Any page with content that only changes at build time

❌ **Don't prerender these:**
- User dashboards (personalized)
- Pages behind authentication
- Pages with real-time data
- Search results pages

---

## $env/static vs $env/dynamic

This is a subtle but important optimization for build and runtime performance.

### `$env/static/private` and `$env/static/public`

```typescript
// Inlined at BUILD TIME — becomes a literal string in the bundle
import { DATABASE_URL } from '$env/static/private';
import { PUBLIC_API_URL } from '$env/static/public';
```

- **Pros:** Zero runtime cost, enables dead-code elimination, smaller bundles
- **Cons:** Requires rebuild to change values
- **Use for:** API URLs, feature flags, app version, anything that changes only at deploy time

### `$env/dynamic/private` and `$env/dynamic/public`

```typescript
// Read at RUNTIME from process.env
import { env } from '$env/dynamic/private';
const dbUrl = env.DATABASE_URL;
```

- **Pros:** Can change without rebuilding (via Vercel env var UI)
- **Cons:** Runtime lookup on every request, can't tree-shake
- **Use for:** Secrets that rotate, values that might change between deploys

### Recommendation

Default to `$env/static/*`. Only use `$env/dynamic/*` when you genuinely need runtime flexibility. This reduces bundle size and improves cold start times.

---

## ISR Configuration

Incremental Static Regeneration in SvelteKit via adapter-vercel.

### Global ISR

```javascript
// svelte.config.js
export default {
  kit: {
    adapter: adapter({
      isr: {
        // Revalidate every 60 seconds
        expiration: 60,
        // Allow on-demand revalidation via deploy hooks
        bypassToken: process.env.ISR_BYPASS_TOKEN,
      }
    })
  }
};
```

### Per-Route ISR

```typescript
// src/routes/blog/[slug]/+page.server.ts
export const config = {
  isr: {
    expiration: 300, // Revalidate every 5 minutes
  }
};
```

### ISR with Dynamic Paths

```typescript
// src/routes/products/[id]/+page.server.ts
export const config = {
  isr: {
    expiration: 60,
    // Pre-generate these paths at build time
    // Others generated on first request
  }
};

// The load function still runs — ISR caches its output
export async function load({ params }) {
  const product = await fetchProduct(params.id);
  return { product };
}
```

### On-Demand Revalidation

Trigger revalidation for specific paths without waiting for expiration:

```bash
# Revalidate a specific path
curl "https://your-site.vercel.app/blog/my-post?x-prerender-revalidate=YOUR_BYPASS_TOKEN"
```

---

## Edge vs Serverless

SvelteKit on Vercel can run routes as either Edge Functions or Serverless Functions.

### Edge Functions

```typescript
// src/routes/api/fast/+server.ts
export const config = {
  runtime: 'edge',
};
```

**Pros:**
- ~0ms cold start
- Runs in all regions simultaneously
- Lower latency for global users

**Cons:**
- Limited Node.js API (no `fs`, limited `crypto`)
- 128KB code size limit (after bundling)
- Can't use most npm packages that rely on Node.js APIs
- Limited execution time

**Use for:** Simple API routes, redirects, A/B testing, auth middleware, lightweight transformations.

### Serverless Functions

```typescript
// src/routes/api/heavy/+server.ts
export const config = {
  runtime: 'nodejs22.x',
};
```

**Pros:**
- Full Node.js API
- Up to 250MB code size
- Can use any npm package
- Configurable memory (128MB–3008MB)

**Cons:**
- Cold starts (100ms–2s depending on bundle size)
- Runs in configured region(s) only

**Use for:** Database queries, heavy computation, file processing, anything requiring full Node.js.

### Recommendation for SvelteKit

- **Default to serverless** (`nodejs22.x`) — it's the most compatible
- **Use edge** selectively for latency-critical, lightweight routes
- **Don't use edge** for routes that import database clients, ORMs, or heavy libraries
- SvelteKit's `handle` hook in `hooks.server.ts` runs as the configured default runtime — keep it lightweight if using edge

---

## Build Output Optimization

### Minimize Server-Side Dependencies

SvelteKit bundles server-side code separately. Minimize what goes into the server bundle:

```typescript
// Use dynamic imports for heavy server-only dependencies
export async function load() {
  const { processImage } = await import('$lib/server/image-processor');
  return { image: await processImage() };
}
```

### Vite Configuration

```typescript
// vite.config.ts
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

export default defineConfig({
  plugins: [sveltekit()],
  build: {
    // Increase chunk size warning limit if you've audited your bundles
    chunkSizeWarningLimit: 1000,
    rollupOptions: {
      output: {
        // Manual chunk splitting for better caching
        manualChunks: {
          // Group vendor libs that change infrequently
          // 'vendor': ['some-large-lib'],
        }
      }
    }
  }
});
```

### Dependency Optimization

```typescript
// vite.config.ts
export default defineConfig({
  plugins: [sveltekit()],
  optimizeDeps: {
    // Pre-bundle these for faster dev AND faster prod builds
    include: ['lodash-es', 'date-fns'],
    // Exclude packages that cause issues with pre-bundling
    exclude: ['@sveltejs/kit'],
  }
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brennerspear",
  "slug": "vercel-speed-audit",
  "displayName": "Vercel Speed Audit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771989503920,
    "commit": "https://github.com/openclaw/skills/commit/18d489f3d07953efd641f5882cf1161a992220b5"
  },
  "history": []
}
```

