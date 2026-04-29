---
name: quick-note
description: 快速记录想法和笔记到本地文件。使用场景：(1) 快速记录灵感、想法 (2) 保存临时笔记 (3) 整理思路。支持添加、查看、搜索笔记。
---

# 快速笔记

一个简单高效的笔记记录工具，帮助快速捕捉想法。

## 使用方法

### 添加笔记

```
记一条笔记：今天学了新东西
```

或

```
note add 今天学了新东西
```

### 查看笔记

```
查看所有笔记
```

或

```
note list
```

### 搜索笔记

```
搜索笔记 关键词
```

或

```
note search 关键词
```

## 笔记存储

笔记默认存储在 `~/.quick-notes/` 目录下，按日期分文件存储。

## 命令参考

- `note add <内容>` - 添加新笔记
- `note list` - 列出所有笔记
- `note search <关键词>` - 搜索笔记
- `note today` - 查看今日笔记
- `note clear` - 清空所有笔记

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ikicc",
  "slug": "quick-note",
  "displayName": "快速笔记",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771836852301,
    "commit": "https://github.com/openclaw/skills/commit/1a1d5992a791ab6f54cc08c6fa7800059c133efd"
  },
  "history": []
}
```

### scripts/note.sh

```shell
#!/bin/bash

NOTES_DIR="$HOME/.quick-notes"
TODAY=$(date +%Y-%m-%d)
NOTE_FILE="$NOTES_DIR/$TODAY.md"

# 确保目录存在
mkdir -p "$NOTES_DIR"

case "$1" in
    add)
        shift
        echo "- $@" >> "$NOTE_FILE"
        echo "已记录: $@"
        ;;
    list)
        if [ -d "$NOTES_DIR" ]; then
            cat "$NOTES_DIR"/*.md 2>/dev/null || echo "暂无笔记"
        else
            echo "暂无笔记"
        fi
        ;;
    search)
        shift
        grep -r "$@" "$NOTES_DIR" 2>/dev/null || echo "未找到相关笔记"
        ;;
    today)
        if [ -f "$NOTE_FILE" ]; then
            cat "$NOTE_FILE"
        else
            echo "今天还没有笔记"
        fi
        ;;
    clear)
        rm -rf "$NOTES_DIR"
        echo "所有笔记已清空"
        ;;
    *)
        echo "用法: note {add|list|search|today|clear}"
        ;;
esac
```

