---
name: mac-notes-agent
description: |
  Integrate with the macOS Notes app (Apple Notes).
  Supports creating, listing, reading, updating, deleting, and searching notes
  via a simple Node.js CLI that bridges to AppleScript.
version: 1.1.0
author: swancho
license: CC-BY-NC-4.0
repository: https://github.com/swancho/mac-memo-agent
metadata:
  openclaw:
    emoji: "📝"
---

# Mac Notes Agent

## Overview

This skill lets the agent talk to **Apple Notes** on macOS using AppleScript
(via `osascript`). It is implemented as a small Node.js CLI:

```bash
node skills/mac-notes-agent/cli.js <command> [options]
```

> Requires macOS with the built-in **Notes** app and `osascript` available.

All operations target the **default Notes account**. Optionally you can specify
which folder to use.

---

## Commands

### 1) Add a new note

```bash
node skills/mac-notes-agent/cli.js add \
  --title "Meeting notes" \
  --body "First line\nSecond line\nThird line" \
  [--folder "Jarvis"]
```

- `--title` (required): Note title
- `--body` (required): Note body text. Use `\n` for line breaks.
- `--folder` (optional): Folder name. If omitted, uses system default folder. If folder doesn't exist, it will be created.

> Line breaks (`\n`) are converted to `<br>` tags internally for proper rendering in Notes.

**Result (JSON):**

```json
{
  "status": "ok",
  "id": "Jarvis::2026-02-09T08:40:00::Meeting notes",
  "title": "Meeting notes",
  "folder": "Jarvis"
}
```

---

### 2) List notes

```bash
node skills/mac-notes-agent/cli.js list [--folder "Jarvis"] [--limit 50]
```

- Lists notes in the given folder (or all folders if omitted).
- Output is JSON array with `title`, `folder`, `creationDate`, and synthetic `id`.

---

### 3) Read a note (get)

```bash
# By folder + title
node skills/mac-notes-agent/cli.js get \
  --folder "Jarvis" \
  --title "Meeting notes"

# By synthetic id
node skills/mac-notes-agent/cli.js get --id "Jarvis::2026-02-09T08:40:00::Meeting notes"
```

---

### 4) Update a note (replace body)

```bash
node skills/mac-notes-agent/cli.js update \
  --folder "Jarvis" \
  --title "Meeting notes" \
  --body "New content\nReplaces everything"
```

- Replaces the entire body of the matching note.
- Can also use `--id` for identification.

---

### 5) Append to a note

```bash
node skills/mac-notes-agent/cli.js append \
  --folder "Jarvis" \
  --title "Meeting notes" \
  --body "\n---\nAdditional notes here"
```

- Appends new content to the end of the existing note.

---

### 6) Delete a note

```bash
node skills/mac-notes-agent/cli.js delete \
  --folder "Jarvis" \
  --title "Meeting notes"
```

---

### 7) Search notes

```bash
node skills/mac-notes-agent/cli.js search \
  --query "keyword" \
  [--folder "Jarvis"] \
  [--limit 20]
```

- Searches note titles and bodies for the keyword.

---

## Identification Model

Apple Notes doesn't expose stable IDs. This CLI uses:

- Primary key: `(folderName, title)`
- Synthetic ID: `folderName::creationDate::title`

When multiple notes share the same title, the CLI operates on the most recently created one.

---

## Environment

- **macOS only**: Uses AppleScript via `osascript`
- **No npm dependencies**: Uses only Node.js built-ins (`child_process`)

## [Additional Markdown]

### README.md

# mac-notes-agent

macOS **Apple Notes** 앱과 연동하는 OpenClaw 스킬입니다.

- Apple Notes에 **노트를 생성/조회/수정/삭제/검색**할 수 있습니다.
- 내부 구현은 `osascript`(AppleScript)를 통해 Notes 앱을 제어하는 **Node.js CLI**입니다.

## 파일 구조

