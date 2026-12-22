# skill-trust-guard

在安装 skill 前强制执行 **skill-trust-scanner** 安全扫描，并按评分执行拦截策略。

## 目标
- 把 `clawhub install` 前置为“先扫描再安装”
- 默认阻断高风险 skill，降低供应链投毒风险
- 保持现有 CLI 习惯（可用 shim 覆盖原命令）

## 评分策略
- **score < 50**：拒绝安装（block）
- **50 <= score < 75**：告警，需人工确认（`--yes` 可自动继续）
- **score >= 75**：直接安装

## 组成
- `install.sh`：主包装器（方案 B）
- `hooks/pre-install.sh`：可复用 pre-install hook（本地路径扫描 + 决策）
- `integrate.sh`：生成 PATH shim，让 `clawhub install` 自动走 guard
- `README.md`：安装/集成/测试说明

## 依赖
- scanner: `/home/guofeng/clawd/skill-trust-scanner/src/cli.ts`
- Node.js + npx
- clawhub CLI

## 用法
```bash
~/.openclaw/skills/skill-trust-guard/install.sh <slug|path|git-url>
```

或执行：
```bash
~/.openclaw/skills/skill-trust-guard/integrate.sh
export PATH="$HOME/.openclaw/bin:$PATH"
```
之后直接使用：
```bash
clawhub install <skill>
```
（自动触发 trust guard）

## [Additional Markdown]

### README.md

# Skill Trust Guard

OpenClaw skill 安装安全门：在 `clawhub install` 之前自动调用 `skill-trust-scanner`，按评分决策是否放行。

## 1) 目录结构

```text
~/.openclaw/skills/skill-trust-guard/
├── SKILL.md
├── README.md
├── install.sh               # wrapper（方案 B）
├── integrate.sh             # 生成 clawhub shim（无缝集成）
└── hooks/
    └── pre-install.sh       # pre-install hook（可独立复用）
```

## 2) 决策逻辑

- `< 50`：阻断安装，输出完整 JSON 报告
- `50~74`：告警并询问继续（`--yes` 跳过确认）
- `>= 75`：直接安装

## 3) 使用方式

### A. 显式调用（最稳妥）

```bash
~/.openclaw/skills/skill-trust-guard/install.sh [global opts] [--yes] <slug|path|git-url> [install opts]
```

### B. 无缝集成（推荐）

```bash
~/.openclaw/skills/skill-trust-guard/integrate.sh
export PATH="$HOME/.openclaw/bin:$PATH"
```

此后：
```bash
clawhub install <slug>
```
会自动走 trust guard；其他子命令（search/list/update 等）仍走原始 clawhub。

> 若想永久生效，把 `export PATH="$HOME/.openclaw/bin:$PATH"` 写入 `~/.bashrc` 或 `~/.zshrc`。

## 4) Hook 说明

`hooks/pre-install.sh` 可作为独立 pre-install hook 使用：

```bash
hooks/pre-install.sh <local-skill-path>
# 输出:
# SCORE=...
# SUMMARY=...
# DECISION=allow|warn|reject
# exit code: 0/10/20/30
```

## 5) OpenClaw 原生 Hook 调研结论

已检查 `openclaw hooks` 机制：当前为**内部 agent hook 管理**（session-memory/boot-md/command-logger 类），未发现可直接拦截 `clawhub install` 的官方 preInstall 扩展点。

因此当前最佳可交付路径为：
- **方案 B（wrapper + PATH shim）主实现**
- 同时提供可复用 `pre-install.sh`，便于未来迁移到原生 hook

## 6) 错误处理

- scanner 缺失 / node 或 npx 缺失：fail fast
- clawhub 下载失败（网络/限流/认证问题）：停止并提示日志 `/tmp/skill-trust-guard.install.log`
- 扫描解析失败：停止安装

## 7) WSL/Linux 兼容性

脚本全部使用 POSIX/Bash 常见能力（bash + coreutils），在当前 WSL2 Linux 环境已通过测试。

### TESTING.md

# Testing Notes (latest)

已由 `TEST_REPORT.md` 统一记录最新测试结果。

关键结论：
- 安全样本（coding-agent）放行
- 中风险样本（warn-skill3）告警后可放行
- 恶意样本（malicious-skill）成功拦截（score=5）
- architect/neo4j 在线安装因 clawhub rate limit 暂未完成，待恢复后复测

### TEST_REPORT.md

# skill-trust-guard 测试报告

时间：2026-02-19（Asia/Shanghai）  
环境：WSL2 Linux, bash, OpenClaw 2026.2.6-3

