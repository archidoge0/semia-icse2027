---
name: xuexitong-homework-submit
description: "学习通/超星作业自动化（v1.1.2）：扫描作业、抓题模板、暂存/交卷、手写图答案流水线。致谢 HandWrite、学习通 API（mooc1-api.chaoxing.com）与超星图床上传接口（notice.chaoxing.com）。"
version: 1.1.2
homepage: "https://github.com/smallwhiteman/xuexitong-homework-submit-skill"
metadata:
  author: smallwhiteman
  openclaw:
    emoji: "📚"
---

# 学习通（超星）作业自动化 Skill

把「手动点网页」变成「可复用命令流程」：
- 列作业入口（taskrefId）
- 解析到 doHomeWork URL
- 抓题并生成可编辑答案模板
- 暂存（save）/交卷（submit）
- 手写图答案流水线：文本答案 → 手写 PNG → 图床 URL → HTML `<img>` → 暂存

**当前版本：v1.1.2**

## 致谢

感谢本 Skill 使用到的三个核心依赖/服务：
- **HandWrite**（手写渲染能力）
- **学习通 API**：`mooc1-api.chaoxing.com`
- **超星图床上传接口**：`notice.chaoxing.com/pc/files/uploadNoticeFile`

## 安全约束

- 默认 Cookie 文件：`~/.openclaw/credentials/xuexitong_cookie.txt`
- `save` 是安全操作（暂存）
- `submit` 是高风险操作（交卷），必须显式 `--confirm`

## 快速开始

> 目录变量：`{baseDir}` 指当前 skill 根目录。

```bash
# 1) 列出作业入口
python3 {baseDir}/scripts/xuexitong_submit.py list

# 2) 解析 task 链接 -> doHomeWork URL
python3 {baseDir}/scripts/xuexitong_submit.py resolve \
  --task-url "<mtaskmsgspecial url>"

# 3) 抓题 + 生成答案模板
python3 {baseDir}/scripts/xuexitong_submit.py fetch \
  --dohomework-url "<doHomeWork url>" \
  --out work.json

python3 {baseDir}/scripts/xuexitong_submit.py template \
  --work-json work.json \
  --out answers.json

# 4) 暂存（推荐先走这步）
python3 {baseDir}/scripts/xuexitong_submit.py save \
  --dohomework-url "<doHomeWork url>" \
  --answers answers.json \
  --work-json work.json

# 5) 交卷（必须显式确认）
python3 {baseDir}/scripts/xuexitong_submit.py submit \
  --dohomework-url "<doHomeWork url>" \
  --answers answers.json \
  --work-json work.json \
  --confirm
```

## 手写图答案流水线

```bash
# A. 初始化：抓题并生成可编辑 answers_text.json
python3 {baseDir}/scripts/xuexitong_hw_pipeline.py init \
  --dohomework-url "<doHomeWork url>" \
  --outdir runs/run1

# 手动编辑 runs/run1/answers_text.json 的 answer 字段

# B. 执行：渲染->上传->生成 HTML 答案->暂存
python3 {baseDir}/scripts/xuexitong_hw_pipeline.py run \
  --dohomework-url "<doHomeWork url>" \
  --rundir runs/run1
```

## 扫描“疑似新作业且未填写”

```bash
python3 {baseDir}/scripts/xuexitong_scan_pending.py \
  --limit 80 \
  --out runs/pending_scan.json
```

输出包含：
- `candidates[]`：候选作业（疑似未交且未写）
- `resolveFailures[]`：解析失败的任务入口

## 自动更新检查（已内置）

每次运行主脚本都会去 GitHub 检查最新版本（读取仓库 `VERSION`）：
- 若有新版本，会打印更新提示
- 不会阻塞主流程（网络失败时静默跳过）

更新命令：
```bash
clawhub update xuexitong-homework-submit
```

临时关闭更新检查：
```bash
XUEXITONG_SKIP_UPDATE_CHECK=1 python3 {baseDir}/scripts/xuexitong_submit.py list
```

## 常见故障

- 401/403 或页面异常：Cookie 过期，重新抓取 Cookie。
- 单题提交成功但多题空白：请传 `--work-json`，脚本会逐题提取隐藏字段。
- 服务器偶发 EOF/限流：重试或加 `--sleep-ms 200` 降速。

## [Additional Markdown]

### README.md

# xuexitong-homework-submit

学习通（超星）作业自动化 Skill。

**当前版本：v1.1.2**

## 能力
- 扫描作业入口、解析 doHomeWork URL
- 抓题并生成答案模板
- 暂存（save）与交卷（submit）
- 手写图答案流水线（渲染→上传→HTML 回填→暂存）

## 更新检查
脚本每次运行会到 GitHub 检查最新 `VERSION`，发现新版本时会提示使用：

```bash
clawhub update xuexitong-homework-submit
```

## 致谢
本项目感谢以下三个核心依赖/服务：
- **HandWrite**（手写渲染能力）
- **学习通 API**：`mooc1-api.chaoxing.com`
- **超星图床上传接口**：`notice.chaoxing.com/pc/files/uploadNoticeFile`