```text
mac-notes-agent/
├─ README.md       # 이 파일
├─ SKILL.md        # OpenClaw 스킬 메타데이터 + 사용법
├─ LICENSE         # CC-BY-NC-4.0
└─ cli.js          # Node.js CLI, AppleScript 브리지
```

## 설치 / 전제 조건

- macOS (Notes 앱 설치되어 있어야 함)
- Node.js (OpenClaw와 동일 환경)
- `osascript` 명령이 사용 가능해야 함 (기본 macOS 포함)

별도 npm 의존성 없음. Node.js 내장 `child_process`만 사용.

## 사용법

```bash
node cli.js <command> [options]
```

### 주요 명령

#### 1) 노트 추가 (add)

```bash
node cli.js add \
  --title "오늘 회의 메모" \
  --body "첫 줄\n둘째 줄\n셋째 줄" \
  --folder "Jarvis"
```

- `--title` (필수): 노트 제목
- `--body` (필수): 노트 본문. `\n`으로 줄바꿈.
- `--folder` (선택): Notes 폴더 이름. 없으면 기본 폴더 사용.

#### 2) 노트 목록 (list)

```bash
node cli.js list --folder "Jarvis"
```

#### 3) 노트 읽기 (get)

```bash
node cli.js get --folder "Jarvis" --title "회의 메모"
```

#### 4) 노트 수정 (update)

```bash
node cli.js update \
  --folder "Jarvis" \
  --title "회의 메모" \
  --body "새로운 내용으로 전체 교체"
```

#### 5) 노트에 내용 덧붙이기 (append)

```bash
node cli.js append \
  --folder "Jarvis" \
  --title "회의 메모" \
  --body "\n---\n추가 메모"
```

#### 6) 노트 삭제 (delete)

```bash
node cli.js delete --folder "Jarvis" --title "회의 메모"
```

#### 7) 검색 (search)

```bash
node cli.js search --query "키워드" --folder "Jarvis"
```

---

# mac-notes-agent (English)

OpenClaw skill that integrates with the macOS **Apple Notes** app.

- Create / list / read / update / append / delete / search notes in Apple Notes.
- Implemented as a **Node.js CLI** that talks to Notes via `osascript` (AppleScript).

## Requirements

- macOS with the built-in Notes app
- Node.js
- `osascript` available on PATH (default on macOS)

No external npm dependencies. Uses only Node.js built-in `child_process`.

## Usage

```bash
node cli.js <command> [options]
```

### Core commands

#### 1) Add note

```bash
node cli.js add \
  --title "Meeting notes" \
  --body "First line\nSecond line\nThird line" \
  --folder "Jarvis"
```

- `--title` (required): Note title
- `--body` (required): Note body. Use `\n` for line breaks.
- `--folder` (optional): Notes folder name.

#### 2) List notes

```bash
node cli.js list --folder "Jarvis"
```

#### 3) Get note

```bash
node cli.js get --folder "Jarvis" --title "Meeting notes"
```

#### 4) Update note

```bash
node cli.js update \
  --folder "Jarvis" \
  --title "Meeting notes" \
  --body "New full body"
```

#### 5) Append to note

```bash
node cli.js append \
  --folder "Jarvis" \
  --title "Meeting notes" \
  --body "\n---\nAdditional notes"
```

#### 6) Delete note

```bash
node cli.js delete --folder "Jarvis" --title "Meeting notes"
```

#### 7) Search notes

```bash
node cli.js search --query "keyword" --folder "Jarvis"
```

## License

CC-BY-NC-4.0


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "swancho",
  "slug": "mac-notes-agent",
  "displayName": "Mac Notes Agent",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770597530247,
    "commit": "https://github.com/openclaw/skills/commit/58a266e777efeba21bf1f298e15000c19e6ffa62"
  },
  "history": []
}
```

### cli.js

```javascript
#!/usr/bin/env node

