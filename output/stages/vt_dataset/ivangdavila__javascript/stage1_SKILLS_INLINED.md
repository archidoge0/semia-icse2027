---
name: JavaScript
slug: javascript
version: 1.0.3
description: Write robust JavaScript with async patterns, type coercion handling, and modern ES2023+ features.
---

## When to Use

User needs JavaScript expertise — from core language features to modern patterns. Agent handles async/await, closures, module systems, and ES2023+ features.

## Quick Reference

| Topic | File |
|-------|------|
| Async patterns | `async.md` |
| Type coercion rules | `coercion.md` |
| Array and object methods | `collections.md` |
| Modern ES features | `modern.md` |

## Equality Traps

- `==` coerces: `"0" == false` is true — use `===` always
- `NaN !== NaN` — use `Number.isNaN()`, not `=== NaN`
- `typeof null === "object"` — check `=== null` explicitly
- Objects compare by reference — `{} === {}` is false

## this Binding

- Regular functions: `this` depends on call site — lost in callbacks
- Arrow functions: `this` from lexical scope — use for callbacks
- `setTimeout(obj.method)` loses `this` — use arrow or `.bind()`
- Event handlers: `this` is element in regular function, undefined in arrow (if no outer this)

## Closure Traps

- Loop variable captured by reference — `let` in loop or IIFE to capture value
- `var` hoisted to function scope — creates single binding shared across iterations
- Returning function from loop: all share same variable — use `let` per iteration

## Array Mutation

- `sort()`, `reverse()`, `splice()` mutate original — use `toSorted()`, `toReversed()`, `toSpliced()` (ES2023)
- `push()`, `pop()`, `shift()`, `unshift()` mutate — spread `[...arr, item]` for immutable
- `delete arr[i]` leaves hole — use `splice(i, 1)` to remove and reindex
- Spread and `Object.assign` are shallow — nested objects still reference original

## Async Pitfalls

- Forgetting `await` returns Promise, not value — easy to miss without TypeScript
- `forEach` doesn't await — use `for...of` for sequential async
- `Promise.all` fails fast — one rejection rejects all, use `Promise.allSettled` if need all results
- Unhandled rejection crashes in Node — always `.catch()` or try/catch with await

## Numbers

- `0.1 + 0.2 !== 0.3` — floating point, use integer cents or `toFixed()` for display
- `parseInt("08")` works now — but `parseInt("0x10")` is 16, watch prefixes
- `Number("")` is 0, `Number(null)` is 0 — but `Number(undefined)` is NaN
- Large integers lose precision over 2^53 — use `BigInt` for big numbers

## Iteration

- `for...in` iterates keys (including inherited) — use `for...of` for values
- `for...of` on objects fails — objects aren't iterable, use `Object.entries()`
- `Object.keys()` skips non-enumerable — `Reflect.ownKeys()` gets all including symbols

## Implicit Coercion

- `[] + []` is `""` — arrays coerce to strings
- `[] + {}` is `"[object Object]"` — object toString
- `{} + []` is `0` in console — `{}` parsed as block, not object
- `"5" - 1` is 4, `"5" + 1` is "51" — minus coerces, plus concatenates

## Strict Mode

- `"use strict"` at top of file or function — catches silent errors
- Implicit globals throw in strict — `x = 5` without declaration fails
- `this` is undefined in strict functions — not global object
- Duplicate parameters and `with` forbidden

## [Additional Markdown]

### async.md

# Async Traps

- `new Promise(async (resolve) => {})` — async executor swallows errors
- `.then()` sin `.catch()` — unhandled rejection silenciosa
- `return promise` vs `return await promise` en try/catch — solo await catchea
- `await` fuera de async — syntax error (top-level await solo en modules)
- `await` en loop — secuencial, usar `Promise.all` para paralelo
- Olvidar `await` — variable es Promise, no valor
- `forEach(async () => {})` — NO espera, iteraciones corren paralelas
- `Promise.all` un reject — todo falla, usar `allSettled` para todos los resultados
- Múltiples awaits sin coordinar — order impredecible, race conditions
- Error en Promise dentro de setTimeout — unhandled, no está en chain
- Top-level await error en module — module no carga

### coercion.md

# Coercion Traps

- `[] == false` es true — array → "" → 0
- `null == undefined` es true — pero `null === undefined` false
- `NaN !== NaN` — usar `Number.isNaN(x)` para detectar
- `{} == {}` es false — objetos comparan por referencia
- `0` y `""` son falsy — `if (count)` falla cuando count es 0
- `"0"` es truthy pero `"0" == false` — ambos true
- `??` solo null/undefined — `0 ?? default` devuelve 0
- `||` cualquier falsy — `0 || default` devuelve default
- `?.` devuelve undefined, no null — APIs que esperan null fallan
- `"" + {}` vs `{} + ""` — segundo es 0, parsed como bloque vacío
- `String(Symbol())` ok — pero `"" + Symbol()` throws
- `Number("")` es 0 — probablemente no lo que querías
- `1 + "2"` es "12" pero `1 - "2"` es -1 — + concatena, - coerce
- `[1,2] + [3,4]` es "1,23,4" — arrays a strings

### collections.md

# Collection Traps

- `sort()` muta el original — y sin comparador es lexicográfico: [10, 2, 1]
- `reverse()` muta — usar `toReversed()` (ES2023) para copia
- `splice()` muta Y devuelve removidos — confusión de return
- `find()` devuelve undefined — igual que elemento undefined en array
- `indexOf()` con NaN devuelve -1 — NaN !== NaN, usar `includes()`
- `filter(Boolean)` remueve falsy — incluyendo 0 y "" que querías
- `[...array]` es shallow — objetos anidados comparten referencia
- `structuredClone()` deep pero no clona funciones, DOM nodes
- JSON parse/stringify pierde undefined, functions, Dates
- `for...in` incluye heredados — usar `Object.keys()` o `for...of`
- `delete obj.prop` es lento — asignar undefined si no importa
- `obj[key]` con key object — se convierte a "[object Object]"
- Set de objetos compara por referencia — {a:1} !== {a:1}

### modern.md

# Modern JS Traps

- `obj?.method()` vs `obj.method?.()` — primero chequea obj, segundo method
- `a?.b.c` throws si a.b es null — solo cortocircuita cadena derecha
- `??=` solo asigna si null/undefined — no falsy
- No mezclar `??` con `&&`/`||` sin paréntesis — syntax error
- Destructuring default solo undefined, no null — `{a=1}={a:null}` → a es null
- Nested destructuring — `{a:{b}}={a:null}` throws
- `this` antes de `super()` — error en constructor
- Private `#field` accesibles con devtools — no realmente privados
- `class` no hoistea — reference error si usas antes de declarar
- Circular imports — pueden dar undefined, depende de orden
- `import *` objeto frozen — no puedes modificar exports
- `structuredClone()` no clona funciones — throws error
- Top-level await solo en modules — scripts normales syntax error


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "javascript",
  "displayName": "JavaScript",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771105319706,
    "commit": "https://github.com/openclaw/skills/commit/68f168acbaa00dbd885c7914fad7df7ad9846c78"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770679572829,
      "commit": "https://github.com/openclaw/skills/commit/4dc9d829795cb8c9ea7c93d8595635af48dc6453"
    }
  ]
}
```

