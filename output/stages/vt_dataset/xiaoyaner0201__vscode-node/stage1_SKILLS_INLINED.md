---
name: vscode-node
description: Operate on code through a VS Code/Cursor IDE connected as an OpenClaw Node. Provides 40+ commands for file operations, language intelligence, git, testing, debugging, and Cursor Agent CLI integration. Use when you need to read/write/edit code, navigate definitions/references, run tests, debug, or delegate coding tasks to Cursor Agent.
metadata:
  {"openclaw": {"requires": {"tools": ["nodes"]}}}
---

# VS Code / Cursor Node Skill

Control a VS Code or Cursor IDE remotely through the OpenClaw Node protocol.

## Prerequisites

- Extension `openclaw-node-vscode` installed and connected (status bar 🟢)
- Node visible in `nodes status`
- Commands in Gateway's `allowCommands` whitelist

## Invocation Pattern

```
nodes invoke --node "<name>" --invokeCommand "<cmd>" --invokeParamsJson '{"key":"val"}'
```

Both `invokeTimeoutMs` (Gateway internal) and `timeoutMs` (HTTP layer, must be larger) are required for long operations.

**Timeout guide:**

| Type | invokeTimeoutMs | timeoutMs |
|------|----------------|-----------|
| File/editor/lang | 15000 | 20000 |
| Git | 30000 | 35000 |
| Test | 60000 | 65000 |
| Agent plan/ask | 180000 | 185000 |
| Agent run | 300000 | 305000 |

## Command Categories

| Category | Prefix | Key Commands | Reference |
|----------|--------|-------------|-----------|
| **File** | `vscode.file.*` | read, write, edit, delete | [commands/file.md](references/commands/file.md) |
| **Directory** | `vscode.dir.*` | list | [commands/file.md](references/commands/file.md) |
| **Language** | `vscode.lang.*` | definition, references, hover, symbols, rename, codeActions, format | [commands/language.md](references/commands/language.md) |
| **Editor** | `vscode.editor.*` | active, openFiles, selections | [commands/editor.md](references/commands/editor.md) |
| **Diagnostics** | `vscode.diagnostics.*` | get | [commands/editor.md](references/commands/editor.md) |
| **Git** | `vscode.git.*` | status, diff, log, blame, stage, commit, stash | [commands/git.md](references/commands/git.md) |
| **Test** | `vscode.test.*` | list, run, results | [commands/test-debug.md](references/commands/test-debug.md) |
| **Debug** | `vscode.debug.*` | launch, stop, breakpoint, evaluate, stackTrace, variables | [commands/test-debug.md](references/commands/test-debug.md) |
| **Terminal** | `vscode.terminal.*` | run (disabled by default) | [commands/terminal.md](references/commands/terminal.md) |
| **Agent** | `vscode.agent.*` | status, run, setup (Cursor only) | [commands/agent.md](references/commands/agent.md) |
| **Workspace** | `vscode.workspace.*` | info | [commands/editor.md](references/commands/editor.md) |

## Quick Examples

### Read a file
```
nodes invoke --node "my-vscode" --invokeCommand "vscode.file.read" --invokeParamsJson '{"path":"src/main.ts"}'
→ { content, totalLines, language }
```

### Find all references
```
nodes invoke --node "my-vscode" --invokeCommand "vscode.lang.references" --invokeParamsJson '{"path":"src/main.ts","line":10,"character":5}'
→ { locations: [{ path, line, character }] }
```

### Git status + commit
```
nodes invoke --node "my-vscode" --invokeCommand "vscode.git.status"
→ { branch, staged, modified, untracked, ahead, behind }

nodes invoke --node "my-vscode" --invokeCommand "vscode.git.stage" --invokeParamsJson '{"paths":["src/main.ts"]}'
nodes invoke --node "my-vscode" --invokeCommand "vscode.git.commit" --invokeParamsJson '{"message":"fix: resolve type error"}'
```

### Delegate to Cursor Agent
```
nodes invoke --node "my-vscode" --invokeCommand "vscode.agent.run" --invokeParamsJson '{"prompt":"Add error handling to all API endpoints","mode":"plan"}' --invokeTimeoutMs 180000 --timeoutMs 185000
→ { output, exitCode }
```

## Common Workflows