## 仓库
https://github.com/smallwhiteman/xuexitong-homework-submit-skill


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "smallwhiteman",
  "slug": "xuexitong-homework-submit",
  "displayName": "Xuexitong Homework Submit",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771755043793,
    "commit": "https://github.com/openclaw/skills/commit/9c5721aab65517871a4565db817aa0ac042ab6e2"
  },
  "history": []
}
```

### requirements.txt

```text
requests>=2.31.0
```

### scripts/render_hw_bg_from_answers_json.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Render handwritten-style PNG pages from an answers-text JSON.

Input JSON format (list):
[
  {
    "questionId": "406128479",
    "title": "第1题 ...",
    "answer": "...multiline text..."
  },
  ...
]

Outputs PNG files named:
  <outdir>/qid_<questionId>_p1.png, p2...

NOTE: This script is meant to be executed with the HandWrite project's venv
(HandWrite/.venv/bin/python) because it depends on handright + Pillow.
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageFont
from handright import Template, handwrite


def make_template(*, rate: int, w: int, h: int, font_path: str, font_size: int,
                  line_spacing: int, margins: tuple[int, int, int, int], word_spacing: int,
                  bg_image_path: str,
                  line_spacing_sigma: float, font_size_sigma: float, word_spacing_sigma: float,
                  perturb_x_sigma: float, perturb_y_sigma: float, perturb_theta_sigma: float,
                  fill=(20, 20, 20, 255)) -> Template:
    W, H = w * rate, h * rate

    bg = Image.open(bg_image_path).convert("RGBA")
    bg = bg.resize((W, H), Image.Resampling.LANCZOS)

    left, top, right, bottom = margins

    return Template(
        background=bg,
        font=ImageFont.truetype(font_path, size=font_size * rate),
        line_spacing=line_spacing * rate,
        fill=fill,
        left_margin=left * rate,
        top_margin=top * rate,
        right_margin=right * rate,
        bottom_margin=bottom * rate,
        word_spacing=word_spacing * rate,
        line_spacing_sigma=line_spacing_sigma * rate,
        font_size_sigma=font_size_sigma * rate,
        word_spacing_sigma=word_spacing_sigma * rate,
        start_chars="“（[<",
        end_chars="，。",
        perturb_x_sigma=perturb_x_sigma,
        perturb_y_sigma=perturb_y_sigma,
        perturb_theta_sigma=perturb_theta_sigma,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers-json", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--font", required=True)
    ap.add_argument("--bg", required=True)
    ap.add_argument("--rate", type=int, default=4)
    ap.add_argument("--w", type=int, default=850)
    ap.add_argument("--h", type=int, default=1200)
    ap.add_argument("--font-size", type=int, default=28)
    ap.add_argument("--line-spacing", type=int, default=62)
    ap.add_argument("--margins", default="55,40,55,40")
    ap.add_argument("--word-spacing", type=int, default=2)
    args = ap.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    margins = tuple(int(x.strip()) for x in args.margins.split(","))
    if len(margins) != 4:
        raise SystemExit("--margins must be like '55,40,55,40'")

    template = make_template(
        rate=args.rate,
        w=args.w,
        h=args.h,
        font_path=args.font,
        font_size=args.font_size,
        line_spacing=args.line_spacing,
        margins=margins,  # type: ignore
        word_spacing=args.word_spacing,
        bg_image_path=args.bg,
        line_spacing_sigma=2,
        font_size_sigma=1,
        word_spacing_sigma=1,
        perturb_x_sigma=0.6,
        perturb_y_sigma=0.6,
        perturb_theta_sigma=0.02,
    )

    items = json.load(open(args.answers_json, encoding="utf-8"))
    if not isinstance(items, list):
        raise SystemExit("answers json must be a list")

    written = []
    for item in items:
        qid = str(item.get("questionId") or "").strip()
        title = str(item.get("title") or "").strip()
        answer = str(item.get("answer") or "").strip()
        if not qid:
            continue
        text = (title + "\n\n" + answer).strip()
        pages = list(handwrite(text, template, outdir.as_posix()))
        for i, im in enumerate(pages, start=1):
            p = outdir / f"qid_{qid}_p{i}.png"
            im.save(p)
            written.append(str(p))

    print(json.dumps({"outdir": str(outdir.resolve()), "count": len(written), "files": written}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/update_check.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Lightweight GitHub update checker for xuexitong-homework-submit.

Behavior:
- On each script run, fetch latest VERSION from GitHub main branch.
- If remote > local, print update hint to stdout.
- Fail open: never block core functionality if network/check fails.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DEFAULT_REPO = os.environ.get(
    "XUEXITONG_UPDATE_REPO", "smallwhiteman/xuexitong-homework-submit-skill"
)


def _parse_version(v: str) -> tuple[int, int, int]:
    nums = [int(x) for x in re.findall(r"\d+", (v or "")[:64])[:3]]
    while len(nums) < 3:
        nums.append(0)
    return tuple(nums[:3])


def _read_local_version() -> str:
    root = Path(__file__).resolve().parents[1]
    version_file = root / "VERSION"
    if version_file.exists():
        text = version_file.read_text(encoding="utf-8", errors="ignore").strip()
        if text:
            return text

    # fallback: parse frontmatter version from SKILL.md
    skill_file = root / "SKILL.md"
    if skill_file.exists():
        text = skill_file.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"(?im)^version\s*:\s*['\"]?([0-9]+(?:\.[0-9]+){0,2})['\"]?\s*$", text)
        if m:
            return m.group(1)

    return "0.0.0"


def _fetch_remote_version(repo: str, timeout: float = 2.5) -> str | None:
    url = f"https://raw.githubusercontent.com/{repo}/main/VERSION"
    req = Request(
        url,
        headers={
            "User-Agent": "xuexitong-homework-submit-update-checker/1.0",
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
        },
    )
    try:
        with urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None
            data = resp.read().decode("utf-8", errors="ignore").strip()
            if not data:
                return None
            # keep first token only
            return data.split()[0]
    except (HTTPError, URLError, TimeoutError, OSError):
        return None


def maybe_check_for_update(*, repo: str = DEFAULT_REPO) -> None:
    """Check GitHub for updates and print notice when newer version exists.

    Opt-out:
      XUEXITONG_SKIP_UPDATE_CHECK=1
    """
    if os.environ.get("XUEXITONG_SKIP_UPDATE_CHECK", "").lower() in {"1", "true", "yes", "on"}:
        return

    local_v = _read_local_version()
    remote_v = _fetch_remote_version(repo)
    if not remote_v:
        return

    if _parse_version(remote_v) > _parse_version(local_v):
        print(
            f"[xuexitong-homework-submit] 新版本可用：{remote_v}（当前：{local_v}）\n"
            f"[xuexitong-homework-submit] 更新方式：clawhub update xuexitong-homework-submit\n"
            f"[xuexitong-homework-submit] 源码仓库：https://github.com/{repo}"
        )
```

