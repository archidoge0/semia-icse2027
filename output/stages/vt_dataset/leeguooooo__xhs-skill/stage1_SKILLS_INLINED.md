---
name: xhs-skill
description: 小红书（创作者中心）登录拿 cookies、发布笔记、导出数据的单一入口技能（浏览器交互委托 agent-browser-stealth）
metadata: {"openclaw":{"emoji":"📌","stage":"workflow"}}
---

本技能是 `xhs-*` 的合并版，目标是让用户只需要 `clawhub install xhs-skill` 一次即可开始使用。

约束：

- 所有浏览器交互（打开页面/点击/输入/上传/截图/登录/导出）全部委托 `agent-browser-stealth`。
- 禁止使用 `agent-browser`（旧通道禁用，统一使用 `agent-browser-stealth`）。
- 所有敏感数据（cookies、导出文件、截图）只落地在本机 `data/` 目录，不要粘贴到聊天里。

执行硬约束（稳定性）：

- 同一 `agent-browser-stealth` session 禁止并发操作（串行执行），否则容易触发 `os error 35` 假失败。
- `snapshot` 的 ref 会漂移：关键动作前后必须重抓 `snapshot -i`，并用 `placeholder/role/text` 做二次定位兜底。
- 扫码不等于登录成功；必须做后验校验（见下方 A 节“登录成功判定”）。

## 安装

```bash
clawhub install xhs-skill
cd skills/xhs-skill
npm i
```

说明：`npm i` 仅用于本技能自带的本地 CLI（二维码解码、cookies 工具）。如果你不需要解码二维码/转换 cookies，也可以只用 `agent-browser-stealth` 完成扫码与导出。

## 目录约定（本机）

建议在你运行命令的工作目录下准备：

- `data/xhs_login_qr.png`：登录页二维码截图（PNG）
- `data/raw_cookies.json`：导出的原始 cookies（JSON）
- `data/xhs_cookies.json`：归一化后的 cookies（JSON）
- `data/exports/<YYYY-MM-DD>/`：导出数据（CSV/XLSX/截图）
- `data/assets/<YYYY-MM-DD>/`：发布笔记用的图标/配图素材与来源记录

```bash
mkdir -p data
```

## A. 登录（扫码）并保存 cookies

目标：登录小红书创作者中心并导出 cookies，避免频繁重复登录。

1. 用 `agent-browser-stealth` 打开登录页：

- `https://creator.xiaohongshu.com/login`
- 若默认展示「手机号/验证码登录」，点击「扫码」切换到二维码视图

2. 让 `agent-browser-stealth` 截图保存二维码（PNG）到 `data/xhs_login_qr.png`

3. （可选）用本地 CLI 解码二维码文本并打印 ASCII 二维码：

```bash
node ./bin/xhs-skill.mjs qr show --in ./data/xhs_login_qr.png
```

OpenClaw 回传规范（强制）：

- 禁止只回传文件路径（例如仅说 `data/xhs_login_qr.png`）。
- 必须先执行 `node ./bin/xhs-skill.mjs qr show --in ./data/xhs_login_qr.png`，然后把输出的二维码文本 + ASCII 二维码直接发给用户。
- 若会话支持图片渲染，再附上二维码截图绝对路径（或图片附件）作为补充。
- 发完二维码后必须暂停，等待用户确认“已扫码”再继续 cookies 导出。

推荐回传模板：

```text
请用小红书 App 扫这个二维码登录。
二维码文本: <qr_text>
<ASCII QR>
```

4. 用小红书 App 扫码完成登录后，导出 cookies 到 `data/raw_cookies.json`（不走 DevTools）：

```bash
agent-browser-stealth cookies --json > ./data/raw_cookies.json
```

5. 归一化 cookies 并保存到 `data/xhs_cookies.json`：

```bash
node ./bin/xhs-skill.mjs cookies normalize --in ./data/raw_cookies.json --out ./data/xhs_cookies.json
node ./bin/xhs-skill.mjs cookies status --in ./data/xhs_cookies.json
```

5.1 推荐用脚本做后验校验（可执行门禁）：

```bash
# 例：先让 agent-browser-stealth 记录当前 URL 与后台探测后的 URL
CURRENT_URL="$(agent-browser-stealth get url)"
agent-browser-stealth open https://creator.xiaohongshu.com/creator/home
PROBE_FINAL_URL="$(agent-browser-stealth get url)"

node ./scripts/verify_login.mjs \
  --cookies ./data/xhs_cookies.json \
  --current-url "$CURRENT_URL" \
  --probe-final-url "$PROBE_FINAL_URL" \
  --json
```

登录成功判定（强制）：

- 必须同时满足以下 2 条才可回报“登录完成”（`web_session` 不再作为硬依赖）：
- 当前 URL 已离开 `/login`
- 可访问创作者后台页面，且不会 401/回跳登录
- 加分项：cookies 中存在“session-like cookie”（例如 `web_session`，或 cookie 名含 `session`）。没有也可能可用，但稳定性更差。
- 任一强制条件不满足，必须回报“登录失败/未完成”，并重试登录流程；禁止误报成功。

登录结果输出契约（JSON）：

```json
{
  "task": "xhs_login",
  "ok": true,
  "checks": {
    "left_login": true,
    "backend_not_rejected": true,
    "has_session_like_cookie": true
  },
  "artifacts": {
    "qr_png": "data/xhs_login_qr.png",
    "raw_cookies": "data/raw_cookies.json",
    "normalized_cookies": "data/xhs_cookies.json"
  }
}
```

失败时 `ok=false`，并给出失败项（例如仍在 `/login`、或 probe 回跳），禁止输出“已完成”。

6. （可选）生成 `Cookie:` header：

```bash
node ./bin/xhs-skill.mjs cookies to-header --in ./data/xhs_cookies.json
```

失败回退：

- 二维码解码失败：通常是没有切到扫码视图或二维码太小，让 `agent-browser-stealth` 放大后重新截图（仍为 PNG）。
- cookies 归一化失败：保留原始 `data/raw_cookies.json`，后续再扩展兼容分支。

## A1. 防封/限流运行规范（强制）

核心结论：小红书风控主要看“节奏 + 指纹 + 行为 + IP + 账号权重”。工具本身不是主因，使用方式才是主因。

强制策略：

1. 真人节奏：
- 禁止连续无停顿点击/填写；关键动作之间必须随机停顿（建议 `1.2s~7s`）。
- 输入优先 `type --delay`（逐字），避免全量瞬时 `fill`。

2. 固定指纹：
- 运行发布脚本时优先固定 `--profile`，并启用 `--headed`。
- 推荐同一账号长期复用同一个 profile 目录，不要每次新建临时环境。

3. 发布频率门禁：
- 同一 profile 默认 `24h <= 3` 篇。
- 两次发布最小间隔默认 `30` 分钟。
- 命中门禁必须中止，不允许强发。

4. 发布前预热行为：
- 先做一次短时正常浏览（首页/创作者后台停留 + 滚动），再进入发布页。
- 禁止“打开页面后立刻提交”。

5. 网络与设备：
- 禁止机房 IP / 高频切换代理。
- 优先家庭网络或手机热点；同账号尽量保持设备/IP 稳定。

6. 被限流后的处理：
- 限流：停自动化，回归手动正常使用 `3~7` 天。
- 封号：仅能申诉；换号时要同时更换 `profile + IP + 设备环境`。

## B. 发布笔记（图文/视频）

输入（用户提供）：

- 笔记类型：图文 或 视频
- 标题、正文、标签（必填）
- 话题（必填；做热点发布时必须是“今天热点”）
- 图片/视频路径（本机绝对路径优先）
- 图标/配图需求（可选）：关键词、风格（扁平/拟物/线性）、主色、是否透明背景
- 热点来源（必填）：来源名、来源 URL、来源日期（`YYYY-MM-DD`）

发布硬门禁（强制）：

1. 先把发布素材整理为 `data/publish_payload.json`（示例）：

```json
{
  "topic": "今日热点：xxxx",
  "source": {
    "name": "央视新闻",
    "url": "https://example.com/news",
    "date": "2026-02-12"
  },
  "post": {
    "title": "20字内标题示例",
    "body": "不少于 80 字的正文......",
    "tags": ["#热点", "#今日新闻", "#小红书运营"],
    "media": ["/abs/path/cover.png", "/abs/path/card_1.png"]
  }
}
```

2. 发布前必须执行校验脚本：

```bash
# 普通模式
node ./scripts/verify_publish_payload.mjs --in ./data/publish_payload.json --tag-registry ./data/tag_registry.json --json

# 今天热点模式（强制 source.date = 今天）
node ./scripts/verify_publish_payload.mjs --in ./data/publish_payload.json --tag-registry ./data/tag_registry.json --mode hot --json
```

3. 只有当校验结果 `ok=true` 才允许进入发布页点击“发布/提交”。
4. 任一校验失败必须中止流程并提示补齐，禁止“只传截图直接发”。

禁止链接（强制）：

- 标题/正文/标签里禁止出现任何链接或域名形态（`http/https`、`www.`、`xxx.com/.cn/...`）。否则有封禁风险。
- 如果内容生成遇到困难或校验不通过：宁可中止，不要“随便发一条”。

反 AI 识别与真实标签（强制）：

- 不承诺“100% 不被识别为 AI”；目标是显著降低风险。
- 正文必须有“个人视角 + 具体事实信号（数字/日期/来源提及）”，并规避模板腔。
- 标签必须来自真实话题池 `data/tag_registry.json`，禁止自造标签。
- 禁止自动把 `#标签` 拼进正文冒充话题。
- 发布前必须在小红书发布页手动选择至少 3 个真实话题，然后再执行 `--confirm --ack-real-topics`。

示例：准备真实标签池（建议每天更新）：

```bash
cat > ./data/tag_registry.json <<'JSON'
{
  "updated_at": "2026-02-24",
  "tags": ["#AI热点", "#人工智能", "#行业观察", "#科技新闻"]
}
JSON
```

一条命令发布（推荐，避免临场写 selector/JS）：

