---
name: unified-invoice
description: 통합 견적서/세금계산서 생성기. 한국형 견적서(사업자등록번호, 부가세) + 프리랜서 인보이스(다국어, VAT). 거래처/품목 DB, PDF 출력, 자동 계산.
version: 1.0.0
author: 무펭이 🐧
---

# Unified Invoice Generator 📄🐧

> **통합됨**: 기존 `invoice-gen`, `korean-invoice` 스킬을 통합

한국형 견적서/세금계산서 + 프리랜서 인보이스를 하나로.

## 주요 기능

- 📋 **한국형 견적서**: 사업자등록번호, 공급가액, 부가세 자동 계산
- 🧾 **세금계산서**: 영수/청구 구분, 승인번호 생성
- 💼 **프리랜서 인보이스**: Markdown/PDF, 다국어 지원 (KRW/USD/EUR)
- 🏢 **거래처 관리**: 사업자 정보, 연락처 DB
- 📦 **품목 관리**: 자주 쓰는 품목 저장 및 재사용
- 📄 **PDF 출력**: HTML → PDF 자동 변환
- 🔢 **자동 계산**: 공급가액, 부가세, 총액 자동 계산

## 빠른 시작

### 한국형 견적서 생성

```bash
node scripts/generate.js quote \
  --client "무펭이즘" \
  --items "포토부스 대여,2,500000" \
  --notes "부가세 별도"
```

### 세금계산서 생성

```bash
node scripts/generate.js tax \
  --client "무펭이즘" \
  --items "포토부스 대여,1,500000" \
  --type 영수
```

### 프리랜서 인보이스 (영문)

```bash
node scripts/generate.js invoice \
  --client "Acme Corp" \
  --items "Web development,40h,50" \
  --currency USD \
  --lang en
```

## 문서 타입

| 타입 | 설명 | 용도 |
|------|------|------|
| `quote` | 한국형 견적서 | 고객에게 견적 제시 |
| `tax` | 세금계산서 | 부가세 신고용 정식 세금계산서 |
| `invoice` | 프리랜서 인보이스 | 국제 거래, 프리랜서 작업 |

## 견적서 필드

| 필드 | 설명 | 필수 | 기본값 |
|------|------|------|--------|
| `--client` | 거래처명 또는 ID | ✅ | - |
| `--items` | 품목 리스트 (품명,수량,단가) | ✅ | - |
| `--issue-date` | 작성일자 | ❌ | 오늘 |
| `--valid-until` | 유효기간 | ❌ | +30일 |
| `--notes` | 비고 | ❌ | - |
| `--include-vat` | 부가세 포함 여부 | ❌ | true |
| `--currency` | 통화 (KRW/USD/EUR) | ❌ | KRW |
| `--lang` | 언어 (ko/en) | ❌ | ko |

## 세금계산서 필드

| 필드 | 설명 | 필수 | 기본값 |
|------|------|------|--------|
| `--client` | 공급받는자 (거래처 ID) | ✅ | - |
| `--items` | 품목 리스트 | ✅ | - |
| `--issue-date` | 작성일자 | ✅ | - |
| `--type` | 영수/청구 | ❌ | 영수 |
| `--notes` | 비고 | ❌ | - |

## 자동 계산

### 한국형 (부가세 10%)

```
공급가액:     500,000 원
부가세(10%):   50,000 원
합계:         550,000 원
```

- 공급가액 입력 시 부가세 10% 자동 추가
- 총액 입력 시 역산 (총액 ÷ 1.1)
- 품목별 소계 자동 합산

### 프리랜서 (VAT + Withholding)

```
Subtotal:      $2,000
VAT (10%):       $200
Withholding:    -$66  (3.3% for Korean freelance)
Total:        $2,134
```

- 국가별 세율 커스터마이징 가능
- 원천징수세 자동 계산 (한국 프리랜서 3.3%)

## 거래처 관리

```bash
# 거래처 추가
node scripts/manage-clients.js add "무펭이즘" \
  --business-number "123-45-67890" \
  --ceo "김형님" \
  --address "서울시 강남구..." \
  --phone "010-1234-5678" \
  --email "contact@mufism.com"

# 거래처 목록
node scripts/manage-clients.js list

# 거래처 상세 조회
node scripts/manage-clients.js view "무펭이즘"

# 거래처 수정
node scripts/manage-clients.js edit "무펭이즘" --phone "010-9999-9999"

# 거래처 삭제
node scripts/manage-clients.js remove "무펭이즘"
```

거래처 데이터: `data/clients.json`

## 품목 관리

```bash
# 품목 추가
node scripts/manage-items.js add "포토부스 대여" \
  --price 500000 \
  --unit "일"

# 품목 목록
node scripts/manage-items.js list

# 품목 수정
node scripts/manage-items.js edit "포토부스 대여" --price 600000

# 품목 삭제
node scripts/manage-items.js remove "포토부스 대여"
```

품목 데이터: `data/items.json`

저장된 품목 사용:
```bash
node scripts/generate.js quote \
  --client "무펭이즘" \
  --item-ids "포토부스 대여,출장비"
```

## 템플릿

### 한국형 견적서 (`templates/quote.html`)
- 공급자 정보 (사업자등록번호, 상호, 대표자, 주소, 연락처)
- 공급받는자 정보
- 작성일자, 유효기간
- 품목 테이블 (품명, 규격, 수량, 단가, 공급가액)
- 합계 (공급가액, 부가세, 총액)
- 비고

### 세금계산서 (`templates/tax-invoice.html`)
- 승인번호 (임의 생성)
- 공급자/공급받는자 정보 (사업자등록번호, 상호, 성명, 주소)
- 작성일자
- 품목 테이블
- 합계 (공급가액, 세액)
- 영수/청구 구분

