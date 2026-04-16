---
name: clawdog-backup
version: 1.0.0
description: 狗蛋备份恢复技能。备份 OpenClaw 核心文件（SOUL.md, AGENTS.md, IDENTITY.md, USER.md, TOOLS.md）和记忆层（memory/）到 OneDrive，支持实时监控备份和定时备份，可从云端恢复。
---

# ClawDog Backup
Version: 1.0.1

**狗蛋备份恢复技能** — 备份和恢复 OpenClaw 的核心文件和记忆到 OneDrive。

## 功能

- **核心层备份**：实时监控 `SOUL.md`, `AGENTS.md`, `IDENTITY.md`, `USER.md`, `TOOLS.md`，文件修改时自动备份
- **记忆层备份**：每周定时备份 `memory/` 目录
- **云端同步**：备份自动同步到 OneDrive `/备份/OpenClaw/`
- **恢复功能**：从 OneDrive 恢复备份到指定目录

## 备份内容

| 类型 | 内容 | 触发方式 |
|------|------|----------|
| 核心层 | SOUL.md, AGENTS.md, IDENTITY.md, USER.md, TOOLS.md | 文件修改实时触发 |
| 记忆层 | memory/ | 每周日 UTC 23:00 |

## 使用方法

### 备份

核心层文件修改后自动备份（需要启动 inotify 监控）：
```bash
# 启动核心层监控（后台运行）
nohup /root/.openclaw/workspace/skills/clawdog-backup/scripts/backup-core.sh > /root/.openclaw/backup/inotify.log 2>&1 &
```

手动触发记忆层备份：
```bash
/root/.openclaw/workspace/skills/clawdog-backup/scripts/backup-memory.sh
```

### 恢复（从 OneDrive）

```bash
# 测试恢复（不覆盖）
/root/.openclaw/workspace/skills/clawdog-backup/scripts/restore.sh --all --dry-run

# 恢复核心层到工作区
/root/.openclaw/workspace/skills/clawdog-backup/scripts/restore.sh --core

# 恢复所有到工作区
/root/.openclaw/workspace/skills/clawdog-backup/scripts/restore.sh --all
```

### 恢复（从本地文件 - 新机器）

新机器无需 rclone，直接用备份文件恢复：

```bash
# 从本地文件夹恢复所有
./restore.sh --source /path/to/backup-files --all

# 从本地文件恢复核心层到指定目录
./restore.sh --source ./backup-files --core --target /tmp/restore
```

### 选项

| 选项 | 说明 |
|------|------|
| `--source PATH` | 本地备份文件夹（不指定则从 OneDrive 恢复） |
| `--core` | 只恢复核心层 |
| `--memory` | 只恢复记忆层 |
| `--all` | 恢复所有（默认） |
| `--date DATE` | 指定日期 (YYYYMMDD) |
| `--target DIR` | 目标目录（默认: workspace） |
| `--dry-run` | 测试模式，不实际恢复 |

## OneDrive 位置

- 路径：`OneDrive:/备份/OpenClaw/`
- 文件：
  - `goudan-core-YYYYMMDD-HHMMSS.tar.gz`
  - `goudan-memory-YYYYMMDD.tar.gz`

## 定时任务

记忆层备份已配置为每周日 UTC 23:00 执行（通过 OpenClaw cron）。

## 日志

- 核心层备份日志：`/root/.openclaw/backup/core-backup.log`
- 记忆层备份日志：`/root/.openclaw/backup/memory-backup.log`
- 恢复日志：`/root/.openclaw/backup/restore.log`
- inotify 监控日志：`/root/.openclaw/backup/inotify.log`

## 依赖

- rclone（已配置 OneDrive）
- inotify-tools（核心层实时监控）
- tar

## 注意事项

- 首次使用需要配置 rclone 和 OneDrive
- 核心层监控需要后台运行
- 恢复时默认不覆盖已存在的文件（用 `cp -n`）

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michael-crazy",
  "slug": "clawdog-backup",
  "displayName": "Clawdog Backup",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771514129487,
    "commit": "https://github.com/openclaw/skills/commit/47aebd47283fd20e09cabf219f12d55b4e8352a8"
  },
  "history": []
}
```

### scripts/backup-core.sh

```shell
#!/bin/bash
# 狗蛋核心层备份脚本 - 文件修改时触发
# 监控文件: SOUL.md, AGENTS.md, IDENTITY.md, USER.md, TOOLS.md

WORKSPACE="/root/.openclaw/workspace"
BACKUP_DIR="/root/.openclaw/backup"
ONEDRIVE="OneDrive:/备份/OpenClaw"
LOG_FILE="$BACKUP_DIR/core-backup.log"

log() {
    echo "[$(date)] $1" | tee -a $LOG_FILE
}