```bash
# 默认只把内容填好并做读回校验，不会点“发布”
node ./scripts/publish_from_payload.mjs \
  --payload ./data/publish_payload.json \
  --mode hot \
  --session xhs \
  --profile ~/.xhs-profile \
  --allow-eval-fallback off \
  --json

# 先手动选择至少 3 个真实话题，再 --confirm 真正提交（会执行频率门禁）
node ./scripts/publish_from_payload.mjs \
  --payload ./data/publish_payload.json \
  --mode hot \
  --session xhs \
  --profile ~/.xhs-profile \
  --confirm \
  --ack-real-topics \
  --min-interval-minutes 30 \
  --max-posts-per-day 3 \
  --rate-log ./data/publish_rate_log.json \
  --json
```

发布可靠性 Checklist（照这个执行，避免“看似发了其实没发/字段没落库”）：

- 正文换行：写入编辑器前把 `\\n` 规范化为真实换行（`text.replaceAll("\\\\n", "\n")`），填完立刻读回校验正文 `innerText` 不包含字面量 `\\n`。
- 标题/正文/标签写入后都要读回校验：标题是否存在且 `<= 20`；正文是否非空且长度达标；标签是否至少 3 个且都以 `#` 开头、并来自 `tag_registry`。
- ProseMirror：正文必须定位到 `.ProseMirror[contenteditable=true]`（不要按普通 input/textarea 假设），并触发必要的 `input/change`。
- 发布按钮：页面可能有多个“发布”入口，必须点击“可见 + enabled + 文案严格匹配”的主按钮；点击后用 URL/页面状态确认已跳转到成功/管理页。
- 图片重传：若需要替换，先点“清空”并在弹窗选择“重新上传”；上传后等待缩略图数量稳定再继续。
- 图片尺寸：截图类 `1280x720` 会让预览很差；发布前用门禁校验图片为竖版 3:4（推荐 `1242x1660`）。
- 串行：同一 `agent-browser-stealth` session 严格串行，必要时 `sleep/wait`，避免 `os error 35` 假失败。

发布成功闭环（强制）：

1. 发布/更新后回到「笔记管理」列表页，确认缩略图/标题已变化。
2. 重新打开该笔记的编辑页，读回校验：`title/body/imgCount/tags` 都存在且符合门禁（否则判失败重试）。

素材准备（可选，省去用户自己找图标/配图）：

1. 用户只给“需求描述”，例如：
- “一个红色爱心线性 icon，透明背景”
- “适合美妆笔记的浅色系贴纸风小图标”
2. 用 `agent-browser-stealth` 搜索并挑选 3-5 个候选（优先免版权/可复用来源）。
2.1 配图“内容一致性”门禁（强烈建议）：

- 截图入库前，先用 `agent-browser-stealth get title`/读 `h1` 检查页面内容确实包含目标关键词（否则可能是误点/错页）。
- 需要更强一致性时再上 OCR（可选），但默认先做 `title/h1` 的低成本校验。
3. 用 `agent-browser-stealth` 直接截图保存到：
- `data/assets/<YYYY-MM-DD>/icons/<name>.png`
- 把来源 URL 追加到：`data/assets/<YYYY-MM-DD>/sources.txt`
4. 进入发布页后按常规上传媒体，并在点击“发布/提交”前设置人工确认点（预览无误再发）。

流程（浏览器侧全部由 `agent-browser-stealth` 完成）：

1. 确保已登录（先完成上面的 A，或已有有效登录态）。
2. 准备并校验 `data/publish_payload.json`（必须 `ok=true`）。
3. 打开发布页面（允许路径变化）。
4. 上传媒体（图文多图/视频文件与封面）。
5. 填写标题/正文/话题/标签：
- 标题必须 `8~20` 字（超过 20 字先裁剪或提示用户改短）
- 正文必须 `>= 80` 字
- 标签至少 3 个，且都以 `#` 开头
- 标签必须命中 `data/tag_registry.json`（真实话题池），禁止占位/自造标签
- 禁止“仅截图素材”直接发布（如只含 `screenshot/login_qr` 等截图文件）
- 正文编辑区按 `ProseMirror` 处理，不要按普通 input 假设
- 每次点击/填写前先刷新 ref，避免 ref 漂移误操作
6. 点击“发布/提交”前暂停，要求用户确认最终预览。
6.1 发布前手动选择至少 3 个真实话题，再用 `--confirm --ack-real-topics` 提交。
7. 发布后记录结果页 URL；失败时截图并记录错误文案。

发布结果输出契约（JSON）：

```json
{
  "task": "xhs_publish",
  "ok": true,
  "result_url": "https://creator.xiaohongshu.com/....",
  "content_checks": {
    "title_len": 18,
    "body_len": 136,
    "tag_count": 3,
    "topic": "今日热点：xxxx",
    "source_date": "2026-02-12"
  },
  "artifacts": {
    "payload_json": "data/publish_payload.json",
    "media_inputs": ["..."],
    "error_screenshot": null
  }
}
```

发布失败时 `ok=false`，并返回 `error_message`、`error_screenshot` 路径和未通过的 `missing_checks`。

## C. 导出创作者中心数据（CSV/XLSX 或截图）

目标：把创作者中心关键数据导出到 `data/exports/<YYYY-MM-DD>/`，用于后续分析。

1. 确认已登录。
2. 用 `agent-browser-stealth` 进入创作者中心的常用分析页（仪表盘/内容分析/粉丝分析）。
3. 每个页面：
- 优先使用页面自带导出（如有）到 `data/exports/<date>/`
- 无导出时：保存关键区块截图到同目录
4. 记录：导出时间范围、口径说明、页面 URL。

## 本地 CLI（本技能自带）

命令：

- `node ./bin/xhs-skill.mjs qr show --in <pngPath>`
- `node ./bin/xhs-skill.mjs cookies normalize --in <jsonPath> --out <outPath>`
- `node ./bin/xhs-skill.mjs cookies status --in <cookiesJsonPath>`
- `node ./bin/xhs-skill.mjs cookies to-header --in <cookiesJsonPath>`
- `node ./scripts/verify_publish_payload.mjs --in <payloadJsonPath> --tag-registry ./data/tag_registry.json [--mode hot]`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leeguooooo",
  "slug": "xhs-skill",
  "displayName": "Xhs Skill",
  "latest": {
    "version": "1.0.10",
    "publishedAt": 1771931028230,
    "commit": "https://github.com/openclaw/skills/commit/f30eab20afe65fccd63e8e5590142b4df0e7fdcc"
  },
  "history": [
    {
      "version": "1.0.8",
      "publishedAt": 1770959502928,
      "commit": "https://github.com/openclaw/skills/commit/011a746bf6b91da068dad230c23ff75558b2af34"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1770918476694,
      "commit": "https://github.com/openclaw/skills/commit/b72d0aeb7cb2eb684fd8723a31d1f53e9feba373"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770872279577,
      "commit": "https://github.com/openclaw/skills/commit/442ad8d47e8878cd1b7de717cfd0ebbc91a005bd"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770743175506,
      "commit": "https://github.com/openclaw/skills/commit/c6b68741905d770684f390f0c6dbc6948f9aae2a"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "XHS Skill"
  short_description: "小红书登录、发布、导出一体化流程技能（含发布前强校验）。"
  default_prompt: "用 xhs-skill 帮我完成小红书热点发布，先校验标题正文标签和素材再提交。"
```

### bin/xhs-skill.mjs

```
#!/usr/bin/env node
import { main } from '../cli.mjs';

main(process.argv.slice(2)).catch((err) => {
  const msg = err && typeof err === 'object' && 'stack' in err ? err.stack : String(err);
  console.error(msg);
  process.exitCode = 1;
});
```

### cli.mjs

```
import { parseArgs } from 'node:util';
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import qrcodeTerminal from 'qrcode-terminal';

import { decodeQrFromPng } from './lib/qr.mjs';
import {
  normalizeCookiesPayload,
  cookiesToHeaderString,
  summarizeCookies,
} from './lib/cookies.mjs';

function usage() {
  return `xhs-skill

Usage:
  xhs-skill qr show --in <pngPath>
  xhs-skill qr show-text --text <string>

  xhs-skill cookies normalize --in <jsonPath> --out <outPath>
  xhs-skill cookies to-header --in <cookiesJsonPath>
  xhs-skill cookies status --in <cookiesJsonPath>

Notes:
  - QR decode currently supports PNG input (agent-browser-stealth should save screenshots as PNG).
  - cookies JSON can be either an array of cookies or an object containing {cookies:[...]}.
`;
}

function die(msg, code = 2) {
  const e = new Error(msg);
  e.exitCode = code;
  throw e;
}

async function ensureDirForFile(p) {
  await mkdir(dirname(p), { recursive: true });
}

async function cmdQrShow(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      in: { type: 'string' },
      json: { type: 'boolean', default: false },
      ascii: { type: 'boolean', default: true },
    },
    allowPositionals: true,
  });

  const inPath = values.in ? resolve(values.in) : null;
  if (!inPath) die('Missing --in <pngPath>');

  const { text } = await decodeQrFromPng(inPath);
  if (values.json) {
    console.log(JSON.stringify({ qr_text: text, source_png: inPath }, null, 2));
    return;
  }

  console.log(text);
  if (values.ascii) {
    qrcodeTerminal.generate(text, { small: true });
  }
}

async function cmdQrShowText(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      text: { type: 'string' },
      json: { type: 'boolean', default: false },
      ascii: { type: 'boolean', default: true },
    },
    allowPositionals: true,
  });

  const text = values.text;
  if (!text) die('Missing --text <string>');

  if (values.json) {
    console.log(JSON.stringify({ qr_text: text }, null, 2));
    return;
  }

  console.log(text);
  if (values.ascii) {
    qrcodeTerminal.generate(text, { small: true });
  }
}

async function cmdCookiesNormalize(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      in: { type: 'string' },
      out: { type: 'string' },
    },
    allowPositionals: true,
  });

  const inPath = values.in ? resolve(values.in) : null;
  const outPath = values.out ? resolve(values.out) : null;
  if (!inPath) die('Missing --in <jsonPath>');
  if (!outPath) die('Missing --out <outPath>');

  const raw = await readFile(inPath, 'utf8');
  let parsed;
  try {
    parsed = JSON.parse(raw);
  } catch {
    die(`Invalid JSON: ${inPath}`);
  }

  const normalized = normalizeCookiesPayload(parsed);
  await ensureDirForFile(outPath);
  await writeFile(outPath, JSON.stringify(normalized, null, 2) + '\n', 'utf8');
  console.log(`Wrote ${normalized.cookies.length} cookies to ${outPath}`);
}

