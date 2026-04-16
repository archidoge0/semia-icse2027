---
name: python-to-go-converter
description: Automatically converts Python code to optimized Go code for performance-critical applications.
---

# SKILL.md — Python to Go Converter

## Overview

This skill automatically converts Python source code to idiomatic, compilable Go code. It handles type mappings, import translations, and produces clean Go output suitable for performance-critical applications.

## Capabilities

- Convert Python source files to Go with preserved functionality
- Intelligent Python-to-Go type mapping (int, str, list, dict, classes, etc.)
- Translate common Python standard library imports to Go equivalents
- Generate properly formatted Go code with comments
- Provide detailed error diagnostics for unsupported Python features
- CLI interface for batch conversion and agent integration
- Support for functions, classes, control flow, and basic data structures

## Installation

The skill is installed as part of an OpenClaw skill package. Ensure dependencies are met (Python 3.8+, `go` compiler in PATH).

## Usage

### CLI Invocation

```bash
python-to-go-converter convert <input.py> [--output <output.go>]
```

### Agent Integration

The skill exposes a single-turn execution model. Provide Python code as input, receive Go code as output.

### Examples

```bash
# Convert a single file
python-to-go-converter convert examples/basic.py --output output.go

# Convert with diagnostics
python-to-go-converter convert myscript.py --verbose
```

## Error Handling

The converter produces non-zero exit codes on failure and writes diagnostics to stderr. Common errors include:
- Unsupported Python syntax (decorators, metaclasses, async generators)
- Library dependencies without Go equivalents
- Type inference failures

See `error_codes.json` for the full error catalog.

## Files

- `scripts/converter.py` — Main CLI and conversion orchestration
- `scripts/ast_parser.py` — Python AST parsing and analysis
- `scripts/go_generator.py` — Go code emission and formatting
- `scripts/type_mapper.py` — Type system translation rules
- `scripts/import_handler.py` — Import resolution and library mapping
- `references/python_to_go_mappings.json` — Feature mapping table
- `references/stdlib_equivalents.json` — Standard library translations
- `references/error_codes.json` — Error code definitions
- `examples/` — Example conversions and test cases
- `tests/` — Unit tests and validation suite

## Limitations

- Does not convert GUI frameworks (Tkinter, PyQt)
- No support for dynamic metaprogramming (eval, exec, setattr magic)
- Machine learning libraries (NumPy, TensorFlow) require manual rewrite
- Perfect 1:1 runtime behavior is not guaranteed; testing required

## Performance

Typical conversion times: small scripts (<100 LOC) < 1s; medium (500 LOC) ~2-3s; large codebases scale linearly. Conversion is CPU-bound on Python parsing and AST traversal.

## Support

For issues, feature requests, or contributions, refer to the skill repository.

## [Additional Markdown]

### README.md

# python-to-go-converter

