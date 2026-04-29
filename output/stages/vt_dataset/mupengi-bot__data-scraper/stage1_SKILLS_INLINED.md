---
name: data-scraper
description: Web page data collection and structured text extraction
version: 1.0.0
author: 무펭이 🐧
---

# data-scraper

**Web Data Scraper** — Extract structured data from web pages using curl + parsing. Lightweight, no browser required. Supports HTML-to-text, table extraction, price monitoring, and batch scraping.

## When to Use

- Extract text content from web pages (articles, blogs, docs)
- Scrape product prices, reviews, or listings
- Monitor pages for changes (price drops, new content)
- Batch-collect data from multiple URLs
- Convert HTML tables to structured formats (JSON/CSV)

## Quick Start

```bash
# Extract readable text from URL
data-scraper fetch "https://example.com/article"

# Extract specific elements
data-scraper extract "https://example.com" --selector "h2, .price"

# Monitor for changes
data-scraper watch "https://example.com/product" --interval 3600
```

## Extraction Modes

### Text Mode (default)
Fetches page and extracts readable content, stripping HTML tags, scripts, and styles. Similar to reader mode.

```bash
data-scraper fetch URL
# Output: clean markdown text
```

### Selector Mode
Target specific CSS selectors for precise extraction.

```bash
data-scraper extract URL --selector ".product-title, .price, .rating"
# Output: matched elements as structured data
```

### Table Mode
Extract HTML tables into structured formats.

```bash
data-scraper table URL --index 0
# Output: JSON array of row objects (header → value mapping)
```

### Link Mode
Extract all links from a page with optional filtering.

```bash
data-scraper links URL --filter "*.pdf"
# Output: filtered list of absolute URLs
```

## Batch Scraping

```bash
# Scrape multiple URLs
data-scraper batch urls.txt --output results/

# With rate limiting
data-scraper batch urls.txt --delay 2000 --output results/
```

`urls.txt` format:
```
https://site1.com/page
https://site2.com/page
https://site3.com/page
```

## Change Monitoring

```bash
# Watch for changes, alert on diff
data-scraper watch URL --selector ".price" --interval 3600

# Compare with previous snapshot
data-scraper diff URL
```

Stores snapshots in `data-scraper/snapshots/` with timestamps. Alerts via notification-hub when changes detected.

## Output Formats

| Format | Flag | Use Case |
|--------|------|----------|
| Text | `--format text` | Reading, summarization |
| JSON | `--format json` | Data processing |
| CSV | `--format csv` | Spreadsheets |
| Markdown | `--format md` | Documentation |

## Headers & Auth

```bash
# Custom headers
data-scraper fetch URL --header "Authorization: Bearer TOKEN"

# Cookie-based auth
data-scraper fetch URL --cookie "session=abc123"

# User-Agent override
data-scraper fetch URL --ua "Mozilla/5.0..."
```

## Rate Limiting & Ethics

- Default: 1 request per second per domain
- Respects `robots.txt` when `--polite` flag is set
- Configurable delay between requests
- Stops on 429 (Too Many Requests) and backs off

## Error Handling

| Error | Behavior |
|-------|----------|
| 404 | Log and skip |
| 403/401 | Warn about auth requirement |
| 429 | Exponential backoff (max 3 retries) |
| Timeout | Retry once with longer timeout |
| SSL error | Warn, option to proceed with `--insecure` |

## Integration

- **web-claude**: Use as fallback when web_fetch isn't enough
- **competitor-watch**: Feed scraped data into competitor analysis
- **seo-audit**: Scrape competitor pages for SEO comparison
- **performance-tracker**: Collect social metrics from public profiles

## [Additional Markdown]

### GUIDE.md

# data-scraper

**웹 데이터 수집** — 특정 웹페이지에서 구조화된 데이터를 추출하여 분석 가능한 형태로 저장합니다.

## 🎯 목적

웹사이트의 공개 데이터를 자동으로 수집하여 경쟁 분석, 트렌드 모니터링, 가격 추적 등에 활용합니다.

## 🔧 수집 방법