async function cmdCookiesToHeader(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      in: { type: 'string' },
      json: { type: 'boolean', default: false },
    },
    allowPositionals: true,
  });

  const inPath = values.in ? resolve(values.in) : null;
  if (!inPath) die('Missing --in <cookiesJsonPath>');

  const raw = await readFile(inPath, 'utf8');
  const parsed = JSON.parse(raw);
  const normalized = normalizeCookiesPayload(parsed);
  const header = cookiesToHeaderString(normalized.cookies);

  if (values.json) {
    console.log(JSON.stringify({ header, cookie_count: normalized.cookies.length }, null, 2));
    return;
  }
  console.log('Cookie: ' + header);
}

async function cmdCookiesStatus(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      in: { type: 'string' },
      json: { type: 'boolean', default: false },
    },
    allowPositionals: true,
  });

  const inPath = values.in ? resolve(values.in) : null;
  if (!inPath) die('Missing --in <cookiesJsonPath>');

  const raw = await readFile(inPath, 'utf8');
  const parsed = JSON.parse(raw);
  const normalized = normalizeCookiesPayload(parsed);
  const summary = summarizeCookies(normalized.cookies);

  if (values.json) {
    console.log(JSON.stringify({ ...summary, source: inPath }, null, 2));
    return;
  }

  console.log(`cookies: ${summary.count}`);
  console.log(`domains: ${summary.domains.join(', ') || '(none)'}`);
  console.log(`sessionCookies: ${summary.sessionCount}`);
  console.log(`persistentCookies: ${summary.persistentCount}`);
  if (summary.earliestExpiry) console.log(`earliestExpiry: ${summary.earliestExpiry}`);
  if (summary.latestExpiry) console.log(`latestExpiry: ${summary.latestExpiry}`);
}

export async function main(argv) {
  const [cmd, sub, ...rest] = argv;

  if (!cmd || cmd === '-h' || cmd === '--help' || cmd === 'help') {
    console.log(usage());
    return;
  }

  try {
    if (cmd === 'qr' && sub === 'show') return await cmdQrShow(rest);
    if (cmd === 'qr' && sub === 'show-text') return await cmdQrShowText(rest);

    if (cmd === 'cookies' && sub === 'normalize') return await cmdCookiesNormalize(rest);
    if (cmd === 'cookies' && sub === 'to-header') return await cmdCookiesToHeader(rest);
    if (cmd === 'cookies' && sub === 'status') return await cmdCookiesStatus(rest);

    die(`Unknown command: ${cmd} ${sub || ''}`.trim());
  } catch (e) {
    if (e && typeof e === 'object' && 'exitCode' in e) {
      console.error(e.message);
      process.exitCode = e.exitCode;
      return;
    }
    throw e;
  }
}
```

### lib/cookies.mjs

```
function asString(v) {
  if (v === null || v === undefined) return '';
  return String(v);
}

function pick(obj, keys) {
  for (const k of keys) {
    if (obj && Object.prototype.hasOwnProperty.call(obj, k) && obj[k] !== undefined) return obj[k];
  }
  return undefined;
}

function normalizeSameSite(v) {
  const s = asString(v).toLowerCase();
  if (!s) return undefined;
  if (s === 'lax') return 'Lax';
  if (s === 'strict') return 'Strict';
  if (s === 'none') return 'None';
  return undefined;
}

function normalizeExpires(v) {
  if (v === null || v === undefined || v === '') return undefined;

  // Common formats:
  // - Playwright uses seconds since epoch (number)
  // - Chrome exports can use milliseconds or ISO strings
  if (typeof v === 'number') {
    if (v <= 0) return undefined;
    // Heuristic: treat > 10^12 as ms
    const ms = v > 1e12 ? v : v * 1000;
    return new Date(ms).toISOString();
  }

  const s = asString(v).trim();
  if (!s) return undefined;

  const n = Number(s);
  if (!Number.isNaN(n)) {
    const ms = n > 1e12 ? n : n * 1000;
    return new Date(ms).toISOString();
  }

  const d = new Date(s);
  if (!Number.isNaN(d.getTime())) return d.toISOString();
  return undefined;
}

export function normalizeCookieObject(c) {
  if (!c || typeof c !== 'object') return null;

  const name = asString(pick(c, ['name', 'Name'])).trim();
  const value = asString(pick(c, ['value', 'Value'])).trim();
  if (!name) return null;

  const domain = asString(pick(c, ['domain', 'Domain'])).trim() || '.xiaohongshu.com';
  const path = asString(pick(c, ['path', 'Path'])).trim() || '/';

  const httpOnly = Boolean(pick(c, ['httpOnly', 'http_only', 'HttpOnly']));
  const secure = Boolean(pick(c, ['secure', 'Secure']));

  const sameSite = normalizeSameSite(pick(c, ['sameSite', 'same_site', 'SameSite']));
  const expires = normalizeExpires(pick(c, ['expires', 'expirationDate', 'expiry', 'Expires', 'Expiration']));

  return {
    name,
    value,
    domain,
    path,
    httpOnly,
    secure,
    sameSite,
    expires,
  };
}

export function normalizeCookiesPayload(input) {
  let cookiesRaw = input;
  if (input && typeof input === 'object' && !Array.isArray(input)) {
    // Supported shapes:
    // - [...]
    // - { cookies: [...] }
    // - { data: { cookies: [...] } } (agent-browser-stealth --json)
    // - { success: true, data: { cookies: [...] }, error: null } (agent-browser-stealth --json)
    if (Array.isArray(input.cookies)) {
      cookiesRaw = input.cookies;
    } else if (input.data && typeof input.data === 'object' && Array.isArray(input.data.cookies)) {
      cookiesRaw = input.data.cookies;
    }
  }

  if (!Array.isArray(cookiesRaw)) {
    throw new Error('Unsupported cookies JSON: expected array or {cookies:[...]}');
  }

  const cookies = [];
  for (const c of cookiesRaw) {
    const n = normalizeCookieObject(c);
    if (n) cookies.push(n);
  }

  if (cookies.length === 0) {
    throw new Error('No cookies parsed after normalization');
  }

  return {
    generated_at: new Date().toISOString(),
    format: 'cookie_list_v1',
    cookies,
  };
}

export function cookiesToHeaderString(cookies) {
  const parts = [];
  for (const c of cookies) {
    if (!c || typeof c !== 'object') continue;
    const name = asString(c.name).trim();
    const value = asString(c.value);
    if (!name) continue;
    parts.push(`${name}=${value}`);
  }
  return parts.join('; ');
}

export function summarizeCookies(cookies) {
  const domains = new Set();
  let sessionCount = 0;
  let persistentCount = 0;
  let earliest = null;
  let latest = null;

  for (const c of cookies) {
    if (!c || typeof c !== 'object') continue;
    if (c.domain) domains.add(String(c.domain));

    if (c.expires) {
      persistentCount += 1;
      const t = new Date(c.expires).getTime();
      if (!Number.isNaN(t)) {
        if (earliest === null || t < earliest) earliest = t;
        if (latest === null || t > latest) latest = t;
      }
    } else {
      sessionCount += 1;
    }
  }

  return {
    count: cookies.length,
    domains: Array.from(domains).sort(),
    sessionCount,
    persistentCount,
    earliestExpiry: earliest ? new Date(earliest).toISOString() : null,
    latestExpiry: latest ? new Date(latest).toISOString() : null,
  };
}
```

### lib/image.mjs

```
import { readFile } from 'node:fs/promises';

function u32be(buf, off) {
  return (buf[off] << 24) | (buf[off + 1] << 16) | (buf[off + 2] << 8) | buf[off + 3];
}

function u16be(buf, off) {
  return (buf[off] << 8) | buf[off + 1];
}

function isPng(buf) {
  return (
    buf.length >= 24 &&
    buf[0] === 0x89 &&
    buf[1] === 0x50 &&
    buf[2] === 0x4e &&
    buf[3] === 0x47 &&
    buf[4] === 0x0d &&
    buf[5] === 0x0a &&
    buf[6] === 0x1a &&
    buf[7] === 0x0a
  );
}

function parsePngSize(buf) {
  // PNG signature(8) + IHDR length(4) + type(4) => width starts at offset 16
  const width = u32be(buf, 16);
  const height = u32be(buf, 20);
  if (!Number.isFinite(width) || !Number.isFinite(height) || width <= 0 || height <= 0) {
    throw new Error('Invalid PNG IHDR size');
  }
  return { width, height, format: 'png' };
}

function isJpeg(buf) {
  return buf.length >= 4 && buf[0] === 0xff && buf[1] === 0xd8;
}

function parseJpegSize(buf) {
  // Walk markers until SOF0/SOF2.
  let i = 2; // after SOI
  while (i + 4 < buf.length) {
    if (buf[i] !== 0xff) {
      i += 1;
      continue;
    }
    // skip fill bytes 0xFF
    while (i < buf.length && buf[i] === 0xff) i += 1;
    if (i >= buf.length) break;
    const marker = buf[i];
    i += 1;

    // markers without length
    if (marker === 0xd9 || marker === 0xda) break; // EOI / SOS
    if (i + 2 > buf.length) break;
    const segLen = u16be(buf, i);
    if (segLen < 2) break;
    const segStart = i + 2;

    // SOF0(0xC0) / SOF2(0xC2) baseline/progressive
    if (marker === 0xc0 || marker === 0xc2) {
      if (segStart + 5 >= buf.length) break;
      const height = u16be(buf, segStart + 1);
      const width = u16be(buf, segStart + 3);
      if (width <= 0 || height <= 0) throw new Error('Invalid JPEG SOF size');
      return { width, height, format: 'jpeg' };
    }

    i = i + segLen;
  }
  throw new Error('Unsupported JPEG (no SOF marker found)');
}

export async function getImageSize(path) {
  const buf = await readFile(path);
  if (isPng(buf)) return parsePngSize(buf);
  if (isJpeg(buf)) return parseJpegSize(buf);
  throw new Error('Unsupported image format (only PNG/JPEG)');
}

```

### lib/qr.mjs

```
import { readFile } from 'node:fs/promises';
import jsQR from 'jsqr';
import { PNG } from 'pngjs';