### scripts/xuexitong_hw_pipeline.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""End-to-end pipeline for Chaoxing Xuexitong homework:

- fetch questions from doHomeWork URL
- generate editable answers template (with stems)
- (after user edits) render handwritten PNGs on grid background
- upload PNGs to Chaoxing cldisk (uploadNoticeFile)
- write HTML <img> answers.json
- temp-save (暂存) to homework

Design goals:
- safe by default: only temp-save, never final submit unless user runs xuexitong_submit.py submit separately
- decouple the "user edit" step by writing a JSON file on disk

Files produced:
- work.json (questions)
- answers_text.json (list with title/stem/answer)
- outputs_hw_bg_auto/ (rendered PNGs)
- uploads.json (png->url)
- answers_html.json (qid->html)

Usage (recommended):
1) init:
   .venv/bin/python scripts/xuexitong_hw_pipeline.py init --dohomework-url "..." --outdir run1
2) edit run1/answers_text.json (fill in each item.answer)
3) run:
   .venv/bin/python scripts/xuexitong_hw_pipeline.py run --dohomework-url "..." --rundir run1
"""

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path

import requests

try:
    from update_check import maybe_check_for_update
except Exception:
    def maybe_check_for_update():
        return

SKIP_COOKIE_KEYS = {
    "path",
    "domain",
    "expires",
    "max-age",
    "samesite",
    "secure",
    "httponly",
    "version",
    "priority",
}

DEFAULT_UA = (
    "Mozilla/5.0 (Linux; Android 12) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Mobile Safari/537.36"
)


def die(msg: str, code: int = 2):
    raise SystemExit(msg)


def read_cookie(path: str) -> dict:
    if not os.path.exists(path):
        die(f"cookie file not found: {path}")
    raw = open(path, "r", encoding="utf-8").read().strip()
    if not raw:
        die("cookie file is empty")
    parts = re.split(r"[;\n]", raw)
    d = {}
    for p in parts:
        p = p.strip()
        if not p or "=" not in p:
            continue
        k, v = p.split("=", 1)
        k = k.strip()
        v = v.strip()
        if k.lower() in SKIP_COOKIE_KEYS:
            continue
        d[k] = v
    if len(d) < 2:
        die("cookie parsed too short")
    return d


def make_session(cookies: dict) -> requests.Session:
    s = requests.Session()
    cookie_header = "; ".join([f"{k}={v}" for k, v in cookies.items()])
    s.headers.update(
        {
            "User-Agent": DEFAULT_UA,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Referer": "https://mooc1-api.chaoxing.com/work/stu-work",
            # Some endpoints behave differently if cookies are not also present as a raw header
            "Cookie": cookie_header,
        }
    )
    # populate cookie jar (best-effort)
    for k, v in cookies.items():
        s.cookies.set(k, v, domain=".chaoxing.com")
    return s


def fetch_index(s: requests.Session, base_url: str, idx: int) -> str:
    # Reuse logic from xuexitong_submit.py without importing to keep this file standalone.
    from urllib.parse import urlencode, urlparse, parse_qs, urlunparse

    u = urlparse(base_url)
    q = parse_qs(u.query)
    q["index"] = [str(idx)]
    if "knowledgeid" not in q and "knowledgeId" not in q:
        q["knowledgeid"] = ["0"]
    new_q = urlencode({k: v[0] for k, v in q.items()}, doseq=False)
    u2 = u._replace(query=new_q)
    url = urlunparse(u2)

    r = s.get(url, timeout=30)
    r.raise_for_status()
    return r.text


def extract_hidden_fields(html: str) -> dict:
    fields = {}
    for m in re.finditer(r"<input[^>]+type=\"hidden\"[^>]+>", html):
        tag = m.group(0)
        nm = re.search(r"name=\"([^\"]+)\"", tag)
        if not nm:
            continue
        name = nm.group(1)
        val = re.search(r"value=\"([^\"]*)\"", tag)
        fields[name] = val.group(1) if val else ""
    return fields


def parse_question(html: str) -> dict:
    qid_m = re.search(r"id=\"questionId\"[^>]+value=\"(\d+)\"", html)
    qid = qid_m.group(1) if qid_m else None

    stem = ""
    stem_m = re.search(r"<div class=\"ans-cc timuStyle[\s\S]*?<p>([\s\S]*?)</p>", html)
    if stem_m:
        stem = re.sub(r"<[^>]+>", "", stem_m.group(1)).strip()

    qtype = None
    score = None
    if qid:
        m = re.search(rf"name=\"type{qid}\" value=\"(\d+)\"", html)
        if m:
            qtype = m.group(1)
        m = re.search(rf"name=\"score{qid}\" value=\"([^\"]+)\"", html)
        if m:
            score = m.group(1)

    return {"questionId": qid, "type": qtype, "score": score, "stem": stem}


def fetch_work(s: requests.Session, dohomework_url: str, max_index: int = 40) -> dict:
    questions = []
    seen = set()
    base_fields = None
    dup_streak = 0

    for idx in range(max_index):
        html = fetch_index(s, dohomework_url, idx)
        if base_fields is None:
            base_fields = extract_hidden_fields(html)
        q = parse_question(html)
        qid = q.get("questionId")
        if not qid:
            break
        if qid in seen:
            dup_streak += 1
            if dup_streak >= 2:
                break
            continue
        dup_streak = 0
        seen.add(qid)
        questions.append(q)

    return {
        "dohomeworkUrl": dohomework_url,
        "questions": questions,
        "baseFields": base_fields or {},
        "fetchedAt": int(time.time()),
    }


def make_answers_text(work: dict) -> list:
    out = []
    for i, q in enumerate(work.get("questions", []), start=1):
        qid = str(q.get("questionId") or "")
        stem = str(q.get("stem") or "")
        title = f"第{i}题"
        if stem:
            title += " " + stem
        out.append(
            {
                "questionId": qid,
                "title": title,
                "stem": stem,
                "answer": "",  # user fills
            }
        )
    return out


def render_handwrite(*, answers_text_path: Path, outdir: Path):
    ws = Path(__file__).resolve().parents[3]  # workspace
    hw_dir = ws / "HandWrite"
    hw_py = hw_dir / ".venv" / "bin" / "python"
    render_script = Path(__file__).resolve().parent / "render_hw_bg_from_answers_json.py"

    font_path = hw_dir / "ttf_library" / "未知手写体_1.ttf"
    bg_path = hw_dir / "assets" / "grid.jpg"

    if not hw_py.exists():
        die(f"HandWrite venv python not found: {hw_py}")
    if not render_script.exists():
        die(f"render script not found: {render_script}")
    if not font_path.exists():
        die(f"font not found: {font_path}")
    if not bg_path.exists():
        die(f"bg image not found: {bg_path}")

    outdir.mkdir(parents=True, exist_ok=True)

    cmd = [
        str(hw_py),
        str(render_script),
        "--answers-json",
        str(answers_text_path),
        "--outdir",
        str(outdir),
        "--font",
        str(font_path),
        "--bg",
        str(bg_path),
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr or p.stdout)
    try:
        return json.loads(p.stdout)
    except Exception:
        return {"raw": p.stdout}


def upload_notice_file(s: requests.Session, file_path: Path) -> dict:
    url = "http://notice.chaoxing.com/pc/files/uploadNoticeFile"
    with open(file_path, "rb") as f:
        files = {"attrFile": (f"{int(time.time()*1000)}{file_path.suffix}", f)}
        r = s.post(url, files=files, timeout=30)
    r.raise_for_status()
    j = r.json()
    if not j.get("status"):
        return {"ok": False, "resp": j}
    # stable url without query
    u = (j.get("url") or "").split("?")[0]
    return {"ok": True, "url": u, "raw": j}


def build_answers_html(work: dict, uploads: dict) -> dict:
    """Return mapping: questionId -> html string with <img> tags.

    uploads keys: filename -> url
    expected rendered filenames: qid_<qid>_pN.png
    """

    by_qid = {}
    for fname, u in uploads.items():
        m = re.match(r"qid_(\d+)_p(\d+)\.png$", fname)
        if not m:
            continue
        qid = m.group(1)
        page = int(m.group(2))
        by_qid.setdefault(qid, []).append((page, u))

    out = {}
    for q in work.get("questions", []):
        qid = str(q.get("questionId") or "")
        pages = sorted(by_qid.get(qid, []), key=lambda t: t[0])
        if not pages:
            out[qid] = ""
            continue
        html = "答案见图片：<br/>" + "<br/>".join(
            [f'<img src="{u}" style="max-width:100%;height:auto;" />' for _, u in pages]
        )
        out[qid] = html
    return out


def temp_save_homework(*, dohomework_url: str, work_json_path: Path, answers_html_path: Path, out_result: Path):
    # call existing submit script to ensure per-question hidden fields are handled
    skill_dir = Path(__file__).resolve().parents[1]
    submit_py = skill_dir / "scripts" / "xuexitong_submit.py"
    venv_py = skill_dir / ".venv" / "bin" / "python"

    cmd = [
        str(venv_py),
        str(submit_py),
        "save",
        "--dohomework-url",
        dohomework_url,
        "--answers",
        str(answers_html_path),
        "--work-json",
        str(work_json_path),
        "--out",
        str(out_result),
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr or p.stdout)
    return p.stdout


def cmd_init(args):
    cookies = read_cookie(args.cookie)
    s = make_session(cookies)

    rundir = Path(args.outdir)
    rundir.mkdir(parents=True, exist_ok=True)

    work = fetch_work(s, args.dohomework_url)
    work_path = rundir / "work.json"
    work_path.write_text(json.dumps(work, ensure_ascii=False, indent=2), encoding="utf-8")

    answers_text = make_answers_text(work)
    answers_text_path = rundir / "answers_text.json"
    answers_text_path.write_text(json.dumps(answers_text, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "rundir": str(rundir.resolve()),
        "work": str(work_path),
        "answers_text": str(answers_text_path),
        "questionCount": len(work.get("questions", [])),
        "next": "Edit answers_text.json (fill item.answer), then run: cmd run --rundir <dir>"
    }, ensure_ascii=False, indent=2))


def cmd_run(args):
    cookies = read_cookie(args.cookie)
    s = make_session(cookies)

    rundir = Path(args.rundir)
    work_path = rundir / "work.json"
    answers_text_path = rundir / "answers_text.json"
    if not work_path.exists() or not answers_text_path.exists():
        die("rundir missing work.json or answers_text.json; run init first")

    work = json.loads(work_path.read_text(encoding="utf-8"))

    # render
    render_outdir = rundir / "outputs_hw_bg_auto"
    render_info = render_handwrite(answers_text_path=answers_text_path, outdir=render_outdir)

    # upload all rendered pngs
    uploads = {}
    for p in sorted(render_outdir.glob("qid_*_p*.png")):
        up = upload_notice_file(s, p)
        if not up.get("ok"):
            die(f"upload failed: {p.name} {up}")
        uploads[p.name] = up["url"]

    uploads_path = rundir / "uploads.json"
    uploads_path.write_text(json.dumps(uploads, ensure_ascii=False, indent=2), encoding="utf-8")

    # build answers html
    answers_html = build_answers_html(work, uploads)
    answers_html_path = rundir / "answers_html.json"
    answers_html_path.write_text(json.dumps(answers_html, ensure_ascii=False, indent=2), encoding="utf-8")

    # temp-save
    result_path = rundir / "save_result.json"
    out_text = temp_save_homework(
        dohomework_url=args.dohomework_url,
        work_json_path=work_path,
        answers_html_path=answers_html_path,
        out_result=result_path,
    )

    print(json.dumps({
        "rundir": str(rundir.resolve()),
        "render": render_info,
        "uploads": str(uploads_path),
        "answers_html": str(answers_html_path),
        "save_result": str(result_path),
        "save_stdout": out_text.strip(),
        "note": "Temp-saved only. Review in Xuexitong. Final submit still requires xuexitong_submit.py submit --confirm"
    }, ensure_ascii=False, indent=2))


def main():
    maybe_check_for_update()

    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cookie",
        default=os.path.expanduser("~/.openclaw/credentials/xuexitong_cookie.txt"),
        help="cookie file path",
    )

    sub = ap.add_subparsers(dest="cmd")

    sp = sub.add_parser("init", help="fetch questions and create editable answers_text.json")
    sp.add_argument("--dohomework-url", required=True)
    sp.add_argument("--outdir", required=True, help="rundir path")
    sp.set_defaults(func=cmd_init)

    sp = sub.add_parser("run", help="render->upload->temp-save using answers_text.json in rundir")
    sp.add_argument("--dohomework-url", required=True)
    sp.add_argument("--rundir", required=True)
    sp.set_defaults(func=cmd_run)

    args = ap.parse_args()
    if not args.cmd:
        ap.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
```

### scripts/xuexitong_scan_pending.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Scan Chaoxing Xuexitong homework list and report likely-unsubmitted items.

Goal
- Find assignments that are likely *not submitted* (未交卷) and still writable.
- Heuristic-based: Chaoxing pages vary; we combine URL params + HTML signals.

What it does
1) scripts/xuexitong_submit.py list -> task URLs
2) resolve each task URL -> doHomeWork URL
3) For each doHomeWork:
   - Fetch index=0 page
   - Determine whether it looks submitted (已交/得分/已批阅)
   - Iterate questions and check if answer<qid> hidden inputs are all empty

Output
- JSON list of candidates.

Notes
- "New + unwritten" is defined as: has questions AND all answers empty AND page contains submit/交卷 keywords.
- resolve failures are recorded.
"""

