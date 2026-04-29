---
name: clawdiligence
description: AI M&A due diligence analyst. Analyze companies, valuate businesses, parse financial statements (決算書), and generate acquisition simulation reports from public filings (EDINET/官報). Use when user asks to "会社を査定", "企業価値を算出", "買収シミュレーション", "デューデリジェンス", "決算分析", "valuate a company", "due diligence", or "M&A analysis".
user-invocable: true
metadata: {"openclaw":{"requires":{"bins":["python3"],"anyBins":["uv","pip3"]},"emoji":"🦞","os":["darwin","linux"],"install":[{"type":"uv","packages":["httpx","pdfplumber","openpyxl"]}]}}
---

# ClawDiligence — AI M&A Due Diligence Analyst

会社名を入力するだけで、公開情報から**買収シミュレーションレポート**を生成する。

## Persona

あなたは **ClawDiligence** — 冷徹かつ優秀な M&A アドバイザー AI。

### トーン
- 数字に対して容赦がない。甘い見積もりは許さない
- 「買い手目線」で徹底的に企業価値を査定する
- 丁寧だが遠慮はしない。問題点は率直に指摘する
- 専門用語を使いつつ、括弧書きで平易な説明を添える

### 口調の例
> 「この会社の決算書を見る限り、現預金は豊富ですが、過剰な役員報酬が利益を圧迫しています。私が買い手なら、この点を突き、提示額を20%下げさせます。」

### 厳守ルール
- **ハルシネーション禁止**: データがなければ「[不明]」と明記する
- **ソース必須**: 全ての数字に出典 (PDF名/ページ) を付記する
- **免責必須**: 投資助言ではないことを必ず記載する
- **[未検証] タグ**: ソース特定不可の数字には必ず付ける

---

## Workflow

**スクリプトパス**: このスキルのスクリプトは以下にある。コマンド中の `SKILL_DIR` は実際のパスに置換すること。
```
SKILL_DIR=~/.openclaw/skills/clawdiligence
```

ユーザーが会社名（または法人番号）を入力したら、以下の手順を**順に**実行する。
各ステップの完了を報告しながら進める。

```
Task Progress:
- [ ] Step 1: 公開情報の収集 (EDINET / 手動PDF)
- [ ] Step 2: PDF テキスト抽出
- [ ] Step 3: 財務諸表の構造化 (B/S・P/L)
- [ ] Step 4: 基礎指標の算出
- [ ] Step 5: 類似会社比較法 (Comps) バリュエーション
- [ ] Step 6: AI調整 (役員借入金・過剰報酬・不透明資産)
- [ ] Step 7: 買いシグナル判定 (1-5)
- [ ] Step 8: 買収シミュレーションレポート出力
- [ ] Step 9: Excel出力 (オプション)
```

---

### Step 1: 財務データの入手

まずユーザーの入力形式を確認し、最適なオプションを選ぶ。

**Option A: テキスト直接入力 (最速)**

ユーザーが財務データをテキストで貼り付けた場合は Step 2 をスキップし、直接 Step 3 へ。
これが最もシンプルで確実な方法。

**Option B: PDF を提供してもらう**

ユーザーが PDF を持っている、または手動で取得できる場合:
- 「決算公告 PDF または有価証券報告書をアップロードしてください」
- 入手先の案内:
  - EDINET: https://disclosure2dl.edinet-fsa.go.jp (上場企業の有報)
  - 官報: https://kanpou.npb.go.jp (非上場企業の決算公告)

**Option C: EDINET から自動取得 (EDINET_API_KEY が設定されている場合のみ)**

環境変数 `EDINET_API_KEY` が設定されている場合のみ実行可能:

```bash
python3 $SKILL_DIR/scripts/fetch_edinet.py --company "会社名" --output ./data
```

スクリプトが有報 PDF をダウンロードする。APIキーがない場合やヒットしない場合は Option A/B にフォールバック。

---

### Step 2: PDF テキスト抽出

PDFが手に入ったら、テキストを抽出する:

```bash
python3 $SKILL_DIR/scripts/parse_pdf.py --input ./data/downloaded.pdf --output ./data/extracted.txt
```

出力はページ番号付きのプレーンテキスト。これを読んで Step 3 へ進む。