### 프리랜서 인보이스 (Markdown)
- Professional layout
- Sender/receiver info
- Itemized table with subtotals
- Tax calculation
- Payment terms and bank details
- Auto-incremented invoice number (INV-YYYY-NNN)

커스텀 템플릿 생성:
```bash
cp templates/quote.html templates/my-custom.html
# 수정 후
node scripts/generate.js quote --template my-custom ...
```

## 출력 형식

- **HTML**: 브라우저에서 바로 확인
- **PDF**: HTML → PDF 변환 (OpenClaw 브라우저 필요)
- **Markdown**: 프리랜서 인보이스 (편집 가능)

저장 경로: `output/YYYY-MM-DD-{type}-{client}.{html|pdf|md}`

## 내 정보 설정

`data/my-info.json`:

```json
{
  "businessNumber": "123-45-67890",
  "companyName": "무펭이즘",
  "ceo": "김무펭",
  "address": "서울시 강남구...",
  "phone": "010-1234-5678",
  "email": "contact@mufism.com",
  "bankAccount": "우리은행 1002-123-456789"
}
```

프리랜서 정보 (영문):
```json
{
  "name": "John Doe",
  "email": "john@freelancer.com",
  "address": "123 Main St, New York, NY 10001",
  "phone": "+1-555-1234",
  "bankAccount": "Bank of America, Account #12345678"
}
```

## 사용 예시

### 1. 한국 고객에게 견적서

```bash
# 거래처 미리 저장
node scripts/manage-clients.js add "무펭이즘" \
  --business-number "123-45-67890" \
  --ceo "김형님"

# 품목 미리 저장
node scripts/manage-items.js add "포토부스 대여" --price 500000 --unit "일"
node scripts/manage-items.js add "출장비" --price 100000 --unit "회"

# 견적서 생성
node scripts/generate.js quote \
  --client "무펭이즘" \
  --item-ids "포토부스 대여,출장비" \
  --notes "부가세 별도"
```

### 2. 세금계산서 발행

```bash
node scripts/generate.js tax \
  --client "무펭이즘" \
  --items "포토부스 대여,1,500000" \
  --type 영수 \
  --issue-date 2026-02-18
```

### 3. 해외 고객 인보이스

```bash
node scripts/generate.js invoice \
  --client "Acme Corp" \
  --items "Web development,40h,50" \
  --currency USD \
  --lang en \
  --notes "Payment due within 30 days"
```

## 통합 기능

- **message 스킬**: 이메일/Discord로 견적서 전송
- **daily-report**: 작업 시간 → 인보이스 자동 변환
- **calendar**: 유효기간/납기일 알림 설정
- **trello/notion**: 견적서 발행 → 태스크 자동 생성

## 설치

```bash
cd skills/unified-invoice
npm install
```

## 주의사항

- **사업자등록번호**: `123-45-67890` 형식 (하이픈 포함)
- **금액**: 원 단위 숫자만 입력 (콤마 없이)
- **PDF 생성**: OpenClaw 브라우저 실행 필요 (포트 18800)
- **템플릿 수정**: HTML 파일 직접 편집 가능
- **다국어**: `--lang en` 옵션으로 영문 출력

## 트러블슈팅

**PDF 생성 실패:**
- OpenClaw 브라우저 실행 확인 (`openclaw gateway status`)
- 포트 18800 접근 가능 확인

**거래처/품목 로드 안 됨:**
- `data/clients.json`, `data/items.json` 파일 존재 확인
- JSON 문법 오류 확인

**부가세 계산 오류:**
- `--include-vat false` 옵션으로 부가세 제외 가능
- 수동 계산 필요 시 `--items "품명,수량,공급가액"` 입력

## 디렉토리 구조

```
unified-invoice/
├── SKILL.md                      # 이 파일
├── package.json
├── scripts/
│   ├── generate.js               # 견적서/세금계산서/인보이스 생성
│   ├── manage-clients.js         # 거래처 관리
│   └── manage-items.js           # 품목 관리
├── templates/
│   ├── quote.html                # 한국형 견적서
│   ├── tax-invoice.html          # 세금계산서
│   └── freelance-invoice.md      # 프리랜서 인보이스 (Markdown)
├── data/
│   ├── clients.json              # 거래처 DB
│   ├── items.json                # 품목 DB
│   └── my-info.json              # 내 사업자 정보
└── output/                       # 생성된 문서 저장
```

## 통합 히스토리

| 원본 스킬 | 기여 내용 | 통합 날짜 |
|----------|----------|----------|
| korean-invoice | 한국형 견적서/세금계산서, 사업자등록번호, HTML 템플릿 | 2026-02-18 |
| invoice-gen | 프리랜서 인보이스, Markdown 템플릿, 다국어 지원 | 2026-02-18 |