See [references/workflows.md](references/workflows.md) for detailed step-by-step workflows:
- Fix a type error
- Safe cross-file refactor
- Delegate complex task to Cursor Agent

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `node command not allowed` | Not in Gateway whitelist | Add to `gateway.nodes.allowCommands` |
| `node not found` | Extension not connected | Check extension status bar |
| `timeout` | Operation too long | Increase both timeout params |
| `path traversal blocked` | Path outside workspace | Use relative paths only |
| `read-only mode` | Extension in read-only | Disable `openclaw.readOnly` setting |

## Security

- All paths are **relative to workspace root** — absolute paths and `../` blocked
- Writes respect `readOnly` and `confirmWrites` extension settings
- Terminal disabled by default, whitelist-only when enabled
- Each device has unique Ed25519 identity, must be approved by Gateway

## [Additional Markdown]

### references/commands/agent.md

# Cursor Agent CLI Commands

Only available when the IDE is **Cursor** (not VS Code).

## `vscode.agent.status` — Check CLI availability

No parameters. **Returns:** `{ available: boolean, version?: string, authenticated?: boolean }`

## `vscode.agent.run` — Run Cursor Agent

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `prompt` | string | ✅ | Task description or question |
| `mode` | string | ❌ | `agent` (default), `plan`, or `ask` |
| `model` | string | ❌ | Model name |
| `cwd` | string | ❌ | Working directory |
| `timeoutMs` | number | ❌ | Timeout (default: 300000) |

### Modes

| Mode | Access | Use Case |
|------|--------|----------|
| **agent** | Read + write files | Execute changes, implement features |
| **plan** | Read only, proposes changes | Review before executing |
| **ask** | Read only Q&A | Understand codebase, ask questions |

**Returns:** `{ output: string, exitCode: number }`

### Best Practice

1. Use `plan` mode first to review proposed changes
2. Review the output
3. Use `agent` mode to execute if the plan looks good

### Timeout

Agent tasks can be long-running. Use:
- `plan`/`ask`: `invokeTimeoutMs: 180000`, `timeoutMs: 185000`
- `agent`: `invokeTimeoutMs: 300000`, `timeoutMs: 305000`

## `vscode.agent.setup` — Open setup wizard

No parameters. Opens the extension's setup wizard in the IDE.

### references/commands/editor.md

# Editor, Diagnostics & Workspace Commands

## `vscode.editor.active` — Get active file info

No parameters. **Returns:** `{ path, language, selections: [{ line, character }] }`

## `vscode.editor.openFiles` — List all open tabs

No parameters. **Returns:** `{ files: [{ path, language, isDirty }] }`

## `vscode.editor.selections` — Get selected text

No parameters. **Returns:** `{ path, selections: [{ startLine, endLine, text }] }`

## `vscode.diagnostics.get` — Get errors and warnings

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ❌ | Filter to specific file |
| `severity` | string | ❌ | `error`, `warning`, `info`, `hint` |

**Returns:** `{ diagnostics: [{ path, line, severity, message, source }] }`

## `vscode.workspace.info` — Workspace information

No parameters. **Returns:** `{ name: string, rootPath: string, folders: string[] }`

### references/commands/file.md

# File & Directory Commands

## `vscode.file.read` — Read file content

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | Relative path from workspace root |
| `offset` | number | ❌ | Start line (0-indexed) |
| `limit` | number | ❌ | Max lines to read |

**Returns:** `{ content: string, totalLines: number, language: string }`

## `vscode.file.write` — Create or overwrite a file

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | Relative path from workspace root |
| `content` | string | ✅ | Full file content |

**Returns:** `{ ok: true, created: boolean }`

Respects `readOnly` and `confirmWrites` extension settings.

## `vscode.file.edit` — Precise text replacement

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | Relative path from workspace root |
| `oldText` | string | ✅ | Exact text to find (must match exactly, including whitespace) |
| `newText` | string | ✅ | Replacement text |

**Returns:** `{ ok: true, replacements: number }`

If no match found, returns `replacements: 0`. Ensure `oldText` matches exactly.

## `vscode.file.delete` — Delete a file

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | Relative path from workspace root |
| `useTrash` | boolean | ❌ | Move to trash (default: true) |

**Returns:** `{ ok: true }`

## `vscode.dir.list` — List directory contents

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ❌ | Directory path (default: workspace root) |
| `pattern` | string | ❌ | Glob pattern (e.g., `**/*.ts`) |
| `recursive` | boolean | ❌ | Include subdirectories (default: false) |

**Returns:** `{ entries: [{ name, type, size }] }`

### references/commands/git.md

# Git Commands

## `vscode.git.status` — Working tree status

No parameters. **Returns:** `{ branch, staged: [], modified: [], untracked: [], ahead, behind }`

