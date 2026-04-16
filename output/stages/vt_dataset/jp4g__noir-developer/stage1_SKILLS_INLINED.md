---
name: noir-developer
description: Develop Noir (.nr) codebases. Use when creating a project or writing code with Noir.
---

# Noir Developer

## Workflow

1. Compile (`nargo compile`) Noir program into ACIR.
2. Generate witness (`nargo execute` or NoirJS execute) based on ACIR and user inputs.
3. Prove using ACIR and witness with the selected proving backend.
4. Verify proof with the selected proving backend.

## Task Patterns

### Environment

If the environment is unsupported by `nargo` (e.g. native Windows), guide the user to using GitHub Codespaces (https://noir-lang.org/docs/tooling/devcontainer#using-github-codespaces) or a supported setup (WSL, Docker, or VM).

### Plan

Define private inputs, public inputs (if any), and public outputs (if any) for each Noir program.

### Project Creation

When creating a Noir project, use `nargo new` or `nargo init` to scaffold it.

### Compilation

Use `nargo` (not `noir_wasm`) for compilation; it is the maintained path.

### Validation

Run `nargo test` to validate Noir implementations.

### Proving Backend

Confirm the proving backend choice before implementation details. If the user selects Barretenberg, read `references/barretenberg.md`.

## References

- Run `nargo --help` for the full list of commands.
- Read https://noir-lang.org/docs/ for language syntax, dependencies, and tooling.
- Proving backends:
  - For Barretenberg specifics, read `references/barretenberg.md`.

## [Additional Markdown]

### references/barretenberg.md

# Barretenberg Reference

## Scope

Use this reference when using Barretenberg as the proving backend with Noir or when the user asks about `bbup`, `bb`, or `bb.js`.

## Documentation

Read https://barretenberg.aztec.network/docs/ for usage and API details.

## Version Compatibility

Before pinning any versions of `bb` or `bb.js`, run `bbup` to install the Barretenberg version compatible with the local Noir toolchain and use that to determine versioning.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jp4g",
  "slug": "noir-developer",
  "displayName": "Noir Developer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769554114855,
    "commit": "https://github.com/clawdbot/skills/commit/1960c0dd834c30f763a6c916a20d27837b43fc59"
  },
  "history": []
}
```

