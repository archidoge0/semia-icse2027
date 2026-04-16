---
name: Angular
slug: angular
version: 1.0.1
description: Build reliable Angular apps avoiding RxJS leaks, change detection traps, and DI pitfalls.
---

## When to Use

User needs Angular expertise — component architecture, RxJS patterns, change detection, dependency injection, routing, and forms.

## Quick Reference

| Topic | File |
|-------|------|
| Components & change detection | `components.md` |
| RxJS & subscriptions | `rxjs.md` |
| Forms & validation | `forms.md` |
| Dependency injection | `di.md` |
| Routing & guards | `routing.md` |
| HTTP & interceptors | `http.md` |

## Common Mistakes

- `OnPush` with mutated objects won't trigger change detection — always create new reference: `{...obj}` or `[...arr]`
- `@ViewChild` is undefined in constructor/`ngOnInit` — access in `ngAfterViewInit` or later
- `*ngFor` without `trackBy` re-renders entire list on any change — add `trackBy` returning stable ID
- Manual `subscribe()` without unsubscribe leaks memory — use `async` pipe, `takeUntilDestroyed()`, or unsubscribe in `ngOnDestroy`
- `HttpClient` returns cold Observable — each `subscribe()` fires new HTTP request
- `setTimeout`/`setInterval` outside NgZone — change detection won't run, use `NgZone.run()` or signals
- Circular DI dependency crashes app — use `forwardRef()` or restructure services
- `ElementRef.nativeElement` direct DOM access breaks SSR — use `Renderer2` or `@defer`
- Route params via `snapshot` miss navigation changes — use `paramMap` Observable for same-component navigation
- `setValue()` on FormGroup requires ALL fields — use `patchValue()` for partial updates

## [Additional Markdown]

### components.md

# Components Traps

- `@ViewChild` undefined until `ngAfterViewInit` — accessing in constructor/`ngOnInit` throws
- `OnPush` ignores object mutations — must create new reference or call `markForCheck()`
- `ngOnChanges` only fires for reference changes — mutating parent object won't trigger
- `@Output` EventEmitter must call `emit()` — forgetting `.emit()` silently does nothing
- `@Input({ required: true })` only checked at compile time — runtime still allows undefined
- `ngAfterContentInit` runs before `ngAfterViewInit` — projected content ready before own template
- `@HostListener` on destroyed components keeps firing — unsubscribe or use `takeUntilDestroyed()`

### di.md

# Dependency Injection Traps

- Circular dependency crashes at runtime — use `forwardRef()` or restructure to break cycle
- Component `providers` creates NEW instance — not the root singleton, data not shared
- `@Optional()` missing returns null, not error — unchecked access throws
- `@Inject(TOKEN)` required for InjectionToken — omitting uses class name which doesn't exist
- `providedIn: 'any'` creates instance per lazy module — not true singleton
- `useFactory` deps must match factory params order — wrong order injects wrong service
- Abstract class as token needs `useExisting` — `useClass` creates concrete directly

### forms.md

# Forms Traps

- `setValue()` requires ALL FormGroup fields — missing field throws, use `patchValue()` for partial
- `valueChanges` fires before value settles — use `debounceTime` or check in subscription
- Async validators run after sync validators — if sync fails, async never runs
- `updateOn: 'blur'` at FormGroup doesn't cascade — set on each control that needs it
- `disabled` controls excluded from `value` — use `getRawValue()` to include them
- `FormArray` controls lose type info — use `FormRecord` or typed `FormArray<FormControl<T>>`
- Template-driven `[(ngModel)]` and reactive `formControlName` on same input breaks — pick one

### http.md

# HTTP Traps

- `HttpClient` returns cold Observable — each `subscribe()` fires new request, use `shareReplay`
- Interceptor must call `next.handle()` — omitting silently drops request
- Interceptor order matters — last registered runs first (innermost), auth should be early
- `responseType: 'text'` required for non-JSON — default JSON parse throws on HTML error pages
- `catchError` in interceptor must rethrow — swallowing breaks error handling downstream
- `withCredentials: true` needed for cookies cross-origin — CORS also needs server config
- Retry on error without delay hammers server — use `retry({ count: 3, delay: 1000 })`

### routing.md

# Routing Traps

- `snapshot.params` doesn't update on same-component navigation — use `paramMap` Observable
- Guard returning `false` shows blank page — return `UrlTree` to redirect
- `canDeactivate` doesn't fire on browser back without listener — add `beforeunload` for unsaved changes
- `loadChildren` path must be relative — absolute path fails silently with empty module
- Resolver errors block navigation completely — wrap in `catchError` returning fallback
- `relativeTo` required for relative navigation — omitting navigates from root
- Query params lost on `navigate()` — pass `queryParamsHandling: 'preserve'` or re-add manually

### rxjs.md

# RxJS Traps

- `subscribe()` without unsubscribe leaks memory — use `takeUntilDestroyed()`, `async` pipe, or manual cleanup
- `takeUntilDestroyed()` must be called in injection context — fails if called in callback or after constructor
- `switchMap` cancels in-flight requests — use `mergeMap` when all requests must complete
- `combineLatest` requires ALL sources to emit — use `startWith` for initial values
- `shareReplay` without `refCount: true` keeps subscription alive forever — memory leak
- `catchError` must return Observable — returning plain value throws "You provided invalid object"
- `forkJoin` fails completely if any source errors — wrap each in `catchError` for partial results
- `distinctUntilChanged` uses reference equality — pass comparator for objects


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "angular",
  "displayName": "Angular",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104783152,
    "commit": "https://github.com/openclaw/skills/commit/c5fbcbf85831edfee995f93d85d8b82aee7239a8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770684457319,
      "commit": "https://github.com/openclaw/skills/commit/b91a02e8febeb6b4126ecf0fc3a66067c8757e44"
    }
  ]
}
```