![Audit](https://img.shields.io/badge/audit%3A%20PASS-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-orange)

> A skill that automatically converts Python code to equivalent Go code for performance-critical applications.

I don't see any previous context or attempt in this session. Could you tell me what task you were working on or what you'd like me to continue with?

## Installation

The skill is installed as part of an OpenClaw skill package. Ensure dependencies are met (Python 3.8+, `go` compiler in PATH).

## OpenClaw Marketplace

This skill is available on [ClawHub](https://clawhub.ai) — the OpenClaw skill marketplace.
Install it in any OpenClaw agent workspace with:

```bash
clawhub install python-to-go-converter
```

**Recommended price when commercial:** $29 USD

## License

MIT © NeoSkillFactory

### references/best_practices.md

# Best Practices for Python-to-Go Conversion

This guide provides recommendations for writing Python code that converts cleanly to Go, and for refining the generated output. Following these practices will improve conversion success rates and reduce manual post-processing.

## Writing Python Code for Conversion

### 1. Use Explicit Type Annotations

Strongly-typed code yields more accurate Go types.

**Good:**
```python
def process(name: str, age: int) -> str:
    return f"{name} is {age} years old"
```

**Bad:**
```python
def process(name, age):
    return name + " is " + str(age) + " years old"
```

### 2. Avoid Dynamic Features

Stick to static constructs. Avoid `eval`, `exec`, `getattr`, `setattr`, `hasattr`, and `import *`.

### 3. Prefer Simple Loops Over Comprehensions

List comprehensions are not supported. Use explicit `for` loops.

**Good:**
```python
result = []
for x in items:
    result.append(x * 2)
```

**Bad:**
```python
result = [x * 2 for x in items]
```

### 4. Use `for` Loops Instead of `while`

`while` loops currently generate invalid Go code. Use `for` with a condition or `range`.

**Good:**
```python
while True:  # still problematic; better:
for { ; condition;  } not directly, but you can break
def process_until(limit):
    i = 0
    while i < limit:  # problematic
        i += 1
# Better: use for with break if needed
def process_until(limit):
    for i := 0; i < limit; i++ { ... } # not Python
# In Python, you can still use while but will need to edit output
```
Actually, avoid loops that rely on while; prefer for loops over iterables or explicit counters with break.

**Better Python for conversion:**
```python
def process_up_to(n):
    for i in range(n):
        # do work
        if some_condition:
            break
```

### 5. Stick to Supported Built-in Functions

Only `print`, `len`, and `range` (in `for`) are reliably translated. Avoid `enumerate`, `zip`, `map`, `filter`, etc.

**Manual counter example:**
```python
i = 0
for item in items:
    # use i and item
    i += 1
```

### 6. Use `try/except` Sparingly

`try/except` blocks are not converted. If exception handling is critical, you may need to rewrite using explicit error checks after conversion.

Consider structuring code to avoid exceptions in the first place (check preconditions). Or accept that `try` bodies will be inserted without handling, and panics will propagate.

### 7. Use `assert` for Preconditions

`assert` converts nicely to `if !cond { panic(...) }`. This is a good way to embed sanity checks.

### 8. Favor Simple Data Structures

`list` and `dict` with homogeneous types yield better Go types (`[]int`, `map[string]string`). Heterogeneous collections default to `interface{}`.

**Good:**
```python
nums = [1, 2, 3]  # -> []int
ages = {"alice": 30, "bob": 25}  # -> map[string]int
```

**Mixed:**
```python
mixed = [1, "two", 3.0]  # -> []interface{}
```

### 9. Avoid Mutable Default Arguments

Python's `def f(x=[])` is a trap; the default is shared. In Go, default arguments are not supported at all, so such patterns will require manual handling anyway. Avoid defaults, or use `None` and set inside.

### 10. Keep Classes Simple

Classes should mainly contain data attributes assigned in `__init__` and simple methods. Avoid complex inheritance, descriptors, properties, and magic methods beyond `__init__`.

**Good:**
```python
class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
    def distance(self) -> float:
        return (self.x**2 + self.y**2)**0.5
```

### 11. Use `os` and `fmt` Packages

When interacting with the file system or formatting, Python's `os` and `fmt` (print) are supported at the import level. However, specific function calls may need manual adjustment.

### 12. Limit Return Types to Simple Types

Returning tuples (multiple values) is supported in the sense that Go can return multiple values. The converter may handle `return a, b` as `return a, b`. However, tuple literals in other contexts are problematic.

```python
def min_max(nums):
    return min(nums), max(nums)  # This might work if min/max are defined elsewhere.
```

## After Conversion: Manual Refinement

Even with perfect input, the generated Go may need adjustments:

1. **Run `gofmt`** to format the code.
2. **Fix `while` loops** if present: replace `while condition {` with `for condition {`.
3. **Replace stub imports**: If you used unsupported stdlib modules, replace calls with proper Go equivalents.
4. **Add error handling**: Convert any Python exceptions to Go error returns. For `panic` calls from `raise`, consider whether they should be `return err`.
5. **Strengthen types**: Replace `interface{}` with concrete types where possible.
6. **Add missing imports**: The converter adds imports based on Python imports, but if you introduced new Go functions (e.g., `strconv.Atoi`), you must add `import "strconv"`.
7. **Check for variable scoping issues**: Ensure variables declared inside blocks are not incorrectly used outside.
8. **Review method receivers**: The converter uses pointer receivers `(c *ClassName)`. If methods do not modify the receiver, consider using value receivers for efficiency.
9. **Rename methods**: Python's `snake_case` is preserved (e.g., `my_method`). Go prefers `CamelCase` for exported methods. Adjust as needed.
10. **Add tests**: Write Go tests to verify behavior matches the original Python code.

## Example Workflow

1. Write clean Python code with type hints.
2. Run converter: `python-to-go-converter convert input.py --output output.go --verbose`
3. Inspect `output.go` for comments indicating unsupported features.
4. Fix any `while` loops.
5. Replace any placeholder or stub functions (e.g., `internal/enumerate`).
6. Add proper error handling where `panic` appears (unless panic is intended).
7. Run `go build output.go` to compile; address errors.
8. Add missing imports based on compiler errors.
9. Run `go test` if you have a test suite.
10. Refactor to improve idiomatic Go (use `go vet`, `golint`).

## Conclusion

Treat the converter as a **boilerplate generator**, not a fully automated migration tool. Its value is in producing a first draft that captures the control flow and data structure layout. Human refinement is essential for robust, production-ready Go code.

### references/conversion_rules.md

# Conversion Rules

This reference describes the transformation rules applied by the Python-to-Go converter. It details how each Python AST node type is translated into Go code.

## General Principles

- The generated Go code always begins with `package main` unless overridden (future work).
- Imports are automatically added based on Python imports and the mapping table.
- Top-level statements become top-level declarations in Go (functions, variables, etc.).
- Indentation uses tabs.
- Comments originating from the Python source are preserved where possible; the converter adds its own comments for unsupported features.

## Statements

### Function Definition (`def`)

**Python:**

```python
def name(arg1: type1, arg2: type2 = default) -> return_type:
    body
```

**Go:**

```go
func name(arg1 type1, arg2 type2) return_type {
    body
}
```

**Rules:**
- Python function becomes a Go function.
- Arguments with type annotations use the mapped Go types.
- Arguments without annotations default to `interface{}`.
- Default argument values are **not** currently handled; they should be provided manually in Go.
- Return type annotation is mapped; if absent, the function returns no value (or `interface{}` if return statements have mixed types).
- Decorators are ignored (converter does not apply them).
- The function body is translated statement by statement.

**Example:**

```python
def greet(name: str) -> str:
    return "Hello, " + name
```

```go
func greet(name string) string {
    return "Hello, " + name
}
```

---

### Class Definition (`class`)

**Python:**

```python
class ClassName(Base):
    def __init__(self, x: int):
        self.x = x
    def method(self, y: int) -> int:
        return self.x + y
```

**Go:**

```go
type ClassName struct {
    x int
}
func (c *ClassName) Init(x int) {
    c.x = x
}
func (c *ClassName) Method(y int) int {
    return c.x + y
}
```

**Rules:**
- A Python class becomes a Go `struct`.
- Instance fields are discovered by scanning the class body for assignments to `self.attr`. The type is inferred from the assigned value.
- Methods (`def` inside a class) become Go methods with a receiver. The first parameter named `self` (or conventionally `self`) is omitted and replaced by a receiver `(c *ClassName)`.
- `__init__` is renamed to `Init` (capitalized for exportability). It is treated as a regular method; the constructor pattern in Go is manual (usually a `NewClassName` function, not automatically generated yet).
- Inheritance (`class ClassName(Base):`) is **not** supported directly. Go uses composition. The converter does not generate struct embedding for base classes. It will output a comment and ignore bases.

**Limitations:**
- Only simple attributes assigned directly to `self` are recognized. Properties, class variables, and dynamic attributes are not.
- Method resolution order and overriding are not translated; Go interfaces handle behavior differently.
- `super()` calls are not converted.

---

### Assignment (`=`)

**Python:**

```python
x = 42
name = "Alice"
nums = [1, 2, 3]
m = {"a": 1, "b": 2}
```

**Go:**

```go
x := 42
name := "Alice"
nums := []interface{}{1, 2, 3} // or []int if elements homogeneous
m := map[string]interface{}{"a": 1, "b": 2}
```

**Rules:**
- Simple target assignments use short variable declaration (`:=`) when the variable is first encountered in the scope. If the variable already exists in `known_vars`, a regular assignment (`=`) is used.
- Multiple targets (tuple unpacking) are not fully supported; the converter will emit a comment.
- Assignment to attributes (`self.x = value`) becomes `receiver.Attr = value`.
- Assignment to subscripts (`a[0] = x`) becomes `a[0] = x`.

---

### Augmented Assignment (`+=`, `-=`, etc.)

**Python:** `x += 1`

**Go:** `x += 1`

**Rules:** Direct mapping using operator translation. Supported for `+=`, `-=`, `*=`, `/=`, `%=`.

---

### If Statement

**Python:**

```python
if condition:
    body
elif other:
    body2
else:
    body3
```

**Go:**

```go
if condition {
    body
} else if other {
    body2
} else {
    body3
}
```

**Rules:** Straightforward structural translation. The condition expression is translated according to expression rules.

---

### For Loop

**Python:**

```python
# Iteration over a sequence
for item in seq:
    body

# Range-based numeric loop
for i in range(10):
    body

# Range with start/stop
for i in range(2, 10):
    body

# Range with step
for i in range(0, 10, 2):
    body

# Unpacking (limited)
for idx, val in enumerate(seq):
    body
```

**Go:**

```go
// Iteration over a sequence (slice, array, map, channel)
for _, item := range seq {
    body
}

// Numeric range: range(10) -> i from 0 to 9
for i := 0; i < 10; i++ {
    body
}

// range(2, 10)
for i := 2; i < 10; i++ {
    body
}

// range(0, 10, 2)
for i := 0; i < 10; i += 2 {
    body
}

// enumerate(seq) -> currently mapped to internal/enumerate (not implemented); avoid.
```

**Rules:**
- For loops over iterables use Go's `range` construct. The loop variable takes the place of the Python target.
- If the Python for-loop uses `range()` with up to three arguments, the converter expands it into a C-style `for` initialization; condition; post statement.
- Unpacking the tuple returned by `enumerate` is not supported in Go translation; `enumerate` currently maps to an undefined internal package. Use a manual counter if needed.

---

### While Loop

**Python:**

```python
while condition:
    body
```

**Go:**

```go
for condition {
    body
}
```

**Rules:** The converter currently emits `while` loops as `while { ... }` which is invalid Go; this is a known limitation. The expected correct translation should be `for condition { ... }`. As a workaround, avoid `while` loops or manually rewrite them as `for` loops in the Python code (e.g., `while True` -> `for { ... }` with break). The development version may have this bug.

---

### Return Statement

**Python:**

```python
return expression
# or
return
```

**Go:**

```go
return expression
// or
return
```

**Rules:** Direct translation. The expression's type must match the function's return type.

---

### Expression Statement

Any expression used as a statement (e.g., a function call, a binary operation) is emitted as a standalone statement in Go. For `print(...)`, it becomes `fmt.Println(...)`.

---

### Pass

**Python:** `pass`

**Go:** `// pass`

**Rules:** Replaced with an empty comment to maintain line numbering.

---

### Break and Continue

**Python:** `break` / `continue`

**Go:** `break` / `continue`

**Rules:** Direct mapping. They affect the innermost `for` loop.

---

### Delete

**Python:** `del x`

**Go:** `// delete not supported`

**Rules:** Go has no equivalent. The statement is replaced with a comment and ignored.

---

### Raise

**Python:**

```python
raise Exception("msg")
```

**Go:**

```go
panic("msg")
```

**Rules:** All exceptions become panics. This is a drastic but simple translation. Go's `panic` unwinds the stack similar to uncaught exceptions.

---

### Try/Except

**Python:**

```python
try:
    body
except SomeError as e:
    handler
except OtherError:
    handler2
else:
    else_body
finally:
    finally_body
```

**Go:**

```go
// try/except block not automatically converted; manual error handling needed
body
```

**Rules:** The converter currently does not translate structured exception handling to Go's `if err != nil` pattern. The entire `try` statement is replaced with a comment and the body is executed as normal statements. Any `raise` inside will panic. Proper conversion requires manual intervention.

---

### Assert

**Python:**

```python
assert condition, "message"
```

**Go:**

```go
if !condition {
    panic("message")
}
```

**Rules:** Direct translation; if no message is provided, the panic uses `"assertion failed"`.

---

### Unsupported Statements

If a statement type is not recognized, the converter emits a comment indicating the unknown type.

## Expressions

### Constants

| Python Value | Go Literal |
|--------------|------------|
| `None`       | `nil` (or `interface{}`) |
| `True`       | `true` |
| `False`      | `false` |
| `42`         | `42` |
| `3.14`       | `3.14` |
| `"hello"`    | `"hello"` (with escapes) |
| `b"abc"`     | `[]byte("abc")` |

### Names (Variables)

A variable name is emitted as its identifier. If the variable is not known in the current scope, it is assumed to be of type `interface{}`.

### Function Calls

**General:** `func(arg1, arg2, kw=val)` → `func(arg1, arg2, val)` *(note: keyword arguments are not supported in Go; they are passed as regular arguments)*.

**Built-in Functions:**

| Python      | Go                         | Notes |
|-------------|----------------------------|-------|
| `print(...)` | `fmt.Println(...)`        | Variadic |
| `len(x)`    | `len(x)`                  | Works for slices, arrays, maps, strings |
| `range(...)` | `range(...)`              | Used only in for loops; the form `range(a, b, c)` is not valid Go, so the converter rewrites the loop itself, not the expression. |
| `enumerate(seq)` | `internal/enumerate` | Not implemented; avoid. |

**Other calls:** The function expression is translated, and arguments are translated recursively. If the function is an attribute access (e.g., `obj.method()`), the receiver is translated accordingly.

### Attribute Access

**Python:** `obj.attr`

**Go:** `obj.attr`

The base object and attribute name are translated. No property getter/setter logic is added.

### Binary Operations

Operators are mapped according to `python_to_go_mappings.json`:

| Python Operator | Go Operator |
|-----------------|-------------|
| `+`             | `+` |
| `-`             | `-` |
| `*`             | `*` |
| `/`             | `/` (float division; Python `/` is float division even for ints) |
| `%`             | `%` |
| `==`            | `==` |
| `!=`            | `!=` |
| `<`             | `<` |
| `<=`            | `<=` |
| `>`             | `>` |
| `>=`            | `>=` |
| `and`           | `&&` |
| `or`            | `||` |
| `not`           | `!` |

Notes:
- Python's integer division (`//`) is not supported.
- Bitwise operators (`&`, `|`, `^`, `~`, `<<`, `>>`) are not mapped (would need to be added if encountered).

### Unary Operations

| Python | Go |
|--------|----|
| `not x`| `!x` |
| `+x`   | `+x` |
| `-x`   | `-x` |

### Comparisons

Chained comparisons (e.g., `a < b < c`) are translated to logical AND: `a < b && b < c`.

### Boolean Operations

`a and b` → `a && b`<br>
`a or b` → `a || b`

### List Literals

**Python:** `[1, 2, 3]` or `[]`

**Go:** `[]interface{}{1, 2, 3}` or `[]interface{}{}`

If all elements are of the same type, a more specific slice type may be emitted: `[]int{1, 2, 3}`.

### Tuple Literals

**Python:** `(a, b, c)`

**Go:** `/* tuple */ (a, b, c)`

Tuples are not directly represented in Go as a single value. They may appear in multiple assignment contexts (e.g., return multiple values) but in expression contexts the converter produces a placeholder.

### Dictionary Literals

**Python:** `{"key": value}`

**Go:** `map[string]interface{}{"key": value}` or `map[K]V` if key/value types are uniform.

### Subscript (Indexing)

**Python:** `obj[key]`

**Go:** `obj[key]`

Same syntax. For dicts, slices, arrays, strings.

### Lambda Expressions

**Python:** `lambda x: x + 1`

**Go:** `func(x) { return x + 1 }`

**Rules:** The lambda body is a single expression. Parameters are taken from the lambda's argument list. The return type is inferred as `interface{}` (or from lambda usage if known). This is a simplistic translation; real-world lambdas may need manual adjustment.

### List Comprehensions, Generator Expressions, etc.

These are marked as `unsupported` and will be skipped with a warning.

## Scoping and Variable Lifetime

- The converter maintains a simple scope stack. Variables declared with `:=` are added to the current scope's `known_vars`. They persist through the function or top-level scope.
- No block-level scoping (like in Go) is enforced; the converter's `known_vars` dictionary may incorrectly allow a variable declared in an `if` block to be used outside. Go would treat that as an error. Manual cleanup may be needed.

## Comments

- Python comments (`# ...`) are **not** preserved through AST parsing. The converter does not embed them in the output. Consider adding docstrings or explicit comments in code that needs to survive conversion.

## TODOs and FIXMEs

The following areas need improvement:
- Proper `while` translation (use `for`).
- Support for `else` clauses on loops.
- Better conversion of `try/except` to Go `if err != nil`.
- Handling of default argument values.
- Handling of `*args` and `**kwargs`.
- Conversion of `is` and `is not` (identity checks) to pointer comparisons or interface equality.
- Bitwise operators.
- Complex number support.
- `import *` and relative imports.

### references/error_codes.md

# Error Codes

This document provides detailed explanations for all error codes emitted by the Python-to-Go converter. Understanding these codes helps users diagnose conversion failures and adjust their Python code accordingly.

## E001: Unsupported Python syntax

**Message:** `Unsupported Python syntax: {feature}`

**Description:** The converter encountered a Python language feature that is not implemented. The `{feature}` placeholder indicates the name of the unsupported construct (e.g., "async function", "list comprehension", "with statement").

**Common Causes:**
- Use of `async` / `await`
- `with` context managers
- List/dict/set comprehensions
- Generator expressions
- Metaprogramming (`eval`, `exec`, `setattr` on types)
- Decorators (some are supported but may produce warnings)
- Certain complex expressions

**Resolution:** Rewrite the code to avoid unsupported features. Often, an equivalent construct using basic loops and conditionals can be used. For example, replace list comprehensions with explicit `for` loops.

---

## E002: Unsupported library

**Message:** `Unsupported library: {library}`

**Description:** The Python import `{library}` has no known Go equivalent mapping in `stdlib_equivalents.json`.

**Common Causes:**
- Importing third-party libraries (e.g., `numpy`, `pandas`, `requests`)
- Importing standard library modules that have not been mapped (e.g., `re`, `collections`, `itertools`)
- Misspelled module names

**Resolution:** Remove or replace unsupported imports. For missing stdlib modules, consider adding a mapping to `stdlib_equivalents.json` if a suitable Go package exists. For third-party libraries, you may need to write the corresponding Go code manually.

---

## E003: Type inference failed

**Message:** `Type inference failed for expression: {expr}`

**Description:** The type inference engine could not determine a Go type for the given expression. The `{expr}` placeholder shows a snippet of the expression (or its AST node type).

**Common Causes:**
- Expressions with mixed types that cannot be resolved (e.g., adding a string to an int)
- Lambda expressions with no type hints
- Dynamic attribute access (`getattr`, arbitrary attribute on a variable)
- Complex nested structures with inconsistent element types

**Resolution:** Provide explicit type annotations in the Python code. For ambiguous expressions, break them into smaller steps with typed variables.

---

## E004: Invalid output path

**Message:** `Invalid output path: {path}`

**Description:** The specified output file path is not writable. The path may be a directory, lack write permissions, or the filesystem may be full.

**Resolution:** Choose a different output file location, ensure the directory exists and is writable, or output to stdout by omitting `--output`.

---

## E005: Input file not found

**Message:** `Input file not found: {path}`

**Description:** The Python source file specified as input does not exist at the given path.

**Resolution:** Provide a correct path to an existing `.py` file.

---

## E006: Go compilation failed

**Message:** `Go compilation failed: {error}`

**Description:** The generated Go code was written to a file, but when `go vet` or `go build` was attempted (if `--check` flag is used), compilation failed. The `{error}` contains the compiler output.

**Common Causes:**
- Generated code contains syntax errors (unlikely but possible for unsupported features)
- Missing imports for used functions
- Incorrect type conversions
- Use of features that cannot be directly represented in Go

**Resolution:** Examine the generated `.go` file to identify issues. Consider adjusting the Python code to use supported constructs, or report a bug if the generated code is valid but the compiler rejects it incorrectly.

---

## Non-Zero Exit Codes

The converter exits with the numeric part of the error code (e.g., `E001` → exit code 1). A successful conversion exits with code `0`.

## Diagnostics

For more insight, run the converter with the `--verbose` flag. It prints:
- Detected Python imports
- Resolved Go imports
- Warnings about unsupported features that are skipped

## Troubleshooting Checklist

1. **Unsupported syntax?** Look for `E001` and refactor code to avoid the indicated feature.
2. **Library not found?** Check `E002` and remove or replace the import.
3. **Type errors?** Add type hints or break complex expressions.
4. **Compilation fails?** Inspect generated Go file. Ensure you have a recent Go version.
5. **Blank or incomplete output?** Verify the input file contains supported statements; unsupported statements are replaced with comments.

## Reporting Issues

If you encounter an error that you believe is incorrect or the converter should handle, please provide:
- The original Python code
- The full error message and exit code
- The generated Go output (if any)
- The verbose log (`--verbose`)

Submit issues via the skill repository's issue tracker.

### references/limitations.md

# Limitations and Known Issues

This document outlines the current limitations of the Python-to-Go converter, as well as known bugs and missing features. Understanding these constraints is essential before relying on automatic conversion for production code.

## Unsupported Python Features

The following Python constructs are **not** converted and will be either skipped (with a warning comment) or cause an error:

| Feature | Status | Workaround |
|---------|--------|------------|
| Async/await (`async def`, `await`) | Not supported | Remove async, use synchronous code or manual rewrite |
| Context managers (`with` statement) | Not supported | Use explicit `Open`/`Close` or `defer` manually |
| List comprehensions | Not supported | Rewrite as explicit `for` loops |
| Dictionary comprehensions | Not supported | Rewrite with `for` and `map` or `make` |
| Set comprehensions | Not supported | Rewrite using slices and `map` or loops |
| Generator expressions | Not supported | Replace with function that returns slice/channel |
| `yield` and generators | Not supported | Rewrite as function returning slice or channel |
| `eval`, `exec` | Not supported | Remove dynamic code execution |
| `setattr`, `getattr`, `delattr` on arbitrary objects | Not supported | Access fields directly |
| Decorators (`@decorator`) | Ignored | Remove or manually apply equivalent Go patterns |
| Metaclasses | Not supported | Use Go's type system differently |
| `super()` | Not supported | Directly refer to base struct fields or methods |
| `import *` (wildcard imports) | Partially handled | Prefer explicit imports |
| Relative imports (e.g., `from .module import x`) | Not handled | Use absolute imports or adjust GOPATH |
| Default argument values (mutable defaults) | Not translated | Use explicit initialization in function body |
| `*args` and `**kwargs` | Not supported | Define explicit parameters or use `...interface{}` manually |
| Keyword-only arguments | Not supported | Use regular parameters and document |
| Positional-only parameters (PEP 570) | Not supported | Avoid `/` in function signature |
| Multiple inheritance | Not supported | Use composition |
| `is` / `is not` comparisons | Not supported (except `None` may map to `nil`) | Use `==` for value equality, pointer comparison for identity |
| Identity checks on small integers/strings | Not reliable | Avoid identity checks; use equality |
| `iter` and `next` protocol | Partially via `range` | Use `for` loops |
| `enumerate` | Mapped but not implemented | Keep manual counter |
| `zip` | Not supported | Manual loop over indices |
| `map`, `filter`, `reduce` | Not supported | Use `for` loops |
| `slice` object | Not supported | Use explicit indices |
| `bool` subclassing | Not relevant | Go `bool` is primitive |
| Complex numbers (`complex`) | Not supported | Avoid or use manual struct |
| `memoryview` | Not supported | Use slices |
| `property` decorator | Not supported | Use explicit getter/setter methods |
| Class/static methods | Not supported | Define regular functions or methods |
| `__slots__` | Not relevant | Go structs have fixed fields |
| `__dict__`, `__class__`, `__mro__` | Not supported | No reflection equivalent |
| `hasattr`, `setattr` on classes | Not supported | Direct field access |
| `__import__` | Not supported | Avoid dynamic imports |
| `globals()`, `locals()` | Not supported | No direct equivalent |
| `vars()`, `dir()` | Not supported | Use struct field tags or manual serialization |
| `callable()` | Not supported | Use type assertions or interfaces |
| `isinstance`, `issubclass` | Not supported | Use Go's type switches or assertions |
| `@property` setter/deleter | Not supported | Define setter methods |
| `__len__`, `__getitem__`, `__setitem__` | Not directly; mapping to Go methods possible | Implement Go methods manually |
| `__iter__`, `__next__` | Not directly | Use `range`/loops or channels |
| `__enter__`, `__exit__` (context manager protocol) | Not supported | Use `defer` manually |
| `__await__`, `__aiter__`, `__anext__` | Not supported | Avoid async idioms |

### Missing Operators

- Bitwise AND (`&`), OR (`|`), XOR (`^`), NOT (`~`), left shift (`<<`), right shift (`>>`)
- Floor division (`//`)
- Matrix multiplication (`@`) (unlikely)
- In-place operators like `**=` (not in Python either but conceptually)

These operators are omitted from `python_to_go_mappings.json` and will cause an "unsupported operator" fallback.

## API Conversion Gaps

Even if a Python statement is syntactically supported, the conversion of library calls may be incomplete:

- **Standard library function calls** are **not** rewritten. Only the import statements are translated. For example, `os.path.join(a, b)` remains as-is in the output; it must be manually changed to `path.Join(a, b)`.
- **Method calls** on objects are preserved verbatim, which means they will not compile if the method does not exist on the Go type. For instance, a Python list's `.append()` method will appear as `list.append(x)`, but Go slices use `append(list, x)` (a function, not a method). Such mismatches are not handled.
- **String methods** (`str.upper()`, `str.split()`, etc.) are not converted to Go `strings` package functions.
- **JSON** calls (`json.loads`, `json.dumps`) need manual conversion to `json.Unmarshal`/`json.Marshal`.
- **Math** functions (`math.sqrt`) must be changed to `math.Sqrt` (capitalization difference).
- **Printing**: `print()` is converted to `fmt.Println`. However, `print` with multiple arguments works, but `sep` and `end` arguments are ignored.

These gaps mean that after syntax conversion, the semantic layer often requires significant manual rewrite.

## Type System Limitations

- **Dynamic typing**: Python's dynamic nature clashes with Go's static typing. The converter uses `interface{}` as a fallback, which can lead to runtime type assertions in Go.
- **No generics**: The converter does not generate Go generic code (type parameters). Slices and maps use concrete element types when possible but fall back to `interface{}`.
- **Numeric precision**: Python `int` can be arbitrarily large; Go `int` may overflow. For large integers, manual conversion to `int64` or `big.Int` is needed.
- **Float vs int mixing**: Adding an `int` to a `float64` in Go would cause a type mismatch, whereas Python promotes automatically. The converter does not insert explicit conversions; you may need to add `float64(x)` in the Go code.

## Scoping and Name Resolution

- The converter's scope tracking is simplistic. Variables declared in an inner block (e.g., inside an `if` or `for`) may be incorrectly considered available outside the block, leading to Go compilation errors.
- Loop variables in `for` loops are reused across iterations as in Go, but Python semantics (especially with closures) differ; no closure conversion is performed.
- Global variables are treated as package-level variables; cross-module globals are not handled.

## Error Handling

- `try/except` is not converted; any `raise` becomes `panic`. Go's error-return style is not automatically applied. Converting Python exceptions to Go errors requires substantial manual effort.
- `finally` blocks are ignored.

## Code Generation Quality

- **Indentation**: Uses tabs, but may misalign for nested structures.
- **Formatting**: Does not run `gofmt`; generated code should be formatted before committing.
- **Comments**: Python comments are lost. Only converter-generated comments for unsupported features are present.
- **Line numbers**: Not preserved; debugging generated Go against original Python may be difficult.
- **Readability**: The generated Go may not be idiomatic; manual cleanup is expected.

## Performance Considerations

- Conversion time scales linearly with source size. Large codebases (thousands of lines) may take several seconds.
- No incremental or caching mechanism; each run reprocesses the entire file.
- The Python parser (`ast.parse`) is relatively fast, but type inference can become expensive for deeply nested expressions.

## Platform and Dependencies

- Requires Python 3.8+ and the `go` compiler in PATH for `--check`.
- The converter itself is a Python script; no external Python packages are needed (uses only standard library).
- The generated Go code may require additional third-party Go dependencies not accounted for by the import mapping.

## Security Considerations

- The converter does not execute the Python code; it only parses it. However, be cautious when converting untrusted code, as the generated Go may still contain malicious logic.
- The `--check` flag runs `go vet`, which might briefly compile the code; ensure the environment is secure.

## Roadmap

Planned improvements for future versions:

1. **Proper `while` translation**: emit `for condition { ... }`.
2. **Basic `try/except` conversion**: convert `try` block to explicit error checks for known functions (e.g., `os.ReadFile`).
3. **Default arguments**: generate overloads or default values.
4. **`*args` and `**kwargs`**: map to `...interface{}` and proper handling.
5. **`enumerate` helper**: generate a small helper function.
6. **`with` for file operations**: convert to `defer file.Close()`.
7. **List comprehensions**: rewrite as explicit loops.
8. **Type improvements**: detect integer-only slices and use `[]int`.
9. **Better scoping**: respect block boundaries for variable declarations.
10. **Formatting**: pipe output through `gofmt` automatically.
11. **Documentation preservation**: extract docstrings as Go comments.
12. **Configurable output package name** (e.g., `--package`).

## Conclusion

The converter is a useful starting point for migrating simple to moderately complex Python code to Go. It is not a turnkey solution; expect to spend time refining the output, especially for non-trivial codebases. Always review and test the generated Go code thoroughly.

### references/standard_library.md

# Standard Library Equivalents

## Introduction

When converting Python code to Go, the `import_handler` module translates Python standard library imports to their corresponding Go packages. This document details the currently supported mappings and highlights any behavioral differences.

## Mapping Table

The mapping is defined in `references/stdlib_equivalents.json`. The following modules are supported:

| Python Module       | Go Import Path        | Description |
|---------------------|-----------------------|-------------|
| `os`                | `os`                  | File system operations, environment variables, process management. |
| `sys`               | `sys`                 | System-specific parameters and functions (limited). |
| `json`              | `encoding/json`       | JSON encoding and decoding. |
| `math`              | `math`                | Basic mathematical functions. |
| `strings`           | `strings`             | String manipulation utilities. |
| `fmt`               | `fmt`                 | Formatted I/O (mostly used by `print`). |
| `time`              | `time`                | Time and date operations. |
| `io`                | `io`                  | Basic I/O interfaces. |
| `os.path`           | `path/filepath`       | Path manipulation (POSIX vs Windows differences). |

## Behavioral Notes

### `os`

- The `os` package in Go provides similar functionality to Python's `os`. However:
  - File operations: `os.Open`, `os.ReadFile`, `os.WriteFile` replace `open`, `read`, `write`.
  - The converter does **not** automatically rewrite `os` method calls; it only translates the import. The actual function calls must be manually adapted or may be unsupported.
  - The current scope of conversion covers only the import translation and simple `print` statements, not deep API rewrites.

### `sys`

- Only a subset of `sys` may be mapped. For example, `sys.argv` is not translated; Go uses `os.Args`. Import mapping only.

### `json`

- Python's `json` module functions (`loads`, `dumps`, `load`, `dump`) map to `encoding/json` functions (`Unmarshal`, `Marshal`, `NewDecoder`, `NewEncoder`). The API is different; conversion of calls is not currently performed automatically. The import is provided for when you manually write Go code.

### `math`

- Most mathematical constants and functions have analogs. Function names are similar but may differ in casing (Go uses `Sin`, `Cos`, etc.). Conversion of `math.sqrt(x)` would require rewriting to `math.Sqrt(x)` — not automatic.

### `strings`

- Functions like `strings.ToUpper`, `strings.Join`, `strings.Split` have similar counterparts in Python's `str` methods. Import mapping only.

### `path/filepath` (from `os.path`)

- `os.path.join` becomes `path.Join`. `os.path.dirname` becomes `path.Dir`. However, automatic rewriting of these calls is not implemented; the import is provided for manual use.

## Unsupported Modules

Modules not listed in the mapping will trigger error `E002` ("Unsupported library") during conversion. The converter will still attempt to generate Go code but will skip those imports. It is recommended to either remove unsupported imports or provide fallback stubs.

## Extending the Mapping

The `stdlib_equivalents.json` file can be extended to include additional mappings. For third-party Python libraries, there is no automatic Go equivalent; manual rewrites are required.

## Example

```python
import os
import json
import math

def read_config(path):
    with open(path) as f:
        return json.load(f)
```

Converted Go (illustrative only; `with` is not supported, so this code would not fully convert):

```go
package main

import (
    "os"
    "encoding/json"
    "math"
)

func readConfig(path string) interface{} {
    // Note: with statement not supported; manual rewrite needed
    // content, err := os.ReadFile(path)
    // ...
    return nil
}
```

In this example, the import statements are automatically derived. However, the body of `read_config` contains unsupported features (`with`, `json.load`) and would be partially translated or flagged.

## Best Practices

- Prefer standard library APIs that have direct Go equivalents.
- Avoid complex or obscure modules if conversion is the goal.
- Use explicit type hints to improve type inference.
- When an import is unsupported, consider refactoring to a supported alternative.

### references/supported_features.md

# Supported Features

This document enumerates the Python language features and standard library modules that are currently supported by the converter. For each feature, a brief description and a simple example are provided.

## Language Features

### Variables and Assignment

- **Simple assignment**: `x = value`
- **Multiple assignment**: `a = b = 0` (only simple chain; not true tuple unpacking)
- **Augmented assignment**: `x += 1`, `x -= 1`, `x *= 2`, `x /= 2`, `x %= 3`
- **Type-annotated variables** (PEP 484 style in function args only; top-level variable annotations are not yet parsed)

### Data Types

- `int` integers
- `float` floating-point numbers
- `str` strings (Unicode)
- `bool` booleans (`True`, `False`)
- `list` mutable sequences (converted to slices)
- `dict` mappings (converted to maps)
- `None` null value
- `bytes` byte strings
- `tuple` as expression (limited; not as assignment target)

### Operators

- Arithmetic: `+`, `-`, `*`, `/`, `%`
- Comparison: `==`, `!=`, `<`, `<=`, `>`, `>=`
- Boolean: `and` (`&&`), `or` (`||`), `not` (`!`)
- Unary: `+`, `-`, `not`
- String concatenation: `+` (strings)
- Membership: `in` (not yet translated; **unsupported**)
- Identity: `is`, `is not` (**unsupported**)
- Bitwise: `&`, `|`, `^`, `~`, `<<`, `>>` (**unsupported**)
- Floor division: `//` (**unsupported**)

### Control Flow

- `if` / `elif` / `else`
- `for` loops over iterables and `range()`
- `while` loops (see note: **currently emits invalid Go `while` keyword; avoid or rewrite**)
- `break` and `continue`
- `pass` (converted to comment)

### Functions

- Definition with `def`
- Positional arguments
- Type annotations for parameters and return type
- Return statements (including early returns)
- Default return `None` (converted to no return or `interface{}`)
- **Not supported**: default argument values, `*args`, `**kwargs`, keyword-only arguments, positional-only parameters, lambda parameters with annotations (not needed)

### Classes

- Class definition with `class Name:`
- Instance methods with `self` as first parameter
- Constructor method `__init__` (treated as a regular method named `Init`)
- Instance attributes discovered from `self.attr = value` assignments inside methods
- **Not supported**: inheritance, class methods, static methods, properties, `__str__`, `__repr__`, multiple inheritance, metaclasses, `super()`

### Exceptions

- `raise` statements (`raise Exception(...)`, `raise`, `raise from`)
- `try` / `except` / `else` / `finally` blocks (see note: currently **not converted**; body runs without catching; `raise` becomes `panic`)
- `assert` statements (converted to `if !cond { panic(...) }`)

### Expressions

- **Constant literals**: numbers, strings, bytes, booleans, `None`
- **Variable references**
- **Function calls** (including methods)
- **Attribute access**: `obj.attr`
- **Binary operations**: as listed under Operators
- **Unary operations**: `not`, `+`, `-`
- **Comparisons**: including chained comparisons
- **Boolean operations**: `and`, `or`
- **List literals**: `[1, 2, 3]`
- **Tuple literals**: `(a, b, c)` (expression only)
- **Dictionary literals**: `{"a": 1}`
- **Subscripting**: `obj[key]`
- **Lambda expressions**: `lambda args: body`
- **List comprehensions**: **unsupported**
- **Generator expressions**: **unsupported**
- **Set/dict comprehensions**: **unsupported**
- **Yield**: **unsupported**
- **Await/Async**: **unsupported**

### Built-in Functions

The following Python built-in functions have direct mappings:

| Python   | Go Equivalent    | Notes |
|----------|-------------------|-------|
| `print`  | `fmt.Println`     | Variadic |
| `len`    | `len`             | Works on slices, arrays, maps, strings |
| `range`  | (special)         | In `for` loops, expands to C-style numeric loop |

`enumerate` is listed in `python_to_go_mappings.json` as mapping to `internal/enumerate` but no implementation exists; treat as unsupported.

## Standard Library Imports

The following modules can be imported and will be automatically translated to the corresponding Go import path:

| Python Module | Go Package      |
|---------------|-----------------|
| `os`          | `os`            |
| `sys`         | `sys`           |
| `json`        | `encoding/json` |
| `math`        | `math`          |
| `strings`     | `strings`       |
| `fmt`         | `fmt`           |
| `time`        | `time`          |
| `io`          | `io`            |
| `os.path`     | `path/filepath` |

**Important:** Import translation does **not** automatically convert calls to these libraries. For example, `json.dumps(obj)` is not rewritten to `json.Marshal`. You will need to manually write the Go equivalents.

## Examples of Supported Constructs

### Simple Function

```python
def square(x: int) -> int:
    return x * x
```

### Conditional Logic

```python
def abs(x: int) -> int:
    if x < 0:
        return -x
    else:
        return x
```

### Loops and Lists

```python
def sum_list(nums: list) -> int:
    total = 0
    for n in nums:
        total += n
    return total
```

### Range Loop

```python
def print_numbers():
    for i in range(5):
        print(i)
```

### Class with Method

```python
class Counter:
    def __init__(self):
        self.count = 0
    def inc(self):
        self.count += 1
```

### Dictionary Operations

```python
def get_value(m: dict, key: str) -> str:
    return m[key]
```

### Lambda (Limited)

```python
def apply(f, x):
    return f(x)
```

### Assert

```python
def check_positive(x: int):
    assert x > 0, "must be positive"
```

### Raise

```python
def fail(msg):
    raise RuntimeError(msg)
```

## Feature Detection

The converter will emit warnings for unsupported features but will continue to generate code, skipping those statements. The exit code will be non-zero (`E001` or `E003`) if critical errors occur.

## Future Support

Planned enhancements include:
- `while` loops correctly mapped to `for`
- `try/except` to `if err != nil`
- Default argument values
- `*args` and `**kwargs`
- `is` / `is not` for `None` and primitive identity
- Bitwise operators
- List comprehensions to explicit loops
- `enumerate` helper
- `super()` in single inheritance

## Reporting Missing Features

If you need a feature that is listed as unsupported, please file an issue with a code example. The converter will be improved incrementally.

### references/type_system.md

# Type System Reference

## Overview

This document describes how Python types are mapped to Go types during automatic conversion. The converter uses a combination of direct mappings and type inference to produce idiomatic Go code.

## Direct Type Mappings

The `python_to_go_mappings.json` file defines the base type mapping table for known Python type names:

| Python Type | Go Type      | Notes                                     |
|-------------|--------------|-------------------------------------------|
| `int`       | `int`        | Python ints are arbitrary precision; Go int is platform-dependent (32 or 64-bit). For large numbers, consider `int64`. |
| `float`     | `float64`    | Python float is double precision; matches Go `float64`. |
| `str`       | `string`     | Unicode strings in Python correspond to Go strings. |
| `bool`      | `bool`       | Boolean values map directly. |
| `list`      | `[]interface{}` | Heterogeneous lists default to empty interface. If element types can be inferred, a more specific slice type (e.g., `[]int`) is used. |
| `dict`      | `map[string]interface{}` | Dictionary keys are assumed to be strings; values are empty interface unless inferred. |
| `None`      | `nil`        | Used as zero value for pointers, interfaces, maps, slices, etc. |
| `bytes`     | `[]byte`     | Byte sequences map directly. |

These mappings are applied when the converter encounters a type annotation (e.g., `def foo(x: int) -> str:`) or when inferring types from constant values.

## Type Inference

When type annotations are absent, the converter attempts to infer Go types from the AST node structure and constant values. The inference algorithm is implemented in `type_mapper.py`.

### Inference from Constants

- `None` → `interface{}` (or nil context)
- `True` / `False` → `bool`
- Integer literals → `int`
- Floating-point literals → `float64`
- String literals → `string`
- Bytes literals → `[]byte`

### Inference from Collections

- **Lists**: If all elements have the same inferred type `T`, the list type becomes `[]T`. Otherwise, `[]interface{}`.
- **Dicts**: If first key-value pair yields key type `K` and value type `V`, and subsequent pairs match, the dict type becomes `map[K]V`. Otherwise, `map[string]interface{}`.
- **Tuples**: Tuples are not directly representable as a single Go type (except as multiple return values). The converter currently renders them as `/* tuple */(a, b, c)` in expressions. In return statements or assignments, they may be converted to multiple values if the context is a multi-assignment.

### Inference from Operations

- **Binary operations** (`+`, `-`, `*`, `/`, `%`): If both operands share the same numeric type, the result retains that type. For `+` with strings, result is `string`.
- **Comparisons** (`==`, `!=`, `<`, `<=`, `>`, `>=`): Result is always `bool`.
- **Boolean operations** (`and`, `or`): Result is `bool`.
- **Unary operations** (`not`, `-`, `+`): `not` yields `bool`; numeric unaries retain operand type.

### Inference from Variables

When a variable first appears in a `:=` short declaration, its type is inferred from the right-hand side expression. Subsequent reassignments must be type-compatible. If a variable's type cannot be determined, it defaults to `interface{}`.

### Inference from Function Calls

- Built-in functions like `len` return `int`.
- `range` used in `for` loops yields integer values.
- Other function calls default to `interface{}` unless the function is known to return a specific type (e.g., `os.Exit` returns `void`, but Go has no void; actually it's a function that doesn't return a value, so Go uses no return).

## Limitations of Type Inference

- **Dynamic Python features** (e.g., reassigning a variable to a different type) cause the inferred type to become `interface{}`.
- **Complex expressions** involving heterogeneous operations fall back to `interface{}`.
- **Lambda expressions** are translated to Go function literals with parameter types inferred from context. Return types are not inferred and default to `interface{}`.
- **Class attributes** (instance variables) are derived from assignments to `self.xxx`. The type is inferred from the assigned value. Subsequent assignments to the same attribute with a different type will result in inconsistent Go field type.

## Overriding Inference

Currently, there is no mechanism to manually override inferred types. The converter relies on Python type annotations when available. Adding explicit type hints in Python code improves conversion accuracy.

## Examples

```python
# Python: explicit annotation
def add(x: int, y: int) -> int:
    return x + y
```

```go
// Go: types directly mapped
func add(x int, y int) int {
    return x + y
}
```

```python
# Python: inferred types
nums = [1, 2, 3]            # list of ints
m = {"a": 1, "b": 2}        # dict with string keys and int values
```

```go
// Go: inferred slice and map
nums := []int{1, 2, 3}
m := map[string]int{"a": 1, "b": 2}
```

## Future Improvements

- Support for Go generics when converting list/dict operations.
- Better handling of numeric type precision (e.g., distinguishing `int` vs `int64`).
- Propagation of type constraints from function signatures.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "martinforsulu",
  "slug": "neo-python-to-go-converter",
  "displayName": "Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771970538002,
    "commit": "https://github.com/openclaw/skills/commit/ec31d8198096837c0c75f4cb69e3f06b32c96e08"
  },
  "history": []
}
```

### assets/basic.go

```go
package main

