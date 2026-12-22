---
name: C
slug: c
version: 1.0.1
description: Write safe C avoiding memory corruption, buffer overflows, and undefined behavior traps.
metadata: {"clawdbot":{"emoji":"⚙️","requires":{"bins":["gcc","clang"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| malloc/free, leaks, double free | `memory.md` |
| Null, dangling, pointer arithmetic | `pointers.md` |
| Null terminator, buffer overflow | `strings.md` |
| Integer overflow, signed/unsigned | `types.md` |
| Macro traps, include guards | `preprocessor.md` |
| Common undefined behavior | `undefined.md` |

## Critical Rules

- `malloc` returns `void*` — cast required in C++, optional in C but check for NULL
- `free(ptr); ptr = NULL;` — always null after free to prevent double-free
- `sizeof(array)` in function gives pointer size, not array size — pass length separately
- `char str[5] = "hello";` — no room for null terminator, UB when used as string
- `strcpy` doesn't check bounds — use `strncpy` and manually null-terminate
- Signed overflow is UB — compiler can optimize assuming it never happens
- `i++ + i++` is UB — no sequence point between modifications
- Returning pointer to local variable — dangling pointer, UB on use
- `#define SQUARE(x) x*x` — `SQUARE(1+2)` = `1+2*1+2` = 5, not 9
- `memcpy` with overlapping regions — use `memmove` instead
- Uninitialized variables — contain garbage, UB if used
- Array out of bounds — no runtime check, silent corruption or crash

## [Additional Markdown]

### memory.md

# Memory Management Traps

- `malloc(0)` may return NULL or valid pointer — implementation-defined, always check
- `realloc(ptr, 0)` may free and return NULL — don't assign directly to ptr (leak on failure)
- `free()` on stack memory — crash or corruption
- Forgetting to free in all exit paths — use goto cleanup pattern or wrapper
- `calloc` zeros memory, `malloc` doesn't — uninitialized reads are UB
- Double free — undefined behavior, often exploitable security bug
- Use after free — dangling pointer access, UB
- Memory leak in loop — allocate before loop or free inside
- `sizeof(*ptr)` vs `sizeof(type)` — prefer former, survives type changes

### pointers.md

# Pointer Traps

- Dereferencing NULL — crash (usually), UB technically
- Pointer arithmetic past array bounds — UB even without dereference
- `int *p = arr; p[10]` when arr has 5 elements — silent corruption
- Comparing pointers from different arrays — UB, result meaningless
- `void*` arithmetic — not allowed in standard C (GCC extension)
- Casting `int*` to `char*` okay, reverse may violate alignment
- Function pointers with wrong signature — UB when called
- Returning `&local_var` — dangling pointer

### preprocessor.md

# Preprocessor Traps

- `#define MAX(a,b) a>b?a:b` — `MAX(x,y)+1` breaks, need outer parens
- `#define SQ(x) (x)*(x)` — `SQ(i++)` evaluates i++ twice
- Missing include guards — multiple inclusion, redefinition errors
- `#if MACRO` when MACRO undefined — treated as 0, not error
- Macro expanding to multiple statements — wrap in `do { } while(0)`
- `#define FOO` vs `#define FOO 1` — `#if FOO` vs `#ifdef FOO` behavior
- Stringify `#x` and paste `a##b` — require extra macro layer for expansion

### strings.md

# String Traps

- Missing null terminator — `strlen`, `printf %s`, `strcpy` read until they find `\0`
- `strncpy(dst, src, n)` doesn't null-terminate if src >= n — add `dst[n-1] = '\0'`
- `gets()` — never use, removed in C11, no bounds checking
- `sprintf` — use `snprintf` to prevent buffer overflow
- `strtok` modifies the string — don't use on literals or shared strings
- String literals are read-only — `char *s = "hi"; s[0] = 'H';` is UB
- `strlen` is O(n) — cache result in loops
- `strcmp` returns <0, 0, >0 — not just -1, 0, 1

### types.md

# Type Traps

- Signed integer overflow — UB, compiler may remove "impossible" checks
- `unsigned - unsigned` when result negative — wraps to large positive
- `-1 > 1u` is true — signed converts to unsigned, -1 becomes UINT_MAX
- `char` signedness is implementation-defined — use `signed char` or `unsigned char`
- `int x = 1 << 31` — UB if int is 32-bit (shifts into sign bit)
- `sizeof` returns `size_t` (unsigned) — mixing with signed in comparison is dangerous
- Float-to-int truncates — `(int)3.9` is 3
- `INT_MIN / -1` — overflow, UB

### undefined.md

# Undefined Behavior Traps

- Modifying string literal — `char *s = "x"; s[0] = 'y';`
- Accessing uninitialized variable — any value, optimizer assumes never happens
- Signed overflow — `INT_MAX + 1` is UB, not wrap
- NULL dereference — UB, optimizer may remove null checks
- Missing return in non-void function — UB if caller uses value
- Shift by negative or >= width — `1 << 32` on 32-bit int is UB
- Modifying same object twice between sequence points — `i = i++`
- Type punning through pointer cast — use union or memcpy
- Strict aliasing violation — `*(int*)&float_var` is UB
- Infinite loop without side effects — may be optimized away


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "c",
  "displayName": "C",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104449646,
    "commit": "https://github.com/openclaw/skills/commit/2080d8987aeb79b638ecfd615e1e72f9b8c24801"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770680075915,
      "commit": "https://github.com/openclaw/skills/commit/82e5529e53cc34261b0bd419b1e16d3e971ce58f"
    }
  ]
}
```

