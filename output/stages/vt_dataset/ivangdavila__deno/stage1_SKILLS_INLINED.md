---
name: Deno
slug: deno
version: 1.0.0
description: "Build with Deno runtime avoiding permission gotchas, URL import traps, and Node.js migration pitfalls."
metadata: {"clawdbot":{"emoji":"🦕","requires":{"bins":["deno"]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs Deno expertise — secure TypeScript runtime with permissions model. Agent handles permission configuration, dependency management via URLs/npm, and migration from Node.js.

## Quick Reference

| Topic | File |
|-------|------|
| Permission system | `permissions.md` |
| Imports and dependencies | `imports.md` |
| Node.js migration | `node-compat.md` |

## Permission Traps

- `--allow-all` in development — then production crashes because you don't know what permissions you actually need
- `--allow-read` without path — grants access to entire filesystem, security hole
- `--allow-run` without list — subprocess can run anything, specify: `--allow-run=git,npm`
- `--allow-env` without list — leaks all env vars, specify: `--allow-env=API_KEY,DATABASE_URL`
- `--allow-net` without list — can connect anywhere, specify hosts: `--allow-net=api.example.com`
- Missing permission in CI — hangs waiting for prompt that never comes, add `--no-prompt`

## Import Traps

- Remote URLs in production — network failure = app won't start, vendor dependencies locally
- No lockfile by default — deps can change between runs, always use `deno.lock`
- `@^1.0.0` semver syntax doesn't exist — use exact URLs or import maps
- Import maps in wrong place — must be in `deno.json`, not separate file (Deno 2.x)
- HTTPS required — HTTP imports blocked by default, most CDNs work but self-hosted may not
- URL typo — no error until runtime when import fails

## TypeScript Traps

- `.ts` extension required in imports — model generates extensionless imports that fail
- `tsconfig.json` paths ignored — Deno uses import maps in `deno.json`, not tsconfig
- Type-only imports — must use `import type` or bundler may fail
- Decorators — experimental, different from tsc behavior
- `/// <reference>` — handled differently than tsc, may be ignored

## Deployment Traps

- `deno compile` includes runtime — binary is 50MB+ minimum
- `--cached-only` requires prior cache — fresh server needs `deno cache` first
- Deno Deploy limitations — no filesystem, no subprocess, no FFI
- Environment variables — different API: `Deno.env.get("VAR")` not `process.env.VAR`
- Signals — `Deno.addSignalListener` not `process.on("SIGTERM")`

## Testing Traps

- `Deno.test` different from Jest — no `describe`, different assertions
- Async test without await — test passes before promise resolves
- Resource leaks — tests fail if you don't close files/connections
- Permissions in tests — test may need different permissions than main code
- Snapshot testing — format differs from Jest snapshots

## npm Compatibility Traps

- `npm:` specifier — works for most packages but native addons fail
- `node:` specifier required — `import fs from 'fs'` fails, need `import fs from 'node:fs'`
- `node_modules` optional — enable with `"nodeModulesDir": true` in deno.json
- `package.json` scripts — not automatically supported, use deno.json tasks
- Peer dependencies — handled differently, may get wrong versions

## Runtime Differences

- `Deno.readTextFile` vs `fs.readFile` — different API, different error types
- `fetch` is global — no import needed, unlike Node 18-
- Top-level await — works everywhere, no wrapper needed
- Permissions at runtime — can request dynamically but user must approve

## [Additional Markdown]

### imports.md

# Import and Dependency Traps

## URL Import Risks

- Remote URL at runtime — network failure = app won't start
- URL changes content — no semver, same URL different code
- CDN goes down — deno.land, esm.sh, unpkg all have outages
- Typo in URL — no error until runtime import fails

## Lockfile

```bash
# Generate/update lockfile
deno cache --lock=deno.lock --lock-write main.ts

# Verify in CI (fails if deps changed)
deno cache --lock=deno.lock main.ts

# Production: offline mode
deno run --lock=deno.lock --cached-only main.ts
```

- No lockfile by default — must explicitly create
- Lockfile must be committed — or CI uses different versions
- `--cached-only` requires prior cache — run `deno cache` first

## Import Maps (deno.json)

```json
{
  "imports": {
    "std/": "https://deno.land/std@0.210.0/",
    "oak": "https://deno.land/x/oak@v12.6.1/mod.ts",
    "@/": "./src/"
  }
}
```

- Import map must be in `deno.json` — separate file ignored in Deno 2.x
- Trailing slash for prefixes — `"std/"` not `"std"`
- Version in URL — `std@0.210.0` not `std@latest`
- Relative paths — start with `./` or `../`

## npm Specifier

```typescript
// Import from npm
import express from "npm:express@4.18.2";
import { z } from "npm:zod@3.22.0";
```

- `npm:` prefix required — `import express from 'express'` fails
- Version recommended — `npm:express` uses latest, unstable
- Native addons — most don't work, check before using
- `node:` for builtins — `import fs from 'node:fs'`

## Versioning Traps

- `@^1.0.0` doesn't exist — use exact version in URL
- `@latest` — different every run, don't use
- `/mod.ts` convention — main entry, not `index.ts`
- `x/` namespace — third party, less stable than `std/`

## Vendoring (Recommended for Production)

```bash
# Download all dependencies locally
deno vendor main.ts --output=vendor

# Import map points to local vendor
# deno.json automatically updated
```

- Vendor directory committed — no network needed
- Import map updated — points to `./vendor/`
- Update manually — re-run `deno vendor` for updates

## Dependency Inspection

```bash
# See dependency tree
deno info main.ts

# Check for updates
deno outdated  # Deno 2.x

# Find duplicate deps
deno info --json main.ts | jq '.modules | group_by(.specifier)'
```

## Common Import Patterns

```typescript
// Standard library
import { assertEquals } from "https://deno.land/std@0.210.0/assert/mod.ts";

// Third party
import { Application } from "https://deno.land/x/oak@v12.6.1/mod.ts";

// npm package
import chalk from "npm:chalk@5.3.0";

// Node builtin
import { readFile } from "node:fs/promises";

// Local with alias
import { db } from "@/database.ts";
```

### node-compat.md

# Node.js Migration Traps

## Required Changes

| Node | Deno | Notes |
|------|------|-------|
| `require()` | `import` | No CJS in Deno |
| `__dirname` | `import.meta.dirname` | Deno 1.40+ |
| `__filename` | `import.meta.filename` | Deno 1.40+ |
| `process.env.X` | `Deno.env.get("X")` | Different API |
| `fs.readFile` | `Deno.readTextFile` | Or use `node:fs` |
| `Buffer` | `Uint8Array` | Or import from `node:buffer` |

## node: Specifier

```typescript
// Node builtins require node: prefix
import { readFile } from "node:fs/promises";
import { Buffer } from "node:buffer";
import path from "node:path";
import { createServer } from "node:http";
```

- Without `node:` — import fails
- Not all Node APIs — some missing or different
- Different error types — catch logic may need update

## npm: Specifier

```typescript
// npm packages
import express from "npm:express@4.18.2";
import { PrismaClient } from "npm:@prisma/client";
```

- Native addons — generally don't work
- Pure JS packages — usually work
- TypeScript packages — may need `@types` separately
- Check each dependency — import success ≠ functions work

## package.json Support

```json
// deno.json
{
  "nodeModulesDir": true
}
```

- Creates `node_modules` for npm packages
- Some tools require this — bundlers, etc.
- Increases disk usage — tradeoff for compatibility

## Common Migration Failures

- `require()` anywhere — Deno doesn't support
- `module.exports` — only `export` works
- Extensionless imports — `.ts` required
- `process.on('SIGTERM')` — use `Deno.addSignalListener`
- `child_process.exec` — use `Deno.Command`
- `crypto` module — different API, use Web Crypto

## Step-by-Step Migration

1. **Replace require with import**
   ```typescript
   // Before
   const fs = require('fs');
   // After
   import fs from 'node:fs';
   ```

2. **Add file extensions**
   ```typescript
   // Before
   import { helper } from './utils/helper';
   // After
   import { helper } from './utils/helper.ts';
   ```

3. **Update Node globals**
   ```typescript
   // Before
   console.log(__dirname);
   // After
   console.log(import.meta.dirname);
   ```

4. **Replace process.env**
   ```typescript
   // Before
   const key = process.env.API_KEY;
   // After
   const key = Deno.env.get("API_KEY");
   ```

5. **Test npm dependencies**
   ```typescript
   // Add npm: prefix
   import express from "npm:express@4.18.2";
   // Test all used functions
   ```

## Compatibility Checklist

- [ ] All `require()` → `import`
- [ ] All imports have `.ts` extension
- [ ] `__dirname` → `import.meta.dirname`
- [ ] `process.env` → `Deno.env.get()`
- [ ] Node builtins have `node:` prefix
- [ ] npm packages have `npm:` prefix
- [ ] Test native addons — may not work
- [ ] Run full test suite
- [ ] Document required permissions

### permissions.md

# Permission System Traps

## Overly Broad Permissions

- `--allow-all` — disables security model, only for trusted scripts
- `--allow-read` without path — reads entire filesystem
- `--allow-write` without path — writes anywhere
- `--allow-net` without hosts — connects to any server
- `--allow-run` without list — executes any binary
- `--allow-env` without list — accesses all environment variables

## Correct Permission Scoping

```bash
# BAD: Too broad
deno run --allow-all server.ts

# GOOD: Minimal permissions
deno run \
  --allow-net=0.0.0.0:8000,api.stripe.com \
  --allow-read=./public,./templates \
  --allow-env=STRIPE_KEY,DATABASE_URL \
  server.ts
```

## Permission Combinations

- `--allow-read=/etc/passwd` + `--allow-net` — can exfiltrate sensitive files
- `--allow-run=bash` — bash can do anything, same as allow-all
- `--allow-write=.` + `--allow-run` — can write malicious script and execute
- `--allow-ffi` — foreign function interface, can bypass all security

## Runtime Permission Requests

```typescript
// Request permission at runtime
const status = await Deno.permissions.request({ name: "read", path: "./data" });
if (status.state !== "granted") {
  console.error("Permission denied");
  Deno.exit(1);
}
```

- User must approve in terminal — CI/CD hangs without `--no-prompt`
- `query` before `request` — check without prompting
- Denied permission — can't be re-requested in same run

## CI/CD Traps

- Permission prompt hangs — always use `--no-prompt` in CI
- Missing permission = exit code 1 — check logs for "PermissionDenied"
- `Deno.permissions.query` — returns `{ state: "prompt" }` in CI without flags
- Test with production permissions — `deno test --allow-read=./testdata`

## Error Messages

| Error | Cause | Fix |
|-------|-------|-----|
| `PermissionDenied` | Missing flag | Add specific permission |
| `NotCapable` | Running with `--deny-*` | Remove deny flag |
| Hangs forever | Waiting for prompt | Add permission or `--no-prompt` |

## Permission Discovery

```bash
# Run and see what fails
deno run --no-prompt script.ts 2>&1 | grep PermissionDenied

# Document in deno.json
{
  "tasks": {
    "start": "deno run --allow-net=:8000 --allow-read=./data server.ts"
  }
}
```

## Checklist

- [ ] No `--allow-all` in production
- [ ] All permissions scoped to specific paths/hosts/vars
- [ ] CI uses `--no-prompt`
- [ ] Permissions documented in deno.json tasks
- [ ] Tested with exact production permissions locally


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "deno",
  "displayName": "Deno",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771186702433,
    "commit": "https://github.com/openclaw/skills/commit/b88056b3da0593fd6c5e41cba6fff590c4efcc7b"
  },
  "history": []
}
```

