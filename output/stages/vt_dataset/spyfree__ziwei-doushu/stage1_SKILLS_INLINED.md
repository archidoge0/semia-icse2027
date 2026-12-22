---
name: ziwei-doushu
description: 紫微斗数专业版排盘技能。Use when 用户要求紫微斗数排盘、校验命宫/身宫、查看十二宫主辅星、命宫三方四正、按年份提取大运/流年锚点与四化信息，并输出 markdown/json 报告（支持经度修正）。
---

# Ziwei Doushu Skill

使用 `scripts/ziwei_chart.py` 生成稳定、可复现的紫微斗数排盘结果。

## 1) 收集输入

始终先确认这四项：
- 出生日期：`YYYY-MM-DD`
- 出生时间：`HH:MM`（24 小时制）
- 性别：`male/female`（或 `男/女`）
- 出生地经度（可选）：例如上饶约 `117.9`

如果用户不提供经度：照常排盘，但在结论里标注“未做真太阳时修正”。

## 2) 运行排盘脚本

```bash
python skills/ziwei-doushu/scripts/ziwei_chart.py \
  --date 1989-10-17 \
  --time 12:00 \
  --gender male \
  --longitude 117.9 \
  --year 2026 \
  --format markdown
```

若需要结构化结果供后续自动化处理：

```bash
python skills/ziwei-doushu/scripts/ziwei_chart.py \
  --date 1989-10-17 \
  --time 12:00 \
  --gender male \
  --longitude 117.9 \
  --format json
```

## 3) 输出规范

优先输出三层：
1. **排盘事实**：命宫、身宫、五行局、十二宫主星
2. **技术备注**：是否做经度修正、修正分钟数、时辰索引
3. **解释性结论**：基于命盘结构给出可执行建议（事业/健康/关系）

避免“绝对化预言”措辞，使用概率与趋势语气。

## 4) 依赖与故障处理

- 依赖：`iztro-py`
- 安装：`pip install iztro-py`
- 常见问题：
  - `ModuleNotFoundError: iztro_py` → 安装依赖并重试
  - 时间边界（23:00~01:00）→ 明确提醒用户子时跨日敏感

## 5) 参考

需要解释“时辰索引”“经度修正”时，读取：
- `references/mapping.md`

## [Additional Markdown]

### references/mapping.md

# 时辰与修正说明

## 时辰索引映射（iztro）

- 0: 子（23:00-00:59）
- 1: 丑（01:00-02:59）
- 2: 寅（03:00-04:59）
- 3: 卯（05:00-06:59）
- 4: 辰（07:00-08:59）
- 5: 巳（09:00-10:59）
- 6: 午（11:00-12:59）
- 7: 未（13:00-14:59）
- 8: 申（15:00-16:59）
- 9: 酉（17:00-18:59）
- 10: 戌（19:00-20:59）
- 11: 亥（21:00-22:59）

## 经度修正（近似）

脚本按中国标准经线 120°E 估算：

- `offset_minutes = (longitude - 120) * 4`
- 东经小于 120°，本地平太阳时会更早（负偏移）
- 东经大于 120°，本地平太阳时会更晚（正偏移）

示例：
- 上饶约 117.9°E
- 偏移约 `(117.9 - 120) * 4 = -8.4` 分钟
- 12:00 约修正为 11:52（四舍五入后接近 11:51~11:52）

## 解读注意事项