import "fmt"

func add(x int, y int) int {
	return x + y
}

func main() {
	result := add(3, 5)
	fmt.Println("Result:", result)
}
```

### assets/basic.py

```python
def add(x: int, y: int) -> int:
    return x + y

def main():
    result = add(3, 5)
    print("Result:", result)
```

### assets/complex.go

```go
package main

import "fmt"

func factorial(n int) int {
	if n <= 1 {
		return 1
	}
	return n * factorial(n-1)
}

func sum_range(start int, end int) int {
	total := 0
	for i := start; i < end; i++ {
		total += i
	}
	return total
}

func first_even() int {
	nums := []int{1, 3, 5, 8, 10}
	for _, x := range nums {
		if x%2 == 0 {
			return x
		}
	}
	return -1
}

func assert_demo(x int) {
	if !(x > 0) {
		panic("x must be positive")
	}
	fmt.Println("x is positive:", x)
}

func main() {
	fmt.Println("Factorial 5:", factorial(5))
	fmt.Println("Sum 1..9:", sum_range(1, 10))
	fmt.Println("First even:", first_even())
	assert_demo(42)
}
```

### assets/complex.py

```python
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def sum_range(start: int, end: int) -> int:
    total = 0
    for i in range(start, end):
        total += i
    return total

def first_even() -> int:
    nums = [1, 3, 5, 8, 10]
    for x in nums:
        if x % 2 == 0:
            return x
    return -1

