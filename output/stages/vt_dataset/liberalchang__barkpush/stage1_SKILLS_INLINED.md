---
name: bark-push
description: 智能 Bark 推送助手，支持多用户管理、智能内容识别、历史记录追踪和消息更新功能
homepage: https://bark.day.app
emoji: 🔔
metadata:
  clawdbot:
    config:
      requiredEnv: []
      stateDirs:
        - .bark-push
      example: |
        # 推送文本消息给单个用户
        bark-push --user alice --content "会议将在10分钟后开始"
        
        # 推送图片给多个用户
        bark-push --user alice,bob --content "https://example.com/image.png"
        
        # 推送带标题的消息给全部用户
        bark-push --user all --title "系统通知" --content "服务器将在今晚维护"
        
        # 更新已推送的消息
        bark-push --update <push_id> --user alice --content "会议时间改为15分钟后"
        
        # 查看帮助信息
        bark-push --help-skill
---

# Bark Push Skill

🔔 智能 Bark 推送助手，为您提供便捷、灵活的消息推送服务。

## 功能特性

### 🎯 智能内容识别
自动识别您发送的内容类型，以最优方式推送：
- **纯图片**：直接推送图片 URL（使用 `image` 参数）
- **纯链接**：直接推送链接（使用 `url` 参数）
- **纯文本**：推送文本内容（使用 `body` 参数）
- **混合内容**：自动整理为 Markdown 格式

### 👥 多用户管理
- 支持单用户推送：`--user alice`
- 支持多用户推送：`--user alice,bob,charlie`
- 支持全员推送：`--user all`
- 使用别名简化操作，无需记忆复杂的 device_key
- 未指定用户时智能提示可用用户列表

### 📝 智能标题生成
- 用户未输入标题时，自动根据内容生成 title 和 subtitle
- 用户指定标题时，优先使用用户提供的标题

### 📂 分组管理
- 支持查询和使用 Bark 分组功能
- 可指定消息分组或使用默认分组
- 分组不存在时自动使用默认分组

### 🔄 历史记录与更新
- 保存推送历史记录（推送 ID、用户、参数等）
- 支持查询历史并更新已推送的消息内容
- 支持删除已推送的消息
- 历史记录自动管理，超过限制自动删除最旧记录

### ⚙️ 灵活参数配置
通过 JSON 配置文件管理默认推送参数：
- **level**：消息级别（passive/active/time-sensitive/critical）
- **volume**：警告通知音量（0-10）
- **badge**：应用角标数字
- **sound**：通知声音
- **icon**：自定义图标 URL
- **call**：是否呼叫
- **autoCopy**：是否自动复制
- **copy**：复制到剪贴板的内容
- **isArchive**：是否自动归档
- **action**：自定义动作

用户指定的参数优先于默认配置。

### 📊 智能结果反馈
根据操作结果返回清晰的信息：
- **推送成功**：显示推送 ID、成功用户列表、参数摘要、内容简要
- **推送失败**：显示失败原因、失败用户列表、参数摘要、内容简要
- **指令错误**：显示错误原因、解析的参数列表、内容简要

## 快速开始

### 配置文件

首次使用前，创建配置文件 `config.json`：

```json
{
  "default_push_url": "https://api.day.app",
  "ciphertext": "",
  "users": {
    "alice": "your_device_key_1",
    "bob": "your_device_key_2"
  },
  "defaults": {
    "level": "active",
    "volume": 10,
    "badge": 1,
    "sound": "bell",
    "icon": "",
    "group": "default",
    "call": false,
    "autoCopy": false,
    "copy": "",
    "isArchive": true,
    "action": ""
  },
  "groups": ["work", "personal", "urgent"],
  "history_limit": 100,
  "enable_update": true
}
```

### 基本使用

```bash
# 推送简单文本消息
bark-push --user alice --content "Hello, World!"

# 推送带标题的消息
bark-push --user alice --title "重要通知" --content "会议将在10分钟后开始"

# 推送图片
bark-push --user bob --content "https://example.com/photo.jpg"

# 推送给多个用户
bark-push --user alice,bob --title "团队通知" --content "项目已上线"

# 推送给所有用户
bark-push --user all --title "系统公告" --content "服务器维护通知"

# 指定消息级别
bark-push --user alice --content "紧急事件" --level critical

# 指定分组
bark-push --user alice --content "工作提醒" --group work

# 更新已推送的消息
bark-push --update abc123 --user alice --content "会议时间改为15分钟后"

# 删除已推送的消息
bark-push --delete abc123 --user alice

# 查看历史记录
bark-push --list-history --history-limit 20

# 查看用户列表
bark-push --list-users

# 查看帮助信息
bark-push --help-skill
```

## 命令行参数

### 基本参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--config` | 配置文件路径 | `--config ./config.json` |
| `--user, -u` | 指定推送用户（别名或 device_key） | `--user alice` |
| `--title, -t` | 消息标题 | `--title "重要通知"` |
| `--subtitle` | 消息副标题 | `--subtitle "10分钟后"` |
| `--content, -c` | 消息内容 | `--content "消息内容"` |
| `--group` | 指定分组 | `--group work` |
| `--help-skill` | 显示帮助信息 | `--help-skill` |

### 推送参数

| 参数 | 说明 | 取值范围 |
|------|------|----------|
| `--level` | 消息级别 | passive, active, time-sensitive, critical |
| `--volume` | 音量 | 0-10 |
| `--badge` | 角标数字 | 整数 |
| `--sound` | 通知声音 | bell, chime, glass 等 |
| `--icon` | 图标 URL | 完整的 HTTPS URL |
| `--call` | 是否呼叫 | 1/0/true/false |
| `--autoCopy` | 自动复制 | 1/0/true/false |
| `--copy` | 复制内容 | 字符串 |
| `--isArchive` | 自动归档 | 1/0/true/false |
| `--action` | 自定义动作 | JSON 字符串 |
| `--ciphertext` | 加密密文 | 字符串 |

### 操作参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--update` | 更新已推送的消息 | `--update abc123` |
| `--delete` | 删除已推送的消息 | `--delete abc123` |
| `--list-users` | 列出所有用户 | `--list-users` |
| `--list-groups` | 列出所有分组 | `--list-groups` |
| `--list-history` | 列出历史记录 | `--list-history --history-limit 20` |
| `--history-limit` | 历史列表条数 | `--history-limit 20` |

## 配置说明

### 用户别名配置

在 `config.json` 的 `users` 字段中配置用户别名：

```json
{
  "users": {
    "alice": "device_key_alice_123",
    "bob": "device_key_bob_456",
    "charlie": "device_key_charlie_789"
  }
}
```

### 默认参数配置

在 `config.json` 的 `defaults` 字段中配置默认推送参数：

```json
{
  "defaults": {
    "level": "active",
    "volume": 10,
    "badge": 1,
    "sound": "bell",
    "group": "default"
  }
}
```

### 分组配置

在 `config.json` 的 `groups` 字段中定义可用分组：

```json
{
  "groups": ["work", "personal", "urgent", "family"]
}
```

### 历史记录限制

在 `config.json` 的 `history_limit` 字段中设置历史记录保存数量：

```json
{
  "history_limit": 100
}
```

### 加密密文配置
```json
{
  "ciphertext": "your_encryption_key"
}
```

## 使用场景

### 场景 1：日常提醒
```bash
bark-push --user alice --content "别忘了下午3点的会议"
```

### 场景 2：系统监控告警
```bash
bark-push --user all --title "服务器告警" --content "CPU使用率超过90%" --level critical --sound alarm
```

### 场景 3：团队协作通知
```bash
bark-push --user alice,bob,charlie --title "项目进度" --content "前端开发已完成，请开始测试" --group work
```

### 场景 4：图片分享
```bash
bark-push --user bob --content "https://example.com/screenshot.png"
```

### 场景 5：消息更新
```bash
# 首次推送
bark-push --user alice --content "会议将在10分钟后开始"
# 返回推送 ID：abc123

# 更新消息
bark-push --update abc123 --user alice --content "会议时间改为15分钟后"
```

## 故障排查

### 配置文件找不到
如果提示配置文件不存在，请在当前目录或 `~/.bark-push/` 目录下创建 `config.json` 文件。

### 推送失败
1. 检查网络连接是否正常
2. 验证 device_key 是否正确
3. 确认 Bark 服务地址是否可访问
4. 查看错误日志获取详细信息

### 用户不存在
如果提示用户不存在，使用 `--list-users` 命令查看可用用户列表，并在 `config.json` 中添加用户配置。

### 历史记录不可用
确保 `~/.bark-push/` 目录具有写入权限，历史记录文件会自动创建。

## 高级功能

### 加密推送
如果配置了 `ciphertext`，所有推送将使用加密方式发送：

```json
{
  "ciphertext": "your_encryption_key"
}
```

### 自定义动作
支持 Bark 的自定义动作功能，可以在通知中添加交互按钮：

```bash
bark-push --user alice --content "是否同意?" --action '{"action":"confirm","text":"同意"}'
```

### 批量推送
使用脚本批量推送消息：

```bash
#!/bin/bash
for user in alice bob charlie; do
  bark-push --user $user --content "批量通知消息"
done
```

## 贡献指南

欢迎提交问题和改进建议！

## 许可证

MIT License

## 相关链接

