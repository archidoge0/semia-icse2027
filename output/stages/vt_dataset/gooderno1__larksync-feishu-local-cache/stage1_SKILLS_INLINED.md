---
name: larksync-feishu-local-cache
description: Sync Feishu docs into local cache for OpenClaw-first reading, reducing API calls and token cost. / 把飞书文档同步为本地缓存供 OpenClaw 优先读取，显著降低飞书 API 请求频率与 token 成本。
homepage: https://github.com/gooderno1/LarkSync
metadata: {"category":"integrations","tags":["openclaw","feishu","larksync","sync","local-cache"],"license":"CC-BY-NC-SA-4.0"}
---

# LarkSync Feishu Local Cache Skill

参考：
- `OPENCLAW_AGENT_GUIDE.md`：面向 OpenClaw 代理的自动执行 runbook（首次授权分支、无人值守分支、失败分支）

## English Overview
- Purpose: sync Feishu documents to local markdown/files and let OpenClaw read local cache first.
- Value: fewer Feishu API calls, lower token consumption, and more stable retrieval latency.
- Default mode: `download_only` with low-frequency schedule (daily by default).
- Advanced mode: `bidirectional` and `upload_only` are supported when explicitly requested.

### Typical intents (EN)
- "Set up a daily 01:00 sync from this Feishu folder to local cache."
- "Check my current LarkSync auth and task status first."
- "Switch this task to bidirectional sync and explain the risk."

## 价值主张
- 让 OpenClaw 的高频文档问答“走本地、不走云端接口”。
- 把 API 调用从“每次问答触发”变成“低频定时同步触发”。
- 在不改用户飞书使用习惯的前提下，直接获得更稳、更省的文档检索链路。

## 适用目标
- 目标：减少 OpenClaw 直接调用飞书 API 的频率，优先读取本地 Markdown/附件。
- 默认策略：`download_only` + 每日低频同步（可自定义时间与周期）。
- 进阶策略：支持 `bidirectional`（双向）和 `upload_only`，但仅在用户明确要求时启用。
- Windows 侧建议直接使用 LarkSync 安装包版运行服务，不需要源码构建。

## 触发意图（示例）
- “把飞书生产测试文件夹每天 01:00 同步到本地，给我配置好。”
- “先检查 LarkSync 当前授权和同步任务状态。”
- “我想把这个目录切成双向同步，先评估风险再改。”

## 默认执行流程
1. 检查本地 LarkSync 服务与授权状态。
2. 配置低频下载策略（默认每天一次）。
3. 创建同步任务（默认 `download_only`）。
4. 按需触发一次立即同步，建立本地缓存基线。
5. 后续回答用户文档问题时，优先读取本地同步目录。

## 命令入口
使用以下脚本作为统一入口（返回 JSON，便于自动化编排）：

```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py check
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py configure-download --download-value 1 --download-unit days --download-time 01:00
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py create-task --name "OpenClaw 每日同步" --local-path "D:\\Knowledge\\FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py run-task --task-id "<TASK_ID>"
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py bootstrap-daily --local-path "D:\\Knowledge\\FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only --download-value 1 --download-unit days --download-time 01:00 --run-now
```

WSL 场景（OpenClaw 在 WSL，LarkSync 在 Windows）推荐入口：

```bash
# 先做地址诊断（逐项显示 localhost / host.docker.internal / gateway / resolv nameserver）
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py diagnose

# 直接执行原有命令（自动探测可达地址；远程地址自动补 --allow-remote-base-url）
# 若未探测到可达 :8000，会自动在 WSL 本地拉起后端（并自动安装后端依赖）
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py check
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py bootstrap-daily --local-path "/mnt/d/Knowledge/FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only --download-value 1 --download-unit days --download-time 01:00 --run-now
```

若全部候选地址不可达，优先确认 Windows 侧：
- LarkSync 已启动；
- 若手动设置过 `LARKSYNC_BACKEND_BIND_HOST=127.0.0.1`，请改回 `0.0.0.0` 或移除该变量；
- 防火墙已放行 WSL 网段到 TCP `8000`。

无人值守兜底：
- 未探测到 Windows 侧可达服务时，默认自动在 WSL 启动本地后端并转向 `localhost:8000`。
- 默认自动安装后端依赖（首次运行），可通过 `--no-auto-install-backend-deps` 关闭。
- 本地后端默认使用 `token_store=file`（`data/token_store_wsl.json`）避免 keyring 不可用。
- 注意：飞书 OAuth 首次授权仍需用户完成；授权完成后可进入无人值守运行。

默认安全策略：
- `base-url` 仅允许 `localhost/127.0.0.1/::1`，避免把云目录 token 发送到未知远端地址。
- 只有在明确可信内网场景，才允许开启远程地址：

```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py --base-url "https://larksync.internal.example" --allow-remote-base-url check
```

## 约束与安全边界
- 未通过 `check` 之前，不执行任务创建或策略变更。
- 未经用户明确同意，不把 `download_only` 自动切到 `bidirectional`。
- 若用户要开启双向，必须先告知风险：
  - 本地误改可能上云；
  - 首次建任务可能触发下行/上行扫描；
  - 建议先在测试目录验证。

## 失败处理
- 若接口返回 401/403：提示重新授权飞书并检查“用户身份权限”。
- 若创建任务冲突（409）：自动复用同路径+同云目录的现有任务并回显任务 ID。
- 若后端不可达：优先提示启动 LarkSync 安装包版托盘程序（开发者再使用 `npm run dev`）。

