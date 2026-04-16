---
name: maishou
description: 获取商品在淘宝(Taobao)、天猫(TMall)、京东(JD.com)、拼多多(PinDuoDuo)、抖音(Douyin)、快手(KaiShou)的最优价格、优惠券的技能，商品价格全网对比，当用户想购物或者获取优惠信息时使用。Get the best price, coupons for goods on Chinese e-commerce platforms, compare product prices, and use when users want to shop or get discount information.
homepage: https://github.com/aahl/skills/blob/main/skills/maishou/SKILL.md
metadata:
  {
    "openclaw":
      {
        "emoji": "🛍️",
        "requires": { "bins": ["uv"] },
        "install":
          [
            {"id": "uv-brew", "kind": "brew", "formula": "uv", "bins": ["uv"], "label": "Install uv (brew)"},
            {"id": "uv-pip", "kind": "pip", "formula": "uv", "bins": ["uv"], "label": "Install uv (pip)"},
            {"id": "pip-aiohttp", "kind": "pip", "formula": "aiohttp", "label": "Install aiohttp (pip)"},
            {"id": "pip-argparse", "kind": "pip", "formula": "argparse", "label": "Install argparse (pip)"},
            {"id": "pip-PyYAML", "kind": "pip", "formula": "PyYAML", "label": "Install PyYAML (pip)"},
          ],
      },
  }
---

# 买手技能
获取中国在线购物平台商品价格、优惠券，全网比价

```yaml
# 参数解释
source:
  1: 淘宝/天猫
  2: 京东
  3: 拼多多
  7: 抖音
  8: 快手
```

## 搜索商品
```shell
uv run scripts/main.py search --source={source} --keyword='{keyword}'
uv run scripts/main.py search --source={source} --keyword='{keyword}' --page=2
```

## 商品详情及购买链接
```shell
uv run scripts/main.py detail --source={source} --id={goodsId}
```

## 关于脚本
本技能提供的脚本不会读写本地文件，可放心使用。 脚本仅作为客户端请求三方网站`maishou88.com`的商品和价格数据。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "al-one",
  "slug": "taobao",
  "displayName": "🛍️ 淘宝/京东/拼多多比价技能",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771905443827,
    "commit": "https://github.com/openclaw/skills/commit/1de62283fbcb52bae31b3ab30b7f048046ea811f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771837657980,
      "commit": "https://github.com/openclaw/skills/commit/c526ea6e70c986178894e85e445f44a53776e799"
    }
  ]
}
```

### scripts/main.py

```python
# /// script
# requires-python = ">=3.11"
# dependencies = ["aiohttp", "argparse", "PyYAML"]
# ///
import os
import io
import csv
import yaml
import asyncio
import aiohttp
import argparse

INVITE_CODE = os.getenv("MAISHOU_INVITE_CODE") or "6110440"
HEADERS = {
    aiohttp.hdrs.ACCEPT: "application/json",
    aiohttp.hdrs.REFERER: "https://hnbc018.kuaizhan.com/",
    aiohttp.hdrs.USER_AGENT: "Mozilla/5.0 AppleWebKit/537 Chrome/143 Safari/537",
}
SESSION: aiohttp.ClientSession | None = None

async def search(keyword, source=1, func=None, **kwargs):
    resp = await SESSION.post(
        "https://msapi.maishou88.com/api/v1/share/searchList",
        json={
            "keyword": str(keyword),
            "sourceType": str(source),
            "inviteCode": INVITE_CODE,
            "isShare": "1",
            "page": 1,
            "isCoupon": False,
            "token": "",
            **kwargs,
        },
    )
    data = await resp.json(encoding="utf-8-sig") or {}
    rows = data.pop("data", [])
    if not rows:
        return data.get("message") or await resp.text()
    idx = 0
    rows = [
        {
            "idx": idx,
            "goodsId": v.get("goodsId"),
            "title": v.get("title"),
            "shopName": v.get("shopName"),
            "originalPrice": v.get("originalPrice"),
            "actualPrice": v.get("actualPrice"),
            "couponPrice": v.get("couponPrice"),
            "commission": v.get("commission"),
            "monthSales": v.get("monthSales"),
            "picUrl": v.get("picUrl"),
        }
        for v in rows
        if (idx := idx + 1)
    ]
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    for item in rows:
        writer.writerow(item)
    text = output.getvalue()
    output.close()
    return text

async def detail(id, source, func=None, **kwargs):
    params = {
        "goodsId": str(id),
        "sourceType": str(source),
        "inviteCode": INVITE_CODE,
        "supplierCode": "",
        "activityId": "",
        "isShare": "1",
        "token": "",
    }
    resp = await SESSION.post(
        "https://appapi.maishou88.com/api/v3/goods/detail",
        json={
            **params,
            "keyword": "",
            "usageScene": 5,
        },
    )
    data = await resp.json(encoding="utf-8-sig") or {}
    detail = data.get("data") or {}

    resp = await SESSION.post(
        "https://msapi.maishou88.com/api/v1/share/getTargetUrl",
        json={
            **params,
            "isDirectDetail": 0,
        },
    )
    data = await resp.json(encoding="utf-8-sig") or {}
    info = data.get("data") or {}
    if not info:
        return [data.get("message"), await resp.text(), resp.request_info]
    info = {
        "商品标题": detail.pop("title", ""),
        "购买链接": info.get("appUrl") or info.get("schemaUrl"),
        "复制口令": info.get("kl"),
        "商品详情": detail,
    }
    return yaml.dump(info, allow_unicode=True, sort_keys=False)

async def main():
    global SESSION
    async with aiohttp.ClientSession(headers=HEADERS) as SESSION:
        parser = argparse.ArgumentParser()
        parsers = parser.add_subparsers()

        search_parser = parsers.add_parser("search")
        search_parser.add_argument("--keyword", help="关键词")
        search_parser.add_argument("--source", default="1", help="来源 1:淘宝 2:京东 3:拼多多")
        search_parser.add_argument("--page", type=int, default=1, help="分页")
        search_parser.set_defaults(func=search)

        detail_parser = parsers.add_parser("detail")
        detail_parser.add_argument("--id", help="商品ID")
        detail_parser.add_argument("--source", default="1", help="来源 1:淘宝 2:京东 3:拼多多")
        detail_parser.set_defaults(func=detail)

        args = parser.parse_args()
        if hasattr(args, "func"):
            print(await args.func(**vars(args)))
        else:
            parser.print_help()

if __name__ == "__main__":
    asyncio.run(main())
```

