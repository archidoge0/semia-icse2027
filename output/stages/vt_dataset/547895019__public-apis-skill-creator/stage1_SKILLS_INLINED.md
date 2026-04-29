---
name: public-apis-skill-creator
description: 公共API/免费API SKILL生成器：从 public-apis/public-apis 自动检索免费 API，按功能推荐并给出最小可用调用示例（curl/Python/JS），并可自动生成自定义名称的 API skill。用户提到“公共API”“免费API”“public APIs”“找接口/找API”“生成API skill”时触发。
---

# public-apis-skill-creator

## 能力
- 按功能关键词搜索 public-apis 仓库里的免费 API
- 输出 API 的认证要求、HTTPS、CORS、文档链接
- 自动生成最小可用示例（curl / Python / JavaScript）
- 自动生成“公共API/免费API”对应的 skill 包（名称可自定义）
- 查看并打印 public-apis 全量 API 列表（支持 --top / --json）

## 用法

### 1) 按功能找 API
```bash
bash {baseDir}/scripts/search_api.sh "weather forecast"
```

### 2) 自动推荐 + 生成调用模板（一步到位）
```bash
bash {baseDir}/scripts/solve_task.sh "weather api"
# 指定用推荐列表第 2 个 API
bash {baseDir}/scripts/solve_task.sh "weather api" --pick 2
# 可选：尝试对选中 API 做一次 GET 探测
bash {baseDir}/scripts/solve_task.sh "weather api" --pick 2 --try
```

### 3) 自动生成对应 skill（支持自定义名称）
```bash
bash {baseDir}/scripts/solve_task.sh "weather api" \
  --pick 2 \
  --make-skill \
  --skill-name weather-api-skill
```
会在 `skills/<skill-name>/` 下生成可直接使用的 skill 骨架。

### 4) 手动生成调用模板
```bash
bash {baseDir}/scripts/gen_usage.sh \
  --name "Open-Meteo" \
  --url "https://api.open-meteo.com/v1/forecast?latitude=39.9&longitude=116.4&hourly=temperature_2m" \
  --auth "No"
```

### 5) 打印 public-apis 全部列表
```bash
bash {baseDir}/scripts/list_all_apis.sh
# 只看前 50 条
bash {baseDir}/scripts/list_all_apis.sh --top 50
# JSON 输出
bash {baseDir}/scripts/list_all_apis.sh --json
```

## 典型请求示例
- "帮我找免费天气 API 并给 Python 示例"
- "找一个免费汇率 API，要求 HTTPS 且无需 key"
- "我想做新闻聚合，推荐 3 个 API 并比较"
- "基于公共API生成一个新免费天气 skill，名称叫 weather-free"

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "547895019",
  "slug": "public-apis-skill-creator",
  "displayName": "Public APIs Skill Creator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771166504800,
    "commit": "https://github.com/openclaw/skills/commit/670ec0013d2d63ae03b40a426f14ff3f51913280"
  },
  "history": []
}
```

### scripts/create_skill.sh

```shell
#!/usr/bin/env bash
# 根据选定 API 生成可直接使用的 skill 包骨架
# Usage:
#   create_skill.sh --skill-name weather-api --api-name "Open-Meteo" --api-url "https://..." --auth "No" [--desc "..."]

set -euo pipefail

SKILL_NAME=""
API_NAME=""
API_URL=""
AUTH="No"
DESC=""
OUT_DIR="/root/.openclaw/workspace/skills"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --skill-name) SKILL_NAME="$2"; shift 2 ;;
    --api-name) API_NAME="$2"; shift 2 ;;
    --api-url) API_URL="$2"; shift 2 ;;
    --auth) AUTH="$2"; shift 2 ;;
    --desc) DESC="$2"; shift 2 ;;
    --out-dir) OUT_DIR="$2"; shift 2 ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done

if [[ -z "$SKILL_NAME" || -z "$API_NAME" || -z "$API_URL" ]]; then
  echo "Usage: create_skill.sh --skill-name <name> --api-name <api> --api-url <url> [--auth No|apiKey|OAuth] [--desc text] [--out-dir dir]"
  exit 2
fi