export async function decodeQrFromPng(pngPath) {
  const buf = await readFile(pngPath);
  let png;
  try {
    png = PNG.sync.read(buf);
  } catch (e) {
    throw new Error(`Failed to read PNG: ${pngPath}`);
  }

  const code = jsQR(new Uint8ClampedArray(png.data), png.width, png.height);
  if (!code || !code.data) {
    throw new Error(`No QR code detected in PNG: ${pngPath}`);
  }

  return {
    text: code.data,
    width: png.width,
    height: png.height,
  };
}
```

### package.json

```json
{
  "name": "xhs-skill",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "description": "Local CLI helpers for xhs-skill (QR decode + cookies utils)",
  "bin": {
    "xhs-skill": "./bin/xhs-skill.mjs"
  },
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "jsqr": "^1.4.0",
    "pngjs": "^7.0.0",
    "qrcode-terminal": "^0.12.0"
  }
}
```

### scripts/publish_from_payload.mjs

```
#!/usr/bin/env node
import { parseArgs } from 'node:util';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const BROWSER_BIN = 'agent-browser-stealth';

function usage() {
  return `publish_from_payload

Goal:
  Read data/publish_payload*.json and run a serial publish flow via agent-browser-stealth:
  warmup -> open publish -> ensure 图文 -> upload -> humanized typing -> (optional) publish -> readback checks.

Usage:
  node ./scripts/publish_from_payload.mjs --payload ./data/publish_payload.json [--mode hot] [--session xhs] [--profile ~/.xhs-profile] [--confirm] [--json]
  node ./scripts/publish_from_payload.mjs --payload ./data/publish_payload.json [--confirm] [--min-interval-minutes 30] [--max-posts-per-day 3] [--rate-log ./data/publish_rate_log.json]
  node ./scripts/publish_from_payload.mjs --payload ./data/publish_payload.json [--humanize on|off] [--headed on|off] [--allow-eval-fallback off] [--ack-real-topics]

Notes:
  - By default this script DOES NOT click "发布". Use --confirm to actually submit.
  - Anti-risk defaults are enabled: headed mode, random pauses, and pre-publish warmup browsing.
  - It never auto-appends hashtags into body; select real topics manually in XHS UI.
  - For stable fingerprints, prefer fixed --profile (especially when using --confirm).
  - It will hard-fail if title/body contain link-like text (http/www/domain).
`;
}

const browserRuntime = {
  profile: '',
  headed: true,
};

function str(v) {
  return String(v || '').trim();
}

function containsLinkLike(text) {
  const s = String(text || '').trim();
  if (!s) return false;
  if (/https?:\/\//i.test(s)) return true;
  if (/www\./i.test(s)) return true;
  if (/\b[a-z0-9-]+\.(com|cn|net|org|io|me|co|app|dev)\b/i.test(s)) return true;
  return false;
}

function normalizeBodyText(body) {
  // JSON payload may contain literal "\\n" (two chars). Convert to actual newlines.
  return String(body || '').replaceAll('\\n', '\n');
}

function uniqHashtags(tags) {
  const out = [];
  const seen = new Set();
  for (const t of tags) {
    const v = str(t);
    if (!v) continue;
    const x = v.startsWith('#') ? v : `#${v}`;
    const k = x.toLowerCase();
    if (seen.has(k)) continue;
    seen.add(k);
    out.push(x);
  }
  return out;
}

function parseFirstJsonObject(text) {
  const s = String(text || '').trim();
  if (!s) return null;
  const i = s.indexOf('{');
  const j = s.lastIndexOf('}');
  if (i < 0 || j <= i) return null;
  try {
    return JSON.parse(s.slice(i, j + 1));
  } catch {
    return null;
  }
}

function toPositiveInt(value, fallback) {
  const n = Number(value);
  if (!Number.isFinite(n) || n <= 0) return fallback;
  return Math.floor(n);
}

function parseToggle(value, fallback = true) {
  const s = String(value ?? '').trim().toLowerCase();
  if (!s) return fallback;
  if (['1', 'true', 'on', 'yes', 'y'].includes(s)) return true;
  if (['0', 'false', 'off', 'no', 'n'].includes(s)) return false;
  return fallback;
}

function randInt(min, max) {
  const lo = Math.max(1, Math.floor(min));
  const hi = Math.max(lo, Math.floor(max));
  return lo + Math.floor(Math.random() * (hi - lo + 1));
}

function nowISO() {
  return new Date().toISOString();
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, Math.max(0, Number(ms) || 0)));
}