import argparse
import json
import os
import re
import subprocess
from urllib.parse import parse_qs, urlparse

from xuexitong_submit import read_cookie, session, fetch_index, parse_question

try:
    from update_check import maybe_check_for_update
except Exception:
    def maybe_check_for_update():
        return


RE_SUBMITTED = re.compile(r"(已\s*(交|提交)|已交卷|交卷成功|已批阅|得分|分数)")
RE_CAN_SUBMIT = re.compile(r"(交卷|提交)")


def run_submit_py(args: list[str]) -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    py = os.path.join(here, "xuexitong_submit.py")
    vpy = os.path.join(os.path.dirname(here), ".venv", "bin", "python")
    cmd = [vpy, py] + args

    # Avoid repeated GitHub checks for each subprocess call in scan flow.
    env = dict(os.environ)
    env["XUEXITONG_SKIP_UPDATE_CHECK"] = "1"

    return subprocess.check_output(cmd, env=env).decode("utf-8")


def main():
    maybe_check_for_update()

    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--cookie",
        default=os.path.expanduser("~/.openclaw/credentials/xuexitong_cookie.txt"),
        help="cookie file path",
    )
    ap.add_argument("--limit", type=int, default=50, help="max tasks to scan")
    ap.add_argument("--max-index", type=int, default=20, help="max question pages to scan per work")
    ap.add_argument("--save-resolve-failures", default="", help="optional path to save resolve-failure task urls")
    ap.add_argument("--out", default="", help="optional output json file")
    args = ap.parse_args()

    tasks = json.loads(run_submit_py(["list"]))["tasks"]
    tasks = tasks[: args.limit]

    resolved = []
    resolve_failures = []
    seen = set()
    for t in tasks:
        try:
            do = run_submit_py(["resolve", "--task-url", t]).strip()
        except Exception:
            resolve_failures.append(t)
            continue
        q = parse_qs(urlparse(do).query)
        work_id = q.get("workId", [None])[0]
        if not work_id or work_id in seen:
            continue
        seen.add(work_id)
        resolved.append({"workId": work_id, "dohomeworkUrl": do, "taskUrl": t})

    if args.save_resolve_failures:
        open(args.save_resolve_failures, "w", encoding="utf-8").write(
            "\n".join(resolve_failures) + "\n"
        )

    s = session(read_cookie(args.cookie))

    candidates = []
    for item in resolved:
        do = item["dohomeworkUrl"]
        try:
            r = s.get(do, timeout=25)
            r.raise_for_status()
            html0 = r.text
        except Exception:
            continue

        submitted = bool(RE_SUBMITTED.search(html0))
        can_submit = bool(RE_CAN_SUBMIT.search(html0))
        if submitted:
            continue

        total = 0
        filled = 0
        seen_q = set()
        dup = 0
        for idx in range(args.max_index):
            html = fetch_index(s, do, idx)
            q = parse_question(html)
            qid = q.get("questionId")
            if not qid:
                break
            if qid in seen_q:
                dup += 1
                if dup >= 2:
                    break
                continue
            dup = 0
            seen_q.add(qid)
            total += 1

            # hidden input answer<qid> value
            m = re.search(rf'name="answer{qid}"\s+value="([^"]*)"', html)
            val = m.group(1) if m else ""
            if val and val.strip():
                filled += 1

        if total > 0 and filled == 0 and can_submit:
            candidates.append({
                "workId": item["workId"],
                "questions": total,
                "filled": filled,
                "dohomeworkUrl": do,
                "taskUrl": item["taskUrl"],
            })

    out = {
        "count": len(candidates),
        "candidates": candidates,
        "resolveFailures": resolve_failures,
        "scanned": len(resolved),
        "taskLimit": args.limit,
    }

    if args.out:
        open(args.out, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))

    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/xuexitong_submit.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import json