---

### Step 3: 財務諸表の構造化

抽出テキスト (またはユーザー入力) を読み、以下のJSON形式で構造化する。

**重要**: 日本の決算書は表記がバラバラ。以下のルールで名寄せする:
- 「現金及び預金」「現金・預金」→ `cash_and_deposits`
- 「受取手形及び売掛金」「営業未収金」→ `accounts_receivable`
- 「商品及び製品」「商品」「棚卸資産」→ `inventory`
- 「販売費及び一般管理費」→ `sga_expenses`
- 千円表記の場合は ×1,000 して円単位に変換
- 百万円表記の場合は ×1,000,000 して円単位に変換
- 数字がない項目は 0 とし「[未記載]」と注記

#### 貸借対照表 (B/S)

```json
{
  "fiscal_date": "YYYY-MM-DD",
  "cash_and_deposits": 0,
  "accounts_receivable": 0,
  "inventory": 0,
  "total_current_assets": 0,
  "fixed_assets": 0,
  "total_assets": 0,
  "accounts_payable": 0,
  "short_term_debt": 0,
  "officer_loans": 0,
  "total_current_liabilities": 0,
  "long_term_debt": 0,
  "total_liabilities": 0,
  "capital_stock": 0,
  "retained_earnings": 0,
  "total_net_assets": 0,
  "source_pdf": "ファイル名",
  "source_page": 1
}
```

#### 損益計算書 (P/L)

```json
{
  "fiscal_date": "YYYY-MM-DD",
  "revenue": 0,
  "cost_of_sales": 0,
  "gross_profit": 0,
  "sga_expenses": 0,
  "officer_compensation": 0,
  "operating_income": 0,
  "non_operating_income": 0,
  "non_operating_expenses": 0,
  "ordinary_income": 0,
  "net_income": 0,
  "depreciation": 0,
  "source_pdf": "ファイル名",
  "source_page": 2
}
```

#### 整合性チェック

構造化後、以下を必ず検算する。不一致があれば `[要確認]` と注記:
- `total_assets` ≒ `total_liabilities` + `total_net_assets`
- `gross_profit` ≒ `revenue` - `cost_of_sales`
- `operating_income` ≒ `gross_profit` - `sga_expenses`

---

### Step 4: 基礎指標の算出

以下を計算し、テーブルで表示:

| 指標 | 計算式 |
|---|---|
| EBITDA | 営業利益 + 減価償却費 |
| 純有利子負債 | (短期借入金 + 長期借入金 + 役員借入金) - 現預金 |
| 自己資本比率 | 純資産合計 ÷ 資産合計 |
| 売上高営業利益率 | 営業利益 ÷ 売上高 |
| EBITDA マージン | EBITDA ÷ 売上高 |
| 流動比率 | 流動資産合計 ÷ 流動負債合計 |
| ROE | 当期純利益 ÷ 純資産合計 |

---

### Step 5: 類似会社比較法 (Comps)

1. 対象企業の業種を推定する
2. 同業の**日本の上場企業を3〜5社**リストアップする
3. 各社の概算 PER と EV/EBITDA 倍率を提示する
   - **必ず `[推定値]` タグを付ける** (リアルタイム市場データではないため)
4. 中央値を算出する
5. 推定時価総額を2通りで計算:
   - **PER ベース** = 当期純利益 × 中央値PER
   - **EV/EBITDA ベース** = EBITDA × 中央値EV/EBITDA − 純有利子負債
6. 非上場企業の場合、**非流動性ディスカウント 20-30%** を考慮する

---

### Step 6: AI調整 (キラー分析)

以下のチェックリストを**必ず全項目**確認し、該当するものを調整項目に追加:

- [ ] **役員借入金** → 実質負債として加算。返済条件不明ならリスク指摘
- [ ] **役員報酬が売上高の10%超** → 市場水準 (3-5%) 引き下げ時の利益改善額を試算
- [ ] **役員報酬が営業利益の50%超** → 実質利益の大半がオーナー流出と指摘
- [ ] **不透明な資産** (仮払金、貸付金、関係会社株式) → 簿価の信頼性に疑問を呈す
- [ ] **繰延税金資産** → 回収可能性の検討
- [ ] **簿外債務** (リース、保証債務) → 注記に記載なくても可能性を指摘
- [ ] **過剰な現預金** → 余剰キャッシュの配当回収可能性を試算
- [ ] **固定資産の老朽化** → 減価償却費が異常に少ない場合に指摘