```
curl → HTML → 텍스트 추출 → 데이터 파싱 → 구조화
```

1. **curl**: URL에서 HTML 다운로드
2. **텍스트 추출**: HTML에서 텍스트만 추출 (lynx/html2text)
3. **파싱**: 텍스트에서 패턴 추출
4. **구조화**: JSON 또는 테이블 형식으로 변환

## 📊 주요 용도

### 1. 크몽 경쟁 서비스 가격 수집

```
URL: https://kmong.com/search?keyword=AI챗봇
추출: 서비스명, 가격, 평점, 판매수
```

**출력 예시 (테이블):**
| 서비스명 | 가격 | 평점 | 판매수 |
|---------|------|------|--------|
| AI 챗봇 개발 | 150,000원 | 4.9 | 230 |
| 챗봇 제작 | 120,000원 | 4.7 | 180 |

### 2. 기술 블로그 최신 글 목록

```
URL: https://toss.tech/
추출: 제목, 날짜, 카테고리, 링크
```

**출력 예시 (JSON):**
```json
{
  "blog": "toss.tech",
  "scraped_at": "2026-02-14T07:58:00+09:00",
  "posts": [
    {
      "title": "토스 디자인 시스템 2.0 공개",
      "date": "2026-02-10",
      "category": "design",
      "url": "https://toss.tech/article/design-system-2.0"
    }
  ]
}
```

### 3. 채용 공고 모니터링

```
URL: https://www.wanted.co.kr/wdlist/518/872
추출: 회사명, 포지션, 연봉, 마감일
```

### 4. 제품 가격 변동 추적

```
URL: 쿠팡, 11번가 등 상품 페이지
추출: 상품명, 현재가, 할인율
비교: 이전 가격과 비교하여 변동률 계산
```

## 💾 결과 저장

### 저장 위치
```
memory/scraped/
  ├── kmong-ai-chatbot-2026-02-14.json
  ├── toss-tech-posts-2026-02-14.json
  └── product-prices-2026-02-14.json
```

### 출력 형식

**JSON (기본):**
```json
{
  "source": "https://example.com",
  "scraped_at": "2026-02-14T07:58:00+09:00",
  "data": [
    { "field1": "value1", "field2": "value2" }
  ]
}
```

**마크다운 테이블 (Discord/WhatsApp용):**
```markdown
## 크몽 AI 챗봇 서비스 가격 (2026-02-14)

• AI 챗봇 개발 - 150,000원 (⭐ 4.9, 판매 230건)
• 챗봇 제작 - 120,000원 (⭐ 4.7, 판매 180건)
• 맞춤형 챗봇 - 200,000원 (⭐ 5.0, 판매 95건)
```

## 📊 이벤트 생성

수집 결과를 `events/scrape-result-YYYY-MM-DD.json`으로 저장:

```json
{
  "timestamp": "2026-02-14T07:58:00+09:00",
  "skill": "data-scraper",
  "source": "https://kmong.com/search?keyword=AI챗봇",
  "result_file": "memory/scraped/kmong-ai-chatbot-2026-02-14.json",
  "item_count": 15,
  "summary": "AI 챗봇 서비스 15건 수집 완료. 평균가 167,000원."
}
```

## 🎤 트리거

다음 키워드로 스킬을 활성화할 수 있습니다:

- "스크래핑"
- "데이터 수집"
- "scrape"
- "크롤링"
- "가격 조사"

## 🚀 사용 예시

### 기본 스크래핑
```
"크몽에서 AI 챗봇 서비스 가격 조사해줘"
```

### 정기 모니터링
```
"토스 테크 블로그 새 글 스크래핑해서 daily-report에 포함시켜줘"
```

### 가격 추적
```
"이 상품 페이지 가격 매일 체크해줘: https://..."
```

## ⚙️ 구현 가이드

### 1. URL 접근
```bash
curl -s -L "$URL" > /tmp/page.html
```

### 2. 텍스트 추출
```bash
# lynx 사용 (설치 필요: brew install lynx)
lynx -dump -nolist "$URL" > /tmp/page.txt

# 또는 간단한 sed 필터링
sed 's/<[^>]*>//g' /tmp/page.html > /tmp/page.txt
```

