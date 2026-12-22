---
name: relation-keeper
description: |
  维护、记忆、提醒你的社交关系。用于：(1) 记录和累积人物肖像（性别、出生年/日、家庭地址、手机、一起做过的事等），
  (2) 记录未来的约会、纪念日、生日并设置分级提醒，(3) 归档过去共同经历（约会、吃饭、游玩等），
  以便后续查询某人时能回溯。
metadata:
  openclaw:
    slug: relation-keeper
    emoji: "👥"
    requires: {}
    install:
      - id: "setup-cron"
        kind: "run"
        label: "配置提醒扫描定时任务"
        command: "node scripts/install.js"
---

# 关系维护 Relation Keeper

维护你的社交关系网络：**肖像维护**、**未来提醒**、**过去归档**。

---

## 一、数据存储

数据存储在 `$RELATION_KEEPER_DATA` 指向的目录；未设置时使用当前 skill 目录下的 `data/` 文件夹。

### 1.1 人物肖像 `portraits.json`

```json
{
  "people": {
    "张三": {
      "name": "张三",
      "aliases": ["老张"],
      "gender": "男",
      "birthday": "03-15",
      "birthYear": 1990,
      "birthDate": "1990-03-15",
      "address": "北京市朝阳区xx路xx号",
      "phone": "+86 138****1234",
      "notes": "大学同学，做金融",
      "updatedAt": "2026-02-05T10:00:00Z",
      "facts": [
        { "key": "喜好", "value": "喜欢钓鱼", "source": "2026-01-20 聊天", "at": "2026-01-20" },
        { "key": "职位", "value": "某银行经理", "source": "2026-01-20", "at": "2026-01-20" }
      ]
    }
  }
}
```

- 每次用户提及某人及与其相关的事件、信息时，更新对应 portrait。
- **gender**：性别（男/女/其他）。
- **birthday**：`MM-DD` 格式，用于周年提醒。
- **birthYear**：出生年（数字），可选。
- **birthDate**：出生日期，可模糊，如 `"1990"`、`"1990-03"`、`"1990-03-15"`。
- **address**：家庭地址。
- `facts` 为键值对列表，可按 `key` 去重或追加（同一 key 保留最新一条）。

### 1.2 过去事件 `past_events.json`

```json
{
  "events": [
    {
      "id": "evt-001",
      "personIds": ["张三", "李四"],
      "type": "吃饭",
      "date": "2026-01-18",
      "summary": "和张三、李四在海底捞聚餐",
      "details": "讨论创业想法",
      "createdAt": "2026-02-05T10:00:00Z"
    }
  ]
}
```

- `type`：吃饭、约会、游玩、聚会、会议等。
- 查询某人时，可基于 `personIds` 过滤并返回相关 past_events。

### 1.3 未来事件 `future_events.json`

```json
{
  "events": [
    {
      "id": "fevt-001",
      "personIds": ["张三"],
      "type": "生日",
      "date": "2026-03-15",
      "time": null,
      "summary": "张三生日",
      "reminderRule": "birthday",
      "createdAt": "2026-02-05T10:00:00Z"
    },
    {
      "id": "fevt-002",
      "personIds": ["李四"],
      "type": "约会",
      "date": "2026-02-10",
      "time": "18:30",
      "summary": "和李四晚餐",
      "reminderRule": "appointment",
      "createdAt": "2026-02-05T10:00:00Z"
    }
  ]
}
```

- `reminderRule`：
  - `birthday`：生日/纪念日规则
  - `appointment`：约会规则

---

## 二、提醒规则：单一扫描任务

**不创建一次性提醒**，使用**一个每 15 分钟运行的 Cron** 调用 `scan.js` 扫描，如有需要提醒的内容则输出。

### 2.1 提醒规则

| 事件类型 | 提醒时机 |
|----------|----------|
| 生日 / 纪念日 | 7 天前、3 天前、当天（每年按 MM-DD 匹配） |
| 约会 | 事件前 2 小时、事件当刻 |

### 2.2 定时任务自动配置