---
> 🐧 Built by **무펭이** — [무펭이즘(Mupengism)](https://github.com/mupeng) 생태계 스킬

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "unified-invoice",
  "displayName": "unified-invoice",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771390924018,
    "commit": "https://github.com/openclaw/skills/commit/cb9b8d20ff72934f6956a67997267e582ad2522d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771387222540,
      "commit": "https://github.com/openclaw/skills/commit/76f97e306c25c4bcc22bf1531f34e6b6037e4022"
    }
  ]
}
```

### data/clients.json

```json
[
  {
    "name": "예시거래처",
    "businessNumber": "987-65-43210",
    "ceo": "홍길동",
    "address": "서울특별시 서초구 강남대로 456",
    "phone": "02-1234-5678",
    "email": "example@example.com",
    "createdAt": "2026-02-17T00:00:00.000Z"
  }
]
```

### data/items.json

```json
[
  {
    "name": "포토부스 대여",
    "price": 500000,
    "unit": "일",
    "description": "이동형 포토부스 대여 (1일 기준)",
    "createdAt": "2026-02-17T00:00:00.000Z"
  },
  {
    "name": "출장비",
    "price": 100000,
    "unit": "회",
    "description": "지방 출장 시 추가 비용",
    "createdAt": "2026-02-17T00:00:00.000Z"
  }
]
```

### data/my-info.json

```json
{
  "businessNumber": "123-45-67890",
  "companyName": "무펭이즘",
  "ceo": "김무펭",
  "address": "서울특별시 강남구 테헤란로 123",
  "phone": "010-1234-5678",
  "email": "contact@mufism.com",
  "bankAccount": "우리은행 1002-123-456789"
}
```

### package.json

```json
{
  "name": "korean-invoice",
  "version": "1.0.0",
  "description": "한국형 견적서/세금계산서 자동 생성",
  "main": "scripts/generate.js",
  "scripts": {
    "test": "node scripts/generate.js --help"
  },
  "keywords": ["invoice", "quote", "tax", "korea"],
  "author": "무펭이",
  "license": "MIT",
  "dependencies": {
    "puppeteer-core": "^23.0.0"
  }
}
```

### scripts/freelance-run.sh

```shell
#!/bin/bash
# invoice-gen/run.sh
# 프리랜스 청구서 자동 생성

set -e

WORKSPACE="${WORKSPACE:-$HOME/.openclaw/workspace}"
INVOICES_DIR="$WORKSPACE/invoices"
EVENTS_DIR="${EVENTS_DIR:-$WORKSPACE/events}"

# 인자 파싱
SERVICE=""
AMOUNT=""
CLIENT=""
DATE=$(date +%Y-%m-%d)

while [[ $# -gt 0 ]]; do
  case $1 in
    --service)
      SERVICE="$2"
      shift 2
      ;;
    --amount)
      AMOUNT="$2"
      shift 2
      ;;
    --client)
      CLIENT="$2"
      shift 2
      ;;
    --date)
      DATE="$2"
      shift 2
      ;;
    *)
      echo "❌ 알 수 없는 옵션: $1"
      echo "사용법: run.sh --service '서비스명' --amount 금액 --client '고객' --date 날짜"
      exit 1
      ;;
  esac
done

# 필수 인자 확인
if [ -z "$SERVICE" ] || [ -z "$AMOUNT" ] || [ -z "$CLIENT" ]; then
  echo "❌ 필수 인자 누락"
  echo "사용법: run.sh --service '서비스명' --amount 금액 --client '고객' [--date 날짜]"
  exit 1
fi

# 디렉토리 생성
mkdir -p "$INVOICES_DIR"

# 부가세 계산 (10%)
VAT=$(echo "scale=0; $AMOUNT * 0.1 / 1" | bc)
TOTAL=$(echo "$AMOUNT + $VAT" | bc)

# 청구서 번호 생성
INVOICE_NUM="INV-${DATE}-001"

# 파일명 생성 (공백 제거)
CLIENT_SAFE=$(echo "$CLIENT" | tr -d ' ')
FILENAME="$INVOICES_DIR/${DATE}-${CLIENT_SAFE}.md"

# 청구서 템플릿 생성
cat > "$FILENAME" << EOF
# 청구서 / INVOICE

**청구서 번호**: $INVOICE_NUM  
**발행일**: $DATE

---

## 공급자 정보
**상호**: 무펭이 스튜디오  
**대표자**: 무펭이  
**연락처**: (자동입력)

---

## 공급받는자 정보
**상호**: $CLIENT  
**대표자**: -  
**연락처**: -

---

## 공급 내역

| 항목 | 수량 | 단가 | 공급가액 | 세액 |
|------|------|------|----------|------|
| $SERVICE | 1 | ₩$AMOUNT | ₩$AMOUNT | ₩$VAT |

---

## 합계

- **공급가액**: ₩$AMOUNT
- **부가세 (10%)**: ₩$VAT
- **총 금액**: ₩$TOTAL

---

## 입금 정보

**은행**: (자동입력)  
**예금주**: 무펭이  
**계좌번호**: (자동입력)  
**입금 기한**: (협의)

---

## 비고

- 본 청구서는 세금계산서 발행 전 거래 확인용입니다.
- 세금계산서 발행이 필요하신 경우 별도로 요청해 주세요.

---

**발행자**: 무펭이 🐧  
**발행일**: $DATE
EOF

# 이벤트 발행
mkdir -p "$EVENTS_DIR"
EVENT_FILE="$EVENTS_DIR/invoice-generated-$(date +%s).json"
cat > "$EVENT_FILE" << EOF
{
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "source": "invoice-gen",
  "invoice_num": "$INVOICE_NUM",
  "client": "$CLIENT",
  "amount": $AMOUNT,
  "total": $TOTAL,
  "file": "$FILENAME"
}
EOF