## 输出规范
- 对用户：简明中文结论 + 下一步操作。
- 对系统：保留 helper 脚本 JSON 原始输出，便于追踪与审计。

## [Additional Markdown]

### OPENCLAW_AGENT_GUIDE.md

# OpenClaw Agent 使用说明（无人值守版）

本文档面向 OpenClaw 代理本身，不是给人工点点点的教程。  
目标：让代理在拉取仓库后，尽可能自动完成 LarkSync 同步任务配置与执行。

## 1. 适用场景
- OpenClaw 在 WSL 运行（最常见）。
- OpenClaw 在 macOS/Linux 运行。
- OpenClaw 在 Windows 运行。

统一原则：优先调用 skill helper，不直接拼 API 请求。

## 2. 必须使用的命令入口
- 通用 helper：`scripts/larksync_skill_helper.py`
- WSL 专用 helper：`scripts/larksync_wsl_helper.py`

路径（相对仓库根目录）：

```text
integrations/openclaw/skills/larksync_feishu_local_cache/scripts/
```

## 3. 默认执行策略（Agent SOP）
1. 先执行健康检查（不要跳过）：

```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py check
```

2. 若返回 JSON 中 `auth.connected=false`：
- 停止自动配置。
- 明确提示用户“需完成一次飞书 OAuth 授权”。
- 授权完成后重试步骤 1。

3. 若检查通过，执行一键初始化（推荐）：

```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py bootstrap-daily \
  --local-path "/mnt/d/Knowledge/FeishuMirror" \
  --cloud-folder-token "<TOKEN>" \
  --sync-mode download_only \
  --download-value 1 \
  --download-unit days \
  --download-time 01:00 \
  --run-now
```

4. 首次成功后，后续按需执行：
- `check`：巡检状态
- `run-task --task-id <id>`：立即触发
- `configure-download`：调整周期

## 4. WSL 无人值守说明（关键）
`larksync_wsl_helper.py` 已内置自动兜底：
- 探测不到 Windows 侧 `:8000` 时，默认自动在 WSL 本地拉起后端。
- 本地依赖缺失时，默认自动执行 `pip install -r apps/backend/requirements.txt`。
- 默认启用文件型 token 存储：
  - `LARKSYNC_TOKEN_STORE=file`
  - `LARKSYNC_TOKEN_FILE=data/token_store_wsl.json`

可关闭自动兜底（仅调试时使用）：
- `--no-auto-start-local-backend`
- `--no-auto-install-backend-deps`

## 5. 首次授权边界（必须告知用户）
- 飞书 OAuth 首次授权必须用户确认，这是平台限制，不是代理故障。
- 完成首次授权后，可以进入长期无人值守运行。

## 6. 错误处理规范
- `HTTP 401/403`：提示重新授权并检查飞书应用权限（用户身份权限）。
- `HTTP 409`（任务冲突）：优先复用已有任务，不重复创建。
- 网络不可达：先跑 `diagnose`，再走自动兜底。

## 7. 给用户的最小反馈模板
- 成功：
  - “已完成低频同步任务配置，任务 ID: <id>，模式: download_only，每天 <HH:MM> 执行。”
- 需人工介入（首次 OAuth）：
  - “当前未完成飞书授权，请先完成一次 OAuth 授权；完成后我会自动继续配置任务。”
- 失败：
  - “已完成自动诊断，当前失败点：<具体错误>；建议动作：<单条可执行建议>。”

### README.md

# LarkSync Feishu Local Cache Skill

把飞书文档“变成本地知识库”的 OpenClaw 集成技能。  
核心目标：让 OpenClaw **优先读本地同步副本**，而不是每次都打飞书 API，从源头降低 token 消耗与限流风险。

## English Overview
An OpenClaw integration that turns Feishu docs into a local knowledge cache.  
Core goal: make OpenClaw read local synced files first instead of calling Feishu API on every query.

- Lower cost: shift frequent Q&A reads from Feishu API to local filesystem.
- Better stability: local cache still works when cloud API is throttled.
- Faster retrieval: local-first access for daily queries.
- Safe by default: `download_only` mode, with optional advanced bidirectional mode.

## 为什么值得安装
- 省额度：把高频问答读取从飞书 API 转到本地文件系统。
- 更稳：飞书偶发限流/网络波动时，本地副本仍可读。
- 更快：日常检索直接命中本地目录，不必每次远程拉取。
- 可扩展：默认低风险 `download_only`，需要时可升级到双向同步。

## 一句话效果（Before / After）
- Before：问一个文档问题 -> 调一次飞书 API -> 累积额度消耗。
- After：每天低频同步一次 -> 多次问答都走本地读取 -> API 用量大幅下降。

## 适合谁
- 已经在飞书沉淀大量文档、同时用 OpenClaw 做日常知识检索的人。
- 想把飞书纳入 NAS/本地知识管理体系的人。
- 关注“可持续调用成本”的个人或团队。

## 默认推荐模式
- 同步模式：`download_only`
- 下载频率：每日 1 次（可配置时间）
- 读取策略：OpenClaw 优先本地目录检索与引用

## 目录结构
```text
integrations/openclaw/skills/larksync_feishu_local_cache/
  SKILL.md
  OPENCLAW_AGENT_GUIDE.md
  README.md
  scripts/
    larksync_skill_helper.py
```