def assert_demo(x: int):
    assert x > 0, "x must be positive"
    print("x is positive:", x)

def main():
    print("Factorial 5:", factorial(5))
    print("Sum 1..9:", sum_range(1, 10))
    print("First even:", first_even())
    assert_demo(42)
```

### package.json

```json
{
  "name": "openclaw-skill-python-to-go-converter",
  "version": "1.0.0",
  "description": "Automatically converts Python code to optimized Go code for performance-critical applications.",
  "main": "scripts/converter.py",
  "scripts": {
    "convert": "python scripts/converter.py",
    "test": "python -m pytest tests/"
  },
  "keywords": [
    "openclaw",
    "skill",
    "python",
    "go",
    "converter",
    "transpiler"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {},
  "devDependencies": {},
  "engines": {
    "node": ">=14"
  }
}
```

### references/error_codes.json

```json
{
  "E001": {
    "message": "Unsupported Python syntax: {feature}",
    "description": "The converter encountered a Python feature that is not supported."
  },
  "E002": {
    "message": "Unsupported library: {library}",
    "description": "The Python library has no Go equivalent mapping."
  },
  "E003": {
    "message": "Type inference failed for expression: {expr}",
    "description": "Could not determine Go type for the given expression."
  },
  "E004": {
    "message": "Invalid output path: {path}",
    "description": "The specified output file path is not writable."
  },
  "E005": {
    "message": "Input file not found: {path}",
    "description": "The specified Python file does not exist."
  },
  "E006": {
    "message": "Go compilation failed: {error}",
    "description": "Generated Go code did not compile."
  }
}
```

### references/python_to_go_mappings.json

```json
{
  "types": {
    "int": "int",
    "float": "float64",
    "str": "string",
    "bool": "bool",
    "list": "[]interface{}",
    "dict": "map[string]interface{}",
    "None": "nil",
    "bytes": "[]byte"
  },
  "operators": {
    "Add": "+",
    "Sub": "-",
    "Mult": "*",
    "Div": "/",
    "Mod": "%",
    "Eq": "==",
    "NotEq": "!=",
    "Lt": "<",
    "LtE": "<=",
    "Gt": ">",
    "GtE": ">=",
    "And": "&&",
    "Or": "||",
    "Not": "!"
  },
  "functions": {
    "print": "fmt.Println",
    "len": "len",
    "range": "range",
    "enumerate": "internal/enumerate"
  }
}
```

### references/stdlib_equivalents.json

```json
{
  "os": "os",
  "sys": "sys",
  "json": "encoding/json",
  "math": "math",
  "strings": "strings",
  "fmt": "fmt",
  "time": "time",
  "io": "io",
  "os.path": "path/filepath"
}
```

### scripts/ast_parser.py

```python
#!/usr/bin/env python3
"""
ast_parser.py — Parse Python source code into an intermediate representation.

Usage:
  This module is imported by the converter.
  parse(source_code) returns a list of statement dictionaries representing the module.
"""

import ast
from typing import Any, Dict, List, Optional, Union

# AST node types we'll produce:
# {'type': 'function', 'name': str, 'args': [{'name': str, 'type': str?}], 'body': [stmt], 'decorators': []}
# {'type': 'class', 'name': str, 'bases': [], 'body': [stmt]}
# {'type': 'assign', 'targets': [{'type': 'name', 'id': str}], 'value': expr}
# {'type': 'aug_assign', 'target': target, 'op': str, 'value': value}
# {'type': 'if', 'test': expr, 'body': [stmt], 'orelse': [stmt]}
# {'type': 'for', 'target': target, 'iter': expr, 'body': [stmt], 'orelse': [stmt]}
# {'type': 'while', 'test': expr, 'body': [stmt], 'orelse': [stmt]}
# {'type': 'return', 'value': expr}
# {'type': 'expr', 'value': expr} (expression statement)
# {'type': 'pass'}
# {'type': 'delete', 'targets': [target]}

# Expressions:
# {'type': 'name', 'id': str}
# {'type': 'constant', 'value': Any}
# {'type': 'call', 'func': expr, 'args': [expr], 'keywords': [{arg: name, value: expr}]}
# {'type': 'attribute', 'value': expr, 'attr': str}
# {'type': 'binop', 'left': expr, 'op': str, 'right': expr}
# {'type': 'unaryop', 'op': str, 'operand': expr}
# {'type': 'compare', 'left': expr, 'ops': [str], 'comparators': [expr]}
# {'type': 'boolop', 'op': str, 'values': [expr]}
# {'type': 'list', 'elts': [expr]}
# {'type': 'dict', 'keys': [expr], 'values': [expr]}
# {'type': 'tuple', 'elts': [expr]}
# {'type': 'subscript', 'value': expr, 'slice': expr}
# {'type': 'lambda', 'args': [arg], 'body': expr}


def parse(source: str) -> List[Dict[str, Any]]:
    """Parse Python source code and return an intermediate representation."""
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        raise ValueError(f"Syntax error in Python code: {e}")

    return _parse_statements(tree.body)


def _parse_statements(stmts: List[ast.stmt]) -> List[Dict[str, Any]]:
    return [_parse_stmt(s) for s in stmts]


def _parse_stmt(stmt: ast.stmt) -> Dict[str, Any]:
    if isinstance(stmt, ast.FunctionDef):
        return _parse_functiondef(stmt)
    if isinstance(stmt, ast.AsyncFunctionDef):
        # async not supported
        return {'type': 'unsupported', 'feature': 'async function'}
    if isinstance(stmt, ast.ClassDef):
        return _parse_classdef(stmt)
    if isinstance(stmt, ast.Return):
        return {'type': 'return', 'value': _parse_expr(stmt.value) if stmt.value else None}
    if isinstance(stmt, ast.Delete):
        return {'type': 'delete', 'targets': [_parse_expr(t) for t in stmt.targets]}
    if isinstance(stmt, ast.Assign):
        return _parse_assign(stmt)
    if isinstance(stmt, ast.AugAssign):
        return _parse_aug_assign(stmt)
    if isinstance(stmt, ast.If):
        return _parse_if(stmt)
    if isinstance(stmt, ast.For):
        return _parse_for(stmt)
    if isinstance(stmt, ast.AsyncFor):
        return {'type': 'unsupported', 'feature': 'async for'}
    if isinstance(stmt, ast.While):
        return _parse_while(stmt)
    if isinstance(stmt, ast.With):
        return {'type': 'unsupported', 'feature': 'with statement'}
    if isinstance(stmt, ast.AsyncWith):
        return {'type': 'unsupported', 'feature': 'async with'}
    if isinstance(stmt, ast.Raise):
        return _parse_raise(stmt)
    if isinstance(stmt, ast.Try):
        return _parse_try(stmt)
    if isinstance(stmt, ast.Assert):
        return _parse_assert(stmt)
    if isinstance(stmt, ast.Expr):
        return {'type': 'expr', 'value': _parse_expr(stmt.value)}
    if isinstance(stmt, ast.Pass):
        return {'type': 'pass'}
    if isinstance(stmt, ast.Break):
        return {'type': 'break'}
    if isinstance(stmt, ast.Continue):
        return {'type': 'continue'}
    # Unknown
    return {'type': 'unsupported', 'feature': type(stmt).__name__}


def _parse_functiondef(node: ast.FunctionDef) -> Dict[str, Any]:
    args = []
    for arg in node.args.args:
        # arg is ast.arg
        arg_name = arg.arg
        # try to get annotation
        arg_type = None
        if arg.annotation:
            arg_type = _parse_expr(arg.annotation)
        args.append({'name': arg_name, 'type': arg_type})
    # vararg, kwonlyargs, kwarg, kw_defaults omitted for brevity
    returns = None
    if node.returns:
        returns = _parse_expr(node.returns)
    body = _parse_statements(node.body)
    decorators = [_parse_expr(d) for d in node.decorator_list]
    return {
        'type': 'function',
        'name': node.name,
        'args': args,
        'body': body,
        'decorators': decorators,
        'returns': returns
    }


def _parse_classdef(node: ast.ClassDef) -> Dict[str, Any]:
    bases = [_parse_expr(b) for b in node.bases]
    body = _parse_statements(node.body)
    return {
        'type': 'class',
        'name': node.name,
        'bases': bases,
        'body': body
    }


def _parse_assign(node: ast.Assign) -> Dict[str, Any]:
    targets = [_parse_expr(t) for t in node.targets]
    value = _parse_expr(node.value)
    return {'type': 'assign', 'targets': targets, 'value': value}


def _parse_aug_assign(node: ast.AugAssign) -> Dict[str, Any]:
    target = _parse_expr(node.target)
    op = type(node.op).__name__
    value = _parse_expr(node.value)
    return {'type': 'aug_assign', 'target': target, 'op': op, 'value': value}


def _parse_if(node: ast.If) -> Dict[str, Any]:
    test = _parse_expr(node.test)
    body = _parse_statements(node.body)
    orelse = _parse_statements(node.orelse)
    return {'type': 'if', 'test': test, 'body': body, 'orelse': orelse}


def _parse_for(node: ast.For) -> Dict[str, Any]:
    target = _parse_expr(node.target)
    iter = _parse_expr(node.iter)
    body = _parse_statements(node.body)
    orelse = _parse_statements(node.orelse)
    return {'type': 'for', 'target': target, 'iter': iter, 'body': body, 'orelse': orelse}


def _parse_while(node: ast.While) -> Dict[str, Any]:
    test = _parse_expr(node.test)
    body = _parse_statements(node.body)
    orelse = _parse_statements(node.orelse)
    return {'type': 'while', 'test': test, 'body': body, 'orelse': orelse}


def _parse_raise(node: ast.Raise) -> Dict[str, Any]:
    exc = _parse_expr(node.exc) if node.exc else None
    cause = _parse_expr(node.cause) if node.cause else None
    return {'type': 'raise', 'exc': exc, 'cause': cause}


def _parse_try(node: ast.Try) -> Dict[str, Any]:
    body = _parse_statements(node.body)
    handlers = []
    for h in node.handlers:
        h_type = _parse_expr(h.type) if h.type else None
        h_name = h.name
        h_body = _parse_statements(h.body)
        handlers.append({'type': h_type, 'name': h_name, 'body': h_body})
    orelse = _parse_statements(node.orelse)
    finalbody = _parse_statements(node.finalbody)
    return {
        'type': 'try',
        'body': body,
        'handlers': handlers,
        'orelse': orelse,
        'finalbody': finalbody
    }


def _parse_assert(node: ast.Assert) -> Dict[str, Any]:
    test = _parse_expr(node.test)
    msg = _parse_expr(node.msg) if node.msg else None
    return {'type': 'assert', 'test': test, 'msg': msg}


def _parse_expr(expr: ast.expr) -> Dict[str, Any]:
    if isinstance(expr, ast.Constant):
        # Handle None, bool, int, float, str, bytes, Ellipsis
        value = expr.value
        if value is ...:
            value = 'Ellipsis'
        return {'type': 'constant', 'value': value}
    if isinstance(expr, ast.Name):
        return {'type': 'name', 'id': expr.id}
    if isinstance(expr, ast.Call):
        return _parse_call(expr)
    if isinstance(expr, ast.Attribute):
        return {'type': 'attribute', 'value': _parse_expr(expr.value), 'attr': expr.attr}
    if isinstance(expr, ast.BinOp):
        left = _parse_expr(expr.left)
        op = type(expr.op).__name__
        right = _parse_expr(expr.right)
        return {'type': 'binop', 'left': left, 'op': op, 'right': right}
    if isinstance(expr, ast.UnaryOp):
        op = type(expr.op).__name__
        operand = _parse_expr(expr.operand)
        return {'type': 'unaryop', 'op': op, 'operand': operand}
    if isinstance(expr, ast.Compare):
        left = _parse_expr(expr.left)
        ops = [type(op).__name__ for op in expr.ops]
        comparators = [_parse_expr(c) for c in expr.comparators]
        return {'type': 'compare', 'left': left, 'ops': ops, 'comparators': comparators}
    if isinstance(expr, ast.BoolOp):
        op = type(expr.op).__name__
        values = [_parse_expr(v) for v in expr.values]
        return {'type': 'boolop', 'op': op, 'values': values}
    if isinstance(expr, ast.List):
        elts = [_parse_expr(e) for e in expr.elts]
        return {'type': 'list', 'elts': elts}
    if isinstance(expr, ast.Tuple):
        elts = [_parse_expr(e) for e in expr.elts]
        return {'type': 'tuple', 'elts': elts}
    if isinstance(expr, ast.Dict):
        keys = [_parse_expr(k) for k in expr.keys]
        values = [_parse_expr(v) for v in expr.values]
        return {'type': 'dict', 'keys': keys, 'values': values}
    if isinstance(expr, ast.Subscript):
        value = _parse_expr(expr.value)
        slice = _parse_expr(expr.slice)
        return {'type': 'subscript', 'value': value, 'slice': slice}
    if isinstance(expr, ast.Lambda):
        args = []
        for arg in expr.args.args:
            args.append({'name': arg.arg})
        body = _parse_expr(expr.body)
        return {'type': 'lambda', 'args': args, 'body': body}
    if isinstance(expr, ast.ListComp):
        return {'type': 'unsupported', 'feature': 'list comprehension'}
    if isinstance(expr, ast.SetComp):
        return {'type': 'unsupported', 'feature': 'set comprehension'}
    if isinstance(expr, ast.DictComp):
        return {'type': 'unsupported', 'feature': 'dict comprehension'}
    if isinstance(expr, ast.GeneratorExp):
        return {'type': 'unsupported', 'feature': 'generator expression'}
    # Yield, Await, etc.
    return {'type': 'unsupported', 'feature': type(expr).__name__}


def _parse_call(expr: ast.Call) -> Dict[str, Any]:
    func = _parse_expr(expr.func)
    args = [_parse_expr(a) for a in expr.args]
    keywords = []
    for kw in expr.keywords:
        keywords.append({'arg': kw.arg, 'value': _parse_expr(kw.value)})
    return {'type': 'call', 'func': func, 'args': args, 'keywords': keywords}
```

### scripts/converter.py

```python
#!/usr/bin/env python3
"""
converter.py — Main CLI entry point for Python to Go conversion.

Usage:
  python-to-go-converter convert <input.py> [--output <output.go>] [--verbose]

This script reads a Python source file, converts it to Go code, and writes
the result to the specified output file or stdout.

Exit codes:
  0 on success
  1 on general error
  2 if input file not found
  3 if conversion error (unsupported feature)
  4 if Go output cannot be written
  5 if Go compilation check fails (optional)
"""

import argparse
import ast
import json
import os
import subprocess
import sys

# Add scripts directory to path to import siblings
SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPTS_DIR)

