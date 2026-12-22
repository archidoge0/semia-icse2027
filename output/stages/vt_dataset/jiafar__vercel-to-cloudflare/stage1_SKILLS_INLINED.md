---
name: vercel-to-cloudflare
description: Migrate Next.js projects from Vercel to Cloudflare Workers with Supabase/Hyperdrive support. Use when user wants to move a Next.js app off Vercel to reduce costs, deploy to Cloudflare Workers, configure Hyperdrive connection pooling, or fix Supabase connectivity issues on Cloudflare. Triggers on phrases like "migrate to Cloudflare", "Vercel too expensive", "deploy Next.js on Cloudflare Worker", "Cloudflare Hyperdrive setup", "Supabase on Cloudflare", "从Vercel迁移到Cloudflare", "Vercel太贵了", "部署到Cloudflare Worker".
---

# Vercel to Cloudflare Worker Migration

Migrate a Next.js + Supabase project from Vercel to Cloudflare Workers with Hyperdrive connection pooling.

## Quick Start

1. Run the analysis script to scan the project:
   ```bash
   python3 scripts/analyze_project.py <project-path>
   ```
2. Review the migration report
3. Run the migration script:
   ```bash
   python3 scripts/migrate.py <project-path>
   ```
4. Configure Hyperdrive: see [references/hyperdrive-setup.md](references/hyperdrive-setup.md)

## Core Migration Steps

### 1. Install @opennextjs/cloudflare adapter

```bash
npm install @opennextjs/cloudflare
```

Update `next.config.js` or `next.config.ts` if needed.

### 2. Rewrite environment variable access

All `process.env.XXX` for Cloudflare bindings (Hyperdrive, KV, D1, etc.) must use `getCloudflareContext()`:

```typescript
// BEFORE (Vercel/Node.js)
const url = process.env.DATABASE_URL;

// AFTER (Cloudflare Worker)
import { getCloudflareContext } from '@opennextjs/cloudflare';

function getConnectionInfo() {
  const env = getCloudflareContext().env;
  const hyperdrive = env.HYPERDRIVE as { connectionString?: string } | undefined;
  if (hyperdrive?.connectionString) {
    return { connectionString: hyperdrive.connectionString, source: 'hyperdrive' };
  }
  // Fallback for local dev
  const local = env.CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_HYPERDRIVE;
  if (local) {
    return { connectionString: local, source: 'hyperdrive-local' };
  }
  throw new Error('HYPERDRIVE is not configured');
}
```

### 3. Refactor global DB singleton to per-request pattern

```typescript
// BEFORE: Global singleton
import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
const client = postgres(process.env.DATABASE_URL!);
export const db = drizzle(client);

// AFTER: Per-request with React cache
import { cache } from 'react';

export const getDb = cache(() => {
  const { connectionString, source } = getConnectionInfo();
  return createDatabase({
    connectionString,
    enableSSL: source === 'hyperdrive' ? false : 'require',
  });
});
```

Then replace all `import { db }` with `import { getDb }` and add `const db = getDb()` at the start of each function.

### 4. Configure wrangler.toml

```toml
name = "my-app"
main = ".open-next/worker.js"
compatibility_date = "2024-09-23"
compatibility_flags = ["nodejs_compat"]

[[hyperdrive]]
binding = "HYPERDRIVE"
id = "<your-hyperdrive-id>"
```

## Critical Pitfalls

1. **Hyperdrive must connect to Supabase Direct Connection** (port 5432), NOT the Pooler (port 6543). Hyperdrive IS a connection pooler — connecting pooler-to-pooler causes errors.

2. **SSL must be disabled for Hyperdrive connections** — Worker ↔ Hyperdrive is internal network. Only enable SSL for direct database connections (local dev, build stage).

3. **Cannot initialize DB at module top level** — `getCloudflareContext()` only works during request handling, not at module load time.

4. **Supabase Free Tier direct connection is IPv6 only** — local dev may fail if your network doesn't support IPv6. Use the Pooler URL (port 6543) for local development.

## Detailed References

- **Hyperdrive setup & Supabase config**: Read [references/hyperdrive-setup.md](references/hyperdrive-setup.md)
- **Environment variable patterns**: Read [references/env-patterns.md](references/env-patterns.md)

## [Additional Markdown]

### references/env-patterns.md

