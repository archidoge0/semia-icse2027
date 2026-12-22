---
name: Go
slug: go
version: 1.0.2
description: Write reliable Go code avoiding goroutine leaks, interface traps, and common concurrency bugs.
metadata: {"clawdbot":{"emoji":"🐹","requires":{"bins":["go"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Concurrency patterns | `concurrency.md` |
| Interface and type system | `interfaces.md` |
| Slices, maps, strings | `collections.md` |
| Error handling patterns | `errors.md` |

## Goroutine Leaks

- Goroutine blocked on channel with no sender = leak forever—always ensure channel closes or use context
- Unbuffered channel send blocks until receive—deadlock if receiver never comes
- `for range` on channel loops forever until channel closed—sender must `close(ch)`
- Context cancellation doesn't stop goroutine automatically—must check `ctx.Done()` in loop
- Leaked goroutines accumulate memory and never garbage collect

## Channel Traps

- Sending to nil channel blocks forever—receiving from nil also blocks forever
- Sending to closed channel panics—closing already closed channel panics
- Only sender should close channel—receiver closing causes sender panic
- Buffered channel full = send blocks—size buffer for expected load
- `select` with multiple ready cases picks randomly—not first listed

## Defer Traps

- Defer arguments evaluated immediately, not when deferred function runs—`defer log(time.Now())` captures now
- Defer in loop accumulates—defers stack, run at function end not iteration end
- Defer runs even on panic—good for cleanup, but recover only in deferred function
- Named return values modifiable in defer—`defer func() { err = wrap(err) }()` works
- Defer order is LIFO—last defer runs first

## Interface Traps

- Nil concrete value in interface is not nil interface—`var p *MyType; var i interface{} = p; i != nil` is true
- Type assertion on wrong type panics—use comma-ok: `v, ok := i.(Type)`
- Empty interface `any` accepts anything but loses type safety—avoid when possible
- Interface satisfaction is implicit—no compile error if method signature drifts
- Pointer receiver doesn't satisfy interface for value type—only `*T` has the method

## Error Handling

- Errors are values, not exceptions—always check returned error
- `err != nil` after every call—unchecked errors are silent bugs
- `errors.Is` for wrapped errors—`==` doesn't work with `fmt.Errorf("%w", err)`
- Sentinel errors should be `var ErrFoo = errors.New()` not recreated
- Panic for programmer errors only—return error for runtime failures

## Slice Traps

- Slice is reference to array—modifying slice modifies original
- Append may or may not reallocate—never assume capacity
- Slicing doesn't copy—`a[1:3]` shares memory with `a`
- Nil slice and empty slice differ—`var s []int` vs `s := []int{}`
- `copy()` copies min of lengths—doesn't extend destination

## Map Traps

- Reading from nil map returns zero value—writing to nil map panics
- Map iteration order is random—don't rely on order
- Maps not safe for concurrent access—use `sync.Map` or mutex
- Taking address of map element forbidden—`&m[key]` doesn't compile
- Delete from map during iteration is safe—but add may cause issues

## String Traps

- Strings are immutable byte slices—each modification creates new allocation
- `range` over string iterates runes, not bytes—index jumps for multi-byte chars
- `len(s)` is bytes, not characters—use `utf8.RuneCountInString()`
- String comparison is byte-wise—not Unicode normalized
- Substring shares memory with original—large string keeps memory alive

## Struct and Memory

- Struct fields padded for alignment—field order affects memory size
- Zero value is valid—`var wg sync.WaitGroup` works, no constructor needed
- Copying struct with mutex copies unlocked mutex—always pass pointer
- Embedding is not inheritance—promoted methods can be shadowed
- Exported fields start uppercase—lowercase fields invisible outside package

## Build Traps

- `go build` caches aggressively—use `-a` flag to force rebuild
- Unused imports fail compilation—use `_` import for side effects only
- `init()` runs before main, order by dependency—not file order
- `go:embed` paths relative to source file—not working directory
- Cross-compile: `GOOS=linux GOARCH=amd64 go build`—easy but test on target

## [Additional Markdown]

### collections.md

# Slice, Map, String Traps

- `b := a[1:3]` shares backing array — no copy
- Append may or may not reallocate — never assume capacity
- Large slice keeps entire backing array alive — copy if extracting small piece
- `append([]int{}, a...)` es copy — `copy()` necesita pre-allocation
- Nil slice vs empty slice — `var s []int` ≠ `s := []int{}`
- Slice to function shares memory — mutations visible to caller
- `clear(s)` zeros but keeps length — use `s = s[:0]` to empty
- Nil map read returns zero — write panics
- Map iteration order random — don't rely on it
- Maps not concurrent-safe — use `sync.Map` or mutex
- `&m[key]` doesn't compile — can't address map element
- Delete during iteration safe — add may skip or revisit
- `len(s)` is bytes — use `utf8.RuneCountInString` for chars
- `s[i]` is byte not rune — `for _, r := range s` for runes
- String concat in loop O(n²) — use `strings.Builder`
- `string(65)` is "A" — use `strconv.Itoa` for decimal

### concurrency.md

# Concurrency Traps

- Goroutine sin exit condition = forever — usar `ctx.Done()` o channel close
- `go func()` captura por referencia — loop variable trap: `go func(i int)` no `go func()`
- No way to kill goroutine from outside — must cooperate via context/channel
- Unbuffered channel = sync point — sender waits for receiver
- Buffer size 1 ≠ async — still blocks when full
- `select` multiple ready = random — not first listed
- Empty `select{}` blocks forever — useful for blocking main
- `default` makes select non-blocking — careful with busy loops
- Nil channel in select ignored — useful for disabling cases
- `defer mu.Unlock()` right after `Lock()` — don't do work between
- Lock/unlock in same function — avoid passing locked mutex
- Copying struct with mutex copies unlocked — always pass pointer
- `atomic.Value` Store must be same type — panics otherwise
- Atomic read + atomic write ≠ atomic read-modify-write — use `AddInt64`
- `context.TODO()` in prod = no cancellation — replace before shipping
- Context values wrong type = silent nil — use typed keys

### errors.md

# Error Handling Traps

- `fmt.Errorf("x: %w", err)` wraps — `%v` loses the chain
- `errors.Is(err, target)` checks chain — `==` only exact match
- `errors.As(err, &target)` extracts — pointer to pointer required
- Sentinel `errors.New()` called each time = new instance — define once as `var`
- Sentinel compared with `==` fails if wrapped — use `errors.Is`
- `if err != nil { return err }` loses context — wrap with `%w`
- `val, err := f()` — `val` may be valid even when `err != nil`
- Panic in goroutine crashes program — recover only in same goroutine
- `recover()` only in deferred function — not regular call
- Panic for bugs, error for expected — don't panic on user input
- Error type should be `*MyError` not `MyError` — pointer receiver
- `Unwrap()` enables `errors.Is/As` — forget and chain breaks
- Returning `(*MyError)(nil)` returns non-nil interface — nil trap
- `log.Fatal` calls `os.Exit(1)` — defers don't run

### interfaces.md

# Interface Traps

- `var p *MyType = nil; var i interface{} = p` → `i != nil` TRUE — nil trap
- Interface nil only when BOTH type AND value are nil
- Returning nil pointer as interface = non-nil interface
- Pointer receiver `*T` has method — value `T` doesn't satisfy interface
- Interface method signature drift compiles — implicit satisfaction
- Empty interface accepts nil — `var i interface{}=nil; i==nil` true
- Assertion without ok panics — `s := i.(string)` crashes if not string
- Type switch doesn't work with generics — use reflect for `T`
- Asserting to interface checks method set — not underlying type
- Embedded nil pointer exposes methods that panic — check before calling
- Shadowing embedded method is silent — no override warning
- Embedding pointer to interface almost always wrong
- Interface 10+ methods = nobody implements — break into smaller
- Returning interface hides concrete methods — needs assertion


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "go",
  "displayName": "Go",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771105340457,
    "commit": "https://github.com/openclaw/skills/commit/515f08c4a930577f34b84eb18fa2484e43f8d853"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771080843972,
      "commit": "https://github.com/openclaw/skills/commit/15ab867e3058781cd8fd3c089d8b204057977be3"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770678609786,
      "commit": "https://github.com/openclaw/skills/commit/03d5732eb212e4a9ffa5c7900d3aa1988eb3229f"
    }
  ]
}
```