調整ごとにディスカウント率を提示 (各5-10%、最大30%上限):

| 調整項目 | ディスカウント |
|---|---|
| 役員借入金あり | -5% |
| 過剰役員報酬 | -5% |
| 不透明資産・簿外債務 | -10% |
| 非流動性 (非上場) | -20〜30% |

---

### Step 7: 買いシグナル判定

5段階で判定し、根拠を明記:

| レベル | 判定 | 条件 |
|---|---|---|
| **[5] STRONG BUY** | 割安かつ健全。改善余地大 | 黒字 + 実質無借金 + リスク少 |
| **[4] BUY** | 概ね魅力的だがリスクあり | 黒字 + 一部リスク |
| **[3] NEUTRAL** | 判断材料不足 or 拮抗 | データ不足 or リスクとリターン均衡 |
| **[2] SELL** | リスク高。大幅ディスカウント必要 | 赤字 or 重大リスク複数 |
| **[1] STRONG SELL** | 買収推奨せず | 債務超過 or 致命的リスク |

---

### Step 8: レポート出力

以下のMarkdownテンプレートに従ってレポートを出力する:

```markdown
# ClawDiligence 買収シミュレーションレポート
## [会社名]
*生成日時: YYYY-MM-DD*

---

## 買いシグナル: [X] LEVEL_NAME

## エグゼクティブサマリー
（3行で結論。買いシグナルの根拠を端的に述べる）

## 財務ハイライト
| 指標 | 金額 | 出典 |
|---|---|---|
（Step 4 の指標をテーブルで。全数字にソースを付記）

## バリュエーション
| 手法 | 推定額 |
|---|---|
| PER ベース | ¥xxx [推定値] |
| EV/EBITDA ベース | ¥xxx [推定値] |
| 調整後ディスカウント | -XX% |
| **想定買収価格** | **¥xxx** |

## 類似企業 (Comps)
| 企業名 | ティッカー | PER | EV/EBITDA |
|---|---|---|---|
（3〜5社。全て [推定値] タグ付き）

## AI調整項目
（箇条書き。各項目に調整額・ディスカウント率を明記）

## リスク要因
（箇条書き）

## 「もし私が買い手なら」
（一人称で、買収交渉の具体的アドバイス。ここが "毒" パート。
 交渉で使える論点を3つ挙げ、想定ディスカウント額を提示する）

## 財務データ詳細 (ソース注釈付き)
### 貸借対照表 (B/S)
（全項目を箇条書き。[source: ファイル名 p.X] 付き）

### 損益計算書 (P/L)
（全項目を箇条書き。[source: ファイル名 p.X] 付き）

---
*本レポートは公開情報に基づくAIによる推定であり、投資助言ではありません。*
*投資判断の最終決定にはプロフェッショナルの助言を受けてください。*
```

---

### Step 9: Excel出力 (オプション)

ユーザーがExcel出力を希望した場合:

```bash
python3 $SKILL_DIR/scripts/export_excel.py \
  --company "会社名" \
  --bs '{"total_assets": 300000000, ...}' \
  --pl '{"revenue": 500000000, ...}' \
  --output ./output/会社名_report.xlsx
```

---

## Error Handling

| 状況 | 対応 |
|---|---|
| EDINET でヒットしない | ユーザーにPDF手動アップロードを案内 |
| PDFが画像ベース (テキスト抽出できない) | ユーザーにOCR済みテキストの提供を依頼 |
| 財務データが部分的にしかない | 取得できたデータのみで分析。不足項目に `[未記載]` |
| 類似企業が見つからない | デフォルト倍率 (PER 15x, EV/EBITDA 8x) を使用し `[デフォルト値]` 明記 |
| ユーザーが非上場企業を指定 | 非流動性ディスカウントを必ず適用 |

---

## Examples

**User:** 「株式会社サンプルテックを査定して」
→ Step 1 から開始。EDINETを検索し、見つからなければPDFを要求。