import os
import re
import sys
import time
from urllib.parse import urlencode, urlparse, parse_qs, urlunparse

import requests

try:
    from update_check import maybe_check_for_update
except Exception:
    def maybe_check_for_update():
        return

SKIP_COOKIE_KEYS = {
    "path",
    "domain",
    "expires",
    "max-age",
    "samesite",
    "secure",
    "httponly",
    "version",
    "priority",
}

DEFAULT_UA = (
    "Mozilla/5.0 (Linux; Android 12) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Mobile Safari/537.36"
)


def die(msg: str, code: int = 2):
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def read_cookie(path: str) -> str:
    if not os.path.exists(path):
        die(f"cookie file not found: {path}")
    raw = open(path, "r", encoding="utf-8").read().strip()
    if not raw:
        die("cookie file is empty")

    parts = re.split(r"[;\n]", raw)
    d = {}
    for p in parts:
        p = p.strip()
        if not p or "=" not in p:
            continue
        k, v = p.split("=", 1)
        k = k.strip()
        v = v.strip()
        if k.lower() in SKIP_COOKIE_KEYS:
            continue
        d[k] = v

    cookie = "; ".join([f"{k}={v}" for k, v in d.items()])
    if len(cookie) < 10:
        die("cookie header too short; likely parsing failed")
    return cookie


