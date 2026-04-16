---
name: acorn-prover
description: "Verify and write proofs using the Acorn theorem prover for mathematical and cryptographic formalization. Use when working with Acorn proof files (.ac), verifying theorems, formalizing mathematical or cryptographic protocols, or writing proofs in the Acorn language. Triggers on: (1) Creating or editing .ac files, (2) Running acorn verify commands, (3) Formalizing math or crypto proofs, (4) Questions about Acorn syntax or standard library."
---

# Acorn Prover

## Setup (MUST DO WHEN RUNNING FIRST TIME)

If `config.env` does not exist in the skill directory:

1. **Ask the user** for the following paths:
   - `ACORN_LIB` - Path to acornlib (e.g., `/path/to/acornprover/acornlib`)
   - `ACORN_PROJECT` - Path to project directory for `.ac` files (e.g., `/path/to/acorn-playground`)

2. **Verify** the paths exist using `list_dir` or equivalent. If a path is invalid, inform the user and ask again.

3. **Run setup.sh** with the validated paths:

```bash
bash skills/acorn-prover/scripts/setup.sh "<ACORN_LIB>" "<ACORN_PROJECT>"
```

4. **Source the config** to get `ACORN_LIB`, `ACORN_PROJECT`, and `USE_MISE` variables:

```bash
source skills/acorn-prover/config.env
```

If any of the above are blank / not set, inform the user to set the variable manually.
If any of the above are changed, ask the user for new paths and run setup again.

## Configuration

Config values are stored in `skills/acorn-prover/config.env`:

| Variable        | Description                     |
| --------------- | ------------------------------- |
| `ACORN_LIB`     | Path to acornlib                |
| `ACORN_PROJECT` | Project directory for .ac files |
| `USE_MISE`      | `true` if mise is available     |

## Verify Proofs

If `USE_MISE=true`:

```bash
mise run acorn verify <filename>.ac
```

Otherwise, use the direct CLI:

```bash
acorn --lib "$ACORN_LIB" verify <filename>.ac
```

## Reverify Proofs (CI/CD)

Check that all proofs are cached with no AI searches required:

```bash
# With mise
mise run acorn reverify

# Or direct CLI
acorn --lib "$ACORN_LIB" reverify
```

Use for CI pipelines to ensure all proofs are complete.

## Training Data Generation

Generate training data (problem-proof pairs) for AI model development:

```bash
# With mise
mise run acorn training ./training_data

# Or direct CLI
acorn --lib "$ACORN_LIB" training ./training_data
```

Argument: `DIR` - Directory to output training data.

## Documentation Generation

Generate library reference documentation:

```bash
# With mise
mise run acorn docs ./docs/library

# Or direct CLI
acorn --lib "$ACORN_LIB" docs ./docs/library
```

Argument: `DIR` - Directory to output documentation.

## Workflow

1. Source config: `source skills/acorn-prover/config.env`
2. Write proof file in `$ACORN_PROJECT/`
3. Run the appropriate command (verify, reverify, training, docs)
4. **Always show the full command output to the user** (success or error)
5. Debug errors using the common errors table in [references/syntax.md](references/syntax.md)
6. Iterate until verification passes

## Quick Syntax Overview

```acorn
from nat import Nat
from add_comm_group import AddCommGroup

// Theorems - auto-proved or with hints
theorem example(a: Nat, b: Nat) {
    a < b implies a != b
}

// Typeclasses - axioms are named blocks, no "axiom" keyword
typeclass A: AddGroup extends Zero, Neg, Add {
    inverse_right(a: A) { a + -a = A.0 }
}

// Structures
structure Pair[T, U] { first: T  second: U }

// Inductive types - constructors MUST be lowercase
inductive MyBool { tru fls }
```

Key points:

- Built-in logic keywords (`not`, `and`, `or`, `implies`, `iff`, `true`, `false`) are reserved - do not redefine
- Constructor names must be lowercase
- Typeclass axioms use named blocks, not the `axiom` keyword

## Standard Library (`acornlib`)

Key modules in `$ACORN_LIB/src`:

| Module              | Contents                                   |
| ------------------- | ------------------------------------------ |
| `nat/`              | Natural number axioms, induction, addition |
| `add_group.ac`      | `AddGroup` with `a + -a = A.0`             |
| `add_comm_group.ac` | Abelian groups (`AddCommGroup`)            |

## References

- **Full syntax, error table, examples**: See [references/syntax.md](references/syntax.md)
- **Context7 docs**: Use `context7` MCP with `/acornprover/acorn` or `/acornprover/acornlib` for latest documentation

## [Additional Markdown]

### references/syntax.md

# Acorn Syntax Reference

## Table of Contents