# 规范化 skill 名称
SKILL_NAME=$(echo "$SKILL_NAME" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]/-/g; s/-\+/-/g; s/^-//; s/-$//')
TARGET="$OUT_DIR/$SKILL_NAME"
mkdir -p "$TARGET/scripts"

if [[ -z "$DESC" ]]; then
  DESC="Use ${API_NAME} API for data fetching and automation tasks."
fi

cat > "$TARGET/SKILL.md" <<EOF
---
name: $SKILL_NAME
description: $DESC
---

# $SKILL_NAME

## API
- Name: $API_NAME
- URL: $API_URL
- Auth: $AUTH

## Quick start

\
\
\

a) Curl:
\
\
\

bash {baseDir}/scripts/call.sh
\
\
\

b) Python example:
\
\
\

bash {baseDir}/scripts/python_example.sh
\
\
\

## Notes
- Replace auth token/key as needed.
- Update endpoint params for your task.
EOF

# call.sh
if [[ "$AUTH" == "No" ]]; then
  cat > "$TARGET/scripts/call.sh" <<EOF
#!/usr/bin/env bash
set -euo pipefail
curl -s "$API_URL"
EOF

  cat > "$TARGET/scripts/python_example.sh" <<EOF
#!/usr/bin/env bash
python3 - <<'PY'
import requests
r = requests.get("$API_URL", timeout=20)
print(r.status_code)
print(r.text[:1000])
PY
EOF
else
  cat > "$TARGET/scripts/call.sh" <<EOF
#!/usr/bin/env bash
set -euo pipefail
: "\\${API_TOKEN:?Please set API_TOKEN}"
curl -s "$API_URL" \\
  -H "Authorization: Bearer \\$API_TOKEN"
EOF

  cat > "$TARGET/scripts/python_example.sh" <<EOF
#!/usr/bin/env bash
python3 - <<'PY'
import os, requests
token = os.environ.get("API_TOKEN")
if not token:
    raise SystemExit("Please set API_TOKEN")
r = requests.get("$API_URL", headers={"Authorization": f"Bearer {token}"}, timeout=20)
print(r.status_code)
print(r.text[:1000])
PY
EOF
fi

chmod +x "$TARGET/scripts/call.sh" "$TARGET/scripts/python_example.sh"

echo "✅ Skill created: $TARGET"
echo "Next: customize SKILL.md description and publish if needed."
```

### scripts/gen_usage.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

NAME=""
URL=""
AUTH="No"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --name) NAME="$2"; shift 2 ;;
    --url) URL="$2"; shift 2 ;;
    --auth) AUTH="$2"; shift 2 ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done

if [[ -z "$NAME" || -z "$URL" ]]; then
  echo "Usage: gen_usage.sh --name <API_NAME> --url <API_URL> [--auth No|apiKey|OAuth]"
  exit 2
fi

echo "# $NAME 使用示例"
echo
echo "## curl"
if [[ "$AUTH" == "No" ]]; then
  cat <<EOF
curl -s "$URL"
EOF
else
  cat <<EOF
curl -s "$URL" \\
  -H "Authorization: Bearer <YOUR_TOKEN>"
EOF
fi

echo
echo "## Python"
if [[ "$AUTH" == "No" ]]; then
  cat <<EOF
import requests
r = requests.get("$URL", timeout=20)
print(r.status_code)
print(r.text[:500])
EOF
else
  cat <<EOF
import requests
headers = {"Authorization": "Bearer <YOUR_TOKEN>"}
r = requests.get("$URL", headers=headers, timeout=20)
print(r.status_code)
print(r.text[:500])
EOF
fi

echo
echo "## JavaScript (fetch)"
if [[ "$AUTH" == "No" ]]; then
  cat <<EOF
const res = await fetch("$URL");
const text = await res.text();
console.log(res.status, text.slice(0, 500));
EOF
else
  cat <<EOF
const res = await fetch("$URL", {
  headers: { Authorization: "Bearer <YOUR_TOKEN>" }
});
const text = await res.text();
console.log(res.status, text.slice(0, 500));
EOF
fi
```

### scripts/list_all_apis.sh