- [Bark 官方网站](https://bark.day.app)
- [Bark API 文档](https://bark.day.app/#/tutorial)
- [ClawHub 项目](https://clawhub.ai)

## [Additional Markdown]

### docs/architecture.md

# Bark Push Skill - Python 模块架构设计

## 模块概览

Bark Push Skill 采用模块化架构设计，将功能划分为 7 个独立模块，每个模块负责特定的职责，通过清晰的接口进行交互。

### 模块关系图

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                              │
│                   (命令行入口 CLI Entry)                       │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  command_handler.py                          │
│                   (命令处理器 Command Handler)                 │
│  解析命令 → 路由到相应模块 → 整合结果 → 返回格式化输出          │
└────┬────────┬─────────┬─────────┬─────────┬────────┬────────┘
     │        │         │         │         │        │
     ▼        ▼         ▼         ▼         ▼        ▼
┌─────────┐ ┌────────┐ ┌───────┐ ┌────────┐ ┌──────┐ ┌──────┐
│ config  │ │content │ │ user  │ │history │ │bark  │ │utils │
│_manager │ │_parser │ │_mgr   │ │_manager│ │_api  │ │      │
└─────────┘ └────────┘ └───────┘ └────────┘ └──────┘ └──────┘
     │                     │         │         │
     └─────────────────────┴─────────┴─────────┘
                           │
                           ▼
              ┌─────────────────────────┐
              │   config.json           │
              │   history.json          │
              │   (数据持久化)           │
              └─────────────────────────┘
```

## 模块职责详细设计

### 1. main.py - 主入口模块

**职责**：
- 作为命令行工具的入口点
- 解析命令行参数（使用 argparse）
- 调用 CommandHandler 处理用户命令
- 格式化输出结果到控制台
- 处理全局异常和错误日志

**主要功能**：
```
- parse_arguments() - 解析命令行参数
- main() - 主函数入口
- format_output() - 格式化输出结果
- handle_exception() - 全局异常处理
```

**依赖关系**：
- 依赖：command_handler.py, utils.py
- 被依赖：无（顶层模块）

**设计要点**：
- 使用 argparse 构建清晰的命令行接口
- 支持 --help, --version 等标准参数
- 提供友好的错误提示和使用示例
- 支持详细日志模式（--verbose）

---

### 2. command_handler.py - 命令处理器模块

**职责**：
- 解析用户命令类型（push, update, delete, list, help）
- 验证命令参数的完整性和有效性
- 调度相应模块处理具体业务逻辑
- 整合各模块返回的结果
- 返回统一格式的结果对象

**主要功能**：
```
CommandHandler 类：
- handle(command, args) - 主处理函数
- handle_push(args) - 处理推送命令
- handle_update(args) - 处理更新命令
- handle_delete(args) - 处理删除命令
- handle_list(args) - 处理列表查询命令
- handle_help(args) - 处理帮助命令
- validate_args(command, args) - 验证参数
- build_result(status, message, data) - 构建结果对象
```

**依赖关系**：
- 依赖：config_manager, content_parser, user_manager, history_manager, bark_api, utils
- 被依赖：main.py

**设计要点**：
- 命令路由采用字典映射实现（command -> handler_method）
- 参数验证独立于业务逻辑，便于测试
- 结果对象统一格式：{ success, message, data, error_details }
- 支持批量操作（多用户推送）

**命令类型枚举**：
```python
class CommandType(Enum):
    PUSH = "push"           # 推送新消息
    UPDATE = "update"       # 更新已推送的消息
    DELETE = "delete"       # 删除已推送的消息
    LIST_USERS = "list_users"       # 列出所有用户
    LIST_GROUPS = "list_groups"     # 列出所有分组
    LIST_HISTORY = "list_history"   # 列出历史记录
    HELP = "help"           # 显示帮助信息
```

---

### 3. config_manager.py - 配置管理模块

**职责**：
- 加载和解析 config.json 配置文件
- 验证配置文件的完整性和有效性
- 提供配置项的读取接口
- 支持配置文件不存在时创建默认配置
- 提供配置热更新功能（可选）

**主要功能**：
```
ConfigManager 类：
- load_config(config_path) - 加载配置文件
- validate_config() - 验证配置完整性
- get_default_push_url() - 获取默认推送地址
- get_users() - 获取用户别名映射
- get_user_device_key(alias) - 获取指定用户的 device_key
- get_defaults() - 获取默认参数字典
- get_groups() - 获取分组列表
- get_ciphertext() - 获取加密密文
- get_history_limit() - 获取历史记录限制
- is_update_enabled() - 检查是否启用更新功能
- create_default_config(path) - 创建默认配置文件
```

**依赖关系**：
- 依赖：utils.py（用于文件操作和 JSON 解析）
- 被依赖：command_handler, user_manager, bark_api, history_manager

**设计要点**：
- 单例模式确保配置只加载一次
- 配置加载失败时提供友好的错误提示和默认配置示例
- 支持环境变量覆盖配置项（如 BARK_PUSH_URL）
- 配置验证使用 JSON Schema 验证器

**配置路径优先级**：
```
1. 命令行参数指定的路径（--config）
2. 当前工作目录的 config.json
3. ~/.bark-push/config.json（用户主目录）
4. 如果都不存在，创建默认配置到 ~/.bark-push/config.json
```

---

### 4. bark_api.py - Bark API 调用模块

**职责**：
- 封装 Bark API 的 HTTP 请求逻辑
- 构建推送 URL（包含所有参数）
- 处理 URL 编码和特殊字符转义
- 发送 HTTP GET 请求并解析响应
- 实现重试机制和超时控制
- 处理网络异常和 API 错误

**主要功能**：
```
BarkAPI 类：
- push(device_key, title, body, **params) - 发送推送
- build_url(device_key, title, body, **params) - 构建推送 URL
- send_request(url, retries=3, timeout=10) - 发送 HTTP 请求
- parse_response(response) - 解析 API 响应
- handle_error(error) - 处理请求错误
```

**依赖关系**：
- 依赖：requests 库, utils.py
- 被依赖：command_handler

**设计要点**：
- 使用 urllib.request 发送 HTTP POST JSON 请求
- 请求体使用 JSON 编码并设置 Content-Type
- 重试策略：指数退避（1s, 2s, 4s），最多 3 次
- 超时设置：连接超时 5s，读取超时 10s
- 响应状态码处理：200 成功，400 参数错误，500 服务器错误

**Bark API 参数映射**：
```python
BARK_PARAMS = {
    'title': str,           # 标题
    'body': str,            # 正文
    'level': str,           # 级别
    'badge': int,           # 角标
    'sound': str,           # 声音
    'icon': str,            # 图标 URL
    'group': str,           # 分组
    'url': str,             # 点击后打开的 URL
    'image': str,           # 图片 URL
    'copy': str,            # 复制内容
    'autoCopy': bool,       # 自动复制
    'call': bool,           # 呼叫
    'isArchive': bool,      # 归档
    'volume': int,          # 音量
    'ciphertext': str,      # 加密密文
}
```

**请求示例**：
```
POST https://api.day.app/push
Content-Type: application/json; charset=utf-8

{"device_key":"xxx","title":"标题","body":"内容"}
```

---

### 5. content_parser.py - 内容识别模块

**职责**：
- 识别用户输入的内容类型（纯图片、纯链接、纯文本、混合）
- 提取内容中的图片 URL、链接 URL 和文本片段
- 对混合内容生成 Markdown 格式输出
- 提供自动标题生成功能（基于内容摘要）
- 为不同内容类型选择最优推送方式

**主要功能**：
```
ContentParser 类：
- parse(raw_content) - 解析原始内容
- detect_content_type(content) - 检测内容类型
- extract_images(content) - 提取图片 URL
- extract_urls(content) - 提取链接 URL
- extract_text(content) - 提取文本内容
- format_as_markdown(images, urls, text) - 格式化为 Markdown
- generate_title(content) - 自动生成标题
- generate_subtitle(content) - 自动生成副标题
```

**依赖关系**：
- 依赖：utils.py（正则表达式工具）
- 被依赖：command_handler

**设计要点**：
- 使用正则表达式识别 URL 和图片 URL 模式
- 图片 URL 模式：`https?://.*\.(jpg|jpeg|png|gif|webp|bmp)`
- 链接 URL 模式：`https?://[^\s]+`
- 内容类型优先级：纯图片 > 纯链接 > 纯文本 > 混合
- 标题生成：取内容前 20 字符（中文）或前 50 字符（英文）
- Markdown 格式化：图片使用 `![](url)`，链接使用 `[](url)`

**内容类型判断逻辑**：
```python
def detect_content_type(content: str) -> ContentType:
    images = extract_images(content)
    urls = extract_urls(content)
    text = extract_text(content)
    
    if images and not urls and not text:
        return ContentType.IMAGE_ONLY
    elif urls and not images and not text:
        return ContentType.URL_ONLY
    elif text and not images and not urls:
        return ContentType.TEXT_ONLY
    else:
        return ContentType.MIXED
```

**ParsedContent 数据结构**：
```python
@dataclass
class ParsedContent:
    content_type: ContentType    # 内容类型
    images: List[str]            # 图片 URL 列表
    urls: List[str]              # 链接 URL 列表
    text: str                    # 文本内容
    markdown: Optional[str]      # Markdown 格式（混合内容时）
    auto_title: str              # 自动生成的标题
    auto_subtitle: str           # 自动生成的副标题
```

---

### 6. history_manager.py - 历史记录管理模块

**职责**：
- 加载和保存 history.json 历史记录文件
- 实现推送记录的增加、查询、更新和删除操作
- 维护 FIFO 队列，超过限制自动删除最旧记录
- 提供按 push_id 和 device_key 的快速查询
- 维护内存索引，提高查询性能

**主要功能**：
```
HistoryManager 类：
- load_history(history_path) - 加载历史记录
- save_history() - 保存历史记录到文件
- add_record(record) - 添加新记录
- get_record(push_id) - 根据 ID 获取记录
- update_record(push_id, updates) - 更新记录
- delete_record(push_id) - 删除记录
- query_by_user(user_alias) - 查询指定用户的记录
- query_by_time_range(start, end) - 查询时间范围内的记录
- get_recent_records(limit) - 获取最近的记录
- cleanup_old_records() - 清理超过限制的旧记录
- build_index() - 构建内存索引
```

**依赖关系**：
- 依赖：utils.py, config_manager.py
- 被依赖：command_handler

**设计要点**：
- FIFO 策略：按 timestamp 排序，删除最旧的记录
- 内存索引：维护 push_id -> record 和 user_alias -> [push_ids] 的映射
- 文件操作：使用文件锁避免并发写入冲突
- 性能优化：查询操作优先使用索引，避免全表扫描
- 数据一致性：每次修改后立即保存到文件

**FIFO 清理逻辑**：
```python
def cleanup_old_records(self):
    """清理超过限制的旧记录"""
    limit = self.config_manager.get_history_limit()
    if len(self.records) > limit:
        # 按时间戳排序，删除最旧的记录
        self.records.sort(key=lambda r: r['timestamp'])
        removed_count = len(self.records) - limit
        self.records = self.records[removed_count:]
        self.build_index()  # 重建索引
        self.save_history()
```

**记录 ID 生成策略**：
```python
def generate_push_id() -> str:
    """生成唯一的推送 ID"""
    timestamp = int(time.time())
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"push_{timestamp}_{random_str}"
```

---

### 7. user_manager.py - 用户管理模块

**职责**：
- 解析用户别名和 device_key
- 支持单用户、多用户（逗号分隔）和全员推送（"all"）
- 验证用户存在性
- 返回用户列表供选择
- 提供别名到 device_key 的映射功能

**主要功能**：
```
UserManager 类：
- parse_users(user_input) - 解析用户输入
- get_device_keys(user_aliases) - 获取用户的 device_key 列表
- validate_users(user_aliases) - 验证用户是否存在
- list_users() - 列出所有用户
- is_all_users(user_input) - 判断是否为全员推送
- resolve_alias(alias) - 解析单个用户别名
```

**依赖关系**：
- 依赖：config_manager.py, utils.py
- 被依赖：command_handler

**设计要点**：
- 支持多种输入格式：单用户（alice）、多用户（alice,bob,charlie）、全员（all）
- 别名查找优先级：精确匹配 > 模糊匹配 > 报错
- 用户不存在时返回可用用户列表和友好提示
- 支持 device_key 直接推送（无需配置别名）

**用户解析逻辑**：
```python
def parse_users(self, user_input: str) -> List[Tuple[str, str]]:
    """
    解析用户输入，返回 (alias, device_key) 的列表
    
    Args:
        user_input: 用户输入字符串（alice, alice,bob, all, device_key_xxx）
        
    Returns:
        [(alias, device_key), ...] 列表
        
    Raises:
        ValueError: 用户不存在或输入格式错误
    """
    if user_input.lower() == 'all':
        return self.get_all_users()
    
    user_aliases = [u.strip() for u in user_input.split(',')]
    result = []
    
    for alias in user_aliases:
        device_key = self.resolve_alias(alias)
        if device_key:
            result.append((alias, device_key))
        else:
            raise ValueError(f"用户 '{alias}' 不存在，可用用户：{self.list_users()}")
    
    return result
```

---

### 8. utils.py - 工具函数模块

**职责**：
- 提供通用的工具函数
- 避免代码重复
- 封装常用的字符串处理、时间转换、URL 编码等功能

**主要功能**：
```
工具函数：
- generate_title_from_content(content, max_length) - 自动生成标题
- format_markdown(images, urls, text) - 格式化 Markdown
- timestamp_to_datetime(timestamp) - 时间戳转日期时间
- datetime_to_timestamp(datetime_str) - 日期时间转时间戳
- url_encode(text) - URL 编码
- truncate_text(text, length) - 截断文本
- validate_url(url) - 验证 URL 格式
- validate_email(email) - 验证邮箱格式
- parse_json_safely(json_str) - 安全解析 JSON
- format_file_size(size_bytes) - 格式化文件大小
- get_config_path() - 获取配置文件路径
- ensure_dir_exists(path) - 确保目录存在
```

**依赖关系**：
- 依赖：标准库（re, json, datetime, pathlib 等）
- 被依赖：所有模块

**设计要点**：
- 所有函数都是纯函数，无副作用
- 提供详细的文档字符串和类型注解
- 异常处理：返回默认值或抛出明确的异常
- 单元测试覆盖率 100%

---

## 模块交互流程

### 推送消息流程

```
1. main.py 接收命令行参数
   ↓
2. CommandHandler.handle_push() 处理推送命令
   ↓
3. ContentParser.parse() 识别内容类型
   ↓
4. UserManager.parse_users() 解析用户
   ↓
5. ConfigManager.get_defaults() 获取默认参数
   ↓
6. BarkAPI.push() 发送推送（循环多个用户）
   ↓
7. HistoryManager.add_record() 保存历史记录
   ↓
8. 返回结果给 main.py 格式化输出
```

### 更新消息流程

```
1. main.py 接收更新命令参数
   ↓
2. CommandHandler.handle_update() 处理更新命令
   ↓
3. HistoryManager.get_record() 查询历史记录
   ↓
4. 验证 push_id 和 user 是否匹配
   ↓
5. ContentParser.parse() 解析新内容
   ↓
6. BarkAPI.push() 发送新推送（使用原参数）
   ↓
7. HistoryManager.update_record() 更新历史记录
   ↓
8. 返回结果给 main.py 格式化输出
```

### 查询用户列表流程

```
1. main.py 接收列表命令
   ↓
2. CommandHandler.handle_list() 处理列表命令
   ↓
3. UserManager.list_users() 获取用户列表
   ↓
4. 返回用户列表给 main.py 格式化输出
```

## 错误处理策略

### 异常分类

```python
class BarkPushError(Exception):
    """基础异常类"""
    pass

class ConfigError(BarkPushError):
    """配置相关错误"""
    pass

class NetworkError(BarkPushError):
    """网络请求错误"""
    pass

class ValidationError(BarkPushError):
    """参数验证错误"""
    pass

class HistoryError(BarkPushError):
    """历史记录操作错误"""
    pass

class UserError(BarkPushError):
    """用户管理错误"""
    pass
```

### 错误处理原则

1. **配置错误**：提供详细的错误信息和默认配置示例，引导用户修正
2. **网络错误**：实现重试机制，记录失败详情，部分失败不影响其他用户
3. **验证错误**：返回清晰的参数错误信息和正确格式示例
4. **历史记录错误**：容错处理，记录损坏时重建索引或恢复默认状态
5. **用户错误**：返回可用用户列表，提示正确的输入格式

## 性能优化策略

### 1. 配置缓存
- ConfigManager 使用单例模式，配置只加载一次
- 配置修改后支持热更新，无需重启程序

### 2. 历史记录索引
- 维护内存索引：push_id -> record, user_alias -> [push_ids]
- 查询复杂度从 O(n) 降低到 O(1)

### 3. 并发推送
- 使用 ThreadPoolExecutor 并发向多个用户推送
- 推送时间从 O(n) 降低到 O(1)（相对于用户数）

### 4. 请求优化
- 使用 requests.Session() 复用 HTTP 连接
- 设置合理的超时时间，避免长时间等待

### 5. 文件 I/O 优化
- 历史记录批量写入，避免频繁磁盘操作
- 使用 JSON 压缩存储，减少文件大小

## 测试策略

### 单元测试

每个模块独立测试，覆盖率目标 90%+：

- **test_config_manager.py**：测试配置加载、验证、默认值处理
- **test_content_parser.py**：测试内容识别、Markdown 生成、标题生成
- **test_user_manager.py**：测试用户解析、别名解析、全员推送
- **test_history_manager.py**：测试记录增删改查、FIFO 清理、索引构建
- **test_bark_api.py**：使用 mock 测试 HTTP 请求、重试机制、响应解析
- **test_utils.py**：测试所有工具函数的边界条件

### 集成测试

测试模块间的协作：

- **test_push_workflow.py**：测试完整的推送流程
- **test_update_workflow.py**：测试消息更新流程
- **test_error_handling.py**：测试各种错误场景的处理

### 端到端测试

模拟真实用户场景：

- 推送单个用户
- 推送多个用户
- 推送全部用户
- 更新已推送的消息
- 删除已推送的消息
- 查询历史记录

## 扩展性设计

### 插件接口

预留插件接口，支持未来扩展：

```python
class BarkPushPlugin:
    """插件基类"""
    def on_before_push(self, data):
        """推送前钩子"""
        pass
    
    def on_after_push(self, result):
        """推送后钩子"""
        pass
    
    def on_error(self, error):
        """错误处理钩子"""
        pass
```

### 扩展功能建议

- **Webhook 支持**：推送结果回调到指定 URL
- **定时推送**：支持 cron 表达式定时推送
- **模板消息**：支持消息模板，快速发送常用消息
- **推送统计**：统计推送成功率、失败率、用户活跃度
- **多账户支持**：支持多个 Bark 账户管理
- **消息队列**：支持消息队列，异步推送，提高性能

## 安全配置说明

为解决敏感信息（如 device_key、ciphertext）在配置文件中明文存储的安全风险，Bark Push Skill 支持通过环境变量配置敏感信息。

### 环境变量优先级

环境变量的优先级高于 `config.json` 配置文件。如果环境变量中存在对应配置，将覆盖配置文件中的值。

### 支持的环境变量

| 环境变量名 | 描述 | 示例 |
| --- | --- | --- |
| `BARK_USERS` | JSON 格式的用户配置字符串，用于覆盖 `users` 字段 | `'{"alice": "device_key_xxx", "bob": "device_key_yyy"}'` |
| `BARK_CIPHERTEXT` | 加密推送所需的密钥，覆盖 `ciphertext` 字段 | `"my_secret_key"` |

### 配置示例

在 Linux/macOS 中：

```bash
export BARK_USERS='{"alice": "key1", "bob": "key2"}'
export BARK_CIPHERTEXT="secret"
python main.py push alice "Hello"
```

在 Windows PowerShell 中：

```powershell
$env:BARK_USERS='{"alice": "key1", "bob": "key2"}'
$env:BARK_CIPHERTEXT="secret"
python main.py push alice "Hello"
```

## 发布与安装

### 发布到 ClawHub

前置条件：仓库根目录包含 SKILL.md，并填写完整元数据。

```bash
npm i -g clawhub
clawhub login
clawhub publish ./bark_bot --slug barkpush --name "barkpush" --version 1.2.0 --changelog "更新说明"
```

### 安装到 OpenClaw

推荐使用 npx 方式：

```bash
npx clawhub@latest install barkpush
```

或使用已安装的 CLI：

```bash
clawhub install barkpush
```

## 总结

该架构设计遵循以下原则：

1. **单一职责**：每个模块只负责一个功能领域
2. **低耦合**：模块间通过接口交互，依赖关系清晰
3. **高内聚**：相关功能集中在同一模块
4. **可测试**：每个模块可独立测试
5. **可扩展**：预留扩展接口，支持插件化
6. **可维护**：代码结构清晰，注释完整

通过这种架构设计，Bark Push Skill 具备良好的可维护性、可扩展性和性能表现。

### docs/usage.md

# Bark Push Skill 使用说明

## 快速开始
### 基本推送
```bash
bark-push --user alice --content "会议将在10分钟后开始"
```

### 指定标题与副标题
```bash
bark-push --user alice --title "会议提醒" --subtitle "10分钟后" --content "请准时参加"
```

## 内容类型示例
### 纯文本
```bash
bark-push --user alice --content "今天18:00例会"
```

### 纯链接
```bash
bark-push --user alice --content "https://example.com"
```

### 纯图片
```bash
bark-push --user alice --content "https://example.com/image.png"
```

### 混合内容
```bash
bark-push --user alice --content "进度说明 https://example.com/docs 这是截图 https://example.com/image.png"
```

## 多用户与全员推送
### 多用户推送
```bash
bark-push --user alice,bob --content "双人通知"
```

### 全员推送
```bash
bark-push --user all --title "系统通知" --content "今晚维护"
```

## 分组与参数配置
### 指定分组
```bash
bark-push --user alice --group work --content "工作提醒"
```

### 级别与音量
```bash
bark-push --user alice --level critical --volume 10 --content "紧急告警"
```

### 角标与铃声
```bash
bark-push --user alice --badge 3 --sound alarm --content "新消息"
```

### 图标与复制内容
```bash
bark-push --user alice --icon "https://example.com/icon.png" --copy "验证码:123456" --content "请查收验证码"
```

### 自动复制与呼叫
```bash
bark-push --user alice --autoCopy 1 --call 1 --content "请尽快处理"
```

### 归档与自定义动作
```bash
bark-push --user alice --isArchive 1 --action '{"action":"confirm","text":"确认"}' --content "是否确认?"
```

## 更新与删除
### 更新已推送消息
```bash
bark-push --update <push_id> --user alice --content "会议时间改为15分钟后"
```

### 删除已推送消息
```bash
bark-push --delete <push_id> --user alice --content "删除该条消息"
```

## 查询与帮助
### 查看用户列表
```bash
bark-push --list-users
```

### 查看分组列表
```bash
bark-push --list-groups
```

### 查看历史记录
```bash
bark-push --list-history --history-limit 20
```

### 查看帮助
```bash
bark-push --help-skill
```

## 配置说明
### 配置文件位置
优先级如下：
1. 命令行 `--config` 指定路径
2. 当前目录 `config.json`
3. `config/config.json`
4. `~/.bark-push/config.json`

### 最小可用配置示例
```json
{
  "default_push_url": "https://api.day.app",
  "ciphertext": "",
  "users": {
    "alice": "device_key_alice_abc123"
  },
  "defaults": {
    "level": "active",
    "volume": 10,
    "badge": 1,
    "sound": "bell",
    "icon": "",
    "group": "default",
    "call": false,
    "autoCopy": false,
    "copy": "",
    "isArchive": true,
    "action": ""
  },
  "groups": ["default"],
  "history_limit": 100,
  "enable_update": true
}
```

## 说明要点
- 用户输入的参数优先于默认配置
- 未输入的参数使用 defaults 中的默认值
- 配置错误会返回明确提示信息

### tests/python_m_test_commands.md

# Python -m 测试命令清单

## 全量测试

```bash
python -m unittest discover -s tests
```

## 单模块测试

```bash
python -m unittest tests.test_bark_api
python -m unittest tests.test_config_manager
python -m unittest tests.test_content_parser
python -m unittest tests.test_history_manager
python -m unittest tests.test_user_manager
```

## 功能示例命名说明

- bark_api：Bark API 请求与响应处理
- config_manager：配置加载与类型校验
- content_parser：内容类型识别与 Markdown 生成
- history_manager：历史记录保存与裁剪
- user_manager：用户别名解析与权限约束

## 功能命令参考

```bash
bark-push --user alice --content "会议将在10分钟后开始"
bark-push --user alice --title "会议提醒" --subtitle "10分钟后" --content "请准时参加"
bark-push --user alice,bob --content "双人通知"
bark-push --user all --title "系统通知" --content "今晚维护"
bark-push --user alice --group work --content "工作提醒"
bark-push --user alice --level critical --volume 10 --content "紧急告警"
bark-push --list-users
bark-push --list-groups
bark-push --list-history --history-limit 20
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liberalchang",
  "slug": "barkpush",
  "displayName": "barkpush",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770470145470,
    "commit": "https://github.com/openclaw/skills/commit/1def7c413bf1f0a215aaf78e31badbbd94130078"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770392332065,
      "commit": "https://github.com/openclaw/skills/commit/a647d6144ad5b8f71164b261f67967fb7205b00a"
    }
  ]
}
```

### bark_push/__init__.py

```python
from .command_handler import BarkPushService, CommandResult, handle_cli_args

__all__ = [
    "BarkPushService",
    "CommandResult",
    "handle_cli_args",
]
```

### bark_push/bark_api.py

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class BarkResponse:
    ok: bool
    status_code: int
    data: dict[str, Any] | None
    error: str | None


class BarkClient:
    def __init__(self, base_url: str) -> None:
        self._base_url = base_url.rstrip("/")

    def push_json(self, payload: dict[str, Any], timeout_s: float = 10.0) -> BarkResponse:
        url = self._resolve_url(payload)
        body_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = Request(url, data=body_bytes, method="POST")
        req.add_header("Content-Type", "application/json; charset=utf-8")
        try:
            with urlopen(req, timeout=timeout_s) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                data = self._safe_json(raw)
                ok = 200 <= int(resp.status) < 300
                return BarkResponse(ok=ok, status_code=int(resp.status), data=data, error=None if ok else raw)
        except HTTPError as e:
            raw = ""
            try:
                raw = e.read().decode("utf-8", errors="replace")
            except Exception:
                raw = str(e)
            return BarkResponse(ok=False, status_code=int(getattr(e, "code", 0) or 0), data=self._safe_json(raw), error=raw)
        except URLError as e:
            return BarkResponse(ok=False, status_code=0, data=None, error=str(e))
        except Exception as e:
            return BarkResponse(ok=False, status_code=0, data=None, error=str(e))

    def _resolve_url(self, payload: dict[str, Any]) -> str:
        if payload.get("_use_push_path") is True:
            payload.pop("_use_push_path", None)
            if self._base_url.endswith("/push"):
                return self._base_url
            return f"{self._base_url}/push"
        payload.pop("_use_push_path", None)
        return self._base_url

    def _safe_json(self, raw: str) -> dict[str, Any] | None:
        raw = (raw or "").strip()
        if not raw:
            return None
        try:
            data = json.loads(raw)
            if isinstance(data, dict):
                return data
            return {"data": data}
        except Exception:
            return None
```

### bark_push/command_handler.py

```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .bark_api import BarkClient
from .config_manager import ConfigError, ConfigManager
from .content_parser import ContentParser, ContentType
from .history_manager import HistoryManager, HistoryError, new_history_record
from .user_manager import UserError, UserManager
from .utils import Preview, build_preview, compact_kv, new_push_id, to_bool


@dataclass(frozen=True)
class CommandResult:
    success: bool
    message: str
    data: dict[str, Any] | None = None

    def format_text(self) -> str:
        lines: list[str] = [self.message]
        if self.data:
            for k, v in self.data.items():
                lines.append(f"{k}：{v}")
        return "\n".join(lines)


class BarkPushService:
    def __init__(self, config_path: Path | None = None) -> None:
        self._config_mgr = ConfigManager(config_path=config_path)
        self._user_mgr = UserManager(self._config_mgr)
        self._content = ContentParser()
        history_path = self._config_mgr.state_dir / "history.json"
        self._history = HistoryManager(history_path=history_path, limit=self._config_mgr.config.history_limit)
        self._api = BarkClient(base_url=self._config_mgr.config.default_push_url)

    def list_users(self) -> CommandResult:
        aliases = self._config_mgr.list_user_aliases()
        return CommandResult(success=True, message="用户列表", data={"users": ", ".join(aliases) if aliases else "(空)"})

    def list_groups(self) -> CommandResult:
        groups = self._config_mgr.list_groups()
        return CommandResult(success=True, message="分组列表", data={"groups": ", ".join(groups) if groups else "(空)"})

    def list_history(self, limit: int = 20) -> CommandResult:
        records = self._history.list_recent(limit=limit)
        if not records:
            return CommandResult(success=True, message="历史记录为空")
        items = []
        for r in records:
            users = ",".join(r.user_aliases)
            items.append(f"{r.id} [{users}] {r.title}")
        return CommandResult(success=True, message="历史记录", data={"items": "\n".join(items)})

    def help(self) -> CommandResult:
        params = [
            "level：passive/active/time-sensitive/critical",
            "volume：0-10（critical 时生效）",
            "badge：角标数字",
            "call：1/0",
            "autoCopy：1/0",
            "copy：复制内容",
            "sound：铃声名称",
            "icon：图标 URL",
            "group：分组（需在配置 groups 中）",
            "isArchive：1/0",
            "action：none 或自定义动作字符串",
        ]
        return CommandResult(
            success=True,
            message="Bark Push 帮助",
            data={
                "用法": "bark-push --user <name|name1,name2|all> --content <文本|链接|图片> [--title 标题] [参数...]",
                "支持参数": "\n".join(params),
            },
        )

    def push(
        self,
        *,
        user: str | None,
        content: str | None,
        title: str | None,
        subtitle: str | None,
        group: str | None,
        update_id: str | None = None,
        delete_id: str | None = None,
        overrides: dict[str, Any] | None = None,
    ) -> CommandResult:
        try:
            users = self._user_mgr.resolve(user)
        except UserError as e:
            return self._error("推送指令错误", str(e), {}, Preview(kind="text", text=""))

        if update_id and not self._config_mgr.config.enable_update:
            return self._error("推送指令错误", "未启用更新功能（enable_update=false）", {}, Preview(kind="text", text=""))
        if delete_id and not self._config_mgr.config.enable_update:
            return self._error("推送指令错误", "未启用删除功能（enable_update=false）", {}, Preview(kind="text", text=""))

        target_id = update_id or delete_id
        if target_id:
            return self._push_update_or_delete(
                push_id=target_id,
                users=users,
                content=content,
                title=title,
                subtitle=subtitle,
                group=group,
                delete=bool(delete_id),
                overrides=overrides or {},
            )

        parsed = self._content.parse(content or "")
        auto_title, auto_subtitle = self._content.auto_title_subtitle(parsed)
        final_title = title if (title and title.strip()) else auto_title
        final_subtitle = subtitle if (subtitle and subtitle.strip()) else ("" if (title and title.strip()) else auto_subtitle)

        params = self._build_params(group=group, overrides=overrides or {})
        payload = self._build_payload(
            push_id=new_push_id(),
            title=final_title,
            subtitle=final_subtitle,
            parsed=parsed,
            params=params,
        )

        return self._send_to_users(users=users, push_id=payload["id"], payload=payload, parsed_params=params, parsed=parsed)

    def _push_update_or_delete(
        self,
        *,
        push_id: str,
        users: Any,
        content: str | None,
        title: str | None,
        subtitle: str | None,
        group: str | None,
        delete: bool,
        overrides: dict[str, Any],
    ) -> CommandResult:
        missing_users = [a for a in users.aliases if not self._history.has_user(push_id, a)]
        if missing_users:
            return CommandResult(
                success=False,
                message="未推送过这个消息",
                data={"id": push_id, "users": ", ".join(missing_users)},
            )

        parsed = self._content.parse(content or "")
        auto_title, auto_subtitle = self._content.auto_title_subtitle(parsed)
        final_title = title if (title and title.strip()) else auto_title
        final_subtitle = subtitle if (subtitle and subtitle.strip()) else ("" if (title and title.strip()) else auto_subtitle)

        params = self._build_params(group=group, overrides=overrides)
        payload = self._build_payload(
            push_id=push_id,
            title=final_title,
            subtitle=final_subtitle,
            parsed=parsed,
            params=params,
        )
        if delete:
            payload["delete"] = "1"

        result = self._send_to_users(users=users, push_id=push_id, payload=payload, parsed_params=params, parsed=parsed)
        if result.success and not delete:
            self._history.mark_updated(push_id)
        return result

    def _build_params(self, *, group: str | None, overrides: dict[str, Any]) -> dict[str, Any]:
        merged = self._config_mgr.merge_params(overrides)
        if group and group.strip():
            requested = group.strip()
            if self._config_mgr.is_group_valid(requested):
                merged["group"] = requested
        else:
            if not self._config_mgr.is_group_valid(str(merged.get("group", ""))):
                merged["group"] = self._config_mgr.config.defaults.group
        return self._normalize_params(merged)

    def _normalize_params(self, params: dict[str, Any]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in params.items():
            if k in {"call", "autoCopy", "isArchive"}:
                b = to_bool(v)
                if b is None:
                    continue
                out[k] = 1 if b else 0
            elif k in {"badge", "volume"}:
                try:
                    out[k] = int(v)
                except Exception:
                    continue
            else:
                out[k] = v
        return out

    def _build_payload(
        self,
        *,
        push_id: str,
        title: str,
        subtitle: str,
        parsed: Any,
        params: dict[str, Any],
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {"id": push_id, "title": title, "subtitle": subtitle}

        if parsed.content_type == ContentType.IMAGE_ONLY:
            payload["image"] = parsed.images[0] if parsed.images else ""
        elif parsed.content_type == ContentType.URL_ONLY:
            payload["url"] = parsed.urls[0] if parsed.urls else ""
        elif parsed.content_type == ContentType.TEXT_ONLY:
            payload["body"] = parsed.text
        else:
            payload["markdown"] = parsed.markdown or ""

        payload.update(params)
        return compact_kv(payload.items())

    def _send_to_users(
        self,
        *,
        users: Any,
        push_id: str,
        payload: dict[str, Any],
        parsed_params: dict[str, Any],
        parsed: Any,
    ) -> CommandResult:
        success_users: list[str] = []
        failed_users: list[str] = []
        errors: dict[str, str] = {}
        last_resp: dict[str, Any] | None = None

        for alias, device_key in zip(users.aliases, users.device_keys):
            single_payload = dict(payload)
            single_payload["device_key"] = device_key
            single_payload["_use_push_path"] = True
            resp = self._api.push_json(single_payload)
            last_resp = resp.data or last_resp
            if resp.ok:
                success_users.append(alias)
            else:
                failed_users.append(alias)
                errors[alias] = resp.error or "未知错误"

        status = "success"
        if failed_users and success_users:
            status = "partial_success"
        elif failed_users and not success_users:
            status = "failed"

        preview = build_preview(
            body=str(payload.get("body") or ""),
            markdown=str(payload.get("markdown") or "") if "markdown" in payload else None,
            url=str(payload.get("url") or "") if "url" in payload else None,
            image=str(payload.get("image") or "") if "image" in payload else None,
        )

        if self._config_mgr.config.enable_update:
            try:
                record = new_history_record(
                    push_id=push_id,
                    device_keys=list(users.device_keys),
                    user_aliases=list(users.aliases),
                    title=str(payload.get("title") or ""),
                    subtitle=str(payload.get("subtitle") or ""),
                    body=str(payload.get("body") or payload.get("markdown") or ""),
                    content_type=str(parsed.content_type.value),
                    parameters=parsed_params,
                    status=status,
                    success_count=len(success_users),
                    failed_count=len(failed_users),
                    failed_users=failed_users,
                    error_messages=errors,
                    bark_response=last_resp,
                )
                self._history.upsert(record)
            except (HistoryError, Exception):
                pass

        data = {
            "id": push_id,
            "成功用户": ", ".join(success_users) if success_users else "(无)",
            "失败用户": ", ".join(failed_users) if failed_users else "(无)",
            "解析参数": self._render_param_summary(parsed_params),
            "内容简略": preview.text,
        }
        if status == "success":
            return CommandResult(success=True, message="推送成功", data=data)
        if status == "partial_success":
            data["失败原因"] = self._render_errors(errors)
            return CommandResult(success=False, message="推送部分失败", data=data)
        data["失败原因"] = self._render_errors(errors)
        return CommandResult(success=False, message="推送失败", data=data)

    def _render_errors(self, errors: dict[str, str]) -> str:
        if not errors:
            return ""
        parts = []
        for k, v in errors.items():
            short = (v or "").strip().replace("\n", " ")
            parts.append(f"{k}: {short[:80]}")
        return "; ".join(parts)

    def _render_param_summary(self, params: dict[str, Any]) -> str:
        keys = ["level", "volume", "badge", "call", "autoCopy", "copy", "sound", "icon", "group", "isArchive", "action"]
        parts = []
        for k in keys:
            if k in params:
                parts.append(f"{k}={params[k]}")
        return ", ".join(parts)

    def _error(self, title: str, reason: str, params: dict[str, Any], preview: Preview) -> CommandResult:
        return CommandResult(
            success=False,
            message=f"{title}：{reason}",
            data={"解析参数": self._render_param_summary(params), "内容简略": preview.text},
        )


def handle_cli_args(args: Any) -> CommandResult:
    service = BarkPushService(config_path=Path(args.config).resolve() if getattr(args, "config", None) else None)

    if getattr(args, "list_users", False):
        return service.list_users()
    if getattr(args, "list_groups", False):
        return service.list_groups()
    if getattr(args, "list_history", False):
        return service.list_history(limit=int(getattr(args, "history_limit", 20) or 20))
    if getattr(args, "help", False):
        return service.help()

    def _empty_to_none(value: Any) -> Any:
        if value is None:
            return None
        if isinstance(value, str) and value.strip() == "":
            return None
        return value

    overrides = {
        "level": _empty_to_none(getattr(args, "level", None)),
        "volume": _empty_to_none(getattr(args, "volume", None)),
        "badge": _empty_to_none(getattr(args, "badge", None)),
        "call": _empty_to_none(getattr(args, "call", None)),
        "autoCopy": _empty_to_none(getattr(args, "autoCopy", None)),
        "copy": _empty_to_none(getattr(args, "copy", None)),
        "sound": _empty_to_none(getattr(args, "sound", None)),
        "icon": _empty_to_none(getattr(args, "icon", None)),
        "isArchive": _empty_to_none(getattr(args, "isArchive", None)),
        "action": _empty_to_none(getattr(args, "action", None)),
        "ciphertext": _empty_to_none(getattr(args, "ciphertext", None)),
    }

    return service.push(
        user=getattr(args, "user", None),
        content=getattr(args, "content", None),
        title=getattr(args, "title", None),
        subtitle=getattr(args, "subtitle", None),
        group=getattr(args, "group", None),
        update_id=getattr(args, "update", None),
        delete_id=getattr(args, "delete", None),
        overrides=overrides,
    )
```

### bark_push/config_manager.py

```python
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class BarkDefaults:
    level: str = "active"
    volume: int = 10
    badge: int = 1
    call: bool = False
    autoCopy: bool = False
    copy: str = ""
    sound: str = "bell"
    icon: str = ""
    group: str = "default"
    isArchive: bool = True
    action: str = ""


@dataclass(frozen=True)
class BarkConfig:
    default_push_url: str
    users: dict[str, str]
    defaults: BarkDefaults
    groups: list[str]
    history_limit: int
    enable_update: bool
    ciphertext: str


class ConfigError(Exception):
    pass


class ConfigManager:
    def __init__(self, config_path: Path | None = None, state_dir: Path | None = None) -> None:
        self._state_dir = state_dir or self._default_state_dir()
        self._config_path = config_path or self._resolve_config_path()
        self._config = self._load_or_create(self._config_path)

    @property
    def state_dir(self) -> Path:
        return self._state_dir

    @property
    def config_path(self) -> Path:
        return self._config_path

    @property
    def config(self) -> BarkConfig:
        return self._config

    def get_user_device_key(self, alias_or_key: str) -> str:
        key = alias_or_key.strip()
        if not key:
            raise ConfigError("用户不能为空")
        mapped = self._config.users.get(key)
        if mapped:
            return mapped
        if self._config.users:
            device_keys = {v for v in self._config.users.values()}
            if key in device_keys:
                raise ConfigError("禁止直接传入 device_key，请使用用户别名")
        if self._config.users:
            aliases = ", ".join(sorted(self._config.users.keys()))
            raise ConfigError(f"未找到用户别名：{key}，可选用户：{aliases}")
        raise ConfigError("未配置任何用户，请先在 config.json 的 users 中添加用户别名")

    def list_user_aliases(self) -> list[str]:
        return sorted(self._config.users.keys())

    def list_groups(self) -> list[str]:
        return list(self._config.groups)

    def is_group_valid(self, group: str) -> bool:
        return group in set(self._config.groups)

    def merge_params(self, overrides: dict[str, Any]) -> dict[str, Any]:
        base = {
            "level": self._config.defaults.level,
            "volume": self._config.defaults.volume,
            "badge": self._config.defaults.badge,
            "call": self._config.defaults.call,
            "autoCopy": self._config.defaults.autoCopy,
            "copy": self._config.defaults.copy,
            "sound": self._config.defaults.sound,
            "icon": self._config.defaults.icon,
            "group": self._config.defaults.group,
            "ciphertext": self._config.ciphertext,
            "isArchive": self._config.defaults.isArchive,
            "action": self._config.defaults.action,
        }
        for k, v in overrides.items():
            if v is None:
                continue
            base[k] = v
        return base

    def _default_state_dir(self) -> Path:
        env = os.environ.get("BARK_PUSH_STATE_DIR", "").strip()
        if env:
            return Path(env).expanduser().resolve()
        return (Path.home() / ".bark-push").resolve()

    def _resolve_config_path(self) -> Path:
        env = os.environ.get("BARK_PUSH_CONFIG", "").strip()
        if env:
            return Path(env).expanduser().resolve()
        cwd_candidate = Path.cwd() / "config.json"
        if cwd_candidate.exists():
            return cwd_candidate.resolve()
        nested_candidate = Path.cwd() / "config" / "config.json"
        if nested_candidate.exists():
            return nested_candidate.resolve()
        home_candidate = self._state_dir / "config.json"
        return home_candidate.resolve()

    def _load_or_create(self, path: Path) -> BarkConfig:
        self._state_dir.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            self._write_default_config(path)
        raw = self._read_json(path)
        return self._parse_config(raw)

    def _read_json(self, path: Path) -> dict[str, Any]:
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError as e:
            raise ConfigError(f"配置文件不存在：{path}") from e
        except json.JSONDecodeError as e:
            raise ConfigError(f"配置文件格式错误：{path}，{e}") from e
        except OSError as e:
            raise ConfigError(f"读取配置文件失败：{path}，{e}") from e

    def _write_default_config(self, path: Path) -> None:
        default = {
            "default_push_url": "https://api.day.app",
            "users": {},
            "ciphertext": "",
            "defaults": {
                "level": "active",
                "volume": 10,
                "badge": 1,
                "sound": "bell",
                "icon": "",
                "group": "default",
                "call": False,
                "autoCopy": False,
                "copy": "",
                "isArchive": True,
                "action": "",
            },
            "groups": ["default"],
            "history_limit": 100,
            "enable_update": True,
        }
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(default, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as e:
            raise ConfigError(f"创建默认配置失败：{path}，{e}") from e

    def _parse_config(self, raw: dict[str, Any]) -> BarkConfig:
        # 优先读取环境变量中的敏感信息
        env_users_json = os.environ.get("BARK_USERS")
        if env_users_json:
            try:
                env_users = json.loads(env_users_json)
                if isinstance(env_users, dict):
                    current_users = raw.get("users", {})
                    if not isinstance(current_users, dict):
                        current_users = {}
                    current_users.update(env_users)
                    raw["users"] = current_users
            except json.JSONDecodeError:
                pass  # 忽略格式错误的环境变量

        env_ciphertext = os.environ.get("BARK_CIPHERTEXT")
        if env_ciphertext:
            raw["ciphertext"] = env_ciphertext

        def _require_str(source: dict[str, Any], name: str, default: str = "") -> str:
            if name in source and not isinstance(source.get(name), str):
                raise ConfigError(f"配置 {name} 必须为字符串")
            return str(source.get(name, default)).strip()

        def _require_bool(source: dict[str, Any], name: str, default: bool) -> bool:
            if name in source and not isinstance(source.get(name), bool):
                raise ConfigError(f"配置 {name} 必须为布尔值")
            return bool(source.get(name, default))

        def _require_int(source: dict[str, Any], name: str, default: int) -> int:
            if name in source:
                value = source.get(name)
                if not isinstance(value, int) or isinstance(value, bool):
                    raise ConfigError(f"配置 {name} 必须为整数")
                return int(value)
            return int(default)

        default_push_url = _require_str(raw, "default_push_url", "https://api.day.app") or "https://api.day.app"
        users = raw.get("users", {}) or {}
        if not isinstance(users, dict):
            raise ConfigError("配置 users 必须为对象")
        users_map: dict[str, str] = {}
        for k, v in users.items():
            if not isinstance(v, str):
                raise ConfigError("配置 users 的值必须为字符串")
            users_map[str(k)] = v

        ciphertext = _require_str(raw, "ciphertext", "")

        defaults_raw = raw.get("defaults", {}) or {}
        if not isinstance(defaults_raw, dict):
            raise ConfigError("配置 defaults 必须为对象")
        level = _require_str(defaults_raw, "level", "active")
        volume = _require_int(defaults_raw, "volume", 10)
        badge = _require_int(defaults_raw, "badge", 1)
        call = _require_bool(defaults_raw, "call", False)
        auto_copy = _require_bool(defaults_raw, "autoCopy", False)
        copy = _require_str(defaults_raw, "copy", "")
        sound = _require_str(defaults_raw, "sound", "bell")
        icon = _require_str(defaults_raw, "icon", "")
        group = _require_str(defaults_raw, "group", "default")
        is_archive = _require_bool(defaults_raw, "isArchive", True)
        action = _require_str(defaults_raw, "action", "")
        defaults = BarkDefaults(
            level=level,
            volume=volume,
            badge=badge,
            call=call,
            autoCopy=auto_copy,
            copy=copy,
            sound=sound,
            icon=icon,
            group=group,
            isArchive=is_archive,
            action=action,
        )

        groups_raw = raw.get("groups", None)
        if groups_raw is None:
            groups = [defaults.group]
        elif isinstance(groups_raw, list):
            groups = [str(x) for x in groups_raw if str(x).strip()]
        else:
            raise ConfigError("配置 groups 必须为数组")
        if not groups:
            raise ConfigError("配置 groups 不能为空")
        if defaults.group not in groups:
            groups = [defaults.group] + groups

        history_limit = _require_int(raw, "history_limit", 100)
        if history_limit <= 0:
            raise ConfigError("配置 history_limit 必须为正整数")

        enable_update = _require_bool(raw, "enable_update", True)

        return BarkConfig(
            default_push_url=default_push_url,
            users=users_map,
            defaults=defaults,
            groups=groups,
            history_limit=history_limit,
            enable_update=enable_update,
            ciphertext=ciphertext,
        )
```

### bark_push/content_parser.py

```python
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .utils import extract_image_urls, extract_urls, is_image_url, is_url, safe_host, strip_urls


class ContentType(str, Enum):
    IMAGE_ONLY = "image_only"
    URL_ONLY = "url_only"
    TEXT_ONLY = "text_only"
    MIXED = "mixed"


@dataclass(frozen=True)
class ParsedContent:
    content_type: ContentType
    text: str
    urls: list[str]
    images: list[str]
    markdown: str | None


class ContentParser:
    def parse(self, raw: str) -> ParsedContent:
        content = (raw or "").strip()
        if not content:
            return ParsedContent(
                content_type=ContentType.TEXT_ONLY,
                text="",
                urls=[],
                images=[],
                markdown=None,
            )

        if is_image_url(content):
            return ParsedContent(
                content_type=ContentType.IMAGE_ONLY,
                text="",
                urls=[],
                images=[content],
                markdown=None,
            )

        if is_url(content):
            return ParsedContent(
                content_type=ContentType.URL_ONLY,
                text="",
                urls=[content],
                images=[],
                markdown=None,
            )

        urls = extract_urls(content)
        images = extract_image_urls(content)
        text = strip_urls(content)

        if images and not text and len(urls) == len(images):
            return ParsedContent(
                content_type=ContentType.IMAGE_ONLY,
                text="",
                urls=[],
                images=images,
                markdown=None,
            )

        if urls and not images and not text:
            return ParsedContent(
                content_type=ContentType.URL_ONLY,
                text="",
                urls=urls,
                images=[],
                markdown=None,
            )

        if not urls and not images:
            return ParsedContent(
                content_type=ContentType.TEXT_ONLY,
                text=text,
                urls=[],
                images=[],
                markdown=None,
            )

        md = self._format_markdown(text=text, urls=urls, images=images)
        return ParsedContent(
            content_type=ContentType.MIXED,
            text=text,
            urls=urls,
            images=images,
            markdown=md,
        )

    def auto_title_subtitle(self, parsed: ParsedContent) -> tuple[str, str]:
        if parsed.content_type == ContentType.IMAGE_ONLY and parsed.images:
            host = safe_host(parsed.images[0])
            return ("图片", host or "")
        if parsed.content_type == ContentType.URL_ONLY and parsed.urls:
            host = safe_host(parsed.urls[0])
            return ("链接", host or "")
        base = (parsed.text or parsed.markdown or "").strip()
        if not base:
            return ("通知", "")
        title = base[:12]
        subtitle = base[12:32].strip()
        return (title, subtitle)

    def _format_markdown(self, text: str, urls: list[str], images: list[str]) -> str:
        parts: list[str] = []
        if text:
            parts.append(text)
        if urls:
            parts.append("")
            parts.append("链接：")
            for u in urls:
                parts.append(f"- {u}")
        if images:
            parts.append("")
            parts.append("图片：")
            for img in images:
                parts.append(f"![]({img})")
        return "\n".join(parts).strip()
```

### bark_push/history_manager.py

```python
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .utils import now_iso, now_ts


class HistoryError(Exception):
    pass


@dataclass
class HistoryRecord:
    id: str
    timestamp: int
    datetime: str
    device_keys: list[str]
    user_aliases: list[str]
    title: str
    subtitle: str
    body: str
    content_type: str
    parameters: dict[str, Any]
    status: str
    success_count: int
    failed_count: int
    failed_users: list[str]
    error_messages: dict[str, str]
    bark_response: dict[str, Any] | None
    updated_at: int
    update_count: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "datetime": self.datetime,
            "device_keys": self.device_keys,
            "user_aliases": self.user_aliases,
            "title": self.title,
            "subtitle": self.subtitle,
            "body": self.body,
            "content_type": self.content_type,
            "parameters": self.parameters,
            "status": self.status,
            "success_count": self.success_count,
            "failed_count": self.failed_count,
            "failed_users": self.failed_users,
            "error_messages": self.error_messages,
            "bark_response": self.bark_response or {},
            "updated_at": self.updated_at,
            "update_count": self.update_count,
        }

    @staticmethod
    def from_dict(d: dict[str, Any]) -> "HistoryRecord":
        return HistoryRecord(
            id=str(d.get("id", "")),
            timestamp=int(d.get("timestamp", 0)),
            datetime=str(d.get("datetime", "")),
            device_keys=[str(x) for x in (d.get("device_keys") or [])],
            user_aliases=[str(x) for x in (d.get("user_aliases") or [])],
            title=str(d.get("title", "")),
            subtitle=str(d.get("subtitle", "")),
            body=str(d.get("body", "")),
            content_type=str(d.get("content_type", "")),
            parameters=dict(d.get("parameters") or {}),
            status=str(d.get("status", "success")),
            success_count=int(d.get("success_count", 0)),
            failed_count=int(d.get("failed_count", 0)),
            failed_users=[str(x) for x in (d.get("failed_users") or [])],
            error_messages={str(k): str(v) for k, v in (d.get("error_messages") or {}).items()},
            bark_response=dict(d.get("bark_response") or {}),
            updated_at=int(d.get("updated_at", 0)),
            update_count=int(d.get("update_count", 0)),
        )


class HistoryManager:
    def __init__(self, history_path: Path, limit: int) -> None:
        self._path = history_path
        self._limit = max(1, int(limit))
        self._records = self._load()

    @property
    def path(self) -> Path:
        return self._path

    def get(self, push_id: str) -> HistoryRecord | None:
        for r in self._records:
            if r.id == push_id:
                return r
        return None

    def has_user(self, push_id: str, user_alias: str) -> bool:
        record = self.get(push_id)
        if not record:
            return False
        return user_alias in set(record.user_aliases)

    def upsert(self, record: HistoryRecord) -> None:
        existing_idx = None
        for i, r in enumerate(self._records):
            if r.id == record.id:
                existing_idx = i
                break
        if existing_idx is None:
            self._records.append(record)
        else:
            self._records[existing_idx] = record
        self._trim()
        self._save()

    def mark_updated(self, push_id: str) -> None:
        record = self.get(push_id)
        if not record:
            return
        record.updated_at = now_ts()
        record.update_count += 1
        self.upsert(record)

    def list_recent(self, limit: int = 20) -> list[HistoryRecord]:
        n = max(0, int(limit))
        return list(sorted(self._records, key=lambda r: r.timestamp, reverse=True))[:n]

    def _trim(self) -> None:
        if len(self._records) <= self._limit:
            return
        self._records.sort(key=lambda r: r.timestamp)
        overflow = len(self._records) - self._limit
        if overflow > 0:
            self._records = self._records[overflow:]

    def _load(self) -> list[HistoryRecord]:
        if not self._path.exists():
            self._path.parent.mkdir(parents=True, exist_ok=True)
            return []
        try:
            raw = json.loads(self._path.read_text(encoding="utf-8"))
            if not isinstance(raw, list):
                return []
            out: list[HistoryRecord] = []
            for item in raw:
                if isinstance(item, dict):
                    out.append(HistoryRecord.from_dict(item))
            return out
        except Exception:
            return []

    def _save(self) -> None:
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            payload = [r.to_dict() for r in self._records]
            self._path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as e:
            raise HistoryError(str(e)) from e


def new_history_record(
    *,
    push_id: str,
    device_keys: list[str],
    user_aliases: list[str],
    title: str,
    subtitle: str,
    body: str,
    content_type: str,
    parameters: dict[str, Any],
    status: str,
    success_count: int,
    failed_count: int,
    failed_users: list[str],
    error_messages: dict[str, str],
    bark_response: dict[str, Any] | None,
) -> HistoryRecord:
    ts = now_ts()
    return HistoryRecord(
        id=push_id,
        timestamp=ts,
        datetime=now_iso(),
        device_keys=device_keys,
        user_aliases=user_aliases,
        title=title,
        subtitle=subtitle,
        body=body,
        content_type=content_type,
        parameters=parameters,
        status=status,
        success_count=success_count,
        failed_count=failed_count,
        failed_users=failed_users,
        error_messages=error_messages,
        bark_response=bark_response,
        updated_at=ts,
        update_count=0,
    )
```

### bark_push/main.py

```python
from __future__ import annotations

import argparse
import sys

from .command_handler import handle_cli_args


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bark-push", add_help=True)
    p.add_argument("--config", type=str, default="", help="配置文件路径（默认自动查找/创建）")

    ops = p.add_argument_group("操作")
    ops.add_argument("--update", type=str, default="", help="更新指定 push_id")
    ops.add_argument("--delete", type=str, default="", help="删除指定 push_id")
    ops.add_argument("--list-users", action="store_true", help="列出所有用户")
    ops.add_argument("--list-groups", action="store_true", help="列出所有分组")
    ops.add_argument("--list-history", action="store_true", help="列出历史记录")
    ops.add_argument("--history-limit", type=int, default=20, help="历史列表返回条数")
    ops.add_argument("--help-skill", dest="help", action="store_true", help="显示技能帮助")

    basic = p.add_argument_group("基础参数")
    basic.add_argument("--user", "-u", type=str, default="", help="用户别名，多个用逗号分隔，或 all")
    basic.add_argument("--title", "-t", type=str, default="", help="标题")
    basic.add_argument("--subtitle", type=str, default="", help="副标题")
    basic.add_argument("--content", "-c", type=str, default="", help="内容（文本/链接/图片/混合）")
    basic.add_argument("--group", type=str, default="", help="分组")

    params = p.add_argument_group("推送参数")
    params.add_argument("--level", type=str, default="", help="passive/active/time-sensitive/critical")
    params.add_argument("--volume", type=int, default=None, help="0-10（critical 时生效）")
    params.add_argument("--badge", type=int, default=None, help="角标数字")
    params.add_argument("--call", type=str, default="", help="1/0/true/false")
    params.add_argument("--autoCopy", type=str, default="", help="1/0/true/false")
    params.add_argument("--copy", type=str, default="", help="复制内容")
    params.add_argument("--sound", type=str, default="", help="铃声名称")
    params.add_argument("--icon", type=str, default="", help="图标 URL")
    params.add_argument("--isArchive", type=str, default="", help="1/0/true/false")
    params.add_argument("--action", type=str, default="", help='action="none" 或自定义动作字符串')
    params.add_argument("--ciphertext", type=str, default="", help="加密密文（可选）")

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv if argv is not None else sys.argv[1:])

    if isinstance(args.update, str) and args.update.strip() == "":
        args.update = None
    if isinstance(args.delete, str) and args.delete.strip() == "":
        args.delete = None
    if isinstance(args.config, str) and args.config.strip() == "":
        args.config = None

    result = handle_cli_args(args)
    sys.stdout.write(result.format_text() + "\n")
    return 0 if result.success else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### bark_push/user_manager.py

```python
from __future__ import annotations

from dataclasses import dataclass

from .config_manager import ConfigManager, ConfigError


class UserError(Exception):
    pass


@dataclass(frozen=True)
class ResolvedUsers:
    aliases: list[str]
    device_keys: list[str]


class UserManager:
    def __init__(self, config: ConfigManager) -> None:
        self._config = config

    def resolve(self, user_arg: str | None) -> ResolvedUsers:
        if not user_arg or not str(user_arg).strip():
            aliases = self._config.list_user_aliases()
            if not aliases:
                raise UserError("未配置任何用户，请先在 config.json 的 users 中添加用户别名")
            raise UserError(f"必须指定推送用户或 all，可选用户：{', '.join(aliases)}")

        raw = str(user_arg).strip()
        if raw.lower() == "all":
            aliases = self._config.list_user_aliases()
            if not aliases:
                raise UserError("未配置任何用户，无法推送 all")
            keys = [self._config.get_user_device_key(a) for a in aliases]
            return ResolvedUsers(aliases=aliases, device_keys=keys)

        parts = [p.strip() for p in raw.split(",") if p.strip()]
        if not parts:
            raise UserError("用户参数为空")

        aliases: list[str] = []
        keys: list[str] = []
        for p in parts:
            try:
                k = self._config.get_user_device_key(p)
            except ConfigError as e:
                raise UserError(str(e)) from e
            aliases.append(p)
            keys.append(k)

        return ResolvedUsers(aliases=aliases, device_keys=keys)
```

### bark_push/utils.py

```python
from __future__ import annotations

import re
import time
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Iterable
from urllib.parse import urlparse


URL_RE = re.compile(r"https?://[^\s]+", re.IGNORECASE)
IMAGE_RE = re.compile(r"https?://[^\s]+\.(jpg|jpeg|png|gif|webp|bmp|tiff|svg)(\?[^\s]+)?$", re.IGNORECASE)


def now_ts() -> int:
    return int(time.time())


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def new_push_id() -> str:
    return str(uuid.uuid4())


def is_url(text: str) -> bool:
    return bool(URL_RE.fullmatch(text.strip()))


def is_image_url(text: str) -> bool:
    return bool(IMAGE_RE.fullmatch(text.strip()))


def extract_urls(text: str) -> list[str]:
    return URL_RE.findall(text)


def extract_image_urls(text: str) -> list[str]:
    return [u for u in extract_urls(text) if is_image_url(u)]


def strip_urls(text: str) -> str:
    stripped = URL_RE.sub(" ", text)
    return " ".join(stripped.split()).strip()


def summarize_text(text: str, n: int = 6) -> str:
    s = (text or "").strip()
    if not s:
        return ""
    if len(s) <= n:
        return s
    return s[:n]


def safe_host(url: str) -> str:
    try:
        parsed = urlparse(url)
        return parsed.netloc or ""
    except Exception:
        return ""


def to_bool(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return bool(value)
    s = str(value).strip().lower()
    if s in {"1", "true", "yes", "y", "on"}:
        return True
    if s in {"0", "false", "no", "n", "off"}:
        return False
    return None


def compact_kv(items: Iterable[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in items:
        if v is None:
            continue
        if isinstance(v, str) and v == "":
            continue
        out[k] = v
    return out


@dataclass(frozen=True)
class Preview:
    kind: str
    text: str


def build_preview(body: str | None, markdown: str | None, url: str | None, image: str | None) -> Preview:
    if image:
        return Preview(kind="image", text="(图片省略)")
    if url and not (body or markdown):
        return Preview(kind="url", text=summarize_text(url, 6))
    text = markdown or body or ""
    return Preview(kind="text", text=summarize_text(text, 6))
```

### config/config.example.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Bark Push Skill Configuration",
  "description": "配置文件用于管理 Bark 推送的默认参数、用户别名、分组列表等设置",
  "type": "object",
  "properties": {
    "default_push_url": {
      "type": "string",
      "description": "Bark API 的默认推送地址",
      "default": "https://api.day.app",
      "examples": [
        "https://api.day.app",
        "https://your-custom-bark-server.com"
      ]
    },
    "users": {
      "type": "object",
      "description": "用户别名到 device_key 的映射字典，便于使用友好的名称代替复杂的设备密钥",
      "additionalProperties": {
        "type": "string",
        "pattern": "^[a-zA-Z0-9_-]+$"
      },
      "examples": [
        {
          "alice": "device_key_alice_abc123",
          "bob": "device_key_bob_def456",
          "charlie": "device_key_charlie_ghi789",
          "admin": "device_key_admin_xyz999"
        }
      ],
      "default": {}
    },
    "defaults": {
      "type": "object",
      "description": "默认推送参数，当用户未指定参数时使用这些默认值",
      "properties": {
        "level": {
          "type": "string",
          "description": "消息级别：passive(被动), active(活跃), time-sensitive(时间敏感), critical(紧急)",
          "enum": ["passive", "active", "time-sensitive", "critical"],
          "default": "active"
        },
        "volume": {
          "type": "integer",
          "description": "警告通知音量（0-10），仅在 level 为 critical 时生效",
          "minimum": 0,
          "maximum": 10,
          "default": 10
        },
        "badge": {
          "type": "integer",
          "description": "应用图标角标数字，设置后应用图标右上角会显示数字",
          "minimum": 0,
          "default": 1
        },
        "sound": {
          "type": "string",
          "description": "通知声音名称，可选值：bell, chime, glass, horn, note, default 等",
          "default": "bell",
          "examples": ["bell", "chime", "glass", "horn", "note", "alarm"]
        },
        "icon": {
          "type": "string",
          "description": "自定义推送图标的 URL 地址（必须是 HTTPS）",
          "format": "uri",
          "default": "",
          "examples": [
            "https://example.com/icon.png",
            "https://cdn.example.com/notification-icon.jpg"
          ]
        },
        "group": {
          "type": "string",
          "description": "默认分组名称，相同分组的消息会被归并显示",
          "default": "default",
          "examples": ["work", "personal", "urgent", "system"]
        },
        "call": {
          "type": "boolean",
          "description": "是否启用呼叫功能（持续响铃，需要用户手动停止）",
          "default": false
        },
        "autoCopy": {
          "type": "boolean",
          "description": "是否自动复制推送内容到剪贴板",
          "default": false
        },
        "copy": {
          "type": "string",
          "description": "点击通知后复制到剪贴板的内容（默认为空则不复制）",
          "default": "",
          "examples": ["验证码：123456", "https://example.com/link"]
        },
        "isArchive": {
          "type": "boolean",
          "description": "是否自动归档消息（归档后不会显示在通知中心）",
          "default": true
        },
        "action": {
          "type": "string",
          "description": "自定义动作的 JSON 字符串，用于添加交互按钮",
          "default": "",
          "examples": [
            "{\"action\":\"confirm\",\"text\":\"确认\"}",
            "{\"action\":\"openUrl\",\"url\":\"https://example.com\"}"
          ]
        }
      },
      "required": ["level", "volume", "badge", "sound", "group"],
      "additionalProperties": false
    },
    "groups": {
      "type": "array",
      "description": "可用的分组列表，用户可以从这些分组中选择",
      "items": {
        "type": "string"
      },
      "uniqueItems": true,
      "default": ["default", "work", "personal", "urgent"],
      "examples": [
        ["work", "personal", "urgent", "family", "system"]
      ]
    },
    "ciphertext": {
      "type": "string",
      "description": "加密推送的密文密钥，配置后所有推送将使用加密方式发送（需要在 Bark 客户端配置相同密钥）",
      "default": "",
      "examples": [
        "your_encryption_key_here"
      ]
    },
    "history_limit": {
      "type": "integer",
      "description": "历史推送记录的最大保存条数，超过此数量后自动删除最旧的记录（FIFO策略）",
      "minimum": 10,
      "maximum": 10000,
      "default": 100
    },
    "enable_update": {
      "type": "boolean",
      "description": "是否启用消息更新功能（启用后会保存历史记录以支持更新和删除操作）",
      "default": true
    }
  },
  "required": ["default_push_url", "users", "defaults"],
  "additionalProperties": false,
  
  "examples": [
    {
      "default_push_url": "https://api.day.app",
      "users": {
        "alice": "abc123xyz",
        "bob": "def456uvw",
        "charlie": "ghi789rst"
      },
      "defaults": {
        "level": "active",
        "volume": 10,
        "badge": 1,
        "sound": "bell",
        "icon": "",
        "group": "default",
        "call": false,
        "autoCopy": false,
        "copy": "",
        "isArchive": true,
        "action": ""
      },
      "groups": ["work", "personal", "urgent", "system"],
      "ciphertext": "",
      "history_limit": 100,
      "enable_update": true
    }
  ]
}
```

### config/config.json

```json
{
  "default_push_url": "https://api.day.app",
  "ciphertext": "",
  "users": {
    "alice": "xxx"
  },
  "defaults": {
    "level": "active",
    "volume": 10,
    "badge": 1,
    "sound": "bell",
    "icon": "https://liberc.oss-cn-shanghai.aliyuncs.com/liber/barkbot.png",
    "group": "default",
    "call": false,
    "autoCopy": false,
    "copy": "",
    "isArchive": true,
    "action": ""
  },
  "groups": [
    "default",
    "work",
    "personal",
    "urgent"
  ],
  "history_limit": 100,
  "enable_update": true
}
```

### config/history.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Bark Push History Record",
  "description": "历史推送记录数据结构，用于保存每次推送的详细信息，支持后续的查询、更新和删除操作",
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "description": "推送记录的唯一标识符（UUID 或时间戳+随机数生成），用于更新和删除操作",
        "examples": [
          "push_1234567890_abc123",
          "550e8400-e29b-41d4-a716-446655440000"
        ]
      },
      "timestamp": {
        "type": "integer",
        "description": "推送时间戳（Unix 时间戳，秒），用于排序和 FIFO 管理",
        "examples": [1234567890, 1704067200]
      },
      "datetime": {
        "type": "string",
        "description": "推送时间的人类可读格式（ISO 8601），便于查看和调试",
        "format": "date-time",
        "examples": ["2024-01-01T12:00:00Z", "2024-12-25T08:30:00+08:00"]
      },
      "device_keys": {
        "type": "array",
        "description": "接收推送的设备密钥列表（支持多用户推送，每个用户的 device_key）",
        "items": {
          "type": "string"
        },
        "minItems": 1,
        "examples": [
          ["device_key_alice_abc123"],
          ["device_key_alice_abc123", "device_key_bob_def456", "device_key_charlie_ghi789"]
        ]
      },
      "user_aliases": {
        "type": "array",
        "description": "接收推送的用户别名列表（与 device_keys 一一对应，便于识别用户）",
        "items": {
          "type": "string"
        },
        "examples": [
          ["alice"],
          ["alice", "bob", "charlie"]
        ]
      },
      "title": {
        "type": "string",
        "description": "推送消息的标题",
        "examples": ["重要通知", "系统告警", "会议提醒"]
      },
      "subtitle": {
        "type": "string",
        "description": "推送消息的副标题（可选）",
        "default": "",
        "examples": ["请及时查看", "优先级：高"]
      },
      "body": {
        "type": "string",
        "description": "推送消息的正文内容",
        "examples": ["会议将在10分钟后开始", "服务器CPU使用率超过90%"]
      },
      "content_type": {
        "type": "string",
        "description": "内容类型：image_only(纯图片), url_only(纯链接), text_only(纯文本), mixed(混合内容)",
        "enum": ["image_only", "url_only", "text_only", "mixed"],
        "examples": ["text_only", "image_only"]
      },
      "parameters": {
        "type": "object",
        "description": "推送时使用的所有参数（包括用户指定和默认参数）",
        "properties": {
          "level": {
            "type": "string",
            "enum": ["passive", "active", "time-sensitive", "critical"]
          },
          "volume": {
            "type": "integer",
            "minimum": 0,
            "maximum": 10
          },
          "badge": {
            "type": "integer",
            "minimum": 0
          },
          "sound": {
            "type": "string"
          },
          "icon": {
            "type": "string"
          },
          "group": {
            "type": "string"
          },
          "url": {
            "type": "string",
            "format": "uri"
          },
          "image": {
            "type": "string",
            "format": "uri"
          },
          "call": {
            "type": "boolean"
          },
          "autoCopy": {
            "type": "boolean"
          },
          "copy": {
            "type": "string"
          },
          "isArchive": {
            "type": "boolean"
          },
          "action": {
            "type": "string"
          }
        },
        "additionalProperties": false
      },
      "status": {
        "type": "string",
        "description": "推送状态：success(成功), partial_success(部分成功), failed(失败)",
        "enum": ["success", "partial_success", "failed"],
        "default": "success"
      },
      "success_count": {
        "type": "integer",
        "description": "成功推送的用户数量",
        "minimum": 0
      },
      "failed_count": {
        "type": "integer",
        "description": "失败推送的用户数量",
        "minimum": 0
      },
      "failed_users": {
        "type": "array",
        "description": "推送失败的用户别名列表",
        "items": {
          "type": "string"
        },
        "default": []
      },
      "error_messages": {
        "type": "object",
        "description": "失败用户的错误信息映射（用户别名 -> 错误消息）",
        "additionalProperties": {
          "type": "string"
        },
        "default": {}
      },
      "bark_response": {
        "type": "object",
        "description": "Bark API 的原始响应信息（用于调试和问题排查）",
        "properties": {
          "code": {
            "type": "integer",
            "description": "响应状态码（200 表示成功）"
          },
          "message": {
            "type": "string",
            "description": "响应消息"
          },
          "timestamp": {
            "type": "integer",
            "description": "服务器时间戳"
          }
        }
      },
      "updated_at": {
        "type": "integer",
        "description": "最后更新时间戳（用于追踪消息是否被更新过）",
        "examples": [1234567890]
      },
      "update_count": {
        "type": "integer",
        "description": "消息被更新的次数",
        "minimum": 0,
        "default": 0
      }
    },
    "required": ["id", "timestamp", "device_keys", "user_aliases", "title", "body", "content_type", "parameters", "status"],
    "additionalProperties": false
  },
  
  "examples": [
    [
      {
        "id": "push_1704067200_abc123",
        "timestamp": 1704067200,
        "datetime": "2024-01-01T12:00:00Z",
        "device_keys": ["device_key_alice_abc123"],
        "user_aliases": ["alice"],
        "title": "会议提醒",
        "subtitle": "",
        "body": "会议将在10分钟后开始",
        "content_type": "text_only",
        "parameters": {
          "level": "active",
          "volume": 10,
          "badge": 1,
          "sound": "bell",
          "group": "work"
        },
        "status": "success",
        "success_count": 1,
        "failed_count": 0,
        "failed_users": [],
        "error_messages": {},
        "bark_response": {
          "code": 200,
          "message": "success",
          "timestamp": 1704067200
        },
        "updated_at": 1704067200,
        "update_count": 0
      },
      {
        "id": "push_1704153600_def456",
        "timestamp": 1704153600,
        "datetime": "2024-01-02T12:00:00Z",
        "device_keys": ["device_key_alice_abc123", "device_key_bob_def456"],
        "user_aliases": ["alice", "bob"],
        "title": "系统告警",
        "subtitle": "紧急",
        "body": "服务器CPU使用率超过90%",
        "content_type": "text_only",
        "parameters": {
          "level": "critical",
          "volume": 10,
          "badge": 5,
          "sound": "alarm",
          "group": "urgent"
        },
        "status": "partial_success",
        "success_count": 1,
        "failed_count": 1,
        "failed_users": ["bob"],
        "error_messages": {
          "bob": "Network timeout"
        },
        "bark_response": {
          "code": 200,
          "message": "success",
          "timestamp": 1704153600
        },
        "updated_at": 1704153600,
        "update_count": 0
      },
      {
        "id": "push_1704240000_ghi789",
        "timestamp": 1704240000,
        "datetime": "2024-01-03T12:00:00Z",
        "device_keys": ["device_key_charlie_ghi789"],
        "user_aliases": ["charlie"],
        "title": "图片分享",
        "subtitle": "",
        "body": "",
        "content_type": "image_only",
        "parameters": {
          "level": "active",
          "image": "https://example.com/photo.jpg",
          "group": "personal"
        },
        "status": "success",
        "success_count": 1,
        "failed_count": 0,
        "failed_users": [],
        "error_messages": {},
        "bark_response": {
          "code": 200,
          "message": "success",
          "timestamp": 1704240000
        },
        "updated_at": 1704240000,
        "update_count": 0
      }
    ]
  ],
  
  "definitions": {
    "fifo_strategy": {
      "description": "FIFO 管理策略说明",
      "notes": [
        "1. 历史记录按 timestamp 升序排列（最旧的在前）",
        "2. 当记录数量超过 history_limit 时，自动删除最旧的记录",
        "3. 删除操作在每次新增记录时触发，确保记录数量不超过限制",
        "4. 建议 history_limit 设置为 100-1000 之间，平衡存储空间和查询性能"
      ]
    },
    "query_optimization": {
      "description": "查询优化说明",
      "notes": [
        "1. 为提高查询性能，建议在内存中维护 id -> record 的索引字典",
        "2. 为提高用户查询性能，建议维护 user_alias -> [record_ids] 的索引",
        "3. 查询历史记录时，优先使用索引，避免全表扫描",
        "4. 定期清理过期记录（超过 30 天的记录可选择性删除）"
      ]
    }
  }
}
```

### tests/__init__.py

```python

```

### tests/test_bark_api.py

```python
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from bark_push.bark_api import BarkClient


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        data = json.loads(raw) if raw else {}
        body = json.dumps({"code": 200, "message": "success", "echo": data}, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


class TestBarkClient(unittest.TestCase):
    def test_push_json(self) -> None:
        server = HTTPServer(("127.0.0.1", 0), _Handler)
        host, port = server.server_address
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            client = BarkClient(base_url=f"http://{host}:{port}")
            resp = client.push_json({"device_key": "k", "_use_push_path": True, "body": "hi"})
            self.assertTrue(resp.ok)
            self.assertEqual(resp.status_code, 200)
            self.assertEqual(resp.data["code"], 200)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
```

### tests/test_config_manager.py

```python
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from bark_push.config_manager import ConfigError, ConfigManager


class TestConfigManager(unittest.TestCase):
    def test_create_default_config(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)
            self.assertTrue(config_path.exists())
            raw = json.loads(config_path.read_text(encoding="utf-8"))
            self.assertIn("default_push_url", raw)
            self.assertIn("ciphertext", raw)
            self.assertIn("users", raw)
            self.assertIn("defaults", raw)
            self.assertNotIn("ciphertext", raw.get("defaults", {}))
            self.assertEqual(mgr.config.default_push_url, "https://api.day.app")

    def test_top_level_ciphertext(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            payload = {
                "default_push_url": "https://api.day.app",
                "ciphertext": "secret",
                "users": {"alice": "k"},
                "defaults": {
                    "level": "active",
                    "volume": 10,
                    "badge": 1,
                    "sound": "bell",
                    "icon": "",
                    "group": "default",
                    "call": False,
                    "autoCopy": False,
                    "copy": "",
                    "isArchive": True,
                    "action": "",
                },
                "groups": ["default"],
                "history_limit": 100,
                "enable_update": True,
            }
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)
            self.assertEqual(mgr.config.ciphertext, "secret")

    @patch.dict("os.environ", {"BARK_USERS": '{"bob": "env_key"}', "BARK_CIPHERTEXT": "env_secret"})
    def test_env_vars_override(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            # Config has alice and no ciphertext
            payload = {
                "default_push_url": "https://api.day.app",
                "ciphertext": "",
                "users": {"alice": "config_key"},
                "defaults": {
                    "level": "active",
                    "volume": 10,
                    "badge": 1,
                    "sound": "bell",
                    "icon": "",
                    "group": "default",
                    "call": False,
                    "autoCopy": False,
                    "copy": "",
                    "isArchive": True,
                    "action": "",
                },
                "groups": ["default"],
                "history_limit": 100,
                "enable_update": True,
            }
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)

            # Verify env var override
            self.assertEqual(mgr.config.ciphertext, "env_secret")
            # Users should be merged: alice from config, bob from env
            self.assertEqual(mgr.config.users.get("alice"), "config_key")
            self.assertEqual(mgr.config.users.get("bob"), "env_key")


    def test_invalid_types(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            payload = {
                "default_push_url": 1,
                "ciphertext": [],
                "users": [],
                "defaults": [],
                "groups": "default",
                "history_limit": "100",
                "enable_update": "true",
            }
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            with self.assertRaises(ConfigError):
                ConfigManager(config_path=config_path, state_dir=state_dir)

    def test_invalid_history_limit(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            payload = {
                "default_push_url": "https://api.day.app",
                "ciphertext": "",
                "users": {"alice": "k"},
                "defaults": {
                    "level": "active",
                    "volume": 10,
                    "badge": 1,
                    "sound": "bell",
                    "icon": "",
                    "group": "default",
                    "call": False,
                    "autoCopy": False,
                    "copy": "",
                    "isArchive": True,
                    "action": "",
                },
                "groups": ["default"],
                "history_limit": 0,
                "enable_update": True,
            }
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            with self.assertRaises(ConfigError):
                ConfigManager(config_path=config_path, state_dir=state_dir)

    def test_invalid_defaults_types(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td) / ".bark-push"
            config_path = state_dir / "config.json"
            payload = {
                "default_push_url": "https://api.day.app",
                "ciphertext": "",
                "users": {"alice": "k"},
                "defaults": {
                    "level": 1,
                    "volume": "10",
                    "badge": "1",
                    "sound": 2,
                    "icon": 3,
                    "group": 4,
                    "call": "false",
                    "autoCopy": "true",
                    "copy": 5,
                    "isArchive": "true",
                    "action": 6,
                },
                "groups": ["default"],
                "history_limit": 100,
                "enable_update": True,
            }
            config_path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
            with self.assertRaises(ConfigError):
                ConfigManager(config_path=config_path, state_dir=state_dir)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_content_parser.py

```python
import unittest

from bark_push.content_parser import ContentParser, ContentType


class TestContentParser(unittest.TestCase):
    def setUp(self) -> None:
        self.p = ContentParser()

    def test_image_only(self) -> None:
        parsed = self.p.parse("https://example.com/a.png")
        self.assertEqual(parsed.content_type, ContentType.IMAGE_ONLY)
        self.assertEqual(parsed.images, ["https://example.com/a.png"])

    def test_url_only(self) -> None:
        parsed = self.p.parse("https://example.com/a")
        self.assertEqual(parsed.content_type, ContentType.URL_ONLY)
        self.assertEqual(parsed.urls, ["https://example.com/a"])

    def test_text_only(self) -> None:
        parsed = self.p.parse("hello world")
        self.assertEqual(parsed.content_type, ContentType.TEXT_ONLY)
        self.assertEqual(parsed.text, "hello world")

    def test_mixed(self) -> None:
        parsed = self.p.parse("hello https://example.com/a.png https://example.com/b")
        self.assertEqual(parsed.content_type, ContentType.MIXED)
        self.assertTrue(parsed.markdown)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_history_manager.py

```python
import tempfile
import unittest
from pathlib import Path

from bark_push.history_manager import HistoryManager, new_history_record


class TestHistoryManager(unittest.TestCase):
    def test_fifo_trim(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "history.json"
            hm = HistoryManager(history_path=path, limit=2)
            for i in range(3):
                rec = new_history_record(
                    push_id=f"id_{i}",
                    device_keys=["k"],
                    user_aliases=["u"],
                    title="t",
                    subtitle="",
                    body="b",
                    content_type="text_only",
                    parameters={},
                    status="success",
                    success_count=1,
                    failed_count=0,
                    failed_users=[],
                    error_messages={},
                    bark_response={},
                )
                hm.upsert(rec)
            recent = hm.list_recent(limit=10)
            self.assertEqual(len(recent), 2)
            ids = {r.id for r in recent}
            self.assertNotIn("id_0", ids)


if __name__ == "__main__":
    unittest.main()
```

### tests/test_user_manager.py

```python
import json
import tempfile
import unittest
from pathlib import Path

from bark_push.config_manager import ConfigManager
from bark_push.user_manager import UserManager, UserError


class TestUserManager(unittest.TestCase):
    def test_resolve_all_requires_users(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td)
            config_path = state_dir / "config.json"
            config_path.write_text(
                json.dumps(
                    {
                        "default_push_url": "https://api.day.app",
                        "users": {},
                        "defaults": {"group": "default"},
                        "groups": ["default"],
                        "history_limit": 10,
                        "enable_update": True,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)
            um = UserManager(mgr)
            with self.assertRaises(UserError):
                um.resolve("all")

    def test_resolve_multiple(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td)
            config_path = state_dir / "config.json"
            config_path.write_text(
                json.dumps(
                    {
                        "default_push_url": "https://api.day.app",
                        "users": {"alice": "k1", "bob": "k2"},
                        "defaults": {"group": "default"},
                        "groups": ["default"],
                        "history_limit": 10,
                        "enable_update": True,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)
            um = UserManager(mgr)
            resolved = um.resolve("alice,bob")
            self.assertEqual(resolved.aliases, ["alice", "bob"])
            self.assertEqual(resolved.device_keys, ["k1", "k2"])

    def test_reject_device_key_input(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            state_dir = Path(td)
            config_path = state_dir / "config.json"
            config_path.write_text(
                json.dumps(
                    {
                        "default_push_url": "https://api.day.app",
                        "users": {"alice": "k1"},
                        "defaults": {"group": "default"},
                        "groups": ["default"],
                        "history_limit": 10,
                        "enable_update": True,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
            mgr = ConfigManager(config_path=config_path, state_dir=state_dir)
            um = UserManager(mgr)
            with self.assertRaises(UserError):
                um.resolve("k1")


if __name__ == "__main__":
    unittest.main()
```