安装本 skill 时，执行 `npm install` 会自动运行 `postinstall` 脚本，调用 `node scripts/install.js` 配置定时任务。用户无需手动执行 `openclaw cron add`。

若自动配置失败，可手动运行：
```bash
cd <skill 目录> && npm run install:cron
```

### 2.3 scan.js 行为

- 读取 `portraits.json`（生日 MM-DD）与 `future_events.json`
- 生日/纪念日：按 MM-DD 每年匹配，检查当天、+3 天、+7 天
- 约会：检查当前时间是否落在「事件前 2h」或「事件当刻」窗口内
- 已发送的提醒记录在 `reminders_sent.json`，避免重复

### 2.4 添加未来事件时

仅需写入 `future_events.json`，**无需创建任何 Cron**。扫描任务会自动发现并提醒。

---

## 三、技能行为指南

### 3.1 何时触发本 skill

- 用户提及某人及与其相关的信息、事件。
- 用户说「记一下」「提醒我」「某人生日」「和某人约会」等。
- 用户问「我和张三之前做过什么」「张三喜欢什么」「下周有什么安排」等。

### 3.2 肖像维护

- 解析用户输入中的人名、事件、属性（年龄、手机、喜好等）。
- 更新 `portraits.json`：新建或合并到已有 portrait，追加 `facts`。
- 若事件属于「过去」，同时写入 `past_events.json`。

### 3.3 未来事件与提醒

- 解析日期、时间（支持自然语言，如「下周五晚上 6 点半」）。
- 确定 `reminderRule`：生日/纪念日用 `birthday`，具体时间约会用 `appointment`。
- 写入 `future_events.json` 即可，扫描任务每 15 分钟会自动发现并提醒。
- 向用户确认：「已记录，到时会提醒你。」

### 3.4 过去事件归档

- 用户描述「上周和谁吃饭」「昨天和谁约会」时，写入 `past_events.json`。
- 关联 `personIds`，便于按人查询。

### 3.5 查询

- 「张三的信息」→ 读取 `portraits.json` 中 `张三`，并可选汇总 `past_events` 中与之相关的事件。
- 「我和张三一起做过什么」→ 查询 `past_events` 中 `personIds` 包含张三的事件。
- 「近期有什么社交安排」→ 查询 `future_events.json` 未来 N 天内事件。

---

## 四、配置

在 shell 或 `~/.openclaw/.env` 中：

```bash
# 数据目录（可选，未设置时使用 skill/data/）
export RELATION_KEEPER_DATA="$HOME/.openclaw/relation-keeper"

# 时区（用于计算提醒时间）
export RELATION_KEEPER_TZ="Asia/Shanghai"

# 提醒发送渠道（可选）
# 配置则直接推送到该渠道，如: export RELATION_KEEPER_CHANNEL="telegram:YOUR_CHAT_ID"
# 未配置则推送到当前聊天（main session）
export RELATION_KEEPER_CHANNEL=""
```

---

## 五、自然语言触发示例

| 用户说 | 技能动作 |
|--------|----------|
| 张三生日 3 月 15 号，记一下 | 更新 portrait 生日，创建 future_event + birthday 提醒 |
| 下周五晚 6 点半和李四吃饭 | 创建 appointment，设置 2h 前 + 当刻提醒 |
| 上周和张三在海底捞吃过饭 | 写入 past_event，更新 portrait |
| 张三喜欢钓鱼 | 更新 portrait.facts |
| 张三的电话是 138xxxx1234 | 更新 portrait.phone |
| 张三是男的 / 张三性别 | 更新 portrait.gender |
| 张三 1990 年出生 | 更新 portrait.birthYear / birthDate |
| 张三住朝阳区xx路 | 更新 portrait.address |
| 我和张三做过什么 | 查 past_events，汇总输出 |
| 张三是谁 / 张三的信息 | 输出 portrait + 相关 past_events 摘要 |
| 近期有什么约会 / 生日 | 查 future_events 未来 7–14 天 |

---

## 六、脚本与工具

从 skill 根目录（`relation-keeper/`）运行，需 Node.js 16+：