```shell
#!/usr/bin/env bash
# 打印 public-apis 全量列表（可选导出 JSON）
# Usage:
#   list_all_apis.sh
#   list_all_apis.sh --json
#   list_all_apis.sh --top 50

set -euo pipefail

CACHE_DIR="${HOME}/.cache/public-apis-helper"
CACHE_FILE="${CACHE_DIR}/apis.json"
CACHE_TTL=86400
TOP=0
JSON_OUT=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --top) TOP="$2"; shift 2 ;;
    --json) JSON_OUT=1; shift ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done

mkdir -p "$CACHE_DIR"

update_cache() {
  curl -s "https://api.github.com/repos/public-apis/public-apis/contents/README.md" | \
    python3 - "$CACHE_FILE" <<'PY'
import sys, json, base64, re
out = sys.argv[1]
data = json.load(sys.stdin)
content = base64.b64decode(data['content']).decode('utf-8', errors='ignore')

apis = []
category = ''
for raw in content.splitlines():
    line = raw.strip()
    if line.startswith('### '):
        category = line[4:].strip()
        continue
    if not line.startswith('|') or '---' in line or ('API' in line and 'Description' in line):
        continue
    parts = [p.strip() for p in line.split('|')[1:-1]]
    if len(parts) < 6:
        continue
    m = re.search(r'\[(.*?)\]\((.*?)\)', parts[0])
    if m:
        name, link = m.group(1), m.group(2)
    else:
        name, link = parts[0], ''
    apis.append({
        'name': name,
        'description': parts[1],
        'auth': parts[2],
        'https': parts[3],
        'cors': parts[4],
        'link': link,
        'category': category,
    })

with open(out, 'w', encoding='utf-8') as f:
    json.dump(apis, f, ensure_ascii=False, indent=2)
PY
}

if [[ ! -f "$CACHE_FILE" ]] || [[ $(( $(date +%s) - $(stat -c %Y "$CACHE_FILE" 2>/dev/null || echo 0) )) -gt $CACHE_TTL ]]; then
  update_cache
fi

python3 - "$CACHE_FILE" "$TOP" "$JSON_OUT" <<'PY'
import sys, json
cache, top, json_out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
with open(cache, 'r', encoding='utf-8') as f:
    apis = json.load(f)

if top > 0:
    apis = apis[:top]

if json_out:
    print(json.dumps(apis, ensure_ascii=False, indent=2))
    raise SystemExit(0)

print(f"📚 public-apis 总数: {len(apis)}\n")
for i, a in enumerate(apis, 1):
    print(f"{i}. {a['name']}")
    print(f"   📁 {a['category']} | 🔐 {a['auth']} | 🔒 HTTPS:{a['https']} | 🌐 CORS:{a['cors']}")
    if a.get('link'):
        print(f"   🔗 {a['link']}")
PY
```

### scripts/search_api.sh