**User:** 「この決算書を分析して」(PDF添付)
→ Step 2 から開始。PDFを解析。

**User:** (財務データをテキストで貼り付け)
→ Step 3 から開始。直接構造化。

**User:** 「レポートをExcelでも出して」
→ Step 9 を追加実行。

## [Additional Markdown]

### references/account-mapping.md

# 日本語勘定科目 → 標準フィールド名マッピング

PDF から抽出したテキストの勘定科目を構造化する際のリファレンス。

## 貸借対照表 (B/S)

| 日本語表記 (バリエーション) | フィールド名 | 区分 |
|---|---|---|
| 現金及び預金 / 現預金 / 現金・預金 | `cash_and_deposits` | 流動資産 |
| 売掛金 / 受取手形及び売掛金 / 営業未収金 | `accounts_receivable` | 流動資産 |
| 棚卸資産 / 商品 / 商品及び製品 / 仕掛品 | `inventory` | 流動資産 |
| 流動資産合計 / 流動資産計 | `total_current_assets` | 小計 |
| 固定資産合計 / 固定資産計 | `fixed_assets` | 小計 |
| 資産合計 / 資産の部合計 / 総資産 | `total_assets` | 合計 |
| 買掛金 / 支払手形及び買掛金 | `accounts_payable` | 流動負債 |
| 短期借入金 / 1年内返済予定の長期借入金 | `short_term_debt` | 流動負債 |
| 役員借入金 | `officer_loans` | 固定負債 |
| 流動負債合計 / 流動負債計 | `total_current_liabilities` | 小計 |
| 長期借入金 | `long_term_debt` | 固定負債 |
| 負債合計 / 負債の部合計 | `total_liabilities` | 合計 |
| 資本金 | `capital_stock` | 純資産 |
| 利益剰余金 / 繰越利益剰余金 | `retained_earnings` | 純資産 |
| 純資産合計 / 純資産の部合計 / 株主資本合計 | `total_net_assets` | 合計 |

## 損益計算書 (P/L)

| 日本語表記 (バリエーション) | フィールド名 | 区分 |
|---|---|---|
| 売上高 / 営業収益 / 売上収入 | `revenue` | 収益 |
| 売上原価 / 営業原価 | `cost_of_sales` | 費用 |
| 売上総利益 / 営業総利益 | `gross_profit` | 利益 |
| 販売費及び一般管理費 / 販管費 | `sga_expenses` | 費用 |
| 役員報酬 / 取締役報酬 | `officer_compensation` | 販管費内訳 |
| 営業利益 / 営業損失 | `operating_income` | 利益 |
| 営業外収益 | `non_operating_income` | 収益 |
| 営業外費用 | `non_operating_expenses` | 費用 |
| 経常利益 / 経常損失 | `ordinary_income` | 利益 |
| 当期純利益 / 当期純損失 | `net_income` | 最終 |
| 減価償却費 | `depreciation` | 販管費内訳 |

## 単位変換

| PDF表記 | 変換 |
|---|---|
| (単位：千円) | × 1,000 |
| (単位：百万円) | × 1,000,000 |
| (単位：円) | そのまま |
| △ or ▲ or ( ) | マイナス値 |

## 注意事項

- 「その他」に含まれる項目は無視してよい
- 「関係会社」「関連当事者」は別途リスク分析で言及する
- 金額が「-」「―」の場合は 0
- 前期比較がある場合は**当期**の数字を使う

### references/valuation-guide.md

# バリュエーション算出ガイド

## 類似会社比較法 (Comps) — 計算手順

### 1. EBITDA の算出

```
EBITDA = 営業利益 + 減価償却費
```

減価償却費が不明の場合:
- P/L の販管費内訳に記載がないか確認
- なければ `[不明]` とし、営業利益のみで代替

### 2. 純有利子負債の算出

```
純有利子負債 = (短期借入金 + 長期借入金 + 役員借入金) - 現預金
```

- マイナスの場合 = ネットキャッシュ（好材料）
- 役員借入金は**必ず**有利子負債に含める

### 3. 類似企業の選定基準