# Environment Variable Patterns on Cloudflare Workers

## The Core Problem

Cloudflare Workers do NOT use `process.env`. Bindings (Hyperdrive, KV, D1, R2) are injected via request context.

With `@opennextjs/cloudflare`, use `getCloudflareContext()`:

```typescript
import { getCloudflareContext } from '@opennextjs/cloudflare';

// ✅ Inside a function (request context available)
export async function GET() {
  const env = getCloudflareContext().env;
  const value = env.MY_VAR;
}

// ❌ At module top level (no request context)
const env = getCloudflareContext().env; // THROWS ERROR
```

## What Still Works with process.env

`NEXT_PUBLIC_*` variables set in `wrangler.toml [vars]` are inlined at build time and available via `process.env.NEXT_PUBLIC_*` in client components.

Server-side `process.env` for simple string vars (set in `[vars]`) MAY work depending on the adapter version, but bindings (Hyperdrive, KV, etc.) NEVER appear in `process.env`.

## Migration Checklist

1. Find all `process.env.DATABASE_URL` or similar DB connection env vars
2. Replace with `getCloudflareContext().env.HYPERDRIVE.connectionString`
3. Find all top-level DB initialization → move inside functions
4. Replace `export const db = ...` with `export const getDb = cache(() => ...)`
5. Update all imports: `{ db }` → `{ getDb }` and add `const db = getDb()` in each function
6. Test locally with `wrangler dev` (uses `.dev.vars` for local connection strings)

### references/hyperdrive-setup.md

# Hyperdrive + Supabase Setup Guide

## Create Hyperdrive

```bash
# Use Supabase DIRECT connection (port 5432), NOT Pooler (6543)
npx wrangler hyperdrive create my-hyperdrive \
  --connection-string="postgresql://postgres.[project-ref]:[password]@aws-0-[region].pooler.supabase.com:5432/postgres"
```

Copy the returned Hyperdrive ID into `wrangler.toml`.

## wrangler.toml Configuration

```toml
name = "my-app"
main = ".open-next/worker.js"
compatibility_date = "2024-09-23"
compatibility_flags = ["nodejs_compat"]

[[hyperdrive]]
binding = "HYPERDRIVE"
id = "abc123..."

[vars]
# Non-sensitive env vars here
NEXT_PUBLIC_SITE_URL = "https://myapp.com"
```

## Local Development

For local dev, Hyperdrive is not available. Use Supabase Pooler URL directly:

```toml
# .dev.vars (local only, gitignored)
CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_HYPERDRIVE = "postgresql://postgres.[ref]:[pwd]@aws-0-[region].pooler.supabase.com:6543/postgres?pgbouncer=true"
```

## Why Direct Connection, Not Pooler?

Hyperdrive itself IS a connection pooler. Connecting a pooler (Hyperdrive) to another pooler (Supabase Transaction Pooler) causes protocol handshake failures.

- **Production**: Hyperdrive → Supabase Direct (5432) ✅
- **Local dev**: App → Supabase Pooler (6543) ✅
- **Production**: Hyperdrive → Supabase Pooler (6543) ❌ Fails

## SSL Configuration

| Environment | SSL Setting | Reason |
|------------|-------------|--------|
| Hyperdrive (production) | `false` | Internal Cloudflare network |
| Direct connection (build/migrate) | `'require'` | Public internet |
| Local dev via Pooler | `'require'` | Public internet |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jiafar",
  "slug": "vercel-to-cloudflare",
  "displayName": "Vercel to Cloudflare Worker Migration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771552566526,
    "commit": "https://github.com/openclaw/skills/commit/d8f328807244f2befac71f054c5709193d13ec64"
  },
  "history": []
}
```

### scripts/analyze_project.py

```python
#!/usr/bin/env python3
"""Analyze a Next.js project for Vercel-to-Cloudflare migration readiness."""

import os
import sys
import re
import json
from pathlib import Path