```bash
# 人物肖像
node scripts/portrait.js get 张三
node scripts/portrait.js upsert 张三 --birthday 03-15 --gender 男 --birthYear 1990 --address "北京市朝阳区xx路" --fact-key 喜好 --fact-value 钓鱼

# 事件
node scripts/events.js future-add --persons 张三 --type 生日 --date 2026-03-15 --summary "张三生日" --rule birthday
node scripts/events.js past-add --persons "张三,李四" --type 吃饭 --date 2026-01-18 --summary "海底捞聚餐"

# 扫描提醒（通常由 Cron 每 15 分钟调用，也可手动执行测试）
node scripts/scan.js

# 配置定时任务（安装时自动执行，也可手动运行）
npm run install:cron
```

## [Additional Markdown]

### README.md

# 关系维护 Relation Keeper Skill

OpenClaw 技能，用于维护、记忆、提醒你的社交关系。

## 功能

- **肖像维护**：随时间累积人物信息（年龄、手机、喜好、共同经历等）
- **未来提醒**：记录生日、纪念日、约会，通过定时扫描分级提醒
- **过去归档**：记录过去的饭局、约会、出游等，便于日后回忆与查询

## 安装

1. 将本 skill 目录复制到 `~/.openclaw/skills/relation-keeper/` 或你的工作区
2. 在 skill 目录下执行 `npm install`，会自动：
   - **创建数据目录** `data/`（skill 目录下）或 `$RELATION_KEEPER_DATA` 及空数据文件
   - **配置定时任务**（每 15 分钟扫描）
3. 确保已安装 OpenClaw，且 `openclaw` 在 PATH 中
4. （可选）在 `~/.openclaw/.env` 中设置环境变量：

```bash
export RELATION_KEEPER_DATA="$HOME/.openclaw/relation-keeper"
export RELATION_KEEPER_TZ="Asia/Shanghai"
export RELATION_KEEPER_CHANNEL="telegram:YOUR_CHAT_ID"  # 配置则推送至该渠道，未配置则推送到当前聊天
```

## 提醒规则

单一**扫描任务**每 15 分钟运行一次，不创建一次性 cron。

| 事件类型 | 提醒时机 |
|----------|----------|
| 生日 / 纪念日 | 7 天前、3 天前、当天（每年按 MM-DD 匹配） |
| 约会 | 事件前 2 小时、事件当刻 |

## 定时任务

安装时执行 `npm install` 会自动运行 `node scripts/install.js` 配置定时任务。若失败，可手动执行：

```bash
npm run install:cron
```

## 脚本

从 skill 根目录运行（需 Node.js 16+）：

```bash
# 人物肖像
node scripts/portrait.js get 张三
node scripts/portrait.js list
node scripts/portrait.js upsert 张三 --birthday 03-15 --gender 男 --birthYear 1990 --address "北京市朝阳区xx路" --fact-key 喜好 --fact-value 钓鱼

# 事件
node scripts/events.js past-add --persons "张三,李四" --type 吃饭 --date 2026-01-18 --summary "海底捞聚餐"
node scripts/events.js future-add --persons 张三 --type 生日 --date 2026-03-15 --summary "张三生日" --rule birthday
node scripts/events.js past-query 张三
node scripts/events.js future-query --days 14

# 扫描（通常由定时任务调用，也可手动测试）
node scripts/scan.js

# 初始化数据目录（单独执行时）
npm run init
```

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| RELATION_KEEPER_DATA | 数据存储目录（未设置时使用 skill/data/） | skill 目录下的 data/ |
| RELATION_KEEPER_TZ | 时区 | Asia/Shanghai |
| RELATION_KEEPER_CHANNEL | 提醒推送渠道（如 telegram:xxx），未配置则推送到当前聊天 | 无 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yujintang",
  "slug": "relation-keeper",
  "displayName": "relation-keeper",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770279625696,
    "commit": "https://github.com/clawdbot/skills/commit/db73af04751a5b9f52b1ab25a291dcb7cb403a7f"
  },
  "history": []
}
```

### data/future_events.json

```json
{
  "events": []
}
```

### data/past_events.json

```json
{
  "events": []
}
```

### data/portraits.json

```json
{
  "people": {
    "李四": {
      "name": "李四",
      "aliases": [],
      "notes": "",
      "updatedAt": "2026-02-05T06:30:14Z",
      "facts": [],
      "gender": "女",
      "birthday": "06-20",
      "birthYear": 1992,
      "birthDate": "1992-06-20",
      "address": "上海市浦东新区xx路"
    }
  }
}
```

### data/reminders_sent.json

```json
{
  "sent": {}
}
```

### package.json

```json
{
  "name": "relation-keeper-skill",
  "version": "1.0.0",
  "description": "关系维护 skill：维护、记忆、提醒社交关系",
  "private": true,
  "scripts": {
    "install:cron": "node scripts/install.js",
    "postinstall": "node scripts/install.js",
    "init": "node -e \"require('./scripts/utils.js').initDataDir(); console.log('✓ 数据目录已初始化:', require('./scripts/utils.js').getDataDir());\""
  },
  "engines": {
    "node": ">=16"
  }
}
```

### scripts/events.js

```javascript
#!/usr/bin/env node
const { loadJson, saveJson, generateId } = require('./utils.js');

