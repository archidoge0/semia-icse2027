---
name: Django
slug: django
version: 1.0.1
description: Build secure Django apps avoiding ORM pitfalls, N+1 queries, and common security traps.
metadata: {"clawdbot":{"emoji":"🌿","requires":{"bins":["python3"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| QuerySet lazy eval, N+1, transactions | `orm.md` |
| Request handling, middleware, context | `views.md` |
| Validation, CSRF, file uploads | `forms.md` |
| Migrations, signals, managers | `models.md` |
| XSS, CSRF, SQL injection, auth | `security.md` |
| Async views, ORM in async, channels | `async.md` |

## Critical Rules

- QuerySets are lazy — iterating twice hits DB twice, use `list()` to cache
- `select_related` for FK/O2O, `prefetch_related` for M2M — or N+1 queries
- `update()` skips `save()` — no signals fire, no `auto_now` update
- `F()` for atomic updates — `F('count') + 1` avoids race conditions
- `get()` raises `DoesNotExist` or `MultipleObjectsReturned` — use `filter().first()` for safe
- `DEBUG=False` requires `ALLOWED_HOSTS` — 400 Bad Request without it
- Forms need `{% csrf_token %}` — or 403 Forbidden on POST
- `auto_now` can't be overridden — use `default=timezone.now` if need manual set
- `exclude(field=None)` excludes NULL — use `filter(field__isnull=True)` for NULL
- Circular imports in models — use string reference: `ForeignKey('app.Model')`
- `transaction.atomic()` doesn't catch exceptions — errors still propagate
- `sync_to_async` for ORM in async views — ORM is sync-only

## [Additional Markdown]

### async.md

# Async Traps

- ORM is sync-only — `await Model.objects.get()` raises SynchronousOnlyOperation
- `sync_to_async` for ORM — `await sync_to_async(Model.objects.get)(pk=1)`
- `sync_to_async` default not thread-safe — use `thread_sensitive=True` for ORM
- Async view with sync middleware — entire request becomes sync
- `database_sync_to_async` in Channels — wrapper for ORM in consumers
- Prefetch in async — must be done in sync context, then passed to async
- `aiterator()` for async iteration — but still wraps sync ORM internally

### forms.md

# Forms Traps

- `form.cleaned_data` only after `is_valid()` — raises KeyError before
- `form.save(commit=False)` — must call `save_m2m()` for ManyToMany
- `{% csrf_token %}` required in POST forms — 403 without it
- `request.FILES` needs `enctype="multipart/form-data"` — empty dict otherwise
- `ModelForm` excludes auto fields — `auto_now` not in form, can't override
- `clean_<field>()` must return value — None clears the field
- Form `__init__` must call `super().__init__(**kwargs)` first — or fields undefined
- `initial` vs `instance.field` — initial doesn't save, just displays

### models.md

# Models Traps

- `makemigrations` not automatic — model changes need explicit command
- Migration conflicts on merge — rename migration file or `--merge`
- `auto_now` can't be set manually — use `default=timezone.now` instead
- `related_name` conflicts — same reverse name crashes, use unique or `'+'`
- `ForeignKey('self')` — string needed for self-reference
- Circular import in FK — use `ForeignKey('app.Model')` string form
- `signals.post_save` on update() — doesn't fire, only on `save()`
- Manager methods not on RelatedManager — `objects.custom()` won't work on `parent.children`
- `unique_together` deprecated — use `UniqueConstraint` in `Meta.constraints`
- `null=True` on CharField — use `blank=True` only, empty string not NULL

### orm.md

# ORM Traps

- Iterating QuerySet twice hits DB twice — `list(qs)` to cache
- `exists()` vs `bool(qs)` — bool fetches all rows, exists() is O(1)
- `count()` vs `len(qs)` — len() fetches all, count() uses SQL COUNT
- No `select_related` in loop = N+1 — one query per FK access
- `prefetch_related` after filter — invalidates cache, N+1 returns
- `update()` skips signals — no `post_save`, no `auto_now` fields
- `F()` required for atomicity — `obj.count += 1` has race condition
- `distinct()` after `values()` — duplicates without it
- `transaction.atomic()` doesn't swallow exceptions — rollback happens, error still raises
- `select_for_update()` without transaction — raises error, must be in `atomic()`
- `iterator()` breaks prefetch — can't cache M2M with iterator

### security.md

# Security Traps

- `|safe` filter disables escaping — XSS if content is user input
- `mark_safe()` trusts content — never use on user data
- `@csrf_exempt` removes protection — use only with other auth (API keys)
- `.extra()` / `.raw()` — SQL injection if interpolating user input
- `DEBUG=True` in production — exposes settings, paths, SQL queries
- `SECRET_KEY` in repo — session hijacking, must be env var
- `ALLOWED_HOSTS` empty in production — 400 on all requests
- `request.user.is_authenticated` — is property now, not method (no `()`)
- `login()` doesn't check password — only creates session, must validate first
- `@permission_required` without login check — anonymous gets redirect loop

### views.md

# Views Traps

- `request.POST` empty for JSON — use `json.loads(request.body)`
- `request.body` consumed once — second read returns empty bytes
- Middleware order matters — auth before permission, response reverses
- `get_object_or_404` raises Http404 — not DoesNotExist, can't catch normally
- `redirect()` returns 302 — use `redirect(url, permanent=True)` for 301
- `context_processor` runs every request — expensive queries slow all views
- `@login_required` on class — use `LoginRequiredMixin` instead, decorator fails
- `self.request` in CBV — only available after dispatch, not in `__init__`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "django",
  "displayName": "Django",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104769330,
    "commit": "https://github.com/openclaw/skills/commit/1298fdfc99de5f36d081c1a374b5648c3f01253b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770683195925,
      "commit": "https://github.com/openclaw/skills/commit/2539ce142d78a0a112e825de6eb09b77a42d2839"
    }
  ]
}
```