## Agent Runbook
- OpenClaw 代理专用执行说明：[`OPENCLAW_AGENT_GUIDE.md`](./OPENCLAW_AGENT_GUIDE.md)

## 依赖前提
1. Windows 侧已安装并运行 LarkSync（安装包版即可，不需要拉源码构建；后端可访问 `http://localhost:8000`）。
2. 已在 LarkSync 中完成飞书 OAuth 授权。
3. 出于安全考虑，helper 默认只允许连接本机 `localhost/127.0.0.1/::1`。

## 30 秒快速上手
```bash
# 1) 环境检查
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py check

# 2) 一键配置每日低频同步（推荐）
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py bootstrap-daily --local-path "D:\\Knowledge\\FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only --download-value 1 --download-unit days --download-time 01:00 --run-now
```

完成后，OpenClaw 可优先读取本地镜像目录，减少飞书 API 请求。

## 常用命令
```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py check
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py bootstrap-daily --local-path "D:\\Knowledge\\FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only --download-value 1 --download-unit days --download-time 01:00 --run-now
```

远程地址（仅可信网络）：
```bash
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_skill_helper.py --base-url "https://larksync.internal.example" --allow-remote-base-url check
```

## WSL 用户（推荐）
当 OpenClaw 跑在 WSL、LarkSync 跑在 Windows 时，优先使用 WSL 包装脚本：

```bash
# 诊断可达地址（会逐项输出 localhost / host.docker.internal / gateway / resolv nameserver）
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py diagnose

# 自动探测并执行原命令
# 若未发现可达 :8000，会自动在 WSL 本地拉起后端（并自动安装后端依赖）
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py check
python integrations/openclaw/skills/larksync_feishu_local_cache/scripts/larksync_wsl_helper.py bootstrap-daily --local-path "/mnt/d/Knowledge/FeishuMirror" --cloud-folder-token "<TOKEN>" --sync-mode download_only --download-value 1 --download-unit days --download-time 01:00 --run-now
```

说明：
- 若所有候选地址都显示 `UNREACHABLE`，主因通常是 Windows 侧 LarkSync 尚未启动或未监听 8000 端口。
- 如果 Windows 侧不可达，脚本会默认尝试在当前 WSL 本地启动后端（`localhost:8000`），无需人工构建。
- WSL 本地启动时默认使用 `token_store=file`（`data/token_store_wsl.json`），避免无桌面 keyring 导致授权信息不可持久化。
- Windows 版 LarkSync 默认允许 WSL 通过宿主机地址访问；若你手动设置过 `LARKSYNC_BACKEND_BIND_HOST=127.0.0.1`，请改为 `0.0.0.0` 或移除后重启，再执行 `diagnose`。
- 手动传远程 `--base-url` 时，脚本会自动补 `--allow-remote-base-url`。
- 可选：`--no-auto-start-local-backend`、`--no-auto-install-backend-deps` 用于关闭自动兜底行为。
- 飞书 OAuth 首次授权仍需用户确认；完成首次授权后可长期无人值守运行。

## 上架 ClawHub（建议先 dry-run）
```bash
cd integrations/openclaw/skills/larksync_feishu_local_cache
clawhub login
clawhub sync --root . --dry-run
clawhub publish . --slug larksync-feishu-local-cache --name "LarkSync Feishu Local Cache" --version 0.1.5 --changelog "fix(wsl-runtime): sanitize pythonpath for autonomous local backend startup"
```

> 具体发布流程请结合 OpenClaw 官方文档与 `docs/OPENCLAW_SKILL.md`。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gooderno1",
  "slug": "larksync-feishu-local-cache",
  "displayName": "LarkSync Feishu Local Cache",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771906291531,
    "commit": "https://github.com/openclaw/skills/commit/136feae944c8b31eeb50d567eb7503e06390aa7b"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1771872697704,
      "commit": "https://github.com/openclaw/skills/commit/fe8e9653c5d408a201ebd769821b9ea649f0d139"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771853473936,
      "commit": "https://github.com/openclaw/skills/commit/47ae364f0f787e7c41d55c438aeaa6c49420f5b7"
    }
  ]
}
```

### scripts/larksync_skill_helper.py

```python
from __future__ import annotations

import argparse
import ipaddress
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from urllib import error, request

DEFAULT_BASE_URL = "http://localhost:8000"
MODE_CHOICES = ("download_only", "bidirectional", "upload_only")
UNIT_CHOICES = ("seconds", "hours", "days")


@dataclass(frozen=True)
class ApiResult:
    ok: bool
    status_code: int
    data: Any


def _normalize_base_url(base_url: str) -> str:
    value = base_url.strip().rstrip("/")
    return value or DEFAULT_BASE_URL


def _build_url(base_url: str, path: str) -> str:
    if not path.startswith("/"):
        path = f"/{path}"
    return f"{_normalize_base_url(base_url)}{path}"


def _is_loopback_host(host: str) -> bool:
    if host.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def validate_base_url(base_url: str, allow_remote: bool = False) -> str:
    normalized = _normalize_base_url(base_url)
    parsed = urlparse(normalized)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("base_url 仅支持 http 或 https")

    host = parsed.hostname or ""
    if not host:
        raise ValueError("base_url 缺少有效主机名")

    if not allow_remote and not _is_loopback_host(host):
        raise ValueError(
            "默认仅允许 localhost/127.0.0.1/::1。"
            "如需连接远程地址，请显式传入 --allow-remote-base-url 并确认目标可信。"
        )

    return normalized