function loadPastEvents() {
  const data = loadJson('past_events');
  return data.events || [];
}

function loadFutureEvents() {
  const data = loadJson('future_events');
  return data.events || [];
}

function addPastEvent(personIds, eventType, date, summary, details = '') {
  const evt = {
    id: generateId('pevt'),
    personIds,
    type: eventType,
    date,
    summary,
    details,
    createdAt: new Date().toISOString().replace(/\.\d{3}Z$/, 'Z'),
  };
  const data = loadJson('past_events');
  const events = data.events || [];
  events.push(evt);
  saveJson('past_events', { events });
  return evt;
}

function addFutureEvent(personIds, eventType, date, time, summary, reminderRule = 'appointment') {
  const evt = {
    id: generateId('fevt'),
    personIds,
    type: eventType,
    date,
    time: time || null,
    summary,
    reminderRule,
    createdAt: new Date().toISOString().replace(/\.\d{3}Z$/, 'Z'),
  };
  const data = loadJson('future_events');
  const events = data.events || [];
  events.push(evt);
  saveJson('future_events', { events });
  return evt;
}

function queryPastByPerson(personName) {
  return loadPastEvents().filter((e) => (e.personIds || []).includes(personName));
}

function queryFuture(days = 14) {
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const end = new Date(today);
  end.setDate(end.getDate() + days);

  return loadFutureEvents()
    .filter((e) => {
      try {
        const d = new Date(e.date);
        return d >= today && d <= end;
      } catch {
        return false;
      }
    })
    .sort((a, b) => a.date.localeCompare(b.date));
}

function parseArgs() {
  const args = process.argv.slice(2);
  const cmd = args[0];
  const options = {};
  for (let i = 1; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].slice(2);
      options[key] = args[i + 1] || true;
      if (args[i + 1] && !args[i + 1].startsWith('--')) i++;
    }
  }
  return { cmd, args: args.slice(1), options };
}

function main() {
  const { cmd, options } = parseArgs();
  const persons = (s) => (s || '').split(',').map((x) => x.trim()).filter(Boolean);

  if (cmd === 'past-add') {
    const evt = addPastEvent(
      persons(options.persons),
      options.type,
      options.date,
      options.summary,
      options.details || ''
    );
    console.log(JSON.stringify(evt, null, 2));
  } else if (cmd === 'future-add') {
    const evt = addFutureEvent(
      persons(options.persons),
      options.type,
      options.date,
      options.time,
      options.summary,
      options.rule || 'appointment'
    );
    console.log(JSON.stringify(evt, null, 2));
  } else if (cmd === 'past-query') {
    const person = options.person || process.argv[3];
    if (!person) {
      console.error('用法: node events.js past-query <姓名>');
      process.exit(1);
    }
    queryPastByPerson(person).forEach((e) => console.log(JSON.stringify(e)));
  } else if (cmd === 'future-query') {
    const days = parseInt(options.days || '14', 10);
    queryFuture(days).forEach((e) => console.log(JSON.stringify(e)));
  } else {
    console.error('用法: node events.js <past-add|future-add|past-query|future-query> [选项]');
    process.exit(1);
  }
}