function isPublishSuccessUrl(url) {
  const s = str(url);
  if (!s) return false;
  return /https?:\/\/creator\.xiaohongshu\.com\/publish\/success(?:[/?#]|$)/i.test(s);
}

async function pollPublishSuccessUrl(
  session,
  {
    maxAttempts = 25,
    intervalMs = 1200,
  } = {}
) {
  const attempts = Math.max(1, toPositiveInt(maxAttempts, 25));
  const interval = Math.max(200, toPositiveInt(intervalMs, 1200));

  let lastUrl = '';
  for (let i = 1; i <= attempts; i++) {
    const r = await ab(session, ['get', 'url'], { allowFail: true });
    const currentUrl = str(r.stdout);
    if (currentUrl) lastUrl = currentUrl;
    if (r.code === 0 && isPublishSuccessUrl(currentUrl)) {
      return {
        ok: true,
        attempts_used: i,
        max_attempts: attempts,
        interval_ms: interval,
        url: currentUrl,
      };
    }
    if (i < attempts) await sleep(interval);
  }

  return {
    ok: false,
    attempts_used: attempts,
    max_attempts: attempts,
    interval_ms: interval,
    last_url: lastUrl || null,
  };
}

async function readJsonSafe(filePath, fallbackValue) {
  try {
    const raw = await readFile(filePath, 'utf8');
    return JSON.parse(raw);
  } catch {
    return fallbackValue;
  }
}

async function writeJsonAtomic(filePath, value) {
  const full = path.resolve(filePath);
  await mkdir(path.dirname(full), { recursive: true });
  await writeFile(full, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
}

async function humanPause(session, minMs, maxMs, label) {
  const ms = randInt(minMs, maxMs);
  await ab(session, ['wait', ms], { allowFail: true });
  return { label, wait_ms: ms };
}

async function runWarmupBrowsing(session) {
  const steps = [];

  const runStep = async (label, args) => {
    const r = await ab(session, args, { allowFail: true });
    steps.push({ label, ok: r.code === 0 });
    return r.code === 0;
  };

  await runStep('open_explore', ['open', 'https://www.xiaohongshu.com/explore']);
  await runStep('wait_explore_loaded', ['wait', '--load', 'domcontentloaded']);
  steps.push(await humanPause(session, 6000, 12000, 'dwell_explore_before_scroll'));
  await runStep('scroll_explore_once', ['eval', 'window.scrollTo(0, Math.max(500, Math.floor(window.innerHeight * 0.8))); "ok";']);
  steps.push(await humanPause(session, 5000, 10000, 'dwell_explore_after_scroll'));

  await runStep('open_creator_home', ['open', 'https://creator.xiaohongshu.com/creator/home']);
  await runStep('wait_creator_home_loaded', ['wait', '--load', 'networkidle']);
  steps.push(await humanPause(session, 4000, 9000, 'dwell_creator_home'));

  return steps;
}

function normalizeRateEntries(raw) {
  if (Array.isArray(raw)) return raw;
  if (raw && typeof raw === 'object' && Array.isArray(raw.entries)) return raw.entries;
  return [];
}

function checkPublishRateGate(entries, { profileKey, minIntervalMinutes, maxPostsPerDay }) {
  const now = Date.now();
  const dayAgo = now - 24 * 60 * 60 * 1000;
  const minIntervalMs = minIntervalMinutes * 60 * 1000;

  const own = entries.filter((x) => x && x.profile_key === profileKey && Number.isFinite(Number(x.ts)));
  const ownLast24h = own.filter((x) => Number(x.ts) >= dayAgo).sort((a, b) => Number(a.ts) - Number(b.ts));

  const count24h = ownLast24h.length;
  const latest = ownLast24h.length ? ownLast24h[ownLast24h.length - 1] : null;
  const sinceLastMs = latest ? Math.max(0, now - Number(latest.ts)) : null;

  if (count24h >= maxPostsPerDay) {
    return {
      ok: false,
      reason: 'too_many_posts_24h',
      count_24h: count24h,
      max_posts_per_day: maxPostsPerDay,
    };
  }

  if (sinceLastMs !== null && sinceLastMs < minIntervalMs) {
    return {
      ok: false,
      reason: 'min_interval_not_met',
      minutes_since_last: Math.floor(sinceLastMs / 60000),
      min_interval_minutes: minIntervalMinutes,
      wait_more_minutes: Math.ceil((minIntervalMs - sinceLastMs) / 60000),
    };
  }

  return {
    ok: true,
    count_24h: count24h,
    max_posts_per_day: maxPostsPerDay,
    min_interval_minutes: minIntervalMinutes,
  };
}

function run(cmd, args, { stdinText } = {}) {
  return new Promise((resolve, reject) => {
    const p = spawn(cmd, args, { stdio: ['pipe', 'pipe', 'pipe'] });
    let out = '';
    let err = '';
    p.stdout.on('data', (d) => (out += d));
    p.stderr.on('data', (d) => (err += d));
    p.on('error', reject);
    p.on('close', (code) => {
      resolve({ code: code ?? 1, stdout: out, stderr: err });
    });
    if (stdinText) p.stdin.write(stdinText);
    p.stdin.end();
  });
}

async function ab(session, args, { allowFail = false } = {}) {
  const full = [];
  if (browserRuntime.headed) full.push('--headed');
  if (browserRuntime.profile) full.push('--profile', browserRuntime.profile);
  if (session) full.push('--session', session);
  full.push(...args);
  const r = await run(BROWSER_BIN, full);
  if (!allowFail && r.code !== 0) {
    const msg = `${BROWSER_BIN} failed: ${args.join(' ')}\n${r.stderr || r.stdout}`;
    throw new Error(msg.trim());
  }
  return r;
}

function extractRefsFromSnapshotJson(obj) {
  // agent-browser-stealth snapshot --json output formats have changed over time.
  // Newer builds may return: { success:true, data:{ refs:{ e1:{name,role}, ... }, snapshot:"... [ref=e1]" } }
  // Older builds may embed refs as "@e123" tokens inside a tree. Normalize both to "@eN".
  if (obj && typeof obj === 'object' && obj.data && typeof obj.data === 'object') {
    const refsMap = obj.data.refs;
    if (refsMap && typeof refsMap === 'object' && !Array.isArray(refsMap)) {
      const out = [];
      for (const [k, v] of Object.entries(refsMap)) {
        const key = String(k || '').trim();
        if (!/^e\d+$/i.test(key)) continue;
        out.push({
          ref: `@${key}`,
          role: typeof v?.role === 'string' ? v.role : undefined,
          name:
            typeof v?.name === 'string'
              ? v.name
              : typeof v?.text === 'string'
                ? v.text
                : typeof v?.label === 'string'
                  ? v.label
                  : undefined,
        });
      }
      if (out.length) return out;
    }
  }

  const out = [];
  const seen = new Set();
  const maxNodes = 5000;
  let visited = 0;

  const push = (ref, meta) => {
    if (!ref || typeof ref !== 'string') return;
    let r = ref.trim();
    if (/^e\d+$/i.test(r)) r = `@${r}`;
    if (!/^@e\d+$/i.test(r)) return;
    if (seen.has(r)) return;
    seen.add(r);
    out.push({ ref: r, ...meta });
  };

  const walk = (v, meta) => {
    if (visited++ > maxNodes) return;
    if (v === null || v === undefined) return;
    const t = typeof v;
    if (t === 'string') {
      // Sometimes refs appear embedded in strings; capture exact tokens only.
      if (/^(@)?e\d+$/i.test(v.trim())) push(v.trim(), meta);
      return;
    }
    if (t !== 'object') return;

    if (Array.isArray(v)) {
      for (const it of v) walk(it, meta);
      return;
    }

    const nextMeta = { ...meta };
    for (const [k, val] of Object.entries(v)) {
      if (k === 'ref' && typeof val === 'string') push(val, nextMeta);
      if (k === 'role' && typeof val === 'string') nextMeta.role = val;
      if ((k === 'name' || k === 'text' || k === 'label') && typeof val === 'string') nextMeta.name = val;
    }

    for (const val of Object.values(v)) walk(val, nextMeta);
  };

  walk(obj, {});
  return out;
}

function pickBestUploadRef(refs) {
  if (!refs.length) return null;
  const score = (r) => {
    const name = String(r.name || '');
    const role = String(r.role || '').toLowerCase();
    let s = 0;
    if (/上传|选择|添加|导入/.test(name)) s += 5;
    if (/图片|图文|封面|相册|照片/.test(name)) s += 3;
    if (/文件|file/i.test(name)) s += 2;
    if (/视频/.test(name)) s -= 6;
    if (role === 'button') s += 2;
    if (role === 'textbox') s += 1;
    return s;
  };
  let best = refs[0];
  let bestScore = score(best);
  for (const r of refs.slice(1)) {
    const sc = score(r);
    if (sc > bestScore) {
      best = r;
      bestScore = sc;
    }
  }
  return best.ref;
}

async function verifyPayload(payloadPath, mode) {
  const verifyScript = path.join(__dirname, 'verify_publish_payload.mjs');
  const r = await run(process.execPath, [
    verifyScript,
    '--in',
    payloadPath,
    ...(mode ? ['--mode', mode] : []),
    '--json',
  ]);
  const txt = (r.stdout || '').trim();
  const parsed = txt ? parseFirstJsonObject(txt) : null;
  return { code: r.code, result: parsed, raw: { stdout: r.stdout, stderr: r.stderr } };
}

function jsFillProseMirror(body) {
  // Keep it self-contained, no selectors beyond "ProseMirror + contenteditable".
  const b = JSON.stringify(String(body || ''));
  return `
(() => {
  const body = ${b};
  const root =
    document.querySelector('.ProseMirror[contenteditable="true"]') ||
    document.querySelector('[contenteditable="true"].ProseMirror') ||
    document.querySelector('.ProseMirror');
  if (!root) return JSON.stringify({ ok: false, error: 'ProseMirror not found' });
  root.focus();

  // Replace content with <p> per line. This is more stable than execCommand on ProseMirror.
  const lines = body.split('\\n');
  root.innerHTML = '';
  for (const line of lines) {
    const p = document.createElement('p');
    p.textContent = line.length ? line : '\\u00A0';
    root.appendChild(p);
  }

  root.dispatchEvent(new Event('input', { bubbles: true }));
  root.dispatchEvent(new Event('change', { bubbles: true }));

  const readback = (root.innerText || '').trimEnd();
  return JSON.stringify({ ok: true, len: readback.length, has_literal_backslash_n: readback.includes('\\\\n'), readback });
})()
`.trim();
}

function jsReadback() {
  return `
(() => {
  const titleEl =
    document.querySelector('input[maxlength]') ||
    document.querySelector('input[placeholder*="标题"]') ||
    document.querySelector('input[type="text"]');
  const title = titleEl ? String(titleEl.value || '') : '';

  const pm =
    document.querySelector('.ProseMirror[contenteditable="true"]') ||
    document.querySelector('[contenteditable="true"].ProseMirror') ||
    document.querySelector('.ProseMirror');
  const body = pm ? String(pm.innerText || '') : '';

  const fileInputs = Array.from(document.querySelectorAll('input[type="file"]')).map((i) => ({
    accept: i.accept || '',
    multiple: !!i.multiple,
    disabled: !!i.disabled,
    visible: !!(i.offsetWidth || i.offsetHeight || i.getClientRects().length),
  }));

  return JSON.stringify({ ok: true, title, body, body_len: body.trim().length, file_inputs: fileInputs });
})()
`.trim();
}

function jsSelectBestFileInput({ expectMultiple }) {
  const m = expectMultiple ? 'true' : 'false';
  return `
(() => {
  const expectMultiple = ${m};
  const inputs = Array.from(document.querySelectorAll('input[type="file"]'));
  if (!inputs.length) return JSON.stringify({ ok: false, error: 'No input[type=file] found' });

  const visible = (el) => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
  const norm = (s) => String(s || '').toLowerCase();

  let best = null;
  let bestScore = -1e9;
  let bestIndex = -1;

  for (let i = 0; i < inputs.length; i++) {
    const el = inputs[i];
    if (!el) continue;
    const accept = norm(el.accept);
    const disabled = !!el.disabled;
    const multi = !!el.multiple;
    const vis = visible(el);

    let score = 0;
    if (!disabled) score += 5;
    if (accept.includes('image') || accept.includes('png') || accept.includes('jpg') || accept.includes('jpeg')) score += 4;
    if (accept.includes('video') || accept.includes('mp4') || accept.includes('mov')) score -= 8;
    if (expectMultiple && multi) score += 3;
    if (expectMultiple && !multi) score -= 2;
    if (!expectMultiple && !multi) score += 1;
    if (vis) score += 1;

    if (score > bestScore) {
      bestScore = score;
      best = el;
      bestIndex = i;
    }
  }

  if (!best) return JSON.stringify({ ok: false, error: 'No suitable file input found' });

  // Tag it so agent-browser-stealth upload can target it reliably.
  best.id = 'xhs_skill_upload_input';
  best.setAttribute('data-xhs-skill', 'upload');

  return JSON.stringify({
    ok: true,
    count: inputs.length,
    chosen: {
      index: bestIndex,
      accept: best.accept || '',
      multiple: !!best.multiple,
      disabled: !!best.disabled,
      visible: ${'!!(best.offsetWidth || best.offsetHeight || best.getClientRects().length)'}
    }
  });
})()
`.trim();
}

async function main(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      payload: { type: 'string' },
      mode: { type: 'string', default: 'normal' },
      session: { type: 'string' },
      profile: { type: 'string' },
      headed: { type: 'string', default: 'on' },
      humanize: { type: 'string', default: 'on' },
      'allow-eval-fallback': { type: 'string', default: 'off' },
      'min-interval-minutes': { type: 'string', default: '30' },
      'max-posts-per-day': { type: 'string', default: '3' },
      'rate-log': { type: 'string', default: './data/publish_rate_log.json' },
      'ack-real-topics': { type: 'boolean', default: false },
      confirm: { type: 'boolean', default: false },
      json: { type: 'boolean', default: true },
      help: { type: 'boolean', default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(usage());
    return;
  }

  const payloadPath = str(values.payload) || './data/publish_payload.json';
  const mode = str(values.mode || 'normal').toLowerCase();
  const session = str(values.session);
  const profile = str(values.profile);
  const headed = parseToggle(values.headed, true);
  const humanize = parseToggle(values.humanize, true);
  const allowEvalFallback = parseToggle(values['allow-eval-fallback'], false);
  const minIntervalMinutes = toPositiveInt(values['min-interval-minutes'], 30);
  const maxPostsPerDay = toPositiveInt(values['max-posts-per-day'], 3);
  const rateLogPath = str(values['rate-log']) || './data/publish_rate_log.json';
  const ackRealTopics = !!values['ack-real-topics'];
  const publishPollAttempts = 25;
  const publishPollIntervalMs = 1200;
  const confirm = !!values.confirm;
  const warnings = [];

  browserRuntime.profile = profile;
  browserRuntime.headed = headed;

  const antiRisk = {
    headed,
    profile: profile || null,
    humanize,
    allow_eval_fallback: allowEvalFallback,
    ack_real_topics: ackRealTopics,
    min_interval_minutes: minIntervalMinutes,
    max_posts_per_day: maxPostsPerDay,
    rate_log: path.resolve(rateLogPath),
    publish_success_poll: {
      max_attempts: publishPollAttempts,
      interval_ms: publishPollIntervalMs,
    },
  };

  if (confirm && !session && !profile) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      stage: 'risk_gate',
      error: 'Publishing with --confirm requires --session or --profile so fingerprint/session can stay stable.',
      anti_risk: antiRisk,
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }

  if (confirm && !profile) {
    warnings.push('No --profile provided. Prefer fixed profile to reduce new-device risk.');
  }

  // 1) Validate payload (gate)
  const verified = await verifyPayload(payloadPath, mode === 'hot' ? 'hot' : 'normal');
  if (!verified.result || verified.result.ok !== true) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      stage: 'payload_validate',
      payload: payloadPath,
      verify: verified.result,
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }

  // 2) Load payload
  const raw = await readFile(payloadPath, 'utf8');
  const payload = JSON.parse(raw);
  const title = str(payload?.post?.title);
  const media = Array.isArray(payload?.post?.media) ? payload.post.media.map((x) => str(x)).filter(Boolean) : [];
  const tags = uniqHashtags(Array.isArray(payload?.post?.tags) ? payload.post.tags : []);
  let body = normalizeBodyText(payload?.post?.body || '');

  // Link ban: absolutely forbid link-like tokens in published fields.
  if (containsLinkLike(title) || containsLinkLike(body) || tags.some((t) => containsLinkLike(t))) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      stage: 'content_gate',
      error: 'Links are forbidden in title/body/tags (risk of ban). Remove http/www/domain-like text.',
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }

  const humanTrace = [];
  if (humanize) {
    const warmup = await runWarmupBrowsing(session);
    humanTrace.push(...warmup);
  }

  // 3) Open publish page
  await ab(session, ['open', 'https://creator.xiaohongshu.com/creator/publish']);
  await ab(session, ['wait', '--load', 'networkidle']);

  // 4) Ensure 图文 mode (best-effort)
  const tryTab = async (name) => {
    await ab(session, ['find', 'role', 'tab', 'click', '--name', name], { allowFail: true });
    await ab(session, ['find', 'text', name, 'click'], { allowFail: true });
  };
  await tryTab('图文');
  await tryTab('图文笔记');

  // 5) Preflight: file input should accept images and allow multiple when needed
  const pre = await ab(session, ['eval', jsReadback()]);
  const preJson = parseFirstJsonObject(pre.stdout) || {};
  const inputs = Array.isArray(preJson.file_inputs) ? preJson.file_inputs : [];
  const anyVisible = inputs.find((x) => x && x.visible);
  if (media.length > 1 && anyVisible && anyVisible.multiple === false) {
    // Likely stuck in video tab. Try switching again.
    await tryTab('图文');
    await ab(session, ['wait', 600]);
  }

  // 6) Upload media
  if (media.length === 0) {
    throw new Error('No media in payload. Refuse to publish without images/videos.');
  }

  // Prefer uploading through an actual <input type="file"> (uploading to a button ref will fail).
  // We first select the best candidate input and tag it with a stable id.
  const sel = await ab(session, ['eval', jsSelectBestFileInput({ expectMultiple: media.length > 1 })], { allowFail: true });
  const selJson = parseFirstJsonObject(sel.stdout) || {};
  if (selJson.ok) {
    await ab(session, ['upload', '#xhs_skill_upload_input', ...media]);
  } else {
    // Fallback: try generic selector (agent-browser-stealth supports CSS selectors here).
    const r = await ab(session, ['upload', 'input[type=file]', ...media], { allowFail: true });
    if (r.code !== 0) {
      throw new Error(
        `Upload failed: no usable input[type=file]. selector_error=${selJson.error || 'unknown'}`
      );
    }
  }

  await ab(session, ['wait', '--load', 'networkidle']);
  await ab(session, ['wait', Math.min(15000, 1000 * Math.max(2, media.length * 2))]);
  if (humanize) humanTrace.push(await humanPause(session, 1200, 3500, 'pause_after_upload'));

  // 7) Fill title (humanized typing first, direct assignment fallback)
  const titleDelay = randInt(65, 120);
  await ab(
    session,
    [
      'eval',
      `(() => {
        const el = document.querySelector('input[placeholder*="标题"]') || document.querySelector('input[maxlength]');
        if (!el) return 'NO_TITLE_INPUT';
        el.focus();
        el.value = '';
        el.dispatchEvent(new Event('input', { bubbles: true }));
        return 'OK';
      })()`,
    ],
    { allowFail: true }
  );

  let titleTyped = false;
  const titleAttempts = [
    ['find', 'role', 'textbox', 'type', '--name', '标题', title, '--delay', String(titleDelay)],
    ['find', 'label', '标题', 'type', title, '--delay', String(titleDelay)],
    ['type', 'input[placeholder*="标题"]', title, '--delay', String(titleDelay)],
  ];
  for (const cmd of titleAttempts) {
    const r = await ab(session, cmd, { allowFail: true });
    if (r.code === 0) {
      titleTyped = true;
      break;
    }
  }
  if (!titleTyped) {
    const fillAttempts = [
      ['find', 'role', 'textbox', 'fill', '--name', '标题', title],
      ['fill', 'input[placeholder*="标题"]', title],
    ];
    for (const cmd of fillAttempts) {
      const r = await ab(session, cmd, { allowFail: true });
      if (r.code === 0) {
        titleTyped = true;
        break;
      }
    }
  }
  if (!titleTyped && allowEvalFallback) {
    await ab(
      session,
      [
        'eval',
        `(() => {
          const el = document.querySelector('input[placeholder*="标题"]') || document.querySelector('input[maxlength]');
          if (!el) return 'NO_TITLE_INPUT';
          el.focus();
          el.value = ${JSON.stringify(title)};
          el.dispatchEvent(new Event('input', { bubbles: true }));
          return 'OK';
        })()`,
      ],
      { allowFail: true }
    );
    titleTyped = true;
  }
  if (!titleTyped) {
    throw new Error(
      'Failed to fill title with human-like typing/fill. Re-run with --allow-eval-fallback on only if necessary.'
    );
  }

  if (humanize) humanTrace.push(await humanPause(session, 900, 2600, 'pause_after_title'));

  // 8) Fill ProseMirror body (humanized typing first) + readback
  await ab(
    session,
    [
      'eval',
      `(() => {
        const root =
          document.querySelector('.ProseMirror[contenteditable="true"]') ||
          document.querySelector('[contenteditable="true"].ProseMirror') ||
          document.querySelector('.ProseMirror');
        if (!root) return 'NO_PM';
        root.focus();
        root.innerHTML = '';
        root.dispatchEvent(new Event('input', { bubbles: true }));
        return 'OK';
      })()`,
    ],
    { allowFail: true }
  );

  const bodyDelay = randInt(55, 95);
  const bodyAttempts = [
    ['type', '.ProseMirror[contenteditable="true"]', body, '--delay', String(bodyDelay)],
    ['type', '.ProseMirror', body, '--delay', String(bodyDelay)],
  ];
  let bodyTyped = false;
  for (const cmd of bodyAttempts) {
    const r = await ab(session, cmd, { allowFail: true });
    if (r.code === 0) {
      bodyTyped = true;
      break;
    }
  }
  if (!bodyTyped && allowEvalFallback) {
    const fill = await ab(session, ['eval', jsFillProseMirror(body)]);
    const fillJson = parseFirstJsonObject(fill.stdout) || {};
    if (!fillJson.ok) {
      throw new Error(`Failed to fill ProseMirror: ${fillJson.error || 'unknown'}`);
    }
    bodyTyped = true;
  }
  if (!bodyTyped) {
    throw new Error(
      'Failed to fill body with human-like typing. Re-run with --allow-eval-fallback on only if necessary.'
    );
  }

  if (humanize) humanTrace.push(await humanPause(session, 1500, 4200, 'pause_after_body'));

  const rb = await ab(session, ['eval', jsReadback()]);
  const rbJson = parseFirstJsonObject(rb.stdout) || {};
  const rbTitle = str(rbJson.title);
  const rbBody = String(rbJson.body || '');

  const rbHasLiteralBackslashN = rbBody.includes('\\n');
  const rbHasLink = containsLinkLike(rbTitle) || containsLinkLike(rbBody) || containsLinkLike(tags.join(' '));

  const contentChecks = {
    title_len: [...rbTitle].length,
    body_len: [...rbBody.trim()].length,
    has_literal_backslash_n: rbHasLiteralBackslashN,
    has_link_like: rbHasLink,
  };

  if (contentChecks.title_len === 0 || contentChecks.body_len < 80) {
    throw new Error('Readback failed: title/body not written correctly (empty or too short). Abort before publish.');
  }
  if (contentChecks.title_len > 20) {
    throw new Error('Readback failed: title > 20 chars. Abort before publish.');
  }
  if (contentChecks.has_literal_backslash_n) {
    throw new Error('Readback failed: body still contains literal "\\\\n". Abort before publish.');
  }
  if (contentChecks.has_link_like) {
    throw new Error('Readback failed: link-like content detected. Abort before publish.');
  }

  // 9) Stop here unless explicitly confirmed
  if (!confirm) {
    const out = {
      task: 'xhs_publish_auto',
      ok: true,
      published: false,
      ready_to_publish: true,
      payload: payloadPath,
      mode,
      content_checks: contentChecks,
      anti_risk: {
        ...antiRisk,
        warnings,
        trace: humanTrace,
      },
      note: 'Select at least 3 real topics in XHS UI, then run again with --confirm --ack-real-topics.',
    };
    console.log(JSON.stringify(out, null, 2));
    return;
  }

  if (!ackRealTopics) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      stage: 'tag_gate',
      error: 'Real topics not acknowledged. Select at least 3 real XHS topics manually, then re-run with --confirm --ack-real-topics.',
      payload: payloadPath,
      mode,
      anti_risk: {
        ...antiRisk,
        warnings,
        trace: humanTrace,
      },
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }

  const profileKey = profile ? `profile:${path.resolve(profile)}` : `session:${session || 'default'}`;
  const existing = await readJsonSafe(rateLogPath, { entries: [] });
  const entries = normalizeRateEntries(existing);
  const rateGate = checkPublishRateGate(entries, {
    profileKey,
    minIntervalMinutes,
    maxPostsPerDay,
  });
  if (!rateGate.ok) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      stage: 'risk_gate',
      error: `Risk gate blocked publish: ${rateGate.reason}`,
      payload: payloadPath,
      mode,
      anti_risk: {
        ...antiRisk,
        profile_key: profileKey,
        rate_gate: rateGate,
        warnings,
        trace: humanTrace,
      },
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }

  if (humanize) humanTrace.push(await humanPause(session, 2500, 7000, 'pause_before_publish_click'));

  // 10) Click publish (strict button name)
  await ab(session, ['find', 'role', 'button', 'click', '--name', '发布'], { allowFail: true });
  await ab(session, ['find', 'role', 'button', 'click', '--name', '发布笔记'], { allowFail: true });
  await sleep(800);

  const publishPoll = await pollPublishSuccessUrl(session, {
    maxAttempts: publishPollAttempts,
    intervalMs: publishPollIntervalMs,
  });
  if (!publishPoll.ok) {
    const out = {
      task: 'xhs_publish_auto',
      ok: false,
      published: false,
      stage: 'publish_verify',
      error: 'Publish submitted, but success URL was not observed within bounded polling window.',
      result_url: publishPoll.last_url || null,
      payload: payloadPath,
      mode,
      content_checks: contentChecks,
      anti_risk: {
        ...antiRisk,
        profile_key: profileKey,
        rate_gate: rateGate,
        warnings,
        trace: humanTrace,
        publish_success_poll_result: publishPoll,
      },
    };
    console.log(JSON.stringify(out, null, 2));
    process.exitCode = 2;
    return;
  }
  const resultUrl = publishPoll.url;
  const publishedAt = nowISO();
  let rateLogUpdated = false;

  try {
    const nextEntries = entries
      .filter((x) => x && Number.isFinite(Number(x.ts)))
      .filter((x) => Date.now() - Number(x.ts) <= 30 * 24 * 60 * 60 * 1000);
    nextEntries.push({
      ts: Date.now(),
      iso: publishedAt,
      profile_key: profileKey,
      mode,
      payload: path.resolve(payloadPath),
      result_url: resultUrl || null,
    });
    await writeJsonAtomic(rateLogPath, { entries: nextEntries.slice(-500) });
    rateLogUpdated = true;
  } catch (e) {
    warnings.push(`Failed to update rate log: ${e?.message || String(e)}`);
  }

  const out = {
    task: 'xhs_publish_auto',
    ok: true,
    published: true,
    verified_after_publish: false,
    result_url: resultUrl || null,
    payload: payloadPath,
    mode,
    content_checks: contentChecks,
    anti_risk: {
      ...antiRisk,
      profile_key: profileKey,
      rate_gate: rateGate,
      rate_log_updated: rateLogUpdated,
      published_at: publishedAt,
      warnings,
      trace: humanTrace,
      publish_success_poll_result: publishPoll,
    },
    warning:
      'Post-publish readback is best-effort and depends on current creator center routes. If needed, open note manager and re-open edit page to verify.',
  };
  console.log(JSON.stringify(out, null, 2));
}

