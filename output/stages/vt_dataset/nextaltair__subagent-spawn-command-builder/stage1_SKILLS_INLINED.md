---
name: subagent-spawn-command-builder
description: Build sessions_spawn command payloads from JSON profiles. Use when you want reusable subagent profiles (model/thinking/timeout/cleanup/agentId/label) and command-ready JSON without executing spawn.
---

# subagent-spawn-command-builder

Generate `sessions_spawn` payload JSON from profile config.
This skill does not execute `sessions_spawn`; it only builds payload/command JSON.

## Files

- Profile template: `state/spawn-profiles.template.json`
- Active profile config: `state/spawn-profiles.json`
- Builder script: `scripts/build_spawn_payload.mjs`
- Builder log: `state/build-log.jsonl`

## Supported sessions_spawn parameters

- `task` (required)
- `label` (optional)
- `agentId` (optional)
- `model` (optional)
- `thinking` (optional)
- `runTimeoutSeconds` (optional)
- `cleanup` (`keep|delete`, optional)

## Setup

```bash
cp skills/subagent-spawn-command-builder/state/spawn-profiles.template.json \
   skills/subagent-spawn-command-builder/state/spawn-profiles.json
```

Then edit `spawn-profiles.json`.

## Generate payload

```bash
skills/subagent-spawn-command-builder/scripts/build_spawn_payload.mjs \
  --profile heartbeat \
  --task "Analyze recent context and return a compact summary" \
  --label heartbeat-test
```

The script prints JSON directly usable for `sessions_spawn`.

## Merge/priority rule

Value resolution order is:

1. CLI option (`--model`, `--thinking`, etc.)
2. Profile value (`profiles.<name>.*`)
3. Defaults value (`defaults.*`)

`task` always comes from CLI `--task`.

## CLI options

Note: this builder is Node.js (`.mjs`) based. If generated tasks include Python execution steps, write commands with `python3` (not `python`).

- `--profile` (required)
- `--task` (required)
- `--label`
- `--agent-id`
- `--model`
- `--thinking`
- `--run-timeout-seconds`
- `--cleanup keep|delete`

## [Additional Markdown]

### README.md

# subagent-spawn-command-builder

`sessions_spawn` を**実行せず**、コマンド用payload JSONだけを生成するスキルです。

## 作成意図

このスキルは、以下の課題を解消するために作成しました。

- subagent呼び出し時の `model/thinking/timeout/cleanup` を毎回手で書くとミスが増える
- `agents.list` 依存の運用は、single-agent中心の使い方では設定コストが高い
- 実行まで1つのスキルに含めると責務が重くなり、トラブル時の切り分けが難しくなる

そのため、**「実行」と「生成」を分離**し、このスキルは

- プロファイル(JSON)管理
- `sessions_spawn` payload生成

だけに責務を限定しています。

## 目的

- subagent実行パラメータをJSONプロファイルで管理する
- `sessions_spawn` に渡すJSONを安定して生成する
- 実行は呼び出し側に任せる(このスキルは生成専用)

## 対応パラメータ

生成するpayloadは以下を扱います。

- `task` (required)
- `label` (optional)
- `agentId` (optional)
- `model` (optional)
- `thinking` (optional)
- `runTimeoutSeconds` (optional)
- `cleanup` (`keep|delete`, optional)

## ファイル構成

- テンプレート: `state/spawn-profiles.template.json`
- 実運用設定: `state/spawn-profiles.json`
- 生成スクリプト: `scripts/build_spawn_payload.mjs`
- 生成ログ: `state/build-log.jsonl`

## 使い方

### 1) テンプレートをコピー

```bash
cp skills/subagent-spawn-command-builder/state/spawn-profiles.template.json \
   skills/subagent-spawn-command-builder/state/spawn-profiles.json
```

### 2) `spawn-profiles.json` を編集

`model` などを自分の環境に合わせて設定。

### 3) payloadを生成

```bash
skills/subagent-spawn-command-builder/scripts/build_spawn_payload.mjs \
  --profile heartbeat \
  --task "Analyze recent context and return a compact summary" \
  --label heartbeat-test
```

## 値の優先順位

同じ項目が複数場所にある場合、次の順で採用されます。

1. CLI引数(`--model` など)
2. `profiles.<name>.*`
3. `defaults.*`

`task` は必ずCLIの `--task` を使います。

## 注意

- このスキルは payload/command 生成専用です
- `sessions_spawn` の実行はこのスキルの責務外です
- Python実行コマンドをtaskに含める場合は `python3` を使ってください(`python` は環境によって未定義)。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nextaltair",
  "slug": "subagent-spawn-command-builder",
  "displayName": "Subagent Spawn Command Builder",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771029448201,
    "commit": "https://github.com/openclaw/skills/commit/135d7ba5755c710ca2a567a8f0878da76dcb3cfa"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1770905311749,
      "commit": "https://github.com/openclaw/skills/commit/fabb395d847414dd15f659a01eacb4c07e505113"
    }
  ]
}
```

### scripts/build_spawn_payload.mjs

```
#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const ROOT = path.resolve(__dirname, "..");
const STATE_DIR = path.join(ROOT, "state");
const CFG_PATH = path.join(STATE_DIR, "spawn-profiles.json");
const LOG_PATH = path.join(STATE_DIR, "build-log.jsonl");

