---
name: soul-pack
description: Export and import SOUL packages for OpenClaw agents. Use when creating a reusable persona package (SOUL.md + preview.md + manifest.json), installing a soul package into a new/existing agent workspace, or batch listing local soul packages for a Soul marketplace workflow.
---

# Soul Pack

Use bundled scripts for deterministic behavior.

## Export soul package

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/export-soul.sh \
  --workspace /Users/feifei/.openclaw/workspace \
  --out /Users/feifei/projects/soul-packages \
  --name edith-soul
```

## Import soul package + create agent

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/import-soul.sh \
  --package /Users/feifei/projects/soul-packages/edith-soul.tar.gz \
  --agent my-soul \
  --workspace /Users/feifei/projects/agents/my-soul
```

## List local soul packages

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/list-souls.sh \
  --dir /Users/feifei/projects/soul-packages
```

## Notes
- `manifest.json` is validated against `schema/manifest.schema.v0.1.json`.
- Import does not overwrite existing SOUL.md unless `--force` is provided.
- Agent registration uses `openclaw agents add` (or reuses existing agent id).

## [Additional Markdown]

### README.md

# soul-pack

一组用于 **导出/导入 SOUL 包** 并自动创建 OpenClaw agent 的脚本与 Skill 骨架。

## 目录结构

```text
soul-pack-skill/
├─ SKILL.md
├─ README.md
├─ schema/
│  └─ manifest.schema.v0.1.json
└─ scripts/
   ├─ export-soul.sh
   ├─ import-soul.sh
   └─ list-souls.sh
```

## 功能

- `export-soul.sh`：从 workspace 导出 `SOUL.md` 为标准包目录 + `.tar.gz`
- `import-soul.sh`：导入 soul 包到新/已有 workspace，并自动 `openclaw agents add`
- `list-souls.sh`：列出本地 soul 包与 manifest

## 快速开始

### 1) 导出 soul 包

```bash
bash scripts/export-soul.sh \
  --workspace /Users/feifei/.openclaw/workspace \
  --out /Users/feifei/projects/soul-packages \
  --name edith-soul
```

输出：
- `/Users/feifei/projects/soul-packages/edith-soul/`
- `/Users/feifei/projects/soul-packages/edith-soul.tar.gz`

### 2) 导入 soul 包并创建 agent

```bash
bash scripts/import-soul.sh \
  --package /Users/feifei/projects/soul-packages/edith-soul.tar.gz \
  --agent my-soul \
  --workspace /Users/feifei/projects/agents/my-soul
```

可选：
- `--force`：允许覆盖已存在的 `SOUL.md`

### 3) 列出本地 soul 包

```bash
bash scripts/list-souls.sh --dir /Users/feifei/projects/soul-packages
```

## 包规范

导出包结构：

```text
my-soul-package/
├─ SOUL.md
├─ preview.md
└─ manifest.json
```

`manifest.json` 最小字段：

- `name`
- `version`（`x.y.z`）
- `createdAt`（ISO 时间）
- `files`（必须包含 `SOUL.md`, `preview.md`, `manifest.json`）

校验 schema：`schema/manifest.schema.v0.1.json`

## 依赖

- bash
- python3（用于 manifest 基础校验）
- openclaw CLI（用于 `openclaw agents add`）

## 注意事项

- 默认不覆盖已有 `SOUL.md`，防止误操作
- 请勿在包内放 API Key / token
- 建议先在测试 agent 上验证导入效果


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gyliiiiii",
  "slug": "soul-pack",
  "displayName": "Soul Pack",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771049863564,
    "commit": "https://github.com/openclaw/skills/commit/0c4809b9bf4c43bb93e7e963d43e44b1e3f782fc"
  },
  "history": []
}
```