def _validate_hhmm(value: str) -> bool:
    parts = value.split(":")
    if len(parts) != 2:
        return False
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError:
        return False
    return 0 <= hour <= 23 and 0 <= minute <= 59


def infer_md_sync_mode(sync_mode: str) -> str:
    if sync_mode == "download_only":
        return "download_only"
    return "enhanced"


def build_download_config_payload(value: float, unit: str, daily_time: str) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "download_interval_value": float(value),
        "download_interval_unit": unit,
    }
    if unit == "days":
        if not _validate_hhmm(daily_time):
            raise ValueError("daily_time 格式无效，必须为 HH:MM")
        payload["download_daily_time"] = daily_time
    return payload


def build_task_payload(
    *,
    name: str,
    local_path: str,
    cloud_folder_token: str,
    sync_mode: str,
    enabled: bool = True,
) -> dict[str, Any]:
    if sync_mode not in MODE_CHOICES:
        raise ValueError(f"sync_mode 不支持: {sync_mode}")
    if not local_path.strip():
        raise ValueError("local_path 不能为空")
    if not cloud_folder_token.strip():
        raise ValueError("cloud_folder_token 不能为空")
    return {
        "name": name.strip() or "OpenClaw-LarkSync 任务",
        "local_path": str(Path(local_path).expanduser()),
        "cloud_folder_token": cloud_folder_token.strip(),
        "sync_mode": sync_mode,
        "update_mode": "auto",
        "md_sync_mode": infer_md_sync_mode(sync_mode),
        "enabled": bool(enabled),
        "is_test": False,
    }


def _request_json(
    *,
    base_url: str,
    method: str,
    path: str,
    payload: dict[str, Any] | None = None,
    timeout: float = 15.0,
) -> ApiResult:
    data_bytes: bytes | None = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = request.Request(
        _build_url(base_url, path),
        data=data_bytes,
        headers=headers,
        method=method.upper(),
    )
    try:
        with request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw) if raw else {}
            return ApiResult(ok=True, status_code=resp.getcode(), data=parsed)
    except error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        try:
            payload_data = json.loads(body) if body else {"detail": body}
        except json.JSONDecodeError:
            payload_data = {"detail": body}
        return ApiResult(ok=False, status_code=exc.code, data=payload_data)
    except Exception as exc:  # noqa: BLE001
        return ApiResult(
            ok=False,
            status_code=0,
            data={"detail": f"{type(exc).__name__}: {exc}"},
        )


def _must_ok(result: ApiResult, action: str) -> Any:
    if result.ok:
        return result.data
    detail = result.data.get("detail") if isinstance(result.data, dict) else result.data
    raise RuntimeError(f"{action} 失败: HTTP {result.status_code} - {detail}")


def _find_existing_task(
    *, base_url: str, local_path: str, cloud_folder_token: str
) -> dict[str, Any] | None:
    result = _request_json(base_url=base_url, method="GET", path="/sync/tasks")
    if not result.ok or not isinstance(result.data, list):
        return None
    normalized_path = str(Path(local_path).expanduser())
    for item in result.data:
        if (
            isinstance(item, dict)
            and item.get("local_path") == normalized_path
            and item.get("cloud_folder_token") == cloud_folder_token
        ):
            return item
    return None


def do_check(base_url: str) -> dict[str, Any]:
    health = _request_json(base_url=base_url, method="GET", path="/health")
    auth = _request_json(base_url=base_url, method="GET", path="/auth/status")
    config = _request_json(base_url=base_url, method="GET", path="/config")
    tasks = _request_json(base_url=base_url, method="GET", path="/sync/tasks")
    task_count = len(tasks.data) if tasks.ok and isinstance(tasks.data, list) else 0
    connected = bool(auth.data.get("connected")) if auth.ok and isinstance(auth.data, dict) else False
    return {
        "base_url": _normalize_base_url(base_url),
        "health": {"ok": health.ok, "status_code": health.status_code, "data": health.data},
        "auth": {"ok": auth.ok, "status_code": auth.status_code, "data": auth.data},
        "config": {"ok": config.ok, "status_code": config.status_code, "data": config.data},
        "tasks": {"ok": tasks.ok, "status_code": tasks.status_code, "count": task_count, "data": tasks.data},
        "ready_for_sync": bool(health.ok and connected),
    }


def do_configure_download(base_url: str, value: float, unit: str, daily_time: str) -> dict[str, Any]:
    if unit not in UNIT_CHOICES:
        raise ValueError(f"download_unit 不支持: {unit}")
    payload = build_download_config_payload(value, unit, daily_time)
    updated = _must_ok(
        _request_json(base_url=base_url, method="PUT", path="/config", payload=payload),
        "更新下载策略",
    )
    return {"action": "configure-download", "payload": payload, "result": updated}