main(process.argv.slice(2)).catch((e) => {
  const out = { task: 'xhs_publish_auto', ok: false, error: e?.message || String(e) };
  try {
    console.log(JSON.stringify(out, null, 2));
  } catch {
    console.log(String(out.error));
  }
  process.exitCode = 1;
});
```

### scripts/verify_login.mjs

```
#!/usr/bin/env node
import { parseArgs } from 'node:util';
import { readFile } from 'node:fs/promises';

import { normalizeCookiesPayload } from '../lib/cookies.mjs';

function usage() {
  return `verify_login

Usage:
  node ./scripts/verify_login.mjs --cookies <cookiesJsonPath> --current-url <url> --probe-final-url <url> [--probe-final-url <url> ...] [--probe-status <code>] [--probe-status <code> ...] [--json]

Checks (all required):
  1) left /login
  2) probe final url(s) do not end at /login and status != 401 (if provided)

Bonus (not required):
  - cookies include a session-like cookie (web_session or name contains "session")
`;
}

function normUrl(v) {
  if (!v) return '';
  return String(v).trim();
}

function isLoginUrl(url) {
  const s = normUrl(url).toLowerCase();
  if (!s) return true;
  return s.includes('/login');
}

function hasSessionLikeCookie(cookies) {
  let hasWebSession = false;
  let hasAnySessionName = false;
  for (const c of cookies) {
    if (!c || typeof c !== 'object') continue;
    const name = String(c.name || '').trim();
    const value = String(c.value || '').trim();
    if (!name || !value) continue;
    if (name === 'web_session') hasWebSession = true;
    if (name.toLowerCase().includes('session')) hasAnySessionName = true;
  }
  return {
    has_web_session: hasWebSession,
    has_session_like: hasWebSession || hasAnySessionName,
  };
}