### schema/manifest.schema.v0.1.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Soul Package Manifest v0.1",
  "type": "object",
  "required": ["name", "version", "createdAt", "files"],
  "properties": {
    "name": { "type": "string", "minLength": 1 },
    "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
    "description": { "type": "string" },
    "createdAt": { "type": "string", "format": "date-time" },
    "sourceWorkspace": { "type": "string" },
    "files": {
      "type": "array",
      "items": { "type": "string" },
      "allOf": [
        { "contains": { "const": "SOUL.md" } },
        { "contains": { "const": "preview.md" } },
        { "contains": { "const": "manifest.json" } }
      ]
    }
  },
  "additionalProperties": true
}
```

### scripts/export-soul.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

WS=""
OUT=""
NAME="soul-$(date +%Y%m%d-%H%M%S)"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --workspace) WS="$2"; shift 2 ;;
    --out) OUT="$2"; shift 2 ;;
    --name) NAME="$2"; shift 2 ;;
    *) echo "Unknown arg: $1"; exit 1 ;;
  esac
done

[[ -n "$WS" && -n "$OUT" ]] || { echo "Usage: export-soul.sh --workspace <path> --out <dir> [--name <pkg>]"; exit 1; }
[[ -f "$WS/SOUL.md" ]] || { echo "SOUL.md not found in workspace: $WS"; exit 1; }

PKG_DIR="$OUT/$NAME"
mkdir -p "$PKG_DIR"
cp "$WS/SOUL.md" "$PKG_DIR/SOUL.md"

cat > "$PKG_DIR/preview.md" <<EOF
# ${NAME}
- Exported from: ${WS}
- Persona source: SOUL.md
EOF

cat > "$PKG_DIR/manifest.json" <<EOF
{
  "name": "${NAME}",
  "version": "0.1.0",
  "description": "Soul package exported from OpenClaw workspace",
  "createdAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "sourceWorkspace": "${WS}",
  "files": ["SOUL.md", "preview.md", "manifest.json"]
}
EOF

( cd "$OUT" && tar -czf "${NAME}.tar.gz" "$NAME" )

echo "OK"
echo "DIR: $PKG_DIR"
echo "TAR: $OUT/${NAME}.tar.gz"
```

### scripts/import-soul.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PKG=""
AGENT=""
WS=""
FORCE="0"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --package) PKG="$2"; shift 2 ;;
    --agent) AGENT="$2"; shift 2 ;;
    --workspace) WS="$2"; shift 2 ;;
    --force) FORCE="1"; shift 1 ;;
    *) echo "Unknown arg: $1"; exit 1 ;;
  esac
done

[[ -n "$PKG" && -n "$AGENT" && -n "$WS" ]] || {
  echo "Usage: import-soul.sh --package <tar.gz|dir> --agent <id> --workspace <path> [--force]"
  exit 1
}

TMP=$(mktemp -d)
cleanup(){ rm -rf "$TMP"; }
trap cleanup EXIT

SRC="$TMP/pkg"
mkdir -p "$SRC"

if [[ -d "$PKG" ]]; then
  cp -R "$PKG"/* "$SRC"/
else
  tar -xzf "$PKG" -C "$SRC" --strip-components=1
fi

[[ -f "$SRC/manifest.json" && -f "$SRC/SOUL.md" ]] || { echo "Invalid package: missing manifest.json or SOUL.md"; exit 1; }

python3 - <<'PY' "$SRC/manifest.json"
import json,sys
p=sys.argv[1]
obj=json.load(open(p))
req=['name','version','createdAt','files']
for k in req:
    assert k in obj, f'missing field: {k}'
files=set(obj.get('files',[]))
for need in ['SOUL.md','preview.md','manifest.json']:
    assert need in files, f'missing in files[]: {need}'
print('manifest: ok')
PY

mkdir -p "$WS"
if [[ -f "$WS/SOUL.md" && "$FORCE" != "1" ]]; then
  echo "Refusing to overwrite existing $WS/SOUL.md (use --force)"
  exit 1
fi

cp "$SRC/SOUL.md" "$WS/SOUL.md"
[[ -f "$SRC/preview.md" ]] && cp "$SRC/preview.md" "$WS/preview.md" || true
cp "$SRC/manifest.json" "$WS/soul-manifest.json"

# Add agent if not exists
if openclaw agents list | grep -q "\b$AGENT\b"; then
  echo "Agent exists: $AGENT"
else
  openclaw agents add "$AGENT" --workspace "$WS"
fi

echo "OK"
echo "AGENT: $AGENT"
echo "WORKSPACE: $WS"
```

### scripts/list-souls.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

DIR="${1:-}"
if [[ "$DIR" == "--dir" ]]; then
  DIR="${2:-}"
fi
[[ -n "$DIR" ]] || { echo "Usage: list-souls.sh --dir <path>"; exit 1; }
[[ -d "$DIR" ]] || { echo "Not found: $DIR"; exit 1; }

find "$DIR" -maxdepth 2 \( -name manifest.json -o -name '*.tar.gz' \) | sort
```