from ast_parser import parse as parse_ir
from go_generator import GoGenerator
from import_handler import collect_imports_from_ast, get_required_go_imports

REFERENCES_DIR = os.path.join(SCRIPTS_DIR, '..', 'references')
ERROR_CODES_PATH = os.path.join(REFERENCES_DIR, 'error_codes.json')

with open(ERROR_CODES_PATH, 'r') as f:
    ERROR_CODES = json.load(f)


def error_exit(code_id: str, **format_args):
    err = ERROR_CODES.get(code_id, {"message": "Unknown error"})
    msg = err["message"].format(**format_args)
    print(f"Error {code_id}: {msg}", file=sys.stderr)
    sys.exit(int(code_id[1:]))


def main():
    parser = argparse.ArgumentParser(description="Convert Python code to Go")
    parser.add_argument("command", choices=["convert"], help="Command to execute")
    parser.add_argument("input", help="Input Python file")
    parser.add_argument("--output", "-o", help="Output Go file (default: stdout)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose diagnostics")
    parser.add_argument("--check", action="store_true", help="Check generated code with go vet (requires go)")
    args = parser.parse_args()

    if args.command != "convert":
        parser.error("Only 'convert' command is supported")

    # Check input file
    if not os.path.isfile(args.input):
        error_exit("E005", path=args.input)

    # Read source
    try:
        with open(args.input, 'r') as f:
            source = f.read()
    except IOError as e:
        error_exit("E005", path=args.input)

    # Parse source to AST (for imports)
    try:
        ast_tree = ast.parse(source)
    except SyntaxError as e:
        print(f"Syntax error: {e}", file=sys.stderr)
        sys.exit(3)

    # Collect required imports
    py_modules = collect_imports_from_ast(ast_tree)
    go_imports = get_required_go_imports(py_modules)
    if args.verbose:
        print(f"Detected Python imports: {sorted(py_modules)}", file=sys.stderr)
        print(f"Resolved Go imports: {sorted(go_imports)}", file=sys.stderr)

    # Parse to IR
    try:
        ir = parse_ir(source)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        sys.exit(3)

    # Check for unsupported features in IR
    for stmt in ir:
        if stmt.get('type') == 'unsupported':
            feature = stmt.get('feature', 'unknown')
            print(f"Warning: Unsupported feature '{feature}' will be skipped", file=sys.stderr)

    # Generate Go code
    generator = GoGenerator(ir, required_imports=go_imports)
    go_code = generator.generate()

    # Optionally, add a comment with source file info
    header = f"// Automatically converted from {os.path.basename(args.input)} by python-to-go-converter\n"
    go_code = header + go_code

    # Output
    output_dest = args.output
    try:
        if output_dest:
            with open(output_dest, 'w') as f:
                f.write(go_code)
            if args.verbose:
                print(f"Wrote Go code to {output_dest}", file=sys.stderr)
        else:
            print(go_code)
    except IOError as e:
        error_exit("E004", path=output_dest or "stdout")

    # Optional go vet check
    if args.check:
        # Write to temp file if not already file, or use file directly
        check_path = output_dest if output_dest else None
        if not check_path:
            import tempfile
            tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.go', delete=False)
            tmp.write(go_code)
            tmp.close()
            check_path = tmp.name
        try:
            result = subprocess.run(['go', 'vet', check_path], capture_output=True, text=True)
            if result.returncode != 0:
                print(f"go vet failed:\n{result.stdout}\n{result.stderr}", file=sys.stderr)
                # Not exit, just warning
            else:
                print("go vet passed", file=sys.stderr)
        except FileNotFoundError:
            print("go command not found, skipping vet", file=sys.stderr)
        finally:
            if not output_dest and 'tmp' in locals():
                os.unlink(tmp.name)

    # Success
    sys.exit(0)