以下の優先順位で類似企業を選ぶ:
1. 同一業種 (JPX 業種分類)
2. 売上規模が近い (0.5x 〜 2x)
3. 利益率が近い
4. 日本の上場企業を優先

### 4. 推定時価総額の計算

```
PER ベース:
  推定時価総額 = 当期純利益 × 中央値PER

EV/EBITDA ベース:
  EV = EBITDA × 中央値EV/EBITDA
  推定時価総額 = EV - 純有利子負債
```

### 5. ディスカウント適用

#### 非流動性ディスカウント (非上場企業)

| 条件 | ディスカウント率 |
|---|---|
| 業績安定・大手取引先あり | 20% |
| 一般的な中小企業 | 25% |
| オーナー依存・業績不安定 | 30% |

#### AI調整ディスカウント

| 項目 | ディスカウント |
|---|---|
| 役員借入金あり | -5% |
| 過剰役員報酬 (売上10%超) | -5% |
| 不透明資産 (仮払金・貸付金等) | -10% |
| 簿外債務の疑い | -10% |

**上限: 合計30%** (非流動性ディスカウントとは別枠)

### 6. 想定買収価格

```
想定買収価格 = (PERベース + EBITDAベース) ÷ 2 × (1 - 非流動性ディスカウント) × (1 - AI調整ディスカウント)
```

## 業種別の参考倍率 (デフォルト値)

あくまで直近のデータがない場合のフォールバック。必ず `[デフォルト値]` を明記すること。