// Mac Notes Agent CLI
// Node.js bridge to Apple Notes via AppleScript (osascript)
// Supports: add, list, get, update, append, delete, search

const { execFileSync } = require('child_process');

function runOsascript(script) {
  try {
    const result = execFileSync('osascript', ['-e', script], {
      encoding: 'utf8',
      maxBuffer: 10 * 1024 * 1024,
    });
    return result.trim();
  } catch (err) {
    const msg = err.stderr ? err.stderr.toString() : err.message;
    console.error(JSON.stringify({ status: 'error', error: msg }));
    process.exit(1);
  }
}

function jsonOut(obj) {
  process.stdout.write(JSON.stringify(obj, null, 2) + '\n');
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const key = a.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith('--')) {
        args[key] = next;
        i++;
      } else {
        args[key] = true;
      }
    } else {
      args._.push(a);
    }
  }
  return args;
}

function requireArg(args, name) {
  if (!args[name]) {
    console.error(JSON.stringify({ status: 'error', error: `Missing required argument --${name}` }));
    process.exit(1);
  }
}

function esc(str) {
  return String(str).replace(/\\/g, '\\\\').replace(/"/g, '\\"');
}

// AppleScript helpers

function scriptEnsureFolder(folderName) {
  return `
    tell application "Notes"
      set defaultAcc to default account
      set targetFolder to folder "${esc(folderName)}" of defaultAcc
    end tell
  `;
}

function scriptEnsureFolderCreate(folderName) {
  return `
    tell application "Notes"
      set defaultAcc to default account
      set folderNames to name of folders of defaultAcc
      if folderNames does not contain "${esc(folderName)}" then
        make new folder at defaultAcc with properties {name:"${esc(folderName)}"}
      end if
      set targetFolder to folder "${esc(folderName)}" of defaultAcc
    end tell
  `;
}

function commandAdd(args) {
  requireArg(args, 'title');
  requireArg(args, 'body');
  const title = esc(args.title);
  const rawBody = args.body;
  // Interpret literal "\\n" sequences as real newlines, then render as simple HTML
  const normalized = String(rawBody).replace(/\\n/g, '\n');
  const htmlBody = `<div>${normalized.replace(/\r?\n/g, '<br>')}</div>`;
  const body = esc(htmlBody);
  const folder = args.folder ? esc(args.folder) : null;

  const script = folder
    ? `
      tell application "Notes"
        set defaultAcc to default account
        set folderNames to name of folders of defaultAcc
        if folderNames does not contain "${folder}" then
          make new folder at defaultAcc with properties {name:"${folder}"}
        end if
        set targetFolder to folder "${folder}" of defaultAcc
        set newNote to make new note at targetFolder with properties {name:"${title}", body:"${body}"}
        set cDate to creation date of newNote as string
      end tell
      return cDate
    `
    : `
      tell application "Notes"
        set defaultAcc to default account
        set newNote to make new note at defaultAcc with properties {name:"${title}", body:"${body}"}
        set cDate to creation date of newNote as string
      end tell
      return cDate
    `;

  const creationDateStr = runOsascript(script);
  const id = `${folder || 'default'}::${creationDateStr}::${args.title}`;
  jsonOut({ status: 'ok', id, title: args.title, folder: args.folder || 'default', creationDate: creationDateStr });
}

function commandList(args) {
  const folder = args.folder ? esc(args.folder) : null;
  const limit = args.limit ? parseInt(args.limit, 10) : 100;

  const script = folder
    ? `
      set output to ""
      tell application "Notes"
        set defaultAcc to default account
        set targetFolder to folder "${folder}" of defaultAcc
        set noteList to notes of targetFolder
        repeat with n in noteList
          set t to name of n
          set cDate to creation date of n as string
          set output to output & "${folder}||" & cDate & "||" & t & linefeed
        end repeat
      end tell
      return output
    `
    : `
      set output to ""
      tell application "Notes"
        set defaultAcc to default account
        set allFolders to folders of defaultAcc
        repeat with f in allFolders
          set fname to name of f
          set noteList to notes of f
          repeat with n in noteList
            set t to name of n
            set cDate to creation date of n as string
            set output to output & fname & "||" & cDate & "||" & t & linefeed
          end repeat
        end repeat
      end tell
      return output
    `;

  const raw = runOsascript(script);
  const lines = raw.split(/\r?\n/).filter(Boolean);
  const notes = lines.slice(0, limit).map((line) => {
    const [folderName, cDate, title] = line.split('||');
    return {
      id: `${folderName || 'default'}::${cDate}::${title}`,
      folder: folderName || 'default',
      title,
      creationDate: cDate,
    };
  });
  jsonOut(notes);
}

function scriptFindNoteByFolderTitle(folderName, title) {
  return `
    tell application "Notes"
      set defaultAcc to default account
      set targetFolder to folder "${esc(folderName)}" of defaultAcc
      set noteList to notes of targetFolder
      repeat with n in noteList
        if (name of n) is equal to "${esc(title)}" then
          return {n, creation date of n as string}
        end if
      end repeat
    end tell
    return {missing}
  `;
}

function commandGet(args) {
  if (!args.id && !(args.folder && args.title)) {
    console.error(
      JSON.stringify({
        status: 'error',
        error: 'Provide either --id or (--folder and --title) to locate a note',
      }),
    );
    process.exit(1);
  }

  let folderName, title;
  if (args.id) {
    const parts = String(args.id).split('::');
    folderName = parts[0];
    title = parts.slice(2).join('::');
  } else {
    folderName = args.folder;
    title = args.title;
  }

  const script = `
    tell application "Notes"
      set defaultAcc to default account
      set targetFolder to folder "${esc(folderName)}" of defaultAcc
      set noteList to notes of targetFolder
      repeat with n in noteList
        if (name of n) is equal to "${esc(title)}" then
          set cDate to creation date of n as string
          set theBody to body of n as string
          return cDate & "||" & theBody
        end if
      end repeat
    end tell
    return ""
  `;

  const raw = runOsascript(script);
  if (!raw) {
    jsonOut({ status: 'not_found', folder: folderName, title });
    return;
  }
  const [cDate, body] = raw.split('||');
  jsonOut({
    status: 'ok',
    folder: folderName,
    title,
    creationDate: cDate,
    body,
  });
}

function commandUpdateOrAppend(args, mode) {
  if (!args.id && !(args.folder && args.title)) {
    console.error(
      JSON.stringify({
        status: 'error',
        error: 'Provide either --id or (--folder and --title) to locate a note',
      }),
    );
    process.exit(1);
  }
  requireArg(args, 'body');

  let folderName, title;
  if (args.id) {
    const parts = String(args.id).split('::');
    folderName = parts[0];
    title = parts.slice(2).join('::');
  } else {
    folderName = args.folder;
    title = args.title;
  }

  const rawBody = args.body;
  // Interpret literal "\\n" sequences as real newlines, then render as simple HTML
  const normalized = String(rawBody).replace(/\\n/g, '\n');
  const newBody = esc(`<div>${normalized.replace(/\r?\n/g, '<br>')}</div>`);

  const script = mode === 'append'
    ? `
      tell application "Notes"
        set defaultAcc to default account
        set targetFolder to folder "${esc(folderName)}" of defaultAcc
        set noteList to notes of targetFolder
        repeat with n in noteList
          if (name of n) is equal to "${esc(title)}" then
            set oldBody to body of n as string
            set body of n to oldBody & "${newBody}"
            return "ok"
          end if
        end repeat
      end tell
      return "not_found"
    `
    : `
      tell application "Notes"
        set defaultAcc to default account
        set targetFolder to folder "${esc(folderName)}" of defaultAcc
        set noteList to notes of targetFolder
        repeat with n in noteList
          if (name of n) is equal to "${esc(title)}" then
            set body of n to "${newBody}"
            return "ok"
          end if
        end repeat
      end tell
      return "not_found"
    `;

  const result = runOsascript(script);
  if (result === 'ok') {
    jsonOut({ status: 'ok', folder: folderName, title, mode });
  } else {
    jsonOut({ status: 'not_found', folder: folderName, title });
  }
}

function commandDelete(args) {
  if (!args.id && !(args.folder && args.title)) {
    console.error(
      JSON.stringify({
        status: 'error',
        error: 'Provide either --id or (--folder and --title) to locate a note',
      }),
    );
    process.exit(1);
  }

  let folderName, title;
  if (args.id) {
    const parts = String(args.id).split('::');
    folderName = parts[0];
    title = parts.slice(2).join('::');
  } else {
    folderName = args.folder;
    title = args.title;
  }

  const script = `
    tell application "Notes"
      set defaultAcc to default account
      set targetFolder to folder "${esc(folderName)}" of defaultAcc
      set noteList to notes of targetFolder
      repeat with n in noteList
        if (name of n) is equal to "${esc(title)}" then
          delete n
          return "ok"
        end if
      end repeat
    end tell
    return "not_found"
  `;

  const result = runOsascript(script);
  if (result === 'ok') {
    jsonOut({ status: 'ok', deleted: { folder: folderName, title } });
  } else {
    jsonOut({ status: 'not_found', folder: folderName, title });
  }
}

function commandSearch(args) {
  requireArg(args, 'query');
  const query = args.query.toLowerCase();
  const folder = args.folder ? esc(args.folder) : null;
  const limit = args.limit ? parseInt(args.limit, 10) : 50;

  const script = folder
    ? `
      set output to ""
      tell application "Notes"
        set defaultAcc to default account
        set targetFolder to folder "${folder}" of defaultAcc
        set noteList to notes of targetFolder
        repeat with n in noteList
          set t to name of n
          set cDate to creation date of n as string
          set b to body of n as string
          set output to output & "${folder}||" & cDate & "||" & t & "||" & b & linefeed
        end repeat
      end tell
      return output
    `
    : `
      set output to ""
      tell application "Notes"
        set defaultAcc to default account
        set allFolders to folders of defaultAcc
        repeat with f in allFolders
          set fname to name of f
          set noteList to notes of f
          repeat with n in noteList
            set t to name of n
            set cDate to creation date of n as string
            set b to body of n as string
            set output to output & fname & "||" & cDate & "||" & t & "||" & b & linefeed
          end repeat
        end repeat
      end tell
      return output
    `;

  const raw = runOsascript(script);
  const lines = raw.split(/\r?\n/).filter(Boolean);
  const results = [];

  for (const line of lines) {
    if (results.length >= limit) break;
    const [folderName, cDate, title, body] = line.split('||');
    const hay = (title + '\n' + body).toLowerCase();
    if (hay.includes(query)) {
      results.push({
        id: `${folderName || 'default'}::${cDate}::${title}`,
        folder: folderName || 'default',
        title,
        creationDate: cDate,
        snippet: body ? body.slice(0, 200) : '',
      });
    }
  }

  jsonOut(results);
}

function main() {
  const args = parseArgs(process.argv);
  const [command] = args._;

  switch (command) {
    case 'add':
      return commandAdd(args);
    case 'list':
      return commandList(args);
    case 'get':
      return commandGet(args);
    case 'update':
      return commandUpdateOrAppend(args, 'update');
    case 'append':
      return commandUpdateOrAppend(args, 'append');
    case 'delete':
      return commandDelete(args);
    case 'search':
      return commandSearch(args);
    default:
      console.error(
        JSON.stringify({
          status: 'error',
          error:
            'Usage: node cli.js <add|list|get|update|append|delete|search> [--folder F] [--title T] [--body B]',
        }),
      );
      process.exit(1);
  }
}

if (require.main === module) {
  main();
}
```

