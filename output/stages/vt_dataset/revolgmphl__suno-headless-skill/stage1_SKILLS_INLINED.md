---
name: suno-headless
description: Suno AI 音乐创作助手（无头 Linux 服务器专用版）— 自动登录、创建歌曲、下载音频。通过 Xvfb 虚拟显示在无 GUI 的 Linux 云服务器上运行。当用户要求生成音乐、写歌、创作歌曲、用 Suno 生成 AI 音乐时使用。
metadata: {"openclaw": {"emoji": "🎵", "requires": {"bins": ["google-chrome", "Xvfb"]}}}
---

# 🎵 Suno AI 音乐创作助手（Headless Linux 专用版）

专为 **无图形界面的 Linux 云服务器** 设计，通过 **Xvfb 虚拟显示** 在没有显示器的环境下运行 Chrome GUI 模式，绕过 Google 反自动化检测。

两大核心能力：**账号登录**（通过 Google OAuth）和 **歌曲创作**（自定义歌词+风格+下载）。

---

## 零、前置检查

每次操作前必须先执行环境检查：

```bash
bash {baseDir}/suno-headless/check_env.sh
```

返回码：`0` = 正常已登录 → 可直接创建歌曲；`1` = 缺少依赖 → 安装依赖；`2` = 未登录 → 登录流程。

---

## 一、安装依赖（仅首次）

### 1.1 系统依赖

```bash
# Xvfb 虚拟显示（核心依赖，无 GUI 环境必装）
sudo apt update && sudo apt install -y xvfb

# Google Chrome 浏览器
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" | sudo tee /etc/apt/sources.list.d/google-chrome.list
sudo apt update && sudo apt install -y google-chrome-stable

# 中文字体支持（歌词含中文时需要）
sudo apt install -y fonts-noto-cjk
```

### 1.2 Python 依赖

```bash
cd {baseDir}/suno-headless
pip3 install -r requirements.txt
playwright install
```

---

## 二、登录流程

**⚠️ 重要：不要在 skill 代码中硬编码账号密码！必须先询问用户的凭据。**

提供两种登录方式：
- **方式 A: Cookie 导入（🌟 推荐！完美绕过 Google 安全验证）**
- **方式 B: 邮箱密码直接登录（可能触发 Google 安全验证）**

### 2.1 方式 A: Cookie 导入（推荐）

这是云服务器上最稳定的登录方式，完全绕过 Google 的安全验证。

**操作步骤：**

当需要登录时，向用户说明：

> 🍪 推荐使用 Cookie 导入方式登录（绕过 Google 安全验证）：
>
> **步骤 1**: 在你的本地电脑（有浏览器的）上运行：
> ```bash
> pip install playwright && playwright install
> python3 export_cookies.py
> ```
> 这会打开浏览器，你手动登录 Suno，登录成功后自动导出 Cookie 文件。
>
> **步骤 2**: 把导出的 Cookie 文件上传到服务器固定路径：
> ```bash
> scp <本地导出的Cookie文件> user@your-server:/root/suno_cookie/suno_cookies.json
> ```
>
> **步骤 3**: 上传完成后告诉我，我来导入。

用户上传文件后，执行导入（默认读取 `/root/suno_cookie/suno_cookies.json`）：

```bash
cd {baseDir}/suno-headless
python3 suno_login.py --import-cookies
```

### 2.2 方式 B: 邮箱密码登录

**⚠️ 注意：云服务器上可能触发 Google 安全验证，推荐优先使用方式 A。**

当需要登录时，**必须先向用户询问**：

> 需要登录 Suno.com（通过 Google 账号）。请提供：
> 1. **Gmail 邮箱地址**
> 2. **Gmail 密码**
>
> ⚠️ 你的凭据仅用于本次登录，不会被存储或传输到任何第三方。

用户提供邮箱和密码后：

```bash
cd {baseDir}/suno-headless
python3 suno_login.py --email "<用户邮箱>" --password "<用户密码>"
```

**Headless Linux 模式说明**：
- 脚本会自动检测无 GUI 环境（无 `$DISPLAY` 变量）
- 自动启动 Xvfb 虚拟显示，在内存中模拟一个假显示器
- Chrome 以 GUI 模式运行（`headless=False`），但屏幕上不显示任何东西
- 这样可以绕过 Google 对 headless 浏览器的检测拦截

### 2.3 检查登录状态

```bash
cd {baseDir}/suno-headless
python3 suno_login.py --check-only
```

退出码 `0` = 已登录，`2` = 未登录。

### 2.4 强制重新登录

```bash
# 方式 A: 重新导入 Cookie
cd {baseDir}/suno-headless
python3 suno_login.py --import-cookies "<新的Cookie文件>"

# 方式 B: 邮箱密码重新登录
cd {baseDir}/suno-headless
python3 suno_login.py --email "<邮箱>" --password "<密码>" --force-login
```

---

## 三、创建歌曲

### 3.1 前置条件

1. 已完成登录（`suno_login.py --check-only` 返回 0）
2. 需要 **Gemini API Key**（用于自动解决 hCaptcha 验证码）

### 3.2 获取 Gemini API Key

如果用户没有 Gemini API Key，引导用户获取：

> 创建歌曲时 Suno 会弹出验证码，需要 Gemini API Key 来自动解决。
> 1. 访问 https://aistudio.google.com/app/apikey
> 2. 点击 "Create API key"
> 3. 复制生成的 Key

获取后保存到环境文件：

```bash
mkdir -p ~/.suno
echo "GEMINI_API_KEY=<用户的key>" > ~/.suno/.env
```

或通过环境变量：

```bash
export GEMINI_API_KEY="<用户的key>"
```

### 3.3 hCaptcha 兼容补丁

首次使用前需运行一次（Suno 使用自定义 hCaptcha 域名，需打补丁）：

```bash
cd {baseDir}/suno-headless
python3 patch_hcaptcha.py
```

### 3.4 创建歌曲命令

```bash
cd {baseDir}/suno-headless
python3 suno_create_song.py \
  --lyrics "<歌词内容>" \
  --style "<音乐风格标签>" \
  --title "<歌曲标题>" \
  --output-dir "<下载目录>"
```

也可以从文件读取歌词：

```bash
cd {baseDir}/suno-headless
python3 suno_create_song.py \
  --lyrics-file "<歌词文件路径>" \
  --style "<音乐风格标签>" \
  --title "<歌曲标题>"
```

**Headless 模式说明**：
- `suno_create_song.py` 会自动检测无 GUI 环境
- 自动启动 Xvfb 虚拟显示，Chrome 以 GUI 模式在虚拟显示中运行
- 脚本结束后自动关闭虚拟显示，无需手动操作

### 3.5 参数说明

| 参数 | 说明 | 必填 | 默认值 |
|------|------|:---:|--------|
| `--lyrics` | 歌词内容（与 `--lyrics-file` 二选一） | ✅ | - |
| `--lyrics-file` | 歌词文件路径（与 `--lyrics` 二选一） | ✅ | - |
| `--style` | 音乐风格标签（英文，逗号分隔） | ❌ | `rock, electric guitar, energetic, male vocals` |
| `--title` | 歌曲标题 | ❌ | `My Song` |
| `--output-dir` | MP3 下载目录 | ❌ | `{baseDir}/output_mp3` |
| `--gemini-key` | Gemini API Key（也可通过环境变量或 ~/.suno/.env） | ❌ | 自动读取 |

### 3.6 音乐风格标签参考

常用风格标签（英文，可自由组合）：

- **流派**: rock, pop, jazz, blues, electronic, hip-hop, R&B, classical, folk, metal, country, reggae, latin, indie
- **乐器**: electric guitar, acoustic guitar, piano, synthesizer, drums, bass, violin, saxophone, trumpet
- **情绪**: energetic, emotional, melancholic, upbeat, dark, dreamy, aggressive, peaceful, romantic
- **人声**: male vocals, female vocals, choir, rap, whisper, powerful vocals, falsetto
- **语言**: chinese, japanese, korean, english, spanish
- **其他**: fast tempo, slow tempo, instrumental, lo-fi, cinematic, epic

**示例**：
- 摇滚: `rock, electric guitar, energetic, male vocals, chinese`
- 抒情: `pop, piano, emotional, female vocals, slow tempo, chinese`
- 电子: `electronic, synthesizer, upbeat, fast tempo, dance`
- 说唱: `hip-hop, rap, bass, drums, energetic, chinese`

---

## 四、完整使用示例

### 示例：在 Linux 云服务器上创建中文摇滚歌曲

```bash
# 1. 检查环境（会自动检测 Xvfb、Chrome 等）
bash {baseDir}/suno-headless/check_env.sh

# 2. 如果未登录，使用 Cookie 导入方式登录（推荐）
#    步骤 1: 在本地电脑运行 export_cookies.py 导出 Cookie
#    步骤 2: scp <Cookie文件> user@server:/root/suno_cookie/suno_cookies.json
#    步骤 3: 服务器上导入（默认读取 /root/suno_cookie/suno_cookies.json）
cd {baseDir}/suno-headless
python3 suno_login.py --import-cookies

# 或者使用邮箱密码方式（可能触发 Google 安全验证）
# python3 suno_login.py --email "user@gmail.com" --password "password123"

# 3. 确保 hCaptcha 补丁已应用
python3 patch_hcaptcha.py

# 4. 创建歌曲（自动使用 Xvfb 虚拟显示）
python3 suno_create_song.py \
  --lyrics "窗外的麻雀 在电线杆上多嘴
你说这一句 很有夏天的感觉
手中的铅笔 在纸上来来回回
我用几行字形容你是我的谁" \
  --style "rock, electric guitar, energetic, male vocals, chinese" \
  --title "七里香摇滚版"
```

---

## 五、与原版 suno skill 的区别

| 特性 | suno（原版） | suno-headless（本版） |
|------|-------------|---------------------|
| 目标环境 | macOS / 有 GUI 的 Linux | **无 GUI 的 Linux 云服务器** |
| 显示方式 | 弹出真实 Chrome 窗口 | **Xvfb 虚拟显示（内存模拟）** |
| 额外依赖 | 无 | `xvfb` + `PyVirtualDisplay` |
| 登录 Xvfb | ✅ 已支持 | ✅ 已支持 |
| 创建歌曲 Xvfb | ❌ 不支持 | ✅ **已支持** |
| 环境检查 | 基础检查 | **增加 Xvfb/Chrome/字体检查** |

---

## 六、技术原理

### Xvfb 虚拟显示方案

```
┌─────────────────────────────────────────┐
│          Linux 云服务器（无显示器）         │
│                                         │
│  ┌─────────────┐    ┌────────────────┐  │
│  │   Xvfb      │    │  Chrome        │  │
│  │ (虚拟显示器) │◄───│ (GUI 模式)     │  │
│  │ :99 1280x800│    │ headless=False │  │
│  └─────────────┘    └────────────────┘  │
│        ▲                    │           │
│        │              自动操作 Suno.com   │
│   PyVirtualDisplay          │           │
│   自动管理生命周期           ▼           │
│                     ┌────────────────┐  │
│                     │ 歌曲生成+下载   │  │
│                     └────────────────┘  │
└─────────────────────────────────────────┘
```

- **为什么不用 headless=True？** Google OAuth 会检测到 headless 浏览器并拒绝登录
- **Xvfb 方案**：在内存中创建虚拟 X11 显示，Chrome 以为自己有真实 GUI，Google 无法检测到自动化
- **自动检测**：脚本检查 `$DISPLAY` 环境变量，无 GUI 时自动启用 Xvfb
- **资源占用**：Xvfb 仅占用极少内存，脚本结束后自动释放

### 登录方案
- 使用 Playwright + 真实 Chrome 浏览器 (`channel='chrome'`)
- `persistent context` 保持浏览器状态（cookies、localStorage）
- `headless=False` + Xvfb 虚拟显示绕过 Google 反自动化
- 首次登录后 persistent context 自动保持会话

### 歌曲创建方案
- 浏览器自动化操作 suno.com/create 页面
- hcaptcha-challenger + Gemini API 自动解决 hCaptcha 验证码
- 通过拦截浏览器网络响应捕获新生成的 clip ID
- 通过 Suno 内部 API (`studio-api.prod.suno.com`) 轮询歌曲生成状态
- 生成完成后自动下载 MP3 文件

### 文件结构

```
suno-headless/
├── suno_login.py          # 登录工具（Google OAuth / Cookie 导入 + Xvfb）
├── suno_create_song.py    # 歌曲创建+下载工具（Xvfb 支持）
├── export_cookies.py      # Cookie 导出工具（在本地电脑上运行）
├── patch_hcaptcha.py      # hCaptcha 域名兼容补丁
├── check_env.sh           # 环境检查脚本（含 Xvfb/Chrome 检查）
├── requirements.txt       # Python 依赖（含 PyVirtualDisplay）
└── SKILL.md               # 本文档
```

---

## 七、注意事项