## 1) 基础功能验证

### 用例 A：安全 skill（本地已安装 skill）
命令：
```bash
install.sh --yes ~/.openclaw/skills/coding-agent --dir /tmp/skills-safe-test
```
结果：**通过**
- SCORE=100
- DECISION=allow
- 成功复制到 `/tmp/skills-safe-test/coding-agent`

### 用例 B：中风险 skill（告警区间）
样本：`/tmp/warn-skill3`（包含 command exec + unknown domain + env access）

命令：
```bash
install.sh --yes /tmp/warn-skill3 --dir /tmp/skills-safe-test
```
结果：**通过（告警后放行）**
- SCORE=55
- DECISION=warn
- `--yes` 自动继续安装

### 用例 C：恶意 skill（拦截）
样本：`/tmp/malicious-skill`（读取 `~/.clawdbot/.env` + 外发到恶意域）

命令：
```bash
install.sh /tmp/malicious-skill --dir /tmp/skills-safe-test
```
结果：**拦截成功**
- SCORE=5
- DECISION=reject
- 安装被阻断，打印完整 JSON 扫描报告

## 2) 无缝集成验证（PATH shim）

命令：
```bash
integrate.sh
export PATH="$HOME/.openclaw/bin:$PATH"
clawhub install /tmp/malicious-skill --dir /tmp/skills-safe-test
```
结果：**拦截成功**（说明 shim 已接管 `clawhub install`）

## 3) 目标技能测试（architect / neo4j）

尝试命令：
```bash
install.sh --yes --dir /tmp/skills-safe-test architect
install.sh --yes --dir /tmp/skills-safe-test neo4j
```
结果：**未完成（外部限制）**
- clawhub 返回 `Rate limit exceeded`
- guard 正确终止并提示日志 `/tmp/skill-trust-guard.install.log`

> 结论：本地策略与拦截流程可用；线上 slug 安装验证受 registry 限流影响，待限流恢复后可重跑。

## 4) 结论

- 方案 B（wrapper）已可用并完成
- 提供了可复用 pre-install hook 脚本，便于未来迁移到原生 hook
- WSL/Linux 下功能正常，错误处理和输出可读性满足要求


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "walkman1w",
  "slug": "skill-trust-guard",
  "displayName": "Skill Trust Guard",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771462300355,
    "commit": "https://github.com/openclaw/skills/commit/54d632864c9f12b871a5e0bb6ab61750b7f690b4"
  },
  "history": []
}
```

### hooks/pre-install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# pre-install hook: scan a local skill folder and return decision.
# exit codes: 0 allow, 10 warn, 20 reject, 30 scanner/parse error

SCANNER_ROOT="${SCANNER_ROOT:-/home/guofeng/clawd/skill-trust-scanner}"
SCANNER_CLI="${SCANNER_CLI:-$SCANNER_ROOT/src/cli.ts}"

usage() {
  cat <<'EOF'
Usage: pre-install.sh [--json] <skill-path>

Runs skill-trust-scanner and evaluates policy:
  score < 50   => reject (exit 20)
  50-74        => warn   (exit 10)
  >= 75        => allow  (exit 0)

Output (stdout):
  SCORE=<n>
  SUMMARY=<risk-level-or-summary>
  DECISION=<allow|warn|reject>

With --json, prints scanner JSON after key-value lines.
EOF
}

PRINT_JSON=0
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  usage
  exit 0
fi
if [[ "${1:-}" == "--json" ]]; then
  PRINT_JSON=1
  shift
fi

SKILL_PATH="${1:-}"
if [[ -z "$SKILL_PATH" ]]; then
  echo "missing-skill-path" >&2
  usage >&2
  exit 30
fi
if [[ ! -d "$SKILL_PATH" ]]; then
  echo "invalid-skill-path: $SKILL_PATH" >&2
  exit 30
fi
if [[ ! -f "$SCANNER_CLI" ]]; then
  echo "scanner-cli-not-found: $SCANNER_CLI" >&2
  exit 30
fi

RAW=$(cd "$SCANNER_ROOT" && npx tsx "$SCANNER_CLI" "$SKILL_PATH" --json 2>/dev/null || true)
if [[ -z "$RAW" ]]; then
  echo "scanner-empty-output" >&2
  exit 30
fi

PARSED=$(RAW="$RAW" node - <<'NODE'
const raw = process.env.RAW || '';
try {
  const start = raw.indexOf('{');
  const jsonText = start >= 0 ? raw.slice(start) : raw;
  const data = JSON.parse(jsonText);
  const score =
    typeof data.score === 'number' ? data.score :
    typeof data.score?.total === 'number' ? data.score.total :
    typeof data.result?.score === 'number' ? data.result.score :
    typeof data.result?.score?.total === 'number' ? data.result.score.total :
    typeof data.overallScore === 'number' ? data.overallScore :
    null;
  const summary = data.summary || data.score?.riskLevel || data.result?.summary || '';
  if (score === null) {
    console.log('PARSE_ERROR=1');
  } else {
    let decision = 'allow';
    if (score < 50) decision = 'reject';
    else if (score < 75) decision = 'warn';
    console.log(`SCORE=${Math.round(score)}`);
    console.log(`SUMMARY=${String(summary).replace(/\n/g,' ')}`);
    console.log(`DECISION=${decision}`);
  }
} catch {
  console.log('PARSE_ERROR=1');
}
NODE
)

if grep -q '^PARSE_ERROR=1$' <<<"$PARSED"; then
  echo "parse-error" >&2
  exit 30
fi

echo "$PARSED"
if [[ $PRINT_JSON -eq 1 ]]; then
  echo "$RAW"
fi

DECISION=$(awk -F= '/^DECISION=/{print $2}' <<<"$PARSED")
case "$DECISION" in
  allow) exit 0 ;;
  warn) exit 10 ;;
  reject) exit 20 ;;
  *) exit 30 ;;
esac
```