backup_core() {
    DATE=$(date +%Y%m%d-%H%M%S)
    log "检测到核心文件变化，开始备份..."
    
    # 打包核心层
    tar -czf $BACKUP_DIR/temp/goudan-core-$DATE.tar.gz \
        -C $WORKSPACE \
        SOUL.md AGENTS.md IDENTITY.md USER.md TOOLS.md 2>/dev/null || true
    
    # 同步到 OneDrive
    log "同步到 OneDrive..."
    if rclone copy $BACKUP_DIR/temp/ $ONEDRIVE/ --progress 2>&1 | tee -a $LOG_FILE; then
        log "✅ 核心层备份同步完成"
    else
        log "❌ 核心层备份同步失败"
    fi
    
    # 清理临时文件
    rm -rf $BACKUP_DIR/temp/*
}

# 创建临时目录
mkdir -p $BACKUP_DIR/temp

# 监控核心层文件
log "开始监控核心层文件..."
inotifywait -m -e modify,create,move \
    $WORKSPACE/SOUL.md \
    $WORKSPACE/AGENTS.md \
    $WORKSPACE/IDENTITY.md \
    $WORKSPACE/USER.md \
    $WORKSPACE/TOOLS.md 2>/dev/null | while read event; do
    backup_core
done
```

### scripts/backup-memory.sh

```shell
#!/bin/bash
# 狗蛋记忆层备份脚本 - 每周一次
# 备份 memory/ 目录

WORKSPACE="/root/.openclaw/workspace"
BACKUP_DIR="/root/.openclaw/backup"
ONEDRIVE="OneDrive:/备份/OpenClaw"
LOG_FILE="$BACKUP_DIR/memory-backup.log"

log() {
    echo "[$(date)] $1" | tee -a $LOG_FILE
}

DATE=$(date +%Y%m%d)
log "开始记忆层备份..."

# 创建临时目录
mkdir -p $BACKUP_DIR/temp

# 打包记忆层
tar -czf $BACKUP_DIR/temp/goudan-memory-$DATE.tar.gz \
    -C $WORKSPACE \
    memory/ 2>/dev/null || true

# 同步到 OneDrive
log "同步到 OneDrive..."
if rclone copy $BACKUP_DIR/temp/ $ONEDRIVE/ --progress 2>&1 | tee -a $LOG_FILE; then
    log "✅ 记忆层备份同步完成"
else
    log "❌ 记忆层备份同步失败"
fi

# 清理临时文件
rm -rf $BACKUP_DIR/temp/*

# 保留本地最近 30 天
find $BACKUP_DIR -name "goudan-memory-*.tar.gz" -mtime +30 -delete 2>/dev/null || true
```

### scripts/restore.sh

```shell
#!/bin/bash
# 狗蛋恢复脚本
# 支持从 OneDrive 或本地文件恢复

set -e

ONEDRIVE="OneDrive:/备份/OpenClaw"
BACKUP_DIR="/root/.openclaw/backup"
TEMP_DIR="/root/.openclaw/backup/restore-temp"
LOG_FILE="$BACKUP_DIR/restore.log"

log() {
    echo "[$(date)] $1" | tee -a $LOG_FILE
}

usage() {
    echo "用法: $0 [选项]"
    echo ""
    echo "选项:"
    echo "  --source PATH    本地备份文件夹路径 (可选，不指定则从 OneDrive 恢复)"
    echo "  --core          只恢复核心层 (SOUL.md, AGENTS.md, IDENTITY.md, USER.md, TOOLS.md)"
    echo "  --memory        只恢复记忆层 (memory/)"
    echo "  --all           恢复所有 (默认)"
    echo "  --date DATE     指定日期备份 (格式: YYYYMMDD, 默认最新)"
    echo "  --target DIR    恢复目标目录 (默认: /root/.openclaw/workspace)"
    echo "  --dry-run       测试模式，不实际恢复"
    echo ""
    echo "示例:"
    echo "  # 从 OneDrive 恢复 (默认)"
    echo "  $0 --all --dry-run"
    echo ""
    echo "  # 从本地文件恢复 (新机器无需 rclone)"
    echo "  $0 --source /path/to/backup/files --all"
    echo ""
    echo "  # 从本地文件恢复核心层"
    echo "  $0 --source ./backup-files --core --target /tmp/restore"
}

# 解析参数
MODE="all"
DATE=""
TARGET="/root/.openclaw/workspace"
DRY_RUN=false
SOURCE=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --source)
            SOURCE="$2"
            shift 2
            ;;
        --core)
            MODE="core"
            shift
            ;;
        --memory)
            MODE="memory"
            shift
            ;;
        --all)
            MODE="all"
            shift
            ;;
        --date)
            DATE="$2"
            shift 2
            ;;
        --target)
            TARGET="$2"
            shift 2
            ;;
        --dry-run)
            DRY_RUN=true
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "未知选项: $1"
            usage
            exit 1
            ;;
    esac
done

log "========== 开始恢复 =========="
log "模式: $MODE"
log "目标: $TARGET"
log "日期: ${DATE:-最新}"
log "来源: ${SOURCE:-OneDrive}"
log "测试模式: $DRY_RUN"

# 创建临时目录
mkdir -p $TEMP_DIR

# 从本地文件恢复
restore_from_local() {
    local file=$1
    local dest=$2
    
    if [ -f "$file" ]; then
        log "找到备份文件: $file"
        if [ "$DRY_RUN" = true ]; then
            log "[测试] 会解压到 $dest"
        else
            log "解压到临时目录..."
            tar -xzf "$file" -C $TEMP_DIR/
            log "复制到目标目录..."
            cp -n $TEMP_DIR/*/$dest $TARGET/ 2>/dev/null || true
        fi
    else
        log "文件不存在: $file"
    fi
}

