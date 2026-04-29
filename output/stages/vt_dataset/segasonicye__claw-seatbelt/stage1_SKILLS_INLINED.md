# Claw Seatbelt 🛡️ (OpenClaw 安全带)

这是一款为你修改 `openclaw.json` 准备的“安全带”。它不像普通插件那样全天候运行，而是只在你需要修改配置并备份时，提供 10 秒的自动回滚保护。

## 特色功能
- **按需保护**：仅在运行备份脚本时触发，不浪费系统资源。
- **10秒无敌险**：修改配置后若 Gateway 无法在 10 秒内恢复，自动回退到最新备份并重启。
- **极简设计**：无需复杂配置，即装即用。

## Usage
The skill primarily runs as a background watchdog.

### Manual Check
```bash
./bin/watchdog.sh
```

## How it works
1. Probes the local Gateway status.
2. If down, captures the current "broken" config for debugging.
3. Locates the most recent timestamped backup in `~/.openclaw/backups/`.
4. Restores and restarts the Gateway service.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "segasonicye",
  "slug": "claw-seatbelt",
  "displayName": "Claw Seatbelt",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771642425946,
    "commit": "https://github.com/openclaw/skills/commit/10049c7c78fff0becb59122be39afb0c0730a679"
  },
  "history": []
}
```

### bin/watchdog.sh

```shell
#!/bin/bash
# OpenClaw Gateway 守卫脚本 (watchdog.sh)
# 功能：检测 Gateway 是否运行，若连接失败则自动回滚最新的备份配置并重启

CONFIG_DIR="$HOME/.openclaw"
CONFIG_FILE="$CONFIG_DIR/openclaw.json"
BACKUP_DIR="$CONFIG_DIR/backups"
LOG_FILE="/tmp/openclaw-watchdog.log"

echo "[$(date)] Watchdog starting..." >> "$LOG_FILE"

# 1. 探测 Gateway 状态
# 尝试使用 openclaw status --probe 进行深探测
if ! openclaw gateway status --json | grep -q '"state": "active"'; then
    echo "[$(date)] ⚠️ Gateway detected as DOWN or UNREACHABLE." >> "$LOG_FILE"
    
    # 2. 查找最新的有效备份
    LATEST_BACKUP=$(ls -t "$BACKUP_DIR"/openclaw-*.json 2>/dev/null | head -n 1)
    
    if [ -n "$LATEST_BACKUP" ]; then
        echo "[$(date)] 🔄 Attempting recovery using backup: $LATEST_BACKUP" >> "$LOG_FILE"
        
        # 3. 执行回滚 (先备份坏掉的，以防万一)
        cp "$CONFIG_FILE" "$BACKUP_DIR/failed-config-$(date +%Y%m%d-%H%M%S).json"
        cp "$LATEST_BACKUP" "$CONFIG_FILE"
        
        # 4. 重启 Gateway
        echo "[$(date)] 🚀 Restarting Gateway..." >> "$LOG_FILE"
        openclaw gateway restart --force
        
        # 5. 验证重启
        sleep 5
        if openclaw gateway status --json | grep -q '"state": "active"'; then
            echo "[$(date)] ✅ Recovery SUCCESSFUL." >> "$LOG_FILE"
            # 这里可以根据需要添加通知逻辑 (如 pushbullet 或 imessage)
        else
            echo "[$(date)] ❌ Recovery FAILED. Manual intervention required." >> "$LOG_FILE"
        fi
    else
        echo "[$(date)] ❌ No backup files found in $BACKUP_DIR. Cannot recover." >> "$LOG_FILE"
    fi
else
    # echo "[$(date)] Gateway is healthy." >> "$LOG_FILE"
    exit 0
fi
```

### skill.json

```json
{
  "name": "claw-seatbelt",
  "version": "0.1.0",
  "description": "OpenClaw configuration safety belt with 10s auto-rollback protection",
  "author": "sonic & 小叶助手",
  "type": "skill",
  "entry": "SKILL.md",
  "files": [
    "bin/watchdog.sh"
  ]
}
```