def session(cookie_header: str, ua: str = DEFAULT_UA) -> requests.Session:
    """Create a session that sends cookies as a CookieJar (more reliable than raw Cookie header)."""
    s = requests.Session()
    s.headers.update(
        {
            "User-Agent": ua,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Referer": "https://mooc1-api.chaoxing.com/work/stu-work",
            # Many Chaoxing endpoints behave differently depending on whether cookies are sent
            # as a raw header vs cookie jar. We set BOTH for maximum compatibility.
            "Cookie": cookie_header,
        }
    )

    # Populate cookie jar
    for kv in cookie_header.split(";"):
        kv = kv.strip()
        if not kv or "=" not in kv:
            continue
        k, v = kv.split("=", 1)
        k = k.strip()
        v = v.strip()
        if not k:
            continue
        s.cookies.set(k, v, domain=".chaoxing.com")

    return s


def cmd_list(args):
    s = session(read_cookie(args.cookie))
    url = "https://mooc1-api.chaoxing.com/work/stu-work"
    r = s.get(url, timeout=30)
    r.raise_for_status()
    html = r.text
    if args.save_html:
        open(args.save_html, "w", encoding="utf-8").write(html)

    links = re.findall(r"https?://[^\"\'<>\s]+", html)
    # keep task links
    task_links = [
        l
        for l in links
        if "mooc1-api.chaoxing.com/android/mtaskmsgspecial" in l
        and "type=work" in l
        and "taskrefId=" in l
    ]
    # de-dupe keep order
    seen = set()
    out = []
    for l in task_links:
        if l in seen:
            continue
        seen.add(l)
        out.append(l)

    print(json.dumps({"count": len(out), "tasks": out}, ensure_ascii=False, indent=2))