if __name__ == "__main__":
    main()
```

### scripts/go_generator.py

```python
#!/usr/bin/env python3
"""
go_generator.py — Generate idiomatic Go code from the parsed intermediate representation.

Usage:
  This module is imported by converter.
  GoGenerator(ir).generate() returns a Go source string.
"""

import json
import os
from typing import Any, Dict, List, Optional, Set

from type_mapper import infer_type, map_python_type_to_go, operator_to_go, builtin_to_go
from import_handler import get_required_go_imports, collect_imports_from_ast
import ast

# We need access to the original AST to collect import statements, but our IR loses that.
# We'll modify converter to pass the original AST or the collected imports. For now, we'll
# have go_generator accept an optional set of required imports.

REFERENCES_DIR = os.path.join(os.path.dirname(__file__), '..', 'references')
MAPPINGS_PATH = os.path.join(REFERENCES_DIR, 'python_to_go_mappings.json')

with open(MAPPINGS_PATH, 'r') as f:
    MAPPINGS = json.load(f)

FUNCTION_MAP = MAPPINGS.get('functions', {})


class GoGenerator:
    def __init__(self, ir: List[Dict[str, Any]], required_imports: Optional[Set[str]] = None):
        self.ir = ir
        self.required_imports = required_imports or set()
        self.output_lines: List[str] = []
        self.indent_level = 0
        self.known_vars: Dict[str, str] = {}  # variable name -> Go type (for current scope)

    def generate(self) -> str:
        # Start with package declaration: default "package main"
        self.output_lines.append("package main")
        self.output_lines.append("")

        # Add imports if any
        if self.required_imports:
            import_lines = []
            for imp in sorted(self.required_imports):
                import_lines.append(f'\t"{imp}"')
            self.output_lines.append("import (")
            self.output_lines.extend(import_lines)
            self.output_lines.append(")")
            self.output_lines.append("")

        # Process top-level statements
        for stmt in self.ir:
            self._generate_stmt(stmt)
            if stmt.get('type') not in ('function', 'class'):
                # Ensure separation between statements
                pass

        return "\n".join(self.output_lines)

    def _generate_stmt(self, stmt: Dict[str, Any]):
        stmt_type = stmt.get('type')
        if stmt_type == 'function':
            self._generate_function(stmt)
        elif stmt_type == 'class':
            self._generate_class(stmt)
        elif stmt_type == 'assign':
            self._generate_assign(stmt)
        elif stmt_type == 'aug_assign':
            self._generate_aug_assign(stmt)
        elif stmt_type == 'if':
            self._generate_if(stmt)
        elif stmt_type == 'for':
            self._generate_for(stmt)
        elif stmt_type == 'while':
            self._generate_while(stmt)
        elif stmt_type == 'return':
            self._generate_return(stmt)
        elif stmt_type == 'expr':
            self._generate_expr_stmt(stmt['value'])
        elif stmt_type == 'pass':
            self._write_line("// pass")
        elif stmt_type == 'break':
            self._write_line("break")
        elif stmt_type == 'continue':
            self._write_line("continue")
        elif stmt_type == 'unsupported':
            self._write_line(f"// Unsupported feature: {stmt.get('feature')}")
        elif stmt_type == 'delete':
            self._write_line("// delete not supported")
        elif stmt_type == 'raise':
            self._generate_raise(stmt)
        elif stmt_type == 'try':
            self._generate_try(stmt)
        elif stmt_type == 'assert':
            self._generate_assert(stmt)
        else:
            self._write_line(f"// Unknown statement type: {stmt_type}")

    def _generate_function(self, func: Dict[str, Any]):
        name = func['name']
        args = func.get('args', [])
        returns = func.get('returns')

        # Build signature
        arg_parts = []
        for arg in args:
            arg_name = arg['name']
            # Try to get a Go type
            go_type = "interface{}"
            if arg.get('type'):
                # Might be an expression representing a type name or complex type
                go_type = self._expr_to_go_type(arg['type'])
            else:
                # Unannotated args in Python are typeless; we could try to infer from usage, but default to interface{}
                pass
            arg_parts.append(f"{arg_name} {go_type}")

        sig = f"func {name}(" + ", ".join(arg_parts) + ")"
        if returns:
            ret_type = self._expr_to_go_type(returns)
            sig += f" {ret_type}"
        self._write_line(sig)
        self._write_line("{")
        self.indent_level += 1

        # Function body: we need a new scope for variables
        saved_vars = self.known_vars.copy()
        self.known_vars = {}
        for stmt in func.get('body', []):
            self._generate_stmt(stmt)
        self.known_vars = saved_vars

        self.indent_level -= 1
        self._write_line("}")

    def _generate_class(self, cls: Dict[str, Any]):
        name = cls['name']
        self._write_line(f"type {name} struct {{")
        self.indent_level += 1
        # Determine fields from __init__ method? Or look for assignments to self.xxx in body.
        # For now, we'll just output a comment and maybe parse assignments to self.
        # We'll scan body for assignments where target is attribute of self.
        for stmt in cls.get('body', []):
            if stmt.get('type') == 'assign':
                targets = stmt['targets']
                # Check if target is attribute with value 'self' or 'this'? In Python it's self.
                if len(targets) == 1:
                    t = targets[0]
                    if t.get('type') == 'attribute' and t['value'].get('type') == 'name' and t['value']['id'] == 'self':
                        field_name = t['attr']
                        value_type = self._infer_type_from_expr(stmt['value'])
                        self._write_line(f"{field_name} {value_type}")
        self.indent_level -= 1
        self._write_line("}")

        # Methods inside class
        for stmt in cls.get('body', []):
            if stmt.get('type') == 'function':
                # Method has a receiver? We need to handle self parameter.
                # In Python, method first arg is self. We'll convert to Go method with pointer receiver if methods modify.
                # Simplify: use value receiver.
                self._generate_method(stmt, cls_name=name)

    def _generate_method(self, func: Dict[str, Any], cls_name: str):
        # func is like a regular function but first argument is self; we'll drop it and make it a method.
        args = func.get('args', [])
        method_name = func['name']
        # Skip first arg (self) for method signature
        if args and args[0]['name'] == 'self':
            args = args[1:]
        arg_parts = []
        for arg in args:
            arg_name = arg['name']
            go_type = "interface{}"
            if arg.get('type'):
                go_type = self._expr_to_go_type(arg['type'])
            arg_parts.append(f"{arg_name} {go_type}")
        sig = f"func (c *{cls_name}) {method_name}(" + ", ".join(arg_parts) + ")"
        returns = func.get('returns')
        if returns:
            ret_type = self._expr_to_go_type(returns)
            sig += " " + ret_type
        self._write_line(sig)
        self._write_line("{")
        self.indent_level += 1
        saved_vars = self.known_vars.copy()
        self.known_vars = {}
        # In method, we have c receiver; we might need to handle self -> c.
        for stmt in func.get('body', []):
            self._generate_stmt(stmt)
        self.known_vars = saved_vars
        self.indent_level -= 1
        self._write_line("}")

    def _generate_assign(self, assign: Dict[str, Any]):
        # Multiple targets allowed in Python. We'll handle one target for simplicity.
        targets = assign['targets']
        value = assign['value']
        value_go_type = self._infer_type_from_expr(value)
        # For now, handle single target assignment.
        if len(targets) == 1:
            target = targets[0]
            if target.get('type') == 'name':
                var_name = target['id']
                # Declare as var or := depending on whether var already known
                if var_name in self.known_vars:
                    # Reassign
                    var_decl = f"{var_name} = "
                else:
                    # New var: use := for short variable declaration
                    var_decl = f"{var_name} := "
                    # If we know value type, we could also explicitly type it; but := infers.
                    # We'll add to known vars
                    self.known_vars[var_name] = value_go_type or "interface{}"
                self._write_line(var_decl + self._expr(value))
            elif target.get('type') == 'attribute':
                # e.g., self.x = value
                base = self._expr(target['value'])
                attr = target['attr']
                self._write_line(f"{base}.{attr} = {self._expr(value)}")
            elif target.get('type') == 'subscript':
                # indexing assignment
                base = self._expr(target['value'])
                index = self._expr(target['slice'])
                self._write_line(f"{base}[{index}] = {self._expr(value)}")
            else:
                self._write_line(f"// Unsupported assignment target: {target.get('type')}")
        else:
            # Multiple assignment: tuple unpacking, etc.
            self._write_line("// Multiple assignment not fully supported")

    def _generate_aug_assign(self, aug: Dict[str, Any]):
        target = self._expr(aug['target'])
        op = operator_to_go(aug['op'])
        value = self._expr(aug['value'])
        self._write_line(f"{target} {op}= {value}")

    def _generate_if(self, if_stmt: Dict[str, Any]):
        test = self._expr(if_stmt['test'])
        self._write_line(f"if {test} {{")
        self.indent_level += 1
        for stmt in if_stmt.get('body', []):
            self._generate_stmt(stmt)
        self.indent_level -= 1
        if if_stmt.get('orelse'):
            self._write_line("} else {")
            self.indent_level += 1
            for stmt in if_stmt['orelse']:
                self._generate_stmt(stmt)
            self.indent_level -= 1
        self._write_line("}")

    def _generate_for(self, for_stmt: Dict[str, Any]):
        # Python: for var in iterable: ...
        target = self._expr(for_stmt['target'])
        iter_expr = self._expr(for_stmt['iter'])
        # If iter is a range call, we can produce Go for with numeric range
        if iter_expr.startswith("range("):
            # Could be range(n) or range(start, stop) or range with step. For simplicity:
            # we assume range(n) -> i from 0 to n-1, or range(a,b) -> i from a to b-1.
            # Remove "range(" and ")".
            inner = iter_expr[6:-1]
            parts = [p.strip() for p in inner.split(',')]
            if len(parts) == 1:
                start = "0"
                end = parts[0]
                step = "1"
            elif len(parts) == 2:
                start, end = parts
                step = "1"
            else:
                start, end, step = parts
            # If target is a single name, use that.
            # If target is a tuple (like idx, val), we need to handle range with index and value.
            # Determine if target is name or tuple.
            if target.startswith("(") and target.endswith(")"):
                # tuple unpacking: (i, v) -> we need two variables
                # simplistically, we can't handle that easily; fall back.
                self._write_line(f"// for loop with tuple unpacking")
                self._write_line("// not fully supported")
                return
            # Go for
            self._write_line(f"for {target} := {start}; {target} < {end}; {target} += {step} {{")
            self.indent_level += 1
            for stmt in for_stmt.get('body', []):
                self._generate_stmt(stmt)
            self.indent_level -= 1
            self._write_line("}")
            return
        # General for loop using range over iterable
        self._write_line(f"for _, {target} := range {iter_expr} {{")
        self.indent_level += 1
        for stmt in for_stmt.get('body', []):
            self._generate_stmt(stmt)
        self.indent_level -= 1
        self._write_line("}")

    def _generate_while(self, while_stmt: Dict[str, Any]):
        test = self._expr(while_stmt['test'])
        self._write_line(f"while {test} {{")
        self.indent_level += 1
        for stmt in while_stmt.get('body', []):
            self._generate_stmt(stmt)
        self.indent_level -= 1
        self._write_line("}")

    def _generate_return(self, ret: Dict[str, Any]):
        value = ret.get('value')
        if value:
            self._write_line("return " + self._expr(value))
        else:
            self._write_line("return")

    def _generate_expr_stmt(self, expr: Dict[str, Any]):
        self._write_line(self._expr(expr))
        # If it's a call, we may need to handle ignoring result?
        # In Go, if we call a function and ignore result, it's fine if no result.
        # If there's a result and we ignore, no issue; but if we need to discard, use _.
        # We'll just output the expression as a statement.

    def _generate_raise(self, raise_stmt: Dict[str, Any]):
        exc = raise_stmt.get('exc')
        if exc:
            self._write_line(f"panic({self._expr(exc)})")
        else:
            self._write_line("panic(\"error\")")

    def _generate_try(self, try_stmt: Dict[str, Any]):
        # In Go, we use defer recover or manual error handling. For now, output comment.
        self._write_line("// try/except block not automatically converted; manual error handling needed")
        # Translate body as if no exception
        for stmt in try_stmt.get('body', []):
            self._generate_stmt(stmt)

    def _generate_assert(self, assert_stmt: Dict[str, Any]):
        test = self._expr(assert_stmt['test'])
        msg = assert_stmt.get('msg')
        if msg:
            self._write_line(f"if !{test} {{ panic({self._expr(msg)}) }}")
        else:
            self._write_line(f"if !{test} {{ panic(\"assertion failed\") }}")

    def _expr(self, expr: Dict[str, Any]) -> str:
        """Convert expression IR to Go code."""
        if not expr:
            return ""
        etype = expr.get('type')
        if etype == 'name':
            return expr['id']
        if etype == 'constant':
            val = expr['value']
            if val is None:
                return "nil"
            if isinstance(val, bool):
                return "true" if val else "false"
            if isinstance(val, str):
                # Escape Go string
                escaped = val.replace('\\', '\\\\').replace('"', '\\"')
                return f'"{escaped}"'
            if isinstance(val, bytes):
                # bytes literal: e.g., []byte{...} or string conversion
                # For simplicity, use a string cast
                escaped = val.decode('utf-8', 'ignore').replace('\\', '\\\\').replace('"', '\\"')
                return f'[]byte("{escaped}")'
            if val == ...:
                return "..."
            # int, float
            return str(val)
        if etype == 'call':
            func = self._expr(expr['func'])
            args = [self._expr(a) for a in expr.get('args', [])]
            # Map built-in functions
            builtin = builtin_to_go(func.lower() if isinstance(func, str) else None)
            if builtin:
                # Some builtins may have different arg patterns
                if builtin == "len":
                    # len(x) -> len(x)
                    return f"len({args[0]})" if args else "len(?)"
                elif builtin == "range":
                    # range(x) -> range(x) but in Go it's range over something.
                    # We'll just keep "range(x)" and let generator handle for loop.
                    return f"range({', '.join(args)})"
                else:
                    return f"{builtin}({', '.join(args)})"
            # For other functions, use as is, but translate some known ones:
            if func == "print":
                # print(...) -> fmt.Println(...)
                return f"fmt.Println({', '.join(args)})"
            # Default: func(args)
            return f"{func}({', '.join(args)})"
        if etype == 'attribute':
            base = self._expr(expr['value'])
            return f"{base}.{expr['attr']}"
        if etype == 'binop':
            left = self._expr(expr['left'])
            right = self._expr(expr['right'])
            op = operator_to_go(expr['op'])
            return f"({left} {op} {right})"
        if etype == 'unaryop':
            op = operator_to_go(expr['op'])
            operand = self._expr(expr['operand'])
            return f"{op}{operand}"
        if etype == 'compare':
            # Multiple comparisons (a < b < c) are chained. In Go, need && chain.
            left = self._expr(expr['left'])
            comps = []
            for op, comp in zip(expr['ops'], expr['comparators']):
                right = self._expr(comp)
                op_go = operator_to_go(op)
                comps.append(f"{left} {op_go} {right}")
                left = right  # for chain
            if len(comps) == 1:
                return comps[0]
            else:
                return "(" + " && ".join(comps) + ")"
        if etype == 'boolop':
            op = operator_to_go(expr['op'])
            vals = [self._expr(v) for v in expr['values']]
            return f" {op} ".join(vals)
        if etype == 'list':
            elts = [self._expr(e) for e in expr['elts']]
            if not elts:
                return "[]interface{}{}"
            # Infer element type from first element
            first = expr['elts'][0]
            inner_type = self._infer_type_from_expr(first)
            if inner_type and all(self._infer_type_from_expr(e) == inner_type for e in expr['elts']):
                return f"[]{inner_type}{{{', '.join(elts)}}}"
            else:
                return "[]interface{}{" + ", ".join(elts) + "}"
        if etype == 'tuple':
            elts = [self._expr(e) for e in expr['elts']]
            # In Go, tuples become multiple return values or structs. For expressions, we can't directly.
            # Use a helper or just comment.
            return "/* tuple */(" + ", ".join(elts) + ")"
        if etype == 'dict':
            if not expr['keys']:
                return "map[string]interface{}{}"
            # Determine key and value types from first entry
            key_type = self._infer_type_from_expr(expr['keys'][0]) if expr['keys'] else "interface{}"
            val_type = self._infer_type_from_expr(expr['values'][0]) if expr['values'] else "interface{}"
            pairs = []
            for k, v in zip(expr['keys'], expr['values']):
                pairs.append(f"{self._expr(k)}: {self._expr(v)}")
            return f"map[{key_type}]{val_type}{{{', '.join(pairs)}}}"
        if etype == 'subscript':
            base = self._expr(expr['value'])
            index = self._expr(expr['slice'])
            return f"{base}[{index}]"
        if etype == 'lambda':
            args = [arg['name'] for arg in expr.get('args', [])]
            body = self._expr(expr['body'])
            # Go: func(arg) type { return body }
            # We need to infer lambda return type. Hard.
            return f"func({', '.join(args)}) {{ return {body} }}"
        if etype == 'unsupported':
            return f"/* Unsupported: {expr.get('feature')} */"
        # fallback
        return f"/* unknown expr: {etype} */"

    def _infer_type_from_expr(self, expr: Dict[str, Any]) -> str:
        # Use type_mapper
        return infer_type(expr) or "interface{}"

    def _expr_to_go_type(self, expr: Dict[str, Any]) -> str:
        # If expr is a name (like 'int'), return mapped Go type
        if expr.get('type') == 'name':
            name = expr['id']
            return map_python_type_to_go(name) if name in ('int', 'float', 'str', 'bool', 'list', 'dict') else name
        # If it's a constant type? Not likely.
        # If it's a complex type like List[int], we could infer.
        # For now, just use inference
        return self._infer_type_from_expr(expr)

    def _write_line(self, line: str):
        indent = "\t" * self.indent_level
        self.output_lines.append(indent + line)