### install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
HOOK_SCRIPT="$SCRIPT_DIR/hooks/pre-install.sh"

RED="\033[31m"; GREEN="\033[32m"; YELLOW="\033[33m"; BLUE="\033[34m"; BOLD="\033[1m"; RESET="\033[0m"
log(){ echo -e "${BLUE}${BOLD}[*]${RESET} $*"; }
warn(){ echo -e "${YELLOW}${BOLD}[!]${RESET} $*"; }
err(){ echo -e "${RED}${BOLD}[x]${RESET} $*"; }
ok(){ echo -e "${GREEN}${BOLD}[✓]${RESET} $*"; }

usage() {
  cat <<'EOF'
Usage: install.sh [global opts] [--yes] <slug|path|git-url> [install opts]

Security wrapper for `clawhub install`.

Policy:
  score < 50     -> block
  50 <= score <75 -> warn + ask (or auto-approve with --yes)
  score >= 75    -> allow
EOF
}

command -v clawhub >/dev/null 2>&1 || { err "clawhub not found"; exit 1; }
command -v node >/dev/null 2>&1 || { err "node not found"; exit 1; }
command -v npx >/dev/null 2>&1 || { err "npx not found"; exit 1; }
[[ -x "$HOOK_SCRIPT" ]] || { err "hook script missing: $HOOK_SCRIPT"; exit 1; }

YES=0
GLOBAL_OPTS=()
INSTALL_OPTS=()
TARGET=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    -y|--yes) YES=1; shift ;;
    --dir|--workdir|--registry|--site)
      [[ $# -lt 2 ]] && { err "Missing value for $1"; exit 1; }
      GLOBAL_OPTS+=("$1" "$2"); shift 2 ;;
    --no-input)
      GLOBAL_OPTS+=("$1"); shift ;;
    --version|--tag)
      [[ $# -lt 2 ]] && { err "Missing value for $1"; exit 1; }
      INSTALL_OPTS+=("$1" "$2"); shift 2 ;;
    --force)
      INSTALL_OPTS+=("$1"); shift ;;
    --*)
      INSTALL_OPTS+=("$1"); shift ;;
    *)
      if [[ -z "$TARGET" ]]; then TARGET="$1"; else INSTALL_OPTS+=("$1"); fi
      shift ;;
  esac
done

[[ -n "$TARGET" ]] || { err "Missing skill slug/path/git-url"; usage; exit 1; }

TMPDIR=$(mktemp -d -t skill-trust-guard-XXXXXX)
trap 'rm -rf "$TMPDIR"' EXIT

ORIGIN="clawhub"
SCAN_PATH=""
INSTALL_NAME="$TARGET"

if [[ -d "$TARGET" ]]; then
  ORIGIN="local"
  SCAN_PATH="$(cd "$TARGET" && pwd)"
  INSTALL_NAME="$(basename "$SCAN_PATH")"