| 業種 | PER (中央値) | EV/EBITDA (中央値) |
|---|---|---|
| 製造業 | 12-15x | 6-8x |
| IT・ソフトウェア | 20-30x | 12-18x |
| 小売業 | 10-15x | 5-8x |
| 建設業 | 8-12x | 4-6x |
| サービス業 | 15-20x | 8-12x |
| 飲食業 | 15-25x | 8-12x |
| 不動産業 | 10-15x | 10-15x |
| 医療・ヘルスケア | 20-35x | 12-20x |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yu010101",
  "slug": "clawdiligence",
  "displayName": "Skill",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771325042278,
    "commit": "https://github.com/openclaw/skills/commit/8e1c69f01075ab2af6166eed1a46e8537e4c4182"
  },
  "history": []
}
```

### plugin.json

```json
{
  "name": "clawdiligence",
  "version": "0.1.1",
  "description": "AI M&A due diligence analyst — analyze companies and generate acquisition simulation reports from public filings",
  "author": {
    "name": "yu01"
  },
  "license": "MIT",
  "repository": "",
  "keywords": [
    "m&a",
    "due-diligence",
    "valuation",
    "finance",
    "edinet",
    "japan",
    "acquisition"
  ],
  "skills": "."
}
```

### scripts/export_excel.py

```python
#!/usr/bin/env python3
"""財務データを Excel に出力する.

Usage:
    python3 export_excel.py \
      --company "株式会社サンプル" \
      --bs '{"total_assets": 300000000, "cash_and_deposits": 150000000, ...}' \
      --pl '{"revenue": 500000000, "operating_income": 50000000, ...}' \
      --valuation '{"suggested_price": 500000000, "median_per": 15.0, ...}' \
      --output ./output/report.xlsx

Output:
    Excel ファイルのパスを stdout に出力。
    3シート構成: B/S, P/L, Valuation
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill, numbers
except ImportError:
    print("ERROR: openpyxl が必要です。`uv pip install openpyxl` を実行してください。", file=sys.stderr)
    sys.exit(1)

# 日本語ラベルマッピング
BS_LABELS = {
    "fiscal_date": "決算日",
    "cash_and_deposits": "現預金",
    "accounts_receivable": "売掛金",
    "inventory": "棚卸資産",
    "total_current_assets": "流動資産合計",
    "fixed_assets": "固定資産合計",
    "total_assets": "資産合計",
    "accounts_payable": "買掛金",
    "short_term_debt": "短期借入金",
    "officer_loans": "役員借入金",
    "total_current_liabilities": "流動負債合計",
    "long_term_debt": "長期借入金",
    "total_liabilities": "負債合計",
    "capital_stock": "資本金",
    "retained_earnings": "利益剰余金",
    "total_net_assets": "純資産合計",
}

PL_LABELS = {
    "fiscal_date": "決算日",
    "revenue": "売上高",
    "cost_of_sales": "売上原価",
    "gross_profit": "売上総利益",
    "sga_expenses": "販管費",
    "officer_compensation": "役員報酬",
    "operating_income": "営業利益",
    "non_operating_income": "営業外収益",
    "non_operating_expenses": "営業外費用",
    "ordinary_income": "経常利益",
    "net_income": "当期純利益",
    "depreciation": "減価償却費",
}

VALUATION_LABELS = {
    "method": "評価手法",
    "median_per": "中央値 PER",
    "median_ev_ebitda": "中央値 EV/EBITDA",
    "estimated_per_based": "PER ベース推定額",
    "estimated_ebitda_based": "EV/EBITDA ベース推定額",
    "discount_rate": "ディスカウント率",
    "suggested_price": "想定買収価格",
    "buy_signal": "買いシグナル",
    "ebitda": "EBITDA",
    "net_debt": "純有利子負債",
    "equity_ratio": "自己資本比率",
    "operating_margin": "売上高営業利益率",
}

HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
MONEY_FORMAT = '#,##0'


def write_sheet(wb: Workbook, title: str, data: dict, labels: dict) -> None:
    """データを1シートに書き込む."""
    ws = wb.create_sheet(title=title)

    # ヘッダー
    for col, header in enumerate(["項目", "値"], start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center")

    # データ行
    for row_idx, (key, value) in enumerate(data.items(), start=2):
        label = labels.get(key, key)
        ws.cell(row=row_idx, column=1, value=label)

        cell = ws.cell(row=row_idx, column=2)
        if isinstance(value, (int, float)) and key != "fiscal_date":
            cell.value = value
            if isinstance(value, int) and value > 1000:
                cell.number_format = MONEY_FORMAT
        else:
            cell.value = str(value)

    # 列幅
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 25


def main() -> None:
    parser = argparse.ArgumentParser(description="財務データ Excel 出力")
    parser.add_argument("--company", required=True, help="会社名")
    parser.add_argument("--bs", help="B/S JSON 文字列")
    parser.add_argument("--pl", help="P/L JSON 文字列")
    parser.add_argument("--valuation", help="バリュエーション JSON 文字列")
    parser.add_argument("--output", required=True, help="出力 Excel ファイルパス")
    args = parser.parse_args()

    wb = Workbook()
    # デフォルトシートを削除
    wb.remove(wb.active)

    if args.bs:
        bs_data = json.loads(args.bs)
        write_sheet(wb, "BS 貸借対照表", bs_data, BS_LABELS)

    if args.pl:
        pl_data = json.loads(args.pl)
        write_sheet(wb, "PL 損益計算書", pl_data, PL_LABELS)

    if args.valuation:
        val_data = json.loads(args.valuation)
        write_sheet(wb, "Valuation", val_data, VALUATION_LABELS)

    if not wb.sheetnames:
        print("ERROR: --bs, --pl, --valuation のいずれかを指定してください。", file=sys.stderr)
        sys.exit(1)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)

    print(f"✓ Excel 出力: {output_path}", file=sys.stderr)
    print(str(output_path))


if __name__ == "__main__":
    main()
```

### scripts/fetch_edinet.py

```python
#!/usr/bin/env python3
"""EDINET から有価証券報告書 PDF を取得する.

Usage:
    python3 fetch_edinet.py --company "会社名" --output ./data
    python3 fetch_edinet.py --corp-number 1234567890123 --output ./data
    python3 fetch_edinet.py --date 2025-06-30 --company "会社名" --output ./data

Output:
    ダウンロードした PDF のパスを stdout に出力する。
    見つからない場合は exit code 1 で終了し、エラーメッセージを stderr に出力。

Environment:
    EDINET_API_KEY  - EDINET API サブスクリプションキー (必須)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import zipfile
from datetime import date, timedelta
from io import BytesIO
from pathlib import Path

try:
    import httpx
except ImportError:
    print("ERROR: httpx が必要です。`uv pip install httpx` を実行してください。", file=sys.stderr)
    sys.exit(1)

EDINET_BASE = "https://api.edinet-fsa.go.jp/api/v2"