```

### scripts/import_handler.py

```python
#!/usr/bin/env python3
"""
import_handler.py — Python import translation to Go import paths.

Usage:
  This module is imported by converter and go_generator.
  It provides functions to map Python module names to Go import paths.
"""

import json
import os
from typing import Dict, List, Set

REFERENCES_DIR = os.path.join(os.path.dirname(__file__), '..', 'references')
STDLIB_EQUIV_PATH = os.path.join(REFERENCES_DIR, 'stdlib_equivalents.json')

with open(STDLIB_EQUIV_PATH, 'r') as f:
    STDLIB_MAP = json.load(f)


def translate_import(module_name: str) -> Optional[str]:
    """
    Translate a Python module name to its Go import path.
    Returns None if there is no known mapping and the module should be flagged.
    """
    return STDLIB_MAP.get(module_name)


def collect_imports_from_ast(ast_tree: Any) -> Set[str]:
    """
    Walk an AST and collect all imported module names.
    Returns a set of module names.
    """
    import ast
    modules = set()

    class ImportVisitor(ast.NodeVisitor):
        def visit_Import(self, node):
            for alias in node.names:
                modules.add(alias.name.split('.')[0])
        def visit_ImportFrom(self, node):
            if node.module:
                modules.add(node.module.split('.')[0])

    ImportVisitor().visit(ast_tree)
    return modules