### 3. 패턴 추출
정규식 기반으로 데이터 추출:

```bash
# 예: 가격 패턴 추출
grep -oE '[0-9,]+원' /tmp/page.txt
```

### 4. JSON 저장
```bash
cat > "$OUTPUT_FILE" <<EOF
{
  "source": "$URL",
  "scraped_at": "$(date -u +"%Y-%m-%dT%H:%M:%S+09:00")",
  "data": $(echo "$EXTRACTED_DATA" | jq -R -s 'split("\n")')
}
EOF
```

## 🛡️ 주의사항

- **robots.txt 준수**: 크롤링 허용 여부 확인
- **요청 제한**: 과도한 요청으로 서버 부담 주지 않기 (1초 간격 권장)
- **개인정보 수집 금지**: 공개된 정보만 수집
- **저작권 존중**: 수집 데이터는 분석 목적으로만 사용

---

> 🐧 Built by **무펭이** — [무펭이즘(Mupengism)](https://github.com/mupeng) 생태계 스킬


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "data-scraper",
  "displayName": "Data Scraper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771382983594,
    "commit": "https://github.com/openclaw/skills/commit/0321089f1d29ba726e498106e5982804ccb00e58"
  },
  "history": []
}
```

### run.sh

```shell
#!/bin/bash
# data-scraper/run.sh
# 웹페이지 데이터 수집 (curl 기반)

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
EVENTS_DIR="${EVENTS_DIR:-$WORKSPACE/events}"
MEMORY_DIR="${MEMORY_DIR:-$WORKSPACE/memory}"

URL=""
FORMAT="text"

# 인자 파싱
while [[ $# -gt 0 ]]; do
  case "$1" in
    --url)
      URL="$2"
      shift 2
      ;;
    --format)
      FORMAT="$2"
      shift 2
      ;;
    *)
      echo "❌ 알 수 없는 옵션: $1"
      echo "사용법: run.sh --url URL [--format text|html]"
      exit 1
      ;;
  esac
done

# URL 필수 체크
if [ -z "$URL" ]; then
  echo "❌ URL이 필요합니다."
  echo "사용법: run.sh --url URL [--format text|html]"
  exit 1
fi

echo "🔍 스크래핑 시작: $URL"

# curl로 페이지 다운로드
TMP_FILE=$(mktemp)
if ! curl -s -L -A "Mozilla/5.0" "$URL" > "$TMP_FILE"; then
  echo "❌ URL 접근 실패: $URL"
  rm -f "$TMP_FILE"
  exit 1
fi

# 형식에 따라 출력
if [ "$FORMAT" = "html" ]; then
  cat "$TMP_FILE"
else
  # HTML 태그 제거 (간단한 텍스트 추출)
  # lynx 설치되어 있으면 사용, 아니면 sed로 처리
  if command -v lynx &> /dev/null; then
    lynx -dump -nolist "$TMP_FILE"
  else
    # 간단한 HTML 태그 제거
    sed -e 's/<[^>]*>//g' \
        -e 's/&nbsp;/ /g' \
        -e 's/&lt;/</g' \
        -e 's/&gt;/>/g' \
        -e 's/&amp;/\&/g' \
        -e '/^\s*$/d' \
        "$TMP_FILE"
  fi
fi

# 임시 파일 삭제
rm -f "$TMP_FILE"

# 이벤트 생성
mkdir -p "$EVENTS_DIR"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%S+09:00")
EVENT_FILE="$EVENTS_DIR/scrape-result-$(date +%Y-%m-%d-%H%M%S).json"

cat > "$EVENT_FILE" <<EOF
{
  "type": "scrape-result",
  "source": "data-scraper",
  "timestamp": "$TIMESTAMP",
  "data": {
    "url": "$URL",
    "format": "$FORMAT",
    "note": "스크래핑 완료. 출력은 stdout 참고."
  },
  "consumers": ["daily-report"]
}
EOF

echo "" >&2
echo "✅ 이벤트 생성: $EVENT_FILE" >&2

exit 0
```