```shell
#!/usr/bin/env bash
# Usage:
#   search_api.sh "weather"
#   search_api.sh "weather" --top 5 --json

set -euo pipefail

CACHE_DIR="${HOME}/.cache/public-apis-helper"
CACHE_FILE="${CACHE_DIR}/apis.json"
CACHE_TTL=86400
TOP=10
JSON_OUT=0

QUERY="${1:-}"
shift || true

while [[ $# -gt 0 ]]; do
  case "$1" in
    --top) TOP="$2"; shift 2 ;;
    --json) JSON_OUT=1; shift ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done

if [[ -z "$QUERY" ]]; then
  echo "Usage: search_api.sh <query> [--top N] [--json]"
  exit 1
fi

mkdir -p "$CACHE_DIR"

update_cache() {
  echo "[INFO] 正在更新 API 列表缓存..." >&2
  curl -s "https://api.github.com/repos/public-apis/public-apis/contents/README.md" | \
    python3 - "$CACHE_FILE" <<'PY'
import sys, json, base64, re
out = sys.argv[1]
data = json.load(sys.stdin)
content = base64.b64decode(data['content']).decode('utf-8', errors='ignore')

apis = []
category = ''
for raw in content.splitlines():
    line = raw.strip()
    if line.startswith('### '):
        category = line[4:].strip()
        continue
    if not line.startswith('|') or '---' in line or 'API' in line and 'Description' in line:
        continue

    parts = [p.strip() for p in line.split('|')[1:-1]]
    if len(parts) < 6:
        continue

    def md_link_text(s):
        m = re.search(r'\[(.*?)\]\((.*?)\)', s)
        if m:
            return m.group(1), m.group(2)
        return s, ''

    name, link = md_link_text(parts[0])
    apis.append({
        'name': name,
        'description': parts[1],
        'auth': parts[2],
        'https': parts[3],
        'cors': parts[4],
        'link': link,
        'category': category,
    })

with open(out, 'w', encoding='utf-8') as f:
    json.dump(apis, f, ensure_ascii=False, indent=2)
print(f"[INFO] 缓存更新完成，共 {len(apis)} 条", file=sys.stderr)
PY
}

if [[ ! -f "$CACHE_FILE" ]] || [[ $(( $(date +%s) - $(stat -c %Y "$CACHE_FILE" 2>/dev/null || echo 0) )) -gt $CACHE_TTL ]]; then
  update_cache
fi

python3 - "$CACHE_FILE" "$QUERY" "$TOP" "$JSON_OUT" <<'PY'
import json, sys, re
cache, query, top, json_out = sys.argv[1], sys.argv[2].lower(), int(sys.argv[3]), int(sys.argv[4])
with open(cache, 'r', encoding='utf-8') as f:
    apis = json.load(f)

# 归一化 markdown 链接格式: [Name](url)
for a in apis:
    m = re.search(r'\[(.*?)\]\((.*?)\)', a.get('name',''))
    if m:
        a['name'] = m.group(1)
        if not a.get('link'):
            a['link'] = m.group(2)

q_words = [w for w in re.split(r'\W+', query) if w]

def score(api):
    s = 0
    name = api['name'].lower()
    desc = api['description'].lower()
    cat = api['category'].lower()
    full = f"{name} {desc} {cat}"
    if query in name: s += 12
    if query in desc: s += 8
    if query in cat: s += 6
    for w in q_words:
        if len(w) < 2: continue
        if w in name: s += 4
        if w in desc: s += 3
        if w in cat: s += 2
        if w in full: s += 1
    if api.get('auth','').lower() in ('no','null','none',''): s += 1
    if api.get('https','').lower() == 'yes': s += 1
    return s

for a in apis:
    a['score'] = score(a)

results = [a for a in apis if a['score'] > 0]
results.sort(key=lambda x: x['score'], reverse=True)
results = results[:top]

if json_out:
    print(json.dumps(results, ensure_ascii=False, indent=2))
    sys.exit(0)

if not results:
    print('❌ 未找到匹配的 API')
    sys.exit(1)

print(f"🔍 搜索: {query}\n")
print(f"✅ 找到 {len(results)} 个相关 API:\n")
for i, api in enumerate(results, 1):
    print(f"{i}. {api['name']}")
    print(f"   📋 {api['description']}")
    print(f"   📁 分类: {api['category']}")
    print(f"   🔐 认证: {api['auth'] or 'No'}")
    print(f"   🔒 HTTPS: {api['https']}")
    print(f"   🌐 CORS: {api['cors']}")
    if api.get('link'): print(f"   🔗 文档: {api['link']}")
    print()
PY
```

### scripts/solve_task.sh