## `vscode.git.diff` — View diffs

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ❌ | Specific file (default: all) |
| `staged` | boolean | ❌ | Show staged diff |
| `ref` | string | ❌ | Compare against ref (e.g., `HEAD~1`) |

**Returns:** `{ diff: string }`

## `vscode.git.log` — Commit history

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `limit` | number | ❌ | Max commits (default: 10) |
| `oneline` | boolean | ❌ | One-line format |
| `path` | string | ❌ | Filter by file |

**Returns:** `{ log: string }`

## `vscode.git.blame` — Line-level blame

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `startLine` | number | ❌ | Start line |
| `endLine` | number | ❌ | End line |

**Returns:** `{ blame: string }` (porcelain format)

## `vscode.git.stage` — Stage files

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `paths` | string[] | ✅ | File paths to stage |

**Returns:** `{ ok: true }`

## `vscode.git.unstage` — Unstage files

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `paths` | string[] | ✅ | File paths to unstage |

**Returns:** `{ ok: true }`

## `vscode.git.commit` — Commit staged changes

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `message` | string | ✅ | Commit message |
| `amend` | boolean | ❌ | Amend last commit |

**Returns:** `{ ok: true, output: string }`

## `vscode.git.stash` — Stash operations

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `action` | string | ✅ | `push`, `pop`, `list`, or `drop` |
| `message` | string | ❌ | Stash message (for push) |

**Returns:** `{ ok: true, output: string }`

### references/commands/language.md

# Language Intelligence Commands

These commands leverage the IDE's language server (TypeScript, ESLint, etc.).

## `vscode.lang.definition` — Go to definition

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line number (0-indexed) |
| `character` | number | ✅ | Column number (0-indexed) |

**Returns:** `{ locations: [{ path, line, character }] }`

## `vscode.lang.references` — Find all references

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line (0-indexed) |
| `character` | number | ✅ | Column (0-indexed) |
| `includeDeclaration` | boolean | ❌ | Include declaration (default: true) |

**Returns:** `{ locations: [{ path, line, character }] }`

## `vscode.lang.hover` — Get type/documentation info

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line (0-indexed) |
| `character` | number | ✅ | Column (0-indexed) |

**Returns:** `{ contents: [string] }` — Markdown-formatted type info

## `vscode.lang.symbols` — Search symbols

**Document symbols** (provide `path`):

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |

**Workspace search** (provide `query`):

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `query` | string | ✅ | Search query |

**Returns:** `{ symbols: [{ name, kind, path, line, endLine }] }`

Paginates at 200 symbols per response.

## `vscode.lang.rename` — Safe cross-file rename

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line (0-indexed) |
| `character` | number | ✅ | Column (0-indexed) |
| `newName` | string | ✅ | New symbol name |

**Returns:** `{ ok: true, filesChanged: number, editsApplied: number }`

Uses the language server for semantic safety.

## `vscode.lang.codeActions` — List available quick fixes

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line number |
| `kind` | string | ❌ | Filter: `quickfix`, `refactor`, `source` |

**Returns:** `{ actions: [{ title, kind, isPreferred, index }] }`

## `vscode.lang.applyCodeAction` — Apply a code action

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |
| `line` | number | ✅ | Line number |
| `kind` | string | ❌ | Filter kind |
| `index` | number | ✅ | Index from `codeActions` result |

**Returns:** `{ ok: true, title: string }`

## `vscode.code.format` — Format document

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ✅ | File path |

**Returns:** `{ ok: true, editsApplied: number }`

### references/commands/terminal.md

# Terminal Command

Terminal is **disabled by default** for security. Must be enabled in extension settings, and only whitelisted commands are allowed.

## `vscode.terminal.run` — Execute command

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `command` | string | ✅ | Command (must be in whitelist) |
| `cwd` | string | ❌ | Working directory |
| `timeoutMs` | number | ❌ | Timeout (default: 30000) |

**Returns:** `{ exitCode: number, stdout: string, stderr: string, timedOut: boolean }`

### Whitelist Configuration

In extension settings:
```json
"openclaw.terminal.enabled": true,
"openclaw.terminal.allowlist": ["npm test", "npm run build", "git status"]
```

Only exact-match commands in the allowlist will execute.

### references/commands/test-debug.md

# Test & Debug Commands

## Testing

### `vscode.test.list` — Check test framework

No parameters. **Returns:** `{ available: boolean, message: string }`

### `vscode.test.run` — Run tests

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `path` | string | ❌ | Test file path |
| `debug` | boolean | ❌ | Run in debug mode |

