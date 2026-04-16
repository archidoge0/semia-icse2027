---
name: Bun
slug: bun
version: 1.0.0
description: "Build with Bun runtime avoiding Node.js compatibility traps, bundler pitfalls, and package manager gotchas."
metadata: {"clawdbot":{"emoji":"🥟","requires":{"bins":["bun"]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs Bun expertise — fast JavaScript/TypeScript runtime, bundler, and package manager. Agent handles migration from Node, bundling for web/server, and troubleshooting compatibility issues.

## Quick Reference

| Topic | File |
|-------|------|
| Node.js API differences | `node-compat.md` |
| Bundler configuration | `bundler.md` |
| Package management | `packages.md` |

## Runtime Compatibility Traps

- `process.nextTick` timing differs from Node — race conditions appear that didn't exist before, use `queueMicrotask` for cross-runtime code
- `__dirname` and `__filename` don't exist in ESM — use `import.meta.dir` and `import.meta.file`, forgetting causes ReferenceError
- `fs.watch` misses events that Node catches — file watcher scripts silently miss changes, add polling fallback
- `child_process.spawn` options subset — some stdio configurations silently ignored, test subprocess code explicitly
- `cluster` module not supported — app crashes immediately if code uses cluster, must refactor to workers
- `vm` module partial — sandboxed code may escape or behave differently, security implications

## Bundler Traps

- `--target=browser` strips Node APIs silently — build succeeds, then runtime crashes on `fs`, `path`, etc.
- `--splitting` requires `--format=esm` — error message doesn't mention this, just fails cryptically
- Everything bundled by default — server code bundles node_modules, use `--external:package` for server deps
- Tree-shaking assumes no side effects — code with side effects may be removed, add `"sideEffects": false` to package.json or lose code
- CSS imports work differently than webpack — `url()` paths resolve wrong, test in actual browser
- `--minify` mangles names aggressively — debugging production crashes is harder, use `--minify-syntax` for safer minification

## Package Manager Traps

- `bun.lockb` is binary format — can't diff, can't merge, Git conflicts require delete and regenerate
- Peer dependencies auto-installed unlike npm — version conflicts appear silently, different versions than npm would pick
- `bun install` resolves differently than npm — "works on my machine" when teammate uses npm
- Workspaces `link:` protocol behaves differently — imports from workspace packages may fail
- `bun add` modifies `package.json` formatting — unwanted diff noise in commits
- No `npm audit` equivalent — security vulnerabilities not surfaced automatically

## TypeScript Traps

- Bun runs TypeScript directly without `tsc` — type errors don't stop execution, bugs ship to production
- Type-only imports may be kept — bundle size larger than expected
- `tsconfig.json` paths work differently — imports that worked in Node+tsc may fail
- Decorators experimental — behavior may differ from tsc, especially with legacy decorators

## Testing Traps

- `bun test` has different assertion API — tests written for Jest need adaptation
- Mock timing differs — tests that pass in Jest may fail or flake
- No native coverage like c8/nyc — need different tooling
- Snapshot format incompatible with Jest — can't share snapshots between runners

## Hot Reload Traps

- `bun --hot` doesn't reload native modules — changes require restart
- State preserved across reloads — bugs from stale state hard to debug
- WebSocket connections not re-established — clients appear connected but dead

## [Additional Markdown]

### bundler.md

# Bundler Traps

## Target Mismatches

- `--target=browser` strips Node APIs silently — build succeeds, runtime crashes
- `--target=node` includes browser shims — bundle larger than needed
- `--target=bun` — smallest bundle but only runs in Bun
- No target specified — defaults may not match deploy environment

## Tree-Shaking Failures

- `"sideEffects": false` missing — nothing tree-shaken
- `export *` — re-exports may not tree-shake properly
- Dynamic imports — can't be analyzed, always included
- Circular dependencies — may prevent proper shaking
- Imports for side effects only — removed if not detected

## Code Splitting

- `--splitting` requires `--format=esm` — error doesn't say this
- `--splitting` with CJS — silently does nothing
- Chunks named by hash — hard to debug which is which
- Shared chunks — may create more HTTP requests than expected

## External Packages

- Everything bundled by default — server bundles node_modules
- `--external:express` — express not bundled, must be installed
- `--external:*` — nothing bundled, useless for browsers
- Regex externals not supported — list each package explicitly
- Peer deps — should usually be external

## Source Maps

- `--sourcemap=external` — creates .map file, for production debugging
- `--sourcemap=inline` — embedded in bundle, larger but simpler
- Source maps reveal source code — don't deploy if code is sensitive
- Minified + source map — map file can be large

## CSS and Assets

- CSS imports work — but not identical to webpack
- `url()` paths — resolved relative to CSS file, may be wrong after bundling
- Fonts and images — need explicit handling or broken paths
- CSS modules — limited support, may not work as expected

## Common Flag Combinations

```bash
# Production web app
bun build ./src/index.ts --outdir=./dist --target=browser --minify --splitting --format=esm

# Server bundle (external node_modules)
bun build ./src/server.ts --outfile=./dist/server.js --target=node --external:*

# Development
bun build ./src/index.ts --outdir=./dist --sourcemap=external

# Library (nothing bundled)
bun build ./src/index.ts --outdir=./dist --format=esm --external:*
```

## Debugging Build Issues

```bash
# See what's included
bun build ./src/index.ts --outdir=./debug

# Check output size
ls -lh ./debug/

# Inspect chunks
cat ./debug/chunk-*.js | head -50
```

### node-compat.md

# Node.js Compatibility Traps

## APIs That Exist But Differ

- `process.nextTick` — different timing, code that depends on order breaks
- `fs.watch` — different backend, misses events Node catches
- `child_process` — subset of options, some stdio configs ignored
- `http.Server` — mostly compatible but edge cases in keep-alive handling
- `net.Socket` — some events fire in different order
- `stream` — Bun streams not 100% compatible with Node streams

## Missing/Partial APIs

- `cluster` — not implemented, immediate crash if used
- `vm` — partial, sandboxing may not work as expected
- `inspector` — different debugging protocol, some tools incompatible
- `worker_threads` — supported but `SharedArrayBuffer` has limitations
- `async_hooks` — partial, APM tools (DataDog, NewRelic) may not work
- `tls.createSecureContext` — some options silently ignored

## ESM vs CJS Traps

- `__dirname` / `__filename` — don't exist in ESM, use `import.meta.dir/file`
- `require()` in ESM — works in Bun but not standard, code not portable
- `module.exports` — works but mixing with ESM export causes issues
- `.mjs` files — treated as ESM, can't use require
- `"type": "module"` — affects all .js files, may break dependencies

## Native Addon Traps

- Most pure JS addons work — native addons are hit or miss
- `node-gyp` builds — may need rebuild with Bun, or fail entirely
- `better-sqlite3` — works, `sharp` — needs specific version
- N-API addons — better compatibility than node-gyp
- Test each native dep — import success ≠ all functions work

## Runtime Detection

```javascript
// Check runtime before Node-specific code
const isBun = typeof Bun !== 'undefined';
const isNode = typeof process !== 'undefined' && !isBun;

if (isBun) {
  // Bun-specific path
} else {
  // Node fallback
}
```

## Migration Checklist

- [ ] List all native dependencies — test each explicitly
- [ ] Search for `cluster` usage — must refactor
- [ ] Search for `vm` sandboxing — verify security still holds
- [ ] Test `fs.watch` code — add polling fallback
- [ ] Replace `__dirname` with `import.meta.dir`
- [ ] Run full test suite — timing-dependent tests may fail

### packages.md

# Package Manager Traps

## Lockfile Issues

- `bun.lockb` is binary — can't read, can't diff, can't merge
- Git conflict — delete lockfile, run `bun install`, commit new one
- Mixed teams — if some use npm/yarn, maintain both lockfiles OR standardize
- CI/CD — must use `bun install --frozen-lockfile` to catch drift

## Dependency Resolution

- Resolution differs from npm — different versions picked for same package.json
- "Works on my machine" — teammate using npm gets different tree
- `bun install` auto-installs peer deps — npm doesn't, surprise extra packages
- Hoisting differs — deep dependencies may resolve to different versions

## Version Mismatches

- `^1.0.0` in Bun may resolve differently than npm for same registry state
- Peer dep conflicts — Bun picks one version, may not be what you expect
- Optional deps — handled differently, may or may not install
- Platform-specific deps — `os` and `cpu` filters may behave differently

## Workspace Traps

- `link:` protocol — resolves differently than npm workspaces
- Imports from workspace packages — may fail if not explicitly linked
- Root package scripts — `bun run` behavior in monorepo differs
- Hoisting in workspaces — dependencies may not be where expected

## Scripts

- `bun run` faster than `npm run` — but script compatibility issues
- Pre/post hooks — supported but timing may differ
- `npx` equivalent — `bunx`, but some packages incompatible
- Script environment — some env vars set differently

## Cache

- Cache location — `~/.bun/install/cache` different from npm
- `bun install --force` — clears cache and reinstalls
- Corrupted cache — delete `~/.bun` to reset
- Cache size — grows unbounded, prune manually

## Migration from npm/yarn

```bash
# Clean start
rm -rf node_modules package-lock.json yarn.lock
bun install

# Verify deps
bun pm ls

# Check for issues
bun install --dry-run
```

## Compatibility Checklist

- [ ] Delete old lockfile — start fresh
- [ ] Run `bun install` — check for errors
- [ ] Test all scripts — `bun run test`, etc.
- [ ] Verify native addons — may need rebuild
- [ ] Check peer deps — versions may differ
- [ ] Run full test suite — catch resolution bugs
- [ ] Compare node_modules — `diff` against npm install


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bun",
  "displayName": "Bun",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771186696510,
    "commit": "https://github.com/openclaw/skills/commit/730d9dcfc3146082ac0fa0ef77e3e5827f5857bf"
  },
  "history": []
}
```