1. **不要硬编码账号密码** — 每次都需要询问用户（推荐优先使用 Cookie 导入方式）
2. **必须安装 Xvfb** — `sudo apt install -y xvfb`，否则无法在无 GUI 环境运行
3. **必须安装真实 Chrome** — Playwright 自带的 Chromium 可能被 Google 检测
4. Suno 免费账号每天有积分限制，每首歌消耗约 100 积分
5. 歌曲生成通常需要 1-3 分钟
6. 每次创建会生成 2 首不同版本的歌曲
7. 如果遇到 Google 登录被拒（rejected），等待 10-30 分钟后重试
8. Gemini API 免费额度：每分钟 15 次请求，每天 1500 次
9. hCaptcha 可能需要多次尝试，成功率取决于 Gemini 模型的图片识别能力

## 八、故障排查

```bash
# 检查环境（含 Xvfb 状态）
bash {baseDir}/suno-headless/check_env.sh

# 手动测试 Xvfb 是否正常
Xvfb :99 -screen 0 1280x800x24 &
DISPLAY=:99 google-chrome --no-sandbox --version
kill %1

# 查看登录截图
ls -la /tmp/suno_debug_*.png

# 检查 persistent context
ls -la ~/.suno/chrome_gui_profile/

# 查看 cookies
python3 -c "import json; d=json.load(open('$HOME/.suno/cookies.json')); print(f'{len(d)} cookies')"

# 查看 Gemini API Key
cat ~/.suno/.env

# 查看下载的歌曲
ls -la {baseDir}/output_mp3/
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "revolgmphl",
  "slug": "suno-headless-skill",
  "displayName": "revol-suno-headless-skill",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771479028390,
    "commit": "https://github.com/openclaw/skills/commit/365ba65a63814ca389ed2ea9d1722bf69d5a4368"
  },
  "history": []
}
```

### check_env.sh

```shell
#!/bin/bash
# Suno Headless 环境检查脚本
# 专为无图形界面的 Linux 服务器设计
# 用法: bash suno-headless/check_env.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COOKIE_FILE="${SUNO_COOKIE_FILE:-$HOME/.suno/cookies.json}"
PYTHON="${SUNO_PYTHON:-python3}"
HAS_ERROR=0

echo "=== 🎵 Suno Headless 环境检查 ==="
echo "   专为无图形界面的 Linux 服务器设计"
echo ""

# ====== 1. 检查操作系统 ======
echo "=== 1. 检查操作系统 ==="
OS_TYPE="$(uname -s)"
if [ "$OS_TYPE" = "Linux" ]; then
    echo "✅ Linux 系统"
    if [ -z "$DISPLAY" ]; then
        echo "   ℹ️ 无图形界面环境（DISPLAY 未设置）— 将依赖 Xvfb"
    else
        echo "   ℹ️ DISPLAY=$DISPLAY（有图形环境，Xvfb 可选）"
    fi
elif [ "$OS_TYPE" = "Darwin" ]; then
    echo "⚠️ macOS 系统 — 本 skill 专为 Linux 无 GUI 服务器设计"
    echo "   macOS 用户建议使用原版 suno skill（带 GUI 支持）"
else
    echo "⚠️ 未知系统: $OS_TYPE"
fi

# ====== 2. 检查 Python3 ======
echo ""
echo "=== 2. 检查 Python3 ==="
if command -v "$PYTHON" &>/dev/null; then
    PY_VER=$("$PYTHON" --version 2>&1)
    echo "✅ $PY_VER"
else
    echo "❌ 未找到 Python3，请先安装 Python 3.8+"
    exit 1
fi

# ====== 3. 检查 Playwright ======
echo ""
echo "=== 3. 检查 Playwright ==="
if "$PYTHON" -c "import playwright" 2>/dev/null; then
    echo "✅ Playwright 已安装"
else
    echo "❌ Playwright 未安装"
    echo "   请执行: pip3 install playwright && playwright install"
    HAS_ERROR=1
fi

# ====== 4. 检查 Google Chrome ======
echo ""
echo "=== 4. 检查 Google Chrome ==="
CHROME_BIN=""
for bin in google-chrome google-chrome-stable chromium chromium-browser; do
    if command -v "$bin" &>/dev/null; then
        CHROME_BIN="$bin"
        break
    fi
done

if [ -n "$CHROME_BIN" ]; then
    CHROME_VER=$("$CHROME_BIN" --version 2>&1 | head -1)
    echo "✅ $CHROME_VER ($CHROME_BIN)"
else
    echo "❌ 未找到 Google Chrome / Chromium"
    echo "   安装方法:"
    echo "   Ubuntu/Debian: sudo apt install -y google-chrome-stable"
    echo "   或: wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo dpkg -i google-chrome-stable_current_amd64.deb"
    HAS_ERROR=1
fi

# ====== 5. 检查 Xvfb（无 GUI 环境必需） ======
echo ""
echo "=== 5. 检查 Xvfb 虚拟显示 ==="
if [ -z "$DISPLAY" ]; then
    if command -v Xvfb &>/dev/null; then
        echo "✅ Xvfb 已安装"
    else
        echo "❌ Xvfb 未安装（无 GUI 环境必需）"
        echo "   请执行: sudo apt install -y xvfb"
        HAS_ERROR=1
    fi
else
    echo "ℹ️ 有图形环境，Xvfb 可选（跳过检查）"
fi

# ====== 6. 检查 PyVirtualDisplay ======
echo ""
echo "=== 6. 检查 PyVirtualDisplay ==="
if [ -z "$DISPLAY" ]; then
    if "$PYTHON" -c "from pyvirtualdisplay import Display" 2>/dev/null; then
        echo "✅ PyVirtualDisplay 已安装"
    else
        echo "❌ PyVirtualDisplay 未安装（无 GUI 环境必需）"
        echo "   请执行: pip3 install PyVirtualDisplay"
        HAS_ERROR=1
    fi
else
    echo "ℹ️ 有图形环境，PyVirtualDisplay 可选（跳过检查）"
fi

# ====== 7. 检查 hcaptcha-challenger ======
echo ""
echo "=== 7. 检查 hcaptcha-challenger ==="
if "$PYTHON" -c "import hcaptcha_challenger" 2>/dev/null; then
    echo "✅ hcaptcha-challenger 已安装"
else
    echo "❌ hcaptcha-challenger 未安装"
    echo "   请执行: pip3 install hcaptcha-challenger"
    HAS_ERROR=1
fi

# ====== 8. 检查 requests ======
echo ""
echo "=== 8. 检查 requests ==="
if "$PYTHON" -c "import requests" 2>/dev/null; then
    echo "✅ requests 已安装"
else
    echo "❌ requests 未安装"
    echo "   请执行: pip3 install requests"
    HAS_ERROR=1
fi

# ====== 9. 检查 Gemini API Key ======
echo ""
echo "=== 9. 检查 Gemini API Key ==="
GEMINI_KEY=""
if [ -n "$GEMINI_API_KEY" ]; then
    GEMINI_KEY="$GEMINI_API_KEY"
    echo "✅ 已通过环境变量设置 (GEMINI_API_KEY)"
elif [ -f "$HOME/.suno/.env" ]; then
    GEMINI_KEY=$(grep "^GEMINI_API_KEY=" "$HOME/.suno/.env" 2>/dev/null | cut -d= -f2)
    if [ -n "$GEMINI_KEY" ]; then
        echo "✅ 已通过 ~/.suno/.env 设置"
    else
        echo "⚠️ ~/.suno/.env 存在但未找到 GEMINI_API_KEY"
        echo "   创建歌曲时需要 Gemini API Key 来自动解决 hCaptcha 验证码"
        echo "   获取: https://aistudio.google.com/app/apikey"
    fi
else
    echo "⚠️ 未设置 Gemini API Key"
    echo "   创建歌曲时需要 Gemini API Key 来自动解决 hCaptcha 验证码"
    echo "   设置方法: echo 'GEMINI_API_KEY=<your_key>' > ~/.suno/.env"
    echo "   获取地址: https://aistudio.google.com/app/apikey"
fi

# ====== 10. 检查 Cookie / 登录状态 ======
echo ""
echo "=== 10. 检查登录状态 ==="
if [ $HAS_ERROR -ne 0 ]; then
    echo "⚠️ 存在依赖缺失，跳过登录状态检查"
else
    if [ -f "$COOKIE_FILE" ]; then
        COOKIE_COUNT=$("$PYTHON" -c "import json; print(len(json.load(open('$COOKIE_FILE'))))" 2>/dev/null || echo "0")
        COOKIE_AGE=$("$PYTHON" -c "
import os, time
age = time.time() - os.path.getmtime('$COOKIE_FILE')
days = age / 86400
if days < 1:
    print(f'{age/3600:.1f} 小时前')
else:
    print(f'{days:.1f} 天前')
" 2>/dev/null || echo "未知")
        echo "✅ Cookie 文件存在: $COOKIE_FILE"
        echo "   数量: ${COOKIE_COUNT} 条"
        echo "   保存: ${COOKIE_AGE}"
    else
        echo "⚠️ Cookie 文件不存在: $COOKIE_FILE"
        echo "   需要先登录（运行 suno_login.py）"
    fi

    # 实际检查登录状态
    "$PYTHON" "$SCRIPT_DIR/suno_login.py" --check-only 2>/dev/null
    CHECK_EXIT=$?

    if [ $CHECK_EXIT -eq 0 ]; then
        echo "✅ 已登录 Suno.com"
    elif [ $CHECK_EXIT -eq 2 ]; then
        echo "⚠️ 未登录 Suno.com（需要先运行登录流程）"
        echo "   python3 $SCRIPT_DIR/suno_login.py --email <邮箱> --password <密码>"
    else
        echo "⚠️ 登录状态检查失败"
    fi
fi

# ====== 11. 虚拟显示功能测试 ======
echo ""
echo "=== 11. Xvfb 功能测试 ==="
if [ -z "$DISPLAY" ] && command -v Xvfb &>/dev/null; then
    "$PYTHON" -c "
from pyvirtualdisplay import Display
d = Display(visible=0, size=(1280, 800))
d.start()
import os
print(f'   ✅ Xvfb 虚拟显示测试通过 (DISPLAY={os.environ.get(\"DISPLAY\", \"\")})')
d.stop()
" 2>/dev/null
    if [ $? -ne 0 ]; then
        echo "   ❌ Xvfb 虚拟显示测试失败"
        HAS_ERROR=1
    fi
else
    echo "   ℹ️ 跳过（有图形环境或 Xvfb 未安装）"
fi

# ====== 总结 ======
echo ""
echo "========================================="
if [ $HAS_ERROR -ne 0 ]; then
    echo "❌ 存在依赖缺失，请按提示安装后重试"
    echo ""
    echo "快速安装全部依赖:"
    echo "  sudo apt update && sudo apt install -y xvfb google-chrome-stable fonts-noto-cjk"
    echo "  pip3 install -r $SCRIPT_DIR/requirements.txt"
    echo "  playwright install"
    exit 1
else
    echo "✅ 所有检查通过，可以正常使用！"
    exit 0
fi
```

### export_cookies.py