- [Imports](#imports)
- [Inductive Types](#inductive-types)
- [Structures](#structures)
- [Typeclasses](#typeclasses)
- [Functions and Attributes](#functions-and-attributes)
- [Theorems and Proofs](#theorems-and-proofs)
- [Axioms](#axioms)
- [Built-in Logic](#built-in-logic)
- [Common Errors](#common-errors)
- [Lean 4 Comparison](#lean-4-comparison)

## Imports

```acorn
from nat import Nat
from list import List, append, reverse
```

## Inductive Types

Constructor names MUST be lowercase.

```acorn
inductive Nat {
    0
    suc(Nat)
}

inductive Tree[T] {
    empty
    node(Tree[T], T, Tree[T])
}

inductive MyBool { tru fls }
```

## Structures

```acorn
structure Pair[T, U] {
    first: T
    second: U
}

// Construction
let p = Pair.new(a, b)
```

## Typeclasses

Axioms inside typeclasses are named blocks - no `axiom` keyword.

```acorn
typeclass A: Add {
    add: (A, A) -> A
}

typeclass A: Zero {
    0: A
}

typeclass A: AddGroup extends Zero, Neg, Add {
    inverse_right(a: A) {
        a + -a = A.0
    }
}

// Instances
instance Nat: Zero {
    0 = Nat.0
}
```

## Functions and Attributes

```acorn
attributes Nat {
    define add(self, other: Nat) -> Nat {
        match other {
            Nat.0 { self }
            Nat.suc(pred) { self.add(pred).suc }
        }
    }
}

numerals Nat

// Existential definition
let identity(x: Bool) -> r: Bool satisfy {
    r = x
}
```

## Theorems and Proofs

```acorn
// Auto-proved
theorem add_comm(a: Nat, b: Nat) {
    a + b = b + a
}

// With proof hints
theorem double_is_add_self(n: Nat) by add_zero, add_suc {
    n + n = n.add(n)
}

// With implies
theorem example(a: Nat, b: Nat) {
    a < b implies a != b
}

// With explicit proof block
theorem schnorr_completeness[Gr: SchnorrGroup](s: Statement[Gr], w: Witness, r: Nat, c: Nat) {
    s.h = Gr.smul(w.x, Gr.g)
    implies
    Gr.smul(r + c * w.x, Gr.g) = Gr.smul(r, Gr.g) + Gr.smul(c, s.h)
} by {
    Gr.smul_distrib_scalar(r, c * w.x, Gr.g)
    s.h = Gr.smul(w.x, Gr.g)
    Gr.smul_assoc(c, w.x, Gr.g)
}
```

## Axioms

```acorn
axiom extensionality[T, U](f: T -> U, g: T -> U) {
    forall(x: T) { f(x) = g(x) } -> f = g
}

type Real: axiom
```

## Built-in Logic

Reserved keywords - do NOT redefine:

- `not` (unary)
- `and`, `or`, `implies`, `iff` (binary)
- `true`, `false`

```acorn
theorem double_negation(a: Bool) {
    not(not(a)) = a
}

theorem de_morgan(a: Bool, b: Bool) {
    not(a and b) = (not a) or (not b)
}
```

## Common Errors

| Error | Cause | Fix |
|---|---|---|
| `invalid variable name` | Uppercase constructor | Use lowercase: `tru` not `T` |
| `unexpected token: axiom` | Using `axiom` keyword in typeclass | Use named blocks: `name(args) { identity }` |
| `expected expression terminated by '}'` | `let` inside `implies` block | Inline values directly |
| `expected a variable name` at `(` | Generic structure as direct argument | Rename type variable (e.g., `Gr` not `G`) |
| `this type cannot have attributes` | Matching on `Bool.true`/`Bool.false` | Use custom type or built-in operators |

## Lean 4 Comparison

| Aspect | Acorn | Lean 4 |
|---|---|---|
| Engine | Rust + ONNX models | Self-hosted (C++/Lean) |
| Style | Declarative, automated | Tactical, interactive |
| Logic | First-order, propositional | Dependent type theory |
| Proofs | Specify axioms, solver connects | Guide via tactics (`rw`, `simp`) |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "flyingnobita",
  "slug": "acorn-prover",
  "displayName": "Acorn Prover",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770049712656,
    "commit": "https://github.com/clawdbot/skills/commit/7815bd25affc040793fadc2c95352b60e8bf7edb"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
CONFIG_FILE="$SKILL_DIR/config.env"

# Usage: setup.sh <ACORN_LIB> <ACORN_PROJECT>
if [[ $# -ne 2 ]]; then
  echo "Usage: $0 <ACORN_LIB> <ACORN_PROJECT>"
  echo "  ACORN_LIB    - Path to acornlib directory"
  echo "  ACORN_PROJECT - Path to project directory for .ac files"
  exit 1
fi

ACORN_LIB="$1"
ACORN_PROJECT="$2"

echo "Acorn Prover - Setup"
echo "======================"
echo

# Validate ACORN_LIB
if [[ ! -d "$ACORN_LIB" ]]; then
  echo "Error: Directory '$ACORN_LIB' does not exist."
  exit 1
fi

# Validate ACORN_PROJECT
if [[ ! -d "$ACORN_PROJECT" ]]; then
  echo "Error: Directory '$ACORN_PROJECT' does not exist."
  exit 1
fi

# Detect mise
USE_MISE=false
if command -v mise &>/dev/null; then
  USE_MISE=true
fi

cat > "$CONFIG_FILE" <<EOF
ACORN_LIB=$ACORN_LIB
ACORN_PROJECT=$ACORN_PROJECT
USE_MISE=$USE_MISE
EOF

echo
echo "Config written to $CONFIG_FILE"
echo "  ACORN_LIB=$ACORN_LIB"
echo "  ACORN_PROJECT=$ACORN_PROJECT"
echo "  USE_MISE=$USE_MISE"
```

