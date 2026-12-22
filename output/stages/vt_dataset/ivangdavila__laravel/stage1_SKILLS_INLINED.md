---
name: Laravel
slug: laravel
version: 1.0.1
description: Build robust Laravel apps avoiding Eloquent traps, queue failures, and auth pitfalls.
metadata: {"clawdbot":{"emoji":"🔴","requires":{"bins":["php","composer"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| N+1 queries, eager loading, accessors, observers | `eloquent.md` |
| Validation, middleware order, dependency injection | `controllers.md` |
| Job serialization, retries, failed jobs | `queues.md` |
| Guards, policies, gates, Sanctum tokens | `auth.md` |
| XSS escaping, components, slots | `blade.md` |
| Commands, scheduling, tinker | `artisan.md` |

## Critical Rules

- Eager load relationships — `with('posts')` not lazy `->posts` in loop (N+1)
- `preventLazyLoading()` in dev AppServiceProvider — crashes on N+1, catches early
- `env()` only in config files — returns null after `config:cache`
- `$fillable` whitelist fields — `$guarded = []` allows mass assignment attacks
- `find()` returns null — use `findOrFail()` to avoid null checks
- Job properties serialize models as ID — re-fetched on process, may be stale/deleted
- `route:cache` requires controller routes — closures break cached routes
- `DB::transaction()` doesn't catch `exit`/timeout — only exceptions roll back
- `RefreshDatabase` uses transactions — faster than `DatabaseMigrations`
- `{!! $html !!}` skips escaping — XSS vector, use `{{ }}` by default
- Middleware order matters — earlier middleware wraps later execution
- `required` validation passes empty string — use `required|filled` for content
- `firstOrCreate` persists immediately — `firstOrNew` returns unsaved model
- Route model binding uses `id` — override `getRouteKeyName()` for slug

## [Additional Markdown]

### artisan.md

# Artisan Traps

- `migrate:fresh` drops ALL tables — use `migrate:refresh` to keep other tables
- `config:cache` bakes env — `env()` returns null except in config files
- `route:cache` requires controllers — closure routes break with cryptic error
- Schedule in `Kernel` — cron must run `schedule:run` every minute or skips
- `queue:work` caches code — restart workers after deploy or stale code runs
- Tinker `$model->save()` — actually saves to DB, not sandboxed
- `--force` in production — some commands refuse without it, CI needs flag

### auth.md

# Auth Traps

- `auth()->user()` returns null — no guard = guest, always null-check
- Policy method not found — returns false silently, access denied without error
- Gate `before()` returning null — continues to check, return false to deny
- Sanctum token abilities — `tokenCan('x')` not `can('x')`, different systems
- Multiple guards in `auth` middleware — `auth:sanctum,web` tries in order, confusing
- `Auth::onceUsingId()` — doesn't persist, next request is guest again
- Password reset token — single use, expired link returns no error by default

### blade.md

# Blade Traps

- `{!! $html !!}` skips escaping — XSS injection vector, use `{{ }}` by default
- `{{ $var }}` on null — prints empty, use `{{ $var ?? 'default' }}`
- `@json($data)` in attribute — still need quotes: `data-x='@json($data)'`
- Component slot `$slot` always exists — but may be empty, check `$slot->isEmpty()`
- `@include` missing view — throws exception, use `@includeIf` for optional
- Inline component props — `<x-alert :type="$type">` needs colon for PHP expression
- `@stack` vs `@push` order — pushed content renders in push order, not stack location

### controllers.md

# Controller Traps

- Validation `required` allows empty string — use `required|filled` for content
- `$request->all()` includes unexpected fields — use `$request->validated()`
- DI in constructor vs method — constructor runs before middleware
- Middleware order in Kernel — earlier wraps later, auth before rate-limit fails open
- Route middleware params `role:admin,editor` — comma splits into multiple args
- `abort(404)` after DB query — use `findOrFail()`, don't fetch then check
- Form request `authorize()` returns false — silent 403, no error message
- `$request->input('key')` returns null — `$request->input('key', 'default')` for default

### eloquent.md

# Eloquent Traps

- Loop without `with()` — N+1 query per iteration, use `User::with('posts')->get()`
- Nested relations need dot — `with('posts.comments')` not separate calls
- `$fillable` AND `$guarded` both set — Laravel ignores one, unpredictable
- Accessor `get{Attr}Attribute` hides DB column — can't access raw value
- Observer `saved` fires on create AND update — check `wasRecentlyCreated` to distinguish
- `withCount()` returns string — cast to int if doing math
- Soft deleted excluded by default — `withTrashed()` or relations return null
- `push()` saves model AND relations — silent writes you didn't expect
- `refresh()` reloads from DB — clears unsaved changes, data loss
- `clone $model` shares relations — use `replicate()` for true copy

### queues.md

# Queue Traps

- Model property serializes as ID — re-fetched on process, may be deleted
- Closure can't serialize — use invocable job class, not anonymous function
- `$tries` exceeded — job goes to `failed_jobs` table silently
- `$timeout` kills process — no exception, no retry, job lost without `$tries`
- `release()` without delay — infinite retry loop, CPU spike
- `dispatchAfterResponse()` — runs in same process, blocks shutdown
- Job constructor runs at dispatch — not at process time, stale data
- Database queue + transactions — job may process before commit


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "laravel",
  "displayName": "Laravel",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104778766,
    "commit": "https://github.com/openclaw/skills/commit/47157a8ba766fd2ae970b03c8eedad113e5b80de"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770683127909,
      "commit": "https://github.com/openclaw/skills/commit/bbbb2d15dfe5f6e2148289202bcd90177f7519cd"
    }
  ]
}
```