```python
#!/usr/bin/env python3
"""
Suno Cookie 导出工具（在本地有 GUI 的电脑上运行）

用途:
    在你自己的电脑（macOS/Windows/Linux 桌面）上运行此脚本，
    它会打开一个 Chrome 浏览器窗口，你手动登录 Suno.com，
    登录成功后脚本自动导出 Cookie 为 JSON 文件。
    然后你把这个文件上传到云服务器，用 --import-cookies 导入即可。

用法:
    python3 export_cookies.py
    python3 export_cookies.py --output /path/to/suno_cookies.json
    python3 export_cookies.py --timeout 300

流程:
    1. 启动 Chrome 浏览器（GUI 模式）
    2. 自动打开 suno.com/sign-in 页面
    3. 你手动登录（Google 登录 / 邮箱登录 / 任何方式）
    4. 脚本检测到登录成功后自动导出 Cookie
    5. 将 Cookie 保存为 JSON 文件
    6. 你把文件上传到服务器: scp <导出的Cookie文件> user@server:/root/suno_cookie/suno_cookies.json

前置条件:
    - pip install playwright && playwright install
    - 系统有 Google Chrome 浏览器（或 Chromium）
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("❌ 缺少 playwright 库，请先安装：", flush=True)
    print("   pip install playwright && playwright install", flush=True)
    sys.exit(1)


DEFAULT_OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tmp", "suno_cookies.json")
DEFAULT_TIMEOUT = 180  # 3 分钟


def export_cookies(output_file: str, timeout: int):
    """
    打开浏览器让用户手动登录 Suno，登录成功后导出 Cookie
    """
    print("=" * 60, flush=True)
    print("🍪 Suno Cookie 导出工具", flush=True)
    print("=" * 60, flush=True)
    print("", flush=True)
    print("📋 操作步骤：", flush=True)
    print("   1. 马上会弹出一个 Chrome 浏览器窗口", flush=True)
    print("   2. 在浏览器中登录你的 Suno 账号（任何方式都行）", flush=True)
    print("   3. 登录成功后脚本会自动检测并导出 Cookie", flush=True)
    print(f"   4. Cookie 将保存到: {output_file}", flush=True)
    print(f"   5. 超时时间: {timeout} 秒", flush=True)
    print("", flush=True)

    # 使用临时的 user_data_dir，避免污染用户已有的浏览器 profile
    temp_dir = os.path.join(os.path.expanduser("~"), ".suno", "export_temp_profile")
    os.makedirs(temp_dir, exist_ok=True)

    with sync_playwright() as pw:
        print("🌐 启动 Chrome 浏览器...", flush=True)

        # 尝试使用系统 Chrome，失败则用 Playwright 自带的 Chromium
        context = None
        for channel in ["chrome", "msedge", None]:
            try:
                launch_opts = {
                    "headless": False,
                    "viewport": {"width": 1280, "height": 800},
                    "locale": "en-US",
                    "args": [
                        "--disable-blink-features=AutomationControlled",
                        "--no-sandbox",
                    ],
                    "ignore_default_args": ["--enable-automation"],
                }
                if channel:
                    launch_opts["channel"] = channel

                context = pw.chromium.launch_persistent_context(
                    temp_dir,
                    **launch_opts,
                )
                browser_name = channel or "chromium"
                print(f"   ✅ 已启动 ({browser_name})", flush=True)
                break
            except Exception as e:
                if channel:
                    continue
                print(f"   ❌ 无法启动浏览器: {e}", flush=True)
                sys.exit(1)

        # 注入反检测
        context.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
            delete navigator.__proto__.webdriver;
        """)

        page = context.pages[0] if context.pages else context.new_page()

        # 打开 Suno 登录页
        print("\n📌 打开 Suno 登录页面...", flush=True)
        page.goto("https://suno.com/sign-in", wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(2000)

        # 检查是否已经登录
        parsed = urlparse(page.url)
        if "sign-in" not in parsed.path and "suno.com" in parsed.netloc:
            print("   ✅ 检测到已登录状态！", flush=True)
        else:
            print("\n⏳ 请在浏览器中手动登录 Suno.com...", flush=True)
            print("   （支持 Google 登录、邮箱登录、任何方式）", flush=True)
            print("   （登录成功后脚本会自动检测）", flush=True)
            print("", flush=True)

            # 等待用户手动登录
            logged_in = False
            start_time = time.time()
            last_print = 0

            while time.time() - start_time < timeout:
                elapsed = int(time.time() - start_time)

                # 每 10 秒打印一次状态
                if elapsed - last_print >= 10:
                    print(f"   ⏳ [{elapsed}s/{timeout}s] 等待登录... 当前页面: {page.url[:80]}", flush=True)
                    last_print = elapsed

                try:
                    current_url = page.url
                    parsed = urlparse(current_url)

                    # 检测条件: URL 不在 sign-in 页面，且在 suno.com 域名下
                    if "suno.com" in parsed.netloc and "sign-in" not in parsed.path:
                        # 额外等待一下确保 Cookie 完全写入
                        page.wait_for_timeout(3000)
                        print(f"\n   🎉 检测到登录成功！当前页面: {current_url[:80]}", flush=True)
                        logged_in = True
                        break
                except Exception:
                    pass

                page.wait_for_timeout(2000)

            if not logged_in:
                print(f"\n   ❌ 等待超时（{timeout}秒）！请重试", flush=True)
                context.close()
                sys.exit(1)

        # 等待页面完全加载，确保所有 Cookie 已设置
        print("\n📌 等待页面完全加载...", flush=True)
        page.wait_for_timeout(5000)

        # 额外访问一下 create 页面确保获取到所有需要的 Cookie
        try:
            page.goto("https://suno.com/create", wait_until="domcontentloaded", timeout=15000)
            page.wait_for_timeout(3000)
        except Exception:
            pass

        # 导出 Cookie
        print("📌 导出 Cookie...", flush=True)
        cookies = context.cookies()

        if not cookies:
            print("   ❌ 未获取到任何 Cookie！", flush=True)
            context.close()
            sys.exit(1)

        # 过滤只保留 suno.com 相关的 Cookie（以及 Google 授权相关）
        suno_cookies = [
            c for c in cookies
            if "suno.com" in c.get("domain", "") or
               "suno" in c.get("domain", "") or
               "clerk" in c.get("domain", "")
        ]

        # 同时保存完整版和精简版
        # 完整版：所有 Cookie（包含 Google 登录状态等，更可靠）
        full_output = output_file
        # 精简版：仅 Suno 相关
        slim_output = output_file.replace(".json", "_slim.json")

        # 保存完整版
        Path(full_output).parent.mkdir(parents=True, exist_ok=True)
        with open(full_output, "w", encoding="utf-8") as f:
            json.dump(cookies, f, indent=2, ensure_ascii=False)

        # 保存精简版
        with open(slim_output, "w", encoding="utf-8") as f:
            json.dump(suno_cookies, f, indent=2, ensure_ascii=False)

        print(f"\n{'=' * 60}", flush=True)
        print(f"🎉 Cookie 导出成功！", flush=True)
        print(f"", flush=True)
        print(f"   📁 完整版（推荐）: {full_output}", flush=True)
        print(f"      共 {len(cookies)} 条 Cookie", flush=True)
        print(f"      大小: {os.path.getsize(full_output) / 1024:.1f} KB", flush=True)
        print(f"", flush=True)
        print(f"   📁 精简版: {slim_output}", flush=True)
        print(f"      共 {len(suno_cookies)} 条 Suno 相关 Cookie", flush=True)
        print(f"", flush=True)
        print(f"📋 下一步：把 Cookie 文件上传到云服务器，然后导入：", flush=True)
        print(f"", flush=True)
        print(f"   # 1. 上传到服务器", flush=True)
        print(f"   scp {full_output} user@your-server:/root/suno_cookie/suno_cookies.json", flush=True)
        print(f"", flush=True)
        print(f"   # 2. 在服务器上导入（默认读取 /root/suno_cookie/suno_cookies.json）", flush=True)
        print(f"   cd /path/to/suno-headless", flush=True)
        print(f"   python3 suno_login.py --import-cookies", flush=True)
        print(f"", flush=True)
        print(f"   # 3. 验证登录状态", flush=True)
        print(f"   python3 suno_login.py --check-only", flush=True)
        print(f"{'=' * 60}", flush=True)

        # 打印 Cookie 概要
        print(f"\n📊 Cookie 概要:", flush=True)
        domains = {}
        for c in cookies:
            d = c.get("domain", "unknown")
            domains[d] = domains.get(d, 0) + 1
        for d, cnt in sorted(domains.items(), key=lambda x: -x[1]):
            print(f"   {d}: {cnt} 条", flush=True)

        context.close()

    # 清理临时 profile
    import shutil
    try:
        shutil.rmtree(temp_dir, ignore_errors=True)
    except Exception:
        pass

    print(f"\n✅ 完成！浏览器已关闭。", flush=True)


def main():
    parser = argparse.ArgumentParser(
        description="Suno Cookie 导出工具 — 在本地电脑上运行，导出 Cookie 供云服务器使用",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 默认导出到当前目录
  python3 export_cookies.py

  # 指定输出文件
  python3 export_cookies.py --output /path/to/suno_cookies.json

  # 延长超时时间（5 分钟）
  python3 export_cookies.py --timeout 300

导出后:
  # 上传到服务器
  scp <导出的Cookie文件> user@server:/root/suno_cookie/suno_cookies.json

  # 在服务器上导入（默认读取 /root/suno_cookie/suno_cookies.json）
  python3 suno_login.py --import-cookies
"""
    )
    parser.add_argument("--output", "-o", default=DEFAULT_OUTPUT,
                        help=f"Cookie 输出文件路径（默认: {DEFAULT_OUTPUT}）")
    parser.add_argument("--timeout", "-t", type=int, default=DEFAULT_TIMEOUT,
                        help=f"等待登录的超时时间/秒（默认: {DEFAULT_TIMEOUT}）")

    args = parser.parse_args()
    export_cookies(args.output, args.timeout)


if __name__ == "__main__":
    main()
```

### patch_hcaptcha.py

```python
#!/usr/bin/env python3
"""修改 hcaptcha-challenger 源码以支持 Suno 自定义 hCaptcha 域名"""
import hcaptcha_challenger.agent.challenger as mod

CHALLENGER_FILE = mod.__file__
print(f"📂 文件: {CHALLENGER_FILE}")

with open(CHALLENGER_FILE, "r") as f:
    lines = f.readlines()

changes = 0
new_lines = []
for i, line in enumerate(lines):
    ln = i + 1
    new_line = line

    if ln == 303:
        # XPath: starts-with(@src,'https://newassets.hcaptcha.com/captcha/v1/') → contains(@src, '/captcha/v1/')
        new_line = line.replace(
            "starts-with(@src,'https://newassets.hcaptcha.com/captcha/v1/')",
            "contains(@src, '/captcha/v1/')"
        )
    elif ln == 304:
        new_line = line.replace(
            "starts-with(@src,'https://newassets.hcaptcha.com/captcha/v1/')",
            "contains(@src, '/captcha/v1/')"
        )
    elif ln == 330:
        # Python: frame.url.startswith("https://...") → ("/captcha/v1/" in frame.url)
        new_line = line.replace(
            'frame.url.startswith("https://newassets.hcaptcha.com/captcha/v1/")',
            '("/captcha/v1/" in frame.url)'
        )
    elif ln == 357:
        # Python: child_frame.url.startswith("https://...") → ("/captcha/v1/" in child_frame.url)
        new_line = line.replace(
            'child_frame.url.startswith("https://newassets.hcaptcha.com/captcha/v1/")',
            '("/captcha/v1/" in child_frame.url)'
        )

    if new_line != line:
        changes += 1
        print(f"   ✅ L{ln}: {line.strip()[:60]} → {new_line.strip()[:60]}")
    new_lines.append(new_line)

with open(CHALLENGER_FILE, "w") as f:
    f.writelines(new_lines)

print(f"\n共修改 {changes} 处")

# 验证
with open(CHALLENGER_FILE, "r") as f:
    content = f.read()
remaining = content.count("newassets.hcaptcha.com")
if remaining > 0:
    print(f"⚠️ 仍有 {remaining} 处 newassets.hcaptcha.com 引用")
else:
    print("✅ 所有 hcaptcha.com 硬编码已移除")
```

### requirements.txt

```text
playwright>=1.40.0
requests>=2.28.0
hcaptcha-challenger>=0.19.0
PyVirtualDisplay>=3.0
```

### suno_create_song.py