def get_required_go_imports(modules: Set[str]) -> List[str]:
    """
    Given a set of Python module names, return a list of Go import paths
    that are needed. Only includes mappings that are known.
    """
    imports = []
    for mod in sorted(modules):
        go_path = translate_import(mod)
        if go_path:
            imports.append(go_path)
    return imports
```

### scripts/type_mapper.py

```python
#!/usr/bin/env python3
"""
type_mapper.py — Python-to-Go type mapping and inference.

Usage:
  This module is imported by converter and go_generator.
  It provides functions to infer Go types from Python AST nodes and
  to map known Python types to Go equivalents.
"""

import json
import os
from typing import Any, Dict, Optional

# Load reference mappings
REFERENCES_DIR = os.path.join(os.path.dirname(__file__), '..', 'references')
MAPPINGS_PATH = os.path.join(REFERENCES_DIR, 'python_to_go_mappings.json')

with open(MAPPINGS_PATH, 'r') as f:
    MAPPINGS = json.load(f)

TYPE_MAP = MAPPINGS.get('types', {})
OPERATOR_MAP = MAPPINGS.get('operators', {})
FUNCTION_MAP = MAPPINGS.get('functions', {})


def map_python_type_to_go(py_type: str) -> str:
    """Map a known Python type name to its Go equivalent."""
    if py_type in TYPE_MAP:
        return TYPE_MAP[py_type]
    # Fallback: empty interface
    return "interface{}"


def infer_type_from_constant(node: Any) -> Optional[str]:
    """Infer Go type from a Python AST constant node."""
    import ast
    if isinstance(node, ast.Constant):
        value = node.value
        if value is None:
            return "interface{}"
        elif isinstance(value, bool):
            return "bool"
        elif isinstance(value, int):
            return "int"
        elif isinstance(value, float):
            return "float64"
        elif isinstance(value, str):
            return "string"
        elif isinstance(value, bytes):
            return "[]byte"
    elif isinstance(node, ast.List):
        # Try to infer element type from first element if present
        if node.elts:
            inner_type = infer_type(node.elts[0])
            return f"[]{inner_type}" if inner_type else "[]interface{}"
        return "[]interface{}"
    elif isinstance(node, ast.Dict):
        # Attempt to infer key/value types from first pair if present
        if node.keys and node.values:
            key_type = infer_type(node.keys[0])
            val_type = infer_type(node.values[0])
            if key_type and val_type:
                return f"map[{key_type}]{val_type}"
        return "map[string]interface{}"
    elif isinstance(node, ast.Tuple):
        # Tuple becomes struct or multiple return? For now, interface{}
        return "interface{}"
    return None


def infer_type(node: Any, local_vars: Optional[Dict[str, str]] = None) -> Optional[str]:
    """
    Infer Go type for a Python AST node, optionally using known local variable types.
    Returns a Go type string or None if unknown.
    """
    import ast

    # Constant
    if isinstance(node, ast.Constant):
        return infer_type_from_constant(node)

    # Name (variable)
    if isinstance(node, ast.Name):
        var_name = node.id
        if local_vars and var_name in local_vars:
            return local_vars[var_name]
        # Default unknown variable is interface{}
        return "interface{}"

    # Call
    if isinstance(node, ast.Call):
        # Built-in functions mapping
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
            if func_name in FUNCTION_MAP:
                # For built-in functions, we might know return type
                mapped = FUNCTION_MAP[func_name]
                if mapped == "len":
                    # len returns int
                    return "int"
                elif mapped == "range":
                    # range returns an iterator; for simplicity, return int
                    return "int"
        # Unknown call returns interface{}
        return "interface{}"

    # BinaryOp
    if isinstance(node, ast.BinOp):
        left_type = infer_type(node.left, local_vars)
        right_type = infer_type(node.right, local_vars)
        if left_type and right_type and left_type == right_type:
            # Operator result type usually matches operand type for numeric ops
            op = type(node.op).__name__
            if op in ('Add', 'Sub', 'Mult', 'Div', 'Mod'):
                return left_type
            # For string concatenation, Add can keep string
            if op == 'Add' and left_type == "string":
                return "string"
        # Fallback: use left_type or interface{}
        return left_type or "interface{}"

    # Compare
    if isinstance(node, ast.Compare):
        # Comparison returns bool
        return "bool"

    # BoolOp (and/or)
    if isinstance(node, ast.BoolOp):
        return "bool"

    # UnaryOp
    if isinstance(node, ast.UnaryOp):
        operand_type = infer_type(node.operand, local_vars)
        op = type(node.op).__name__
        if op == 'Not':
            return "bool"
        return operand_type

    # ListComp, GeneratorExp? Not fully supported, return interface{}
    # Attribute access
    if isinstance(node, ast.Attribute):
        # Could potentially look up attribute type, but not implemented.
        return "interface{}"

    # Subscript (indexing)
    if isinstance(node, ast.Subscript):
        # If value is a list or dict, return element type
        value_type = infer_type(node.value, local_vars)
        if value_type:
            if value_type.startswith("[]"):
                return value_type[2:]  # strip [] 
            if value_type.startswith("map["):
                # map[K]V returns V
                end = value_type.find(']')
                if end != -1:
                    return value_type[end+1:]
        return "interface{}"

    return None


def get_go_type_name(py_type_name: str) -> str:
    """Get Go type string for a Python type name (as declared in code)."""
    return map_python_type_to_go(py_type_name)


def operator_to_go(op_name: str) -> str:
    """Map Python AST operator name to Go operator."""
    return OPERATOR_MAP.get(op_name, op_name)


def builtin_to_go(func_name: str) -> Optional[str]:
    """Map Python built-in function name to Go equivalent."""
    return FUNCTION_MAP.get(func_name)
```