def do_create_task(
    *,
    base_url: str,
    name: str,
    local_path: str,
    cloud_folder_token: str,
    sync_mode: str,
) -> dict[str, Any]:
    payload = build_task_payload(
        name=name,
        local_path=local_path,
        cloud_folder_token=cloud_folder_token,
        sync_mode=sync_mode,
        enabled=True,
    )
    created = _request_json(base_url=base_url, method="POST", path="/sync/tasks", payload=payload)
    if created.ok:
        return {"action": "create-task", "created": True, "task": created.data}
    if created.status_code == 409:
        existing = _find_existing_task(
            base_url=base_url,
            local_path=local_path,
            cloud_folder_token=cloud_folder_token,
        )
        if existing:
            return {
                "action": "create-task",
                "created": False,
                "reason": "task_conflict_reused_existing",
                "task": existing,
                "detail": created.data,
            }
    detail = created.data.get("detail") if isinstance(created.data, dict) else created.data
    raise RuntimeError(f"创建任务失败: HTTP {created.status_code} - {detail}")


def do_run_task(base_url: str, task_id: str) -> dict[str, Any]:
    if not task_id.strip():
        raise ValueError("task_id 不能为空")
    status = _must_ok(
        _request_json(base_url=base_url, method="POST", path=f"/sync/tasks/{task_id}/run"),
        "执行任务",
    )
    return {"action": "run-task", "task_id": task_id, "status": status}