if (require.main === module) main();
```

### scripts/install.js

```javascript
#!/usr/bin/env node
/**
 * 安装脚本：创建数据目录、初始化数据文件、配置定时扫描任务
 * 在 skill 安装时自动运行（通过 package.json postinstall）
 */
const { spawnSync } = require('child_process');
const path = require('path');
const { initDataDir } = require('./utils.js');

const skillDir = path.resolve(__dirname, '..');

// 创建默认数据目录与空数据文件
const dataDir = initDataDir();
console.log('✓ 数据目录已初始化:', dataDir);
const tz = process.env.RELATION_KEEPER_TZ || 'Asia/Shanghai';

const channel = process.env.RELATION_KEEPER_CHANNEL;
const message = `执行以下命令并发送其输出作为提醒：cd ${skillDir} && node scripts/scan.js`;

const args = [
  'cron', 'add',
  '--name', 'Relation Keeper 扫描',
  '--every', '900000',
  '--tz', tz,
];

if (channel && channel.includes(':')) {
  const [ch, to] = channel.split(':', 2);
  args.push('--session', 'isolated', '--message', message, '--announce', '--channel', ch, '--to', to);
} else {
  args.push('--session', 'main', '--system-event', message, '--wake', 'now');
}

try {
  const result = spawnSync('openclaw', args, { stdio: 'inherit' });

  if (result.status !== 0) {
    throw new Error(`openclaw 退出码: ${result.status}`);
  }
  console.log('✓ 定时任务已配置：每 15 分钟扫描一次关系提醒');
  console.log(channel ? '  提醒将推送到配置的渠道' : '  提醒将推送到当前聊天');
} catch (err) {
  console.warn('⚠ 配置定时任务失败（可稍后手动执行 npm run install:cron）');
  console.warn('  请确保 OpenClaw 已安装且 Gateway 已启动');
  // 不 exit(1)，避免 npm install 整体失败
}
```

### scripts/portrait.js

```javascript
#!/usr/bin/env node
const { getDataDir, loadJson, saveJson } = require('./utils.js');

function loadPortraits() {
  const data = loadJson('portraits');
  return data.people || {};
}

function savePortraits(people) {
  saveJson('portraits', { people });
}

function getPortrait(name) {
  const people = loadPortraits();
  if (people[name]) return people[name];
  for (const p of Object.values(people)) {
    if ((p.aliases || []).includes(name)) return p;
  }
  return null;
}

function upsertPortrait(name, opts = {}) {
  const people = loadPortraits();
  const now = new Date().toISOString().replace(/\.\d{3}Z$/, 'Z');

  if (!people[name]) {
    people[name] = {
      name,
      aliases: [],
      notes: '',
      updatedAt: now,
      facts: [],
    };
  }

  const p = people[name];
  p.updatedAt = now;

  if (opts.gender != null) p.gender = opts.gender;
  if (opts.birthday != null) p.birthday = opts.birthday;
  if (opts.birthYear != null) p.birthYear = opts.birthYear;
  if (opts.birthDate != null) p.birthDate = opts.birthDate;
  if (opts.address != null) p.address = opts.address;
  if (opts.phone != null) p.phone = opts.phone;
  if (opts.notes != null) p.notes = opts.notes;
  if (opts.factKey && opts.factValue) {
    const facts = (p.facts || []).filter((f) => f.key !== opts.factKey);
    facts.push({
      key: opts.factKey,
      value: opts.factValue,
      source: opts.factSource || '',
      at: new Date().toISOString().slice(0, 10),
    });
    p.facts = facts.slice(-20);
  }

  savePortraits(people);
  return p;
}

function listPortraits() {
  return Object.values(loadPortraits());
}

function parseArgs() {
  const args = process.argv.slice(2);
  const cmd = args[0];
  const options = {};
  for (let i = 1; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].slice(2).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
      options[key] = args[i + 1] || true;
      if (args[i + 1] && !args[i + 1].startsWith('--')) i++;
    }
  }
  return { cmd, args: args.slice(1), options };
}