**Returns:** `{ ok: true, message: string }`

### `vscode.test.results` — Get latest results

No parameters. **Returns:** `{ hasResults: boolean, summary: string }`

## Debug

### `vscode.debug.launch` — Start debug session

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | ❌ | Named config from launch.json |
| `config` | object | ❌ | Inline debug configuration |

Provide either `name` or `config`, not both.

### `vscode.debug.stop` — Stop debugging

No parameters.

### `vscode.debug.breakpoint` — Manage breakpoints

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `action` | string | ✅ | `add`, `remove`, `list`, or `clear` |
| `path` | string | ❌ | File path (for add/remove) |
| `line` | number | ❌ | Line number (for add/remove) |
| `condition` | string | ❌ | Conditional expression (for add) |

### `vscode.debug.evaluate` — Evaluate expression

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `expression` | string | ✅ | Expression to evaluate |
| `context` | string | ❌ | `repl`, `watch`, or `hover` |

**Returns:** `{ result: string, type: string }`

Only works when stopped at a breakpoint.

### `vscode.debug.stackTrace` — Get call stack

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `levels` | number | ❌ | Max frames (default: 20) |

**Returns:** `{ frames: [{ id, name, path, line }] }`

### `vscode.debug.variables` — Inspect variables

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `scope` | string | ❌ | `locals`, `globals`, or `closure` |

**Returns:** `{ variables: [{ name, value, type, variablesReference }] }`

### `vscode.debug.status` — Check debug session

No parameters. **Returns:** `{ active: boolean, sessionName?: string, sessionType?: string }`

### references/workflows.md

# Common Workflows

## Fix a Type Error

```
1. Find errors
   → vscode.diagnostics.get

2. Understand the type at error location
   → vscode.lang.hover {"path": "src/main.ts", "line": 10, "character": 5}

3. Find where the type is defined
   → vscode.lang.definition {"path": "src/main.ts", "line": 10, "character": 5}

4. Fix the code
   → vscode.file.edit {"path": "src/main.ts", "oldText": "...", "newText": "..."}

5. Verify fix
   → vscode.diagnostics.get

6. Format
   → vscode.code.format {"path": "src/main.ts"}
```

## Safe Cross-File Refactor

```
1. Find all usages
   → vscode.lang.references {"path": "src/main.ts", "line": 10, "character": 5}

2. Rename using language server (safe, cross-file)
   → vscode.lang.rename {"path": "src/main.ts", "line": 10, "character": 5, "newName": "newName"}

3. Check for breakage
   → vscode.diagnostics.get

4. Run tests
   → vscode.test.run

5. Review changes
   → vscode.git.diff

6. Commit
   → vscode.git.stage {"paths": ["src/main.ts", "src/utils.ts"]}
   → vscode.git.commit {"message": "refactor: rename X to Y"}
```

## Delegate Complex Task to Cursor Agent

```
1. Understand current state
   → vscode.workspace.info
   → vscode.git.status

2. Plan first (read-only analysis)
   → vscode.agent.run {"prompt": "Analyze how to add error handling", "mode": "plan"}
   (invokeTimeoutMs: 180000, timeoutMs: 185000)

3. Review plan output, then execute
   → vscode.agent.run {"prompt": "Add try-catch to all API endpoints", "mode": "agent"}
   (invokeTimeoutMs: 300000, timeoutMs: 305000)

4. Review changes
   → vscode.git.diff
   → vscode.diagnostics.get
```

## Explore Unfamiliar Codebase

```
1. Get workspace overview
   → vscode.workspace.info

2. List project structure
   → vscode.dir.list {"recursive": true, "pattern": "**/*.ts"}

3. Read entry point
   → vscode.file.read {"path": "src/index.ts"}

4. Navigate to key types
   → vscode.lang.symbols {"query": "Config"}
   → vscode.lang.definition {"path": "...", "line": ..., "character": ...}

5. Ask Cursor for summary (if available)
   → vscode.agent.run {"prompt": "Explain the architecture of this project", "mode": "ask"}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xiaoyaner0201",
  "slug": "vscode-node",
  "displayName": "VS Code Node",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772087295605,
    "commit": "https://github.com/openclaw/skills/commit/e36af3eb3fc7cb2af16c6aa5ed78c7523c3fca5b"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771129688343,
      "commit": "https://github.com/openclaw/skills/commit/45796cb9c0b70431f55b36e6d203cce1c3f66d60"
    }
  ]
}
```