def find_files(root, extensions=('.ts', '.tsx', '.js', '.jsx')):
    """Find all source files."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('node_modules', '.next', '.git', 'dist', '.open-next')]
        for f in filenames:
            if any(f.endswith(ext) for ext in extensions):
                yield os.path.join(dirpath, f)

def analyze(project_path):
    root = Path(project_path).resolve()
    if not root.exists():
        print(f"❌ Path not found: {root}")
        sys.exit(1)

    issues = []
    stats = {
        'process_env_db': [],
        'global_db_singleton': [],
        'import_db': [],
        'supabase_client': [],
        'drizzle_usage': [],
        'prisma_usage': [],
    }

    for filepath in find_files(root):
        rel = os.path.relpath(filepath, root)
        try:
            content = open(filepath, 'r', encoding='utf-8', errors='ignore').read()
        except:
            continue

        # Check for process.env.DATABASE_URL
        if re.search(r'process\.env\.(DATABASE_URL|SUPABASE_URL|DB_URL|POSTGRES_URL)', content):
            stats['process_env_db'].append(rel)

        # Check for global db singleton pattern
        if re.search(r'^export\s+(const|let)\s+db\s*=', content, re.MULTILINE):
            stats['global_db_singleton'].append(rel)

        # Check for db imports
        if re.search(r"import\s+\{[^}]*\bdb\b[^}]*\}\s+from", content):
            stats['import_db'].append(rel)

        # Check for Supabase client
        if 'createClient' in content and 'supabase' in content.lower():
            stats['supabase_client'].append(rel)

        # Check for Drizzle
        if 'drizzle(' in content or 'from \'drizzle-orm' in content or 'from "drizzle-orm' in content:
            stats['drizzle_usage'].append(rel)

        # Check for Prisma
        if 'PrismaClient' in content or 'from \'@prisma' in content or 'from "@prisma' in content:
            stats['prisma_usage'].append(rel)

    # Check for existing config files
    has_wrangler = (root / 'wrangler.toml').exists() or (root / 'wrangler.json').exists()
    has_vercel = (root / 'vercel.json').exists()
    has_next_config = (root / 'next.config.ts').exists() or (root / 'next.config.js').exists() or (root / 'next.config.mjs').exists()

    # Package.json analysis
    pkg_path = root / 'package.json'
    orm = 'unknown'
    if pkg_path.exists():
        pkg = json.loads(pkg_path.read_text())
        deps = {**pkg.get('dependencies', {}), **pkg.get('devDependencies', {})}
        if 'drizzle-orm' in deps:
            orm = 'drizzle'
        elif '@prisma/client' in deps:
            orm = 'prisma'
        elif '@supabase/supabase-js' in deps:
            orm = 'supabase-js'

    # Report
    print("=" * 60)
    print("📋 Vercel → Cloudflare Migration Analysis")
    print("=" * 60)
    print(f"\n📁 Project: {root}")
    print(f"🔧 ORM: {orm}")
    print(f"📦 Has wrangler.toml: {'✅' if has_wrangler else '❌ (needs creation)'}")
    print(f"📦 Has vercel.json: {'✅' if has_vercel else '—'}")
    print(f"📦 Has next.config: {'✅' if has_next_config else '❌'}")

    print(f"\n🔍 Findings:")
    print(f"  process.env DB references: {len(stats['process_env_db'])} files")
    for f in stats['process_env_db'][:10]:
        print(f"    → {f}")

    print(f"  Global db singletons: {len(stats['global_db_singleton'])} files")
    for f in stats['global_db_singleton'][:10]:
        print(f"    → {f}")

    print(f"  Files importing db: {len(stats['import_db'])} files")
    print(f"  Supabase client usage: {len(stats['supabase_client'])} files")

    total_changes = len(stats['process_env_db']) + len(stats['global_db_singleton']) + len(stats['import_db'])
    print(f"\n📊 Estimated migration effort:")
    if total_changes < 5:
        print(f"  🟢 Small ({total_changes} files to modify)")
    elif total_changes < 20:
        print(f"  🟡 Medium ({total_changes} files to modify)")
    else:
        print(f"  🔴 Large ({total_changes} files to modify)")

    print(f"\n📝 Next steps:")
    print(f"  1. Install @opennextjs/cloudflare")
    print(f"  2. Create wrangler.toml with Hyperdrive binding")
    print(f"  3. Rewrite {len(stats['global_db_singleton'])} global DB singletons → getDb() pattern")
    print(f"  4. Update {len(stats['import_db'])} files importing db")
    print(f"  5. Replace {len(stats['process_env_db'])} process.env references")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_project.py <project-path>")
        sys.exit(1)
    analyze(sys.argv[1])
```

