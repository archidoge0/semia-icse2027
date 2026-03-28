# Stage 2 Checker

## Purpose

The Stage 2 checker validates whether a synthesized `stage2_rough_contract.py`
candidate is structurally valid. It runs before scoring and acts as a hard gate:
candidates that fail any check are rejected with exact feedback for the retry
loop.

## Input

- A synthesized `stage2_rough_contract.py` candidate (Python source string)
- `output/stages/{run_id}/{owner}__{slug}/stage1_metadata.json` — used to
  determine permitted imports from co-located skill files

## Role In The Pipeline

The checker runs after Python compilation succeeds and before the candidate is
scored. A candidate must pass all checks to be considered valid.

Validation order:

1. Compile the emitted file as Python.
2. Run structural checks on the Python AST.
3. If any check fails, reject the candidate and return exact checker feedback
   to the next synthesis retry.
4. If all checks pass, the candidate is valid and proceeds to scoring.

## Checks

| Check          | Rule                                                                                                            | Feedback on failure                                  |
| -------------- | --------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Compilation    | `compile(source, "<stage2>", "exec")` succeeds                                                                  | Exact `SyntaxError` traceback                        |
| Contract shape | Exactly one `RoughSkillContract` class exists                                                                   | `expected exactly one RoughSkillContract class`      |
| Action bodies  | Each action method body is an optional docstring followed by exactly one `ast.Pass`                             | `action '{name}' body must be docstring + pass`      |
| Imports        | Only `dataclasses` and `typing` are imported, unless the skill document references other files in its directory  | `unsupported import '{module}'`                      |
| Related text   | Every action, message, policy, global, and constant has a docstring containing `Related text:`                  | `'{name}' missing Related text in docstring`         |
| Message types  | Action method parameters with type annotations reference defined `@dataclass` classes in the same file          | `action '{name}' references undefined message '{type}'` |

## Check Details

### Compilation

The candidate source must compile as valid Python:

```python
compile(source, "<stage2>", "exec")
```

### Contract shape

Walk `ast.Module.body` and count `ClassDef` nodes named `RoughSkillContract`.
Error if count != 1.

### Action bodies

All methods inside `RoughSkillContract` are considered action methods. Each
action method body must consist of an optional docstring (`ast.Expr` wrapping
`ast.Constant` of type `str`) followed by exactly one `ast.Pass` statement. Any
other statement (assignments, calls, returns, imports) is rejected.

This ensures the rough contract remains a declarative skeleton, not an
implementation.

### Imports

Walk `ast.Import` and `ast.ImportFrom` nodes at the top level. Only
`dataclasses` and `typing` are allowed. If the skill document references other
files in its directory (detected from `stage1_metadata.json` file inventory),
those imports are also permitted.

### Related text

Walk all docstrings in the emitted file: action methods inside
`RoughSkillContract`, message `@dataclass` classes, policy decorator functions,
and class-level variable annotations (globals and constants) inside
`RoughSkillContract`. Each docstring must contain the substring `Related text:`.
If a docstring is absent or does not contain `Related text:`, the element is
considered to have zero related text lines and the check fails.

### Message types

Walk action method signatures inside `RoughSkillContract`. For each parameter
with a type annotation, check that the annotated type is either a built-in type
(`str`, `int`, `float`, `bool`, `None`, `Any`, `list`, `dict`, `tuple`,
`set`, `bytes`) or a
`@dataclass` class defined at the module level in the same file. If a parameter
references an undefined message type, the check fails.

## Error Philosophy

The checker emits only hard errors. Each error includes:

- The check name
- A short, exact failure message suitable for retry feedback
- The relevant symbol name or line number when available

## Maintenance Rules

- Keep the checker aligned with `docs/semia_audit/stage2/rough_contract_template.py`.
- If the template structure changes, update checker rules at the same time.
- The checker is deterministic and non-heuristic.