function asArray(v) {
  if (!v) return [];
  return Array.isArray(v) ? v : [v];
}

async function main(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      cookies: { type: 'string' },
      'current-url': { type: 'string' },
      'probe-final-url': { type: 'string', multiple: true },
      'probe-status': { type: 'string', multiple: true },
      json: { type: 'boolean', default: true },
      help: { type: 'boolean', default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(usage());
    return;
  }

  if (!values.cookies) {
    throw new Error('Missing --cookies <cookiesJsonPath>');
  }

  const raw = await readFile(values.cookies, 'utf8');
  const parsed = JSON.parse(raw);
  const normalized = normalizeCookiesPayload(parsed);

  const currentUrl = normUrl(values['current-url']);
  const probeFinalUrls = asArray(values['probe-final-url']).map(normUrl).filter(Boolean);
  const probeStatuses = asArray(values['probe-status'])
    .map((x) => Number(x))
    .filter((x) => Number.isFinite(x));
  const sessionLike = hasSessionLikeCookie(normalized.cookies);

  const probeOk =
    probeFinalUrls.length > 0 &&
    probeFinalUrls.every((u) => !isLoginUrl(u)) &&
    probeStatuses.every((s) => s !== 401);

  const checks = {
    left_login: {
      ok: !!currentUrl && !isLoginUrl(currentUrl),
      value: currentUrl || null,
    },
    backend_not_rejected: {
      ok: probeOk,
      value: {
        probe_final_urls: probeFinalUrls,
        probe_statuses: probeStatuses.length ? probeStatuses : null,
      },
    },
    has_session_like_cookie: {
      ok: sessionLike.has_session_like,
      value: {
        has_web_session: sessionLike.has_web_session,
      },
    },
  };

  const requiredChecks = ['left_login', 'backend_not_rejected'];
  const missing = requiredChecks.filter((k) => !checks[k]?.ok);

  const warnings = [];
  if (!checks.has_session_like_cookie.ok) {
    warnings.push(
      'No session-like cookie detected. This may still be OK if the platform changed cookie shape, but expect higher flakiness.'
    );
  }

  const result = {
    ok: missing.length === 0,
    checks,
    cookie_count: normalized.cookies.length,
    missing,
    warnings,
  };

  if (values.json) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(`ok: ${result.ok}`);
    console.log(`missing: ${result.missing.join(', ') || '(none)'}`);
  }

  if (!result.ok) {
    process.exitCode = 2;
  }
}

main(process.argv.slice(2)).catch((e) => {
  console.error(e?.message || String(e));
  process.exitCode = 1;
});
```

### scripts/verify_publish_payload.mjs

```
#!/usr/bin/env node
import { parseArgs } from 'node:util';
import { readFile } from 'node:fs/promises';
import { getImageSize } from '../lib/image.mjs';

function usage() {
  return `verify_publish_payload

Usage:
  node ./scripts/verify_publish_payload.mjs --in <payloadJsonPath> [--mode hot] [--json]
  node ./scripts/verify_publish_payload.mjs --in <payloadJsonPath> [--tag-registry ./data/tag_registry.json]

Payload JSON example:
{
  "topic": "今日热点：......",
  "source": {
    "name": "央视新闻",
    "url": "https://...",
    "date": "2026-02-12"
  },
  "post": {
    "title": "标题",
    "body": "正文",
    "tags": ["#热点", "#小红书"],
    "media": ["/abs/path/cover.png"]
  }
}
`;
}

const AI_TEMPLATE_PHRASES = [
  '总的来说',
  '综上所述',
  '不难看出',
  '值得注意的是',
  '随着人工智能的发展',
  '随着ai的发展',
  '未来可期',
  '首先',
  '其次',
  '最后',
];

const TAG_PLACEHOLDER_PATTERNS = [
  /^#?(标签|话题|测试|示例|模板)$/i,
  /^#?(test|tag|demo|sample|xxx)$/i,
];

