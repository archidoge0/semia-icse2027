---
name: C#
slug: csharp
version: 1.0.1
description: Write robust C# avoiding null traps, async deadlocks, and LINQ pitfalls.
metadata: {"clawdbot":{"emoji":"💜","requires":{"bins":["dotnet"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Null reference, nullable types | `nulls.md` |
| Async/await, deadlocks | `async.md` |
| Deferred execution, closures | `linq.md` |
| Value vs reference, boxing | `types.md` |
| Iteration, equality | `collections.md` |
| IDisposable, using, finalizers | `dispose.md` |

## Critical Rules

- `?.` and `??` prevent NRE but `!` overrides warnings — still crashes if null
- `.Result` or `.Wait()` on UI thread — deadlock, use `await` or `ConfigureAwait(false)`
- LINQ is lazy — `query.Where(...)` doesn't execute until iteration
- Multiple enumeration of IEnumerable — may re-query database, call `.ToList()` first
- Closure captures variable, not value — loop variable in lambda captures last value
- Struct in async method — copied, modifications lost after await
- String comparison culture — `StringComparison.Ordinal` for code, `CurrentCulture` for UI
- `GetHashCode()` must be stable — mutable fields break dictionary lookup
- Modifying collection while iterating — throws, use `.ToList()` to iterate copy
- `decimal` for money — `float`/`double` have precision loss
- `readonly struct` prevents defensive copies — use for performance
- `sealed` prevents inheritance — enables devirtualization optimization

## [Additional Markdown]

### async.md

# Async/Await Traps

- `.Result` or `.Wait()` blocks and can deadlock — especially on UI/ASP.NET sync context
- `async void` — only for event handlers, exceptions can't be caught
- `ConfigureAwait(false)` in library code — avoids deadlock, loses sync context
- `Task.Run` vs `await` — `Task.Run` adds thread pool overhead, avoid for I/O
- Fire-and-forget loses exceptions — at minimum log: `_ = DoAsync().ContinueWith(t => Log(t.Exception))`
- `await foreach` for async streams — don't `.ToListAsync()` just to iterate
- `ValueTask` — can only await once, don't cache or await multiple times
- Cancellation token ignored — always pass and check `token.ThrowIfCancellationRequested()`
- `Task.WhenAll` vs `await` in loop — WhenAll runs parallel, loop is sequential

### collections.md

# Collection Traps

- Modify during foreach — throws `InvalidOperationException`
- `Dictionary` key not found — throws, use `TryGetValue` or `GetValueOrDefault`
- `List<T>.Remove()` during iteration — use reverse for loop or `RemoveAll()`
- `HashSet` equality — uses `EqualityComparer<T>.Default`, override `GetHashCode`
- Array covariance — `string[]` assignable to `object[]`, but storing int throws
- `IReadOnlyList` — doesn't prevent cast back to mutable list
- `ConcurrentDictionary.GetOrAdd` — factory may run multiple times (race)
- Struct in collection — copied on access, modification doesn't update collection

### dispose.md

# Dispose Traps

- Missing `using` — resource leak for files, connections, streams
- `using` with null — throws, use `using var x = maybeNull;` (C# 8+ handles null)
- `Dispose()` not called on exception — `using` or try/finally required
- Finalizer runs on GC thread — don't access other managed objects
- `IAsyncDisposable` — use `await using` for async cleanup
- Double dispose — should be safe (no-op), but some implementations throw
- Dispose in constructor failure — if constructor throws, Dispose not called
- `HttpClient` — don't dispose per request, reuse or use `IHttpClientFactory`

### linq.md

# LINQ Traps

- Deferred execution — `Where()`, `Select()` don't run until you iterate
- Multiple enumeration — calling `.Count()` then iterating runs query twice
- Closure captures variable — `for(var i=0; i<10; i++) list.Add(() => i)` all return 10
- `First()` throws if empty — use `FirstOrDefault()` and handle null
- `Single()` throws if not exactly one — use when you expect exactly one
- `OrderBy().OrderBy()` — second replaces first, use `ThenBy()` for secondary sort
- `ToList()` materializes — changes after won't reflect, use when you need snapshot
- `AsEnumerable()` vs `AsQueryable()` — AsEnumerable runs rest in memory
- EF Core: client evaluation — complex expressions execute in memory, not SQL

### nulls.md

# Null Traps

- `!` (null-forgiving) silences warnings but doesn't prevent NRE — actual null still crashes
- `Nullable<T>.Value` throws if null — check `HasValue` or use `GetValueOrDefault()`
- `as` returns null on failure, `(Type)` throws — choose based on expected case
- `??=` assigns only if null — `x ??= y` is `x = x ?? y`
- `?.` short-circuits — `obj?.Method()?.Property` returns null if any part is null
- Nullable reference types are compile-time only — no runtime enforcement
- `default(T)` for reference types is null — even with NRT enabled
- Null in dictionary — `dict[key]` throws if missing, use `TryGetValue`

### types.md

# Type Traps

- Struct is value type — assignment copies, modifications don't affect original
- Boxing allocates — `object o = 5;` creates heap allocation
- `readonly` field can still have mutable reference type — contents can change
- `default(int)` is 0, `default(bool)` is false — not always obvious
- Struct in interface variable — boxed, modifications lost
- `Equals` on struct — default uses reflection (slow), override for performance
- `==` on struct — not defined by default, must implement
- Nullable value type boxing — `int? x = null; object o = x;` results in null object
- `decimal` vs `double` — decimal is exact but slower, use for financial


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "csharp",
  "displayName": "C#",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104454075,
    "commit": "https://github.com/openclaw/skills/commit/05d6967d21e86739bf4972b70ac62ad48f592796"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770679746896,
      "commit": "https://github.com/openclaw/skills/commit/f460b711db293b491dc4037cfaa812e0b993e0ea"
    }
  ]
}
```

