---
name: Rails
slug: rails
version: 1.0.1
description: Build reliable Rails apps avoiding ActiveRecord traps, N+1 queries, and callback pitfalls.
metadata: {"clawdbot":{"emoji":"🛤️","requires":{"bins":["rails"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| N+1, callbacks, validations, scopes | `activerecord.md` |
| Strong params, filters, render | `controllers.md` |
| Route conflicts, constraints | `routing.md` |
| Partials, helpers, caching, XSS | `views.md` |
| ActiveJob, Sidekiq, retries | `jobs.md` |
| Mass assignment, CSRF, SQL injection | `security.md` |

## Critical Rules

- `save` returns false on failure — `save!` raises, check return or use bang
- `update_all`/`delete_all` skip callbacks and validations — data corruption if unaware
- `find_each` for batches — `Model.all.each` loads entire table into memory
- `redirect_to` doesn't halt execution — code after it runs, use `and return`
- `dependent: :destroy` missing — orphan records accumulate forever
- `default_scope` pollutes all queries including joins — almost always wrong
- Callbacks chain silently — `throw :abort` stops save but returns false, not exception
- `includes` without `references` in `where` string — N+1 still happens
- `||=` memoization caches nil/false — use `defined?(@var) ? @var : @var = compute`
- `has_many through:` vs `has_and_belongs_to_many` — latter has no join model for attrs
- Nested `before_action` — multiple inheritance makes flow unreadable
- `render` doesn't stop action — code continues, duplicate render crashes

## [Additional Markdown]

### activerecord.md

# ActiveRecord Traps

- `includes(:assoc).where("assocs.x = ?", v)` needs `references(:assoc)` — silent N+1 otherwise
- `update_all`/`delete_all` skip callbacks — validation/audit logic bypassed silently
- `pluck` returns arrays not models — `pluck(:id).first.name` crashes with NoMethodError
- `find_each` ignores `order` — silently reorders by primary key
- `where.not(status: nil)` vs `where.not(status: [nil, ""])` — empty string isn't nil
- `after_save` runs before transaction commits — external service calls may see stale data
- `dependent: :destroy` on large assocs — N+1 deletes, use `dependent: :delete_all`
- `scope` returning nil breaks chaining — always return relation, use `all` fallback
- `inverse_of` missing with `has_many through:` — duplicate objects in memory
- `touch: true` in callbacks — infinite loop if both models touch each other

### controllers.md

# Controllers Traps

- `redirect_to` doesn't halt — code after runs, use `redirect_to(...) and return`
- `render` doesn't halt either — double render raises AbstractController::DoubleRenderError
- `params.require(:x).permit(:y)` — missing require returns empty hash silently with permit
- `before_action` with `only/except` — typo in action name silently skipped
- `skip_before_action` without `raise: false` — crashes if filter doesn't exist in parent
- `respond_to` without format — returns 406 Not Acceptable, not 500
- `head :no_content` with body — Rails 7+ ignores body silently

### jobs.md

# Jobs Traps

- Pass IDs not objects — ActiveJob serializes, stale data if object changed
- Jobs must be idempotent — retries on failure will re-run entire job
- `perform_later` in transaction — job may execute before commit, see stale DB
- Sidekiq `retry: 0` doesn't disable — use `sidekiq_options retry: false`
- `ActiveJob::DeserializationError` — record deleted between queue and execute
- Long-running job holds Redis connection — Sidekiq starves on connection pool

### routing.md

# Routing Traps

- Route order matters — `/posts/new` after `/posts/:id` makes `new` an id
- `resources :posts` adds 7 routes — `only:` or `except:` to limit
- `namespace` vs `scope` — namespace expects controller in module, scope doesn't
- `member` vs `collection` — member has `:id`, collection doesn't
- `get '*path'` catchall — must be last or eats all routes below
- Constraints regex without anchors — `constraints: { id: /\d+/ }` still matches `123abc`
- Duplicate route names — silently uses last one, `rake routes` shows both

### security.md

# Security Traps

- `where("email = '#{params[:email]}'")`  — SQL injection, use `where(email: params[:email])`
- `Model.new(params[:model])` without permit — mass assignment even with strong params
- `skip_forgery_protection` on API — still needed if session-based auth
- `html_safe` on user input — stored XSS, escape first then mark safe
- `send(params[:method])` — arbitrary method call, whitelist allowed methods
- `redirect_to params[:url]` — open redirect, validate against whitelist
- `YAML.load(user_input)` — code execution, use `YAML.safe_load`

### views.md

# Views Traps

- `<%= @user.bio %>` escapes HTML — use `raw` or `html_safe` only for trusted content
- `render partial:` in loop — N+1 renders, use `render collection:` instead
- `cache @model` with STI — subclasses share cache, add `@model.class.name` to key
- `content_for :x` in partial — only works if layout yields `:x` after partial renders
- Helper methods return nil — ERB outputs "nil" string, use `return ""` explicitly
- `link_to` block form — first arg must be URL, content in block
- `form_with model:` — Rails 7 defaults local:true, no Turbo unless specified


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "rails",
  "displayName": "Rails",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104773468,
    "commit": "https://github.com/openclaw/skills/commit/3ab0b64a2b8d840081ed6084b464cb0960053164"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770744649900,
      "commit": "https://github.com/openclaw/skills/commit/c256c0ed01bd38c8512e2d0ea968f9ce4661820e"
    }
  ]
}
```