function todayISO() {
  const d = new Date();
  const y = d.getFullYear();
  const m = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

function isScreenshotLike(path) {
  if (!path) return false;
  const s = String(path).toLowerCase();
  return (
    s.includes('screenshot') ||
    s.includes('screen_shot') ||
    s.includes('xhs_login') ||
    s.includes('login_qr') ||
    s.includes('after_click')
  );
}

function str(v) {
  return String(v || '').trim();
}

function isValidDateYYYYMMDD(v) {
  return /^\d{4}-\d{2}-\d{2}$/.test(v);
}

function isHttpUrl(v) {
  return /^https?:\/\//i.test(v);
}

function pickArray(v) {
  return Array.isArray(v) ? v : [];
}

function hasLiteralBackslashN(body) {
  const s = String(body || '');
  return s.includes('\\n');
}

function hasSlashNToken(body) {
  const s = String(body || '');
  return /(^|\s)\/n(\s|$)/.test(s);
}

function containsLinkLike(text) {
  const s = String(text || '').trim();
  if (!s) return false;
  if (/https?:\/\//i.test(s)) return true;
  if (/www\./i.test(s)) return true;
  // very rough domain detection; intentionally strict to avoid accidental bans
  if (/\b[a-z0-9-]+\.(com|cn|net|org|io|me|co|app|dev)\b/i.test(s)) return true;
  return false;
}

function normalizeTag(tag) {
  const v = str(tag);
  if (!v) return '';
  return v.startsWith('#') ? v : `#${v}`;
}

function uniqueList(items) {
  const out = [];
  const seen = new Set();
  for (const it of items) {
    const v = str(it);
    if (!v) continue;
    const k = v.toLowerCase();
    if (seen.has(k)) continue;
    seen.add(k);
    out.push(v);
  }
  return out;
}

function parseDateSafe(iso) {
  const s = str(iso);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return null;
  const d = new Date(`${s}T00:00:00`);
  if (Number.isNaN(d.getTime())) return null;
  return d;
}

function daysSince(isoDate) {
  const d = parseDateSafe(isoDate);
  if (!d) return null;
  const now = new Date();
  const nowAtDay = new Date(`${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}T00:00:00`);
  const diff = nowAtDay.getTime() - d.getTime();
  return Math.floor(diff / (24 * 60 * 60 * 1000));
}

async function loadTagRegistry(filePath) {
  try {
    const raw = await readFile(filePath, 'utf8');
    const data = JSON.parse(raw);
    const tagsRaw = Array.isArray(data)
      ? data
      : Array.isArray(data?.tags)
        ? data.tags
        : [];
    const normalized = uniqueList(tagsRaw.map(normalizeTag).filter(Boolean));
    return {
      exists: true,
      path: filePath,
      updated_at: str(data?.updated_at) || null,
      tags: normalized,
    };
  } catch {
    return {
      exists: false,
      path: filePath,
      updated_at: null,
      tags: [],
    };
  }
}

function hasAiTemplateStyle(body) {
  const s = String(body || '').toLowerCase();
  return AI_TEMPLATE_PHRASES.filter((p) => s.includes(p.toLowerCase()));
}

function hasPersonalVoice(body) {
  return /(我|我们|我觉得|我观察|我测了|我试了|我踩坑|我自己|这周我)/.test(String(body || ''));
}

function hasConcreteSignals({ body, sourceName, sourceDate }) {
  const s = String(body || '');
  const digitCount = (s.match(/\d/g) || []).length;
  const hasDateLike = /\d{4}[年\-/.]\d{1,2}[月\-/.]\d{1,2}日?/.test(s) || /\d{1,2}月\d{1,2}日/.test(s);
  const hasAmountLike = /\d+\s*(亿|万|%|美元|人民币|条|家|款|次)/.test(s);
  const hasSourceMention = !!sourceName && s.includes(sourceName);
  const hasWeekMention = /(这周|本周|今天|昨日|刚刚)/.test(s) || (!!sourceDate && s.includes(sourceDate));
  return {
    ok: digitCount >= 2 || hasDateLike || hasAmountLike || hasSourceMention || hasWeekMention,
    value: {
      digit_count: digitCount,
      has_date_like: hasDateLike,
      has_amount_like: hasAmountLike,
      has_source_mention: hasSourceMention,
      has_week_mention: hasWeekMention,
    },
  };
}

function hasPlaceholderTag(tags) {
  const hit = [];
  for (const t of tags) {
    const x = str(t);
    if (!x) continue;
    if (TAG_PLACEHOLDER_PATTERNS.some((re) => re.test(x))) hit.push(x);
  }
  return hit;
}

function isImagePath(p) {
  const s = String(p || '').toLowerCase();
  return s.endsWith('.png') || s.endsWith('.jpg') || s.endsWith('.jpeg');
}

async function checkMediaDims(media) {
  const images = media.filter(isImagePath);
  const results = [];
  for (const p of images) {
    try {
      const { width, height, format } = await getImageSize(p);
      const ratio = width / height;
      results.push({ path: p, ok: true, width, height, ratio, format });
    } catch (e) {
      results.push({ path: p, ok: false, error: e?.message || String(e) });
    }
  }

  // Strict-ish: expect portrait 3:4 assets for XHS cards (prefer 1242x1660).
  const ratioTarget = 3 / 4;
  const ratioTol = 0.02;
  const bad = results.filter((r) => r.ok && Math.abs(r.ratio - ratioTarget) > ratioTol);
  const parseFailed = results.filter((r) => !r.ok);

  const hasAny = images.length > 0;
  const ok = !hasAny || (bad.length === 0 && parseFailed.length === 0);

  const perfect = results.filter((r) => r.ok && r.width === 1242 && r.height === 1660);
  return {
    ok,
    value: {
      checked_images: images.length,
      passed: results.filter((r) => r.ok).length,
      parse_failed: parseFailed.length,
      ratio_bad: bad.length,
      perfect_1242x1660: perfect.length,
      details: results.slice(0, 12), // keep output bounded
    },
  };
}

async function buildChecks(payload, mode, { tagRegistry, allowUnverifiedTags }) {
  const topic = str(payload?.topic);
  const sourceName = str(payload?.source?.name);
  const sourceUrl = str(payload?.source?.url);
  const sourceDate = str(payload?.source?.date);

  const title = str(payload?.post?.title);
  const body = str(payload?.post?.body);
  const tagsRaw = pickArray(payload?.post?.tags).map((x) => normalizeTag(x)).filter(Boolean);
  const tags = tagsRaw.filter((x) => x.startsWith('#'));
  const media = pickArray(payload?.post?.media).map((x) => str(x)).filter(Boolean);

  const titleLen = [...title].length;
  const bodyLen = [...body].length;
  const screenshotOnly = media.length > 0 && media.every((x) => isScreenshotLike(x));
  const hotMode = mode === 'hot';
  const hasBackslashN = hasLiteralBackslashN(body);
  const hasSlashN = hasSlashNToken(body);
  const mediaDims = await checkMediaDims(media);
  const linkInTitle = containsLinkLike(title);
  const linkInBody = containsLinkLike(body);
  const linkInTags = tagsRaw.some((t) => containsLinkLike(t));
  const linkInMediaPath = media.some((p) => containsLinkLike(p) || String(p).includes('://'));
  const duplicateTagCount = tagsRaw.length - uniqueList(tagsRaw).length;
  const placeholderTags = hasPlaceholderTag(tagsRaw);
  const aiTemplateHits = hasAiTemplateStyle(body);
  const personalVoice = hasPersonalVoice(body);
  const concreteSignals = hasConcreteSignals({ body, sourceName, sourceDate });
  const registryTagSet = new Set((tagRegistry?.tags || []).map((x) => str(x).toLowerCase()));
  const unverifiedTags = tags.filter((t) => !registryTagSet.has(str(t).toLowerCase()));
  const registryAgeDays = daysSince(tagRegistry?.updated_at);
  const registryFresh = registryAgeDays !== null && registryAgeDays >= 0 && registryAgeDays <= 7;

  const checks = {
    has_topic: {
      ok: topic.length >= 4,
      value: topic || null,
    },
    has_source: {
      ok: !!sourceName && isHttpUrl(sourceUrl) && isValidDateYYYYMMDD(sourceDate),
      value: { name: sourceName || null, url: sourceUrl || null, date: sourceDate || null },
    },
    title_ok: {
      ok: titleLen >= 8 && titleLen <= 20,
      value: { title: title || null, length: titleLen },
    },
    body_ok: {
      ok: bodyLen >= 80,
      value: { length: bodyLen },
    },
    body_newline_normalized: {
      // Allow literal "\\n" in payload (we can normalize before writing), but forbid "/n" token.
      ok: !hasSlashN,
      value: {
        has_literal_backslash_n: hasBackslashN,
        has_slash_n_token: hasSlashN,
      },
    },
    tags_ok: {
      ok: tags.length >= 3 && tags.length <= 8 && duplicateTagCount === 0,
      value: { count: tags.length, duplicate_count: duplicateTagCount, tags },
    },
    tags_not_placeholder: {
      ok: placeholderTags.length === 0,
      value: {
        hit: placeholderTags,
      },
    },
    tags_from_registry: {
      ok: allowUnverifiedTags || (tagRegistry.exists && registryFresh && unverifiedTags.length === 0),
      value: {
        allow_unverified_tags: allowUnverifiedTags,
        registry_exists: !!tagRegistry.exists,
        registry_path: tagRegistry.path,
        registry_updated_at: tagRegistry.updated_at,
        registry_age_days: registryAgeDays,
        registry_fresh_within_days_7: registryFresh,
        registry_tag_count: tagRegistry.tags.length,
        unverified_tags: unverifiedTags,
      },
    },
    no_links_in_content: {
      ok: !(linkInTitle || linkInBody || linkInTags),
      value: {
        title: linkInTitle,
        body: linkInBody,
        tags: linkInTags,
      },
    },
    no_links_in_media_path: {
      ok: !linkInMediaPath,
      value: linkInMediaPath ? media : null,
    },
    media_ok: {
      ok: media.length >= 1 && !screenshotOnly,
      value: { count: media.length, screenshot_only: screenshotOnly, media },
    },
    media_dim_ok: mediaDims,
    anti_ai_personal_voice: {
      ok: personalVoice,
      value: { has_personal_voice: personalVoice },
    },
    anti_ai_concrete_signals: concreteSignals,
    anti_ai_template_phrase: {
      ok: aiTemplateHits.length === 0,
      value: {
        hit: aiTemplateHits,
      },
    },
    hot_source_is_today: {
      ok: !hotMode || sourceDate === todayISO(),
      value: { required_date: hotMode ? todayISO() : null, source_date: sourceDate || null },
    },
  };

  return checks;
}

async function main(argv) {
  const { values } = parseArgs({
    args: argv,
    options: {
      in: { type: 'string' },
      mode: { type: 'string', default: 'normal' },
      'tag-registry': { type: 'string', default: './data/tag_registry.json' },
      'allow-unverified-tags': { type: 'boolean', default: false },
      json: { type: 'boolean', default: true },
      help: { type: 'boolean', default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(usage());
    return;
  }

  if (!values.in) {
    throw new Error('Missing --in <payloadJsonPath>');
  }

  const raw = await readFile(values.in, 'utf8');
  const payload = JSON.parse(raw);
  const mode = str(values.mode || 'normal').toLowerCase();
  const tagRegistryPath = str(values['tag-registry']) || './data/tag_registry.json';
  const tagRegistry = await loadTagRegistry(tagRegistryPath);
  const allowUnverifiedTags = !!values['allow-unverified-tags'];
  const checks = await buildChecks(payload, mode, { tagRegistry, allowUnverifiedTags });

  const missing = Object.entries(checks)
    .filter(([, item]) => !item.ok)
    .map(([key]) => key);

  const result = {
    task: 'xhs_publish_payload_validate',
    ok: missing.length === 0,
    mode,
    policy: {
      tag_registry_path: tagRegistry.path,
      allow_unverified_tags: allowUnverifiedTags,
      anti_ai_style_required: true,
    },
    checks,
    missing,
  };

  if (values.json) {
    console.log(JSON.stringify(result, null, 2));
  } else {
    console.log(`ok: ${result.ok}`);
    console.log(`missing: ${missing.join(', ') || '(none)'}`);
  }

  if (!result.ok) {
    process.exitCode = 2;
  }
}

main(process.argv.slice(2)).catch((e) => {
  console.error(e?.message || String(e));
  process.exitCode = 1;
});
```