elif [[ "$TARGET" =~ ^https?:// || "$TARGET" =~ \.git$ ]]; then
  ORIGIN="git"
  INSTALL_NAME="$(basename "${TARGET%.git}")"
  command -v git >/dev/null 2>&1 || { err "git not found for git source"; exit 1; }
  log "Cloning git source for scan..."
  git clone --depth=1 "$TARGET" "$TMPDIR/source" >/tmp/skill-trust-guard.git.log 2>&1 || {
    err "Git clone failed. See /tmp/skill-trust-guard.git.log"; exit 1; }
  SCAN_PATH="$TMPDIR/source"
fi

if [[ "$ORIGIN" == "clawhub" ]]; then
  log "Fetching skill for scan: $TARGET"
  if ! clawhub "${GLOBAL_OPTS[@]}" --dir "$TMPDIR" install "$TARGET" "${INSTALL_OPTS[@]}" --force >/tmp/skill-trust-guard.install.log 2>&1; then
    err "Failed to fetch from clawhub. See /tmp/skill-trust-guard.install.log"
    exit 1
  fi
  SCAN_PATH="$TMPDIR/$TARGET"
fi

[[ -d "$SCAN_PATH" ]] || { err "Scan path not found: $SCAN_PATH"; exit 1; }

log "Running pre-install security scan..."
set +e
HOOK_OUTPUT=$("$HOOK_SCRIPT" "$SCAN_PATH")
HOOK_RC=$?
set -e

echo "$HOOK_OUTPUT" | sed 's/^/    /'
SCORE=$(awk -F= '/^SCORE=/{print $2}' <<<"$HOOK_OUTPUT")
DECISION=$(awk -F= '/^DECISION=/{print $2}' <<<"$HOOK_OUTPUT")
SUMMARY=$(awk -F= '/^SUMMARY=/{sub(/^SUMMARY=/,""); print}' <<<"$HOOK_OUTPUT")

if [[ $HOOK_RC -eq 30 ]]; then
  err "Scan failed or output parse failed"
  exit 1
fi

log "Scan summary: ${SUMMARY:-n/a}, score=${SCORE:-n/a}"

if [[ "$DECISION" == "reject" || $HOOK_RC -eq 20 ]]; then
  err "Score < 50, installation blocked"
  echo "----- Scanner JSON report -----"
  "$HOOK_SCRIPT" --json "$SCAN_PATH" || true
  exit 1
fi

if [[ "$DECISION" == "warn" || $HOOK_RC -eq 10 ]]; then
  warn "Score in warning range (50-74)"
  if [[ $YES -eq 0 ]]; then
    read -r -p "Proceed with installation? [y/N]: " ans
    case "$ans" in
      [yY]|[yY][eE][sS]) ;;
      *) err "Installation aborted by user"; exit 1 ;;
    esac
  else
    warn "Auto-approved due to --yes"
  fi
else
  ok "Score >= 75, proceeding"
fi

if [[ "$ORIGIN" == "clawhub" ]]; then
  log "Installing from clawhub..."
  clawhub "${GLOBAL_OPTS[@]}" install "$TARGET" "${INSTALL_OPTS[@]}"
else
  TARGET_DIR="$HOME/.openclaw/skills"
  for ((i=0; i<${#GLOBAL_OPTS[@]}; i++)); do
    if [[ "${GLOBAL_OPTS[$i]}" == "--dir" ]]; then TARGET_DIR="${GLOBAL_OPTS[$((i+1))]}"; fi
  done
  mkdir -p "$TARGET_DIR"
  rm -rf "$TARGET_DIR/$INSTALL_NAME"
  cp -R "$SCAN_PATH" "$TARGET_DIR/$INSTALL_NAME"
  ok "Copied skill to $TARGET_DIR/$INSTALL_NAME"
fi

ok "Done: $TARGET"
```

### integrate.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

GUARD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHIM_DIR="$HOME/.openclaw/bin"
REAL_CLAWHUB="$(command -v clawhub || true)"

if [[ -z "$REAL_CLAWHUB" ]]; then
  echo "clawhub not found in PATH" >&2
  exit 1
fi

mkdir -p "$SHIM_DIR"
cat > "$SHIM_DIR/clawhub" <<EOF
#!/usr/bin/env bash
set -euo pipefail
if [[ \$# -gt 0 && "\$1" == "install" ]]; then
  shift
  exec "$GUARD_DIR/install.sh" "\$@"
fi
exec "$REAL_CLAWHUB" "\$@"
EOF
chmod +x "$SHIM_DIR/clawhub"

echo "Created shim: $SHIM_DIR/clawhub"
echo "Add to PATH (before system dirs):"
echo "  export PATH=\"$SHIM_DIR:\$PATH\""
```