```python
#!/usr/bin/env python3
"""
Suno 歌曲创建工具 (Headless Linux 版) - 使用 hcaptcha-challenger 自动解决验证码

核心流程:
1. 使用已登录的 persistent context 打开 suno.com/create
2. 切换到 Custom 模式，填写歌词/风格/标题
3. 点击 Create → 触发 hCaptcha
4. 使用 hcaptcha-challenger + Gemini API 自动解决 hCaptcha
5. 通过 API 轮询歌曲状态并下载

与原版的区别:
- ✅ 自动检测 Linux 无 GUI 环境并启动 Xvfb 虚拟显示
- ✅ 适配无图形界面的云服务器 / Docker 容器
- ✅ 需要安装: apt install -y xvfb && pip install PyVirtualDisplay

前置条件:
- 已运行 suno_login.py 完成登录
- 需要 Gemini API Key: https://aistudio.google.com/app/apikey
- pip install hcaptcha-challenger playwright

用法:
    export GEMINI_API_KEY="your_key_here"
    python suno_create_song.py --lyrics "歌词" --style "rock" --title "歌名"
"""
import asyncio
import json
import os
import sys
import time
import re
import argparse
import platform
import requests
from playwright.async_api import async_playwright
from hcaptcha_challenger import AgentConfig, AgentV

USER_DATA_DIR = os.path.expanduser("~/.suno/chrome_gui_profile")

# ====== 确保 hcaptcha-challenger 支持 Suno 自定义 hCaptcha 域名 ======
# Suno 使用 hcaptcha-assets-prod.suno.com 而非标准 newassets.hcaptcha.com
# patch_hcaptcha.py 已修改源文件，这里做运行时双保险
try:
    from hcaptcha_challenger.agent.challenger import RoboticArm
    _orig_init = RoboticArm.__init__

    def _patched_init(self, *args, **kwargs):
        _orig_init(self, *args, **kwargs)
        # 替换 XPath 选择器为通用匹配（支持 checkbox-invisible 和 checkbox）
        self._checkbox_selector = "//iframe[contains(@src, '/captcha/v1/') and (contains(@src, 'frame=checkbox') or contains(@src, 'frame=checkbox-invisible'))]"
        self._challenge_selector = "//iframe[contains(@src, '/captcha/v1/') and contains(@src, 'frame=challenge')]"

    RoboticArm.__init__ = _patched_init

    print("   ✅ hCaptcha 域名兼容 patch 已应用", flush=True)
except Exception as e:
    print(f"   ⚠️ hCaptcha patch 跳过: {e}", flush=True)
# ====== Patch 结束 ======

DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output_mp3")
SUNO_API_BASE = "https://studio-api.prod.suno.com"


# ====== Headless Linux 支持 ======
def _is_headless_linux():
    """检测是否在无 GUI 的 Linux 环境"""
    if platform.system() != "Linux":
        return False
    return not os.environ.get("DISPLAY")


def _setup_virtual_display():
    """
    在 Linux 无 GUI 环境下创建虚拟显示（Xvfb）
    返回 display 对象（需要在结束时 stop）
    """
    try:
        from pyvirtualdisplay import Display
        display = Display(visible=0, size=(1380, 900))
        display.start()
        print("   ✅ Xvfb 虚拟显示已启动 (1380x900)", flush=True)
        return display
    except ImportError:
        print("   ❌ 未安装 PyVirtualDisplay!", flush=True)
        print("   💡 安装方法: sudo apt install -y xvfb && pip install PyVirtualDisplay", flush=True)
        return None
    except Exception as e:
        print(f"   ❌ Xvfb 启动失败: {e}", flush=True)
        print("   💡 请确保已安装 xvfb: sudo apt install -y xvfb", flush=True)
        return None
# ====== Headless Linux 支持结束 ======


def download_mp3(audio_url, title, clip_id, output_dir):
    """下载 MP3 文件"""
    os.makedirs(output_dir, exist_ok=True)
    safe_title = re.sub(r'[^\w\u4e00-\u9fff\-]', '_', title)
    filename = f"{safe_title}_{clip_id[:8]}.mp3"
    filepath = os.path.join(output_dir, filename)

    print(f"   📥 下载: {filename}", flush=True)
    resp = requests.get(audio_url, stream=True, timeout=120)
    resp.raise_for_status()
    with open(filepath, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            f.write(chunk)
    size_mb = os.path.getsize(filepath) / 1024 / 1024
    print(f"   ✅ 已保存: {filepath} ({size_mb:.1f} MB)", flush=True)
    return filepath


async def create_song(lyrics: str, style: str, title: str, output_dir: str, gemini_key: str):
    """
    完整的歌曲创建流程（含 hCaptcha 自动解决）
    支持 Linux 无 GUI 环境（自动启动 Xvfb 虚拟显示）
    """
    os.makedirs(output_dir, exist_ok=True)

    # 配置 hcaptcha-challenger
    agent_config = AgentConfig(
        GEMINI_API_KEY=gemini_key,
        EXECUTION_TIMEOUT=180,  # 3 分钟超时
        RESPONSE_TIMEOUT=60,
        RETRY_ON_FAILURE=True,
    )

    # ====== 检测并启动虚拟显示 ======
    virtual_display = None
    if _is_headless_linux():
        print("\n🖥️ 检测到 Linux 无 GUI 环境，启动 Xvfb 虚拟显示...", flush=True)
        virtual_display = _setup_virtual_display()
        if virtual_display is None:
            print("❌ 无法启动虚拟显示，无法在无 GUI 环境下运行", flush=True)
            return None

    try:
        async with async_playwright() as p:
            print("\n🚀 启动 Chrome (headless=False, Xvfb={})...".format(
                "已启用" if virtual_display else "不需要"
            ), flush=True)
            context = await p.chromium.launch_persistent_context(
                USER_DATA_DIR,
                channel="chrome",
                headless=False,
                viewport={"width": 1380, "height": 900},
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-sandbox",
                    "--disable-dev-shm-usage",
                ],
                ignore_default_args=["--enable-automation"],
            )
            await context.add_init_script(
                "Object.defineProperty(navigator, 'webdriver', { get: () => undefined });"
            )
            page = context.pages[0] if context.pages else await context.new_page()

            # 记录新生成的 clip（只跟踪 generate API 的响应）
            new_clip_ids = []

            async def on_response(response):
                url = response.url
                method = response.request.method
                # 只关注 generate API 的 POST 响应
                if method == "POST" and "studio-api" in url and "generate" in url:
                    try:
                        data = await response.json()
                        clips = data.get("clips", [])
                        if clips:
                            for c in clips:
                                cid = c.get("id")
                                if cid and cid not in new_clip_ids:
                                    new_clip_ids.append(cid)
                            print(f"\n   📡 生成任务已提交！{len(clips)} 首歌曲", flush=True)
                            for c in clips:
                                print(f"      ID: {c.get('id')}, Status: {c.get('status')}", flush=True)
                    except:
                        pass

            page.on("response", on_response)

            # ========== 步骤 1: 打开创建页面 ==========
            print("\n📌 步骤 1: 打开创建页面...", flush=True)
            await page.goto("https://suno.com/create", wait_until="domcontentloaded", timeout=30000)
            await page.wait_for_timeout(5000)

            if "sign-in" in page.url:
                print("❌ 未登录！请先运行 suno_login.py", flush=True)
                await context.close()
                return None

            print(f"   ✅ 已登录", flush=True)

            # ========== 步骤 2: 切换到 Custom 模式 ==========
            print("📌 步骤 2: 切换到 Custom 模式...", flush=True)
            custom_switched = False
            
            # 先截图看当前页面状态
            await page.screenshot(path="/tmp/suno_debug_before_custom.png")
            print("   📸 已保存切换前截图: /tmp/suno_debug_before_custom.png", flush=True)
            
            # 多种选择器尝试切换 Custom 模式
            custom_selectors = [
                'button:has-text("Custom")',
                'button:has-text("custom")',
                '[data-testid*="custom"]',
                '[role="tab"]:has-text("Custom")',
                # Suno 可能使用 switch/toggle 而非 button
                '[role="switch"]:has-text("Custom")',
                'label:has-text("Custom")',
                'div[role="button"]:has-text("Custom")',
            ]
            for sel in custom_selectors:
                try:
                    btn = page.locator(sel).first
                    if await btn.is_visible(timeout=3000):
                        await btn.click()
                        custom_switched = True
                        print(f"   ✅ 已点击 Custom 按钮 (via {sel})", flush=True)
                        await page.wait_for_timeout(2000)
                        break
                except Exception:
                    continue

            if not custom_switched:
                # 尝试用 JS 搜索所有包含 "Custom" 文字的可点击元素
                print("   ⚠️ 常规选择器未找到，尝试 JS 搜索...", flush=True)
                js_clicked = await page.evaluate("""() => {
                    const all = document.querySelectorAll('button, [role=tab], [role=button], [role=switch], label, a, div[class*=tab], div[class*=toggle]');
                    for (const el of all) {
                        const text = (el.textContent || '').trim();
                        if (text === 'Custom' || text === 'custom') {
                            console.log('Found Custom element:', el.tagName, el.className);
                            el.click();
                            return {found: true, tag: el.tagName, cls: el.className.substring(0, 80)};
                        }
                    }
                    return {found: false};
                }""")
                if js_clicked.get('found'):
                    custom_switched = True
                    print(f"   ✅ 通过 JS 点击了 Custom ({js_clicked.get('tag')}.{js_clicked.get('cls', '')[:30]})", flush=True)
                    await page.wait_for_timeout(2000)
                else:
                    print("   ⚠️ 未找到 Custom 按钮！当前可能是 Song Description 模式", flush=True)
                    # 打印所有可见按钮帮助诊断
                    buttons_info = await page.evaluate("""() => {
                        const btns = document.querySelectorAll('button, [role=tab], [role=button]');
                        return Array.from(btns).filter(b => b.offsetHeight > 0).map(b => ({
                            text: (b.textContent || '').trim().substring(0, 40),
                            tag: b.tagName,
                            cls: b.className.substring(0, 60)
                        }));
                    }""")
                    print(f"   📋 页面上可见的按钮/tab:", flush=True)
                    for bi in buttons_info[:15]:
                        print(f"      [{bi['tag']}] '{bi['text']}' class='{bi['cls']}'", flush=True)
            
            # 截图看切换后状态
            await page.wait_for_timeout(1000)
            await page.screenshot(path="/tmp/suno_debug_after_custom.png")
            print("   📸 已保存切换后截图: /tmp/suno_debug_after_custom.png", flush=True)

            # 等待 Custom 模式的 UI 完全加载
            # Custom 模式应该有 "Lyrics" 相关的 textarea，而非 Song Description
            print("   ⏳ 等待 Custom 模式 UI 加载...", flush=True)
            lyrics_textarea_found = False
            for wait_i in range(15):  # 最多等 30 秒
                await page.wait_for_timeout(2000)
                # 检查是否有歌词相关的 textarea（Custom 模式特征）
                ta_info = await page.evaluate("""() => {
                    const tas = document.querySelectorAll('textarea');
                    return Array.from(tas).map(t => ({
                        placeholder: t.placeholder || '',
                        rows: t.rows,
                        height: t.offsetHeight,
                        visible: t.offsetHeight > 0
                    }));
                }""")
                visible_tas = [t for t in ta_info if t['visible']]
                
                if len(visible_tas) >= 2:
                    # Custom 模式通常有 2 个以上 textarea（歌词 + 风格）
                    print(f"   ✅ Custom UI 已加载 (发现 {len(visible_tas)} 个可见 textarea, 耗时 {(wait_i+1)*2}s)", flush=True)
                    for idx, t in enumerate(visible_tas):
                        print(f"      textarea[{idx}]: h={t['height']} placeholder='{t['placeholder'][:50]}'", flush=True)
                    lyrics_textarea_found = True
                    break
                elif len(visible_tas) == 1:
                    # 只有 1 个 textarea，可能还在 Song Description 模式！
                    ph = visible_tas[0].get('placeholder', '')
                    # 如果 placeholder 包含歌词相关的词，说明已经是 Custom 模式
                    if any(kw in ph.lower() for kw in ['lyric', 'verse', 'write your']):
                        print(f"   ✅ Custom UI 已加载 (1个歌词 textarea, placeholder='{ph[:50]}', 耗时 {(wait_i+1)*2}s)", flush=True)
                        lyrics_textarea_found = True
                        break
                    else:
                        print(f"   ⏳ [{(wait_i+1)*2}s] 只有1个 textarea (placeholder='{ph[:40]}')，可能还在 Description 模式", flush=True)
                        # 再尝试点一次 Custom
                        if wait_i == 3:  # 第 8 秒时再试一次
                            print("   🔄 再次尝试点击 Custom...", flush=True)
                            for sel in custom_selectors:
                                try:
                                    btn = page.locator(sel).first
                                    if await btn.is_visible(timeout=1000):
                                        await btn.click()
                                        print(f"   ✅ 再次点击 Custom (via {sel})", flush=True)
                                        break
                                except Exception:
                                    continue
                else:
                    print(f"   ⏳ [{(wait_i+1)*2}s] 等待 textarea 出现... (当前: {len(visible_tas)}个)", flush=True)
            
            if not lyrics_textarea_found:
                print("   ⚠️ 等待 textarea 超时！截图诊断...", flush=True)
                await page.screenshot(path="/tmp/suno_debug_no_textarea.png")
                try:
                    html_snippet = await page.evaluate("document.body.innerHTML.substring(0, 2000)")
                    print(f"   📄 页面 HTML 片段: {html_snippet[:500]}", flush=True)
                except Exception:
                    pass

            # ========== 步骤 3: 填写歌词 ==========
            print("📌 步骤 3: 填写歌词...", flush=True)
            try:
                # 先收集页面上所有 textarea 的详细信息（包括它所在的 section 标题）
                all_ta_info = await page.evaluate("""() => {
                    const tas = document.querySelectorAll('textarea');
                    return Array.from(tas).map((t, i) => {
                        // 向上查找最近的 section 标题文字（Lyrics / Styles 等）
                        let sectionTitle = '';
                        let el = t;
                        for (let depth = 0; depth < 10; depth++) {
                            el = el.parentElement;
                            if (!el) break;
                            // 查找同级或子元素中的标题/按钮文字
                            const headers = el.querySelectorAll('h1,h2,h3,h4,h5,h6,button,span,label,p');
                            for (const h of headers) {
                                const txt = (h.textContent || '').trim();
                                if (['Lyrics', 'Styles', 'Style', 'Title', 'Song Description'].includes(txt)) {
                                    sectionTitle = txt;
                                    break;
                                }
                            }
                            if (sectionTitle) break;
                        }
                        return {
                            index: i,
                            placeholder: t.placeholder || '',
                            sectionTitle: sectionTitle,
                            visible: t.offsetHeight > 0,
                            height: t.offsetHeight,
                            width: t.offsetWidth,
                            value: t.value || ''
                        };
                    });
                }""")
                print(f"   📋 页面上共 {len(all_ta_info)} 个 textarea:", flush=True)
                for info in all_ta_info:
                    print(f"      [{info['index']}] {info['width']}x{info['height']} section='{info['sectionTitle']}' placeholder='{info['placeholder'][:60]}' visible={info['visible']}", flush=True)

                textareas = page.locator("textarea")
                lyrics_input = None
                lyrics_ta_index = -1

                # ===== 策略 1（最可靠）: 通过 section 标题 "Lyrics" 定位 =====
                for info in all_ta_info:
                    if info['visible'] and info['sectionTitle'] == 'Lyrics':
                        lyrics_input = textareas.nth(info['index'])
                        lyrics_ta_index = info['index']
                        print(f"   🔍 通过 section 标题 'Lyrics' 找到歌词 textarea[{info['index']}]", flush=True)
                        break

                # ===== 策略 2: 精确匹配 placeholder 中的关键词 =====
                if not lyrics_input:
                    lyrics_placeholder_keywords = [
                        "lyrics", "Lyrics", "Write some lyrics",
                        "Write your", "write your", "prompt",
                        "verse", "Verse", "歌词", "instrumental"
                    ]
                    for kw in lyrics_placeholder_keywords:
                        try:
                            el = page.locator(f'textarea[placeholder*="{kw}"]').first
                            if await el.is_visible(timeout=2000):
                                lyrics_input = el
                                ph = await el.get_attribute('placeholder') or ''
                                # 找到对应的 index
                                for info in all_ta_info:
                                    if kw in info['placeholder']:
                                        lyrics_ta_index = info['index']
                                        break
                                print(f"   🔍 通过 placeholder 关键词 '{kw}' 找到歌词文本框 (placeholder='{ph[:60]}')", flush=True)
                                break
                        except Exception:
                            continue

                # ===== 策略 3: 用 JS 直接通过 DOM 层级关系精确查找 Lyrics section 下的 textarea =====
                if not lyrics_input:
                    print("   🔍 尝试通过 JS DOM 层级精确查找 Lyrics textarea...", flush=True)
                    js_lyrics_idx = await page.evaluate("""() => {
                        // 找到页面上所有包含 "Lyrics" 文字的元素
                        const allElements = document.querySelectorAll('*');
                        for (const el of allElements) {
                            // 只匹配直接文字节点内容为 "Lyrics" 的元素
                            const directText = Array.from(el.childNodes)
                                .filter(n => n.nodeType === 3)
                                .map(n => n.textContent.trim())
                                .join('');
                            if (directText === 'Lyrics') {
                                // 找到 "Lyrics" 标签后，向上找共同父容器，再向下找 textarea
                                let parent = el;
                                for (let d = 0; d < 8; d++) {
                                    parent = parent.parentElement;
                                    if (!parent) break;
                                    const ta = parent.querySelector('textarea');
                                    if (ta && ta.offsetHeight > 0) {
                                        // 确认这个 textarea 确实属于 Lyrics section（不是 Styles 的）
                                        const allTas = document.querySelectorAll('textarea');
                                        for (let i = 0; i < allTas.length; i++) {
                                            if (allTas[i] === ta) return i;
                                        }
                                    }
                                }
                            }
                        }
                        return -1;
                    }""")
                    if js_lyrics_idx >= 0:
                        lyrics_input = textareas.nth(js_lyrics_idx)
                        lyrics_ta_index = js_lyrics_idx
                        print(f"   🔍 通过 JS DOM 定位到 Lyrics textarea[{js_lyrics_idx}]", flush=True)

                # ===== 策略 4: 排除 Styles section 的 textarea，选剩下的最高的 =====
                if not lyrics_input:
                    print("   🔍 尝试排除法定位歌词框...", flush=True)
                    visible_tas = [t for t in all_ta_info if t['visible'] and t['height'] > 50]
                    non_style = [t for t in visible_tas if t['sectionTitle'] != 'Styles' and t['sectionTitle'] != 'Style']
                    if non_style:
                        best = max(non_style, key=lambda t: t['height'])
                        lyrics_input = textareas.nth(best['index'])
                        lyrics_ta_index = best['index']
                        print(f"   🔍 排除法选择 textarea[{best['index']}] (section='{best['sectionTitle']}', h={best['height']})", flush=True)
                    elif visible_tas:
                        best = visible_tas[0]
                        lyrics_input = textareas.nth(best['index'])
                        lyrics_ta_index = best['index']
                        print(f"   ⚠️ 排除法无结果，使用第一个可见 textarea[{best['index']}]", flush=True)

                if not lyrics_input:
                    await page.screenshot(path="/tmp/suno_debug_no_lyrics_textarea.png")
                    print("   ❌ 无法找到歌词文本框！截图已保存到 /tmp/suno_debug_no_lyrics_textarea.png", flush=True)
                    await context.close()
                    return None

                # ===== 填写歌词 =====
                # 方法 1: Playwright fill()
                await lyrics_input.click()
                await page.wait_for_timeout(500)
                # 先清空
                await lyrics_input.fill("")
                await page.wait_for_timeout(300)
                await lyrics_input.fill(lyrics)
                await page.wait_for_timeout(500)

                # 验证是否填写成功
                filled_value = await lyrics_input.input_value()
                if filled_value and len(filled_value) > 5:
                    print(f"   ✅ fill() 成功，已填写 {len(filled_value)} 字", flush=True)
                else:
                    # 方法 2: 使用 React 兼容的 nativeInputValueSetter
                    print(f"   ⚠️ fill() 结果不完整 (got {len(filled_value) if filled_value else 0} chars)，尝试 JS 写入...", flush=True)
                    await page.evaluate("""({text, idx}) => {
                        const tas = document.querySelectorAll('textarea');
                        const target = idx >= 0 && idx < tas.length ? tas[idx] : null;
                        if (target) {
                            // 先聚焦
                            target.focus();
                            // 使用 React 兼容的方式设置值
                            const nativeSetter = Object.getOwnPropertyDescriptor(
                                window.HTMLTextAreaElement.prototype, 'value'
                            ).set;
                            nativeSetter.call(target, text);
                            // 触发 React 能感知的事件
                            target.dispatchEvent(new Event('input', { bubbles: true }));
                            target.dispatchEvent(new Event('change', { bubbles: true }));
                            // 额外触发 React 16+ 的合成事件
                            const reactKey = Object.keys(target).find(k => k.startsWith('__reactProps$') || k.startsWith('__reactFiber$'));
                            if (reactKey) {
                                console.log('React 属性检测到:', reactKey);
                            }
                        }
                    }""", {"text": lyrics, "idx": lyrics_ta_index})
                    await page.wait_for_timeout(500)

                    # 方法 3: 如果 JS 写入后仍然为空，使用 type() 模拟逐字输入
                    filled_value2 = await lyrics_input.input_value()
                    if not filled_value2 or len(filled_value2) < 5:
                        print("   ⚠️ JS 写入也未生效，使用 keyboard.type() 逐字输入...", flush=True)
                        await lyrics_input.click()
                        await page.wait_for_timeout(300)
                        # 全选并删除
                        await page.keyboard.press("Meta+a" if platform.system() == "Darwin" else "Control+a")
                        await page.keyboard.press("Backspace")
                        await page.wait_for_timeout(200)
                        # 逐字输入（稍慢但最可靠）
                        await lyrics_input.type(lyrics, delay=10)
                        await page.wait_for_timeout(500)

                # 最终验证
                final_value = await lyrics_input.input_value()
                print(f"   📝 歌词框最终内容: '{final_value[:60]}{'...' if len(final_value)>60 else ''}' ({len(final_value)} 字)", flush=True)

                # 截图验证歌词填写结果
                await page.screenshot(path="/tmp/suno_debug_after_lyrics.png")
                print(f"   📸 已保存歌词填写后截图: /tmp/suno_debug_after_lyrics.png", flush=True)
            except Exception as e:
                print(f"   ❌ 填写歌词失败: {e}", flush=True)
                import traceback
                traceback.print_exc()
                await page.screenshot(path="/tmp/suno_debug_lyrics_error.png")
                await context.close()
                return None

            # ========== 步骤 4: 填写风格标签 ==========
            print("📌 步骤 4: 填写风格标签...", flush=True)
            try:
                style_input = None
                style_ta_index = -1

                # ===== 策略 1（最可靠）: 通过 section 标题 "Styles" 定位 =====
                for info in all_ta_info:
                    if info['visible'] and info['sectionTitle'] in ('Styles', 'Style'):
                        style_input = textareas.nth(info['index'])
                        style_ta_index = info['index']
                        print(f"   🔍 通过 section 标题 '{info['sectionTitle']}' 找到风格 textarea[{info['index']}]", flush=True)
                        break

                # ===== 策略 2: 通过 placeholder 关键词 =====
                if not style_input:
                    style_ph_keywords = [
                        "Style", "style", "genre", "Genre",
                        "tag", "Tag", "Pop", "pop", "Rock", "rock",
                        "风格", "标签", "describe", "Describe"
                    ]
                    for kw in style_ph_keywords:
                        try:
                            el = page.locator(f'textarea[placeholder*="{kw}"]').first
                            if await el.is_visible(timeout=1500):
                                style_input = el
                                print(f"   🔍 通过关键词 '{kw}' 找到风格输入框", flush=True)
                                break
                        except Exception:
                            continue

                # ===== 策略 3: 找一个不是歌词框的可见 textarea =====
                if not style_input:
                    for info in all_ta_info:
                        if info['visible'] and info['height'] > 20 and info['index'] != lyrics_ta_index:
                            style_input = textareas.nth(info['index'])
                            style_ta_index = info['index']
                            print(f"   🔍 排除歌词框后选择 textarea[{info['index']}] 作为风格输入框", flush=True)
                            break

                if style_input:
                    await style_input.click()
                    await page.wait_for_timeout(300)
                    await style_input.fill("")
                    await page.wait_for_timeout(200)
                    await style_input.fill(style)
                    await page.wait_for_timeout(300)
                    # 验证
                    style_val = await style_input.input_value()
                    if style_val:
                        print(f"   ✅ 已填写风格: {style}", flush=True)
                    else:
                        print(f"   ⚠️ fill() 可能未生效，尝试 type()...", flush=True)
                        await style_input.click()
                        await style_input.type(style, delay=10)
                else:
                    print("   ⚠️ 未找到风格输入框", flush=True)
            except Exception as e:
                print(f"   ⚠️ 填写风格失败: {e}", flush=True)

            # ========== 步骤 5: 填写标题 ==========
            print("📌 步骤 5: 填写标题...", flush=True)
            try:
                # 标题输入框可能被折叠/隐藏，先尝试展开
                try:
                    toggle = page.locator('button:has-text("Title"), [data-testid*="title"]').first
                    if await toggle.is_visible(timeout=2000):
                        await toggle.click()
                        await page.wait_for_timeout(500)
                except Exception:
                    pass

                title_filled = False
                # 多种 placeholder 匹配
                title_selectors = [
                    'input[placeholder*="Title"]',
                    'input[placeholder*="title"]',
                    'input[placeholder*="Song"]',
                    'input[placeholder*="Name"]',
                    'input[placeholder*="标题"]',
                    'input[data-testid*="title"]',
                    'input[name*="title"]',
                    'input[aria-label*="title"]',
                ]
                for sel in title_selectors:
                    try:
                        el = page.locator(sel).first
                        if await el.is_visible(timeout=1500):
                            await el.click()
                            await page.wait_for_timeout(200)
                            await el.fill(title)
                            title_filled = True
                            print(f"   ✅ 已填写标题: {title}", flush=True)
                            break
                    except Exception:
                        continue

                # JS fallback: 找到所有 input 并匹配
                if not title_filled:
                    await page.evaluate("""(title) => {
                        const inputs = document.querySelectorAll('input');
                        for (const input of inputs) {
                            const ph = (input.placeholder || '').toLowerCase();
                            if (ph.includes('title') || ph.includes('song') || ph.includes('name')) {
                                const nativeSetter = Object.getOwnPropertyDescriptor(
                                    window.HTMLInputElement.prototype, 'value'
                                ).set;
                                nativeSetter.call(input, title);
                                input.dispatchEvent(new Event('input', { bubbles: true }));
                                input.dispatchEvent(new Event('change', { bubbles: true }));
                                return true;
                            }
                        }
                        return false;
                    }""", title)
                    print(f"   ✅ 已通过 JS 填写标题: {title}", flush=True)
            except Exception as e:
                print(f"   ⚠️ 填写标题失败（非关键）: {e}", flush=True)

            await page.wait_for_timeout(1000)

            # ========== 创建前总览截图 ==========
            await page.screenshot(path="/tmp/suno_step_before_create.png")
            print("   📸 已保存创建前总览截图: /tmp/suno_step_before_create.png", flush=True)

            # ========== 步骤 6: 初始化 hCaptcha 解决器 ==========
            print("📌 步骤 6: 初始化 hCaptcha 解决器...", flush=True)
            agent = AgentV(page=page, agent_config=agent_config)
            print("   ✅ hcaptcha-challenger 已就绪", flush=True)

            # ========== 步骤 7: 点击 Create 按钮 ==========
            print("📌 步骤 7: 点击 Create...", flush=True)
            all_create_btns = page.locator("button").filter(has_text="Create")
            count = await all_create_btns.count()
            print(f"   找到 {count} 个 Create 按钮", flush=True)

            target_btn = None
            for idx in range(count):
                btn = all_create_btns.nth(idx)
                text = (await btn.text_content()).strip()
                box = await btn.bounding_box()
                if box:
                    print(f"   [{idx}] '{text[:30]}' at x={box['x']:.0f}, y={box['y']:.0f}, w={box['width']:.0f}", flush=True)
                    if box["width"] > 50 and box["y"] > 200:
                        target_btn = btn

            if target_btn:
                await target_btn.click()
                print("   ✅ 已点击 Create", flush=True)
            elif count > 0:
                await all_create_btns.last.click()
                print("   ✅ 已点击最后一个 Create", flush=True)
            else:
                print("   ❌ 没找到 Create 按钮", flush=True)
                await context.close()
                return None

            # ========== 步骤 8: 自动解决 hCaptcha ==========
            print("\n🔒 步骤 8: 等待并解决 hCaptcha...", flush=True)
            print("   （hcaptcha-challenger 将使用 Gemini API 识别图片）", flush=True)

            # 步骤 8a: 等待 hCaptcha checkbox iframe 出现
            print("   🔍 等待 hCaptcha checkbox 出现...", flush=True)
            checkbox_clicked = False
            for wait_i in range(15):  # 最多等 30 秒
                await page.wait_for_timeout(2000)
                # 检查是否有 hCaptcha checkbox iframe
                frames_info = await page.evaluate("""() => {
                    return Array.from(document.querySelectorAll('iframe')).map(f => ({
                        src: f.src || '',
                        width: f.offsetWidth,
                        height: f.offsetHeight,
                        visible: f.offsetHeight > 0
                    }));
                }""")
                captcha_frames = [f for f in frames_info if '/captcha/v1/' in f.get('src', '') and f.get('visible')]
                if captcha_frames:
                    print(f"   ✅ [{(wait_i+1)*2}s] 发现 {len(captcha_frames)} 个 hCaptcha frame", flush=True)
                    for cf in captcha_frames:
                        print(f"      {cf['src'][:80]} ({cf['width']}x{cf['height']})", flush=True)

                    # 找到 checkbox iframe 并点击
                    for frame in page.frames:
                        if '/captcha/v1/' in frame.url and 'frame=checkbox' in frame.url:
                            try:
                                checkbox = frame.locator('#checkbox')
                                if await checkbox.is_visible(timeout=3000):
                                    await checkbox.click()
                                    checkbox_clicked = True
                                    print("   ✅ 已点击 hCaptcha checkbox", flush=True)
                                    await page.wait_for_timeout(3000)
                                    break
                            except Exception as e:
                                print(f"   ⚠️ 点击 checkbox 失败: {e}", flush=True)
                    break
                else:
                    # 可能 hCaptcha 不需要（某些情况下 Suno 不弹验证码）
                    if new_clip_ids:
                        print(f"   ✅ 无需验证码，generate API 已返回", flush=True)
                        break
                    print(f"   ⏳ [{(wait_i+1)*2}s] 等待 hCaptcha...", flush=True)

            if not checkbox_clicked and not new_clip_ids:
                print("   ⚠️ 未检测到 hCaptcha checkbox，尝试继续...", flush=True)
                # 截图诊断
                await page.screenshot(path="/tmp/suno_no_captcha.png")

            # 步骤 8b: 使用 hcaptcha-challenger 解决图片验证
            if checkbox_clicked:
                try:
                    signal = await agent.wait_for_challenge()
                    print(f"   🔒 hCaptcha 结果: {signal}", flush=True)
                    if "SUCCESS" in str(signal):
                        print("   ✅ hCaptcha 已解决！", flush=True)
                    else:
                        print(f"   ⚠️ hCaptcha 结果: {signal}（可能需要重试）", flush=True)
                except Exception as e:
                    print(f"   ⚠️ hCaptcha 处理异常: {e}", flush=True)
                    print("   ℹ️ 继续等待，可能验证码已自动通过...", flush=True)
            elif not new_clip_ids:
                # 没有 checkbox 也没有 clip，尝试直接调用 wait_for_challenge
                try:
                    signal = await agent.wait_for_challenge()
                    print(f"   🔒 hCaptcha 结果: {signal}", flush=True)
                except Exception as e:
                    print(f"   ⚠️ {e}", flush=True)

            # ========== 步骤 9: 等待歌曲生成 ==========
            print("\n⏳ 步骤 9: 等待歌曲生成任务提交...", flush=True)

            # 如果 hCaptcha 通过后 generate API 还没被调用，等一会
            for i in range(12):
                await page.wait_for_timeout(5000)
                elapsed = (i + 1) * 5
                if new_clip_ids:
                    print(f"   ✅ [{elapsed}s] 捕获到 {len(new_clip_ids)} 个新 clip!", flush=True)
                    break
                print(f"   ⏳ [{elapsed}s] 等待 generate API 响应...", flush=True)

            if not new_clip_ids:
                print("   ❌ 未捕获到新的 clip（generate API 可能未被调用）", flush=True)
                await page.screenshot(path="/tmp/suno_no_new_clips.png")
                await context.close()
                return None

            # ========== 步骤 10: 通过 API 轮询歌曲状态 ==========
            print(f"\n📡 步骤 10: 轮询 clip 状态: {new_clip_ids}", flush=True)

            # 获取 token
            token = await page.evaluate("""async () => {
                if (window.Clerk && window.Clerk.session) {
                    return await window.Clerk.session.getToken();
                }
                return null;
            }""")

            if not token:
                print("   ⚠️ 无法获取 token", flush=True)
                await context.close()
                return None

            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Referer": "https://suno.com/",
                "Origin": "https://suno.com",
            }

            completed = {}
            for attempt in range(36):  # 最多等 3 分钟
                await page.wait_for_timeout(5000)
                elapsed = (attempt + 1) * 5

                # 每 60 秒刷新 token
                if elapsed % 60 == 0:
                    new_token = await page.evaluate("""async () => {
                        if (window.Clerk && window.Clerk.session) {
                            return await window.Clerk.session.getToken();
                        }
                        return null;
                    }""")
                    if new_token:
                        token = new_token
                        headers["Authorization"] = f"Bearer {token}"

                ids_str = ",".join(new_clip_ids)
                try:
                    resp = requests.get(
                        f"{SUNO_API_BASE}/api/feed/?ids={ids_str}",
                        headers=headers,
                        timeout=15,
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        items = data if isinstance(data, list) else [data]
                        for item in items:
                            cid = item.get("id")
                            status = item.get("status", "unknown")
                            audio_url = item.get("audio_url", "")

                            if status == "complete" and audio_url and cid not in completed:
                                print(f"   ✅ [{elapsed}s] {cid}: 完成!", flush=True)
                                completed[cid] = item
                            elif status == "error":
                                print(f"   ❌ [{elapsed}s] {cid}: 生成失败", flush=True)
                                err = item.get("metadata", {}).get("error_message", "")
                                if err:
                                    print(f"      错误: {err}", flush=True)
                                completed[cid] = item
                            elif cid not in completed:
                                print(f"   ⏳ [{elapsed}s] {cid}: {status}", flush=True)
                except Exception as e:
                    print(f"   ⚠️ [{elapsed}s] 查询失败: {e}", flush=True)

                if len(completed) >= len(new_clip_ids):
                    break

            # ========== 步骤 11: 下载 ==========
            downloaded = []
            if completed:
                print(f"\n📥 步骤 11: 下载歌曲...", flush=True)
                for cid, clip in completed.items():
                    audio_url = clip.get("audio_url", "")
                    if audio_url:
                        clip_title = clip.get("title") or title
                        try:
                            filepath = download_mp3(audio_url, clip_title, cid, output_dir)
                            downloaded.append(filepath)
                        except Exception as e:
                            print(f"   ❌ 下载失败: {e}", flush=True)

            await context.close()

            if downloaded:
                print(f"\n{'='*60}", flush=True)
                print(f"🎉 完成！已下载 {len(downloaded)} 首歌曲：", flush=True)
                for f in downloaded:
                    print(f"   📁 {f}", flush=True)
                print(f"{'='*60}", flush=True)
            else:
                print("\n❌ 没有歌曲被下载", flush=True)

            return downloaded

    finally:
        # ====== 清理虚拟显示 ======
        if virtual_display:
            virtual_display.stop()
            print("🖥️ Xvfb 虚拟显示已关闭", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Suno 歌曲创建工具 - Headless Linux 版（含 hCaptcha 自动解决）")
    parser.add_argument("--lyrics", type=str, help="歌词内容")
    parser.add_argument("--lyrics-file", type=str, help="歌词文件路径")
    parser.add_argument("--style", type=str, default="rock, electric guitar, energetic, male vocals",
                        help="音乐风格标签")
    parser.add_argument("--title", type=str, default="My Song", help="歌曲标题")
    parser.add_argument("--output-dir", type=str, default=DOWNLOAD_DIR, help="下载目录")
    parser.add_argument("--gemini-key", type=str, default=os.environ.get("GEMINI_API_KEY", ""),
                        help="Gemini API Key（或设置 GEMINI_API_KEY 环境变量）")
    args = parser.parse_args()

    # 读取歌词
    if args.lyrics_file:
        with open(args.lyrics_file, "r") as f:
            lyrics = f.read().strip()
    elif args.lyrics:
        lyrics = args.lyrics
    else:
        print("❌ 请提供 --lyrics 或 --lyrics-file", flush=True)
        sys.exit(1)

    # 检查 Gemini API Key
    gemini_key = args.gemini_key
    if not gemini_key:
        # 尝试从 ~/.suno/.env 读取
        env_file = os.path.expanduser("~/.suno/.env")
        if os.path.exists(env_file):
            with open(env_file) as f:
                for line in f:
                    if line.startswith("GEMINI_API_KEY="):
                        gemini_key = line.strip().split("=", 1)[1]
                        break
    if not gemini_key:
        print("❌ 未设置 Gemini API Key！hCaptcha 无法自动解决", flush=True)
        print("   设置方法 1: export GEMINI_API_KEY='your_key'", flush=True)
        print("   设置方法 2: echo 'GEMINI_API_KEY=your_key' > ~/.suno/.env", flush=True)
        print("   获取地址: https://aistudio.google.com/app/apikey", flush=True)
        sys.exit(1)

    # 显示环境信息
    is_headless = _is_headless_linux()
    print("=" * 60, flush=True)
    print("🎵 Suno 歌曲创建工具 (Headless Linux 版)", flush=True)
    print(f"   标题: {args.title}", flush=True)
    print(f"   风格: {args.style}", flush=True)
    print(f"   歌词: {lyrics[:60]}{'...' if len(lyrics)>60 else ''}", flush=True)
    print(f"   Gemini Key: {'已设置' if gemini_key else '未设置'}", flush=True)
    print(f"   环境: {'Linux 无 GUI (将使用 Xvfb)' if is_headless else platform.system() + ' (有 GUI)'}", flush=True)
    print("=" * 60, flush=True)

    result = asyncio.run(create_song(lyrics, args.style, args.title, args.output_dir, gemini_key))
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
```