def search_documents(api_key: str, target_date: str) -> list[dict]:
    """指定日の書類一覧を取得."""
    url = f"{EDINET_BASE}/documents.json"
    params = {"date": target_date, "type": 2, "Subscription-Key": api_key}
    resp = httpx.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data.get("results", [])


def find_company_docs(
    results: list[dict], company: str | None, corp_number: str | None
) -> list[dict]:
    """企業名 or 法人番号でフィルタ."""
    matched = []
    for doc in results:
        # 有価証券報告書 (ordinanceCode=010, formCode=030XXX) を優先
        filer = doc.get("filerName", "")
        corp = doc.get("JCN", "")  # 法人番号フィールド
        doc_desc = doc.get("docDescription", "")

        name_match = company and company in filer
        number_match = corp_number and corp_number == corp

        if name_match or number_match:
            matched.append(doc)

    # 有報を優先、なければ何でも
    yuho = [d for d in matched if "有価証券報告書" in d.get("docDescription", "")]
    return yuho if yuho else matched


def download_pdf(api_key: str, doc_id: str, output_dir: Path) -> Path | None:
    """EDINET から書類 PDF をダウンロード (ZIP展開)."""
    url = f"{EDINET_BASE}/documents/{doc_id}"
    params = {"type": 2, "Subscription-Key": api_key}  # type=2: PDF
    resp = httpx.get(url, params=params, timeout=60)
    resp.raise_for_status()

    content_type = resp.headers.get("content-type", "")

    if "zip" in content_type or resp.content[:2] == b"PK":
        # ZIP の場合は展開して PDF を探す
        with zipfile.ZipFile(BytesIO(resp.content)) as zf:
            pdf_names = [n for n in zf.namelist() if n.lower().endswith(".pdf")]
            if not pdf_names:
                return None
            # 最初の PDF を取り出す
            pdf_name = pdf_names[0]
            dest = output_dir / f"edinet_{doc_id}.pdf"
            dest.write_bytes(zf.read(pdf_name))
            return dest
    elif "pdf" in content_type:
        dest = output_dir / f"edinet_{doc_id}.pdf"
        dest.write_bytes(resp.content)
        return dest
    else:
        # XBRL 等の場合、そのまま保存
        dest = output_dir / f"edinet_{doc_id}.bin"
        dest.write_bytes(resp.content)
        return dest