function main() {
  const { cmd, args, options } = parseArgs();

  if (cmd === 'get') {
    const name = args.find((a) => !a.startsWith('--')) || options.name;
    if (!name) {
      console.error('用法: node portrait.js get <姓名>');
      process.exit(1);
    }
    const p = getPortrait(name);
    if (p) {
      console.log(JSON.stringify(p, null, 2));
    } else {
      console.error(`未找到人物: ${name}`);
      process.exit(1);
    }
  } else if (cmd === 'list') {
    for (const p of listPortraits()) {
      console.log(`- ${p.name} (更新: ${p.updatedAt || ''})`);
    }
  } else if (cmd === 'upsert') {
    const name = args.find((a) => !a.startsWith('--')) || options.name;
    if (!name) {
      console.error('用法: node portrait.js upsert <姓名> [--gender 男] [--birthday MM-DD] [--birthYear 1990] [--birthDate 1990-03-15] [--address "地址"] [--fact-key X --fact-value Y]');
      process.exit(1);
    }
    const p = upsertPortrait(name, {
      gender: options.gender,
      birthday: options.birthday,
      birthYear: options.birthYear != null ? parseInt(options.birthYear, 10) : undefined,
      birthDate: options.birthDate,
      address: options.address,
      phone: options.phone,
      notes: options.notes,
      factKey: options.factKey,
      factValue: options.factValue,
      factSource: options.factSource,
    });
    console.log(JSON.stringify(p, null, 2));
  } else {
    console.error('用法: node portrait.js <get|list|upsert> [选项]');
    process.exit(1);
  }
}

if (require.main === module) main();
```

### scripts/scan.js

```javascript
#!/usr/bin/env node
/**
 * 社交导航 扫描脚本
 * 每 15 分钟由 OpenClaw Cron 调用，扫描 portraits 与 future_events，
 * 输出需要提醒的内容。已发送的提醒会记录，避免重复。
 */
const { loadJson, saveJson } = require('./utils.js');

function nowLocal() {
  return new Date();
}

function parseMmdd(s) {
  if (!s || typeof s !== 'string') return null;
  s = s.trim();
  if (s.length === 5 && s[2] === '-') {
    const m = parseInt(s.slice(0, 2), 10);
    const d = parseInt(s.slice(3, 5), 10);
    if (m >= 1 && m <= 12 && d >= 1 && d <= 31) return [m, d];
  }
  if (s.length >= 10 && s[4] === '-' && s[7] === '-') {
    const m = parseInt(s.slice(5, 7), 10);
    const d = parseInt(s.slice(8, 10), 10);
    if (m >= 1 && m <= 12 && d >= 1 && d <= 31) return [m, d];
  }
  return null;
}

function loadSentLog() {
  const data = loadJson('reminders_sent');
  return data.sent || {};
}

function markSent(key) {
  const data = loadJson('reminders_sent');
  const sent = data.sent || {};
  sent[key] = nowLocal().toISOString().slice(0, 16);
  const entries = Object.entries(sent).slice(-500);
  data.sent = Object.fromEntries(entries);
  saveJson('reminders_sent', data);
}

function scanBirthdays() {
  const messages = [];
  const now = nowLocal();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const portraits = loadJson('portraits').people || {};
  const future = loadJson('future_events').events || [];
  const sent = loadSentLog();

  const items = [];

  for (const [name, p] of Object.entries(portraits)) {
    const b = p.birthday || p.birthDate;
    if (!b) continue;
    const md = parseMmdd(b);
    if (md) items.push([`${name}生日`, b, `birthday-${name}`]);
  }

  for (const evt of future) {
    if (evt.reminderRule !== 'birthday') continue;
    const summary = evt.summary || '纪念日';
    const dateStr = evt.date || '';
    const md = parseMmdd(dateStr);
    if (md) items.push([summary, dateStr.length >= 10 ? dateStr.slice(5, 10) : dateStr, `fevt-${evt.id || '?'}`]);
  }

  const slots = [[0, '今天'], [3, '3 天后'], [7, '7 天后']];
  for (const [offset, label] of slots) {
    const check = new Date(today);
    check.setDate(check.getDate() + offset);
    for (const [summary, mmdd, keyPrefix] of items) {
      const md = parseMmdd(mmdd);
      if (!md || check.getMonth() + 1 !== md[0] || check.getDate() !== md[1]) continue;
      const key = `${keyPrefix}-${label}-${check.getFullYear()}`;
      if (sent[key]) continue;
      messages.push(`🎂 ${label}是 ${summary}，记得准备祝福/礼物哦。`);
      markSent(key);
    }
  }

  return messages;
}