```shell
#!/usr/bin/env bash
# 根据功能自动推荐免费 API，并生成可执行示例。
# 可选 --try 会尝试对首个无需认证的直连 URL 发起一次 GET 探测。
# Usage:
#   solve_task.sh "weather in beijing"
#   solve_task.sh "exchange rate" --try
#   solve_task.sh "weather api" --pick 2
#   solve_task.sh "weather api" --make-skill --skill-name weather-api-skill --pick 2

set -euo pipefail

QUERY="${1:-}"
shift || true
TRY=0
TOP=3
PICK=1
MAKE_SKILL=0
SKILL_NAME=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --try) TRY=1; shift ;;
    --top) TOP="$2"; shift 2 ;;
    --pick) PICK="$2"; shift 2 ;;
    --make-skill) MAKE_SKILL=1; shift ;;
    --skill-name) SKILL_NAME="$2"; shift 2 ;;
    *) echo "Unknown arg: $1"; exit 2 ;;
  esac
done

if [[ -z "$QUERY" ]]; then
  echo "Usage: solve_task.sh <query> [--top N] [--pick N] [--try] [--make-skill --skill-name <name>]"
  exit 1
fi

if ! [[ "$PICK" =~ ^[0-9]+$ ]] || [[ "$PICK" -lt 1 ]]; then
  echo "❌ --pick 必须是 >=1 的整数"
  exit 2
fi

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
JSON=$(bash "$BASE_DIR/search_api.sh" "$QUERY" --top "$TOP" --json)

python3 - <<'PY' "$QUERY" "$JSON" "$PICK"
import json, sys
query = sys.argv[1]
results = json.loads(sys.argv[2])
pick = int(sys.argv[3])
if not results:
    print('❌ 没找到可用 API')
    sys.exit(1)

print(f"🎯 需求: {query}\n")
print("默认推荐 API（优先免费/免鉴权/HTTPS）：\n")
for i, a in enumerate(results, 1):
    print(f"{i}. {a['name']}  (score={a['score']})")
    print(f"   - 描述: {a['description']}")
    print(f"   - 认证: {a['auth']} | HTTPS: {a['https']} | CORS: {a['cors']}")
    print(f"   - 文档: {a.get('link','')}")

if pick > len(results):
    print(f"\n⚠️ --pick={pick} 超出范围，回退到 1")
    pick = 1

best = results[pick-1]
print(f"\n✅ 选中第 {pick} 个 API:", best['name'])
print("下一步: 用 gen_usage.sh 生成最小可用调用模板。")
PY

BEST_NAME=$(python3 - <<'PY' "$JSON" "$PICK"
import json,sys
r=json.loads(sys.argv[1]); p=int(sys.argv[2])
p = 1 if p < 1 or p > len(r) else p
print(r[p-1]['name'])
PY
)
BEST_LINK=$(python3 - <<'PY' "$JSON" "$PICK"
import json,sys
r=json.loads(sys.argv[1]); p=int(sys.argv[2])
p = 1 if p < 1 or p > len(r) else p
print(r[p-1].get('link',''))
PY
)
BEST_AUTH=$(python3 - <<'PY' "$JSON" "$PICK"
import json,sys
r=json.loads(sys.argv[1]); p=int(sys.argv[2])
p = 1 if p < 1 or p > len(r) else p
print(r[p-1].get('auth','No'))
PY
)

echo
if [[ -n "$BEST_LINK" ]]; then
  bash "$BASE_DIR/gen_usage.sh" --name "$BEST_NAME" --url "$BEST_LINK" --auth "$BEST_AUTH"
else
  echo "# ${BEST_NAME} 使用示例"
  echo "未找到可直接调用 URL（仅文档入口），请先打开文档选定 endpoint。"
fi

if [[ "$TRY" -eq 1 && -n "$BEST_LINK" ]]; then
  if [[ "$BEST_AUTH" =~ ^(No|None|)$ ]] && [[ "$BEST_LINK" =~ ^https?:// ]]; then
    echo
    echo "🧪 探测首选 API: $BEST_LINK"
    code=$(curl -s -o /tmp/public_api_probe.out -w '%{http_code}' "$BEST_LINK" || true)
    echo "HTTP: $code"
    head -c 500 /tmp/public_api_probe.out || true
    echo
  else
    echo
    echo "🧪 跳过探测：首选 API 需要鉴权或无直连 URL。"
  fi
fi

if [[ "$MAKE_SKILL" -eq 1 ]]; then
  if [[ -z "$SKILL_NAME" ]]; then
    echo "❌ --make-skill 需要配合 --skill-name <name>"
    exit 2
  fi
  echo
  echo "🧩 正在生成 skill: $SKILL_NAME"
  bash "$BASE_DIR/create_skill.sh" \
    --skill-name "$SKILL_NAME" \
    --api-name "$BEST_NAME" \
    --api-url "$BEST_LINK" \
    --auth "$BEST_AUTH" \
    --desc "Auto-generated skill from public-apis-helper for ${BEST_NAME}."
fi
```