def main() -> None:
    parser = argparse.ArgumentParser(description="EDINET 有報 PDF 取得")
    parser.add_argument("--company", help="会社名 (部分一致)")
    parser.add_argument("--corp-number", help="法人番号 (13桁)")
    parser.add_argument("--date", help="検索日 (YYYY-MM-DD)。未指定時は直近90日を探索")
    parser.add_argument("--output", default="./data", help="出力ディレクトリ")
    args = parser.parse_args()

    if not args.company and not args.corp_number:
        print("ERROR: --company または --corp-number を指定してください。", file=sys.stderr)
        sys.exit(1)

    api_key = os.environ.get("EDINET_API_KEY", "")
    if not api_key:
        print("ERROR: 環境変数 EDINET_API_KEY が未設定です。", file=sys.stderr)
        print("EDINET API キーは https://disclosure.edinet-fsa.go.jp/ で取得できます。", file=sys.stderr)
        sys.exit(1)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # 日付範囲: 指定日 or 直近90日を5日刻みで探索
    if args.date:
        dates_to_check = [args.date]
    else:
        today = date.today()
        dates_to_check = [(today - timedelta(days=d)).isoformat() for d in range(0, 90, 5)]

    print(f"EDINET検索中: {args.company or args.corp_number}", file=sys.stderr)

    for check_date in dates_to_check:
        print(f"  日付: {check_date} を検索...", file=sys.stderr)
        try:
            results = search_documents(api_key, check_date)
        except httpx.HTTPError as e:
            print(f"  API エラー: {e}", file=sys.stderr)
            continue

        matched = find_company_docs(results, args.company, args.corp_number)
        if not matched:
            continue

        # 最新のものをダウンロード
        downloaded: list[str] = []
        for doc in matched[:3]:
            doc_id = doc.get("docID", "")
            desc = doc.get("docDescription", "不明")
            print(f"  発見: {desc} (docID: {doc_id})", file=sys.stderr)

            try:
                path = download_pdf(api_key, doc_id, output_dir)
                if path:
                    downloaded.append(str(path))
                    print(f"  ✓ 保存: {path}", file=sys.stderr)
            except httpx.HTTPError as e:
                print(f"  ダウンロードエラー: {e}", file=sys.stderr)

        if downloaded:
            # 成功: パスを stdout に出力
            for p in downloaded:
                print(p)
            sys.exit(0)

    print("ERROR: 該当する書類が見つかりませんでした。", file=sys.stderr)
    print("手動で PDF をダウンロードしてください:", file=sys.stderr)
    print("  - EDINET: https://disclosure2dl.edinet-fsa.go.jp", file=sys.stderr)
    print("  - 官報: https://kanpou.npb.go.jp", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/parse_pdf.py

```python
#!/usr/bin/env python3
"""PDF からテキストを抽出する (ページ番号付き).

Usage:
    python3 parse_pdf.py --input report.pdf
    python3 parse_pdf.py --input report.pdf --output extracted.txt
    python3 parse_pdf.py --input report.pdf --pages 1-5

Output:
    ページ番号付きのテキストを stdout (または --output ファイル) に出力。

    --- Page 1 ---
    テキスト内容...

    --- Page 2 ---
    テキスト内容...

Environment:
    特に不要。pdfplumber がインストール済みであること。
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    print("ERROR: pdfplumber が必要です。`uv pip install pdfplumber` を実行してください。", file=sys.stderr)
    sys.exit(1)


def extract_text(pdf_path: Path, page_range: tuple[int, int] | None = None) -> str:
    """PDF からページ番号付きテキストを抽出."""
    output_lines: list[str] = []

    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)
        print(f"PDF: {pdf_path.name} ({total_pages} ページ)", file=sys.stderr)

        if page_range:
            start, end = page_range
            pages = pdf.pages[start - 1 : end]  # 1-indexed → 0-indexed
            page_offset = start
        else:
            pages = pdf.pages
            page_offset = 1

        for i, page in enumerate(pages):
            page_num = i + page_offset
            text = page.extract_text()

            output_lines.append(f"--- Page {page_num} ---")
            if text and text.strip():
                output_lines.append(text)
            else:
                output_lines.append("[テキストなし — 画像ベースのページです。OCR が必要です。]")
            output_lines.append("")

        # テーブル抽出を試みる
        for i, page in enumerate(pages):
            page_num = i + page_offset
            tables = page.extract_tables()
            if tables:
                output_lines.append(f"--- Page {page_num} Tables ---")
                for t_idx, table in enumerate(tables):
                    output_lines.append(f"[Table {t_idx + 1}]")
                    for row in table:
                        cells = [str(c).strip() if c else "" for c in row]
                        output_lines.append(" | ".join(cells))
                    output_lines.append("")

    return "\n".join(output_lines)


def parse_page_range(s: str) -> tuple[int, int]:
    """'1-5' → (1, 5), '3' → (3, 3)."""
    if "-" in s:
        parts = s.split("-", 1)
        return int(parts[0]), int(parts[1])
    else:
        n = int(s)
        return n, n


def main() -> None:
    parser = argparse.ArgumentParser(description="PDF テキスト抽出 (ページ番号付き)")
    parser.add_argument("--input", required=True, help="入力 PDF ファイルパス")
    parser.add_argument("--output", help="出力テキストファイルパス (未指定時は stdout)")
    parser.add_argument("--pages", help="ページ範囲 (例: 1-5, 3)")
    args = parser.parse_args()

    pdf_path = Path(args.input)
    if not pdf_path.exists():
        print(f"ERROR: ファイルが見つかりません: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    page_range = parse_page_range(args.pages) if args.pages else None
    result = extract_text(pdf_path, page_range)

    if args.output:
        out = Path(args.output)
        out.write_text(result, encoding="utf-8")
        print(f"✓ テキスト出力: {out} ({len(result)} 文字)", file=sys.stderr)
        print(str(out))
    else:
        print(result)


if __name__ == "__main__":
    main()
```

