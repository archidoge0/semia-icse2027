---
name: Ruby
slug: ruby
version: 1.0.1
description: Write reliable Ruby avoiding mutable string traps, block pitfalls, and metaprogramming bugs.
metadata: {"clawdbot":{"emoji":"💎","requires":{"bins":["ruby"]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Mutable strings, object equality | `objects.md` |
| Proc vs lambda, return behavior | `blocks.md` |
| Visibility, method_missing | `methods.md` |
| Array/hash mutation traps | `collections.md` |
| define_method, eval traps | `metaprogramming.md` |
| ActiveRecord, N+1, callbacks | `rails.md` |

## Critical Rules

- Strings are mutable — `s = "hi"; s << "!"; t = s` means t also has "!"
- `==` vs `equal?` vs `eql?` — `==` value, `equal?` identity, `eql?` hash equality
- Default hash value is shared — `Hash.new([])` shares same array, use block form
- `return` in proc returns from enclosing method — use lambda for local return
- Block variable shadows outer scope — `x = 1; [2].each { |x| }; x` is still 1 (3.0+)
- `method_missing` without `respond_to_missing?` — breaks `respond_to?` checks
- `private` in Ruby is per-object — `self.private_method` fails, implicit receiver works
- `||=` doesn't work for false/nil distinction — `false ||= true` replaces false
- Frozen string literals — `# frozen_string_literal: true` makes strings immutable
- `Symbol#to_proc` — `&:method_name` only works with no-argument methods
- `rescue => e` without type — catches StandardError, not Exception
- `ensure` always runs — even after return, use for cleanup

## [Additional Markdown]

### blocks.md

# Block/Proc/Lambda Traps

- `return` in proc — returns from enclosing method, not just the proc
- `return` in lambda — returns from lambda only, like a method
- Arity checking — lambda enforces argument count, proc doesn't
- `Proc.new` without block — captures block passed to enclosing method
- `yield` vs `block.call` — yield is faster but can't check `block_given?` after store
- Block to proc — `&block` in parameter converts block to proc
- Proc to block — `&proc` in call converts proc back to block
- Closure captures binding — variables captured by reference, not value

### collections.md

# Collection Traps

- `Hash.new(default)` — returns same object, mutations shared
- `Hash.new { |h,k| h[k] = [] }` — block form creates new object per key
- `array.map` returns new array — use `map!` for in-place
- `array.flatten` is recursive — use `flatten(1)` for one level
- `array.compact` removes nil — but not false, only nil
- Modify during iteration — may skip elements, iterate copy or use `delete_if`
- `Hash#each` order — guaranteed insertion order since Ruby 1.9
- `Set` requires `require 'set'` — not loaded by default
- `array - other` — uses `eql?` not `==`, subtraction by value

### metaprogramming.md

# Metaprogramming Traps

- `define_method` — captures closure, be careful with loop variables
- `eval` string — security risk, avoid with user input
- `class_eval` vs `instance_eval` — class_eval defines instance methods, instance_eval defines singleton
- `const_get` with user input — can access any constant, security risk
- `method(:name)` — raises NameError if method doesn't exist
- `send` bypasses visibility — can call private methods
- `public_send` — respects visibility, safer
- `extend` adds to singleton class — affects only that instance
- `included` callback — fires when module included, not when methods called

### methods.md

# Method Traps

- `private` — no explicit receiver, `self.private_method` fails
- `protected` — can call on other instances of same class
- `method_missing` — must also define `respond_to_missing?`
- Method visibility is runtime — can be changed after definition
- `alias` vs `alias_method` — `alias` is keyword (no comma), `alias_method` is method
- `super` without parens — passes all original arguments
- `super()` with parens — passes no arguments
- `prepend` vs `include` — prepend inserts before class in ancestor chain

### objects.md

# Object Traps

- String mutation — `str.upcase!` modifies in place, `upcase` returns new
- Default argument evaluated once — `def foo(arr=[])` shares array across calls
- `dup` vs `clone` — `clone` copies frozen state and singleton methods, `dup` doesn't
- `freeze` is shallow — frozen array's elements can still be modified
- Symbol memory — symbols never garbage collected (before 2.2), avoid dynamic symbols
- `nil.to_s` returns "" — silent conversion can hide bugs
- Integer division — `5/2` is 2, use `5.0/2` or `5.fdiv(2)` for float
- Range exclude end — `(1...5)` excludes 5, `(1..5)` includes 5

### rails.md

# Rails/ActiveRecord Traps

- N+1 queries — use `includes(:association)` to eager load
- `update_all` skips callbacks — bypasses validations too
- `delete` vs `destroy` — delete skips callbacks, destroy runs them
- `where.not(nil)` — `where.not(field: nil)` not `where(field: !nil)`
- Transaction rollback — `raise ActiveRecord::Rollback` only works inside transaction block
- `find_each` for large datasets — loads in batches, avoids memory bloat
- Callback order — before callbacks can halt chain by returning false (Rails < 5) or throwing
- `pluck` vs `map` — pluck is SQL-only, more efficient for single columns
- `presence` vs `present?` — `presence` returns value or nil, `present?` returns boolean
- Memoization with nil — `@var ||= compute` recalculates if nil, use `defined?`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "ruby",
  "displayName": "Ruby",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771104457791,
    "commit": "https://github.com/openclaw/skills/commit/0891ec43fa29148206fdbaa869c167bd9abf0aef"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770680326087,
      "commit": "https://github.com/openclaw/skills/commit/40f008940ff2c7e4066ea35b38d4e0444afc1069"
    }
  ]
}
```