# 从 OneDrive 恢复
restore_from_onedrive() {
    local pattern=$1
    local file
    
    if [ -n "$DATE" ]; then
        file="goudan-$pattern-$DATE.tar.gz"
    else
        file=$(rclone lsf $ONEDRIVE/ 2>/dev/null | grep "goudan-$pattern-" | sort | tail -1)
    fi
    
    if [ -n "$file" ]; then
        log "找到备份: $file"
        if [ "$DRY_RUN" = true ]; then
            log "[测试] 会恢复 $pattern 层"
        else
            log "下载备份..."
            rclone copy "$ONEDRIVE/$file" $TEMP_DIR/
            log "解压..."
            tar -xzf $TEMP_DIR/$file -C $TEMP_DIR/
            log "复制到目标目录..."
        fi
    else
        log "未找到 $pattern 备份"
        return 1
    fi
}

# 核心层恢复
if [ "$MODE" = "core" ] || [ "$MODE" = "all" ]; then
    if [ -n "$SOURCE" ]; then
        # 从本地恢复
        if [ -n "$DATE" ]; then
            restore_from_local "$SOURCE/goudan-core-$DATE.tar.gz" "SOUL.md"
            restore_from_local "$SOURCE/goudan-core-$DATE.tar.gz" "AGENTS.md"
            restore_from_local "$SOURCE/goudan-core-$DATE.tar.gz" "IDENTITY.md"
            restore_from_local "$SOURCE/goudan-core-$DATE.tar.gz" "USER.md"
            restore_from_local "$SOURCE/goudan-core-$DATE.tar.gz" "TOOLS.md"
        else
            CORE_FILE=$(ls -t $SOURCE/goudan-core-*.tar.gz 2>/dev/null | head -1)
            if [ -n "$CORE_FILE" ]; then
                restore_from_local "$CORE_FILE" "SOUL.md"
                restore_from_local "$CORE_FILE" "AGENTS.md"
                restore_from_local "$CORE_FILE" "IDENTITY.md"
                restore_from_local "$CORE_FILE" "USER.md"
                restore_from_local "$CORE_FILE" "TOOLS.md"
            fi
        fi
    else
        # 从 OneDrive 恢复
        restore_from_onedrive "core"
        if [ "$DRY_RUN" = false ]; then
            cp -n $TEMP_DIR/*/SOUL.md $TARGET/ 2>/dev/null || true
            cp -n $TEMP_DIR/*/AGENTS.md $TARGET/ 2>/dev/null || true
            cp -n $TEMP_DIR/*/IDENTITY.md $TARGET/ 2>/dev/null || true
            cp -n $TEMP_DIR/*/USER.md $TARGET/ 2>/dev/null || true
            cp -n $TEMP_DIR/*/TOOLS.md $TARGET/ 2>/dev/null || true
        fi
    fi
    log "✅ 核心层恢复完成"
fi

# 记忆层恢复
if [ "$MODE" = "memory" ] || [ "$MODE" = "all" ]; then
    if [ -n "$SOURCE" ]; then
        # 从本地恢复
        if [ -n "$DATE" ]; then
            restore_from_local "$SOURCE/goudan-memory-$DATE.tar.gz" "memory/"
        else
            MEMORY_FILE=$(ls -t $SOURCE/goudan-memory-*.tar.gz 2>/dev/null | head -1)
            if [ -n "$MEMORY_FILE" ]; then
                restore_from_local "$MEMORY_FILE" "memory/"
            fi
        fi
    else
        # 从 OneDrive 恢复
        restore_from_onedrive "memory"
        if [ "$DRY_RUN" = false ]; then
            cp -rn $TEMP_DIR/*/memory/ $TARGET/ 2>/dev/null || true
        fi
    fi
    log "✅ 记忆层恢复完成"
fi

# 清理
rm -rf $TEMP_DIR

log "========== 恢复完成 =========="
```