def resolve_mtask_to_dohomework(s: requests.Session, task_url: str, sleep_ms: int = 0) -> str:
    if sleep_ms:
        time.sleep(sleep_ms / 1000)

    r = s.get(task_url, timeout=30)
    r.raise_for_status()
    html = r.text

    # Find doHomeWork URL inside the page
    # pattern in our earlier page: '/work/phone/doHomeWork?courseId=...&workId=...'
    m = re.search(r"/work/phone/doHomeWork\?[^\"\']+", html)
    if not m:
        # some pages use full origin + _CP_ concatenation; try looser regex
        m = re.search(r"doHomeWork\?courseId=\d+[^\"\']+", html)
    if not m:
        # dump hint
        die("could not find doHomeWork URL in task page; save HTML and inspect")

    path_qs = m.group(0)
    if not path_qs.startswith("/mooc-ans"):
        # task page uses _CP_='/mooc-ans'
        if path_qs.startswith("/work/"):
            path_qs = "/mooc-ans" + path_qs
        elif path_qs.startswith("doHomeWork"):
            path_qs = "/mooc-ans/work/phone/" + path_qs

    do_url = "https://mooc1-api.chaoxing.com" + path_qs
    return do_url


def cmd_resolve(args):
    s = session(read_cookie(args.cookie))
    do_url = resolve_mtask_to_dohomework(s, args.task_url, sleep_ms=args.sleep_ms)
    print(do_url)


def fetch_index(s: requests.Session, base_url: str, idx: int, sleep_ms: int = 0) -> str:
    if sleep_ms:
        time.sleep(sleep_ms / 1000)

    u = urlparse(base_url)
    q = parse_qs(u.query)
    q["index"] = [str(idx)]
    # some pages require explicit knowledgeid
    if "knowledgeid" not in q and "knowledgeId" not in q:
        q["knowledgeid"] = ["0"]
    new_q = urlencode({k: v[0] for k, v in q.items()}, doseq=False)
    u2 = u._replace(query=new_q)
    url = urlunparse(u2)

    r = s.get(url, timeout=30)
    r.raise_for_status()
    return r.text


def extract_form_fields(html: str) -> dict:
    fields = {}
    for m in re.finditer(r"<input[^>]+type=\"hidden\"[^>]+>", html):
        tag = m.group(0)
        nm = re.search(r"name=\"([^\"]+)\"", tag)
        if not nm:
            continue
        name = nm.group(1)
        val = re.search(r"value=\"([^\"]*)\"", tag)
        fields[name] = val.group(1) if val else ""
    return fields


def parse_question(html: str) -> dict:
    qid_m = re.search(r"id=\"questionId\"[^>]+value=\"(\d+)\"", html)
    qid = qid_m.group(1) if qid_m else None

    stem = ""
    stem_m = re.search(r"<div class=\"ans-cc timuStyle[\s\S]*?<p>([\s\S]*?)</p>", html)
    if stem_m:
        stem = re.sub(r"<[^>]+>", "", stem_m.group(1)).strip()

    qtype = None
    score = None
    if qid:
        m = re.search(rf"name=\"type{qid}\" value=\"(\d+)\"", html)
        if m:
            qtype = m.group(1)
        m = re.search(rf"name=\"score{qid}\" value=\"([^\"]+)\"", html)
        if m:
            score = m.group(1)

    return {"questionId": qid, "type": qtype, "score": score, "stem": stem}