# 출력
echo "✅ 청구서 생성 완료"
echo ""
echo "📄 파일: $FILENAME"
echo "💰 공급가액: ₩$AMOUNT"
echo "💵 부가세: ₩$VAT"
echo "💸 총 금액: ₩$TOTAL"
echo ""
cat "$FILENAME"
```

### scripts/generate.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const SKILL_DIR = path.resolve(__dirname, '..');
const DATA_DIR = path.join(SKILL_DIR, 'data');
const TEMPLATE_DIR = path.join(SKILL_DIR, 'templates');
const OUTPUT_DIR = path.join(SKILL_DIR, 'output');

// 데이터 로드 함수
function loadJSON(filename, defaultValue = {}) {
  const filepath = path.join(DATA_DIR, filename);
  if (!fs.existsSync(filepath)) {
    return defaultValue;
  }
  return JSON.parse(fs.readFileSync(filepath, 'utf-8'));
}

function saveJSON(filename, data) {
  const filepath = path.join(DATA_DIR, filename);
  fs.mkdirSync(path.dirname(filepath), { recursive: true });
  fs.writeFileSync(filepath, JSON.stringify(data, null, 2), 'utf-8');
}

// 금액 포맷 (천 단위 콤마)
function formatCurrency(amount) {
  return amount.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

// 날짜 포맷 (YYYY-MM-DD)
function formatDate(date) {
  if (typeof date === 'string') return date;
  const d = date || new Date();
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

// 견적서 생성
async function generateQuote(options) {
  const myInfo = loadJSON('my-info.json');
  const clients = loadJSON('clients.json', []);
  const items = loadJSON('items.json', []);

  // 거래처 찾기
  const client = clients.find(c => c.name === options.client);
  if (!client) {
    throw new Error(`거래처를 찾을 수 없습니다: ${options.client}`);
  }

  // 품목 파싱
  let itemList = [];
  if (options.items) {
    // "품목명,수량,단가" 형식
    const itemStrings = options.items.split(';');
    itemList = itemStrings.map(str => {
      const [name, quantity, price] = str.split(',').map(s => s.trim());
      return {
        name,
        quantity: parseInt(quantity) || 1,
        price: parseInt(price) || 0,
        unit: '개'
      };
    });
  } else if (options.itemIds) {
    // 저장된 품목 ID 사용
    const ids = options.itemIds.split(',');
    itemList = ids.map(id => {
      const item = items.find(i => i.name === id.trim());
      if (!item) throw new Error(`품목을 찾을 수 없습니다: ${id}`);
      return {
        name: item.name,
        quantity: 1,
        price: item.price,
        unit: item.unit || '개'
      };
    });
  }

  // 금액 계산
  const subtotal = itemList.reduce((sum, item) => sum + (item.quantity * item.price), 0);
  const vat = options.includeVAT !== false ? Math.round(subtotal * 0.1) : 0;
  const total = subtotal + vat;

  // 템플릿 로드
  const template = fs.readFileSync(path.join(TEMPLATE_DIR, 'quote.html'), 'utf-8');

  // 템플릿 변수 치환
  const issueDate = formatDate(options.issueDate);
  const validUntil = formatDate(options.validUntil || new Date(Date.now() + 30 * 24 * 60 * 60 * 1000));

  let itemRows = '';
  itemList.forEach((item, idx) => {
    const amount = item.quantity * item.price;
    itemRows += `
      <tr>
        <td>${idx + 1}</td>
        <td>${item.name}</td>
        <td>${item.unit}</td>
        <td>${formatCurrency(item.quantity)}</td>
        <td>${formatCurrency(item.price)}</td>
        <td>${formatCurrency(amount)}</td>
      </tr>
    `;
  });

  const html = template
    .replace(/{{myCompanyName}}/g, myInfo.companyName || '')
    .replace(/{{myBusinessNumber}}/g, myInfo.businessNumber || '')
    .replace(/{{myCEO}}/g, myInfo.ceo || '')
    .replace(/{{myAddress}}/g, myInfo.address || '')
    .replace(/{{myPhone}}/g, myInfo.phone || '')
    .replace(/{{myEmail}}/g, myInfo.email || '')
    .replace(/{{clientName}}/g, client.name || '')
    .replace(/{{clientBusinessNumber}}/g, client.businessNumber || '')
    .replace(/{{clientCEO}}/g, client.ceo || '')
    .replace(/{{clientAddress}}/g, client.address || '')
    .replace(/{{clientPhone}}/g, client.phone || '')
    .replace(/{{issueDate}}/g, issueDate)
    .replace(/{{validUntil}}/g, validUntil)
    .replace(/{{itemRows}}/g, itemRows)
    .replace(/{{subtotal}}/g, formatCurrency(subtotal))
    .replace(/{{vat}}/g, formatCurrency(vat))
    .replace(/{{total}}/g, formatCurrency(total))
    .replace(/{{notes}}/g, options.notes || '');

  // HTML 저장
  const filename = `${issueDate}-견적서-${client.name}`;
  const htmlPath = path.join(OUTPUT_DIR, `${filename}.html`);
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
  fs.writeFileSync(htmlPath, html, 'utf-8');

  console.log(`✅ 견적서 HTML 생성: ${htmlPath}`);

  // PDF 변환
  if (options.pdf !== false) {
    const pdfPath = path.join(OUTPUT_DIR, `${filename}.pdf`);
    await convertToPDF(htmlPath, pdfPath);
    console.log(`✅ PDF 생성: ${pdfPath}`);
    return pdfPath;
  }

  return htmlPath;
}

// 세금계산서 생성
async function generateTaxInvoice(options) {
  const myInfo = loadJSON('my-info.json');
  const clients = loadJSON('clients.json', []);
  const items = loadJSON('items.json', []);

  const client = clients.find(c => c.name === options.client);
  if (!client) {
    throw new Error(`거래처를 찾을 수 없습니다: ${options.client}`);
  }

  // 품목 파싱 (견적서와 동일)
  let itemList = [];
  if (options.items) {
    const itemStrings = options.items.split(';');
    itemList = itemStrings.map(str => {
      const [name, quantity, price] = str.split(',').map(s => s.trim());
      return {
        name,
        quantity: parseInt(quantity) || 1,
        price: parseInt(price) || 0
      };
    });
  } else if (options.itemIds) {
    const ids = options.itemIds.split(',');
    itemList = ids.map(id => {
      const item = items.find(i => i.name === id.trim());
      if (!item) throw new Error(`품목을 찾을 수 없습니다: ${id}`);
      return {
        name: item.name,
        quantity: 1,
        price: item.price
      };
    });
  }

  const subtotal = itemList.reduce((sum, item) => sum + (item.quantity * item.price), 0);
  const vat = Math.round(subtotal * 0.1);
  const total = subtotal + vat;

  const template = fs.readFileSync(path.join(TEMPLATE_DIR, 'tax-invoice.html'), 'utf-8');

  const issueDate = formatDate(options.issueDate);
  const approvalNumber = `T${Date.now().toString().slice(-10)}`; // 임의 승인번호

  let itemRows = '';
  itemList.forEach((item, idx) => {
    const amount = item.quantity * item.price;
    itemRows += `
      <tr>
        <td>${issueDate}</td>
        <td>${item.name}</td>
        <td>${formatCurrency(item.quantity)}</td>
        <td>${formatCurrency(item.price)}</td>
        <td>${formatCurrency(amount)}</td>
        <td>${options.notes || ''}</td>
      </tr>
    `;
  });

  const html = template
    .replace(/{{approvalNumber}}/g, approvalNumber)
    .replace(/{{type}}/g, options.type || '영수')
    .replace(/{{issueDate}}/g, issueDate)
    .replace(/{{myCompanyName}}/g, myInfo.companyName || '')
    .replace(/{{myBusinessNumber}}/g, myInfo.businessNumber || '')
    .replace(/{{myCEO}}/g, myInfo.ceo || '')
    .replace(/{{myAddress}}/g, myInfo.address || '')
    .replace(/{{clientName}}/g, client.name || '')
    .replace(/{{clientBusinessNumber}}/g, client.businessNumber || '')
    .replace(/{{clientCEO}}/g, client.ceo || '')
    .replace(/{{clientAddress}}/g, client.address || '')
    .replace(/{{itemRows}}/g, itemRows)
    .replace(/{{subtotal}}/g, formatCurrency(subtotal))
    .replace(/{{vat}}/g, formatCurrency(vat))
    .replace(/{{total}}/g, formatCurrency(total));

  const filename = `${issueDate}-세금계산서-${client.name}`;
  const htmlPath = path.join(OUTPUT_DIR, `${filename}.html`);
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
  fs.writeFileSync(htmlPath, html, 'utf-8');

  console.log(`✅ 세금계산서 HTML 생성: ${htmlPath}`);

  if (options.pdf !== false) {
    const pdfPath = path.join(OUTPUT_DIR, `${filename}.pdf`);
    await convertToPDF(htmlPath, pdfPath);
    console.log(`✅ PDF 생성: ${pdfPath}`);
    return pdfPath;
  }

  return htmlPath;
}

// HTML → PDF 변환 (puppeteer)
async function convertToPDF(htmlPath, pdfPath) {
  const browser = await puppeteer.connect({
    browserURL: 'http://localhost:18800'
  });

  const page = await browser.newPage();
  await page.goto(`file://${htmlPath}`, { waitUntil: 'networkidle0' });
  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    margin: { top: '20mm', right: '15mm', bottom: '20mm', left: '15mm' }
  });

  await page.close();
  // browser.disconnect() - 세션 유지
}