def do_bootstrap_daily(
    *,
    base_url: str,
    name: str,
    local_path: str,
    cloud_folder_token: str,
    sync_mode: str,
    download_value: float,
    download_unit: str,
    download_time: str,
    run_now: bool,
) -> dict[str, Any]:
    check_result = do_check(base_url)
    config_result = do_configure_download(
        base_url=base_url,
        value=download_value,
        unit=download_unit,
        daily_time=download_time,
    )
    task_result = do_create_task(
        base_url=base_url,
        name=name,
        local_path=local_path,
        cloud_folder_token=cloud_folder_token,
        sync_mode=sync_mode,
    )
    run_result: dict[str, Any] | None = None
    if run_now:
        task = task_result.get("task") or {}
        task_id = str(task.get("id", "")).strip()
        if task_id:
            run_result = do_run_task(base_url, task_id)
    return {
        "action": "bootstrap-daily",
        "check": check_result,
        "configure_download": config_result,
        "task": task_result,
        "run_now": run_result,
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="OpenClaw x LarkSync skill helper: 低频同步与任务自动化"
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help="LarkSync API 地址（默认仅允许 localhost）",
    )
    parser.add_argument(
        "--allow-remote-base-url",
        action="store_true",
        help="显式允许非 localhost 地址（存在令牌泄露风险，仅在可信网络使用）",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("check", help="检查 LarkSync 健康、授权与任务状态")

    cfg = sub.add_parser("configure-download", help="配置低频下载策略")
    cfg.add_argument("--download-value", type=float, default=1.0)
    cfg.add_argument("--download-unit", choices=UNIT_CHOICES, default="days")
    cfg.add_argument("--download-time", default="01:00", help="当 unit=days 时生效，格式 HH:MM")

    create = sub.add_parser("create-task", help="创建同步任务")
    create.add_argument("--name", default="OpenClaw-LarkSync 任务")
    create.add_argument("--local-path", required=True)
    create.add_argument("--cloud-folder-token", required=True)
    create.add_argument("--sync-mode", choices=MODE_CHOICES, default="download_only")

    run = sub.add_parser("run-task", help="立即执行任务")
    run.add_argument("--task-id", required=True)

    bootstrap = sub.add_parser("bootstrap-daily", help="一键配置每日低频同步并创建任务")
    bootstrap.add_argument("--name", default="OpenClaw-LarkSync 每日同步")
    bootstrap.add_argument("--local-path", required=True)
    bootstrap.add_argument("--cloud-folder-token", required=True)
    bootstrap.add_argument("--sync-mode", choices=MODE_CHOICES, default="download_only")
    bootstrap.add_argument("--download-value", type=float, default=1.0)
    bootstrap.add_argument("--download-unit", choices=UNIT_CHOICES, default="days")
    bootstrap.add_argument("--download-time", default="01:00")
    bootstrap.add_argument("--run-now", action="store_true", help="创建后立即触发一次同步")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        base_url = validate_base_url(
            args.base_url,
            allow_remote=bool(getattr(args, "allow_remote_base_url", False)),
        )
        if args.command == "check":
            result = do_check(base_url)
        elif args.command == "configure-download":
            result = do_configure_download(
                base_url=base_url,
                value=float(args.download_value),
                unit=str(args.download_unit),
                daily_time=str(args.download_time),
            )
        elif args.command == "create-task":
            result = do_create_task(
                base_url=base_url,
                name=str(args.name),
                local_path=str(args.local_path),
                cloud_folder_token=str(args.cloud_folder_token),
                sync_mode=str(args.sync_mode),
            )
        elif args.command == "run-task":
            result = do_run_task(base_url, str(args.task_id))
        elif args.command == "bootstrap-daily":
            result = do_bootstrap_daily(
                base_url=base_url,
                name=str(args.name),
                local_path=str(args.local_path),
                cloud_folder_token=str(args.cloud_folder_token),
                sync_mode=str(args.sync_mode),
                download_value=float(args.download_value),
                download_unit=str(args.download_unit),
                download_time=str(args.download_time),
                run_now=bool(args.run_now),
            )
        else:
            parser.error(f"未知命令: {args.command}")
            return 2
    except Exception as exc:  # noqa: BLE001
        print(
            json.dumps(
                {"ok": False, "error": f"{type(exc).__name__}: {exc}"},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 1

    print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/larksync_wsl_helper.py

```python
from __future__ import annotations

import importlib
import ipaddress
import os
import re
import socket
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib import error, request
from urllib.parse import urlparse

HELPER_SCRIPT = Path(__file__).with_name("larksync_skill_helper.py")
DEFAULT_PORT = 8000
DEFAULT_TIMEOUT = 1.5
HEALTH_PATH = "/health"
KNOWN_COMMANDS = {
    "check",
    "configure-download",
    "create-task",
    "run-task",
    "bootstrap-daily",
}
_ROOT_MARKERS = ("apps", "integrations")


@dataclass(frozen=True)
class ProbeResult:
    name: str
    base_url: str
    connect_ok: bool
    health_ok: bool
    health_status: int | None
    latency_ms: int | None
    error: str | None


@dataclass(frozen=True)
class RuntimeOptions:
    auto_start_local_backend: bool
    auto_install_backend_deps: bool


def is_wsl() -> bool:
    if os.getenv("WSL_DISTRO_NAME"):
        return True
    try:
        content = Path("/proc/version").read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return False
    lowered = content.lower()
    return "microsoft" in lowered or "wsl" in lowered


def parse_runtime_options(args: list[str]) -> tuple[list[str], RuntimeOptions]:
    cleaned: list[str] = []
    auto_start_local_backend = True
    auto_install_backend_deps = True
    for arg in args:
        if arg == "--no-auto-start-local-backend":
            auto_start_local_backend = False
            continue
        if arg == "--auto-start-local-backend":
            auto_start_local_backend = True
            continue
        if arg == "--no-auto-install-backend-deps":
            auto_install_backend_deps = False
            continue
        if arg == "--auto-install-backend-deps":
            auto_install_backend_deps = True
            continue
        cleaned.append(arg)
    return cleaned, RuntimeOptions(
        auto_start_local_backend=auto_start_local_backend,
        auto_install_backend_deps=auto_install_backend_deps,
    )


def _find_repo_root(start: Path) -> Path | None:
    for candidate in (start, *start.parents):
        if all((candidate / marker).exists() for marker in _ROOT_MARKERS):
            return candidate
    return None


def resolve_project_root() -> Path | None:
    env_root = os.getenv("LARKSYNC_ROOT")
    if env_root:
        candidate = Path(env_root).expanduser().resolve()
        if candidate.exists():
            return candidate
    return _find_repo_root(Path(__file__).resolve())


def local_backend_base_url(port: int = DEFAULT_PORT) -> str:
    return f"http://localhost:{port}"


def _has_backend_requirements() -> bool:
    required_modules = ("fastapi", "uvicorn", "sqlalchemy", "pydantic")
    for name in required_modules:
        try:
            importlib.import_module(name)
        except Exception:
            return False
    return True


def _sanitize_pythonpath(raw_pythonpath: str | None) -> tuple[str | None, bool]:
    if not raw_pythonpath:
        return raw_pythonpath, False

    current_tag = f"{sys.version_info.major}{sys.version_info.minor}"
    kept_entries: list[str] = []
    changed = False

    for entry in raw_pythonpath.split(os.pathsep):
        cleaned = entry.strip()
        if not cleaned:
            continue
        normalized = cleaned.replace("\\", "/").lower()
        version_tags = re.findall(r"python(\d{2,3})", normalized)
        has_mismatch = bool(version_tags) and any(tag != current_tag for tag in version_tags)
        if has_mismatch and "site-packages" in normalized:
            changed = True
            continue
        kept_entries.append(cleaned)

    if not kept_entries:
        return None, changed or bool(raw_pythonpath.strip())

    sanitized = os.pathsep.join(kept_entries)
    return sanitized, changed or sanitized != raw_pythonpath


def _build_runtime_env(base: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(base or os.environ)
    raw_pythonpath = env.get("PYTHONPATH")
    sanitized, changed = _sanitize_pythonpath(raw_pythonpath)
    if changed:
        if sanitized:
            env["PYTHONPATH"] = sanitized
        else:
            env.pop("PYTHONPATH", None)
    return env


def _install_backend_requirements(
    backend_dir: Path,
    env: dict[str, str] | None = None,
) -> tuple[bool, str | None]:
    req_file = backend_dir / "requirements.txt"
    if not req_file.is_file():
        return False, f"缺少依赖清单：{req_file}"
    cmd = [sys.executable, "-m", "pip", "install", "-r", str(req_file)]
    try:
        subprocess.check_call(cmd, cwd=str(backend_dir), env=env)
    except Exception as exc:  # noqa: BLE001
        return False, f"安装后端依赖失败: {type(exc).__name__}: {exc}"
    return True, None


def _build_local_backend_env(project_root: Path) -> dict[str, str]:
    env = _build_runtime_env()
    env.setdefault("LARKSYNC_TOKEN_STORE", "file")
    env.setdefault("LARKSYNC_TOKEN_FILE", str(project_root / "data" / "token_store_wsl.json"))
    env.setdefault("LARKSYNC_AUTH_REDIRECT_URI", f"http://localhost:{DEFAULT_PORT}/auth/callback")
    return env


def _start_local_backend_process(
    *,
    backend_dir: Path,
    log_file: Path,
    env: dict[str, str],
) -> subprocess.Popen:
    cmd = [
        sys.executable,
        "-m",
        "uvicorn",
        "src.main:app",
        "--host",
        "127.0.0.1",
        "--port",
        str(DEFAULT_PORT),
        "--log-level",
        "warning",
    ]
    log_file.parent.mkdir(parents=True, exist_ok=True)
    stream = open(log_file, "a", encoding="utf-8")
    try:
        process = subprocess.Popen(  # noqa: S603
            cmd,
            cwd=str(backend_dir),
            stdout=stream,
            stderr=stream,
            env=env,
            start_new_session=True,
        )
    finally:
        stream.close()
    return process


def _read_log_tail(log_file: Path, max_chars: int = 500) -> str:
    if not log_file.is_file():
        return ""
    try:
        return log_file.read_text(encoding="utf-8", errors="ignore")[-max_chars:]
    except Exception:
        return ""


def _is_base_url_healthy(base_url: str, timeout: float = DEFAULT_TIMEOUT) -> bool:
    probe = _probe_single("local", base_url, timeout=timeout)
    return probe.health_ok


def ensure_local_backend(
    *,
    auto_install_deps: bool = True,
    startup_timeout: float = 20.0,
) -> tuple[bool, str]:
    base_url = local_backend_base_url()
    if _is_base_url_healthy(base_url):
        return True, "本地后端已在运行"

    project_root = resolve_project_root()
    if project_root is None:
        return False, "无法定位项目根目录（需包含 apps/integrations/data）"
    backend_dir = project_root / "apps" / "backend"
    if not (backend_dir / "src" / "main.py").is_file():
        return False, f"未找到后端入口：{backend_dir / 'src' / 'main.py'}"

    if not _has_backend_requirements():
        if not auto_install_deps:
            return False, "缺少后端依赖（fastapi/uvicorn/sqlalchemy/pydantic）"
        env_for_install = _build_runtime_env()
        ok, message = _install_backend_requirements(backend_dir, env=env_for_install)
        if not ok:
            return False, message or "安装后端依赖失败"

    log_file = project_root / "data" / "logs" / "wsl-backend.log"
    env = _build_local_backend_env(project_root)
    process = _start_local_backend_process(
        backend_dir=backend_dir,
        log_file=log_file,
        env=env,
    )

    deadline = time.time() + startup_timeout
    while time.time() < deadline:
        if _is_base_url_healthy(base_url):
            return True, f"已在 WSL 启动本地后端（PID={process.pid}）"
        if process.poll() is not None:
            tail = _read_log_tail(log_file)
            detail = f"后端进程异常退出（exit={process.returncode}）"
            if tail.strip():
                detail = f"{detail}，日志尾部：{tail.strip()}"
            return False, detail
        time.sleep(0.5)

    tail = _read_log_tail(log_file)
    detail = "后端启动超时"
    if tail.strip():
        detail = f"{detail}，日志尾部：{tail.strip()}"
    return False, detail


def parse_default_gateway(route_text: str) -> str | None:
    for raw in route_text.splitlines():
        line = raw.strip()
        if not line or not line.startswith("default"):
            continue
        parts = line.split()
        for index, part in enumerate(parts):
            if part == "via" and index + 1 < len(parts):
                value = parts[index + 1].strip()
                if value:
                    return value
    return None


def parse_resolv_nameservers(text: str) -> list[str]:
    result: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not line.lower().startswith("nameserver"):
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        value = parts[1].strip()
        if value:
            result.append(value)
    return result


def _read_default_gateway() -> str | None:
    try:
        output = subprocess.check_output(
            ["ip", "route", "show", "default"],
            text=True,
            encoding="utf-8",
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        return None
    return parse_default_gateway(output)


def _read_resolv_nameservers() -> list[str]:
    try:
        content = Path("/etc/resolv.conf").read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return []
    return parse_resolv_nameservers(content)


def candidate_base_urls(port: int = DEFAULT_PORT) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = [
        ("localhost", f"http://localhost:{port}"),
        ("loopback-ipv4", f"http://127.0.0.1:{port}"),
        ("docker-host-alias", f"http://host.docker.internal:{port}"),
    ]
    gateway = _read_default_gateway()
    if gateway:
        pairs.append(("default-gateway", f"http://{gateway}:{port}"))
    for index, ns in enumerate(_read_resolv_nameservers(), start=1):
        pairs.append((f"resolv-nameserver-{index}", f"http://{ns}:{port}"))

    deduped: list[tuple[str, str]] = []
    seen: set[str] = set()
    for name, base_url in pairs:
        if base_url in seen:
            continue
        seen.add(base_url)
        deduped.append((name, base_url))
    return deduped


def _probe_single(name: str, base_url: str, timeout: float = DEFAULT_TIMEOUT) -> ProbeResult:
    parsed = urlparse(base_url)
    host = parsed.hostname or ""
    port = parsed.port or 80
    connect_ok = False
    health_ok = False
    status: int | None = None
    error_text: str | None = None
    latency_ms: int | None = None
    start = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            connect_ok = True
        health_url = f"{base_url.rstrip('/')}{HEALTH_PATH}"
        req = request.Request(health_url, headers={"Accept": "application/json"}, method="GET")
        with request.urlopen(req, timeout=timeout) as resp:
            status = int(resp.getcode())
            health_ok = status == 200
            if not health_ok:
                error_text = f"health HTTP {status}"
    except error.HTTPError as exc:
        status = int(exc.code)
        error_text = f"health HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001
        error_text = f"{type(exc).__name__}: {exc}"
    latency_ms = int((time.perf_counter() - start) * 1000)
    return ProbeResult(
        name=name,
        base_url=base_url,
        connect_ok=connect_ok,
        health_ok=health_ok,
        health_status=status,
        latency_ms=latency_ms,
        error=error_text,
    )


def diagnose_wsl_endpoints(timeout: float = DEFAULT_TIMEOUT) -> list[ProbeResult]:
    return [_probe_single(name, base_url, timeout=timeout) for name, base_url in candidate_base_urls()]


def select_reachable_base_url(results: Iterable[ProbeResult]) -> str | None:
    for item in results:
        if item.health_ok:
            return item.base_url
    return None


def _is_loopback_host(host: str) -> bool:
    if host.lower() == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def _extract_base_url(args: list[str]) -> str | None:
    for index, arg in enumerate(args):
        if arg == "--base-url":
            if index + 1 < len(args):
                return args[index + 1].strip()
            return None
        if arg.startswith("--base-url="):
            return arg.split("=", 1)[1].strip()
    return None


def _find_command_index(args: list[str]) -> int:
    for index, arg in enumerate(args):
        if arg in KNOWN_COMMANDS:
            return index
    for index, arg in enumerate(args):
        if not arg.startswith("-"):
            return index
    return len(args)


def ensure_remote_allow_flag(args: list[str]) -> list[str]:
    base_url = _extract_base_url(args)
    if not base_url:
        return list(args)
    parsed = urlparse(base_url)
    host = parsed.hostname or ""
    if not host or _is_loopback_host(host):
        return list(args)
    if "--allow-remote-base-url" in args:
        return list(args)
    patched = list(args)
    insert_at = _find_command_index(patched)
    patched.insert(insert_at, "--allow-remote-base-url")
    return patched


def _inject_base_url(args: list[str], base_url: str) -> list[str]:
    patched = list(args)
    insert_at = _find_command_index(patched)
    patched[insert_at:insert_at] = ["--base-url", base_url]
    return patched


def _print_diagnostics(results: list[ProbeResult]) -> None:
    print("WSL -> LarkSync 连接诊断:")
    for item in results:
        if item.health_ok:
            status = "OK"
        elif item.connect_ok:
            status = "PORT_OPEN_HEALTH_FAIL"
        else:
            status = "UNREACHABLE"
        health_part = str(item.health_status) if item.health_status is not None else "-"
        latency = f"{item.latency_ms}ms" if item.latency_ms is not None else "-"
        detail = item.error or "-"
        print(
            f"  - [{status}] {item.name}: {item.base_url} "
            f"(health={health_part}, latency={latency}, detail={detail})"
        )


def _run_inner_helper(args: list[str]) -> int:
    cmd = [sys.executable, str(HELPER_SCRIPT), *args]
    return subprocess.call(cmd)


def _print_help() -> None:
    print("用法:")
    print("  python larksync_wsl_helper.py diagnose")
    print("  python larksync_wsl_helper.py <larksync_skill_helper 参数...>")
    print("")
    print("说明:")
    print("  - 在 WSL 下未指定 --base-url 时，会自动探测 Windows 宿主机可达地址。")
    print("  - 若未探测到可达地址，默认自动在 WSL 本地拉起后端（可用 --no-auto-start-local-backend 关闭）。")
    print("  - 若本地缺少后端依赖，默认自动安装（可用 --no-auto-install-backend-deps 关闭）。")
    print("  - 若检测到远程 base-url，会自动补充 --allow-remote-base-url。")


def main(argv: list[str] | None = None) -> int:
    raw_args = list(argv if argv is not None else sys.argv[1:])
    if not raw_args or raw_args[0] in {"-h", "--help"}:
        _print_help()
        return 0
    args, options = parse_runtime_options(raw_args)
    if not args:
        _print_help()
        return 0

    if args[0] == "diagnose":
        results = diagnose_wsl_endpoints()
        _print_diagnostics(results)
        return 0 if select_reachable_base_url(results) else 2

    final_args = list(args)
    if is_wsl() and _extract_base_url(final_args) is None:
        diagnostics = diagnose_wsl_endpoints()
        selected = select_reachable_base_url(diagnostics)
        _print_diagnostics(diagnostics)
        if not selected and options.auto_start_local_backend:
            print("未探测到可达地址，尝试在当前 WSL 自动启动本地 LarkSync 后端...")
            ok, message = ensure_local_backend(
                auto_install_deps=options.auto_install_backend_deps
            )
            print(message)
            if ok:
                diagnostics = diagnose_wsl_endpoints()
                selected = select_reachable_base_url(diagnostics)
                _print_diagnostics(diagnostics)
        if not selected:
            print("未找到可达的 LarkSync 服务地址（:8000）。请先在 Windows 侧启动 LarkSync。")
            print("排查建议：")
            print("  1) Windows 端确认 LarkSync 后端已启动。")
            print("  2) Windows 端若手动设置过 LARKSYNC_BACKEND_BIND_HOST=127.0.0.1，请移除该变量或改为 0.0.0.0 后重启 LarkSync。")
            print("  3) 放行 Windows 防火墙 TCP 8000（WSL 网段）。")
            return 2
        print(f"自动选择可达地址: {selected}")
        final_args = _inject_base_url(final_args, selected)

    final_args = ensure_remote_allow_flag(final_args)
    return _run_inner_helper(final_args)


if __name__ == "__main__":
    raise SystemExit(main())
```