function usage() {
  console.error(`Build sessions_spawn payload from local JSON profiles\n\n` +
`Usage:\n` +
`  node scripts/build_spawn_payload.mjs --profile <name> --task <text> [options]\n\n` +
`Options:\n` +
`  --profile <name>              profile key in state/spawn-profiles.json (required)\n` +
`  --task <text>                 task text for subagent (required)\n` +
`  --label <text>                sessions_spawn.label\n` +
`  --agent-id <id>               sessions_spawn.agentId\n` +
`  --model <name>                sessions_spawn.model\n` +
`  --thinking <value>            sessions_spawn.thinking\n` +
`  --run-timeout-seconds <int>   sessions_spawn.runTimeoutSeconds\n` +
`  --cleanup <keep|delete>       sessions_spawn.cleanup\n` +
`  -h, --help                    show this help\n`);
}

function parseArgs(argv) {
  const out = {
    profile: "",
    task: "",
    label: "",
    agentId: "",
    model: "",
    thinking: "",
    runTimeoutSeconds: undefined,
    cleanup: "",
  };

  const map = new Map([
    ["--profile", "profile"],
    ["--task", "task"],
    ["--label", "label"],
    ["--agent-id", "agentId"],
    ["--model", "model"],
    ["--thinking", "thinking"],
    ["--run-timeout-seconds", "runTimeoutSeconds"],
    ["--cleanup", "cleanup"],
  ]);

  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "-h" || a === "--help") {
      usage();
      process.exit(0);
    }

    if (!map.has(a)) {
      throw new Error(`Unknown option: ${a}`);
    }

    const key = map.get(a);
    const val = argv[i + 1];
    if (val == null || val.startsWith("--")) {
      throw new Error(`Missing value for ${a}`);
    }
    i += 1;

    if (key === "runTimeoutSeconds") {
      const n = Number.parseInt(val, 10);
      if (!Number.isFinite(n)) throw new Error(`Invalid integer for ${a}: ${val}`);
      out[key] = n;
    } else {
      out[key] = val;
    }
  }

  if (!out.profile) throw new Error("--profile is required");
  if (!out.task) throw new Error("--task is required");
  if (out.cleanup && !["keep", "delete"].includes(out.cleanup)) {
    throw new Error(`--cleanup must be keep|delete, got: ${out.cleanup}`);
  }

  return out;
}

function loadCfg() {
  if (!fs.existsSync(CFG_PATH)) {
    const templatePath = path.join(STATE_DIR, "spawn-profiles.template.json");
    throw new Error(`Missing config: ${CFG_PATH}\nCreate it from template: ${templatePath}`);
  }
  return JSON.parse(fs.readFileSync(CFG_PATH, "utf8"));
}

function pick(cliVal, profile, defaults, key) {
  if (cliVal !== undefined && cliVal !== null && cliVal !== "") return cliVal;
  if (Object.hasOwn(profile, key) && profile[key] !== undefined && profile[key] !== null && profile[key] !== "") return profile[key];
  return defaults[key];
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const cfg = loadCfg();

  const profile = (cfg.profiles || {})[args.profile];
  if (!profile) throw new Error(`Unknown profile: ${args.profile}`);
  const defaults = cfg.defaults || {};

  const payload = { task: args.task };

  const label = pick(args.label, profile, defaults, "label");
  payload.label = (label !== undefined && label !== null && label !== "")
    ? label
    : `${args.profile}-${Math.floor(Date.now() / 1000)}`;

  const agentId = pick(args.agentId, profile, defaults, "agentId");
  if (agentId !== undefined && agentId !== null && agentId !== "") payload.agentId = agentId;

  const model = pick(args.model, profile, defaults, "model");
  if (model !== undefined && model !== null && model !== "" && model !== "<set-by-user>") payload.model = model;

  const thinking = pick(args.thinking, profile, defaults, "thinking");
  if (thinking !== undefined && thinking !== null && thinking !== "") payload.thinking = thinking;

  const rts = pick(args.runTimeoutSeconds, profile, defaults, "runTimeoutSeconds");
  if (rts !== undefined && rts !== null && rts !== "") payload.runTimeoutSeconds = Number.parseInt(String(rts), 10);

  const cleanup = pick(args.cleanup, profile, defaults, "cleanup");
  if (cleanup !== undefined && cleanup !== null && cleanup !== "") payload.cleanup = cleanup;

  fs.mkdirSync(STATE_DIR, { recursive: true });
  const logLine = JSON.stringify({ ts: Math.floor(Date.now() / 1000), profile: args.profile, payload }, null, 0) + "\n";
  fs.appendFileSync(LOG_PATH, logLine, "utf8");

  process.stdout.write(JSON.stringify(payload, null, 2) + "\n");
}

try {
  main();
} catch (err) {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
}
```

### state/spawn-profiles.template.json

```json
{
  "version": 1,
  "defaults": {
    "label": "",
    "agentId": "",
    "model": "",
    "thinking": "",
    "runTimeoutSeconds": 0,
    "cleanup": "keep"
  },
  "profiles": {
    "heartbeat": {
      "label": "heartbeat-default",
      "agentId": "",
      "model": "<set-by-user>",
      "thinking": "low",
      "runTimeoutSeconds": 180,
      "cleanup": "keep"
    },
    "journal": {
      "label": "journal-default",
      "agentId": "",
      "model": "<set-by-user>",
      "thinking": "high",
      "runTimeoutSeconds": 300,
      "cleanup": "keep"
    }
  }
}
```