### suno_login.py

```python
#!/usr/bin/env python3
"""
Suno.com 自动登录脚本
使用 Playwright + 真实 Chrome 浏览器 + persistent context 实现 Suno 的全自动登录。

✅ 已验证成功方案:
    channel='chrome' + launch_persistent_context + headless=False + ignore_default_args
    通过 Google OAuth 完成登录，Google 不会拦截

⚠️ 重要发现:
    - headless=True 模式下 Google 会 reject（即使用了 stealth/nodriver 等反检测）
    - headless=False 模式下 Google 不会 reject（100% 成功率）
    - 首次登录必须使用 headless=False（GUI 模式）
    - 登录成功后 persistent context 会保留会话，后续可用 headless=True 检查状态

用法:
    # 首次登录（必须 GUI 模式，macOS 会弹窗，Linux 需要 Xvfb）
    python suno_login.py --email <Gmail邮箱> --password <Gmail密码>

    # 🍪 Cookie 导入方式（推荐！绕过 Google 安全验证）
    # 步骤 1: 在本地电脑运行 export_cookies.py 导出 Cookie
    # 步骤 2: 上传 Cookie 文件到服务器
    # 步骤 3: 在服务器上导入
    python suno_login.py --import-cookies /root/suno_cookie/suno_cookies.json

    # 检查登录状态（headless 即可）
    python suno_login.py --check-only

    # 强制重新登录
    python suno_login.py --email <Gmail邮箱> --password <Gmail密码> --force-login

    # Linux 云服务器（自动使用 Xvfb 虚拟显示）
    python suno_login.py --email <Gmail邮箱> --password <Gmail密码>

前置条件:
    - 系统安装了 Google Chrome 浏览器
    - pip install playwright && playwright install
    - Linux 云服务器还需: apt install -y xvfb && pip install PyVirtualDisplay
"""

import argparse
import json
import os
import sys
import time
import platform
import subprocess
import shutil
from pathlib import Path
from urllib.parse import urlparse


def _check_playwright_browsers():
    """检查 playwright 浏览器二进制是否已安装，未安装则自动安装"""
    try:
        # 检查 playwright 浏览器是否存在
        result = subprocess.run(
            [sys.executable, "-m", "playwright", "install", "--dry-run"],
            capture_output=True, text=True, timeout=30
        )
        # dry-run 不可用时（老版本），直接检查 chromium 路径
    except Exception:
        pass

    # 检查是否有可用的 Chrome/Chromium
    chrome_bins = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]
    for b in chrome_bins:
        if shutil.which(b):
            return True

    # 系统 Chrome 都没有，尝试自动安装 playwright 浏览器
    print("⚠️ 未找到系统 Chrome，尝试安装 Playwright 浏览器...", flush=True)
    try:
        subprocess.run(
            [sys.executable, "-m", "playwright", "install", "chromium"],
            check=True, timeout=300
        )
        print("   ✅ Playwright chromium 已安装", flush=True)
        return True
    except Exception as e:
        print(f"   ❌ 安装失败: {e}", flush=True)
        return False


# 使用更健壮的导入方式
try:
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
except ImportError:
    print("❌ 缺少 playwright 库，请先安装：", flush=True)
    print("   pip install playwright && playwright install", flush=True)
    # 尝试自动安装
    print("   🔄 尝试自动安装...", flush=True)
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright"])
        subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
        print("   ✅ 自动安装成功", flush=True)
    except Exception as e:
        print(f"   ❌ 自动安装失败: {e}", flush=True)
        sys.exit(1)


# ========== 配置 ==========
DEFAULT_COOKIE_FILE = os.path.expanduser("~/.suno/cookies.json")
DEFAULT_USER_DATA_DIR = os.path.expanduser("~/.suno/chrome_gui_profile")
SUNO_HOME = "https://suno.com"
SUNO_SIGN_IN = "https://suno.com/sign-in"
SUNO_CREATE = "https://suno.com/create"
DEFAULT_TIMEOUT = 30000


def ensure_dir(filepath: str):
    """确保文件所在目录存在"""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)


def import_cookies_from_file(cookie_import_path: str, user_data_dir: str, cookie_file: str):
    """
    从导出的 Cookie JSON 文件导入 Cookie 到 persistent context
    
    流程:
    1. 读取导出的 Cookie JSON
    2. 启动 persistent context（headless 模式即可）
    3. 将 Cookie 注入到浏览器
    4. 访问 suno.com 验证登录状态
    5. 保存到本地 cookie 文件
    """
    print(f"\n🍪 从文件导入 Cookie: {cookie_import_path}", flush=True)
    
    if not os.path.exists(cookie_import_path):
        print(f"   ❌ 文件不存在: {cookie_import_path}", flush=True)
        return False
    
    # 读取 Cookie JSON
    try:
        with open(cookie_import_path, "r", encoding="utf-8") as f:
            cookies = json.load(f)
        print(f"   📦 读取到 {len(cookies)} 条 Cookie", flush=True)
    except Exception as e:
        print(f"   ❌ 读取 Cookie 文件失败: {e}", flush=True)
        return False
    
    if not cookies:
        print("   ❌ Cookie 文件为空！", flush=True)
        return False
    
    # 检查 Cookie 格式
    # Playwright 格式: [{"name": ..., "value": ..., "domain": ..., "path": ...}, ...]
    # 浏览器扩展格式可能不同，需要兼容
    valid_cookies = []
    for c in cookies:
        if isinstance(c, dict) and "name" in c and "value" in c:
            # 确保必要字段
            cookie = {
                "name": c["name"],
                "value": c["value"],
                "domain": c.get("domain", ".suno.com"),
                "path": c.get("path", "/"),
            }
            # 可选字段
            if "expires" in c and c["expires"]:
                cookie["expires"] = c["expires"]
            if "httpOnly" in c:
                cookie["httpOnly"] = c["httpOnly"]
            if "secure" in c:
                cookie["secure"] = c["secure"]
            if "sameSite" in c:
                cookie["sameSite"] = c["sameSite"]
            valid_cookies.append(cookie)
    
    if not valid_cookies:
        print("   ❌ 没有有效的 Cookie（需要包含 name 和 value 字段）", flush=True)
        return False
    
    # 统计域名
    domains = {}
    for c in valid_cookies:
        d = c.get("domain", "unknown")
        domains[d] = domains.get(d, 0) + 1
    print(f"   📊 有效 Cookie: {len(valid_cookies)} 条", flush=True)
    for d, cnt in sorted(domains.items(), key=lambda x: -x[1])[:5]:
        print(f"      {d}: {cnt} 条", flush=True)
    
    # 启动浏览器并注入 Cookie
    # 对于 Linux 无 GUI 环境，使用 Xvfb
    virtual_display = None
    if _is_headless_linux():
        print("\n🖥️ 检测到 Linux 无 GUI 环境，启动 Xvfb...", flush=True)
        virtual_display = _setup_virtual_display()
        if virtual_display is None:
            print("   ⚠️ Xvfb 启动失败，尝试 headless 模式", flush=True)
    
    try:
        with sync_playwright() as pw:
            # Cookie 导入可以用 headless=True（不需要过 Google 登录）
            # 但为了最大兼容性，如果有虚拟显示就用 GUI 模式
            use_headless = virtual_display is None and _is_headless_linux()
            print(f"\n🌐 启动 Chrome (headless={use_headless})...", flush=True)
            context = _launch_context(pw, user_data_dir, headless=use_headless)
            page = context.pages[0] if context.pages else context.new_page()
            
            # 先导航到 suno.com（Cookie 需要在正确的域名下注入）
            print("   📌 导航到 suno.com...", flush=True)
            try:
                page.goto("https://suno.com", wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(2000)
            except Exception as e:
                print(f"   ⚠️ 导航失败，继续尝试注入: {e}", flush=True)
            
            # 注入 Cookie
            print("   🍪 注入 Cookie...", flush=True)
            injected = 0
            failed = 0
            for c in valid_cookies:
                try:
                    context.add_cookies([c])
                    injected += 1
                except Exception as e:
                    failed += 1
                    if failed <= 3:  # 只打印前 3 个错误
                        print(f"      ⚠️ 跳过: {c.get('name', '?')}@{c.get('domain', '?')}: {e}", flush=True)
            
            print(f"   ✅ 成功注入 {injected} 条 Cookie（跳过 {failed} 条）", flush=True)
            
            # 验证登录状态
            print("\n🔍 验证登录状态...", flush=True)
            page.wait_for_timeout(1000)
            status = check_login_status(page)
            
            if status["logged_in"]:
                # 保存 Cookie 到标准位置
                save_cookies(context, cookie_file)
                
                print(f"\n{'=' * 60}", flush=True)
                print(f"🎉 Cookie 导入成功！已登录 Suno.com", flush=True)
                if status.get("username"):
                    print(f"   用户: {status['username']}", flush=True)
                if status.get("credits"):
                    print(f"   积分: {status['credits']}", flush=True)
                print(f"   Cookie 已保存到: {cookie_file}", flush=True)
                print(f"   浏览器配置: {user_data_dir}", flush=True)
                print(f"\n   后续操作无需再次导入（persistent context 自动保持会话）", flush=True)
                print(f"{'=' * 60}", flush=True)
                context.close()
                return True
            else:
                print(f"\n❌ Cookie 导入后仍未登录！", flush=True)
                print(f"   可能原因:", flush=True)
                print(f"   1. Cookie 已过期（请在本地重新导出）", flush=True)
                print(f"   2. Cookie 格式不兼容", flush=True)
                print(f"   3. Suno 需要额外的认证信息", flush=True)
                print(f"\n   💡 建议: 在本地电脑重新运行 export_cookies.py 导出新的 Cookie", flush=True)
                page.screenshot(path="/tmp/suno_debug_import_failed.png")
                context.close()
                return False
    finally:
        if virtual_display:
            virtual_display.stop()
            print("🖥️ Xvfb 虚拟显示已关闭", flush=True)


def save_cookies(context, cookie_file: str):
    """保存浏览器 cookies 到本地 JSON 文件"""
    ensure_dir(cookie_file)
    cookies = context.cookies()
    with open(cookie_file, "w") as f:
        json.dump(cookies, f, indent=2)
    print(f"✅ Cookies 已保存到 {cookie_file}（共 {len(cookies)} 条）", flush=True)


def _is_headless_linux():
    """检测是否在无 GUI 的 Linux 环境"""
    if platform.system() != "Linux":
        return False
    return not os.environ.get("DISPLAY")


def _setup_virtual_display():
    """
    在 Linux 无 GUI 环境下创建虚拟显示（Xvfb）
    返回 display 对象（需要在结束时 stop）

    优先使用 PyVirtualDisplay，失败时 fallback 到手动启动 Xvfb
    """
    # 方案 1: 使用 PyVirtualDisplay（推荐）
    try:
        from pyvirtualdisplay import Display
        display = Display(visible=0, size=(1280, 800))
        display.start()
        new_display = os.environ.get("DISPLAY", "")
        print(f"   ✅ Xvfb 虚拟显示已启动 (DISPLAY={new_display})", flush=True)
        return display
    except ImportError:
        print("   ⚠️ 未安装 PyVirtualDisplay，尝试手动启动 Xvfb...", flush=True)
    except Exception as e:
        print(f"   ⚠️ PyVirtualDisplay 启动失败: {e}，尝试手动启动 Xvfb...", flush=True)

    # 方案 2: 手动启动 Xvfb（fallback）
    if shutil.which("Xvfb"):
        try:
            # 寻找可用的 display 号
            for display_num in range(99, 110):
                lock_file = f"/tmp/.X{display_num}-lock"
                if not os.path.exists(lock_file):
                    break
            else:
                display_num = 99  # 默认

            xvfb_proc = subprocess.Popen(
                ["Xvfb", f":{display_num}", "-screen", "0", "1280x800x24", "-ac"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )
            time.sleep(1)  # 等待 Xvfb 启动

            if xvfb_proc.poll() is None:  # 进程还活着
                os.environ["DISPLAY"] = f":{display_num}"
                print(f"   ✅ Xvfb 手动启动成功 (DISPLAY=:{display_num})", flush=True)

                # 返回一个带 stop 方法的伪 display 对象
                class ManualDisplay:
                    def __init__(self, proc, num):
                        self.proc = proc
                        self.num = num
                    def stop(self):
                        self.proc.terminate()
                        self.proc.wait(timeout=5)
                        lock_file = f"/tmp/.X{self.num}-lock"
                        if os.path.exists(lock_file):
                            try:
                                os.remove(lock_file)
                            except OSError:
                                pass

                return ManualDisplay(xvfb_proc, display_num)
            else:
                print(f"   ❌ Xvfb 进程启动后立即退出", flush=True)
        except Exception as e:
            print(f"   ❌ 手动启动 Xvfb 失败: {e}", flush=True)
    else:
        print("   ❌ 未找到 Xvfb 二进制文件", flush=True)
        print("   💡 安装方法: sudo apt install -y xvfb", flush=True)

    # 方案 3: 尝试安装 PyVirtualDisplay 后再试
    print("   🔄 尝试自动安装 PyVirtualDisplay...", flush=True)
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "PyVirtualDisplay"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        from pyvirtualdisplay import Display
        display = Display(visible=0, size=(1280, 800))
        display.start()
        print(f"   ✅ PyVirtualDisplay 安装并启动成功", flush=True)
        return display
    except Exception as e:
        print(f"   ❌ 所有虚拟显示方案均失败: {e}", flush=True)
        print("   💡 请手动安装: sudo apt install -y xvfb && pip install PyVirtualDisplay", flush=True)
        return None


def _launch_context(pw, user_data_dir: str, headless: bool = False):
    """
    启动 Chrome persistent context

    关键参数:
    - channel='chrome': 使用系统安装的真实 Chrome（非 Playwright 自带 Chromium）
    - launch_persistent_context: 保留浏览器状态（cookies/localStorage 等）
    - ignore_default_args: 移除 --enable-automation 标志
    - headless=False: 必须使用 GUI 模式，否则 Google 会 reject
    """
    os.makedirs(user_data_dir, exist_ok=True)

    context = pw.chromium.launch_persistent_context(
        user_data_dir,
        channel="chrome",
        headless=headless,
        viewport={"width": 1280, "height": 800},
        locale="en-US",
        timezone_id="America/New_York",
        args=[
            "--disable-blink-features=AutomationControlled",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-automation",
        ],
        ignore_default_args=["--enable-automation"],
    )

    # 注入反检测脚本
    context.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
        delete navigator.__proto__.webdriver;
        if (!window.chrome) window.chrome = {};
        if (!window.chrome.runtime) window.chrome.runtime = {};
    """)

    return context


def check_login_status(page) -> dict:
    """
    检查是否已登录 Suno，返回状态信息
    """
    result = {"logged_in": False, "username": None, "credits": None}
    try:
        page.goto(SUNO_SIGN_IN, wait_until="domcontentloaded", timeout=DEFAULT_TIMEOUT)
        page.wait_for_timeout(5000)

        url = page.url
        parsed = urlparse(url)
        # 只检查 URL 的 path 部分（忽略 query 参数中的 sign-in 字样）
        if "sign-in" not in parsed.path and "suno.com" in parsed.netloc:
            result["logged_in"] = True
            # 尝试获取用户信息
            try:
                body = page.locator("body").text_content()[:500]
                if "credits" in body:
                    parts = body.split("credits")[0].strip()
                    words = parts.split()
                    for w in reversed(words):
                        if w.isdigit():
                            result["credits"] = int(w)
                            break
                    for w in reversed(words):
                        if not w.isdigit() and len(w) > 1:
                            result["username"] = w
                            break
            except:
                pass
            return result

        return result
    except Exception as e:
        print(f"⚠️ 检查登录状态出错: {e}", flush=True)
        return result


def login_google_oauth(page, email: str, password: str) -> bool:
    """
    通过 Google OAuth 登录 Suno.com（全自动）

    流程:
    1. 打开 suno.com/sign-in
    2. 点击 "Continue with Google"
    3. 跳转到 Google → 输入邮箱 → Next
    4. 输入密码 → Next
    5. 跳转回 suno.com/create → 登录成功
    """
    print(f"🔐 开始通过 Google OAuth 登录 Suno.com", flush=True)
    print(f"   邮箱: {email}", flush=True)

    # 1. Warmup: 先访问 Google 首页建立正常浏览历史
    print("\n📌 步骤 1/6: 建立正常浏览历史...", flush=True)
    try:
        page.goto("https://www.google.com", wait_until="domcontentloaded", timeout=15000)
        page.wait_for_timeout(2000)
    except:
        pass

    # 2. 打开 Suno 登录页
    print("📌 步骤 2/6: 打开 Suno 登录页...", flush=True)
    page.goto(SUNO_SIGN_IN, wait_until="domcontentloaded", timeout=DEFAULT_TIMEOUT)
    page.wait_for_timeout(5000)
    print(f"   URL: {page.url}", flush=True)

    # 检查是否已登录
    parsed_url = urlparse(page.url)
    if "sign-in" not in parsed_url.path and "suno.com" in parsed_url.netloc:
        print("   ✅ 已登录（persistent context 中有有效会话）", flush=True)
        return True

    # 3. 点击 "Continue with Google"
    print("📌 步骤 3/6: 点击 'Continue with Google'...", flush=True)
    try:
        btn = page.locator('button:has-text("Continue with Google")').first
        btn.click(timeout=10000)
        print("   ✅ 已点击", flush=True)
    except Exception as e:
        print(f"   ❌ 未找到 Google 登录按钮: {e}", flush=True)
        page.screenshot(path="/tmp/suno_debug_no_google.png")
        return False

    # 4. 等待 Google OAuth 页面
    print("📌 步骤 4/6: 等待 Google 登录页面...", flush=True)
    try:
        page.wait_for_url("**/accounts.google.com/**", timeout=30000)
        print("   ✅ 已跳转到 Google", flush=True)
    except PlaywrightTimeout:
        print(f"   ❌ 未跳转到 Google: {page.url}", flush=True)
        page.screenshot(path="/tmp/suno_debug_no_redirect.png")
        return False

    page.wait_for_timeout(5000)

    if "rejected" in page.url:
        print("   ❌ Google 拒绝了登录！", flush=True)
        print("   💡 这通常发生在 headless=True 模式下。请用 --no-headless 模式重试", flush=True)
        page.screenshot(path="/tmp/suno_debug_rejected.png")
        return False

    page.screenshot(path="/tmp/suno_debug_google.png")

    # 5. 输入邮箱
    print("📌 步骤 5/6: 输入 Google 邮箱...", flush=True)
    try:
        email_input = page.locator('input[type="email"], input#identifierId').first
        email_input.wait_for(state="visible", timeout=10000)
        email_input.click()
        page.wait_for_timeout(500)
        for char in email:
            page.keyboard.type(char, delay=80 + (ord(char) % 70))
        print(f"   ✅ 已输入邮箱", flush=True)
    except Exception as e:
        print(f"   ❌ 输入邮箱失败: {e}", flush=True)
        page.screenshot(path="/tmp/suno_debug_email.png")
        return False

    page.wait_for_timeout(2000)
    try:
        page.locator('#identifierNext').first.click()
        print("   ✅ 点击 Next", flush=True)
    except:
        page.keyboard.press("Enter")

    page.wait_for_timeout(8000)
    page.screenshot(path="/tmp/suno_debug_after_email.png")

    if "rejected" in page.url:
        print("   ❌ 输入邮箱后被 Google 拒绝！", flush=True)
        page.screenshot(path="/tmp/suno_debug_rejected_email.png")
        return False

    # 6. 输入密码
    print("📌 步骤 6/6: 输入 Google 密码...", flush=True)
    try:
        pwd_input = page.locator('input[type="password"], input[name="Passwd"]').first
        pwd_input.wait_for(state="visible", timeout=15000)
        pwd_input.click()
        page.wait_for_timeout(600)
        for char in password:
            page.keyboard.type(char, delay=60 + (ord(char) % 50))
        print("   ✅ 已输入密码", flush=True)
    except Exception as e:
        print(f"   ❌ 输入密码失败: {e}", flush=True)
        page.screenshot(path="/tmp/suno_debug_password.png")
        return False

    page.wait_for_timeout(2000)
    try:
        page.locator('#passwordNext').first.click()
        print("   ✅ 点击 Next", flush=True)
    except:
        page.keyboard.press("Enter")

    # 等待跳转回 Suno
    print("\n⏳ 等待登录完成...", flush=True)
    for i in range(30):
        page.wait_for_timeout(3000)
        url = page.url
        elapsed = (i + 1) * 3
        print(f"   [{elapsed}s] {url[:100]}", flush=True)

        parsed_u = urlparse(url)
        if "suno.com" in parsed_u.netloc and "sign-in" not in parsed_u.path:
            print(f"\n🎉 登录成功！已跳转到 Suno", flush=True)
            page.wait_for_timeout(3000)
            return True

        if "rejected" in url:
            print("   ❌ Google 拒绝了登录", flush=True)
            page.screenshot(path="/tmp/suno_debug_rejected_final.png")
            return False

        # Google 同意/授权页面
        if "consent" in url:
            try:
                page.locator('button:has-text("Allow"), button:has-text("Continue")').first.click()
                print("   ✅ 已授权", flush=True)
            except:
                pass

        # Google 安全验证
        if "challenge" in url and "pwd" not in url:
            page.screenshot(path="/tmp/suno_debug_challenge.png")
            try:
                body = page.locator("body").text_content()[:300]
                print(f"   ⚠️ Google 要求安全验证: {body[:150]}", flush=True)
            except:
                pass
            print("   💡 提示: 如果 Google 要求手机验证，请先在普通浏览器中登录 Google 并信任此设备", flush=True)

        # Google 选择账号页面
        if "accounts.google.com" in url and "chooser" in url:
            try:
                page.locator(f'[data-email="{email}"]').first.click()
                print(f"   ✅ 已选择账号 {email}", flush=True)
            except:
                pass

    print("\n⏰ 等待超时", flush=True)
    page.screenshot(path="/tmp/suno_debug_timeout.png")
    return False


def main():
    parser = argparse.ArgumentParser(
        description="Suno.com 全自动登录工具（通过 Google OAuth）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 方式一: 邮箱密码登录（GUI 模式，macOS 弹窗，Linux 用 Xvfb）
  python suno_login.py --email user@gmail.com --password mypass

  # 方式二: Cookie 导入（推荐！绕过 Google 安全验证）
  # 步骤 1: 在本地电脑运行 export_cookies.py 导出 Cookie
  # 步骤 2: scp suno_cookies.json user@server:~/
  # 步骤 3: 在服务器上导入
  python suno_login.py --import-cookies /root/suno_cookie/suno_cookies.json

  # 检查登录状态（headless 即可）
  python suno_login.py --check-only

  # 强制重新登录
  python suno_login.py --email user@gmail.com --password mypass --force-login

技术方案:
  ✅ Chrome channel + persistent context + headless=False
  ✅ Google OAuth 不会检测到自动化（100% 验证通过）
  ✅ Cookie 导入方式绕过 Google 安全验证
  ✅ Linux 服务器自动使用 Xvfb 虚拟显示
  ✅ 首次登录后 persistent context 保留会话，后续可 headless
"""
    )
    parser.add_argument("--email", help="Gmail 邮箱地址")
    parser.add_argument("--password", help="Gmail 密码")
    parser.add_argument("--headless", action="store_true",
                        help="强制使用 headless 模式（仅 check-only 或已登录时推荐）")
    parser.add_argument("--cookie-file", default=DEFAULT_COOKIE_FILE,
                        help=f"Cookie 保存路径（默认: {DEFAULT_COOKIE_FILE}）")
    parser.add_argument("--user-data-dir", default=DEFAULT_USER_DATA_DIR,
                        help=f"浏览器配置目录（默认: {DEFAULT_USER_DATA_DIR}）")
    parser.add_argument("--check-only", action="store_true",
                        help="仅检查登录状态（使用 headless 模式）")
    parser.add_argument("--force-login", action="store_true",
                        help="强制重新登录")
    parser.add_argument("--import-cookies", type=str, metavar="FILE",
                        nargs="?", const="/root/suno_cookie/suno_cookies.json",
                        default=None,
                        help="从导出的 Cookie JSON 文件导入（默认: /root/suno_cookie/suno_cookies.json）")

    args = parser.parse_args()

    # 确定 headless 模式
    # - check-only: 默认 headless（只是检查状态，不需要 GUI）
    # - 登录: 默认 headless=False（GUI 模式，避免被 Google reject）
    # - --headless: 强制 headless
    if args.check_only:
        headless = True
    elif args.headless:
        headless = True
    else:
        headless = False  # 登录时默认用 GUI 模式

    print("=" * 60, flush=True)
    print("🎵 Suno.com 全自动登录工具", flush=True)
    print("   方案: Chrome + persistent context + Google OAuth", flush=True)
    if headless:
        print("   模式: headless（无头）", flush=True)
    else:
        print("   模式: GUI（图形界面）", flush=True)
    print("=" * 60, flush=True)

    # Cookie 导入模式
    if args.import_cookies:
        success = import_cookies_from_file(
            args.import_cookies, args.user_data_dir, args.cookie_file
        )
        sys.exit(0 if success else 1)

    # 强制重新登录：只清除 cookie 文件，保留 persistent context
    # ⚠️ 不要删除 user_data_dir！Google 的 session 信息在里面
    if args.force_login:
        if os.path.exists(args.cookie_file):
            os.remove(args.cookie_file)
            print(f"🗑️ 已清除 cookies: {args.cookie_file}", flush=True)
        print("   ℹ️ 保留浏览器配置（含 Google session），避免被 Google 拦截", flush=True)

    # 检查 playwright 浏览器
    _check_playwright_browsers()

    # Linux 无 GUI 环境下启动虚拟显示
    virtual_display = None
    if not headless and _is_headless_linux():
        print("\n🖥️ 检测到 Linux 无 GUI 环境，启动 Xvfb 虚拟显示...", flush=True)
        virtual_display = _setup_virtual_display()
        if virtual_display is None:
            print("   ⚠️ 虚拟显示启动失败，回退到 headless 模式", flush=True)
            headless = True

    try:
        with sync_playwright() as pw:
            print(f"\n🌐 启动 Chrome (headless={headless})...", flush=True)
            context = _launch_context(pw, args.user_data_dir, headless=headless)
            page = context.pages[0] if context.pages else context.new_page()

            # 检查模式
            if args.check_only:
                status = check_login_status(page)
                if status["logged_in"]:
                    print(f"\n✅ 已登录 Suno.com", flush=True)
                    if status["username"]:
                        print(f"   用户: {status['username']}", flush=True)
                    if status["credits"]:
                        print(f"   积分: {status['credits']}", flush=True)
                    context.close()
                    sys.exit(0)
                else:
                    print("\n❌ 未登录 Suno.com", flush=True)
                    context.close()
                    sys.exit(2)

            # 检查是否需要登录
            if not args.force_login:
                print("\n🔍 检查现有登录状态...", flush=True)
                status = check_login_status(page)
                if status["logged_in"]:
                    print(f"✅ 已登录！用户: {status.get('username', '未知')}, 积分: {status.get('credits', '未知')}", flush=True)
                    save_cookies(context, args.cookie_file)
                    context.close()
                    sys.exit(0)
                print("   未登录，准备执行登录...\n", flush=True)

            # 执行登录
            if not args.email or not args.password:
                print("\n❌ 需要 --email 和 --password 参数", flush=True)
                context.close()
                parser.print_help()
                sys.exit(1)

            success = login_google_oauth(page, args.email, args.password)

            if success:
                save_cookies(context, args.cookie_file)
                page.wait_for_timeout(3000)
                status = check_login_status(page)
                print("\n" + "=" * 60, flush=True)
                print("🎉 登录成功！", flush=True)
                if status.get("username"):
                    print(f"   用户: {status['username']}", flush=True)
                if status.get("credits"):
                    print(f"   积分: {status['credits']}", flush=True)
                print(f"   Cookies: {args.cookie_file}", flush=True)
                print(f"   浏览器配置: {args.user_data_dir}", flush=True)
                print("", flush=True)
                print("   后续运行无需重新登录（persistent context 自动保持登录）", flush=True)
                print("   后续可用 --check-only 检查状态（自动 headless 模式）", flush=True)
                print("=" * 60, flush=True)
                context.close()
                sys.exit(0)
            else:
                print("\n" + "=" * 60, flush=True)
                print("❌ 登录失败！可能原因：", flush=True)
                print("   1. Gmail 邮箱或密码不正确", flush=True)
                print("   2. Google 要求手机/两步验证", flush=True)
                print("   3. 系统未安装 Chrome 浏览器", flush=True)
                print("   4. 网络问题", flush=True)
                if headless:
                    print("   5. headless 模式被 Google 检测到 → 请去掉 --headless 重试", flush=True)
                print("", flush=True)
                print("💡 排查: 查看 /tmp/suno_debug_*.png 截图", flush=True)
                print("=" * 60, flush=True)
                context.close()
                sys.exit(1)
    finally:
        # 清理虚拟显示
        if virtual_display:
            virtual_display.stop()
            print("🖥️ Xvfb 虚拟显示已关闭", flush=True)


if __name__ == "__main__":
    main()
```