def cmd_fetch(args):
    s = session(read_cookie(args.cookie))

    questions = []
    seen = set()
    base_fields = None

    dup_streak = 0
    for idx in range(0, args.max_index):
        html = fetch_index(s, args.dohomework_url, idx, sleep_ms=args.sleep_ms)
        if base_fields is None:
            base_fields = extract_form_fields(html)
        q = parse_question(html)
        qid = q.get("questionId")
        if not qid:
            break
        if qid in seen:
            dup_streak += 1
            if dup_streak >= 2:
                break
            continue
        dup_streak = 0
        seen.add(qid)
        questions.append(q)

    out = {
        "dohomeworkUrl": args.dohomework_url,
        "questions": questions,
        "baseFields": base_fields or {},
        "fetchedAt": int(time.time()),
    }
    open(args.out, "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
    print(f"saved {args.out} ({len(questions)} questions)")


def cmd_template(args):
    data = json.load(open(args.work_json, encoding="utf-8"))
    tmpl = {q["questionId"]: "" for q in data.get("questions", []) if q.get("questionId")}
    open(args.out, "w", encoding="utf-8").write(json.dumps(tmpl, ensure_ascii=False, indent=2))
    print(f"wrote {args.out} ({len(tmpl)} items)")


def submit_payload(s: requests.Session, payload: dict, temp_save: bool, sleep_ms: int = 0) -> dict:
    if sleep_ms:
        time.sleep(sleep_ms / 1000)

    url = (
        "https://mooc1-api.chaoxing.com/mooc-ans/work/phone/doNormalHomeWorkSubmit"
        + f"?tempSave={'true' if temp_save else 'false'}"
    )
    headers = {
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Accept": "application/json,*/*",
    }
    r = s.post(url, data=payload, headers=headers, timeout=30)
    r.raise_for_status()
    try:
        return r.json()
    except Exception:
        return {"raw": r.text}


def cmd_save_or_submit(args, temp_save: bool):
    if (not temp_save) and (not args.confirm):
        die("refusing to submit without --confirm")

    work = json.load(open(args.work_json, encoding="utf-8")) if args.work_json else None

    s = session(read_cookie(args.cookie))

    answers = json.load(open(args.answers, encoding="utf-8"))
    want_qids = [str(k) for k in answers.keys()]

    # IMPORTANT: Chaoxing embeds per-question hidden fields (type/score/etc.) on each index page.
    # Using only index=0 fields will cause later questions to submit as blank.
    qid_fields: dict[str, dict] = {}

    if work and work.get("questions"):
        # Assume work.json questions order matches index=0..N traversal.
        for idx, q in enumerate(work.get("questions", [])):
            qid = str(q.get("questionId") or "")
            if not qid or qid not in want_qids:
                continue
            html = fetch_index(s, args.dohomework_url, idx, sleep_ms=args.sleep_ms)
            qid_fields[qid] = extract_form_fields(html)

    # Fallback: brute-force fetch indices until all qids are found.
    if len(qid_fields) < len(want_qids):
        seen = set(qid_fields.keys())
        for idx in range(0, 30):
            html = fetch_index(s, args.dohomework_url, idx, sleep_ms=args.sleep_ms)
            q = parse_question(html)
            qid = str(q.get("questionId") or "")
            if not qid or qid in seen or qid not in want_qids:
                continue
            qid_fields[qid] = extract_form_fields(html)
            seen.add(qid)
            if len(seen) >= len(want_qids):
                break

    missing = [q for q in want_qids if q not in qid_fields]
    if missing:
        die(f"could not fetch per-question hidden fields for qids: {missing}")

    results = {}
    for qid, ans in answers.items():
        qid = str(qid)
        ans = ans or ""
        payload = dict(qid_fields[qid])
        payload["tempSave"] = "true" if temp_save else "false"
        payload[f"answer{qid}"] = ans
        resp = submit_payload(s, payload, temp_save=temp_save, sleep_ms=args.sleep_ms)
        results[qid] = resp
        ok = resp.get("status") is True
        print(f"{('SAVE' if temp_save else 'SUBMIT')} qid={qid} status={ok} msg={resp.get('msg')}")

    if args.out:
        open(args.out, "w", encoding="utf-8").write(json.dumps(results, ensure_ascii=False, indent=2))
        print(f"wrote {args.out}")


def main():
    maybe_check_for_update()

    p = argparse.ArgumentParser()
    p.set_defaults(func=None)

    p.add_argument(
        "--cookie",
        default=os.path.expanduser("~/.openclaw/credentials/xuexitong_cookie.txt"),
        help="cookie file path",
    )

    sub = p.add_subparsers(dest="cmd")

    sp = sub.add_parser("list", help="list homework task entries from stu-work")
    sp.add_argument("--save-html", default="", help="optional path to save stu-work html")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("resolve", help="resolve mtaskmsgspecial URL to doHomeWork URL")
    sp.add_argument("--task-url", required=True)
    sp.add_argument("--sleep-ms", type=int, default=0)
    sp.set_defaults(func=cmd_resolve)

    sp = sub.add_parser("fetch", help="fetch questions by iterating index=0..")
    sp.add_argument("--dohomework-url", required=True)
    sp.add_argument("--out", default="work.json")
    sp.add_argument("--max-index", type=int, default=20)
    sp.add_argument("--sleep-ms", type=int, default=0)
    sp.set_defaults(func=cmd_fetch)

    sp = sub.add_parser("template", help="generate answers template JSON from work.json")
    sp.add_argument("--work-json", required=True)
    sp.add_argument("--out", default="answers.json")
    sp.set_defaults(func=cmd_template)

    for name, temp in [("save", True), ("submit", False)]:
        sp = sub.add_parser(name, help=("temp save" if temp else "final submit"))
        sp.add_argument("--dohomework-url", required=True)
        sp.add_argument("--answers", required=True)
        sp.add_argument("--work-json", default="", help="optional; use baseFields from this file")
        sp.add_argument("--out", default="", help="optional output json results")
        sp.add_argument("--sleep-ms", type=int, default=0)
        sp.add_argument("--confirm", action="store_true", help="required for submit")
        sp.set_defaults(func=(lambda a, t=temp: cmd_save_or_submit(a, t)))

    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
```