function scanAppointments() {
  const messages = [];
  const now = nowLocal();
  const future = loadJson('future_events').events || [];
  const sent = loadSentLog();

  for (const evt of future) {
    if (evt.reminderRule !== 'appointment') continue;
    const dateStr = evt.date || '';
    const timeStr = evt.time;
    const summary = evt.summary || '约会';
    const pid = evt.id || '?';

    let dt;
    try {
      if (timeStr) {
        dt = new Date(`${dateStr}T${timeStr}:00`);
      } else {
        dt = new Date(dateStr);
        dt.setHours(18, 30, 0, 0);
      }
    } catch {
      continue;
    }

    const t2h = new Date(dt.getTime() - 2 * 60 * 60 * 1000);
    const window = 20 * 60 * 1000;
    if (now >= t2h && now <= t2h.getTime() + window) {
      const key = `appt-${pid}-2h`;
      if (!sent[key]) {
        messages.push(`⏰ 2 小时后：${summary}，记得出发哦。`);
        markSent(key);
      }
    }

    if (now >= dt && now <= dt.getTime() + window) {
      const key = `appt-${pid}-at`;
      if (!sent[key]) {
        messages.push(`⏰ 现在：${summary}`);
        markSent(key);
      }
    }
  }

  return messages;
}

function main() {
  const messages = [...scanBirthdays(), ...scanAppointments()];
  messages.forEach((m) => console.log(m));
}

main();
```

### scripts/utils.js

```javascript
const fs = require('fs');
const path = require('path');
const os = require('os');

function getDataDir() {
  const base = process.env.RELATION_KEEPER_DATA;
  if (base) {
    return path.resolve(base.replace(/^~/, os.homedir()));
  }
  // 默认使用当前 skill 下的 data 文件夹
  return path.resolve(__dirname, '..', 'data');
}

function getTz() {
  return process.env.RELATION_KEEPER_TZ || 'Asia/Shanghai';
}

function ensureDataDir() {
  const d = getDataDir();
  if (!fs.existsSync(d)) {
    fs.mkdirSync(d, { recursive: true });
  }
  return d;
}

/** 初始化默认数据目录与空数据文件 */
function initDataDir() {
  const d = ensureDataDir();
  const defaults = {
    portraits: { people: {} },
    past_events: { events: [] },
    future_events: { events: [] },
    reminders_sent: { sent: {} },
  };
  for (const [name, data] of Object.entries(defaults)) {
    const filePath = path.join(d, `${name}.json`);
    if (!fs.existsSync(filePath)) {
      fs.writeFileSync(filePath, JSON.stringify(data, null, 2), 'utf-8');
    }
  }
  return d;
}

function loadJson(name) {
  const filePath = path.join(getDataDir(), `${name}.json`);
  if (!fs.existsSync(filePath)) return {};
  const raw = fs.readFileSync(filePath, 'utf-8');
  try {
    return JSON.parse(raw);
  } catch {
    return {};
  }
}

function saveJson(name, data) {
  ensureDataDir();
  const filePath = path.join(getDataDir(), `${name}.json`);
  fs.writeFileSync(filePath, JSON.stringify(data, null, 2), 'utf-8');
}

function generateId(prefix = 'evt') {
  return `${prefix}-${require('crypto').randomBytes(4).toString('hex')}`;
}

module.exports = {
  getDataDir,
  getTz,
  ensureDataDir,
  initDataDir,
  loadJson,
  saveJson,
  generateId,
};
```