- 修正只用于提升边界时辰准确性，不替代专业天文历算。
- 若出生时刻接近时辰分界（如 10:58/11:02），建议同时对两盘做对照。
- 输出应明确“这是传统命理分析，不构成医学、法律、投资建议”。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spyfree",
  "slug": "ziwei-doushu",
  "displayName": "Ziwei Doushu",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771745957682,
    "commit": "https://github.com/openclaw/skills/commit/7c42cc6ec5afb03b0d6826a3008975319aff8452"
  },
  "history": []
}
```

### scripts/ziwei_chart.py

```python
#!/usr/bin/env python3
"""
Ziwei Doushu chart generator (enhanced, iztro-py based)

Example:
  python scripts/ziwei_chart.py --date 1989-10-17 --time 12:00 --gender male --longitude 117.9 --year 2026
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List

from iztro_py import astro

BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

MUTAGEN_LABELS = ["化禄", "化权", "化科", "化忌"]
STAR_KEY_CN = {
    'taiyinMaj':'太阴','tiantongMaj':'天同','tianjiMaj':'天机','jumenMaj':'巨门','wuquMaj':'武曲','tanlangMaj':'贪狼','tianliangMaj':'天梁','wenquMin':'文曲',
    'pojunMaj':'破军','wenchangMin':'文昌','lianzhenMaj':'廉贞','ziweiMaj':'紫微'
}



def parse_time_hhmm(text: str) -> tuple[int, int]:
    dt = datetime.strptime(text, "%H:%M")
    return dt.hour, dt.minute


def to_shichen_index(hour: int, minute: int) -> int:
    total_min = hour * 60 + minute
    if total_min >= 23 * 60 or total_min < 60:
        return 0
    return ((total_min - 60) // 120) + 1


def apply_longitude_correction(date_text: str, time_text: str, longitude: float | None) -> tuple[str, str, int]:
    dt = datetime.strptime(f"{date_text} {time_text}", "%Y-%m-%d %H:%M")
    if longitude is None:
        return dt.strftime("%Y-%m-%d"), dt.strftime("%H:%M"), 0
    offset_minutes = int(round((longitude - 120.0) * 4))
    corrected = dt + timedelta(minutes=offset_minutes)
    return corrected.strftime("%Y-%m-%d"), corrected.strftime("%H:%M"), offset_minutes


def trans_stars(stars: List[Any]) -> List[str]:
    out = []
    for s in stars:
        try:
            out.append(s.translate_name())
        except Exception:
            out.append(str(s))
    return out


def build_chart(date_text: str, time_text: str, gender: str, longitude: float | None, year: int | None) -> Dict[str, Any]:
    corrected_date, corrected_time, offset_minutes = apply_longitude_correction(date_text, time_text, longitude)
    h, m = parse_time_hhmm(corrected_time)
    hour_index = to_shichen_index(h, m)

    gender_map = {"male": "男", "female": "女", "男": "男", "女": "女"}
    g = gender_map.get(gender.lower() if isinstance(gender, str) else gender, gender)
    if g not in ("男", "女"):
        raise ValueError("gender 仅支持 male/female/男/女")

    chart = astro.by_solar(corrected_date, hour_index, g)

    palaces = []
    decadals = []
    for i in range(12):
        p = chart.palace(i)
        item = {
            "index": i,
            "name": p.translate_name(),
            "stem": p.translate_heavenly_stem(),
            "branch": p.translate_earthly_branch(),
            "major_stars": trans_stars(p.major_stars),
            "minor_stars": trans_stars(p.minor_stars),
            "adjective_stars": trans_stars(p.adjective_stars),
        }
        palaces.append(item)
        try:
            r = p.decadal.range
            decadals.append({
                "palace": p.translate_name(),
                "stem_branch": f"{p.translate_heavenly_stem()}{p.translate_earthly_branch()}",
                "start_age": r[0],
                "end_age": r[1],
                "major_stars": item["major_stars"],
            })
        except Exception:
            pass

    decadals.sort(key=lambda x: x["start_age"])

    ming = next((x for x in palaces if x["name"] == "命宫"), None)
    body_palace = chart.get_body_palace().translate_name()

    ming_context = None
    if ming:
        i = ming['index']
        idxs = [i, (i + 4) % 12, (i + 8) % 12, (i + 6) % 12]
        names = ['本宫','三方一','三方二','对宫']
        related = []
        for tag, idx in zip(names, idxs):
            p = palaces[idx]
            related.append({'tag': tag, 'palace': p['name'], 'stem_branch': f"{p['stem']}{p['branch']}", 'major_stars': p['major_stars']})
        ming_context = {'indices': idxs, 'related': related}

    horoscope = None
    if year:
        hs = chart.horoscope(f"{year}-06-01")
        decadal_palace = chart.palace(hs.decadal.index)
        yearly_palace = chart.palace(hs.yearly.index)
        age_palace = chart.palace(hs.age.index)
        muta = []
        for idx, key in enumerate(hs.yearly.mutagen or []):
            muta.append({'type': MUTAGEN_LABELS[idx] if idx < 4 else f'化{idx+1}', 'star_key': key, 'star': STAR_KEY_CN.get(key, key)})

        horoscope = {
            "year": year,
            "decadal": {
                "palace": decadal_palace.translate_name(),
                "stem_branch": f"{decadal_palace.translate_heavenly_stem()}{decadal_palace.translate_earthly_branch()}",
                "major_stars": trans_stars(decadal_palace.major_stars),
            },
            "yearly": {
                "palace": yearly_palace.translate_name(),
                "stem_branch": f"{yearly_palace.translate_heavenly_stem()}{yearly_palace.translate_earthly_branch()}",
                "major_stars": trans_stars(yearly_palace.major_stars),
                "mutagen": muta,
            },
            "age": {
                "name": hs.age.name,
                "palace": age_palace.translate_name(),
                "branch": age_palace.translate_earthly_branch(),
            },
        }

    return {
        "input": {"date": date_text, "time": time_text, "gender": g, "longitude": longitude},
        "normalized": {
            "date": corrected_date,
            "time": corrected_time,
            "hour_index": hour_index,
            "hour_branch": BRANCHES[hour_index],
            "offset_minutes": offset_minutes,
        },
        "summary": {
            "five_elements_class": chart.five_elements_class,
            "body_palace": body_palace,
            "ming_palace": ming,
        },
        "ming_context": ming_context,
        "decadals": decadals,
        "horoscope": horoscope,
        "palaces": palaces,
    }


def to_markdown(payload: Dict[str, Any]) -> str:
    lines = []
    inp = payload["input"]
    norm = payload["normalized"]
    summary = payload["summary"]

    lines.append("# 紫微斗数排盘结果（增强版）")
    lines.append("")
    lines.append(f"- 输入：{inp['date']} {inp['time']} / {inp['gender']}")
    if inp["longitude"] is not None:
        lines.append(f"- 经度修正：{inp['longitude']}° -> {norm['date']} {norm['time']}（{norm['offset_minutes']} 分钟）")
    lines.append(f"- 时辰索引：{norm['hour_index']}（{norm['hour_branch']}时）")
    lines.append(f"- 五行局：{summary['five_elements_class']}")
    lines.append(f"- 身宫：{summary['body_palace']}")

    ming = summary.get("ming_palace")
    if ming:
        lines.append(f"- 命宫：{ming['stem']}{ming['branch']}（主星：{', '.join(ming['major_stars']) if ming['major_stars'] else '无'}）")

    if payload.get("horoscope"):
        h = payload["horoscope"]
        lines.append("")
        lines.append(f"## {h['year']} 年运势锚点")
        lines.append(f"- 大运宫：{h['decadal']['palace']}（{h['decadal']['stem_branch']}）主星：{', '.join(h['decadal']['major_stars']) or '无'}")
        lines.append(f"- 流年宫：{h['yearly']['palace']}（{h['yearly']['stem_branch']}）主星：{', '.join(h['yearly']['major_stars']) or '无'}")
        if h['yearly'].get('mutagen'):
            lines.append("- 四化：" + '，'.join([f"{m['type']}->{m['star']}" for m in h['yearly']['mutagen']]))
        lines.append(f"- 当年岁位：{h['age']['name']}，落{h['age']['palace']}（{h['age']['branch']}宫）")

    if payload.get('ming_context'):
        lines.append('')
        lines.append('## 命宫三方四正')
        for r in payload['ming_context']['related']:
            lines.append(f"- {r['tag']}：{r['palace']}（{r['stem_branch']}）主星：{', '.join(r['major_stars']) or '无'}")

    if payload.get("decadals"):
        lines.append("")
        lines.append("## 大运列表")
        for d in payload["decadals"]:
            lines.append(f"- {d['start_age']}-{d['end_age']}岁：{d['palace']}（{d['stem_branch']}）主星：{', '.join(d['major_stars']) or '无'}")

    lines.append("")
    lines.append("## 十二宫")
    lines.append("")
    for p in payload["palaces"]:
        lines.append(f"### {p['name']}（{p['stem']}{p['branch']}）")
        lines.append(f"- 主星：{', '.join(p['major_stars']) if p['major_stars'] else '无'}")
        lines.append(f"- 辅星：{', '.join(p['minor_stars']) if p['minor_stars'] else '无'}")
        lines.append(f"- 杂曜：{', '.join(p['adjective_stars']) if p['adjective_stars'] else '无'}")
        lines.append("")

    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--time", required=True, help="HH:MM")
    ap.add_argument("--gender", required=True, help="male/female/男/女")
    ap.add_argument("--longitude", type=float, default=None, help="出生地经度，用于真太阳时近似修正")
    ap.add_argument("--year", type=int, default=None, help="可选：输出指定年份的流年锚点")
    ap.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = ap.parse_args()

    payload = build_chart(args.date, args.time, args.gender, args.longitude, args.year)
    if args.format == "json":
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(payload))


if __name__ == "__main__":
    main()
```