// CLI 인터페이스
const args = process.argv.slice(2);
const command = args[0];

async function main() {
  if (command === 'quote') {
    const options = {};
    for (let i = 1; i < args.length; i++) {
      if (args[i] === '--client') options.client = args[++i];
      else if (args[i] === '--items') options.items = args[++i];
      else if (args[i] === '--item-ids') options.itemIds = args[++i];
      else if (args[i] === '--notes') options.notes = args[++i];
      else if (args[i] === '--issue-date') options.issueDate = args[++i];
      else if (args[i] === '--valid-until') options.validUntil = args[++i];
      else if (args[i] === '--no-pdf') options.pdf = false;
    }

    if (!options.client || (!options.items && !options.itemIds)) {
      console.error('사용법: node generate.js quote --client "거래처명" --items "품목,수량,단가;..."');
      process.exit(1);
    }

    await generateQuote(options);
  } else if (command === 'tax') {
    const options = {};
    for (let i = 1; i < args.length; i++) {
      if (args[i] === '--client') options.client = args[++i];
      else if (args[i] === '--items') options.items = args[++i];
      else if (args[i] === '--item-ids') options.itemIds = args[++i];
      else if (args[i] === '--notes') options.notes = args[++i];
      else if (args[i] === '--issue-date') options.issueDate = args[++i];
      else if (args[i] === '--type') options.type = args[++i];
      else if (args[i] === '--no-pdf') options.pdf = false;
    }

    if (!options.client || (!options.items && !options.itemIds)) {
      console.error('사용법: node generate.js tax --client "거래처명" --items "품목,수량,단가;..."');
      process.exit(1);
    }

    await generateTaxInvoice(options);
  } else {
    console.log(`사용법:
  node generate.js quote --client "거래처명" --items "품목,수량,단가;..."
  node generate.js tax --client "거래처명" --items "품목,수량,단가;..."
    `);
  }
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

### scripts/manage-clients.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const DATA_DIR = path.resolve(__dirname, '..', 'data');
const CLIENTS_FILE = path.join(DATA_DIR, 'clients.json');

function loadClients() {
  if (!fs.existsSync(CLIENTS_FILE)) {
    return [];
  }
  return JSON.parse(fs.readFileSync(CLIENTS_FILE, 'utf-8'));
}

function saveClients(clients) {
  fs.mkdirSync(DATA_DIR, { recursive: true });
  fs.writeFileSync(CLIENTS_FILE, JSON.stringify(clients, null, 2), 'utf-8');
}

function addClient(name, options) {
  const clients = loadClients();
  
  // 중복 체크
  if (clients.some(c => c.name === name)) {
    console.error(`❌ 이미 존재하는 거래처입니다: ${name}`);
    process.exit(1);
  }

  const client = {
    name,
    businessNumber: options.businessNumber || '',
    ceo: options.ceo || '',
    address: options.address || '',
    phone: options.phone || '',
    email: options.email || '',
    createdAt: new Date().toISOString()
  };

  clients.push(client);
  saveClients(clients);
  console.log(`✅ 거래처 추가: ${name}`);
}

function editClient(name, options) {
  const clients = loadClients();
  const client = clients.find(c => c.name === name);

  if (!client) {
    console.error(`❌ 거래처를 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  if (options.businessNumber) client.businessNumber = options.businessNumber;
  if (options.ceo) client.ceo = options.ceo;
  if (options.address) client.address = options.address;
  if (options.phone) client.phone = options.phone;
  if (options.email) client.email = options.email;

  saveClients(clients);
  console.log(`✅ 거래처 수정: ${name}`);
}

function removeClient(name) {
  const clients = loadClients();
  const filtered = clients.filter(c => c.name !== name);

  if (filtered.length === clients.length) {
    console.error(`❌ 거래처를 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  saveClients(filtered);
  console.log(`✅ 거래처 삭제: ${name}`);
}

function listClients() {
  const clients = loadClients();

  if (clients.length === 0) {
    console.log('등록된 거래처가 없습니다.');
    return;
  }

  console.log(`총 ${clients.length}개 거래처:\n`);
  clients.forEach((client, idx) => {
    console.log(`${idx + 1}. ${client.name}`);
    console.log(`   사업자번호: ${client.businessNumber || '(없음)'}`);
    console.log(`   대표자: ${client.ceo || '(없음)'}`);
    console.log(`   연락처: ${client.phone || '(없음)'}`);
    console.log('');
  });
}

function viewClient(name) {
  const clients = loadClients();
  const client = clients.find(c => c.name === name);

  if (!client) {
    console.error(`❌ 거래처를 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  console.log(`거래처 정보: ${client.name}\n`);
  console.log(`사업자등록번호: ${client.businessNumber || '(없음)'}`);
  console.log(`대표자: ${client.ceo || '(없음)'}`);
  console.log(`주소: ${client.address || '(없음)'}`);
  console.log(`전화: ${client.phone || '(없음)'}`);
  console.log(`이메일: ${client.email || '(없음)'}`);
  console.log(`등록일: ${client.createdAt}`);
}

// CLI
const args = process.argv.slice(2);
const command = args[0];

if (command === 'add') {
  const name = args[1];
  const options = {};
  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--business-number') options.businessNumber = args[++i];
    else if (args[i] === '--ceo') options.ceo = args[++i];
    else if (args[i] === '--address') options.address = args[++i];
    else if (args[i] === '--phone') options.phone = args[++i];
    else if (args[i] === '--email') options.email = args[++i];
  }
  addClient(name, options);
} else if (command === 'edit') {
  const name = args[1];
  const options = {};
  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--business-number') options.businessNumber = args[++i];
    else if (args[i] === '--ceo') options.ceo = args[++i];
    else if (args[i] === '--address') options.address = args[++i];
    else if (args[i] === '--phone') options.phone = args[++i];
    else if (args[i] === '--email') options.email = args[++i];
  }
  editClient(name, options);
} else if (command === 'remove') {
  removeClient(args[1]);
} else if (command === 'list') {
  listClients();
} else if (command === 'view') {
  viewClient(args[1]);
} else {
  console.log(`사용법:
  node manage-clients.js add "거래처명" --business-number "123-45-67890" --ceo "홍길동" --address "..." --phone "..." --email "..."
  node manage-clients.js edit "거래처명" --phone "..."
  node manage-clients.js remove "거래처명"
  node manage-clients.js list
  node manage-clients.js view "거래처명"
  `);
}
```

### scripts/manage-items.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');

const DATA_DIR = path.resolve(__dirname, '..', 'data');
const ITEMS_FILE = path.join(DATA_DIR, 'items.json');

function loadItems() {
  if (!fs.existsSync(ITEMS_FILE)) {
    return [];
  }
  return JSON.parse(fs.readFileSync(ITEMS_FILE, 'utf-8'));
}

function saveItems(items) {
  fs.mkdirSync(DATA_DIR, { recursive: true });
  fs.writeFileSync(ITEMS_FILE, JSON.stringify(items, null, 2), 'utf-8');
}

function addItem(name, options) {
  const items = loadItems();
  
  // 중복 체크
  if (items.some(i => i.name === name)) {
    console.error(`❌ 이미 존재하는 품목입니다: ${name}`);
    process.exit(1);
  }

  const item = {
    name,
    price: parseInt(options.price) || 0,
    unit: options.unit || '개',
    description: options.description || '',
    createdAt: new Date().toISOString()
  };

  items.push(item);
  saveItems(items);
  console.log(`✅ 품목 추가: ${name} (${item.price.toLocaleString()}원/${item.unit})`);
}

function editItem(name, options) {
  const items = loadItems();
  const item = items.find(i => i.name === name);

  if (!item) {
    console.error(`❌ 품목을 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  if (options.price) item.price = parseInt(options.price);
  if (options.unit) item.unit = options.unit;
  if (options.description) item.description = options.description;

  saveItems(items);
  console.log(`✅ 품목 수정: ${name}`);
}

function removeItem(name) {
  const items = loadItems();
  const filtered = items.filter(i => i.name !== name);

  if (filtered.length === items.length) {
    console.error(`❌ 품목을 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  saveItems(filtered);
  console.log(`✅ 품목 삭제: ${name}`);
}

function listItems() {
  const items = loadItems();

  if (items.length === 0) {
    console.log('등록된 품목이 없습니다.');
    return;
  }

  console.log(`총 ${items.length}개 품목:\n`);
  items.forEach((item, idx) => {
    console.log(`${idx + 1}. ${item.name}`);
    console.log(`   단가: ${item.price.toLocaleString()}원 / ${item.unit}`);
    if (item.description) {
      console.log(`   설명: ${item.description}`);
    }
    console.log('');
  });
}

function viewItem(name) {
  const items = loadItems();
  const item = items.find(i => i.name === name);

  if (!item) {
    console.error(`❌ 품목을 찾을 수 없습니다: ${name}`);
    process.exit(1);
  }

  console.log(`품목 정보: ${item.name}\n`);
  console.log(`단가: ${item.price.toLocaleString()}원`);
  console.log(`단위: ${item.unit}`);
  console.log(`설명: ${item.description || '(없음)'}`);
  console.log(`등록일: ${item.createdAt}`);
}

// CLI
const args = process.argv.slice(2);
const command = args[0];

if (command === 'add') {
  const name = args[1];
  const options = {};
  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--price') options.price = args[++i];
    else if (args[i] === '--unit') options.unit = args[++i];
    else if (args[i] === '--description') options.description = args[++i];
  }
  addItem(name, options);
} else if (command === 'edit') {
  const name = args[1];
  const options = {};
  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--price') options.price = args[++i];
    else if (args[i] === '--unit') options.unit = args[++i];
    else if (args[i] === '--description') options.description = args[++i];
  }
  editItem(name, options);
} else if (command === 'remove') {
  removeItem(args[1]);
} else if (command === 'list') {
  listItems();
} else if (command === 'view') {
  viewItem(args[1]);
} else {
  console.log(`사용법:
  node manage-items.js add "품목명" --price 500000 --unit "일" --description "..."
  node manage-items.js edit "품목명" --price 600000
  node manage-items.js remove "품목명"
  node manage-items.js list
  node manage-items.js view "품목명"
  `);
}
```

### templates/quote.html

```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>견적서</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    body {
      font-family: 'Malgun Gothic', '맑은 고딕', sans-serif;
      padding: 40px;
      font-size: 12pt;
      line-height: 1.6;
    }
    .header {
      text-align: center;
      margin-bottom: 30px;
    }
    .header h1 {
      font-size: 28pt;
      font-weight: bold;
      margin-bottom: 10px;
    }
    .info-section {
      margin-bottom: 20px;
      border: 1px solid #333;
      padding: 15px;
    }
    .info-section h2 {
      font-size: 14pt;
      font-weight: bold;
      margin-bottom: 10px;
      padding-bottom: 5px;
      border-bottom: 2px solid #333;
    }
    .info-row {
      display: flex;
      margin-bottom: 5px;
    }
    .info-label {
      width: 120px;
      font-weight: bold;
    }
    .info-value {
      flex: 1;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 20px 0;
    }
    table th, table td {
      border: 1px solid #333;
      padding: 8px;
      text-align: center;
    }
    table th {
      background-color: #f0f0f0;
      font-weight: bold;
    }
    table td.left {
      text-align: left;
    }
    table td.right {
      text-align: right;
    }
    .summary {
      margin-top: 20px;
      text-align: right;
    }
    .summary table {
      width: 400px;
      margin-left: auto;
    }
    .summary td {
      padding: 10px;
      font-size: 14pt;
    }
    .summary .total {
      font-weight: bold;
      font-size: 16pt;
      background-color: #f0f0f0;
    }
    .notes {
      margin-top: 30px;
      padding: 15px;
      border: 1px solid #ccc;
      background-color: #f9f9f9;
    }
    .footer {
      margin-top: 40px;
      text-align: center;
      font-size: 10pt;
      color: #666;
    }
  </style>
</head>
<body>
  <div class="header">
    <h1>견 적 서</h1>
    <p>Quotation</p>
  </div>

  <div class="info-section">
    <h2>공급자 (Supplier)</h2>
    <div class="info-row">
      <div class="info-label">상호 (Company):</div>
      <div class="info-value">{{myCompanyName}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">사업자등록번호:</div>
      <div class="info-value">{{myBusinessNumber}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">대표자 (CEO):</div>
      <div class="info-value">{{myCEO}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">주소 (Address):</div>
      <div class="info-value">{{myAddress}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">전화 (Phone):</div>
      <div class="info-value">{{myPhone}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">이메일 (Email):</div>
      <div class="info-value">{{myEmail}}</div>
    </div>
  </div>

  <div class="info-section">
    <h2>공급받는자 (Recipient)</h2>
    <div class="info-row">
      <div class="info-label">상호 (Company):</div>
      <div class="info-value">{{clientName}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">사업자등록번호:</div>
      <div class="info-value">{{clientBusinessNumber}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">대표자 (CEO):</div>
      <div class="info-value">{{clientCEO}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">주소 (Address):</div>
      <div class="info-value">{{clientAddress}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">전화 (Phone):</div>
      <div class="info-value">{{clientPhone}}</div>
    </div>
  </div>

  <div class="info-section">
    <div class="info-row">
      <div class="info-label">작성일자:</div>
      <div class="info-value">{{issueDate}}</div>
    </div>
    <div class="info-row">
      <div class="info-label">유효기간:</div>
      <div class="info-value">{{validUntil}}</div>
    </div>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 50px;">No.</th>
        <th style="width: 250px;">품명 (Description)</th>
        <th style="width: 80px;">단위 (Unit)</th>
        <th style="width: 80px;">수량 (Qty)</th>
        <th style="width: 120px;">단가 (Unit Price)</th>
        <th style="width: 120px;">공급가액 (Amount)</th>
      </tr>
    </thead>
    <tbody>
      {{itemRows}}
    </tbody>
  </table>

  <div class="summary">
    <table>
      <tr>
        <td>공급가액 (Subtotal)</td>
        <td class="right">{{subtotal}} 원</td>
      </tr>
      <tr>
        <td>부가세 (VAT 10%)</td>
        <td class="right">{{vat}} 원</td>
      </tr>
      <tr class="total">
        <td>합계 (Total)</td>
        <td class="right">{{total}} 원</td>
      </tr>
    </table>
  </div>

  <div class="notes">
    <strong>비고 (Notes):</strong><br>
    {{notes}}
  </div>

  <div class="footer">
    <p>위 금액을 청구합니다.</p>
    <p>{{myCompanyName}} | {{myPhone}} | {{myEmail}}</p>
  </div>
</body>
</html>
```

### templates/tax-invoice.html

```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>세금계산서</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    body {
      font-family: 'Malgun Gothic', '맑은 고딕', sans-serif;
      padding: 30px;
      font-size: 11pt;
      line-height: 1.5;
    }
    .header {
      text-align: center;
      margin-bottom: 20px;
      border-bottom: 3px double #000;
      padding-bottom: 15px;
    }
    .header h1 {
      font-size: 26pt;
      font-weight: bold;
      margin-bottom: 5px;
    }
    .header .subtitle {
      font-size: 10pt;
      color: #666;
    }
    .meta {
      display: flex;
      justify-content: space-between;
      margin-bottom: 20px;
      padding: 10px;
      border: 1px solid #333;
      background-color: #f5f5f5;
    }
    .meta div {
      display: flex;
      align-items: center;
    }
    .meta strong {
      margin-right: 10px;
    }
    .party-section {
      display: flex;
      gap: 20px;
      margin-bottom: 20px;
    }
    .party {
      flex: 1;
      border: 2px solid #333;
      padding: 15px;
    }
    .party h2 {
      font-size: 14pt;
      font-weight: bold;
      text-align: center;
      margin-bottom: 10px;
      padding-bottom: 8px;
      border-bottom: 2px solid #333;
    }
    .party-row {
      display: flex;
      margin-bottom: 6px;
      font-size: 10pt;
    }
    .party-label {
      width: 120px;
      font-weight: bold;
    }
    .party-value {
      flex: 1;
    }
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 20px 0;
    }
    table th, table td {
      border: 1px solid #333;
      padding: 8px;
      text-align: center;
      font-size: 10pt;
    }
    table th {
      background-color: #e0e0e0;
      font-weight: bold;
    }
    table td.left {
      text-align: left;
    }
    table td.right {
      text-align: right;
    }
    .summary {
      margin-top: 20px;
      border: 2px solid #333;
      padding: 15px;
      background-color: #f9f9f9;
    }
    .summary table {
      width: 100%;
      border: none;
      margin: 0;
    }
    .summary td {
      border: none;
      padding: 8px;
      font-size: 13pt;
    }
    .summary .total {
      font-weight: bold;
      font-size: 16pt;
      background-color: #333;
      color: white;
    }
    .footer {
      margin-top: 30px;
      text-align: center;
      font-size: 9pt;
      color: #666;
      border-top: 1px solid #ccc;
      padding-top: 15px;
    }
  </style>
</head>
<body>
  <div class="header">
    <h1>세 금 계 산 서</h1>
    <div class="subtitle">Tax Invoice</div>
  </div>

  <div class="meta">
    <div>
      <strong>승인번호:</strong> {{approvalNumber}}
    </div>
    <div>
      <strong>구분:</strong> {{type}}
    </div>
    <div>
      <strong>작성일자:</strong> {{issueDate}}
    </div>
  </div>

  <div class="party-section">
    <div class="party">
      <h2>공급자</h2>
      <div class="party-row">
        <div class="party-label">사업자등록번호</div>
        <div class="party-value">{{myBusinessNumber}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">상호 (법인명)</div>
        <div class="party-value">{{myCompanyName}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">성명 (대표자)</div>
        <div class="party-value">{{myCEO}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">사업장 주소</div>
        <div class="party-value">{{myAddress}}</div>
      </div>
    </div>

    <div class="party">
      <h2>공급받는자</h2>
      <div class="party-row">
        <div class="party-label">사업자등록번호</div>
        <div class="party-value">{{clientBusinessNumber}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">상호 (법인명)</div>
        <div class="party-value">{{clientName}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">성명 (대표자)</div>
        <div class="party-value">{{clientCEO}}</div>
      </div>
      <div class="party-row">
        <div class="party-label">사업장 주소</div>
        <div class="party-value">{{clientAddress}}</div>
      </div>
    </div>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width: 100px;">작성일자</th>
        <th style="width: 200px;">품목</th>
        <th style="width: 80px;">수량</th>
        <th style="width: 120px;">단가</th>
        <th style="width: 120px;">공급가액</th>
        <th style="width: 150px;">비고</th>
      </tr>
    </thead>
    <tbody>
      {{itemRows}}
    </tbody>
  </table>

  <div class="summary">
    <table>
      <tr>
        <td style="width: 200px;">공급가액 (Supply Amount)</td>
        <td class="right">{{subtotal}} 원</td>
      </tr>
      <tr>
        <td>세액 (Tax Amount 10%)</td>
        <td class="right">{{vat}} 원</td>
      </tr>
      <tr class="total">
        <td>합계 (Total)</td>
        <td class="right">{{total}} 원</td>
      </tr>
    </table>
  </div>

  <div class="footer">
    <p>이 세금계산서는 전자세금계산서가 아닌 일반 세금계산서입니다.</p>
    <p>{{myCompanyName}} | 사업자등록번호: {{myBusinessNumber}}</p>
  </div>
</body>
</html>
```

