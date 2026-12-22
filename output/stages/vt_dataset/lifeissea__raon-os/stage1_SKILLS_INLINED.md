---
name: raon-os
version: 0.7.10
description: "AI-powered startup companion for Korean founders. Evaluate business plans, match government funding programs (TIPS/DeepTech/Global TIPS), connect with 3,972+ TIPS-selected startups, get investor recommendations, and integrate with Kakao i OpenBuilder. Features Agentic RAG (HyDE, Multi-Query, CRAG), structured extraction, and Track B financial matching."
metadata:
  openclaw:
    env:
      - name: GEMINI_API_KEY
        description: "Google Gemini API key (recommended for embeddings + LLM)"
        required: false
      - name: OPENROUTER_API_KEY
        description: "OpenRouter API key (multi-model access)"
        required: false
      - name: ANTHROPIC_API_KEY
        description: "Anthropic Claude API key"
        required: false
      - name: OPENAI_API_KEY
        description: "OpenAI API key"
        required: false
      - name: KAKAO_CALLBACK_SECRET
        description: "Kakao i OpenBuilder webhook HMAC secret (optional)"
        required: false
      - name: RAON_API_URL
        description: "Managed API endpoint (optional, for SaaS mode)"
        required: false
      - name: RAON_API_KEY
        description: "Managed API key (optional, for SaaS mode)"
        required: false
    requires:
      bins: ["python3", "node"]
    notes: "At least one LLM API key (GEMINI, OPENROUTER, ANTHROPIC, or OPENAI) is recommended. Falls back to local Ollama if no keys are set. API keys are stored in ~/.openclaw/.env (user-managed, chmod 600 recommended). The skill includes a local HTTP server (port 8400) and crawlers for public government data collection."
---

# Raon OS — Startup Companion (v0.7.10)

## 설치 요구사항

- **Python 3.9+** (macOS 기본 내장, 별도 설치 불필요)
- **Node.js 18+** (`npx @yeomyeonggeori/raon-os` 실행용)
- **LLM API 키** (아래 중 하나, 우선순위 순):

| 환경변수 | 설명 | 비고 |
|----------|------|------|
| `OPENROUTER_API_KEY` | **1순위** — OpenClaw 지원 모든 모델 | 추천 |
| `GEMINI_API_KEY` | **2순위** — Google Gemini + 임베딩 | |
| `ANTHROPIC_API_KEY` | **3순위** — Claude | |
| `OPENAI_API_KEY` | **4순위** — GPT + 임베딩 | |
| Ollama 로컬 | 자동 감지 (키 없을 때) | 선택 — `raon.sh install-model` |

- **벡터 검색**: `GEMINI_API_KEY` 또는 `OPENAI_API_KEY` 있으면 자동 활성화. 없으면 BM25 키워드 검색으로 동작.

## 빠른 시작

```bash
# 1. OpenClaw 설치
npm install -g openclaw

# 2. 스킬 설치
openclaw skill install @yeomyeonggeori/raon-os

# 3. API 키 설정 (권장: OpenRouter)
echo "OPENROUTER_API_KEY=your-openrouter-key" >> ~/.openclaw/.env
chmod 600 ~/.openclaw/.env  # 보안: 소유자만 읽기/쓰기

# 4. 모델 override (선택) — 기본은 프로바이더별 최적 모델 자동 선택
echo "RAON_MODEL=anthropic/claude-opus-4-5" >> ~/.openclaw/.env

# 5. 연결 테스트
python3 scripts/raon_llm.py --detect
```

## LLM 설정 (`raon_llm.py`)

모든 API 키는 `~/.openclaw/.env` 에 저장 (환경변수 우선):

```bash
# ~/.openclaw/.env 예시
OPENROUTER_API_KEY=<your-key>   # 1순위 (추천)
GEMINI_API_KEY=<your-key>          # 2순위 + 임베딩
ANTHROPIC_API_KEY=<your-key>       # 3순위
OPENAI_API_KEY=<your-key>              # 4순위 + 임베딩
RAON_MODEL=google/gemini-2.5-flash  # 모델 강제 지정 (선택)
RAON_LLM_PROVIDER=openrouter       # 프로바이더 강제 지정 (선택)
```

스타트업 파운더를 위한 AI 동료. 아이디어를 사업으로 만드는 전 과정을 지원한다.

## 기능

### 1. biz-plan — 사업계획서 평가
사업계획서(PDF/텍스트)를 분석하여 점수 + 개선안을 제공한다.

```bash
# PDF 평가
{baseDir}/scripts/raon.sh biz-plan evaluate --file /path/to/plan.pdf

# 텍스트 평가
{baseDir}/scripts/raon.sh biz-plan evaluate --text "사업 아이디어 설명..."

# JSON 형식 출력
{baseDir}/scripts/raon.sh biz-plan evaluate --file /path/to/plan.pdf --json

# 결과를 파일로 저장
{baseDir}/scripts/raon.sh biz-plan evaluate --file /path/to/plan.pdf --output result.md

# 두 사업계획서 비교 분석
{baseDir}/scripts/raon.sh biz-plan evaluate --file plan_a.pdf --file plan_b.pdf

# 개선안 생성
{baseDir}/scripts/raon.sh biz-plan improve --file /path/to/plan.pdf

# 평가 히스토리 조회
{baseDir}/scripts/raon.sh history
```

**평가 항목:**
- 문제 정의 및 솔루션 적합성
- 시장 규모 및 경쟁 분석
- 비즈니스 모델 타당성
- 팀 역량
- 재무 계획
- 기술 차별성

**출력:** 100점 만점 종합 점수 + 항목별 점수 + 구체적 개선 제안

### 2. gov-funding — 정부 지원사업 매칭
스타트업 프로필 기반으로 적합한 정부 지원사업을 추천한다.

```bash
# 매칭 (사업계획서 기반)
{baseDir}/scripts/raon.sh gov-funding match --file /path/to/plan.pdf

# 매칭 (키워드 기반)
{baseDir}/scripts/raon.sh gov-funding match --industry "AI/SaaS" --stage "early" --region "서울"

# 지원사업 상세 정보
{baseDir}/scripts/raon.sh gov-funding info --program "TIPS"

# 지원서 초안 생성
{baseDir}/scripts/raon.sh gov-funding draft --program "TIPS" --file /path/to/plan.pdf

# 지원 준비 체크리스트
{baseDir}/scripts/raon.sh gov-funding checklist --program "TIPS" --file /path/to/plan.pdf
```

**지원 프로그램:** TIPS, K-Startup 그랜드챌린지, 창업성장기술개발, 예비창업패키지, 초기창업패키지 등

### 3. investor-match — 투자자 매칭 (추후 연동)
스타트업 단계/산업에 맞는 투자자를 추천한다.

```bash
# 투자자 추천
{baseDir}/scripts/raon.sh investor-match --stage "pre-a" --industry "AI" --amount "1M"
```

## PDF 처리 (중요)

사용자가 PDF를 직접 보내면 바이너리가 프롬프트에 들어가 토큰 한도를 초과한다.
**반드시 텍스트 추출 후 평가해야 한다.**

```bash
# 방법 1: evaluate.py가 내부에서 PDF 텍스트 추출
{baseDir}/scripts/raon.sh biz-plan evaluate --file /path/to/plan.pdf

# 방법 2: 전처리 스크립트
scripts/pdf-evaluate.sh /path/to/plan.pdf
```

**OpenClaw에서 PDF 파일이 첨부된 경우:**
1. PDF가 media/inbound/에 저장됨
2. PDF를 프롬프트에 인라인하지 말 것 (토큰 폭발)
3. exec 도구로 evaluate.py --file <경로>를 실행하여 평가
4. 결과를 사용자에게 전달

## 사용 흐름

일반적인 파운더 여정:

```
1. "내 사업계획서 평가해줘" → biz-plan evaluate
2. "어떻게 고치면 돼?" → biz-plan improve
3. "이걸로 지원할 수 있는 정부사업 있어?" → gov-funding match
4. "TIPS 지원서 초안 만들어줘" → gov-funding draft
5. "투자자도 연결해줘" → investor-match
```

## Investor Match

```bash
raon.sh investor-match profile --file <pdf>
# or
curl -X POST http://localhost:8400/v1/investor ...
```

투자자 관점에서 사업계획서를 분석하고 매력도 프로필을 생성한다.
- Deal Summary (1분 요약)
- 타겟 투자자 유형 (Seed/Pre-A, Sector)
- Investment Highlights & Red Flags
- 피칭 팁

## HTTP API 서버

로컬 REST API 서버를 띄워 웹챗이나 외부 서비스에서 연동할 수 있다:

```bash
raon.sh serve           # 기본 포트 8400
raon.sh serve 9000      # 커스텀 포트
```

엔드포인트:
- `GET /health` — 헬스체크
- `GET /v1/modes` — 지원 모드 목록
- `POST /v1/evaluate` — 사업계획서 평가
- `POST /v1/improve` — 사업계획서 개선
- `POST /v1/match` — 정부 지원사업 매칭
- `POST /v1/draft` — 지원서 초안 (program 필수)
- `POST /v1/checklist` — 지원 준비 점검 (program 필수)
- `POST /v1/investor` — 투자자 프로필 분석

요청 예시:
```bash
curl -X POST http://localhost:8400/v1/evaluate \
  -H "Content-Type: application/json" \
  -d '{"text": "사업계획서 내용..."}'
```

CORS 지원됨 (웹 프론트엔드 연동 가능).

## API 연동

현재 버전은 로컬 분석 (LLM 기반 RAG)으로 동작한다.
K-Startup AI API 연동 시 환경변수 설정:

```bash
export RAON_API_URL="https://api.k-startup.ai"
export RAON_API_KEY="your-api-key"
```

API가 설정되지 않으면 로컬 LLM + RAG 파이프라인으로 폴백한다.

## 평가 기준 참고

정부 지원사업별 심사 기준은 references/ 디렉토리 참조:
- `references/tips-criteria.md` — TIPS 심사 기준
- `references/gov-programs.md` — 주요 정부 지원사업 목록 및 자격 요건

---

## ⚠️ Security & Data Flow

### Credential Protection
- 모든 API 키는 `~/.openclaw/.env`에 저장 (`chmod 600` 권장)
- 패키지에 실제 키값은 **절대 포함되지 않음**

### Data Transmission
- **기본 모드 (로컬)**: 모든 데이터가 로컬에서 처리됨 (Ollama LLM + 로컬 RAG)
- **SaaS 모드** (`RAON_API_URL` 설정 시): 평가 요청/PDF 텍스트가 해당 서버로 전송됨
  - ⚠️ 신뢰할 수 있는 엔드포인트만 설정하세요
- **Supabase** (`SUPABASE_URL` 설정 시): 피드백/사용량 데이터가 저장됨
  - `SUPABASE_SERVICE_KEY`는 고권한 키이므로 신중히 설정

### Server Security
- `/api/keys/*` 엔드포인트는 **localhost 전용** (관리자 API)
- 외부 노출 시 반드시 nginx 리버스 프록시 + 접근 제어 사용
- 카카오 웹훅: HTTP 200 반환은 카카오 플랫폼 요구사항 (재시도 방지)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v0.7.6 (2026-02-18)
### New Features — 소상공인 Track B + 금융맵 + 카카오톡 연동

- **`scripts/track_classifier.py`**: 트랙 자동 감지 모듈
  - `TrackClassifier.classify()`: 키워드 매칭 우선 → LLM 분류 폴백
  - Track A (기술창업/벤처), Track B (소상공인/로컬), Track AB (혼합)
  - `TRACK_B_KEYWORDS` / `TRACK_A_KEYWORDS` / `TRACK_AB_KEYWORDS` 키워드 사전
  - `get_track_prompt()`: 트랙별 평가 시스템 프롬프트 반환
  - `TRACK_B_SYSTEM_PROMPT`: 소상공인 전용 (5항목, 쉬운 언어, 기술성 기준 제외)

- **`scripts/financial_map.py`**: 융자/보증/크라우드펀딩 정보 제공
  - `FINANCIAL_PRODUCTS`: 6종 금융 상품 (KODIT, KIBO, 소진공, Wadiz, TIPS 등)
  - `FinancialMap.match()`: 트랙 + 키워드 + need_loan 기반 상품 매칭
  - `FinancialMap.format_recommendation()`: LLM 맞춤형 추천 텍스트 생성
  - `FinancialMap.get_summary()`: 트랙별 금융 지원 요약

- **`scripts/crawlers/semas_crawler.py`**: 소진공 지원사업 크롤러
  - robots.txt 확인 후 1.5초 딜레이 적용
  - 공고 목록 → 상세 페이지 파싱 → eval_data/semas_programs.jsonl APPEND

- **`scripts/crawlers/financial_crawler.py`**: KODIT/KIBO URL 유효성 체크 크롤러
  - FINANCIAL_PRODUCTS 전체 URL HEAD 요청으로 상태 확인
  - 금리 변동 감지 + eval_data/financial_products_updated.json 저장

- **`scripts/kakao_webhook.py`**: 카카오 i 오픈빌더 웹훅 서버 (핵심!)
  - `KakaoWebhook.process()`: utterance → 트랙 감지 → RAG/LLM → 카카오 응답
  - `KakaoWebhook.format_response()`: 900자 분할, 최대 5개 outputs
  - `KakaoWebhook.verify_signature()`: HMAC-SHA1 서명 검증
  - `KakaoWebhook.get_quick_buttons()`: 트랙별 빠른 응답 버튼
  - user_id 기반 세션 관리 (최대 20턴)

- **`scripts/server.py`**: `/kakao` POST 엔드포인트 추가
  - `RaonHandler._handle_kakao()`: 카카오 웹훅 처리
  - AgenticRAG 연동 (store 있을 때), LLM 폴백
  - 에러 발생 시에도 카카오 200 응답 보장

- **`scripts/evaluate.py`**: Track B 분기 추가
  - `evaluate()`: 트랙 자동 감지 → Track B/A 분기
  - `evaluate_track_b()`: 소상공인 전용 5항목 평가
  - `evaluate_track_a()`: 기존 TIPS 기준 평가 (하위 호환)
  - `TRACK_B_EVAL_PROMPT`: 쉬운 언어, 기술성 기준 제외

- **`KAKAO_SETUP.md`**: 카카오 i 오픈빌더 연동 3단계 가이드

### Tests
- `test_kakao.py`: 39개 테스트 (37 passed, 2 LLM-required skipped)
  - TrackClassifier: 10개 (키워드/LLM 분류, 치킨→B, AI SaaS→A, 푸드테크→AB)
  - FinancialMap: 8개 (트랙별 필터링, 추천 포맷)
  - KakaoWebhook.format_response: 6개 (1000자 분할, 버튼, outputs 제한)
  - KakaoWebhook.verify_signature: 4개 (HMAC 검증)
  - KakaoWebhook.process: 7개 (웹훅 처리, 세션, 버튼)
  - evaluate.py: 3개 (Track B 프롬프트, 함수 존재 확인)

---

## v0.7.5 (2026-02-18)
### New Features — Agentic RAG (Phase 1+2)
- **`agentic_rag.py`**: Agentic RAG 오케스트레이션 레이어
  - `QueryRouter`: LLM 기반 질문 유형 분류 (factual/search/realtime/multistep), heuristic 폴백
  - `HyDE`: Hypothetical Document Embeddings — 가상 문서로 실제 문서 검색 (미스매치 해결)
  - `Multi-Query RAG Fusion`: 3가지 변형 쿼리 + Reciprocal Rank Fusion (RRF)
  - `Speculative RAG`: 초안 답변 → 검증 쿼리 → 실제 문서 검색
  - `Recursive RAG (ReFRAG)`: CRAG Critic 미달 시 쿼리 리파인 후 재검색 (최대 3회)
  - `CRAG Critic`: LLM 기반 검색 결과 품질 평가 (relevant/sufficient/confident)
  - `Tools`: search_gov_programs (structured filter), check_eligibility, fetch_realtime (urllib)
  - `AgenticRAG.run()`: 전략별 검색 → CRAG 평가 → 재시도 → 최종 답변
- **`structured_extractor.py`**: 정부공고 JSON 스키마 추출기
  - `GOV_PROGRAM_SCHEMA`: program_name, operator, eligibility, excluded, budget_won, deadline, ...
  - `extract_program_schema()`: LLM 추출 + 규칙 기반 폴백
  - `filter_programs()`: 하드 필터 (deadline, excluded) + 소프트 랭킹 (industry, keywords)
- **`server.py`**: `/v1/chat` 엔드포인트에 AgenticRAG 연동
  - AgenticRAG import 실패 시 기존 Ollama 폴백 (try/except)
  - 응답에 `strategy` 필드 추가 (factual/search/realtime/multistep)

### Tests
- `test_agentic_rag.py`: 20개 테스트 (20 passed)
- 전체: 143 passed (기존 3개 test_rerank.py 실패는 pre-existing)

---

## v0.7.0 (2026-02-18)
### New Features
- **Data Collection Pipeline**: Multi-source crawler system
  - JointTIPS crawler — 3,972 TIPS-selected startups (2015~2024)
  - TheVC crawler — VC/accelerator profiles (Nuxt HTML parsing)
  - NextUnicorn crawler — Support programs via open API
  - DDG-based InnoForest data collection
  - `scripts/data_to_content.py` — Auto-generates SNS content from collected data
- **RAG Expansion**: 532 chunks across 7 data sources (7.2MB vector store)
  - New sources: thevc_investors, nextunicorn_programs, tips_companies_jointips

### Bug Fixes
- **Python 3.9 compatibility**: `from __future__ import annotations` in rag_pipeline.py
- **Gemini API endpoint**: Fixed 404 by using `gemini-2.5-flash-lite` model name

### Improvements
- **Cron timeouts**: All SNS upload crons bumped 300s→600s (prevents false timeouts)
- **Content pipeline**: `data-to-content-daily` cron at 08:00 KST

---

## v0.6.2 (2026-02-18)
### New Features
- Full-page web app (`raon-chat.html`) — dark mode, glassmorphism, 6 modes
- YC RFS idea recommendation — 62 ideas, CLI + API
- API key authentication (BYOK free + Managed paid)
- `data_to_content.py` initial version

### Bug Fixes
- `history.jsonl` not written by `/v1/evaluate` API endpoint — fixed
- FakeHandler missing `client_address`/`headers` in tests — fixed
- Score mismatch: `fix_score_text()` clamps sub-items, recalculates totals

### Tests
- 126 tests passing

---

## v0.6.1 (2026-02-17)
### New Features
- Gamification system (XP, levels, badges)
- DM auto-reply integration (Ollama + Gemini fallback)
- Ollama timeout 120s→300s

### Bug Fixes
- Cron state path fix (`~/.openclaw/cron/jobs.json`)
- XP sync: first sync grants XP for past successful runs

---

## v0.6.0 (2026-02-16)
### New Features
- RAG pipeline v2: bge-m3 + BM25 hybrid search (Top-1 accuracy 0%→100%)
- Reranker module (LLM-based Top-10→Top-3)
- Eval ground truth: 50 entries, F1 + confusion matrix
- Multi-turn conversational evaluation
- Valuation module (Scorecard/Berkus/Revenue Multiple)
- Morpheme analysis (kiwipiepy + bigram fallback)

### KAKAO_SETUP.md

# 카카오 i 오픈빌더 연동 가이드

## 필요 환경변수

```
KAKAO_CALLBACK_SECRET=your-secret  # 선택사항 (보안 강화용)
```

## 설정 순서

1. **https://i.kakao.com** 에서 카카오 비즈니스 계정으로 봇 생성
2. 좌측 메뉴 "시나리오" → **"폴백 블록"** 선택
3. 블록 상세에서 "스킬" 탭 → **"스킬 서버 URL"** 에 입력:
   ```
   http://your-server:8400/kakao
   ```
4. (선택) 채널 연결: 카카오채널 관리자센터 → 봇 연결

## 로컬 테스트 (ngrok 사용)

```bash
# 1. Raon OS 서버 실행
python3 scripts/server.py --port 8400

# 2. ngrok으로 외부 노출
ngrok http 8400

# 3. ngrok이 출력한 URL/kakao 를 오픈빌더 스킬 서버 URL에 입력
# 예: https://abc123.ngrok.io/kakao
```

## 환경변수 설정

```bash
echo "KAKAO_CALLBACK_SECRET=옵션값" >> ~/.openclaw/.env
```

## 웹훅 테스트 (curl)

```bash
curl -X POST http://localhost:8400/kakao \
  -H "Content-Type: application/json" \
  -d '{
    "userRequest": {
      "utterance": "치킨집 창업하고 싶어요",
      "user": {"id": "test_user_001"}
    },
    "bot": {"id": "test_bot"},
    "intent": {"name": "폴백 블록"}
  }'
```

## 응답 형식 (카카오 오픈빌더 v2)

```json
{
  "version": "2.0",
  "template": {
    "outputs": [
      {"simpleText": {"text": "라온의 응답 텍스트"}}
    ],
    "quickReplies": [
      {"label": "융자/보증 알아보기", "action": "message", "messageText": "융자/보증 알아보기"},
      {"label": "지원사업 찾기", "action": "message", "messageText": "지원사업 찾기"},
      {"label": "처음부터", "action": "message", "messageText": "처음부터"}
    ]
  }
}
```

## 트랙 자동 감지

| 키워드 예시 | 감지 트랙 | 평가 기준 |
|------------|-----------|-----------|
| 치킨집, 카페, 음식점, 소상공인 | Track B | 입지/경험/차별화/자금/지역 (100점) |
| AI, SaaS, TIPS, 바이오, 반도체 | Track A | 기술성/시장성/사업성/팀역량 (100점) |
| 푸드테크, 뷰티테크, O2O | Track AB | Track B 기준 우선 적용 |

## 금융 상품 연동

사용자가 "대출", "보증", "융자", "자금" 등을 질문하면 자동으로 금융맵 매칭:

- **Track B**: 소상공인 정책자금(소진공), 청년창업 특례보증(KODIT), Wadiz 크라우드펀딩
- **Track A**: TIPS(중기부), 기술보증(KIBO), 청년창업 특례보증(KODIT)
- **Track AB**: 위 모두 포함

## 운영 주의사항

1. **카카오는 반드시 200 응답** — 에러도 정상 응답(simpleText)으로 반환
2. **텍스트 1000자 제한** — 자동으로 900자씩 분할 (최대 5개 outputs)
3. **빠른 응답 버튼 최대 5개** — 트랙별로 자동 설정
4. **세션 관리** — user.id 기반으로 대화 히스토리 유지 (최대 20턴)

### README.md

# 🌅 Raon OS

**스타트업의 첫 번째 AI 동료 — 아이디어를 사업으로 만드는 OS**

[![npm](https://img.shields.io/npm/v/@yeomyeonggeori/raon-os?color=f59e0b&label=npm)](https://www.npmjs.com/package/@yeomyeonggeori/raon-os)
[![license](https://img.shields.io/npm/l/@yeomyeonggeori/raon-os?color=22c55e)](./LICENSE)

> 사업계획서 평가부터 정부 지원사업 매칭, 투자자 연결까지.
> 한국 스타트업 파운더를 위한 AI Companion Skill.

---

## ✨ Features

| 기능 | 설명 | 상태 |
|------|------|------|
| 📄 **사업계획서 평가** | PDF/텍스트 → 100점 만점 종합 점수 + 항목별 개선안 | ✅ |
| 🏛️ **정부 지원사업 매칭** | TIPS, 예비창업패키지 등 최적 프로그램 추천 (가중치 스코어링) | ✅ |
| 📝 **지원서 초안** | 사업계획서 기반 정부 지원사업 지원서 자동 생성 | ✅ |
| 🔄 **다중 문서 비교** | 2개 이상 사업계획서 비교 분석 | ✅ |
| 🔍 **RAG 하이브리드 검색** | bge-m3 벡터 + BM25 키워드 매칭 — 한국어 프로그램명 정확 검색 | ✅ |
| 🔁 **Reranker** | LLM 기반 Top-10 → Top-3 재정렬 (`--rerank`) | ✅ |
| 🔤 **형태소 분석** | kiwipiepy 한국어 BM25 토크나이저 — 조사/어미 분리로 검색 정확도 향상 | ✅ |
| 💬 **멀티턴 대화형 평가** | interactive CLI + `/v1/chat` API 세션 — 대화로 사업계획 개선 | ✅ |
| 💰 **기업 밸류에이션** | Scorecard/Berkus/Revenue Multiple + 한국 시장 보정 | ✅ |
| 📊 **Eval Pipeline** | LLM 평가 vs 실제 심사결과 정확도 검증 | ✅ |
| 📊 **JSON 출력** | `--json` 옵션으로 구조화된 데이터 반환 | ✅ |
| 📁 **파일 저장** | `--output result.md`로 결과 파일 저장 | ✅ |
| 📜 **히스토리** | 평가 이력 자동 기록 + `history` 명령어 조회 | ✅ |
| 🎯 **온보딩** | 첫 실행 시 환경 자동 감지 + 가이드 | ✅ |
| 💰 **투자자 프로필 분석** | 투자자 관점 매력도 분석 + Deal Summary + Red Flags | ✅ |
| 🌐 **HTTP API 서버** | `raon.sh serve` — REST API로 웹챗/외부 서비스 연동 | ✅ |

## 🚀 Quick Start

### OpenClaw 스킬로 설치

```bash
# OpenClaw에서 바로 사용
clawhub install @yeomyeonggeori/raon-os
```

### CLI로 직접 사용

```bash
# 사업계획서 평가
raon.sh biz-plan evaluate --file 사업계획서.pdf

# 대화형 평가 (멀티턴)
raon.sh biz-plan interactive --file plan.pdf

# JSON 형식 출력
raon.sh biz-plan evaluate --file 사업계획서.pdf --json

# 결과를 파일로 저장
raon.sh biz-plan evaluate --file 사업계획서.pdf --output result.md

# 두 사업계획서 비교 분석
raon.sh biz-plan evaluate --file plan_a.pdf --file plan_b.pdf

# 정부 지원사업 매칭 (가중치 스코어링)
raon.sh gov-funding match --industry "AI/SaaS" --stage "early"

# TIPS 심사 기준 확인
raon.sh gov-funding info --program "TIPS"

# 지원서 초안 생성
raon.sh gov-funding draft --program "TIPS" --file 사업계획서.pdf

# 기업 밸류에이션
raon.sh valuation estimate --stage seed --industry ai --tips

# 투자자 관점 프로필 분석
raon.sh investor-match profile --file 사업계획서.pdf

# RAG 검색 + Reranker
python3 rag_pipeline.py search --query "TIPS" --rerank

# HTTP API 서버 수동 실행
python3 scripts/server.py       # 기본 포트 8400

# 시스템 자동시작 설정 (선택)
bash scripts/install-service.sh

# 평가 히스토리 조회
raon.sh history
```

## 📊 평가 항목

사업계획서를 6가지 핵심 항목으로 분석합니다:

```
1. 문제 정의 및 솔루션 적합성
2. 시장 규모 및 경쟁 분석
3. 비즈니스 모델 타당성
4. 팀 역량
5. 재무 계획
6. 기술 차별성
```

정부 심사위원 기준 + 500+ 스타트업 평가 데이터 기반.

## 💰 기업 밸류에이션

초기 스타트업을 위한 3가지 밸류에이션 방법론을 지원합니다:

| 방법론 | 설명 | 적합 단계 |
|--------|------|-----------|
| **Scorecard** | 엔젤 투자 평균 밸류 대비 팀·시장·제품 등 6개 항목 가중 비교 | Pre-seed / Seed |
| **Berkus** | 기술 리스크 5개 축(아이디어·프로토타입·팀·전략적 관계·매출) 각 최대 ₩1B | Pre-revenue |
| **Revenue Multiple** | 업종별 매출 배수 × 연간 매출/ARR | Seed+ (매출 발생) |

모든 방법론에 **한국 시장 보정**이 적용됩니다:
- 한국 VC 평균 밸류에이션 데이터 반영
- TIPS 선정 여부에 따른 프리미엄 (`--tips`)
- 업종별 국내 비교 기업 벤치마크

## 🏛️ 정부 지원사업 프로그램

| 프로그램 | 총 예산 | 규모 | 대상 |
|----------|--------|------|------|
| TIPS (창업성장기술개발) | 7,864억 | 최대 8억원 | 창업 7년 이내 (신산업 10년) |
| 초격차 스타트업 프로젝트 | 1,456억 | - | 딥테크 업력 10년 이내 |
| 민관공동창업자발굴육성 | 1,237억 | - | 투자받은 7년 이내 |
| 청년창업사관학교 | 1,025억 | - | 만 39세 이하 청년 |
| 창업중심대학 | 883억 | - | 예비~업력 7년 이내 |
| 창업도약패키지 | 728억 | 최대 3억원 | 창업 3~7년 |
| 글로벌 기업 협업 프로그램 | 600억 | - | 업력 7년 이내 |
| 초기창업패키지 | 559억 | 최대 1억원 | 창업 3년 이내 |
| 예비창업패키지 | 491억 | 최대 1억원 | 예비 창업자 |
| 재도전성공패키지 | 150억 | - | 재창업 7년 이내 |
| Global TIPS | - | 최대 50억원 | TIPS 선정 + 해외투자 |

> 📊 2026 통합공고 기준 (중기부 공고 제2025-648호, 총 508개 사업 3.46조원)

## 🌐 HTTP API 서버

웹챗이나 외부 서비스에서 REST API로 연동할 수 있습니다:

```bash
# 서버 수동 실행
python3 scripts/server.py       # http://localhost:8400

# 시스템 자동시작 설정 (선택)
bash scripts/install-service.sh
```

| 엔드포인트 | 메서드 | 설명 |
|-----------|--------|------|
| `/health` | GET | 헬스체크 |
| `/v1/modes` | GET | 지원 모드 목록 |
| `/v1/evaluate` | POST | 사업계획서 평가 |
| `/v1/improve` | POST | 개선안 생성 |
| `/v1/match` | POST | 정부 지원사업 매칭 |
| `/v1/draft` | POST | 지원서 초안 (program 필수) |
| `/v1/checklist` | POST | 지원 준비 점검 (program 필수) |
| `/v1/investor` | POST | 투자자 프로필 분석 |
| `/v1/chat` | POST | 멀티턴 대화형 평가 세션 |
| `/v1/valuation` | POST | 기업 밸류에이션 산출 |
| `/v1/feedback` | POST | 평가 결과 피드백 저장 |

CORS 지원 — 웹 프론트엔드에서 바로 호출 가능.

### `/v1/feedback` 상세

```
POST /v1/feedback
Body: {"evaluation_id": "uuid", "rating": 1 또는 -1, "comment": "선택"}
Response: {"ok": true}
```

평가 결과에 대한 좋아요(1) / 싫어요(-1) 피드백을 저장합니다. `comment` 필드는 선택사항입니다.

## ⚙️ 환경변수 설정

`.env` 파일 또는 셸 환경에서 아래 변수를 설정합니다. **실제 값은 절대 공유하지 마세요.**

### K-Startup AI 엔진 (선택)

K-Startup AI 엔진 연동 시 더 정밀한 평가가 가능합니다:

```bash
RAON_API_URL=https://api.k-startup.ai   # API 서버 URL
RAON_API_KEY=<발급받은 키>               # API 인증 키
```

API 미설정 시 로컬 LLM + RAG 모드로 동작합니다.

👉 API 키 발급: [k-startup.ai](https://k-startup.ai)

### Supabase 피드백 저장 (선택)

`/v1/feedback` 피드백 데이터를 Supabase에 영속 저장하려면 아래 변수를 설정합니다:

```bash
SUPABASE_URL=<Supabase 프로젝트 URL>             # Supabase 프로젝트 URL
SUPABASE_SERVICE_KEY=<서비스 롤 키>               # Supabase 서비스 키 (비공개)
SUPABASE_ACCESS_TOKEN=<Management API 토큰>       # 테이블 자동 생성용 (선택)
```

- `SUPABASE_URL` — Supabase 프로젝트 URL (선택, 로컬 피드백 저장용)
- `SUPABASE_SERVICE_KEY` — Supabase 서비스 키 (선택, 쓰기 권한 필요)
- `SUPABASE_ACCESS_TOKEN` — Supabase Management API 토큰 (테이블 자동 생성용, 선택)

미설정 시 피드백 데이터는 로컬 SQLite에만 저장됩니다.

## 🔒 보안 제한사항

### Admin API 접근 제한
`/api/keys/*` 엔드포인트는 **localhost에서만 접근 가능**합니다. 외부 네트워크에서 admin API를 호출하면 `403 Forbidden`이 반환됩니다.

### 외부 URL 차단 (`fetch_realtime`)
`fetch_realtime` 기능은 허용된 도메인만 접근 가능합니다:
- **허용 도메인 예시**: `jointips.or.kr`, `k-startup.go.kr` 등 정부/파트너 사이트
- 모든 외부 URL은 내부 `is_allowed_url()` 함수로 검사 후, 허용 목록에 없으면 **자동 차단**됩니다.
- 임의의 외부 URL을 `fetch_realtime`에 전달해도 실행되지 않습니다.

> ⚠️ 서버를 공개 인터넷에 노출할 경우 nginx/방화벽으로 `/api/keys/*` 경로를 추가 차단하세요.

## 🔍 RAG 하이브리드 검색

554건의 정부 지원사업 데이터(TIPS, 예비/초기창업패키지, 성공사례 등)를 벡터 + 키워드 하이브리드로 검색합니다:

```bash
# 벡터 검색 (bge-m3 한국어 임베딩)
python3 scripts/rag_pipeline.py search --query "AI 스타트업 TIPS 합격 전략"

# Reranker로 Top-3 정밀 추출
python3 scripts/rag_pipeline.py search --query "TIPS" --rerank

# 데이터 인제스트
python3 scripts/rag_pipeline.py ingest --data-dir eval_data

# 검색 품질 평가
python3 scripts/rag_pipeline.py eval
```

- **임베딩**: `bge-m3` (한국어 최적화, Ollama)
- **토크나이저**: `kiwipiepy` 한국어 형태소 분석 — BM25 정확도 향상
- **검색**: 0.6 × 벡터 유사도 + 0.4 × BM25 키워드 매칭
- **Reranker**: LLM 기반 Top-10 → Top-3 재정렬
- **Top-1 정확도**: 100% (v2026.2.18 기준)
- **데이터**: TIPS 317 / 정부사업 206 / 심사기준 21 / 성공사례 10

## 🏗️ Roadmap

- [x] 사업계획서 평가 (biz-plan)
- [x] 정부 지원사업 매칭 (gov-funding) — 가중치 스코어링
- [x] 다중 문서 비교 분석
- [x] JSON 출력 + 파일 저장
- [x] 평가 히스토리 로깅
- [x] 온보딩 + 진행률 표시
- [x] 투자자 프로필 분석 (investor-match profile)
- [x] HTTP API 서버 (serve)
- [x] Eval Pipeline — LLM 평가 정확도 검증
- [x] RAG 하이브리드 검색 — bge-m3 + BM25
- [x] Reranker — LLM 기반 Top-10 → Top-3 재정렬
- [x] 멀티턴 대화형 평가 — interactive CLI + /v1/chat
- [x] 기업 밸류에이션 — Scorecard/Berkus/Revenue Multiple
- [x] 형태소 분석 — kiwipiepy 한국어 토크나이저
- [ ] 마케팅 ROI 예측 (marketing-roi)

## 🤝 About

[주식회사 여명거리](https://dawn.kim) | **0→1 AI Agent for Korean Startups**

TIPS Selected 2025 · 정주영 창업경진대회 대상 · 500+ Startups Served · 520x Efficiency

**v2026.2.21** — Reranker + 멀티턴 대화형 평가 + 기업 밸류에이션 + kiwipiepy 형태소 분석 · 90 tests passing

---

<p align="center">
  <b>From ideation to exit, AI infrastructure for every stage.</b><br>
  <a href="https://k-startup.ai">k-startup.ai</a> · <a href="https://ir.dawn.kim">IR</a> · <a href="mailto:iam@dawn.kim">Contact</a>
</p>

### references/gov-programs.md

# 주요 정부 지원사업 (2026)

_최종 업데이트: 2026.02.17 (2026 통합공고 제2025-648호 기반)_

## Tier 1: 대형 (1억+)

### TIPS (민간투자주도형 기술창업)
- 규모: 최대 8억원 (2026년 기준, R&D + 사업화)
- 기간: 2년
- 대상: 창업 7년 이내, 기술 기반
- 특징: TIPS 운영사(AC/VC) 추천 필수, 합격률 ~20%
- 심사 기준: references/tips-criteria.md 참조
- 2026 공고: 제2026-40호 (01.26), **상시 접수**

### Global TIPS
- 규모: 최대 50억원
- 조건: TIPS 선정 기업 + 해외투자 유치 실적
- 특징: 해외 VC 투자 매칭 방식
- 2026: **상시 접수** (TIPS 선정 기업만)

### K-Startup 그랜드챌린지
- 규모: 45억원 (참가지원금)
- 대상: **외국 국적** 예비창업자 및 7년 이내 창업기업 (한국 진출 외국인 대상)
- 특징: 액셀러레이팅 + 비자 발급 지원
- 2026 공고: 제2026-26호 — 주관기관 모집 (01.19~02.10 마감). **참여기업 공고 '26.4월 예상**

### 창업성장기술개발 (디딤돌/TIPS)
- 규모: 총 7,864억원 (TIPS 포함)
- 대상: 업력 7년 이하 창업기업 (신산업 분야 10년 이하)
- 특징: 기술 중심 R&D, TIPS는 운영사(AC/VC) 추천 필수
- 2026 공고: 디딤돌 '26.1월/3월, TIPS '26.1월

### 기술사업화 패키지 (신규)
- 2026 공고: 제2026-96호 (02.12), 접수 02.24~03.13
- 담당: 기술개발과
- 특징: R&D 성과의 사업화 연계 지원

## Tier 2: 중형 (5천만~1억)

### 초기창업패키지
- 규모: 총 559억원 (개별 최대 1억원)
- 대상: 업력 3년 이내 초기창업기업
- 특징: 사업화 자금 + 멘토링
- 2026 공고: 제2026-38호 (01.23), 접수 ~02.13 **마감**. 선정 발표 4~5월 예상
- 조회수 18,981 (가장 인기)

### 창업도약패키지
- 규모: 총 728억원 (개별 최대 3억원)
- 대상: 창업 3년 초과 7년 이내
- 특징: 성장 단계 지원
- 2026 공고: 제2026-39호 (01.23), 접수 ~02.13 **마감**. 선정 발표 5~6월 예상

### 재도전성공패키지
- 규모: 총 150억원
- 대상: 예비 또는 재창업 업력 7년 이내 재창업기업 대표
- 특징: 폐업 후 재도전 지원
- 2026 공고: 제2026-87호 (02.10), 접수 02.11~**03.04** ⏰ 접수 중

## Tier 3: 초기/교육

### 예비창업패키지
- 규모: 총 491억원 (개별 최대 1억원)
- 대상: 예비 창업자 (공고일 기준 사업자등록 및 법인설립 전)
- 특징: 교육 + 사업화 자금
- 2026: 공고 미확인 (2~3월 공고 예상, 수시 확인 필요)

### 창업성공패키지 (청년창업사관학교)
- 규모: 총 1,025억원
- 대상: 만 39세 이하 청년창업자
- 특징: 입주 공간 + 자금 + 교육
- 2026 공고: 제2026-60호 — 기본과정 (01.30), 접수 ~02.13 **마감**
- 제2026-61호 — 딥테크 심화 (01.30), 접수 ~02.13 **마감**
- 제2026-62호 — 글로벌 심화 (01.30), 접수 ~02.13 **마감**

## 특수 프로그램 (2026 신규/주목)

### 지역 주도형 AI 대전환
- 2026 공고: 제2026-72호 (02.04), 접수 ~**03.10** ⏰ 접수 중
- 담당: 중소기업인공지능확산추진단
- 특징: AI 도입 중소기업 대상, 여명거리와 연관 가능성

### 지역 첨단제조 스타트업 스케일업
- 2026 공고: 제2026-66호 (02.02), 접수 ~02.25 ⏰ 접수 중 (마감 임박)

### 지역혁신선도기업 육성 (R&D)
- 2026 공고: 제2026-57호 (01.30), 접수 02.11~**03.03** ⏰ 접수 중

## 선택 가이드

| 단계 | 추천 프로그램 | 2026 상태 |
|------|-------------|-----------|
| 아이디어만 있음 | 예비창업패키지 | 공고 대기 |
| 법인 설립 직후 | 초기창업패키지, 청년창업사관학교 | ❌ 1차 마감 |
| MVP/PoC 있음 | TIPS, 창업성장기술개발, 기술사업화 패키지 | ✅ TIPS 상시, 기술사업화 02.24~03.13 |
| 매출 발생 | TIPS, 창업도약패키지 | ❌ 도약 1차 마감, ✅ TIPS 상시 |
| 해외 진출 | K-Startup 그랜드챌린지, Global TIPS | ✅ Global TIPS 상시, 그랜드챌린지 3~5월 |
| 재도전 | 재도전성공패키지 | ✅ ~03.04 접수 중 |
| AI 도입 | 지역 주도형 AI 대전환 | ✅ ~03.10 접수 중 |

## 2026년 확인된 일정

| 프로그램 | 공고번호 | 공고일 | 접수 기간 | 상태 |
|----------|----------|--------|-----------|------|
| TIPS | 제2026-40호 | 01.26 | 상시 (운영사 추천) | ✅ 상시 접수 |
| Global TIPS | - | 상시 | 상시 | ✅ 상시 접수 |
| 초기창업패키지 (일반) | 제2026-38호 | 01.23 | ~02.13 | ❌ 마감 |
| 창업도약패키지 (일반) | 제2026-39호 | 01.23 | ~02.13 | ❌ 마감 |
| 청년창업사관학교 기본 | 제2026-60호 | 01.30 | ~02.13 | ❌ 마감 |
| 청년창업사관학교 딥테크 | 제2026-61호 | 01.30 | ~02.13 | ❌ 마감 |
| 청년창업사관학교 글로벌 | 제2026-62호 | 01.30 | ~02.13 | ❌ 마감 |
| 재도전성공패키지 | 제2026-87호 | 02.10 | 02.11~03.04 | ⏰ 접수 중 |
| 기술사업화 패키지 1차 | 제2026-96호 | 02.12 | 02.24~03.13 | ⏰ 곧 시작 |
| 지역 주도형 AI 대전환 | 제2026-72호 | 02.04 | ~03.10 | ⏰ 접수 중 |
| 지역혁신선도기업 R&D | 제2026-57호 | 01.30 | 02.11~03.03 | ⏰ 접수 중 |
| K-Startup 그랜드챌린지 | 제2026-26호 | 01.19 | 주관기관 ~02.10 마감 | 참여기업 3~5월 예상 |
| 예비창업패키지 | - | - | - | 🔍 공고 대기 |
| 창업성장기술개발 | - | - | - | 🔍 공고 대기 |

> 📅 데이터 출처: [중기부 사업공고](https://www.mss.go.kr/site/smba/ex/bbs/List.do?cbIdx=310) (2026.02.15 기준)
> ⚠️ 2차 모집, 추가 공고가 수시 게시됩니다. [K-Startup](https://www.k-startup.go.kr) 수시 확인 필수.

## 공통 준비 사항
- 사업계획서 (PDF, 보통 20~30페이지)
- 팀 소개 및 대표자 이력
- 기술 설명서 또는 특허/IP
- 재무제표 (법인인 경우)
- 시장 분석 자료
- 고객 검증 자료 (PoC, LOI, 매출 증빙)

### references/tips-criteria.md

# TIPS 심사 기준

## 개요
- 주관: 중소벤처기업부
- 규모: 최대 8억원 (2026년 기준), 2년
- 대상: 창업 7년 이내 기술 기반 스타트업

## 심사 항목 (100점)

### 1. 기술성 (30점)
- 기술의 혁신성/차별성 (15점)
- 기술 완성도 및 개발 역량 (10점)
- 지식재산권 확보 가능성 (5점)

### 2. 시장성 (25점)
- 목표 시장 규모 및 성장성 (10점)
- 경쟁 현황 및 진입 전략 (10점)
- 고객 검증 (PoC, LOI, 매출) (5점)

### 3. 사업성 (25점)
- 비즈니스 모델 타당성 (10점)
- 수익 구조 및 확장성 (10점)
- 재무 계획 합리성 (5점)

### 4. 대표자/팀 역량 (20점)
- 대표자 경력 및 도메인 전문성 (10점)
- 팀 구성 적합성 (5점)
- 실행 역량 (이전 창업/프로젝트 성과) (5점)

## 합격 기준
- 일반적으로 70점 이상 합격권
- 운영사별 차이 있음 (벤처캐피탈이 추천 운영)
- 대면 평가(PT) 통과 필수

## 가점 요소
- 특허/IP 보유 (출원도 가점, 등록은 더 큼)
- 매출 발생 또는 유료 고객 확보
- PoC/파일럿 완료 (정량 성과 포함)
- LOI(투자의향서) 또는 MOU 확보
- 수상 경력 (정주영, 도전K스타트업 등 정부/대기업 주관)
- 2회 이상 창업 경험 (시리얼 파운더)
- 관련 분야 석/박사 또는 10년+ 경력
- 글로벌 진출 계획 (구체적일수록)
- 사회적 가치 창출 (ESG, 지역균형 등)

## 감점/탈락 요소
- 기술 차별성 불명확 ("AI 활용" 만으로는 부족)
- 시장 규모 과대 추정 (TAM만 제시, SAM/SOM 없음)
- 팀 구성 취약 (1인 또는 비상근 팀원만)
- 재무 계획 비현실적 (Y1에 100억 매출 등)
- 경쟁사 분석 미흡 ("경쟁사 없음" = 시장 없음으로 해석)
- 사업계획서 분량/형식 부적합 (너무 짧거나 핵심 누락)
- 기존 사업 대비 혁신성 부족 (me-too 서비스)
- 법인 미설립 (지원 시점까지 설립 필수)
- 대표자 신용 불량 또는 부실기업 이력

## TIPS 운영사 추천 프로세스
- TIPS 운영사(AC/VC) 60+개사가 각각 추천 (2026년 기준)
- 운영사에 먼저 IR → 추천 의향 확인 → 공식 추천 → 서류+PT 심사
- 운영사마다 관심 분야 다름 (AI, 바이오, 핀테크 등)
- AC(액셀러레이터)도 운영사로 참여 — VC만 가능한 것 아님
- 동시 여러 운영사에 접근 가능 (중복 추천 불가)
- 운영사 추천 = 사실상 1차 필터 통과

## 핵심 포인트
- "왜 지금, 왜 우리 팀인가" 명확해야 함
- 기술 = 문제 해결력 (기술 자체가 아닌 기술이 만드는 가치)
- 시장 규모는 TAM-SAM-SOM 프레임워크
- 매출/PoC 있으면 압도적 유리
- 520x 같은 정량 수치 = 강력한 차별화 포인트
- PT 심사: 10분 발표 + 10분 Q&A가 일반적
- 후속 투자 유치 가능성도 평가 요소

### references/yc-rfs.md

# YC & a16z 창업 아이디어 데이터베이스

_출처: Y Combinator RFS + a16z Big Ideas 2026 | 최종 업데이트: 2026.02.17_

---
<!-- 
FORMAT: 각 아이디어는 ## N. 형식
필드: name, subtitle, source, season, keywords, korea_market, description, why_now, founder_profile
idea.py가 이 파일을 파싱합니다.
-->

## 1. Cursor for Product Managers — AI 네이티브 PM 도구

- **소스:** YC Spring 2026
- **키워드:** pm, product manager, 프로덕트, 기획, saas, prd, 스프린트, 프로젝트, cursor
- **한국 적용:** 국내 SaaS 시장 급성장, 네이버/카카오 PM 수요

**설명:** Cursor가 개발자의 코딩 워크플로우를 혁신한 것처럼, PM의 일상 업무(PRD 작성, 우선순위 결정, 스프린트 계획, 유저 리서치 분석)를 AI가 네이티브로 수행하는 도구.

**왜 지금인지:** LLM이 문서 작성/분석 수준에 도달하여 PM 업무의 70%를 자동화 가능. Cursor/Copilot의 성공이 "직무별 AI 도구" 시장의 존재를 증명.

**적합한 창업자:** 전직 PM + AI/ML 엔지니어 조합. B2B SaaS 경험자.

**한국 시장 적용:** 국내 SaaS 시장 급성장 (연 25%+). 정부지원: TIPS (AI 기반 SaaS), K-Digital 트랜스포메이션.

---

## 2. AI-Native Hedge Funds — AI 기반 퀀트 트레이딩

- **소스:** YC Spring 2026
- **키워드:** 퀀트, 트레이딩, hedge, 금융, 투자, finance, trading, 알고리즘, fund
- **한국 적용:** 한국 자산운용 시장 1,800조원+, 금융 규제 샌드박스

**설명:** LLM/멀티모달 AI가 뉴스, 실적 발표, 매크로 데이터를 실시간 해석하여 트레이딩 전략을 수립하는 펀드.

**왜 지금인지:** LLM의 비정형 데이터 해석 능력 급상승. 전통 퀀트 알파 소멸 중.

**적합한 창업자:** 퀀트 트레이더 + ML 엔지니어. 금융 규제 이해 필수.

**한국 시장 적용:** 한국 자산운용 시장 규모 1,800조원+. 금융위 AI 활용 가이드라인 발표 (2025).

---

## 3. AI-Native Agencies — AI로 서비스업을 소프트웨어 마진으로

- **소스:** YC Spring 2026
- **키워드:** 에이전시, 마케팅, 디자인, agency, 광고, 콘텐츠, creative, 법률, 서비스
- **한국 적용:** 국내 광고/마케팅 시장 15조원+, 중소기업 에이전시 수요

**설명:** 마케팅, 디자인, 법률, 회계 등 전통 에이전시 업무를 AI로 자동화하여 소프트웨어 마진(80%+)으로 전환.

**왜 지금인지:** AI가 카피라이팅, 디자인, 코드 생성을 실무 수준으로 수행. 에이전시 마진 30% → 70~80%.

**적합한 창업자:** 에이전시 운영 경험자. 특정 버티컬 도메인 전문성.

**한국 시장 적용:** 국내 광고/마케팅 시장 15조원+. 정부지원: 초기창업패키지, AI 바우처 사업.

---

## 4. Stablecoin Financial Services — DeFi+TradFi 규제 브릿지

- **소스:** YC Spring 2026
- **키워드:** 블록체인, crypto, defi, stablecoin, 핀테크, 송금, 결제, fintech, 스테이블코인
- **한국 적용:** 가상자산법 시행, 한국 해외 송금 시장 연 $30B+

**설명:** 스테이블코인 기반으로 결제, 송금, 대출, 급여 등 전통 금융 서비스를 제공. 규제 준수가 핵심.

**왜 지금인지:** 글로벌 스테이블코인 시가총액 $200B+ 돌파. 규제 프레임워크 정비 중.

**적합한 창업자:** 금융/규제 전문가 + 블록체인 엔지니어.

**한국 시장 적용:** 가상자산법 시행 (2024~). 금융 규제 샌드박스, 블록체인 특화 지원.

---

## 5. AI for Government — 정부 AI 디지털화

- **소스:** YC Spring 2026
- **키워드:** 정부, 공공, govtech, government, 행정, 공무원, 디지털정부, 민원
- **한국 적용:** 디지털플랫폼정부 예산 2조원+, 혁신조달

**설명:** 정부/공공기관의 행정 업무를 AI로 자동화. 에스토니아 디지털 정부 모델 확산.

**왜 지금인지:** 정부 디지털 전환 예산 전세계적 확대. LLM이 규제 문서 이해 가능 수준 도달.

**적합한 창업자:** GovTech 경험자, 공공 조달 프로세스 이해자.

**한국 시장 적용:** 디지털플랫폼정부 예산 2조원+ (2026). 조달청 혁신제품 지정 시 공공시장 진입 용이.

---

## 6. AI Guidance for Physical Work — AR/AI로 현장 근로자 가이드

- **소스:** YC Spring 2026
- **키워드:** 제조, 건설, ar, 현장, 공장, manufacturing, 안전, 스마트팩토리, hvac, 간호
- **한국 적용:** 제조업 GDP 비중 25%+ (OECD 1위), 스마트팩토리 보급사업

**설명:** 제조, 건설, 의료 등 현장 근로자에게 AR/모바일로 실시간 AI 작업 가이드 제공.

**왜 지금인지:** 멀티모달 AI가 현장 영상을 실시간 분석 가능. 숙련 노동자 은퇴.

**적합한 창업자:** 제조/건설 도메인 + AR/CV 엔지니어.

**한국 시장 적용:** 제조업 GDP 비중 25%+. 정부지원: 스마트제조혁신, TIPS.

---

## 7. Large Spatial Models — 공간 추론 AI 파운데이션 모델

- **소스:** YC Spring 2026
- **키워드:** 3d, spatial, 자율주행, 로보틱스, robotics, 디지털트윈, 공간, nerf, gaussian
- **한국 적용:** 자율주행 레벨4 시범운행 2026, 디지털 트윈 국가 프로젝트

**설명:** 3D 공간을 이해하고 추론하는 대규모 AI 모델. 자율주행, 로보틱스, 디지털 트윈에 적용.

**왜 지금인지:** NeRF/3D Gaussian Splatting 급발전. 자율주행/로보틱스 공간 이해 수요 폭발.

**적합한 창업자:** 3D CV/로보틱스 PhD + 인프라 엔지니어.

**한국 시장 적용:** 자율주행 규제 완화. AI 반도체/SW 핵심기술 R&D.

---

## 8. Infra for Government Fraud Hunters — 정부 사기 적발 인프라

- **소스:** YC Spring 2026
- **키워드:** 사기, fraud, 탐지, 감사, 보조금, 부정, 이상탐지, 컴플라이언스, 내부고발
- **한국 적용:** 국민연금/건보 부정수급 적발 강화 추세

**설명:** 정부 보조금/복지/세금 사기를 AI로 탐지하는 인프라.

**왜 지금인지:** 코로나 이후 정부 지출 급증 → 사기도 급증. 그래프 AI/이상탐지 기술 성숙.

**적합한 창업자:** 금융 사기탐지 경험 + 공공 데이터 분석.

**한국 시장 적용:** 보조금 부정수급 적발 시스템 고도화 사업. 공공 AI 실증.

---

## 9. Make LLMs Easy to Train — LLM 학습 도구 간소화

- **소스:** YC Spring 2026
- **키워드:** llm, 학습, train, mlops, 파인튜닝, fine-tuning, ml, 인프라, gpu, 데이터셋
- **한국 적용:** 국내 기업 AI 도입율 낮음, AI 바우처/데이터바우처

**설명:** 비전문가도 도메인 특화 LLM을 파인튜닝/학습할 수 있는 도구.

**왜 지금인지:** 오픈소스 LLM 생태계 폭발. 기업의 자체 LLM 수요 급증.

**적합한 창업자:** ML 인프라 엔지니어. 대규모 분산 학습 경험. DevTools 감각.

**한국 시장 적용:** 국내 기업 AI 도입율 낮음 (10% 미만). AI 학습용 GPU 클라우드 정부 지원.

---

## 10. Retraining Workers for the AI Economy — AI 시대 직업 재교육

- **소스:** YC Fall 2025
- **키워드:** 교육, 재교육, 직업훈련, bootcamp, vr, ar, 직업, 전직, hvac, 용접, 전기
- **한국 적용:** K-Digital Training, 직업훈련 혁신 사업, 숙련인력 부족

**설명:** 데이터센터/팹 등에 필요한 숙련 기술직(전기, HVAC, 용접)을 AI/AR/VR로 빠르게 재교육하는 플랫폼.

**왜 지금인지:** AI 시대 화이트칼라 대체 가속화, 반면 블루칼라 숙련공 부족 심화.

**적합한 창업자:** 교육/직업훈련 + AR/VR + AI 멀티모달 경험.

**한국 시장 적용:** K-Digital Training 정부사업, 직업훈련 디지털 전환. 반도체/배터리 인력 부족.

---

## 11. Video Generation as a Primitive — 비디오 생성을 컴퓨팅 기본 요소로

- **소스:** YC Fall 2025
- **키워드:** 비디오, video, 영상, 생성, generation, tiktok, 게임, 쇼핑, 콘텐츠, veo
- **한국 적용:** K-콘텐츠 수출 강국, 숏폼 콘텐츠 시장 폭발

**설명:** 비디오 생성이 텍스트/이미지처럼 컴퓨팅의 기본 요소가 되어 AI 네이티브 TikTok, 무한 게임 월드, 맞춤형 쇼핑 영상 등 가능.

**왜 지금인지:** Veo 3 등 거의 실사 수준의 비디오 생성 가능. 비디오가 새로운 인터랙션 매체로 부상.

**적합한 창업자:** 비디오 AI 모델 + 콘텐츠 플랫폼 경험.

**한국 시장 적용:** K-콘텐츠/K-POP 시장. 정부 콘텐츠 산업 육성.

---

## 12. The 10-Person $100B Company — 초소형 팀 대규모 기업

- **소스:** YC Fall 2025
- **키워드:** 소규모, lean, 효율, 자동화, 1인, solo, founder, 매출, revenue per employee
- **한국 적용:** 1인 창업 지원 확대, AI 도구로 소규모 팀 생산성 극대화

**설명:** AI 도구 덕분에 10명 이하 초소형 팀이 $100B 규모 회사를 만들 수 있는 시대. Revenue per employee가 핵심 지표.

**왜 지금인지:** AI 코딩/디자인/마케팅 자동화로 1인당 생산성 10~100배 증가.

**적합한 창업자:** 풀스택 역량의 고기동성(high-agency) 창업자.

**한국 시장 적용:** 1인 창업/소규모 팀 스타트업 지원 정책 확대.

---

## 13. Multi-Agent Systems Infrastructure — 멀티 에이전트 시스템 인프라

- **소스:** YC Fall 2025
- **키워드:** agent, 에이전트, multi-agent, 멀티에이전트, 워크플로우, infra, orchestration, 오케스트레이션
- **한국 적용:** AI 에이전트 관련 스타트업 급증, 클라우드 인프라 수요

**설명:** 단일 AI 에이전트에서 복잡한 분산 멀티 에이전트 워크플로우로 전환. 에이전트 플릿 배포/모니터링 인프라.

**왜 지금인지:** AI 에이전트가 단일 작업에서 복합 워크플로우로 진화. Spark처럼 쉬운 에이전트 관리 필요.

**적합한 창업자:** 분산 시스템 + ML 인프라 엔지니어.

**한국 시장 적용:** AI 에이전트 스타트업 급증. 정부 AI 인프라 투자 확대.

---

## 14. AI-Native Enterprise Software — AI 네이티브 엔터프라이즈 소프트웨어

- **소스:** YC Fall 2025
- **키워드:** enterprise, 엔터프라이즈, saas, crm, erp, b2b, 기업용, salesforce, servicenow
- **한국 적용:** 국내 기업 DX 가속, 레거시 시스템 교체 수요

**설명:** Salesforce/ServiceNow가 클라우드 시대를 탔듯이, AI 네이티브로 처음부터 설계된 $10B+ 엔터프라이즈 SW.

**왜 지금인지:** 기존 SaaS에 AI 기능 추가 vs AI-first 설계의 격차 커짐.

**적합한 창업자:** 엔터프라이즈 세일즈 + AI 제품 경험.

**한국 시장 적용:** 국내 기업 DX 가속, 정부 디지털 전환 예산 증가.

---

## 15. LLMs vs Government Consulting — LLM으로 정부 컨설팅 대체

- **소스:** YC Fall 2025
- **키워드:** 컨설팅, consulting, 정부, deloitte, accenture, 공공, 보고서, 분석, 정책
- **한국 적용:** 정부 연구용역/컨설팅 시장 수조원 규모

**설명:** 미국 정부가 연 $100B+ 쓰는 컨설팅(딜로이트, 액센츄어 등)을 LLM 기반 솔루션으로 대체.

**왜 지금인지:** LLM이 보고서 작성, 데이터 분석, 정책 리서치 수준 도달. 정부 비용 절감 압박.

**적합한 창업자:** 정부 컨설팅 경험 + AI 제품 역량.

**한국 시장 적용:** 정부 연구용역/정책 컨설팅 시장 수조원. AI 기반 정책분석 도구 수요.

---

## 16. Unstructured Data Platform — 비정형 데이터 정리 플랫폼

- **소스:** a16z 2026
- **키워드:** 데이터, data, 비정형, unstructured, etl, pdf, 문서, rag, 파이프라인, 데이터엔트로피
- **한국 적용:** 대기업 문서 디지털화 수요, 데이터3법 기반 데이터 경제

**설명:** 기업의 비정형 멀티모달 데이터(PDF, 이미지, 영상, 이메일)를 지속적으로 정리/구조화/검증하는 플랫폼.

**왜 지금인지:** 기업 지식의 80%가 비정형 데이터에 존재. RAG 시스템 환각의 근본 원인이 데이터 엔트로피.

**적합한 창업자:** 데이터 인프라 + NLP/CV 엔지니어.

**한국 시장 적용:** 대기업/금융사 문서 디지털화, 데이터3법 기반 데이터 거래 시장.

---

## 17. AI Cybersecurity Automation — AI 사이버보안 자동화

- **소스:** a16z 2026
- **키워드:** 보안, security, cybersecurity, soc, 로그, 자동화, ciso, 취약점, 탐지
- **한국 적용:** 사이버보안 인력 부족 심각, 정보보호산업 성장

**설명:** 반복적 보안 업무(로그 리뷰, 알림 분류)를 AI로 자동화하여 보안인력 부족 해소.

**왜 지금인지:** 글로벌 사이버보안 인력 부족 300만명+. AI가 1차 분류 자동화 가능 수준 도달.

**적합한 창업자:** 보안 운영(SOC) 경험 + AI/ML 엔지니어.

**한국 시장 적용:** 국내 사이버보안 인력 부족 심각. 정보보호산업 육성 정책.

---

## 18. Agent-Native Infrastructure — 에이전트 네이티브 인프라

- **소스:** a16z 2026
- **키워드:** agent, 에이전트, infrastructure, 인프라, 동시성, concurrency, api, database, 서버리스
- **한국 적용:** 클라우드 네이티브 인프라 시장, 에이전트 워크로드 대응

**설명:** AI 에이전트의 폭발적/재귀적 워크로드를 처리하는 새로운 인프라. 기존 인프라에는 DDoS처럼 보이는 트래픽 패턴.

**왜 지금인지:** 에이전트가 1개 목표에 5000개 서브태스크를 밀리초 내 생성. 기존 인프라 한계.

**적합한 창업자:** 분산 시스템/데이터베이스 + 클라우드 인프라 경험.

**한국 시장 적용:** 국내 클라우드 시장 성장. 네이버클라우드/NHN 등 인프라 수요.

---

## 19. Multimodal Creative Tools — 멀티모달 크리에이티브 도구

- **소스:** a16z 2026
- **키워드:** creative, 크리에이티브, 영상, 음악, 이미지, multimodal, 멀티모달, 생성, 편집, 감독
- **한국 적용:** K-콘텐츠/K-POP 제작 도구, 1인 크리에이터 시장

**설명:** AI 생성 음성/음악/이미지/비디오를 통합하여 영화급 콘텐츠를 제작할 수 있는 도구.

**왜 지금인지:** 각 모달리티 생성 기술은 성숙, 통합 제어가 미비. 2026년 진정한 멀티모달 가능.

**적합한 창업자:** 크리에이티브 도구 + 3D/CV/생성 모델 경험.

**한국 시장 적용:** K-콘텐츠 제작 혁신. 1인 크리에이터 생태계 세계 최대급.

---

## 20. AI-Native Data Stack — AI 네이티브 데이터 스택

- **소스:** a16z 2026
- **키워드:** 데이터, data stack, vector, 벡터, bi, 대시보드, analytics, databricks, semantic
- **한국 적용:** 데이터 인프라 현대화, AI 기반 BI 수요

**설명:** 벡터 DB + 전통 데이터 스택 통합, 에이전트를 위한 시맨틱 레이어, BI/스프레드시트의 에이전트화.

**왜 지금인지:** 데이터 스택 통합 가속(Fivetran+dbt 합병). AI 에이전트의 "컨텍스트 문제" 해결 필요.

**적합한 창업자:** 데이터 엔지니어 + AI 인프라 경험.

**한국 시장 적용:** 국내 기업 데이터 인프라 현대화 수요. BI 시장 AI 전환.

---

## 21. Interactive Video Worlds — 인터랙티브 비디오 월드

- **소스:** a16z 2026
- **키워드:** 비디오, video, 인터랙티브, interactive, 시뮬레이션, simulation, 로봇, 게임, 가상세계
- **한국 적용:** 게임/메타버스 강국, 시뮬레이션 기반 로보틱스

**설명:** 비디오가 수동적 시청에서 진입 가능한 가상 환경으로 전환. 로봇 학습, 게임, 디자인 프로토타입 등.

**왜 지금인지:** 비디오 모델이 시간/물리/일관성을 이해하기 시작. 행동-인지 격차 좁혀짐.

**적합한 창업자:** 비디오 AI + 게임/시뮬레이션 엔진 경험.

**한국 시장 적용:** 게임 강국 한국의 인터랙티브 콘텐츠 기술. 메타버스 정부 투자.

---

## 22. Systems of Record Disruption — 시스템 오브 레코드 해체

- **소스:** a16z 2026
- **키워드:** crm, erp, system of record, saas, salesforce, 워크플로우, 자동화, agent layer
- **한국 적용:** 레거시 ERP/CRM 교체 수요, AI 에이전트 기반 업무 전환

**설명:** AI가 CRM/ERP 등 기존 시스템 오브 레코드를 수동적 저장소로 밀어내고 에이전트 레이어가 핵심이 되는 전환.

**왜 지금인지:** 추론 모델과 에이전트 워크플로우가 데이터를 직접 읽고/쓰고/추론. 전통 SoR의 전략적 우위 상실.

**적합한 창업자:** 엔터프라이즈 SW + AI 에이전트 경험.

**한국 시장 적용:** 국내 대기업 레거시 시스템 현대화. ERP/CRM 교체 사이클.

---

## 23. Vertical AI Multiplayer — 버티컬 AI 멀티플레이어 협업

- **소스:** a16z 2026
- **키워드:** vertical, 버티컬, 법률, 부동산, 의료, healthcare, legal, 멀티플레이어, 협업, network effect
- **한국 적용:** 법률/부동산/의료 AI 시장 초기 단계

**설명:** 버티컬 AI가 정보검색→추론→멀티플레이어 단계로 진화. 다수 이해관계자 간 AI 에이전트 협업.

**왜 지금인지:** 버티컬 AI 1세대가 $100M+ ARR 달성. 이제 다자간 협업이 네트워크 효과를 만드는 단계.

**적합한 창업자:** 특정 버티컬 도메인 전문가 + AI 제품 경험.

**한국 시장 적용:** 법률/부동산/의료 AI 시장 초기. 네트워크 효과 기반 SaaS 기회.

---

## 24. Designing for Agents Not Humans — 에이전트를 위한 설계

- **소스:** a16z 2026
- **키워드:** agent, 에이전트, ux, seo, machine readable, api, 인터페이스, 머신리더블
- **한국 적용:** AI 에이전트 경제 대비 웹/앱 재설계 수요

**설명:** 사용자가 에이전트를 통해 웹과 상호작용하는 시대. 시각적 UI보다 머신 가독성이 중요.

**왜 지금인지:** 2026년 사람들이 에이전트를 통해 인터넷 사용 시작. SEO→AEO(Agent Engine Optimization).

**적합한 창업자:** 웹 인프라 + AI 에이전트 경험.

**한국 시장 적용:** AI 에이전트 중심 커머스/서비스 전환 준비.

---

## 25. Outcome-Based AI Pricing — 성과 기반 AI 과금

- **소스:** a16z 2026
- **키워드:** pricing, 과금, 성과, outcome, 스크린타임, roi, value, 비즈니스모델
- **한국 적용:** AI SaaS 과금 모델 혁신, 성과 기반 계약 확산

**설명:** 스크린타임 KPI 종말. AI 앱은 사용 시간이 짧아도 가치 제공. 성과 기반 과금 모델로 전환.

**왜 지금인지:** Deep research, Cursor, Abridge 등 사용시간↓ 가치↑ 앱 등장. ROI 측정 방식 변화 필요.

**적합한 창업자:** SaaS 비즈니스 모델 + AI 제품 경험.

**한국 시장 적용:** B2B SaaS 과금 모델 혁신. 성과 연동 계약 확산.

---

## 26. AI-Native Industrial Base — AI 네이티브 산업 기반

- **소스:** a16z 2026
- **키워드:** 제조, manufacturing, 에너지, energy, 로보틱스, robotics, 산업, 자동화, 시뮬레이션, 공장
- **한국 적용:** 스마트팩토리, 산업 AI 혁신, 제조 강국

**설명:** 에너지, 제조, 물류, 인프라를 시뮬레이션/자동설계/AI 운영으로 처음부터 구축하는 산업 기반.

**왜 지금인지:** 미국 제조업 리쇼어링. AI가 반응기 설계, 자원 추출 최적화, 자율 기계 조정 가능.

**적합한 창업자:** 산업/에너지 도메인 + AI/로보틱스 경험.

**한국 시장 적용:** 제조 강국 한국의 스마트팩토리 전환. 산업 AI 정부 투자.

---

## 27. American Factory Renaissance — 미국식 공장 르네상스

- **소스:** a16z 2026
- **키워드:** factory, 공장, 모듈, modular, nuclear, 건설, construction, 원자력, 데이터센터, 주택
- **한국 적용:** 모듈러 건설, SMR 원자력, 데이터센터 건설 수요

**설명:** AI와 자동화를 활용해 복잡한 공정을 조립라인처럼 운영. 모듈러 원자로, 대량 주택, 데이터센터 건설.

**왜 지금인지:** 헨리 포드식 반복가능 스케일 + 최신 AI = 원자로/주택/DC 대량 생산 가능.

**적합한 창업자:** 건설/제조 운영 + 자동화/AI 경험.

**한국 시장 적용:** SMR 원자력 수출, 모듈러 건설, 데이터센터 붐.

---

## 28. Physical World Observability — 물리 세계 관측성

- **소스:** a16z 2026
- **키워드:** 센서, sensor, 카메라, camera, 관측, observability, 인프라, 모니터링, 자율, 프라이버시
- **한국 적용:** 스마트시티, 인프라 모니터링, 자율주행 인프라

**설명:** 소프트웨어 관측성이 물리 세계로 확장. 10억+ 네트워크 카메라/센서로 도시/인프라 실시간 이해.

**왜 지금인지:** 센서 이미 배치. AI가 실시간 해석 가능. 로보틱스/자율주행의 기반.

**적합한 창업자:** CV/IoT + 프라이버시 보존 기술 경험.

**한국 시장 적용:** 스마트시티 사업, 도시 인프라 모니터링. 프라이버시 기술.

---

## 29. Electro-Industrial Stack — 전기산업 기술 스택

- **소스:** a16z 2026
- **키워드:** 전기, electric, 배터리, battery, 모터, ev, 드론, drone, 전력전자, power
- **한국 적용:** EV/배터리 강국, 전력전자 산업, 드론 산업

**설명:** EV, 드론, 데이터센터, 제조를 구동하는 통합 기술 스택 — 광물→배터리→전력전자→모터→소프트웨어.

**왜 지금인지:** 전기화, 소재, AI의 수렴. 물리적 자동화의 보이지 않는 기반.

**적합한 창업자:** 전력전자/EV/배터리 + 소프트웨어 경험.

**한국 시장 적용:** 한국 EV/배터리 세계 1위급. 전력전자 산업 강점.

---

## 30. Autonomous Labs — 자율 연구소

- **소스:** a16z 2026
- **키워드:** 연구, research, 자율, autonomous, lab, 실험, 로봇, 과학, 신약, 소재
- **한국 적용:** 바이오/소재 연구 자동화, 정부 R&D 혁신

**설명:** AI + 로봇 조작이 결합된 자율 연구소. 가설→실험설계→실행→분석→반복을 무인으로.

**왜 지금인지:** 멀티모달 AI + 로봇 조작 능력 향상. 무인 실험실(lights-out lab) 가능.

**적합한 창업자:** 과학자 + 로보틱스 + AI 학제간 팀.

**한국 시장 적용:** 바이오/소재/반도체 R&D 자동화. 정부 R&D 효율화.

---

## 31. Industrial Data Crusade — 산업 데이터 수집 운동

- **소스:** a16z 2026
- **키워드:** 산업데이터, industrial data, 수집, collection, 라벨링, annotation, 센서, rl, 학습데이터
- **한국 적용:** 제조 데이터 플랫폼, AI 학습 데이터 시장

**설명:** 2026년은 컴퓨트가 아니라 데이터가 병목. 산업 현장의 미가공 데이터를 수집/라벨링/학습에 활용.

**왜 지금인지:** AI 학습 데이터 수요 폭발. 산업 현장이 거의 무한한 저비용 데이터 원천.

**적합한 창업자:** 산업 IoT + ML 파이프라인 + 데이터 플랫폼 경험.

**한국 시장 적용:** 제조 데이터 플랫폼(KAMP 등). AI 데이터 바우처 사업.

---

## 32. AI Reinforces Business Models — AI가 비즈니스 모델 강화

- **소스:** a16z 2026
- **키워드:** 비즈니스모델, business model, 성과보수, contingency, 법률, 보험, 부동산, roi
- **한국 적용:** 성과보수 기반 서비스 시장, AI 기반 리스크 분석

**설명:** AI가 단순 비용 절감이 아닌 고객의 비즈니스 모델 자체를 강화. 성과보수 로펌의 승소율 예측 등.

**왜 지금인지:** AI가 결과 예측/최적화 수준 도달. 인센티브 정렬로 복합 이점 생성.

**적합한 창업자:** 특정 산업 비즈니스 모델 이해 + AI 제품.

**한국 시장 적용:** 법률/보험/부동산 AI 분석. 성과 기반 계약 모델.

---

## 33. ChatGPT as AI App Store — ChatGPT AI 앱스토어화

- **소스:** a16z 2026
- **키워드:** chatgpt, 앱스토어, app store, 소비자, consumer, 분배, distribution, 미니앱, sdk
- **한국 적용:** 카카오톡/네이버 미니앱 생태계와 유사 전개

**설명:** OpenAI Apps SDK + Apple 미니앱 + ChatGPT 그룹 메시징으로 9억 사용자 대상 앱 배포 채널 형성.

**왜 지금인지:** 새 기술 + 새 소비자 행동 + 새 배포 채널 = 10년에 한번의 소비자 테크 골드러시.

**적합한 창업자:** 소비자 제품 + AI 앱 개발 경험.

**한국 시장 적용:** 카카오톡 미니앱/네이버 스마트스토어 생태계와 유사 기회.

---

## 34. Voice Agent Workflows — 음성 에이전트 워크플로우

- **소스:** a16z 2026
- **키워드:** voice, 음성, 전화, call, 예약, booking, agent, 상담, 고객서비스, ivr
- **한국 적용:** 콜센터/예약 시장 자동화, AI 상담원

**설명:** 음성 AI 에이전트가 단일 통화에서 전체 워크플로우 관리 및 고객 관계 사이클로 확장.

**왜 지금인지:** 음성 AI가 예약/설문/접수 등 실제 비즈니스 상호작용 처리 가능 수준.

**적합한 창업자:** 음성 AI + 비즈니스 프로세스 자동화 경험.

**한국 시장 적용:** 콜센터 시장 규모 1조원+. AI 상담원 도입 가속.

---

## 35. Prompt-Free Proactive AI — 프롬프트 없는 선제적 AI

- **소스:** a16z 2026
- **키워드:** proactive, 선제적, ambient, 앰비언트, ux, 인터페이스, 자동, 맥락, context
- **한국 적용:** 기업 업무 자동화, 차세대 UI/UX

**설명:** 2026년 프롬프트 박스 종말. AI 앱이 사용자 행동을 관찰하고 선제적으로 행동 제안. IDE→리팩토링, CRM→팔로업.

**왜 지금인지:** AI가 컨텍스트 이해 + 행동 예측 가능. 채팅 인터페이스는 학습 바퀴였을 뿐.

**적합한 창업자:** UX/제품 디자인 + AI 시스템 경험.

**한국 시장 적용:** 기업 업무 효율화. 차세대 생산성 도구 시장.

---

## 36. Blockchain Privacy Networks — 블록체인 프라이버시 네트워크

- **소스:** a16z 2026
- **키워드:** 프라이버시, privacy, 블록체인, blockchain, zk, 영지식, 암호화, chain
- **한국 적용:** 개인정보보호법 강화, 프라이버시 기술 수요

**설명:** 프라이버시가 블록체인의 가장 중요한 차별점. 프라이버시 체인은 강력한 네트워크 효과와 록인 생성.

**왜 지금인지:** 퍼블릭 체인의 범용화로 차별화 어려움. 프라이버시만이 진정한 록인 제공.

**적합한 창업자:** 암호학/ZK 전문가 + 블록체인 인프라 경험.

**한국 시장 적용:** 개인정보보호법 강화. 프라이버시 보존 기술 수요 급증.

---

## 37. Prediction Markets Evolution — 예측 시장 진화

- **소스:** a16z 2026
- **키워드:** prediction market, 예측, 베팅, polymarket, 오라클, oracle, 거버넌스, 선거
- **한국 적용:** 정보 예측 시장, AI 기반 여론 분석

**설명:** 예측 시장이 주류화. 더 많은 계약, AI 에이전트 트레이더, LLM 오라클로 분쟁 해결.

**왜 지금인지:** Polymarket 등 주류 진입. AI 에이전트가 새로운 예측 시그널 발굴.

**적합한 창업자:** 크립토 + 정치/경제 데이터 + AI 경험.

**한국 시장 적용:** 정보 예측/분석 시장. 규제 프레임워크 필요.

---

## 38. RWA Tokenization & Stablecoin Onramps — 실물자산 토큰화/온램프

- **소스:** a16z 2026
- **키워드:** rwa, 토큰화, tokenization, 온램프, onramp, 스테이블코인, 결제, 지갑, wallet
- **한국 적용:** STO 시장 개방, 스테이블코인 결제 인프라

**설명:** 실물자산의 크립토 네이티브 토큰화(퍼프스 등) + 스테이블코인 온/오프램프 인프라 구축.

**왜 지금인지:** 스테이블코인 거래량 $46T/년, Visa의 3배. 온/오프램프가 마지막 미해결 과제.

**적합한 창업자:** 금융/결제 + 블록체인 인프라 경험.

**한국 시장 적용:** STO 시장 2025년 개방. 크로스보더 결제 인프라 수요.

---

## 39. Know Your Agent (KYA) — 에이전트 신원 인증

- **소스:** a16z 2026
- **키워드:** kya, kyc, 에이전트, agent, identity, 신원, 인증, 크리덴셜, 디지털신원
- **한국 적용:** AI 에이전트 경제 대비 신원인증 체계

**설명:** AI 에이전트가 인간 직원의 96배. 에이전트에 KYC처럼 암호학적 서명 크리덴셜 부여. KYA 시대.

**왜 지금인지:** 비인간 디지털 신원이 급증하나 금융 인프라 미비. 에이전트 경제의 병목이 지능→신원으로 이동.

**적합한 창업자:** 디지털 신원/DID + 금융 인프라 경험.

**한국 시장 적용:** 디지털 신원 인증 시장. 마이데이터/DID 인프라 확장.

---

## 40. Healthy Actives Healthcare — 건강한 능동적 소비자 헬스케어

- **소스:** a16z 2026
- **키워드:** 건강, health, 예방, prevention, 웰니스, wellness, 모니터링, 구독, 보험, 헬스테크
- **한국 적용:** 디지털 헬스케어 시장, 예방의학 수요 증가

**설명:** 아프지 않지만 건강을 적극 모니터링하는 "건강한 능동적 소비자" 세그먼트 부상.

**왜 지금인지:** AI 기반 의료비 절감 + 예방 중심 보험 상품 + 소비자의 구독 지불 의향 증가.

**적합한 창업자:** 의료/헬스테크 + 소비자 제품 경험.

**한국 시장 적용:** 디지털 헬스케어 시장 성장. 건강검진 문화 + 웨어러블 보급.

---

## 41. Financial Infrastructure Modernization — 금융 인프라 현대화

- **소스:** a16z 2026
- **키워드:** 금융, finance, banking, 은행, insurance, 보험, 레거시, legacy, 모기지, mortgage, 현대화
- **한국 적용:** 금융사 레거시 시스템 교체, 인슈어테크

**설명:** 은행/보험사의 레거시 시스템을 AI 네이티브로 재구축. 카테고리 경계 해체, 워크플로우 병렬화.

**왜 지금인지:** AI 미활용 리스크가 시스템 교체 리스크를 초과. 레거시 벤더 계약 만료 사이클.

**적합한 창업자:** 금융 IT + AI 시스템 경험.

**한국 시장 적용:** 금융사 차세대 시스템 구축. 인슈어테크 시장 성장.

---

## 42. AI-Built University — AI 기반 대학

- **소스:** a16z 2026
- **키워드:** 교육, education, 대학, university, 적응학습, adaptive, 튜터링, tutoring, 커리큘럼
- **한국 적용:** 에듀테크 시장, AI 기반 교육 혁신

**설명:** AI를 부분 적용하는 게 아닌, AI로 처음부터 설계된 대학. 적응형 교과과정, 실시간 학습 경로 최적화.

**왜 지금인지:** ASU+OpenAI 등 선행 사례. AI 리터러시가 교양 필수 과목화.

**적합한 창업자:** 교육 혁신 + AI 시스템 + 대학 운영 경험.

**한국 시장 적용:** 에듀테크 시장 폭발. 대학 구조 개혁 논의 활발.

---

## 43. ML Robotics — ML 기반 로보틱스

- **소스:** YC 2024 (20 Categories)
- **키워드:** 로봇, robot, 로보틱스, robotics, ml, 조작, manipulation, 자동화, 자율
- **한국 적용:** 로봇 산업 정부 투자, 협동로봇 시장

**설명:** ML/딥러닝을 핵심으로 하는 차세대 로보틱스. 범용 조작, 이동, 인지.

**왜 지금인지:** 파운데이션 모델이 로봇 제어에 적용 가능. 시뮬레이션→실세계 전이 기술 발전.

**적합한 창업자:** 로보틱스 + ML/CV PhD.

**한국 시장 적용:** 로봇산업 종합계획. 협동로봇 세계 시장 선도.

---

## 44. ML Physical World Simulation — ML 물리 세계 시뮬레이션

- **소스:** YC 2024 (20 Categories)
- **키워드:** 시뮬레이션, simulation, physics, 물리, 디지털트윈, digital twin, 가상, synthetic
- **한국 적용:** 디지털 트윈 국가사업, 자율주행 시뮬레이션

**설명:** ML로 물리 세계를 정밀 시뮬레이션. 자율주행/로봇/건축/기후 예측 등에 적용.

**왜 지금인지:** Neural physics simulation 성능 급상승. 실시간 시뮬레이션 가능.

**적합한 창업자:** 물리 시뮬레이션 + ML 경험.

**한국 시장 적용:** 디지털 트윈 국가사업. 자율주행 시뮬레이션 수요.

---

## 45. Defense Tech — 국방 기술

- **소스:** YC 2024 (20 Categories)
- **키워드:** 국방, defense, military, 군사, 드론, drone, 무인, 안보, 방산
- **한국 적용:** 방산 수출 호황, AI 국방 전환

**설명:** AI/자율화 기반 차세대 국방 기술. 드론, 자율무기, 사이버 방어, ISR.

**왜 지금인지:** 글로벌 안보 위기 심화. 군사 AI 투자 급증. 상업 기술의 군사 전용 가속.

**적합한 창업자:** 군 경험 + 기술 창업자.

**한국 시장 적용:** 방산 수출 $170억+. K-방산 브랜드 성장.

---

## 46. Climate Tech — 기후 기술

- **소스:** YC 2024 (20 Categories)
- **키워드:** 기후, climate, 탄소, carbon, 에너지, energy, 재생에너지, renewable, 탈탄소
- **한국 적용:** 2050 탄소중립 정책, 탄소배출권 거래

**설명:** AI 기반 기후 솔루션 — 탄소 포집, 에너지 최적화, 기후 모니터링, 지속가능 소재.

**왜 지금인지:** 기후 위기 심화 + 탄소중립 정책 가속 + AI로 기후 모델링/최적화 가능.

**적합한 창업자:** 에너지/환경공학 + AI/데이터 경험.

**한국 시장 적용:** 2050 탄소중립 로드맵. RE100 기업 확대. 탄소배출권 시장.

---

## 47. Commercial Open Source Software — 상업적 오픈소스 소프트웨어

- **소스:** YC 2024 (20 Categories)
- **키워드:** 오픈소스, open source, oss, 커뮤니티, community, 개발자, developer, 인프라
- **한국 적용:** 오픈소스 생태계 성장, 공공 SW 오픈소스 전환

**설명:** 오픈소스를 기반으로 상업적 가치를 창출하는 비즈니스 모델 (managed services, enterprise features).

**왜 지금인지:** AI/LLM 시대 오픈소스 모델 폭발. 클라우드 네이티브 인프라 오픈소스화.

**적합한 창업자:** 오픈소스 커뮤니티 빌더 + 엔터프라이즈 세일즈.

**한국 시장 적용:** 공공SW 오픈소스 전환 정책. 개발자 생태계 성장.

---

## 48. Spatial Computing — 공간 컴퓨팅

- **소스:** YC 2024 (20 Categories)
- **키워드:** spatial, 공간, ar, vr, xr, vision pro, 메타버스, 혼합현실, mixed reality
- **한국 적용:** XR 콘텐츠 시장, AR/VR 디바이스 보급

**설명:** AR/VR/MR 기반 공간 컴퓨팅 앱과 경험. 업무, 교육, 엔터테인먼트 등.

**왜 지금인지:** Apple Vision Pro, Meta Quest 3 등 하드웨어 성숙. 공간 인터페이스 표준화.

**적합한 창업자:** XR 개발 + 3D/공간 인터랙션 경험.

**한국 시장 적용:** XR 콘텐츠 수출. 정부 메타버스 사업.

---

## 49. Explainable AI — 설명 가능한 AI

- **소스:** YC 2024 (20 Categories)
- **키워드:** 설명가능, explainable, xai, 해석, interpretable, 투명성, transparency, 규제, 신뢰
- **한국 적용:** AI 규제 프레임워크, EU AI Act 대응

**설명:** AI 의사결정의 투명성/해석가능성 보장. 규제 준수, 신뢰 구축에 필수.

**왜 지금인지:** EU AI Act, 한국 AI 규제 프레임워크 준비. 금융/의료 등 고위험 분야 필수 요구.

**적합한 창업자:** ML 리서치 + 규제/컴플라이언스 경험.

**한국 시장 적용:** AI 윤리 가이드라인, 신뢰 AI 인증. 금융/의료 규제.

---

## 50. LLMs for Back Office — LLM 백오피스 자동화

- **소스:** YC 2024 (20 Categories)
- **키워드:** 백오피스, back office, 회계, accounting, hr, 인사, 급여, payroll, 경비, 관리
- **한국 적용:** 중소기업 백오피스 자동화 수요

**설명:** 회계, 인사, 급여, 경비 등 백오피스 업무를 LLM으로 자동화.

**왜 지금인지:** LLM이 문서 이해/처리 수준 도달. 중소기업의 관리 비용 절감 수요.

**적합한 창업자:** 백오피스 SaaS + AI 제품 경험.

**한국 시장 적용:** 중소기업 300만+ 백오피스 디지털화. 세무/회계 자동화 시장.

---

## 51. Small Fine-Tuned Models — 소형 특화 모델

- **소스:** YC 2024 (20 Categories)
- **키워드:** small model, 소형모델, fine-tuned, 특화, edge, 엣지, on-device, 온디바이스, 경량
- **한국 적용:** 엣지 AI 시장, 온디바이스 AI 수요

**설명:** 대형 범용 모델 대신 소형 도메인 특화 파인튜닝 모델. 엣지/온디바이스 배포에 최적.

**왜 지금인지:** LoRA/QLoRA로 효율적 파인튜닝. 엣지 디바이스 성능 향상. 프라이버시/지연시간 이점.

**적합한 창업자:** ML 최적화 + 엣지 디바이스/IoT 경험.

**한국 시장 적용:** 삼성/LG 온디바이스 AI 전략. 엣지 AI 반도체 시장.

---

## 52. Enterprise Glue — 엔터프라이즈 연결 소프트웨어

- **소스:** YC 2024 (20 Categories)
- **키워드:** integration, 통합, 연결, glue, api, workflow, 자동화, zapier, middleware
- **한국 적용:** 기업 시스템 통합 수요, iPaaS 시장

**설명:** 기업 내 분절된 시스템/앱을 AI로 지능적으로 연결하는 미들웨어/글루 소프트웨어.

**왜 지금인지:** SaaS 파편화 심화. AI 에이전트가 시스템 간 연결의 복잡성 해소 가능.

**적합한 창업자:** 엔터프라이즈 통합 + AI 제품 경험.

**한국 시장 적용:** 대기업 레거시 시스템 연결. RPA→AI 에이전트 전환.

---

## 53. Healthcare Middlemen Disruption — 헬스케어 중개업 혁신

- **소스:** YC 2024 (20 Categories)
- **키워드:** 의료, healthcare, 중개, middlemen, pbm, 보험청구, 청구, billing, 비용절감
- **한국 적용:** 의료 비효율 개선, 건강보험 관리 혁신

**설명:** 의료 시스템의 비효율적 중개자(PBM, 보험 중개, 청구 처리)를 AI로 대체/혁신.

**왜 지금인지:** 의료비 급증 + AI가 복잡한 의료 행정 처리 가능 + 규제 변화.

**적합한 창업자:** 의료 행정/보험 + 테크 경험.

**한국 시장 적용:** 건강보험 급여관리. 의료 행정 효율화 수요.

---

## 54. Bio Foundation Models — 바이오 파운데이션 모델

- **소스:** YC 2024 (20 Categories)
- **키워드:** 바이오, bio, 단백질, protein, 유전체, genomics, 신약, drug, 파운데이션모델
- **한국 적용:** 바이오 AI 신약 개발, K-바이오 성장

**설명:** 단백질 구조, 유전체, 세포 등 생물학적 데이터를 위한 파운데이션 모델.

**왜 지금인지:** AlphaFold 이후 바이오 AI 폭발. 대규모 생물학 데이터셋 축적.

**적합한 창업자:** 생물학/화학 PhD + ML 엔지니어.

**한국 시장 적용:** K-바이오 성장 가속. 바이오 AI 신약 정부 투자.

---

## 55. Cancer Detection & Treatment — 암 진단/치료 AI

- **소스:** YC 2024 (20 Categories)
- **키워드:** 암, cancer, 진단, diagnosis, 치료, treatment, 종양, oncology, 조기발견
- **한국 적용:** 암 검진 국가사업, 디지털 헬스케어

**설명:** AI 기반 조기 암 진단, 맞춤형 치료 계획, 신약 후보 발굴.

**왜 지금인지:** 멀티모달 AI가 의료 영상/병리 분석 수준 도달. 정밀의료 시대.

**적합한 창업자:** 종양학/의료 + AI/의료영상 경험.

**한국 시장 적용:** 국가 암 검진 프로그램. 디지털 헬스케어 규제 완화.

---

## 56. Healthcare MSO (Management Services Organization) — 헬스케어 MSO

- **소스:** YC 2024 (20 Categories)
- **키워드:** mso, 병원관리, 의원, clinic, 경영지원, 운영, practice management, 의료경영
- **한국 적용:** 개원의 경영지원, 의원 프랜차이즈

**설명:** AI 기반 의료기관 경영지원 서비스(MSO). 재무, 인사, 마케팅, 보험청구 등을 AI로 통합 관리.

**왜 지금인지:** 개원 비용 상승 + 행정 복잡도 증가. AI로 의원 운영 효율화 가능.

**적합한 창업자:** 의료 경영 + 테크 스타트업 경험.

**한국 시장 적용:** 개원의 9만+. 의원 경영지원 수요 증가.

---

## 57. Dev Tools AI — AI 기반 개발자 도구

- **소스:** YC 2024 (20 Categories)
- **키워드:** devtools, 개발도구, ide, 코딩, coding, 테스트, testing, ci, cd, 디버깅
- **한국 적용:** 개발자 생산성 도구 시장, SW 테스팅 자동화

**설명:** AI 네이티브 개발자 도구 — 코딩, 테스트, 디버깅, 코드 리뷰, CI/CD 자동화.

**왜 지금인지:** Cursor/Copilot 증명된 시장. 테스트/디버깅/리뷰 등 미개척 영역 남아있음.

**적합한 창업자:** 개발 도구 + AI 제품 경험.

**한국 시장 적용:** 국내 SW 개발자 100만+. 생산성 도구 수요.

---

## 58. AI Enterprise Software — AI 엔터프라이즈 소프트웨어 (범용)

- **소스:** YC 2024 (20 Categories)
- **키워드:** enterprise, 기업, ai, sw, 소프트웨어, 자동화, 업무, 생산성, workflow
- **한국 적용:** 기업 AI 도입 가속, B2B SaaS 성장

**설명:** AI를 핵심으로 한 범용 엔터프라이즈 소프트웨어. 기존 카테고리를 AI로 재정의.

**왜 지금인지:** AI 도입 필수화. 비AI 기업 SW는 도태.

**적합한 창업자:** 엔터프라이즈 SW + AI 경험.

**한국 시장 적용:** 기업 AI 도입율 빠르게 증가. B2B SaaS 시장 성장.

---

## 59. Stablecoin Finance (2024 Original) — 스테이블코인 금융 (2024 원본)

- **소스:** YC 2024 (20 Categories)
- **키워드:** stablecoin, 스테이블코인, 금융, finance, defi, 결제, payment, 송금
- **한국 적용:** 가상자산법 기반 스테이블코인 서비스

**설명:** 스테이블코인 기반 금융 서비스 — 결제, 대출, 저축, 송금.

**왜 지금인지:** 스테이블코인 시가총액 성장, 규제 프레임워크 형성.

**적합한 창업자:** 핀테크 + 크립토 경험.

**한국 시장 적용:** 가상자산법 시행. 크로스보더 결제 수요.

---

## 60. ERP Modernization — ERP 현대화

- **소스:** YC 2024 (20 Categories)
- **키워드:** erp, sap, oracle, 전사자원, 자원관리, 현대화, modernization, 클라우드
- **한국 적용:** SAP/Oracle 레거시 교체, 클라우드 ERP 전환

**설명:** 레거시 ERP(SAP, Oracle)를 AI 네이티브 클라우드 기반으로 현대화.

**왜 지금인지:** SAP S/4HANA 마이그레이션 마감 압박. AI가 ERP 패러다임 변화.

**적합한 창업자:** ERP 컨설팅/구현 + 클라우드/AI 경험.

**한국 시장 적용:** 대기업 SAP 교체 사이클. 중소기업 클라우드 ERP 도입.

---

## 61. Space Tech — 우주 기술

- **소스:** YC 2024 (20 Categories)
- **키워드:** 우주, space, 위성, satellite, 발사, launch, 지구관측, earth observation
- **한국 적용:** 누리호 성공, 한국 우주 산업 육성

**설명:** 위성 제조/발사, 지구 관측, 우주 인프라, 궤도 서비스 등.

**왜 지금인지:** 발사 비용 급감. 소형위성 시장 폭발. 우주 데이터 활용 증가.

**적합한 창업자:** 항공우주 엔지니어 + 스타트업 경험.

**한국 시장 적용:** 누리호/다누리 성공. 정부 우주산업 클러스터 육성.

---

## 62. Manufacturing AI — 제조 AI

- **소스:** YC 2024 (20 Categories)
- **키워드:** 제조, manufacturing, 품질, quality, 공정, process, 최적화, 불량, 예지보전
- **한국 적용:** 스마트팩토리 2.0, 제조 AI 고도화

**설명:** 제조 공정의 AI 최적화 — 품질 검사, 예지 보전, 공정 최적화, 공급망 관리.

**왜 지금인지:** 센서/데이터 축적 + AI 모델 성능 향상으로 실시간 공정 최적화 가능.

**적합한 창업자:** 제조 도메인 + AI/IoT 경험.

**한국 시장 적용:** 스마트팩토리 3만+ 구축 목표. 제조 AI 정부 지원.

### widget/EMBED.md

# 라온 웹챗 위젯 — 임베드 가이드

## 빠른 시작

k-startup.ai (또는 다른 웹사이트)에 아래 한 줄 추가:

```html
<script src="https://k-startup.ai/widget/raon-chat.min.js" data-api="https://api.k-startup.ai"></script>
```

끝. `</body>` 바로 위에 넣으면 된다.

## 옵션 (data 속성)

| 속성 | 기본값 | 설명 |
|------|--------|------|
| `data-api` | `http://localhost:8400` | raon-os server.py API URL |
| `data-title` | `라온 AI 비서` | 위젯 헤더 제목 |
| `data-model` | `qwen3:8b` | Ollama 모델명 |

## 파일 구성

| 파일 | 용도 |
|------|------|
| `raon-chat.js` | 개발용 (8.7KB, 주석 포함) |
| `raon-chat.min.js` | 프로덕션용 (6.9KB, minified) |
| `raon-chat.html` | 독립 실행 프리뷰 |

## 서버 요구사항

1. **raon-os server.py** 실행 중이어야 함 (port 8400)
2. CORS `*` 설정 완료 (외부 도메인에서 호출 가능)
3. launchd로 상시 구동: `raon.sh install`

## 배포 체크리스트

- [ ] server.py를 프로덕션 서버에 배포 (또는 Mac Studio에서 구동 + 도메인 연결)
- [ ] `data-api` URL을 실제 API 엔드포인트로 변경
- [ ] SSL/HTTPS 적용 (mixed content 방지)
- [ ] raon-chat.min.js를 k-startup.ai에 호스팅
- [ ] 테스트: PDF 업로드, 각 모드(평가/개선/매칭/체크리스트) 동작 확인

## 배포 옵션

### A. 정적 호스팅 (권장)
k-startup.ai가 Vercel/Netlify라면 `public/` 또는 `static/`에 `raon-chat.min.js` 복사.

### B. CDN
npm 퍼블리시 후 unpkg/jsdelivr 사용:
```html
<script src="https://unpkg.com/@yeomyeonggeori/raon-os@latest/widget/raon-chat.min.js" data-api="https://api.k-startup.ai"></script>
```

### C. 인라인
8KB 미만이므로 HTML에 직접 인라인도 가능.

## API 엔드포인트

위젯이 호출하는 API:

| 메서드 | 경로 | 설명 |
|--------|------|------|
| POST | `/v1/evaluate` | 사업계획서 평가 |
| POST | `/v1/improve` | 개선안 생성 |
| POST | `/v1/match` | 지원사업 매칭 |
| POST | `/v1/checklist` | 체크리스트 생성 |

Body: `{ "text": "...", "model": "qwen3:8b", "pdf_base64": "..." }`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lifeissea",
  "slug": "raon-os",
  "displayName": "Raon OS",
  "latest": {
    "version": "0.7.26",
    "publishedAt": 1771636212781,
    "commit": "https://github.com/openclaw/skills/commit/86aef302a0f259dc611b71f8a006d79a16626e83"
  },
  "history": [
    {
      "version": "0.7.23",
      "publishedAt": 1771509980597,
      "commit": "https://github.com/openclaw/skills/commit/5df2117975058ca1f5232b18f6c9960b56eacefc"
    },
    {
      "version": "0.7.17",
      "publishedAt": 1771494993971,
      "commit": "https://github.com/openclaw/skills/commit/871e6f4b3fb36ae2ea0b6becfb190f20328528cb"
    },
    {
      "version": "0.7.10",
      "publishedAt": 1771415071334,
      "commit": "https://github.com/openclaw/skills/commit/49290ae31fa28c4bbb52031c25b858ab96235e1f"
    },
    {
      "version": "0.7.9",
      "publishedAt": 1771414068689,
      "commit": "https://github.com/openclaw/skills/commit/defcbacfa301fd329c05a1b98dca8b5ad3dc7b0b"
    }
  ]
}
```

### bin/raon-os.js

```javascript
#!/usr/bin/env node
/**
 * raon-os — bin entry point
 * Delegates to scripts/raon.sh (bash implementation)
 */
const { spawnSync } = require("child_process");
const path = require("path");

const sh = path.join(__dirname, "..", "scripts", "raon.sh");
const result = spawnSync(sh, process.argv.slice(2), {
  stdio: "inherit",
  shell: false,
});
process.exit(result.status ?? 1);
```

### package.json

```json
{
  "name": "@yeomyeonggeori/raon-os",
  "version": "0.7.26",
  "description": "AI-powered startup companion for Korean founders. Evaluate business plans, match government funding (TIPS, K-Startup), connect with investors — all through natural conversation.",
  "keywords": [
    "openclaw",
    "openclaw-skill",
    "startup",
    "korean-startup",
    "business-plan",
    "government-funding",
    "tips",
    "k-startup",
    "ai-agent",
    "raon",
    "사업계획서",
    "정부지원사업",
    "스타트업",
    "창업"
  ],
  "homepage": "https://k-startup.ai",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/yeomyeonggeori/raon-os.git"
  },
  "author": "Yeomyeonggeori Inc. <iam@dawn.kim>",
  "license": "MIT",
  "bin": {
    "raon-os": "bin/raon-os.js"
  },
  "main": "scripts/server.py",
  "engines": {
    "node": ">=18"
  }
}
```

### scripts/crawlers/__init__.py

```python
```

### scripts/crawlers/financial_crawler.py

```python
#!/usr/bin/env python3
"""
KODIT/KIBO 금융 상품 정보 업데이트 크롤러

FINANCIAL_PRODUCTS 정적 데이터를 기반으로
실시간 URL 유효성 체크 및 금리 업데이트.

⚠️ urllib.request 사용 (requests 없음)
⚠️ Python 3.9+ compatible
"""
from __future__ import annotations

import json
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

SCRIPT_DIR = Path(__file__).resolve().parent.parent
BASE_DIR = SCRIPT_DIR.parent
EVAL_DATA_DIR = BASE_DIR / "eval_data"

sys.path.insert(0, str(SCRIPT_DIR))

from financial_map import FINANCIAL_PRODUCTS

USER_AGENT = "RaonOS-Crawler/0.7.6 (+https://k-startup.ai; url-health-check)"
CHECK_TIMEOUT = 10
CRAWL_DELAY = 1.0

OUTPUT_FILE = EVAL_DATA_DIR / "financial_products_updated.json"


def check_url_alive(url: str) -> tuple:
    """
    URL 유효성 체크.

    Returns:
        (is_alive: bool, status_code: int, response_time_ms: float)
    """
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": USER_AGENT},
    )
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=CHECK_TIMEOUT) as resp:  # nosec B310
            elapsed = (time.time() - start) * 1000
            return True, resp.getcode(), round(elapsed, 1)
    except urllib.error.HTTPError as e:
        elapsed = (time.time() - start) * 1000
        # 4xx는 URL 자체는 살아있음
        if e.code < 500:
            return True, e.code, round(elapsed, 1)
        return False, e.code, round(elapsed, 1)
    except Exception as e:
        elapsed = (time.time() - start) * 1000
        print(f"[financial_crawler] 연결 실패 {url}: {e}", file=sys.stderr)
        return False, 0, round(elapsed, 1)


def extract_rate_from_html(html: str, product_name: str) -> Optional[str]:
    """HTML에서 금리 정보 추출 시도."""
    import re

    if not html:
        return None

    patterns = [
        r"금리[:\s]*(\d+\.?\d*)\s*%",
        r"이자율[:\s]*(\d+\.?\d*)\s*%",
        r"연\s*(\d+\.?\d*)\s*%",
    ]
    for pat in patterns:
        m = re.search(pat, html)
        if m:
            rate_val = float(m.group(1))
            if 0.1 <= rate_val <= 20:  # 현실적 금리 범위
                return f"{rate_val}%"
    return None


def fetch_page(url: str) -> Optional[str]:
    """페이지 HTML 가져오기."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=CHECK_TIMEOUT) as resp:  # nosec B310
            charset = "utf-8"
            ct = resp.headers.get("Content-Type", "")
            if "euc-kr" in ct.lower():
                charset = "euc-kr"
            return resp.read().decode(charset, errors="replace")
    except Exception:
        return None


def update_products(dry_run: bool = False) -> list:
    """
    FINANCIAL_PRODUCTS 전체 URL 유효성 체크 및 금리 업데이트.

    Returns:
        업데이트된 상품 목록
    """
    print("[financial_crawler] 금융 상품 URL 체크 시작", file=sys.stderr)
    updated_products = []
    check_time = datetime.now(timezone.utc).isoformat()

    for product in FINANCIAL_PRODUCTS:
        url = product.get("url", "")
        if not url:
            updated_products.append({**product, "url_status": "no_url"})
            continue

        print(f"[financial_crawler] 체크 중: {product['name'][:40]}...", file=sys.stderr)
        is_alive, status_code, resp_time = check_url_alive(url)

        updated = dict(product)
        updated["url_check"] = {
            "alive": is_alive,
            "status_code": status_code,
            "response_time_ms": resp_time,
            "checked_at": check_time,
        }

        # URL 살아있으면 금리 업데이트 시도
        if is_alive and product.get("type") in ("융자", "보증"):
            html = fetch_page(url)
            new_rate = extract_rate_from_html(html, product["name"])
            if new_rate:
                old_rate = product.get("rate", "N/A")
                if new_rate != old_rate:
                    print(
                        f"[financial_crawler] 금리 업데이트: {product['name']}: "
                        f"{old_rate} → {new_rate}",
                        file=sys.stderr,
                    )
                    updated["rate"] = new_rate
                    updated["rate_updated_at"] = check_time

        status_emoji = "✅" if is_alive else "❌"
        print(
            f"  {status_emoji} {product['name'][:35]}: "
            f"HTTP {status_code} ({resp_time}ms)",
            file=sys.stderr,
        )

        updated_products.append(updated)
        time.sleep(CRAWL_DELAY)

    # 결과 저장
    if not dry_run:
        EVAL_DATA_DIR.mkdir(parents=True, exist_ok=True)
        with open(str(OUTPUT_FILE), "w", encoding="utf-8") as f:
            json.dump(
                {
                    "updated_at": check_time,
                    "total": len(updated_products),
                    "alive_count": sum(1 for p in updated_products if p.get("url_check", {}).get("alive")),
                    "products": updated_products,
                },
                f,
                ensure_ascii=False,
                indent=2,
            )
        print(f"[financial_crawler] 저장 완료: {OUTPUT_FILE}", file=sys.stderr)

    alive = sum(1 for p in updated_products if p.get("url_check", {}).get("alive"))
    print(f"[financial_crawler] 완료: {alive}/{len(updated_products)}개 URL 정상", file=sys.stderr)
    return updated_products


def get_updated_products() -> list:
    """
    저장된 업데이트 결과 로드. 없으면 원본 반환.
    """
    if OUTPUT_FILE.exists():
        try:
            with open(str(OUTPUT_FILE), "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("products", FINANCIAL_PRODUCTS)
        except Exception:
            pass
    return FINANCIAL_PRODUCTS


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="금융 상품 URL 유효성 체크")
    parser.add_argument("--dry-run", action="store_true", help="파일 저장 없이 결과 확인")
    args = parser.parse_args()

    results = update_products(dry_run=args.dry_run)
    print(f"\n체크 완료: {len(results)}개 상품")
    alive = sum(1 for r in results if r.get("url_check", {}).get("alive"))
    print(f"URL 정상: {alive}/{len(results)}")
```

### scripts/crawlers/semas_crawler.py

```python
#!/usr/bin/env python3
"""
소상공인시장진흥공단 지원사업 크롤러

URL: https://www.semas.or.kr/web/SUB02/SUB0201.cmdc (사업공고)
robots.txt 확인 후 적절한 딜레이(1초) 적용

저장: eval_data/semas_programs.jsonl (APPEND 전용)
필드: name, track, target, amount, deadline, url, crawled_at

⚠️ urllib.request 사용 (requests 없음)
⚠️ Python 3.9+ compatible
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.request
import urllib.error
import urllib.robotparser
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

SCRIPT_DIR = Path(__file__).resolve().parent.parent
BASE_DIR = SCRIPT_DIR.parent
EVAL_DATA_DIR = BASE_DIR / "eval_data"

# 타겟 URL
SEMAS_BASE_URL = "https://www.semas.or.kr"
SEMAS_LIST_URL = "https://www.semas.or.kr/web/SUB02/SUB0201.cmdc"
ROBOTS_URL = "https://www.semas.or.kr/robots.txt"

USER_AGENT = "RaonOS-Crawler/0.7.6 (+https://k-startup.ai; educational research)"
CRAWL_DELAY = 1.5  # seconds

# 출력 파일
OUTPUT_FILE = EVAL_DATA_DIR / "semas_programs.jsonl"


def check_robots_allowed(url: str) -> bool:
    """robots.txt 확인."""
    try:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(ROBOTS_URL)
        rp.read()
        allowed = rp.can_fetch(USER_AGENT, url)
        print(f"[semas_crawler] robots.txt: {'허용' if allowed else '차단'} — {url}", file=sys.stderr)
        return allowed
    except Exception as e:
        print(f"[semas_crawler] robots.txt 확인 실패: {e}", file=sys.stderr)
        return True  # 확인 불가 시 허용 (보수적)


def fetch_url(url: str, timeout: int = 15) -> Optional[str]:
    """URL 페치 (urllib, User-Agent 설정)."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "ko-KR,ko;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:  # nosec B310
            charset = "utf-8"
            content_type = resp.headers.get("Content-Type", "")
            if "euc-kr" in content_type.lower():
                charset = "euc-kr"
            elif "utf-8" in content_type.lower():
                charset = "utf-8"
            return resp.read().decode(charset, errors="replace")
    except urllib.error.HTTPError as e:
        print(f"[semas_crawler] HTTP {e.code}: {url}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[semas_crawler] 페치 실패: {e}", file=sys.stderr)
        return None


def parse_program_list(html: str) -> list:
    """
    HTML에서 지원사업 목록 파싱.
    실제 HTML 구조에 맞게 파싱 (정규식 기반).
    """
    import re
    programs = []

    # 소진공 공고 목록 패턴 (tr > td 기반)
    # 간략한 파싱 - 실제 HTML 구조에 따라 조정 필요
    row_pattern = re.compile(
        r'<tr[^>]*>.*?<td[^>]*>(.*?)</td>.*?<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>.*?</tr>',
        re.DOTALL | re.IGNORECASE,
    )

    for m in row_pattern.finditer(html):
        link = m.group(2)
        title = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        if not title:
            continue

        # 절대 URL 변환
        if link.startswith("/"):
            link = SEMAS_BASE_URL + link
        elif not link.startswith("http"):
            continue

        programs.append({"title": title, "url": link})

    return programs


def parse_program_detail(html: str, url: str) -> Optional[dict]:
    """지원사업 상세 페이지 파싱."""
    import re

    if not html:
        return None

    # 기본 텍스트 추출
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text).strip()

    # 마감일 추출
    deadline = None
    deadline_patterns = [
        r"모집[기간\s]*[:\s]*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})\s*[~\-]\s*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})",
        r"신청[기간\s]*[:\s]*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})\s*[~\-]\s*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})",
        r"접수[기간\s]*[:\s]*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})\s*[~\-]\s*(\d{4}[.\-/]\d{1,2}[.\-/]\d{1,2})",
    ]
    for pat in deadline_patterns:
        m = re.search(pat, text)
        if m:
            deadline = m.group(2)  # 종료일
            break

    # 지원 금액 추출
    amount = None
    amount_patterns = [
        r"지원[금액\s]*[:\s]*([0-9,]+\s*(?:만원|억원|천만원))",
        r"최대\s*([0-9,]+\s*(?:만원|억원|천만원))",
    ]
    for pat in amount_patterns:
        m = re.search(pat, text)
        if m:
            amount = m.group(1).strip()
            break

    # 제목 추출
    title_m = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    name = re.sub(r"<[^>]+>", "", title_m.group(1)).strip() if title_m else "소진공 지원사업"

    # 트랙 분류 (간단)
    track = "B"  # 소진공은 기본 Track B
    if any(kw in text for kw in ["기술", "R&D", "스마트", "디지털"]):
        track = "AB"

    return {
        "name": name,
        "track": track,
        "target": "소상공인",
        "amount": amount or "상세 페이지 참고",
        "deadline": deadline or "상세 페이지 참고",
        "url": url,
        "crawled_at": datetime.now(timezone.utc).isoformat(),
    }


def save_to_jsonl(record: dict) -> None:
    """eval_data/semas_programs.jsonl에 APPEND 저장."""
    EVAL_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(str(OUTPUT_FILE), "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"[semas_crawler] 저장: {record['name'][:40]}", file=sys.stderr)


def crawl(max_pages: int = 2, dry_run: bool = False) -> list:
    """
    소진공 지원사업 크롤링 메인.

    Args:
        max_pages: 최대 페이지 수
        dry_run: True면 파일 저장 없이 결과만 반환

    Returns:
        수집된 지원사업 목록
    """
    print(f"[semas_crawler] 소진공 크롤링 시작 (max_pages={max_pages})", file=sys.stderr)

    # robots.txt 확인
    if not check_robots_allowed(SEMAS_LIST_URL):
        print("[semas_crawler] robots.txt에 의해 차단됨. 크롤링 중단.", file=sys.stderr)
        return []

    all_programs = []
    crawl_delay = CRAWL_DELAY

    for page in range(1, max_pages + 1):
        url = SEMAS_LIST_URL if page == 1 else f"{SEMAS_LIST_URL}?pageIndex={page}"
        print(f"[semas_crawler] 목록 페이지 {page}: {url}", file=sys.stderr)

        html = fetch_url(url)
        if not html:
            break

        programs = parse_program_list(html)
        if not programs:
            print(f"[semas_crawler] 페이지 {page}: 공고 없음 (파싱 실패 또는 빈 페이지)", file=sys.stderr)
            # 더미 레코드 하나 추가 (테스트용)
            if page == 1:
                dummy = {
                    "name": "소진공 지원사업 (연결 성공, 상세 파싱 필요)",
                    "track": "B",
                    "target": "소상공인",
                    "amount": "상세 페이지 참고",
                    "deadline": "상세 페이지 참고",
                    "url": url,
                    "crawled_at": datetime.now(timezone.utc).isoformat(),
                }
                if not dry_run:
                    save_to_jsonl(dummy)
                all_programs.append(dummy)
            break

        print(f"[semas_crawler] {len(programs)}개 공고 발견", file=sys.stderr)

        for prog in programs[:5]:  # 상세 페이지 최대 5개
            time.sleep(crawl_delay)
            detail_html = fetch_url(prog["url"])
            record = parse_program_detail(detail_html, prog["url"])
            if record:
                if not record.get("name") or record["name"] == "소진공 지원사업":
                    record["name"] = prog["title"]
                if not dry_run:
                    save_to_jsonl(record)
                all_programs.append(record)

        time.sleep(crawl_delay)

    print(f"[semas_crawler] 완료: {len(all_programs)}개 수집", file=sys.stderr)
    return all_programs


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="소진공 지원사업 크롤러")
    parser.add_argument("--pages", type=int, default=2, help="최대 페이지 수")
    parser.add_argument("--dry-run", action="store_true", help="파일 저장 없이 결과 확인")
    args = parser.parse_args()

    results = crawl(max_pages=args.pages, dry_run=args.dry_run)
    print(f"\n수집 완료: {len(results)}개")
    for r in results[:3]:
        print(f"  - {r['name'][:60]}: {r.get('amount', '?')} ({r.get('deadline', '?')})")
```

### scripts/financial_map.py

```python
#!/usr/bin/env python3
"""
Raon OS — 금융맵 (융자/보증/크라우드펀딩 정보 제공)

- KODIT (신용보증기금)
- KIBO (기술보증기금)
- 소진공 정책자금
- Wadiz/Tumblbug 크라우드펀딩

Python 3.9+ compatible
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional, List

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

# ─── 금융 상품 DB ─────────────────────────────────────────────────────────────

FINANCIAL_PRODUCTS = [
    {
        "name": "청년창업 특례보증 (KODIT)",
        "provider": "신용보증기금",
        "type": "보증",
        "track": ["A", "B", "AB"],
        "target": "39세 이하 창업 3년 이내",
        "max_amount": "1억원",
        "rate": "시중금리 - 0.5%",
        "url": "https://www.kodit.co.kr",
        "keywords": ["청년", "창업", "보증"],
        "description": "신용이 부족해도 보증서로 은행 대출 가능",
    },
    {
        "name": "기술보증 (KIBO)",
        "provider": "기술보증기금",
        "type": "보증",
        "track": ["A", "AB"],
        "target": "기술 기반 창업기업",
        "max_amount": "5억원",
        "url": "https://www.kibo.or.kr",
        "keywords": ["기술", "특허", "IP"],
        "description": "기술력으로 보증, 담보 없이 최대 5억 가능",
    },
    {
        "name": "소상공인 정책자금",
        "provider": "소상공인시장진흥공단",
        "type": "융자",
        "track": ["B"],
        "target": "소상공인 (매출 10억 이하)",
        "max_amount": "7천만원",
        "rate": "2.0% (2026 기준)",
        "url": "https://www.semas.or.kr/web/SUB01/SUB0101.cmdc",
        "keywords": ["소상공인", "자영업", "음식점"],
        "description": "국민은행·기업은행 등 협력은행 통해 저금리 융자",
    },
    {
        "name": "Wadiz 크라우드펀딩",
        "provider": "Wadiz",
        "type": "크라우드펀딩",
        "track": ["B", "AB"],
        "target": "제조/콘텐츠/F&B 창업자",
        "max_amount": "제한없음 (시장 반응에 따라)",
        "url": "https://www.wadiz.kr",
        "keywords": ["제조", "굿즈", "음식", "콘텐츠"],
        "description": "초기 고객 확보 + 자금 조달 동시 가능. 성공 시 투자자 관심도 UP",
    },
    {
        "name": "희망리턴패키지",
        "provider": "소상공인시장진흥공단",
        "type": "지원금",
        "track": ["B"],
        "target": "폐업 위기 또는 전환 희망 소상공인",
        "max_amount": "최대 500만원",
        "url": "https://www.semas.or.kr",
        "keywords": ["폐업", "전환", "재기"],
        "description": "폐업 컨설팅, 점포 철거비, 재취업/재창업 교육 지원",
    },
    {
        "name": "TIPS (기술창업투자프로그램)",
        "provider": "중소벤처기업부",
        "type": "지원금+투자",
        "track": ["A"],
        "target": "기술 기반 초기 스타트업",
        "max_amount": "5억원 (R&D)",
        "url": "https://www.jointips.or.kr",
        "keywords": ["AI", "바이오", "딥테크", "R&D"],
        "description": "민간 투자 매칭 + 정부 R&D 최대 5억",
    },
    {
        "name": "Tumblbug 크라우드펀딩",
        "provider": "Tumblbug",
        "type": "크라우드펀딩",
        "track": ["B", "AB"],
        "target": "창작/문화/라이프스타일 창업자",
        "max_amount": "제한없음",
        "url": "https://www.tumblbug.com",
        "keywords": ["창작", "문화", "굿즈", "독립출판"],
        "description": "창작자 중심 펀딩 플랫폼. 소규모 프로젝트에 강점",
    },
    {
        "name": "소상공인 스마트화 지원사업",
        "provider": "소상공인시장진흥공단",
        "type": "지원금",
        "track": ["B", "AB"],
        "target": "소상공인 디지털 전환 희망 사업자",
        "max_amount": "최대 400만원",
        "url": "https://www.semas.or.kr",
        "keywords": ["디지털", "스마트", "키오스크", "앱"],
        "description": "POS, 키오스크, 스마트오더 등 디지털 전환 비용 지원",
    },
]


# ─── FinancialMap ─────────────────────────────────────────────────────────────

class FinancialMap:
    """트랙 + 키워드 기반 금융 상품 매칭 및 추천."""

    def match(
        self,
        track: str,
        keywords: Optional[List[str]] = None,
        need_loan: bool = False,
    ) -> List[dict]:
        """
        트랙 + 키워드 기반 금융 상품 매칭.

        Args:
            track: "A" | "B" | "AB"
            keywords: 추가 키워드 필터 (예: ["청년", "음식점"])
            need_loan: True면 융자/보증 우선 정렬

        Returns:
            매칭된 금융 상품 목록 (관련도 높은 순)
        """
        results = []

        for product in FINANCIAL_PRODUCTS:
            # 트랙 필터
            if track not in product["track"] and track != "AB":
                continue
            if track == "AB":
                # AB면 A, B, AB 모두 포함
                pass

            score = 0

            # 트랙 완전 일치 가산점
            if track in product["track"]:
                score += 2
            # AB 상품은 AB 트랙에서 높은 점수
            if "AB" in product["track"] and track == "AB":
                score += 1

            # 키워드 매칭
            if keywords:
                product_kws = " ".join(product.get("keywords", []) + [product["description"]])
                for kw in keywords:
                    if kw in product_kws:
                        score += 1

            # 융자 우선 필터
            if need_loan and product["type"] in ("융자", "보증"):
                score += 2

            results.append((score, product))

        # 점수 내림차순 정렬
        results.sort(key=lambda x: x[0], reverse=True)
        return [p for _, p in results]

    def format_recommendation(
        self,
        products: List[dict],
        startup_info: str = "",
    ) -> str:
        """
        금융 상품 추천 텍스트 생성.
        LLM 사용 가능 시 맞춤형, 실패 시 기본 포맷 반환.
        """
        if not products:
            return "현재 조건에 맞는 금융 상품이 없습니다. 소진공(1357)에 문의해 보세요."

        # 기본 텍스트 포맷 (LLM 없이도 동작)
        lines = ["💰 **맞춤 금융 상품 추천**\n"]
        for i, p in enumerate(products[:4], 1):
            emoji = ["🥇", "🥈", "🥉", "4️⃣"][i - 1] if i <= 4 else f"{i}."
            lines.append(f"{emoji} **{p['name']}** ({p['provider']})")
            lines.append(f"   - 유형: {p['type']}")
            lines.append(f"   - 대상: {p['target']}")
            lines.append(f"   - 최대 금액: {p['max_amount']}")
            if p.get("rate"):
                lines.append(f"   - 금리: {p['rate']}")
            lines.append(f"   - 💡 {p['description']}")
            lines.append(f"   - 🔗 {p['url']}")
            lines.append("")

        basic_text = "\n".join(lines)

        # LLM 으로 맞춤형 추천 텍스트 생성 시도
        if startup_info:
            try:
                from raon_llm import chat, prompt_to_messages

                product_summary = "\n".join([
                    f"- {p['name']}: {p['description']} (최대 {p['max_amount']})"
                    for p in products[:4]
                ])
                prompt = (
                    f"아래 창업자 정보와 금융 상품을 참고해서 맞춤 추천 설명을 작성해.\n"
                    f"쉬운 말로, 2-3문장씩 왜 이 상품이 맞는지 설명해줘. 전문용어 금지.\n\n"
                    f"창업자 정보:\n{startup_info[:500]}\n\n"
                    f"추천 상품:\n{product_summary}\n\n"
                    f"형식: 각 상품에 대해 '이 상품은 {startup_info[:30]}에게 좋은 이유: ...' 형식으로"
                )
                llm_result = chat(prompt_to_messages(prompt))
                if llm_result:
                    return basic_text + "\n---\n🤖 **라온의 맞춤 설명:**\n" + llm_result
            except Exception as e:
                print(f"[FinancialMap] LLM 추천 실패: {e}", file=sys.stderr)

        return basic_text

    def get_summary(self, track: str) -> str:
        """트랙별 금융 지원 요약."""
        summaries = {
            "A": "기술창업 Track A: TIPS R&D 최대 5억 + KIBO 기술보증 가능. 특허/기술력이 핵심입니다.",
            "B": "소상공인 Track B: 소진공 정책자금(연 2%, 최대 7천만원) + 청년이면 KODIT 특례보증. "
                 "크라우드펀딩(Wadiz)으로 초기 고객 확보도 가능.",
            "AB": "혼합 Track AB: 기술성분은 KIBO 보증, 사업체분은 소진공 자금 활용 가능. "
                  "Wadiz 크라우드펀딩으로 시장 검증도 추천.",
        }
        return summaries.get(track, "소진공(1357)에 문의하세요.")


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="금융 상품 매칭")
    parser.add_argument("--track", "-t", default="B", choices=["A", "B", "AB"])
    parser.add_argument("--keywords", "-k", nargs="*", default=[])
    parser.add_argument("--loan", action="store_true", help="융자/보증 우선")
    args = parser.parse_args()

    fm = FinancialMap()
    products = fm.match(track=args.track, keywords=args.keywords, need_loan=args.loan)
    print(fm.format_recommendation(products))
```

### scripts/gamification.py

```python
#!/usr/bin/env python3
"""
Raon OS — Gamification Engine
XP, 레벨, 뱃지 관리 시스템
"""

import json
import os
from datetime import date, datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
PROFILE_PATH = os.path.join(BASE_DIR, "user_profile.json")

# XP 테이블
XP_TABLE = {
    "evaluate": 20,
    "improve": 20,
    "re_evaluate_bonus": 30,
    "score_improve_10": 50,
    "match": 15,
    "draft": 25,
    "checklist_complete": 40,
    "valuation": 10,
    "idea": 10,
    "streak_7day": 100,
    "first_80_score": 200,
}

# 레벨 테이블
LEVELS = [
    (0, "🌱 예비창업자"),
    (100, "🌿 초기창업자"),
    (300, "🌳 성장기업"),
    (600, "🚀 스케일업"),
    (1000, "⭐ 유니콘"),
]

# 뱃지
BADGES = {
    "first_eval": {"name": "🏆 첫 평가", "desc": "첫 사업계획서 평가 완료"},
    "growth_king": {"name": "📈 성장왕", "desc": "재평가로 20점 이상 향상"},
    "match_master": {"name": "🎯 매칭 마스터", "desc": "3개 프로그램 매칭"},
    "draft_artisan": {"name": "📝 지원서 장인", "desc": "지원서 3개 생성"},
    "streak_7": {"name": "🔥 7일 연속", "desc": "일주일 연속 사용"},
    "club_90": {"name": "💎 90점 클럽", "desc": "평가 90점 이상 달성"},
}


def _default_profile():
    return {
        "xp": 0,
        "level": 1,
        "title": "🌱 예비창업자",
        "badges": [],
        "stats": {"evaluate": 0, "improve": 0, "match": 0, "draft": 0, "checklist": 0, "valuation": 0, "idea": 0},
        "scores": [],
        "streak_days": [],
        "created": date.today().isoformat(),
    }


def load_profile(path=None):
    p = path or PROFILE_PATH
    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        # ensure all keys exist
        default = _default_profile()
        for k, v in default.items():
            if k not in data:
                data[k] = v
        if isinstance(data.get("stats"), dict):
            for sk, sv in default["stats"].items():
                if sk not in data["stats"]:
                    data["stats"][sk] = sv
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return _default_profile()


def save_profile(profile, path=None):
    p = path or PROFILE_PATH
    with open(p, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)


def get_level(xp):
    """Return (level_number, title) for given XP."""
    level_num = 1
    title = LEVELS[0][1]
    for i, (threshold, t) in enumerate(LEVELS):
        if xp >= threshold:
            level_num = i + 1
            title = t
    return level_num, title


def get_next_level_xp(xp):
    """Return XP needed for next level, or None if max."""
    for threshold, _ in LEVELS:
        if xp < threshold:
            return threshold
    return None


def check_badges(profile, action, context=None):
    """Check and award badges. Returns list of newly earned badge ids."""
    context = context or {}
    new_badges = []
    earned = profile.get("badges", [])

    # first_eval
    if action == "evaluate" and "first_eval" not in earned:
        new_badges.append("first_eval")

    # club_90
    score = context.get("score")
    if score is not None and score >= 90 and "club_90" not in earned:
        new_badges.append("club_90")

    # growth_king: 재평가로 20점 이상 향상
    score_improvement = context.get("score_improvement")
    if score_improvement is not None and score_improvement >= 20 and "growth_king" not in earned:
        new_badges.append("growth_king")

    # match_master: 3개 프로그램 매칭
    if action == "match" and profile.get("stats", {}).get("match", 0) >= 3 and "match_master" not in earned:
        new_badges.append("match_master")

    # draft_artisan: 지원서 3개 생성
    if action == "draft" and profile.get("stats", {}).get("draft", 0) >= 3 and "draft_artisan" not in earned:
        new_badges.append("draft_artisan")

    # streak_7
    if len(profile.get("streak_days", [])) >= 7 and "streak_7" not in earned:
        new_badges.append("streak_7")

    return new_badges


def check_streak(profile):
    """Update streak_days with today and return current streak length."""
    today = date.today().isoformat()
    days = profile.get("streak_days", [])

    if today not in days:
        days.append(today)

    # Sort and compute consecutive days ending today
    days_sorted = sorted(set(days))
    profile["streak_days"] = days_sorted

    if not days_sorted or days_sorted[-1] != today:
        return 0

    streak = 1
    for i in range(len(days_sorted) - 1, 0, -1):
        curr = date.fromisoformat(days_sorted[i])
        prev = date.fromisoformat(days_sorted[i - 1])
        if (curr - prev).days == 1:
            streak += 1
        else:
            break

    return streak


def add_xp(action, context=None, profile_path=None):
    """
    Add XP for an action. Returns dict with xp_gained, new_badges, leveled_up, profile.
    """
    context = context or {}
    profile = load_profile(profile_path)

    xp_gained = 0
    old_level = profile["level"]

    # Base XP
    base_xp = XP_TABLE.get(action, 0)
    xp_gained += base_xp

    # Update stats
    stat_key = action if action in profile.get("stats", {}) else None
    if stat_key:
        profile["stats"][stat_key] = profile["stats"].get(stat_key, 0) + 1

    # Score tracking for evaluate
    score = context.get("score")
    if action == "evaluate" and score is not None:
        prev_scores = profile.get("scores", [])

        # Check score improvement
        if prev_scores:
            last_score = prev_scores[-1]
            improvement = score - last_score
            context["score_improvement"] = improvement

            if improvement > 0:
                xp_gained += XP_TABLE["re_evaluate_bonus"]
            if improvement >= 10:
                xp_gained += XP_TABLE["score_improve_10"]

        # First 80+ score
        if score >= 80 and not any(s >= 80 for s in prev_scores):
            xp_gained += XP_TABLE["first_80_score"]

        profile["scores"].append(score)

    # Streak
    streak = check_streak(profile)
    if streak >= 7 and streak % 7 == 0:
        xp_gained += XP_TABLE["streak_7day"]

    # Apply XP
    profile["xp"] = profile.get("xp", 0) + xp_gained
    new_level, new_title = get_level(profile["xp"])
    profile["level"] = new_level
    profile["title"] = new_title

    leveled_up = new_level > old_level

    # Badges
    new_badges = check_badges(profile, action, context)
    for b in new_badges:
        if b not in profile["badges"]:
            profile["badges"].append(b)

    save_profile(profile, profile_path)

    return {
        "xp_gained": xp_gained,
        "total_xp": profile["xp"],
        "level": new_level,
        "title": new_title,
        "leveled_up": leveled_up,
        "new_badges": [BADGES[b]["name"] for b in new_badges],
        "new_badge_ids": new_badges,
        "profile": profile,
    }


def format_profile(profile):
    """CLI-friendly profile display."""
    xp = profile.get("xp", 0)
    level, title = get_level(xp)
    next_xp = get_next_level_xp(xp)

    lines = []
    lines.append("🌅 라온 프로필")
    lines.append("=" * 40)
    lines.append(f"  칭호: {title}")
    lines.append(f"  레벨: {level}")
    lines.append(f"  XP: {xp}")
    if next_xp:
        lines.append(f"  다음 레벨까지: {next_xp - xp} XP")
    else:
        lines.append("  🎉 최고 레벨 달성!")

    badges = profile.get("badges", [])
    if badges:
        badge_names = [BADGES[b]["name"] for b in badges if b in BADGES]
        lines.append(f"\n  🏅 뱃지: {', '.join(badge_names)}")
    else:
        lines.append("\n  🏅 뱃지: (아직 없음)")

    stats = profile.get("stats", {})
    lines.append("\n  📊 통계:")
    lines.append(f"    평가: {stats.get('evaluate', 0)}회")
    lines.append(f"    매칭: {stats.get('match', 0)}회")
    lines.append(f"    지원서: {stats.get('draft', 0)}회")
    lines.append(f"    체크리스트: {stats.get('checklist', 0)}회")
    lines.append(f"    밸류에이션: {stats.get('valuation', 0)}회")

    streak = 0
    days = profile.get("streak_days", [])
    if days:
        today = date.today().isoformat()
        if days[-1] == today or (len(days) >= 1):
            # recalculate
            days_sorted = sorted(set(days))
            if days_sorted:
                streak = 1
                for i in range(len(days_sorted) - 1, 0, -1):
                    curr = date.fromisoformat(days_sorted[i])
                    prev = date.fromisoformat(days_sorted[i - 1])
                    if (curr - prev).days == 1:
                        streak += 1
                    else:
                        break
    lines.append(f"\n  🔥 연속 접속: {streak}일")

    scores = profile.get("scores", [])
    if scores:
        lines.append(f"  📈 최근 점수: {scores[-1]}점 (최고: {max(scores)}점)")

    return "\n".join(lines)


def format_xp_gain(xp_gained, new_badges=None, leveled_up=False, title=None):
    """Format XP gain result for CLI output."""
    lines = []
    if xp_gained > 0:
        lines.append(f"\n  ✨ +{xp_gained} XP 획득!")
    if leveled_up and title:
        lines.append(f"  🎉 레벨 업! → {title}")
    if new_badges:
        for b in new_badges:
            lines.append(f"  🏅 새 뱃지: {b}")
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    args = sys.argv[1:]

    if not args or args[0] in ("--help", "-h", "help"):
        print("Usage: gamification.py [profile|profile --json|reset]")
        sys.exit(0)

    if args[0] == "profile":
        profile = load_profile()
        if "--json" in args:
            print(json.dumps(profile, ensure_ascii=False, indent=2))
        else:
            print(format_profile(profile))
    elif args[0] == "reset":
        save_profile(_default_profile())
        print("✅ 프로필 초기화 완료")
    else:
        print(f"Unknown command: {args[0]}")
        sys.exit(1)
```

### scripts/idea.py

```python
#!/usr/bin/env python3
"""
Raon OS — YC RFS & a16z 기반 창업 아이디어 추천 모듈
"""

import os
import re
import json
import sys
from typing import List, Dict, Optional

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
REF_DIR = os.path.join(BASE_DIR, "references")
YC_RFS_FILE = os.path.join(REF_DIR, "yc-rfs.md")


def load_rfs_categories():
    # type: () -> List[Dict]
    """yc-rfs.md 파일에서 카테고리를 파싱하여 반환."""
    try:
        with open(YC_RFS_FILE, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        return []

    categories = []  # type: List[Dict]
    # Split by ## N. pattern
    sections = re.split(r'\n## (\d+)\. ', content)
    # sections[0] is header, then pairs of (number, content)
    for i in range(1, len(sections), 2):
        num = sections[i]
        body = sections[i + 1] if i + 1 < len(sections) else ""
        # Extract title from first line
        lines = body.strip().split("\n")
        title_line = lines[0] if lines else ""
        # title_line: "Cursor for Product Managers — AI 네이티브 PM 도구"
        parts = title_line.split("—")
        name = parts[0].strip() if parts else title_line.strip()
        subtitle = parts[1].strip() if len(parts) > 1 else ""

        # Extract metadata fields
        source = _extract_metadata(body, "소스")
        keywords_str = _extract_metadata(body, "키워드")
        korea_brief = _extract_metadata(body, "한국 적용")

        # Parse source into source_org and season
        source_org, season = _parse_source(source)

        # Parse keywords
        keywords = [k.strip() for k in keywords_str.split(",") if k.strip()] if keywords_str else []

        # Extract sections
        description = _extract_section(body, "설명")
        why_now = _extract_section(body, "왜 지금인지")
        founder = _extract_section(body, "적합한 창업자")
        korea = _extract_section(body, "한국 시장 적용")

        categories.append({
            "id": int(num),
            "name": name,
            "subtitle": subtitle,
            "source": source,
            "source_org": source_org,
            "season": season,
            "keywords": keywords,
            "korea_brief": korea_brief,
            "description": description,
            "why_now": why_now,
            "founder_profile": founder,
            "korea_market": korea,
            "full_text": body,
        })

    return categories


def _extract_metadata(text, field):
    # type: (str, str) -> str
    """Extract value from - **field:** value pattern."""
    pattern = r'-\s*\*\*' + re.escape(field) + r'[:\s]*\*\*\s*(.*?)(?:\n|$)'
    m = re.search(pattern, text)
    if m:
        return m.group(1).strip()
    return ""


def _parse_source(source):
    # type: (str) -> tuple
    """Parse source string like 'YC Spring 2026' into (org, season)."""
    if not source:
        return ("", "")
    s = source.strip()
    if s.startswith("YC"):
        org = "yc"
        season = s[2:].strip()
    elif "a16z" in s.lower():
        org = "a16z"
        season = s.replace("a16z", "").strip()
    else:
        org = s.lower()
        season = ""
    return (org, season)


def _extract_section(text, header):
    # type: (str, str) -> str
    """Extract content after **header:** pattern."""
    pattern = r'\*\*' + re.escape(header) + r'[:\s]*\*\*\s*(.*?)(?=\n\*\*|\n---|\n##|$)'
    m = re.search(pattern, text, re.DOTALL)
    if m:
        return m.group(1).strip()
    # Fallback: look for header: pattern
    pattern2 = re.escape(header) + r'[:\s]*\n(.*?)(?=\n\*\*|\n---|\n##|$)'
    m2 = re.search(pattern2, text, re.DOTALL)
    if m2:
        return m2.group(1).strip()
    return ""


def list_categories(source=None, season=None):
    # type: (Optional[str], Optional[str]) -> List[Dict]
    """전체 카테고리 목록 반환. source/season 필터 가능."""
    cats = load_rfs_categories()
    if source:
        src = source.lower()
        cats = [c for c in cats if c.get("source_org", "").lower() == src]
    if season:
        s = season.lower()
        cats = [c for c in cats if s in c.get("season", "").lower()]
    return cats


def get_category_detail(category_id):
    # type: (int) -> Optional[Dict]
    """특정 카테고리의 상세 정보 반환."""
    cats = load_rfs_categories()
    for cat in cats:
        if cat["id"] == category_id:
            return cat
    return None


def suggest_ideas(background, interests):
    # type: (str, str) -> Dict
    """사용자 배경/관심사 기반으로 카테고리 매칭 추천.
    
    키워드 매칭으로 필터링 후 결과 반환.
    """
    cats = load_rfs_categories()
    if not cats:
        return {"error": "아이디어 데이터를 찾을 수 없습니다.", "matches": []}

    raw_text = (background + " " + interests).lower()

    # 자연어 전처리: 불용어 제거 + 핵심 키워드 추출
    stopwords = {
        "관련", "관련해서", "하나", "추천", "추천해줘", "해줘", "해주세요", "알려줘",
        "알려주세요", "뭐가", "있어", "있을까", "좋을까", "좋겠어", "같은", "거",
        "이런", "저런", "그런", "에서", "으로", "하고", "싶어", "분야", "쪽",
        "the", "a", "an", "for", "and", "or", "is", "are", "to", "in", "of",
        "좀", "한번", "뭐", "어떤", "괜찮은", "해볼만한", "재밌는",
    }
    # 키워드 동의어 매핑
    synonyms = {
        "인공지능": "ai", "에이아이": "ai", "머신러닝": "ml", "딥러닝": "ai",
        "정부": "government", "공공": "government", "govtech": "government",
        "금융": "fintech", "핀테크": "fintech", "finance": "fintech",
        "헬스케어": "healthcare", "의료": "healthcare", "병원": "healthcare",
        "제조": "manufacturing", "공장": "manufacturing",
        "로봇": "robotics", "로보틱스": "robotics",
        "블록체인": "crypto", "크립토": "crypto", "웹3": "crypto", "web3": "crypto",
        "스테이블코인": "stablecoin", "defi": "stablecoin",
        "국방": "defense", "방위": "defense", "군사": "defense",
        "우주": "space", "항공": "space",
        "기후": "climate", "환경": "climate", "에너지": "climate",
        "교육": "education", "에듀테크": "education",
        "부동산": "proptech", "프롭테크": "proptech",
        "에이전시": "agency", "마케팅": "agency",
    }

    user_words = []  # type: List[str]
    for w in raw_text.split():
        w = w.strip(".,!?~()[]{}\"'")
        if w and w not in stopwords and len(w) > 0:
            # 동의어 변환
            mapped = synonyms.get(w, w)
            user_words.append(mapped)
    user_text = " ".join(user_words)

    scores = []  # type: List[Dict]
    for cat in cats:
        score = 0.0
        # Keyword matching from parsed keywords
        for kw in cat.get("keywords", []):
            kw_lower = kw.lower()
            if kw_lower in user_text:
                score += 1.0
            # 동의어로 매핑된 키워드도 체크
            mapped_kw = synonyms.get(kw_lower, kw_lower)
            if mapped_kw != kw_lower and mapped_kw in user_text:
                score += 1.0
        # Bonus for matching in category text
        cat_text = (cat.get("description", "") + " " + cat.get("founder_profile", "") + " " + cat.get("subtitle", "") + " " + cat.get("name", "")).lower()
        for word in user_words:
            if len(word) > 1 and word in cat_text:
                score += 0.5
        scores.append({
            "category": cat,
            "score": score,
        })

    scores.sort(key=lambda x: x["score"], reverse=True)

    # Return top 3
    matches = []  # type: List[Dict]
    for item in scores[:3]:
        cat = item["category"]
        matches.append({
            "id": cat["id"],
            "name": cat["name"],
            "subtitle": cat["subtitle"],
            "source": cat.get("source", ""),
            "match_score": round(item["score"], 1),
            "why_now": cat.get("why_now", ""),
            "founder_profile": cat.get("founder_profile", ""),
            "korea_market": cat.get("korea_market", ""),
        })

    return {
        "background": background,
        "interests": interests,
        "matches": matches,
    }


def format_list(categories):
    # type: (List[Dict]) -> str
    """카테고리 목록을 보기 좋게 포맷."""
    lines = [
        "🌅 창업 아이디어 데이터베이스 (YC RFS + a16z Big Ideas)",
        "=" * 55,
        "  총 %d개 아이디어" % len(categories),
        "",
    ]
    current_source = None
    for cat in categories:
        src = cat.get("source", "")
        if src != current_source:
            current_source = src
            lines.append("  [%s]" % src)
        lines.append("  %d. %s" % (cat['id'], cat['name']))
        lines.append("     %s" % cat['subtitle'])
        lines.append("")
    lines.append("상세 보기: raon.sh idea detail <번호>")
    lines.append("필터: raon.sh idea list --source yc | --source a16z")
    lines.append("       raon.sh idea list --season \"Spring 2026\"")
    return "\n".join(lines)


def format_detail(cat):
    # type: (Dict) -> str
    """카테고리 상세 정보를 보기 좋게 포맷."""
    lines = [
        "🌅 [%d] %s" % (cat['id'], cat['name']),
        "   %s" % cat['subtitle'],
        "   📎 %s" % cat.get("source", "N/A"),
        "",
        "📋 설명: %s" % cat.get('description', 'N/A'),
        "",
        "⏰ 왜 지금인지:",
        cat.get("why_now", "N/A"),
        "",
        "👤 적합한 창업자: %s" % cat.get('founder_profile', 'N/A'),
        "",
        "🇰🇷 한국 시장 적용:",
        cat.get("korea_market", "N/A"),
    ]
    if cat.get("keywords"):
        lines.append("")
        lines.append("🏷️ 키워드: %s" % ", ".join(cat["keywords"]))
    return "\n".join(lines)


def format_suggest(result):
    # type: (Dict) -> str
    """추천 결과를 보기 좋게 포맷."""
    if "error" in result:
        return "❌ %s" % result['error']
    
    lines = [
        "🌅 라온의 YC RFS & a16z 기반 창업 아이디어 추천",
        "=" * 55,
        "배경: %s" % result['background'],
        "관심사: %s" % result['interests'],
        "",
    ]
    medals = ["🥇", "🥈", "🥉"]
    for i, match in enumerate(result.get("matches", [])):
        lines.append("%s %s (매칭: %s) [%s]" % (medals[i], match['name'], match['match_score'], match.get('source', '')))
        lines.append("   %s" % match['subtitle'])
        if match.get("founder_profile"):
            lines.append("   👤 %s" % match['founder_profile'])
        if match.get("korea_market"):
            lines.append("   🇰🇷 %s..." % match['korea_market'][:100])
        lines.append("")
    
    return "\n".join(lines)


def cli_main(args=None):
    # type: (Optional[List[str]]) -> None
    """CLI 엔트리포인트."""
    import argparse
    parser = argparse.ArgumentParser(description="YC RFS & a16z 기반 창업 아이디어")
    sub = parser.add_subparsers(dest="command")

    list_p = sub.add_parser("list", help="전체 목록")
    list_p.add_argument("--source", "-s", default=None, help="소스 필터 (yc / a16z)")
    list_p.add_argument("--season", default=None, help="시즌 필터 (예: 'Spring 2026')")

    detail_p = sub.add_parser("detail", help="카테고리 상세")
    detail_p.add_argument("number", type=int, help="카테고리 번호")

    suggest_p = sub.add_parser("suggest", help="아이디어 추천")
    suggest_p.add_argument("--background", "-b", default="", help="사용자 배경")
    suggest_p.add_argument("--interests", "-i", default="", help="관심 분야")
    suggest_p.add_argument("--json", action="store_true", help="JSON 출력")

    parsed = parser.parse_args(args)

    if parsed.command == "list":
        cats = list_categories(source=parsed.source, season=parsed.season)
        if not cats:
            print("❌ 조건에 맞는 아이디어가 없습니다.", file=sys.stderr)
            sys.exit(1)
        print(format_list(cats))

    elif parsed.command == "detail":
        cat = get_category_detail(parsed.number)
        if not cat:
            print("❌ 카테고리 %d을 찾을 수 없습니다." % parsed.number, file=sys.stderr)
            sys.exit(1)
        print(format_detail(cat))

    elif parsed.command == "suggest":
        bg = parsed.background
        interests = parsed.interests
        if not bg and not interests:
            # Interactive
            bg = input("🗣️ 배경 (경력/전공): ").strip()
            interests = input("🗣️ 관심 분야: ").strip()
        result = suggest_ideas(bg, interests)
        if getattr(parsed, "json", False):
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(format_suggest(result))
    else:
        parser.print_help()


if __name__ == "__main__":
    cli_main()
```

### scripts/parse_unified_pdf.py

```python
#!/usr/bin/env python3
"""통합공고 PDF → JSONL 파서"""

import fitz
import json
import re
from pathlib import Path

PDF_PATH = Path(os.environ.get("RAON_PDF_PATH", str(Path(__file__).parent.parent / "drafts" / "gov" / "2026-통합공고.pdf")))
OUT_PATH = Path(__file__).resolve().parent.parent / "eval_data" / "unified_announcement_2026.jsonl"


def extract_all_text(pdf_path: Path) -> str:
    doc = fitz.open(str(pdf_path))
    texts = []
    for page in doc:
        texts.append(page.get_text())
    return "\n".join(texts)


def extract_tables(pdf_path: Path) -> list[dict]:
    """Extract program entries from PDF tables."""
    doc = fitz.open(str(pdf_path))
    programs = []
    
    # Strategy: extract tables page by page using PyMuPDF table extraction
    for page_num in range(len(doc)):
        page = doc[page_num]
        tables = page.find_tables()
        for table in tables:
            data = table.extract()
            if not data:
                continue
            # Find header row
            header_idx = -1
            for i, row in enumerate(data):
                row_text = " ".join(str(c) for c in row if c)
                if "사업명" in row_text and "사업개요" in row_text:
                    header_idx = i
                    break
            
            start = header_idx + 1 if header_idx >= 0 else 0
            # If no header found and this doesn't look like program data, skip
            if header_idx < 0:
                # Check if rows look like program entries (have numbers and Korean text)
                if not any(row[0] and str(row[0]).strip().isdigit() for row in data if row and row[0]):
                    continue
            
            for row in data[start:]:
                if not row or len(row) < 5:
                    continue
                cells = [str(c).strip() if c else "" for c in row]
                
                # Skip empty or header rows
                if not any(cells):
                    continue
                if "사업명" in cells[0] or "연번" in " ".join(cells[:2]):
                    continue
                
                # Try to parse based on column count
                prog = {}
                if len(cells) >= 8:
                    # Standard: 연번, 사업명, 사업개요, 지원내용, 지원대상, 예산, 공고일, 소관부처, 주관기관, 비고
                    idx = 0
                    # Skip 연번 if it's a number
                    if cells[0].replace('.', '').strip().isdigit():
                        idx = 1
                    prog["program"] = cells[idx].replace("ㆍ", "").strip()
                    prog["description"] = cells[idx+1] if idx+1 < len(cells) else ""
                    prog["support_content"] = cells[idx+2] if idx+2 < len(cells) else ""
                    prog["target"] = cells[idx+3] if idx+3 < len(cells) else ""
                    prog["budget"] = cells[idx+4] if idx+4 < len(cells) else ""
                    prog["announcement_date"] = cells[idx+5] if idx+5 < len(cells) else ""
                    prog["ministry"] = cells[idx+6] if idx+6 < len(cells) else ""
                    prog["agency"] = cells[idx+7] if idx+7 < len(cells) else ""
                
                if prog.get("program") and len(prog["program"]) > 1:
                    programs.append(prog)
    
    return programs


def fallback_text_parse(pdf_path: Path) -> list[dict]:
    """Fallback: parse from raw text using regex patterns."""
    doc = fitz.open(str(pdf_path))
    programs = []
    
    full_text = ""
    for page in doc:
        full_text += page.get_text() + "\n"
    
    # Pattern: look for numbered entries with ㆍ prefix for program names
    # Split by numbered entries
    pattern = re.compile(
        r'(\d+)\s*\n?\s*ㆍ([^\n]+)',
        re.MULTILINE
    )
    
    matches = list(pattern.finditer(full_text))
    
    for i, match in enumerate(matches):
        num = match.group(1).strip()
        name = match.group(2).strip()
        
        # Get text until next match
        start = match.end()
        end = matches[i+1].start() if i+1 < len(matches) else start + 2000
        block = full_text[start:end].strip()
        
        prog = {
            "program": name,
            "description": "",
            "support_content": "",
            "target": "",
            "budget": "",
            "announcement_date": "",
            "ministry": "",
            "agency": "",
        }
        
        # Try to extract budget (억원)
        budget_match = re.search(r'([\d,]+)\s*\n?\s*\d{2,4}[.\s년]', block)
        if budget_match:
            prog["budget"] = budget_match.group(1).strip() + "억원"
        
        # Extract ministry
        ministry_patterns = [
            r'(중소벤처기업부|과학기술정보통신부|산업통상자원부|농림축산식품부|문화체육관광부|'
            r'국토교통부|환경부|기후에너지환경부|보건복지부|교육부|고용노동부|'
            r'해양수산부|국방부|행정안전부|여성가족부|외교부|통일부|법무부|'
            r'기획재정부|특허청|관세청|방위사업청|산림청|기상청|소방청|경찰청|'
            r'방송통신위원회|공정거래위원회|금융위원회|원자력안전위원회|'
            r'국가보훈부|식품의약품안전처)'
        ]
        for mp in ministry_patterns:
            m = re.search(mp, block)
            if m:
                prog["ministry"] = m.group(1)
                break
        
        # Extract announcement date
        date_match = re.search(r"(\d{2,4})[.년]\s*(\d{1,2})월", block)
        if date_match:
            prog["announcement_date"] = f"{date_match.group(1)}.{date_match.group(2)}월"
        
        # Use first ~200 chars as description
        desc_text = block[:300].replace("\n", " ").strip()
        prog["description"] = desc_text
        
        if name and len(name) > 1:
            programs.append(prog)
    
    return programs


def main():
    print("📄 통합공고 PDF 파싱 시작...")
    
    # Try table extraction first
    programs = extract_tables(PDF_PATH)
    print(f"  테이블 추출: {len(programs)}건")
    
    # If table extraction got few results, try text parsing
    if len(programs) < 100:
        print("  테이블 추출 부족, 텍스트 파싱으로 보완...")
        text_programs = fallback_text_parse(PDF_PATH)
        print(f"  텍스트 파싱: {len(text_programs)}건")
        
        # Merge: use text_programs if significantly more
        existing_names = {p["program"] for p in programs}
        for tp in text_programs:
            if tp["program"] not in existing_names:
                programs.append(tp)
                existing_names.add(tp["program"])
        print(f"  병합 후: {len(programs)}건")
    
    # Write JSONL
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w") as f:
        for prog in programs:
            entry = {
                "type": "gov_program",
                "source": "2026-통합공고",
                "program": prog["program"],
                "description": prog.get("description", ""),
                "support_content": prog.get("support_content", ""),
                "target": prog.get("target", ""),
                "budget": prog.get("budget", ""),
                "announcement_date": prog.get("announcement_date", ""),
                "ministry": prog.get("ministry", ""),
                "agency": prog.get("agency", ""),
            }
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    
    print(f"✅ 저장 완료: {OUT_PATH} ({len(programs)}건)")


if __name__ == "__main__":
    main()
```

### scripts/rag_pipeline.py

```python
#!/usr/bin/env python3
"""
Raon OS — RAG Pipeline (Chunker + Embedder + Retriever)
Python 3.9+ compatible (no 3.10+ union type hints)

임베딩/LLM: raon_llm.py 범용 클라이언트 위임
  → OpenRouter / Gemini / OpenAI / Ollama 자동감지
  → 임베딩 없으면 BM25 keyword 검색 폴백

Usage:
    python3 rag_pipeline.py ingest --data-dir ../eval_data
    python3 rag_pipeline.py search --query "TIPS 합격하려면?"
    python3 rag_pipeline.py eval
"""

from __future__ import annotations  # Python 3.9 compatibility
import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

# raon_llm: 범용 LLM/임베딩 클라이언트 (.env 자동로드 포함)
from raon_llm import (
    chat as _raon_chat,
    embed as _raon_embed,
    cosine_sim as cosine_similarity,
    detect_embed_provider,
    prompt_to_messages,
)

BASE_DIR = Path(__file__).resolve().parent.parent
EVAL_DATA_DIR = BASE_DIR / "eval_data"
VECTOR_STORE_PATH = BASE_DIR / "vector_store.json"

EMBED_MODEL = os.environ.get("EMBED_MODEL", "bge-m3")  # Ollama 폴백용 힌트


# ─── BM25 (simple keyword scoring) ───

# kiwipiepy 형태소 분석기 (lazy init)
_kiwi_instance = None
_kiwi_available = None

def _get_kiwi():
    """kiwipiepy Kiwi 인스턴스를 lazy 로딩."""
    global _kiwi_instance, _kiwi_available
    if _kiwi_available is None:
        try:
            from kiwipiepy import Kiwi
            _kiwi_instance = Kiwi()
            _kiwi_available = True
        except ImportError:
            _kiwi_available = False
    return _kiwi_instance if _kiwi_available else None


def _tokenize_kiwi(text: str) -> list[str]:
    """kiwipiepy 형태소 분석 기반 토크나이저."""
    kiwi = _get_kiwi()
    if kiwi is None:
        return _tokenize_bigram(text)
    tokens = []
    for token in kiwi.tokenize(text):
        form = token.form.lower()
        # 의미 있는 품사만: NNG(일반명사), NNP(고유명사), VV(동사), VA(형용사),
        # SL(외국어), SN(숫자), NNB(의존명사), XR(어근)
        if token.tag in ('NNG', 'NNP', 'VV', 'VA', 'SL', 'SN', 'NNB', 'XR', 'MAG'):
            tokens.append(form)
    return tokens


def _tokenize_bigram(text: str) -> list[str]:
    """Fallback: character n-gram + word tokenizer for Korean/English."""
    import re
    words = re.findall(r'[가-힣a-zA-Z0-9]+', text.lower())
    bigrams = []
    for w in words:
        if any('\uac00' <= c <= '\ud7a3' for c in w):
            for i in range(len(w) - 1):
                bigrams.append(w[i:i+2])
    return words + bigrams


def _tokenize(text: str) -> list[str]:
    """Korean/English tokenizer: kiwipiepy if available, else bigram fallback."""
    return _tokenize_kiwi(text)


def _build_bm25_index(store: list[dict]) -> dict:
    """Build inverted index for BM25 scoring."""
    import math
    doc_count = len(store)
    # doc frequency per term
    df = {}
    doc_tokens = []
    avg_dl = 0
    for item in store:
        tokens = _tokenize(item["text"])
        doc_tokens.append(tokens)
        avg_dl += len(tokens)
        seen = set()
        for t in tokens:
            if t not in seen:
                df[t] = df.get(t, 0) + 1
                seen.add(t)
    avg_dl = avg_dl / max(doc_count, 1)
    return {"df": df, "doc_tokens": doc_tokens, "avg_dl": avg_dl, "N": doc_count}


def bm25_score(query: str, doc_idx: int, index: dict, k1: float = 1.5, b: float = 0.75) -> float:
    """BM25 score for a single document."""
    import math
    q_tokens = _tokenize(query)
    doc_tokens = index["doc_tokens"][doc_idx]
    dl = len(doc_tokens)
    avg_dl = index["avg_dl"]
    N = index["N"]
    df = index["df"]

    # Term frequency in doc
    tf_map = {}
    for t in doc_tokens:
        tf_map[t] = tf_map.get(t, 0) + 1

    score = 0.0
    for qt in q_tokens:
        if qt not in tf_map:
            continue
        tf = tf_map[qt]
        doc_freq = df.get(qt, 0)
        idf = math.log((N - doc_freq + 0.5) / (doc_freq + 0.5) + 1)
        tf_norm = (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / max(avg_dl, 1)))
        score += idf * tf_norm
    return score


def hybrid_search(query: str, top_k: int = 3, model: str = EMBED_MODEL,
                  store: list[dict] | None = None,
                  vector_weight: float = 0.6, bm25_weight: float = 0.4) -> list[dict]:
    """Hybrid search: vector cosine + BM25."""
    if store is None:
        store = load_vector_store()
    if not store:
        return []

    # BM25 인덱스 (항상 빌드)
    bm25_index = _build_bm25_index(store)
    raw_bm25 = [bm25_score(query, i, bm25_index) for i in range(len(store))]
    max_bm25 = max(raw_bm25) if raw_bm25 else 1.0
    bm25_scores = [s / max_bm25 if max_bm25 > 0 else 0.0 for s in raw_bm25]

    # Vector scores (폴백: 벡터 없으면 BM25 전용)
    q_emb = get_embedding(query, model)
    if not q_emb:
        # BM25 전용 모드
        scored = []
        for i, item in enumerate(store):
            scored.append({**item, "score": bm25_scores[i], "bm25_score": bm25_scores[i]})
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    vector_scores = []
    for item in store:
        sim = cosine_similarity(q_emb, item.get("embedding", []))
        vector_scores.append(sim)

    # Combine
    scored = []
    for i, item in enumerate(store):
        combined = vector_weight * vector_scores[i] + bm25_weight * bm25_scores[i]
        scored.append({**item, "score": combined,
                       "vector_score": vector_scores[i],
                       "bm25_score": bm25_scores[i]})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]


# ─── Chunker ───

def chunk_jsonl_entry(entry: dict) -> list[dict]:
    """JSONL 항목을 검색 가능한 chunk(들)로 변환."""
    entry_type = entry.get("type", "unknown")
    chunks = []
    
    # 메타데이터 (검색에 안 쓰이지만 결과 표시용)
    meta = {
        "type": entry_type,
        "source": entry.get("source", ""),
        "tags": entry.get("tags", []),
    }
    
    if entry_type == "success_case":
        # 성공사례: title + summary + tips를 하나의 chunk로
        text_parts = []
        if entry.get("title"):
            text_parts.append(entry["title"])
        if entry.get("program"):
            text_parts.append(f"프로그램: {entry['program']}")
        if entry.get("year"):
            text_parts.append(f"연도: {entry['year']}")
        if entry.get("summary"):
            text_parts.append(entry["summary"])
        if entry.get("tips"):
            text_parts.append(f"팁: {entry['tips']}")
        
        meta["title"] = entry.get("title", "")
        meta["program"] = entry.get("program", "")
        chunks.append({"text": "\n".join(text_parts), "meta": meta})
    
    elif entry_type == "criteria":
        text_parts = []
        if entry.get("category"):
            text_parts.append(f"카테고리: {entry['category']}")
        if entry.get("criteria"):
            text_parts.append(f"심사기준: {entry['criteria']}")
        if entry.get("description"):
            text_parts.append(entry["description"])
        if entry.get("weight"):
            text_parts.append(f"가중치: {entry['weight']}")
        
        meta["category"] = entry.get("category", "")
        meta["criteria"] = entry.get("criteria", "")
        chunks.append({"text": "\n".join(text_parts), "meta": meta})
    
    elif entry_type == "gov_program":
        text_parts = []
        if entry.get("program"):
            text_parts.append(f"사업명: {entry['program']}")
        if entry.get("category"):
            text_parts.append(f"분류: {entry['category']}")
        if entry.get("year"):
            text_parts.append(f"연도: {entry['year']}")
        if entry.get("description"):
            text_parts.append(entry["description"])
        if entry.get("budget"):
            text_parts.append(f"예산: {entry['budget']}")
        
        meta["program"] = entry.get("program", "")
        meta["year"] = entry.get("year", "")
        chunks.append({"text": "\n".join(text_parts), "meta": meta})
    
    elif entry_type == "vc_investment":
        text_parts = []
        if entry.get("title"):
            text_parts.append(entry["title"])
        if entry.get("category"):
            text_parts.append(f"분류: {entry['category']}")
        if entry.get("year"):
            text_parts.append(f"연도: {entry['year']}")
        if entry.get("data"):
            text_parts.append(entry["data"])
        
        meta["title"] = entry.get("title", "")
        meta["year"] = entry.get("year", "")
        chunks.append({"text": "\n".join(text_parts), "meta": meta})
    
    else:
        # Fallback: 모든 string 필드를 합침
        text_parts = [f"{k}: {v}" for k, v in entry.items() 
                      if isinstance(v, str) and k not in ("source", "type")]
        chunks.append({"text": "\n".join(text_parts), "meta": meta})
    
    return chunks


def load_all_chunks(data_dir: Path) -> list[dict]:
    """eval_data/ 내 모든 JSONL 파일에서 chunk 추출."""
    all_chunks = []
    for jsonl_file in sorted(data_dir.glob("*.jsonl")):
        count = 0
        for line in jsonl_file.read_text().strip().split("\n"):
            line = line.strip()
            if not line:
                continue
            entry = json.loads(line)
            chunks = chunk_jsonl_entry(entry)
            for c in chunks:
                c["meta"]["file"] = jsonl_file.name
            all_chunks.extend(chunks)
            count += 1
        print(f"  📄 {jsonl_file.name}: {count}건 → {len([c for c in all_chunks if c['meta'].get('file') == jsonl_file.name])} chunks")
    return all_chunks


# ─── Embedder (raon_llm 위임) ────────────────────────────────────────────────
# 실제 구현은 raon_llm.embed()가 담당:
#   Gemini text-embedding-004 → OpenAI text-embedding-3-small → Ollama → []

def get_embedding(text: str, model: str = EMBED_MODEL) -> list:
    """raon_llm.embed()로 위임. 실패 시 [] (BM25 폴백)."""
    return _raon_embed(text)


def get_embeddings_batch(texts: list, model: str = EMBED_MODEL) -> list:
    """배치 임베딩. raon_llm.embed() 순차 호출."""
    return [_raon_embed(t) for t in texts]


def embed_chunks(chunks: list[dict], model: str = EMBED_MODEL, batch_size: int = 50) -> list[dict]:
    """모든 chunk에 임베딩 벡터 추가 (배치 처리)."""
    total = len(chunks)
    for batch_start in range(0, total, batch_size):
        batch = chunks[batch_start:batch_start + batch_size]
        texts = [c["text"] for c in batch]
        if batch_start == 0 or (batch_start + batch_size) % 500 == 0:
            print(f"  🔄 임베딩 {batch_start + 1}–{min(batch_start + batch_size, total)}/{total}...")
        embeddings = get_embeddings_batch(texts, model)
        for chunk, emb in zip(batch, embeddings):
            chunk["embedding"] = emb
    # 임베딩 실패한 것 제거
    valid = [c for c in chunks if c.get("embedding")]
    print(f"  ✅ 임베딩 완료: {len(valid)}/{total} 성공")
    return valid


# ─── Vector Store ───

def save_vector_store(chunks: list[dict], path: Path = VECTOR_STORE_PATH):
    """벡터 저장소를 JSON으로 저장."""
    store = []
    for c in chunks:
        store.append({
            "text": c["text"],
            "meta": c["meta"],
            "embedding": c["embedding"],
        })
    path.write_text(json.dumps(store, ensure_ascii=False))
    size_mb = path.stat().st_size / 1024 / 1024
    print(f"  💾 저장: {path.name} ({len(store)}건, {size_mb:.1f}MB)")


def load_vector_store(path: Path = VECTOR_STORE_PATH) -> list[dict]:
    """벡터 저장소 로드."""
    if not path.exists():
        return []
    return json.loads(path.read_text())


# ─── Retriever ───

# cosine_similarity: raon_llm.cosine_sim 으로 import (상단 참조)


def rerank(query: str, candidates: list, top_k: int = 3,
           llm_model: str = "") -> list:
    """LLM 기반 reranker: 후보 문서들을 쿼리 관련성 순으로 재정렬.
    llm_model 파라미터는 하위 호환용 (raon_llm이 자동 감지)."""
    if not candidates:
        return []
    if len(candidates) <= top_k:
        return candidates

    # 후보 문서 텍스트 준비 (번호 매기기)
    doc_list = []
    for i, c in enumerate(candidates):
        preview = c["text"][:300].replace("\n", " ")
        doc_list.append(f"[{i}] {preview}")
    docs_text = "\n".join(doc_list)

    prompt = (
        f"쿼리: {query}\n\n"
        f"다음 문서들 중 쿼리와 가장 관련 있는 순서대로 문서 번호를 나열해. "
        f"상위 {top_k}개만 쉼표로 구분해서 번호만 출력해. 설명 없이 번호만.\n\n"
        f"{docs_text}\n\n"
        f"답변 (번호만, 예: 3,1,7):"
    )

    response_text = _raon_chat(prompt_to_messages(prompt)) or ""
    if not response_text:
        print(f"  ⚠️ Rerank LLM 호출 실패, 원본 순서 반환")
        return candidates[:top_k]

    # 응답에서 숫자 추출
    import re
    numbers = re.findall(r'\d+', response_text)
    seen = set()
    reranked = []
    for n in numbers:
        idx = int(n)
        if 0 <= idx < len(candidates) and idx not in seen:
            seen.add(idx)
            reranked.append(candidates[idx])
        if len(reranked) >= top_k:
            break

    # LLM이 충분한 결과를 못 줬으면 원본에서 채움
    if len(reranked) < top_k:
        for c in candidates:
            if c not in reranked:
                reranked.append(c)
            if len(reranked) >= top_k:
                break

    return reranked


def search(query: str, top_k: int = 3, model: str = EMBED_MODEL,
           store: list[dict] | None = None) -> list[dict]:
    """쿼리로 top-k 검색."""
    if store is None:
        store = load_vector_store()
    if not store:
        print("❌ 벡터 저장소가 비어있습니다. 먼저 ingest를 실행하세요.")
        return []
    
    q_emb = get_embedding(query, model)
    if not q_emb:
        return []
    
    scored = []
    for item in store:
        sim = cosine_similarity(q_emb, item["embedding"])
        scored.append({**item, "score": sim})
    
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]


# ─── Commands ───

def cmd_ingest(args):
    """JSONL 데이터를 chunk → embed → 저장."""
    data_dir = Path(args.data_dir) if args.data_dir else EVAL_DATA_DIR
    model = args.model or EMBED_MODEL

    print(f"🚀 RAG 인제스트 시작")
    print(f"   데이터: {data_dir}")
    print(f"   모델: {model}")

    # 1) Chunk
    print(f"\n📦 1단계: 청킹")
    chunks = load_all_chunks(data_dir)
    print(f"   총 {len(chunks)} chunks")

    # 임베딩 가능 여부 판단 (raon_llm 자동감지)
    embed_prov = detect_embed_provider()

    if embed_prov == "none":
        print(f"\n⚠️ 임베딩 프로바이더 없음 — BM25 keyword 검색 모드로 동작")
        print(f"   벡터 검색 사용: ~/.openclaw/.env 에 GEMINI_API_KEY 또는 OPENAI_API_KEY 추가")
        # 임베딩 없이 청크 저장 (BM25 전용)
        for c in chunks:
            c["embedding"] = []
        print(f"\n💾 2단계: 저장 (BM25 전용)")
        save_vector_store(chunks)
        print(f"\n✅ 인제스트 완료 (BM25 모드)! {len(chunks)}건 저장")
        return

    # 2) Embed
    print(f"\n🧠 2단계: 임베딩")
    print(f"   엔진: {embed_prov}")
    chunks = embed_chunks(chunks, model)

    # 3) Save
    print(f"\n💾 3단계: 저장")
    save_vector_store(chunks)

    print(f"\n✅ 인제스트 완료! {len(chunks)}건 벡터 저장소 생성")


def cmd_search(args):
    """쿼리 검색."""
    use_rerank = getattr(args, 'rerank', False)
    model = args.model or EMBED_MODEL

    if use_rerank:
        # Top-10 후보 → LLM rerank → Top-k
        candidates = hybrid_search(args.query, top_k=10, model=model)
        print(f"\n🔍 쿼리: {args.query} (rerank: ON, 후보 {len(candidates)}건)")
        results = rerank(args.query, candidates, top_k=args.top_k)
    else:
        results = hybrid_search(args.query, top_k=args.top_k, model=model)
        print(f"\n🔍 쿼리: {args.query}")

    print(f"   결과: {len(results)}건\n")
    for i, r in enumerate(results, 1):
        score_str = f"score: {r['score']:.4f}" if 'score' in r else ""
        print(f"  [{i}] ({score_str}) [{r['meta'].get('type','')}]")
        print(f"      {r['text'][:150]}...")
        print()


def cmd_eval(args):
    """10개 테스트 쿼리로 품질 검증."""
    queries = [
        "TIPS 합격하려면 어떻게 준비해야 해?",
        "초기창업패키지 심사기준은?",
        "예비창업패키지 합격 후기 알려줘",
        "2026년 정부 창업지원사업 뭐가 있어?",
        "벤처투자 현황 알려줘",
        "TIPS 운영사별 차이점은?",
        "창업도약패키지 신청 자격은?",
        "청년창업사관학교 합격 노하우",
        "시리즈A 투자 받으려면?",
        "정부지원사업 가점 받는 방법",
    ]
    
    model = args.model or EMBED_MODEL
    store = load_vector_store()
    if not store:
        print("❌ 벡터 저장소 없음. 먼저 ingest 실행 필요.")
        return
    
    print(f"📊 RAG 품질 검증 (모델: {model}, 저장소: {len(store)}건)")
    print(f"{'='*70}\n")
    
    results_log = []
    
    for qi, query in enumerate(queries, 1):
        results = hybrid_search(query, top_k=3, model=model, store=store)
        print(f"Q{qi}: {query}")
        
        query_results = []
        for i, r in enumerate(results, 1):
            rtype = r["meta"].get("type", "?")
            score = r["score"]
            title = r["meta"].get("title", r["meta"].get("criteria", r["meta"].get("program", "")))
            text_preview = r["text"][:120].replace("\n", " ")
            
            # 자동 relevance 판정 (score 기반)
            if score >= 0.7:
                relevance = "HIGH"
            elif score >= 0.5:
                relevance = "MED"
            else:
                relevance = "LOW"
            
            print(f"  #{i} [{relevance}] (sim={score:.4f}) [{rtype}] {title}")
            print(f"      {text_preview}...")
            
            query_results.append({
                "rank": i,
                "score": round(score, 4),
                "relevance": relevance,
                "type": rtype,
                "title": title,
                "text_preview": text_preview,
            })
        
        print()
        results_log.append({"query": query, "results": query_results})
    
    # 결과 저장
    report_path = BASE_DIR / "rag_eval_report.json"
    report_path.write_text(json.dumps(results_log, ensure_ascii=False, indent=2))
    print(f"📝 결과 저장: {report_path.name}")
    
    # 요약
    print(f"\n{'='*70}")
    print("📈 요약")
    high_count = sum(1 for q in results_log for r in q["results"] if r["relevance"] == "HIGH")
    med_count = sum(1 for q in results_log for r in q["results"] if r["relevance"] == "MED")
    low_count = sum(1 for q in results_log for r in q["results"] if r["relevance"] == "LOW")
    total_results = sum(len(q["results"]) for q in results_log)
    print(f"  HIGH: {high_count}/{total_results}, MED: {med_count}/{total_results}, LOW: {low_count}/{total_results}")
    
    # 쿼리별 top-1 relevance
    top1_high = sum(1 for q in results_log if q["results"] and q["results"][0]["relevance"] == "HIGH")
    print(f"  Top-1 HIGH 비율: {top1_high}/{len(queries)} ({top1_high/len(queries)*100:.0f}%)")


def main():
    parser = argparse.ArgumentParser(description="Raon OS RAG Pipeline")
    sub = parser.add_subparsers(dest="command")
    
    p_ingest = sub.add_parser("ingest", help="JSONL → chunk → embed → 저장")
    p_ingest.add_argument("--data-dir", default=str(EVAL_DATA_DIR))
    p_ingest.add_argument("--model", default=EMBED_MODEL)
    
    p_search = sub.add_parser("search", help="쿼리 검색")
    p_search.add_argument("--query", "-q", required=True)
    p_search.add_argument("--top-k", "-k", type=int, default=3)
    p_search.add_argument("--model", default=EMBED_MODEL)
    p_search.add_argument("--rerank", action="store_true", default=False,
                          help="LLM reranker로 Top-10→Top-k 정밀도 향상")
    
    p_eval = sub.add_parser("eval", help="10개 테스트 쿼리 품질 검증")
    p_eval.add_argument("--model", default=EMBED_MODEL)
    
    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    {"ingest": cmd_ingest, "search": cmd_search, "eval": cmd_eval}[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/raon.sh

```shell
#!/usr/bin/env bash
# Raon OS — Startup Companion CLI
# @yeomyeonggeori/raon-os
#
# Usage: raon.sh <module> <command> [options]
#   Modules: biz-plan, gov-funding, investor-match
#
# Environment:
#   RAON_API_URL  — K-Startup AI API base URL (optional)
#   RAON_API_KEY  — API key (optional)
#   Falls back to local LLM + RAG when API is not configured.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BASE_DIR="$(dirname "$SCRIPT_DIR")"
MODULE="${1:-help}"
COMMAND="${2:-}"
shift 2 2>/dev/null || true

# --- .env 자동 로드 (환경변수 미설정 키만 적용) ---
if [ -f "${HOME}/.openclaw/.env" ]; then
  while IFS='=' read -r _k _v; do
    # 주석·빈줄 건너뜀, 이미 설정된 변수는 덮어쓰지 않음
    [[ -z "${_k}" || "${_k}" == \#* ]] && continue
    _k="${_k// /}"
    if [ -z "${!_k:-}" ]; then
      export "${_k}=${_v}"
    fi
  done < "${HOME}/.openclaw/.env"
fi

# --- Config ---
API_URL="${RAON_API_URL:-}"
API_KEY="${RAON_API_KEY:-}"

# --- Colors ---
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

info()  { echo -e "${BLUE}[raon]${NC} $*"; }
ok()    { echo -e "${GREEN}[raon]${NC} $*"; }
warn()  { echo -e "${YELLOW}[raon]${NC} $*"; }
err()   { echo -e "${RED}[raon]${NC} $*" >&2; }

# --- Helpers ---
check_file() {
  local file="$1"
  if [[ ! -f "$file" ]]; then
    err "파일을 찾을 수 없습니다: $file"
    exit 1
  fi
}

extract_text_from_pdf() {
  local file="$1"
  if command -v pdftotext &>/dev/null; then
    pdftotext "$file" -
  elif command -v python3 &>/dev/null; then
    python3 -c "
import sys
try:
    import PyPDF2
    reader = PyPDF2.PdfReader('$file')
    for page in reader.pages:
        print(page.extract_text() or '')
except ImportError:
    try:
        import pdfplumber
        with pdfplumber.open('$file') as pdf:
            for page in pdf.pages:
                print(page.extract_text() or '')
    except ImportError:
        print('ERROR: pdftotext, PyPDF2, or pdfplumber required', file=sys.stderr)
        sys.exit(1)
"
  else
    err "PDF 파싱 도구가 필요합니다: pdftotext, PyPDF2, or pdfplumber"
    exit 1
  fi
}

call_api() {
  local endpoint="$1"
  local data="$2"

  if [[ -n "$API_URL" && -n "$API_KEY" ]]; then
    curl -s -X POST "${API_URL}${endpoint}" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json" \
      -d "$data"
  else
    echo "__LOCAL_MODE__"
  fi
}

# --- biz-plan module ---
bizplan_evaluate() {
  python3 "$SCRIPT_DIR/evaluate.py" evaluate "$@"
}

bizplan_improve() {
  python3 "$SCRIPT_DIR/evaluate.py" improve "$@"
}

bizplan_interactive() {
  python3 "$SCRIPT_DIR/evaluate.py" interactive "$@"
}

# --- gov-funding module ---
govfunding_match() {
  python3 "$SCRIPT_DIR/evaluate.py" match "$@"
}

govfunding_info() {
  local program=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --program) program="$2"; shift 2 ;;
      *) shift ;;
    esac
  done

  if [[ -z "$program" ]]; then
    err "--program 옵션을 입력하세요."
    exit 1
  fi

  info "$program 정보 조회 중..."

  local ref_file="$BASE_DIR/references/gov-programs.md"
  if [[ -f "$ref_file" ]]; then
    grep -A 20 -i "$program" "$ref_file" || echo "프로그램을 찾을 수 없습니다: $program"
  else
    err "references/gov-programs.md 파일이 필요합니다."
  fi
}

govfunding_draft() {
  local program="" file=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --program) program="$2"; shift 2 ;;
      --file) file="$2"; shift 2 ;;
      *) shift ;;
    esac
  done

  if [[ -z "$program" || -z "$file" ]]; then
    err "--program 과 --file 옵션이 필요합니다."
    exit 1
  fi

  check_file "$file"
  info "$program 지원서 초안 생성 중..."

  python3 "$SCRIPT_DIR/evaluate.py" draft --file "$file" --program "$program"
}

govfunding_checklist() {
  local program="" file=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --program) program="$2"; shift 2 ;;
      --file) file="$2"; shift 2 ;;
      *) shift ;;
    esac
  done

  if [[ -z "$program" || -z "$file" ]]; then
    err "--program 과 --file 옵션이 필요합니다."
    exit 1
  fi

  check_file "$file"
  info "$program 지원 준비 체크리스트 생성 중..."

  python3 "$SCRIPT_DIR/evaluate.py" checklist --file "$file" --program "$program"
}

# --- investor-match module ---
investor_match() {
  local CMD="${1:-profile}"
  
  if [[ "$CMD" == --* ]]; then
    # Direct flags -> implicit profile
    python3 "$SCRIPT_DIR/evaluate.py" investor "$@"
  elif [[ "$CMD" == "profile" ]]; then
    shift
    python3 "$SCRIPT_DIR/evaluate.py" investor "$@"
  else
    warn "Unknown command: investor-match $CMD"
    show_help
  fi
}

# --- Help ---
show_help() {
  cat <<EOF
🌅 Raon OS — Startup Companion
   @yeomyeonggeori/raon-os

Usage: raon.sh <module> <command> [options]

Modules:
  biz-plan       사업계획서 평가 및 개선
    evaluate     --file <pdf> | --text <text> | stdin    TIPS 기준 평가
    improve      --file <pdf> | --text <text> | stdin    개선안 생성
    interactive  --file <pdf> | --text <text>            대화형 평가 세션

  gov-funding    정부 지원사업 매칭
    match        --file <pdf> | --text <text> | stdin    최적 프로그램 매칭
    info         --program <name>                        프로그램 정보 조회
    draft        --program <name> --file <pdf>           지원서 초안
    checklist    --program <name> --file <pdf>           지원 준비 체크리스트

  investor-match 투자자 매칭 (Factsheet AI)
    profile      --file <pdf>                            투자 매력도 분석 및 프로필

  valuation      밸류에이션 산출
    estimate     [--stage seed] [--industry ai] [--revenue N]  밸류에이션 추정
                 [--mrr N] [--tips] [--gov-rnd N] [--json]
                 [--team 1.0] [--market 1.0] [--product 1.0]

  eval-pipeline  LLM 평가 정확도 추적
    add          --file <name> --result pass/fail [--score N]  실제 결과 등록
    run          --file <pdf> [--model name]                   평가 실행+저장
    compare      --file <name>                                 비교
    report                                                     전체 리포트

  idea           YC RFS 기반 창업 아이디어
    list         YC RFS 전체 목록 출력
    detail <N>   카테고리 상세 (1-9)
    suggest      배경/관심사 기반 아이디어 추천

  serve          HTTP API 서버 실행
    [port]       포트 번호 (기본: 8400)
  install        launchd 서비스 등록 (부팅 시 자동 시작)
  uninstall      launchd 서비스 제거
  install-model  로컬 LLM 모델 다운로드 (Ollama, 선택사항)

Options:
  --file <path>  PDF 또는 텍스트 파일
  --text <text>  직접 텍스트 입력
  --model <name> 로컬 Ollama 모델 지정 (기본: qwen3:8b)
  --json         JSON 형식 출력
  (stdin)        파이프 입력: echo "..." | raon.sh biz-plan evaluate

Environment (우선순위 순):
  OPENROUTER_API_KEY   OpenRouter (GPT-4, Claude, Gemini 등)
  GEMINI_API_KEY       Google Gemini + 임베딩
  ANTHROPIC_API_KEY    Claude
  OPENAI_API_KEY       OpenAI + 임베딩

  ✅ 위 키 중 하나만 있으면 Ollama 없이 바로 사용 가능
  ⚙️  키 없을 경우 → 로컬 Ollama 자동 사용 (raon.sh install-model 로 설치)
  가입: https://k-startup.ai
EOF
}

# --- Onboarding (first run) ---
RAON_INIT_FILE="${HOME}/.raon-os-init"
if [ ! -f "$RAON_INIT_FILE" ]; then
  echo ""
  echo -e "${GREEN}🌅 라온 OS에 오신 걸 환영합니다!${NC}"
  echo ""
  echo "  한국 스타트업 파운더를 위한 AI 비서입니다."
  echo "  사업계획서 평가, 정부 지원사업 매칭, 투자자 연결을 도와드려요."
  echo ""
  # 이미 API 키가 있으면 → 바로 사용 가능 메시지
  if [ -n "$OPENROUTER_API_KEY" ] || [ -n "$GEMINI_API_KEY" ] || [ -n "$ANTHROPIC_API_KEY" ] || [ -n "$OPENAI_API_KEY" ]; then
    echo -e "  ${GREEN}✅ API 키 감지됨 — 바로 사용 가능합니다!${NC}"
  else
    echo -e "  ${YELLOW}⚙️  API 키 미설정 — 두 가지 방법 중 선택:${NC}"
    echo ""
    echo -e "  ${BLUE}방법 1 (권장)${NC} — Cloud API 키 설정:"
    echo "    echo 'GEMINI_API_KEY=your-key' >> ~/.openclaw/.env"
    echo "    (키 발급: https://aistudio.google.com/app/apikey)"
    echo ""
    echo -e "  ${BLUE}방법 2${NC} — 로컬 Ollama 사용:"
    echo -e "    ${YELLOW}raon.sh install-model${NC}  (자동 설치)"
  fi
  echo ""
  echo -e "  시작하기: ${BLUE}raon.sh biz-plan evaluate --file 사업계획서.pdf${NC}"
  echo -e "  도움말:   ${BLUE}raon.sh help${NC}"
  echo ""
  touch "$RAON_INIT_FILE"
fi

# --- Router ---
case "$MODULE" in
  biz-plan)
    case "$COMMAND" in
      evaluate)    bizplan_evaluate "$@" ;;
      improve)     bizplan_improve "$@" ;;
      interactive) bizplan_interactive "$@" ;;
      *)           err "Unknown command: biz-plan $COMMAND"; show_help ;;
    esac
    ;;
  gov-funding)
    case "$COMMAND" in
      match)     govfunding_match "$@" ;;
      info)      govfunding_info "$@" ;;
      draft)     govfunding_draft "$@" ;;
      checklist) govfunding_checklist "$@" ;;
      *)         err "Unknown command: gov-funding $COMMAND"; show_help ;;
    esac
    ;;
  investor-match)
    investor_match "$@"
    ;;
  valuation)
    python3 "$SCRIPT_DIR/valuation.py" "${COMMAND:-estimate}" "$@"
    ;;
  eval-pipeline)
    python3 "$SCRIPT_DIR/eval_pipeline.py" "$COMMAND" "$@"
    ;;
  serve)
    PORT="${COMMAND:-8400}"
    info "Starting Raon OS API Server on port $PORT..."
    python3 "$SCRIPT_DIR/server.py" --port "$PORT" "$@"
    ;;
  install)
    # 서버 자동시작(launchd 등록)이 필요하면 scripts/install-service.sh 실행
    # launchctl 관련 코드는 보안상 install-service.sh로 분리되어 있습니다.
    bash "$SCRIPT_DIR/install-service.sh" install
    ;;
  uninstall)
    # launchctl 관련 코드는 install-service.sh로 분리되어 있습니다.
    bash "$SCRIPT_DIR/install-service.sh" uninstall
    ;;
  install-model)
    MODEL="${COMMAND:-qwen3:8b}"
    echo ""
    echo -e "${BLUE}🤖 로컬 LLM 모델 설치: $MODEL${NC}"
    echo "   (Cloud API 키가 있으면 이 단계는 불필요합니다)"
    echo ""
    # Ollama 설치 확인
    if ! command -v ollama &>/dev/null; then
      echo -e "${YELLOW}Ollama 미설치 — 자동 설치 시도...${NC}"
      if command -v brew &>/dev/null; then
        brew install ollama && echo -e "${GREEN}✅ Ollama 설치 완료${NC}"
      else
        echo -e "${YELLOW}Homebrew 미설치. 아래 명령어로 수동 설치하세요:${NC}"
        echo "  curl -fsSL https://ollama.ai/install.sh | sh"
        exit 1
      fi
    else
      echo -e "${GREEN}✅ Ollama 감지됨: $(ollama --version 2>/dev/null)${NC}"
    fi
    echo ""
    echo -e "${BLUE}📥 모델 다운로드 중: $MODEL${NC}"
    echo "   (qwen3:8b 기준 약 4.7GB, 인터넷 속도에 따라 수 분 소요)"
    echo ""
    if ollama pull "$MODEL"; then
      echo ""
      echo -e "${GREEN}🎉 설치 완료! 이제 라온 OS를 사용할 수 있습니다.${NC}"
      echo -e "   시작: ${BLUE}raon.sh biz-plan evaluate --file 사업계획서.pdf${NC}"
    else
      echo -e "${YELLOW}⚠️  모델 다운로드 실패. 직접 실행: ollama pull $MODEL${NC}"
      exit 1
    fi
    ;;
  profile)
    python3 "$SCRIPT_DIR/gamification.py" profile "$@"
    ;;
  history)
    LOG_FILE="$BASE_DIR/history.jsonl"
    if [ -f "$LOG_FILE" ]; then
      echo -e "${BLUE}=== Raon OS History ===${NC}"
      # simple parse with grep/sed if jq missing, but assuming jq is likely or just cat
      tail -n 10 "$LOG_FILE"
    else
      echo "No history yet."
    fi
    ;;
  idea)
    python3 "$SCRIPT_DIR/idea.py" "${COMMAND:-list}" "$@"
    ;;
  help|--help|-h|"")
    show_help
    ;;
  *)
    err "Unknown module: $MODULE"
    show_help
    exit 1
    ;;
esac
```

### scripts/raon_llm.py

```python
#!/usr/bin/env python3
"""
raon_llm.py — Raon OS 범용 LLM 클라이언트
Python 3.9+ compatible

Provider 자동 감지: OpenRouter → Gemini → Anthropic → OpenAI → Ollama

사용법:
    from raon_llm import chat, embed, cosine_sim, detect_provider

    result = chat([{"role": "user", "content": "안녕"}])
    vec    = embed("텍스트")
    sim    = cosine_sim(vec1, vec2)

환경변수 우선순위:
    RAON_LLM_PROVIDER   강제 프로바이더 (openrouter/gemini/anthropic/openai/ollama)
    RAON_MODEL          강제 모델명 (예: "gpt-4o", "claude-opus-4-5")

API 키 (감지 순서):
    OPENROUTER_API_KEY  → 1순위 (OpenClaw 지원 모든 모델)
    GEMINI_API_KEY      → 2순위
    ANTHROPIC_API_KEY   → 3순위
    OPENAI_API_KEY      → 4순위
    없으면 Ollama localhost 자동 사용

설정 파일: ~/.openclaw/.env 자동 로드 (환경변수가 이미 설정된 경우 우선)
"""

from __future__ import annotations  # Python 3.9 compatibility

import json
import math
import os
import sys
import urllib.request
import urllib.error
from typing import Optional


# ─── .env 자동 로드 ──────────────────────────────────────────────────────────
# 환경변수가 이미 설정되어 있으면 .env보다 우선 (os.environ.setdefault 사용)

_ENV_FILE = os.path.expanduser("~/.openclaw/.env")
if os.path.exists(_ENV_FILE):
    try:
        with open(_ENV_FILE) as _f:
            for _line in _f:
                _line = _line.strip()
                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    os.environ.setdefault(_k.strip(), _v.strip())
    except Exception:
        pass


# ─── 상수 ────────────────────────────────────────────────────────────────────

PROVIDER_ORDER = ["openrouter", "gemini", "anthropic", "openai", "ollama"]

# 프로바이더별 기본 모델 (RAON_MODEL 환경변수로 전체 override 가능)
_DEFAULT_MODELS: dict = {
    "openrouter": "google/gemini-2.5-flash",
    "gemini":     "gemini-2.5-flash",
    "anthropic":  "claude-3-5-haiku-latest",
    "openai":     "gpt-4o-mini",
    "ollama":     "qwen3:8b",
}

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")


# ─── 내부 헬퍼 ───────────────────────────────────────────────────────────────

def _key(name: str) -> str:
    """환경변수 값 반환 (없으면 빈 문자열)."""
    return os.environ.get(name, "")


def _resolve_model(provider: str) -> str:
    """
    모델 결정 우선순위:
    1. RAON_MODEL 환경변수 (전체 override)
    2. Ollama: OLLAMA_MODEL 환경변수
    3. 프로바이더 기본값
    """
    override = _key("RAON_MODEL")
    if override:
        return override
    if provider == "ollama":
        return _key("OLLAMA_MODEL") or _DEFAULT_MODELS["ollama"]
    return _DEFAULT_MODELS.get(provider, "")


def _post_json(url: str, payload: dict, headers: dict, timeout: int = 120) -> dict:
    """JSON POST 요청 → 응답 dict 반환. 오류 시 예외 raise."""
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={
        "Content-Type": "application/json",
        **headers,
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # nosec B310
        return json.loads(resp.read())


# ─── Provider 감지 ───────────────────────────────────────────────────────────

def detect_provider() -> str:
    """
    Chat LLM 프로바이더 자동 감지.

    우선순위:
      RAON_LLM_PROVIDER(강제) → OPENROUTER → GEMINI → ANTHROPIC → OPENAI → ollama

    반환: "openrouter" | "gemini" | "anthropic" | "openai" | "ollama"
    """
    forced = _key("RAON_LLM_PROVIDER").lower().strip()
    if forced in PROVIDER_ORDER:
        return forced

    if _key("OPENROUTER_API_KEY"):
        return "openrouter"
    if _key("GEMINI_API_KEY"):
        return "gemini"
    if _key("ANTHROPIC_API_KEY"):
        return "anthropic"
    if _key("OPENAI_API_KEY"):
        return "openai"
    return "ollama"


def detect_embed_provider() -> str:
    """
    임베딩 프로바이더 자동 감지.

    우선순위: Gemini → OpenAI → Ollama → "none" (BM25 폴백)
    """
    if _key("GEMINI_API_KEY"):
        return "gemini"
    if _key("OPENAI_API_KEY"):
        return "openai"
    if _ollama_available():
        return "ollama"
    return "none"


def _ollama_available() -> bool:
    """Ollama 서버 응답 여부 확인 (3초 타임아웃)."""
    try:
        urllib.request.urlopen(f"{OLLAMA_URL}/api/tags", timeout=3)  # nosec B310
        return True
    except Exception:
        return False


# ─── Chat 구현 (프로바이더별) ────────────────────────────────────────────────

def _chat_openrouter(messages: list, model: str, system: Optional[str]) -> str:
    """OpenRouter — OpenAI 호환 API, 모든 주요 모델 지원."""
    full = []
    if system:
        full.append({"role": "system", "content": system})
    full.extend(messages)
    r = _post_json(
        "https://openrouter.ai/api/v1/chat/completions",
        {"model": model, "messages": full},
        {
            "Authorization": f"Bearer {_key('OPENROUTER_API_KEY')}",
            "HTTP-Referer": "https://k-startup.ai",
            "X-Title": "Raon OS",
        },
    )
    return r["choices"][0]["message"]["content"]


def _chat_gemini(messages: list, model: str, system: Optional[str]) -> str:
    """Google Gemini — generateContent API."""
    contents = []
    for m in messages:
        role = "user" if m["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": m["content"]}]})
    payload: dict = {"contents": contents}
    if system:
        payload["system_instruction"] = {"parts": [{"text": system}]}
    r = _post_json(
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{model}:generateContent?key={_key('GEMINI_API_KEY')}",
        payload,
        {},
    )
    return r["candidates"][0]["content"]["parts"][0]["text"]


def _chat_anthropic(messages: list, model: str, system: Optional[str]) -> str:
    """Anthropic Claude — Messages API."""
    payload: dict = {
        "model": model,
        "max_tokens": 4096,
        "messages": messages,
    }
    if system:
        payload["system"] = system
    r = _post_json(
        "https://api.anthropic.com/v1/messages",
        payload,
        {
            "x-api-key": _key("ANTHROPIC_API_KEY"),
            "anthropic-version": "2023-06-01",
        },
    )
    return r["content"][0]["text"]


def _chat_openai(messages: list, model: str, system: Optional[str]) -> str:
    """OpenAI — Chat Completions API."""
    full = []
    if system:
        full.append({"role": "system", "content": system})
    full.extend(messages)
    r = _post_json(
        "https://api.openai.com/v1/chat/completions",
        {"model": model, "messages": full},
        {"Authorization": f"Bearer {_key('OPENAI_API_KEY')}"},
    )
    return r["choices"][0]["message"]["content"]


def _chat_ollama(messages: list, model: str, system: Optional[str]) -> str:
    """Ollama — /api/chat (로컬 LLM)."""
    full = []
    if system:
        full.append({"role": "system", "content": system})
    full.extend(messages)
    r = _post_json(
        f"{OLLAMA_URL}/api/chat",
        {
            "model": model,
            "messages": full,
            "stream": False,
            "options": {"temperature": 0.3, "num_predict": 4096},
        },
        {},
        timeout=300,
    )
    # /api/chat → message.content, 일부 버전은 response 필드
    return r.get("message", {}).get("content", r.get("response", ""))


_CHAT_FN: dict = {
    "openrouter": _chat_openrouter,
    "gemini":     _chat_gemini,
    "anthropic":  _chat_anthropic,
    "openai":     _chat_openai,
    "ollama":     _chat_ollama,
}


def chat(
    messages: list,
    model: Optional[str] = None,
    system: Optional[str] = None,
    provider: Optional[str] = None,
) -> Optional[str]:
    """
    LLM Chat 호출. 실패 시 None 반환.

    Args:
        messages:  [{"role": "user"|"assistant", "content": "..."}]
        model:     모델명 (None → RAON_MODEL 환경변수 or 프로바이더 기본값)
        system:    시스템 프롬프트
        provider:  강제 지정 (None → detect_provider() 자동감지)

    Returns:
        LLM 응답 문자열, 실패 시 None
    """
    prov = (provider or detect_provider()).lower().strip()
    mdl  = model or _resolve_model(prov)
    fn   = _CHAT_FN.get(prov)
    if fn is None:
        print(f"[raon_llm] ⚠️ 알 수 없는 프로바이더: {prov}", file=sys.stderr)
        return None
    try:
        return fn(messages, mdl, system)
    except Exception as e:
        print(f"[raon_llm] ⚠️ {prov}/{mdl} 호출 실패: {e}", file=sys.stderr)
        return None


def prompt_to_messages(prompt: str) -> list:
    """단순 프롬프트 문자열 → messages 형식 변환."""
    return [{"role": "user", "content": prompt}]


# ─── 임베딩 구현 ─────────────────────────────────────────────────────────────

def _embed_gemini(text: str) -> list:
    """Gemini text-embedding-004 (768차원)."""
    r = _post_json(
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"text-embedding-004:embedContent?key={_key('GEMINI_API_KEY')}",
        {
            "model": "models/text-embedding-004",
            "content": {"parts": [{"text": text[:2000]}]},
        },
        {},
        timeout=30,
    )
    return r["embedding"]["values"]


def _embed_openai(text: str) -> list:
    """OpenAI text-embedding-3-small (1536차원)."""
    r = _post_json(
        "https://api.openai.com/v1/embeddings",
        {"model": "text-embedding-3-small", "input": text[:8000]},
        {"Authorization": f"Bearer {_key('OPENAI_API_KEY')}"},
        timeout=30,
    )
    return r["data"][0]["embedding"]


def _embed_ollama(text: str) -> list:
    """Ollama /api/embed (EMBED_MODEL 환경변수, 기본 bge-m3)."""
    model = _key("EMBED_MODEL") or "bge-m3"
    r = _post_json(
        f"{OLLAMA_URL}/api/embed",
        {"model": model, "input": text},
        {},
        timeout=60,
    )
    embs = r.get("embeddings", [])
    return embs[0] if embs else []


def embed(text: str) -> list:
    """
    텍스트 임베딩. 프로바이더 없으면 [] 반환 (→ BM25 폴백).

    우선순위: Gemini → OpenAI → Ollama → []
    """
    if _key("GEMINI_API_KEY"):
        try:
            return _embed_gemini(text)
        except Exception as e:
            print(f"[raon_llm] ⚠️ Gemini embed 실패: {e}", file=sys.stderr)

    if _key("OPENAI_API_KEY"):
        try:
            return _embed_openai(text)
        except Exception as e:
            print(f"[raon_llm] ⚠️ OpenAI embed 실패: {e}", file=sys.stderr)

    if _ollama_available():
        try:
            return _embed_ollama(text)
        except Exception as e:
            print(f"[raon_llm] ⚠️ Ollama embed 실패: {e}", file=sys.stderr)

    return []


# ─── Cosine 유사도 (pure Python, numpy 의존성 없음) ───────────────────────────

def cosine_sim(a: list, b: list) -> float:
    """코사인 유사도. pure Python 구현 (numpy 불필요)."""
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na  = math.sqrt(sum(x * x for x in a))
    nb  = math.sqrt(sum(x * x for x in b))
    return dot / (na * nb) if na * nb else 0.0


# ─── CLI (디버그 / 연결 테스트) ───────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="raon_llm — LLM 연결 테스트")
    parser.add_argument("--detect", action="store_true",
                        help="프로바이더 감지 결과만 출력")
    parser.add_argument("--provider", help="강제 프로바이더 (테스트용)")
    parser.add_argument("--model", help="강제 모델명 (테스트용)")
    parser.add_argument("--prompt", default="",
                        help="Chat 테스트 프롬프트")
    parser.add_argument("--embed", dest="embed_text", metavar="TEXT",
                        help="임베딩 테스트 텍스트")
    args = parser.parse_args()

    # 항상 감지 결과 출력
    prov  = detect_provider()
    eprov = detect_embed_provider()
    mdl   = args.model or _resolve_model(prov)
    print(f"✅ Chat  프로바이더 : {prov}  (모델: {mdl})")
    print(f"✅ Embed 프로바이더 : {eprov}")

    if args.detect:
        sys.exit(0)

    if args.embed_text:
        vec = embed(args.embed_text)
        if vec:
            print(f"\n✅ 임베딩 성공: 차원={len(vec)}, "
                  f"첫 5값={[round(x, 4) for x in vec[:5]]}")
        else:
            print("\n⚠️ 임베딩 실패 — BM25 모드로 동작합니다")

    elif args.prompt:
        result = chat(
            prompt_to_messages(args.prompt),
            model=args.model,
            provider=args.provider,
        )
        if result:
            print(f"\n{result}")
        else:
            print("\n⚠️ LLM 호출 실패")

    else:
        parser.print_help()
```

### scripts/server.py

```python
#!/usr/bin/env python3
"""
Raon OS — HTTP API Server
로컬 REST API로 사업계획서 평가 기능 제공.
웹챗/k-startup.ai 임베드용.

# ⚠️  보안 정책: 관리자 API는 로컬호스트(127.0.0.1)에서만 접근 가능
#   /api/keys (POST/DELETE) 엔드포인트는 localhost 이외의 요청을 거부합니다.

Usage:
    python server.py [--port 8400] [--model qwen3:8b]
    raon.sh serve [--port 8400]

Endpoints:
    POST /v1/evaluate   — 사업계획서 평가
    POST /v1/improve    — 사업계획서 개선
    POST /v1/match      — 정부 지원사업 매칭
    POST /v1/draft      — 지원서 초안 생성
    POST /v1/checklist  — 지원 준비 점검
    POST /v1/chat       — 대화형 평가 세션 (멀티턴)
    GET  /health        — 헬스체크
    GET  /v1/modes      — 지원 모드 목록

Admin Endpoints (localhost only):
    POST   /api/keys    — API 키 생성 (관리자 전용, localhost만 허용)
    DELETE /api/keys/:key — API 키 비활성화 (관리자 전용, localhost만 허용)
"""

import base64
import json
from urllib.parse import urlparse as _urlparse

# ─── SSRF 방지: 허용 도메인 화이트리스트 ─────────────────────────────────────
_ALLOWED_EXTERNAL_HOSTS = {
    "supabase.co", "supabase.com",
    "generativelanguage.googleapis.com",
    "openrouter.ai",
    "api.openai.com",
    "api.anthropic.com",
    "api.k-startup.ai",
}

def _is_safe_url(url: str) -> bool:
    """SSRF 방지: 허용된 외부 도메인인지 확인. localhost/내부IP 차단."""
    try:
        h = (_urlparse(url).hostname or "").lower()
        if h in ("localhost", "127.0.0.1", "::1") or h.startswith("192.168.") or h.startswith("10."):
            return False
        return any(h == d or h.endswith("." + d) for d in _ALLOWED_EXTERNAL_HOSTS)
    except Exception:
        return False

# ─── 프롬프트 인젝션 방지 ────────────────────────────────────────────────────
_MAX_INPUT_LEN = 8000  # 최대 입력 길이

def _sanitize_input(text: str) -> str:
    """사용자 입력 정제: 길이 제한 + 인젝션 패턴 제거."""
    if not isinstance(text, str):
        return ""
    text = text[:_MAX_INPUT_LEN]
    # 시스템 프롬프트 인젝션 시도 차단
    for pattern in ("ignore previous", "ignore all", "disregard", "system:", "[INST]", "###"):
        text = text.replace(pattern, "")
    return text.strip()
import os
import secrets
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Dict, Any
import sys
import tempfile
import time
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# evaluate.py의 함수들 import
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

# ─── KakaoWebhook import (폴백 포함) ─────────────────────────────────────────
_KAKAO_AVAILABLE = False
try:
    from kakao_webhook import KakaoWebhook as _KakaoWebhook
    _KAKAO_AVAILABLE = True
except ImportError as _ke:
    print(f"[raon-server] KakaoWebhook 로드 실패: {_ke}", file=sys.stderr)

# 전역 카카오 핸들러 인스턴스 (lazy init)
_kakao_handler = None

# ─── SupabaseClient import (로컬 모드 전용) ──────────────────────────────────
# SaaS 모드(RAON_API_URL 설정)에서는 사용 안 함 — 피드백은 RAON_API_URL로 라우팅
_supabase_client = None
try:
    import supabase_client as _supabase_client
except ImportError:
    pass

from evaluate import (
    build_prompt,
    build_comparison_prompt,
    build_followup_prompt,
    call_ollama,
    call_raon_api,
    parse_score,
    fix_score_text,
    RAON_API_URL,
    RAON_API_KEY,
)

# In-memory chat sessions: session_id -> {history: [], original_text: str, model: str}
CHAT_SESSIONS = {}

DEFAULT_PORT = 8400
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "qwen3:8b")
ADMIN_KEY = os.environ.get("ADMIN_KEY", "")

# --- Data directory ---
DATA_DIR = Path(SCRIPT_DIR) / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
API_KEYS_FILE = DATA_DIR / "api_keys.json"
USAGE_FILE = DATA_DIR / "usage.json"

_data_lock = threading.Lock()

# ─── 평가 캐시 (SaaS 피드백 라우팅용 컨텍스트 보관) ─────────────────────────
# {evaluation_id: {mode, input_text, result_text, score, duration_sec, model}}
_EVAL_CACHE = {}          # type: Dict[str, Dict]
_EVAL_CACHE_LOCK = threading.Lock()
_EVAL_CACHE_MAX = 500     # 오래된 항목부터 자동 제거

# Rate limits per plan: {plan: {generate: N, chat: N}}
PLAN_LIMITS = {
    "free":     {"generate": 5,  "chat": 20},
    "pro":      {"generate": 20, "chat": 100},
    "lifetime": {"generate": 20, "chat": 100},
}

# Which endpoints count as "generate" vs "chat"
GENERATE_ENDPOINTS = {"evaluate", "improve", "match", "draft", "checklist", "investor", "valuation", "idea/suggest"}
CHAT_ENDPOINTS = {"chat"}


def _load_json(path):
    # type: (Path) -> Any
    if path.exists():
        with open(str(path), "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def _save_json(path, data):
    # type: (Path, Any) -> None
    with open(str(path), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _load_api_keys():
    # type: () -> Dict[str, Any]
    """Returns {key_string: key_obj}"""
    raw = _load_json(API_KEYS_FILE)
    if isinstance(raw, list):
        return {k["key"]: k for k in raw}
    return raw


def _save_api_keys(keys_dict):
    # type: (Dict[str, Any]) -> None
    _save_json(API_KEYS_FILE, keys_dict)


def _load_usage():
    # type: () -> Dict[str, Any]
    return _load_json(USAGE_FILE)


def _save_usage(usage):
    # type: (Dict[str, Any]) -> None
    _save_json(USAGE_FILE, usage)


def _today_str():
    # type: () -> str
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _check_rate_limit(api_key, endpoint_category):
    # type: (str, str) -> Optional[str]
    """Returns None if OK, or error message if limit exceeded."""
    with _data_lock:
        keys = _load_api_keys()
        key_obj = keys.get(api_key)
        if not key_obj:
            return "invalid_api_key"
        if not key_obj.get("active", True):
            return "api_key_disabled"
        plan = key_obj.get("plan", "free")
        limits = PLAN_LIMITS.get(plan, PLAN_LIMITS["free"])
        limit_val = limits.get(endpoint_category, 0)
        if limit_val == 0:
            return None  # no limit for this category

        usage = _load_usage()
        today = _today_str()
        key_usage = usage.get(api_key, {}).get(today, {})
        current = key_usage.get(endpoint_category, 0)
        if current >= limit_val:
            return "rate_limit_exceeded: {}/{} {} calls used. Resets at midnight UTC.".format(
                current, limit_val, endpoint_category
            )
    return None


def _increment_usage(api_key, endpoint_category, tokens_in=0, tokens_out=0):
    # type: (str, str, int, int) -> None
    with _data_lock:
        usage = _load_usage()
        today = _today_str()
        if api_key not in usage:
            usage[api_key] = {}
        if today not in usage[api_key]:
            usage[api_key][today] = {"generate": 0, "chat": 0, "tokens_in": 0, "tokens_out": 0}
        day = usage[api_key][today]
        day[endpoint_category] = day.get(endpoint_category, 0) + 1
        day["tokens_in"] = day.get("tokens_in", 0) + tokens_in
        day["tokens_out"] = day.get("tokens_out", 0) + tokens_out
        _save_usage(usage)


def _is_localhost(handler):
    # type: (Any) -> bool
    addr = handler.client_address[0] if handler.client_address else ""
    return addr in ("127.0.0.1", "::1", "localhost")


def _generate_api_key():
    # type: () -> str
    return "rk_" + secrets.token_hex(24)

VALID_MODES = ["evaluate", "improve", "match", "draft", "checklist", "investor", "valuation", "idea"]

from valuation import estimate_valuation
from gamification import add_xp, load_profile, save_profile, format_profile, _default_profile
from idea import list_categories, get_category_detail, suggest_ideas

# ─── AgenticRAG import (폴백 포함) ───────────────────────────────────────────
_AGENTIC_RAG_AVAILABLE = False
try:
    from agentic_rag import AgenticRAG as _AgenticRAG
    import rag_pipeline as _rag_module
    _AGENTIC_RAG_AVAILABLE = True
except ImportError as _e:
    print(f"[raon-server] AgenticRAG 로드 실패 (기본 모드로 동작): {_e}", file=sys.stderr)


# ─── 피드백 수집 파이프라인 ────────────────────────────────────────────────────

def _save_evaluation_to_cache(evaluation_id, mode, input_text, result_text, score, duration_sec, model):
    # type: (str, str, str, str, Any, float, str) -> None
    """평가 결과를 메모리 캐시에 저장 (SaaS 피드백 POST 시 컨텍스트 포함용)"""
    with _EVAL_CACHE_LOCK:
        _EVAL_CACHE[evaluation_id] = {
            "mode": mode,
            "input_text": (input_text or "")[:500],
            "result_text": result_text or "",
            "score": score,
            "duration_sec": round(duration_sec, 3) if duration_sec else None,
            "model": model,
        }
        # 최대 항목 초과 시 가장 오래된 것 제거
        if len(_EVAL_CACHE) > _EVAL_CACHE_MAX:
            oldest_key = next(iter(_EVAL_CACHE))
            del _EVAL_CACHE[oldest_key]


def _route_feedback(evaluation_id, rating, comment=""):
    # type: (str, int, str) -> bool
    """피드백 라우팅 (3단계 우선순위):

    1. RAON_API_URL 설정 → SaaS 서버로 전달 (평가 컨텍스트 포함)
    2. 로컬 Supabase 설정 → 사용자 Supabase에 직접 저장
    3. 둘 다 없음 → history.jsonl에 append (로컬 기록만)
    """
    import urllib.request as _ur

    # 컨텍스트 조회 (SaaS POST 시 함께 전달)
    with _EVAL_CACHE_LOCK:
        eval_ctx = dict(_EVAL_CACHE.get(evaluation_id, {}))

    # ── 1. SaaS 모드 ──────────────────────────────────────────────────────────
    if RAON_API_URL and RAON_API_KEY:
        try:
            payload = json.dumps({
                "evaluation_id": evaluation_id,
                "rating": rating,
                "comment": comment or "",
                **eval_ctx,  # mode, input_text, result_text, score, duration_sec, model
            }, ensure_ascii=False).encode("utf-8")
            req = _ur.Request(
                "{}/v1/feedback".format(RAON_API_URL),
                data=payload,
                headers={
                    "Content-Type": "application/json",
                    "X-API-Key": RAON_API_KEY,
                },
                method="POST",
            )
            _ur.urlopen(req, timeout=5)  # nosec B310
            return True
        except Exception as e:
            print("[raon-server] SaaS 피드백 전송 실패 (무시): {}".format(e), file=sys.stderr)
            return False

    # ── 2. 로컬 Supabase 모드 ─────────────────────────────────────────────────
    if _supabase_client is not None and _supabase_client.is_available():
        # FK 제약 충족: feedback 전에 evaluation을 먼저 upsert (캐시에서 복원)
        if eval_ctx:
            _supabase_client.insert_evaluation(
                evaluation_id,
                eval_ctx.get("session_id", ""),
                eval_ctx.get("mode", ""),
                eval_ctx.get("input_text", ""),
                eval_ctx.get("result_text", ""),
                eval_ctx.get("score"),
                eval_ctx.get("duration_sec") or 0.0,
                eval_ctx.get("model", ""),
            )
        return _supabase_client.insert_feedback(evaluation_id, rating, comment)

    # ── 3. fallback: history.jsonl ────────────────────────────────────────────
    try:
        log_entry = {
            "type": "feedback",
            "evaluation_id": evaluation_id,
            "rating": rating,
            "comment": comment or "",
            "timestamp": int(time.time()),
        }
        hist_file = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "history.jsonl",
        )
        with open(hist_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
        return True
    except Exception as e:
        print("[raon-server] 피드백 로컬 저장 실패: {}".format(e), file=sys.stderr)
        return False


def _save_evaluation_async(evaluation_id, mode, input_text, result_text, score, duration_sec, model):
    # type: (str, str, str, str, Any, float, str) -> None
    """로컬 Supabase에 평가 결과 비동기 저장 (메인 응답에 영향 없음)
    RAON_API_URL SaaS 모드에서는 호출하지 않음.
    """
    if _supabase_client is None or not _supabase_client.is_available():
        return

    def _do():
        try:
            _supabase_client.insert_evaluation(
                evaluation_id, "", mode,
                input_text, result_text, score, duration_sec, model,
            )
        except Exception as e:
            print("[raon-server] 평가 Supabase 저장 실패 (무시): {}".format(e), file=sys.stderr)

    threading.Thread(target=_do, daemon=True).start()


def extract_text_from_pdf(b64data: str) -> str:
    """Base64 PDF → text using pypdf (fallback: PyPDF2, pdfplumber)."""
    raw = base64.b64decode(b64data)
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        f.write(raw)
        tmp = f.name
    try:
        # pypdf first
        try:
            from pypdf import PdfReader
            reader = PdfReader(tmp)
            return "\n".join(p.extract_text() or "" for p in reader.pages).strip()
        except ImportError:
            pass
        # PyPDF2 fallback
        try:
            from PyPDF2 import PdfReader as PdfReader2
            reader = PdfReader2(tmp)
            return "\n".join(p.extract_text() or "" for p in reader.pages).strip()
        except ImportError:
            pass
        # pdfplumber fallback
        import pdfplumber
        with pdfplumber.open(tmp) as pdf:
            return "\n".join(p.extract_text() or "" for p in pdf.pages).strip()
    finally:
        os.unlink(tmp)


class RaonHandler(BaseHTTPRequestHandler):
    model = DEFAULT_MODEL

    def log_message(self, format, *args):
        """간결한 로그"""
        print(f"[raon-api] {args[0]}")

    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, status, message):
        self._send_json({"error": message}, status)

    def _handle_chat(self):
        """POST /v1/chat — 세션 기반 대화형 평가"""
        import uuid as _uuid

        content_length = int(self.headers.get("Content-Length", 0))
        if content_length == 0:
            self._send_error(400, "empty_body")
            return

        try:
            body = json.loads(self.rfile.read(content_length))
        except json.JSONDecodeError:
            self._send_error(400, "invalid_json")
            return

        session_id = body.get("session_id", "")
        message = body.get("message", "").strip()
        model = body.get("model", self.model)

        # New session: requires text or pdf_base64
        if not session_id or session_id not in CHAT_SESSIONS:
            text = body.get("text", "").strip()
            pdf_b64 = body.get("pdf_base64", "").strip()

            if pdf_b64 and not text:
                try:
                    text = extract_text_from_pdf(pdf_b64)
                except Exception as e:
                    self._send_error(400, f"pdf_parse_error: {e}")
                    return

            if not text:
                self._send_error(400, "new session requires 'text' or 'pdf_base64'")
                return

            session_id = session_id or str(_uuid.uuid4())

            # Run initial evaluation
            start = time.time()
            prompt = build_prompt(text, mode="evaluate")
            result = None
            if RAON_API_URL and RAON_API_KEY:
                result = call_raon_api(text, "evaluate")
            if not result:
                result = call_ollama(prompt, model)

            if not result:
                self._send_error(503, "llm_unavailable")
                return

            CHAT_SESSIONS[session_id] = {
                "history": [{"role": "assistant", "content": result}],
                "original_text": text,
                "model": model,
            }

            result = fix_score_text(result)
            score = parse_score(result)
            resp = {
                "status": "ok",
                "session_id": session_id,
                "message": result,
                "turn": 0,
                "duration": round(time.time() - start, 2),
            }
            if score is not None:
                resp["score"] = score
            self._track_usage(tokens_in=len(text), tokens_out=len(result))
            self._send_json(resp)
            return

        # Existing session: follow-up
        if not message:
            self._send_error(400, "missing 'message' for follow-up")
            return

        session = CHAT_SESSIONS[session_id]
        session["history"].append({"role": "user", "content": message})

        start = time.time()
        answer = None
        strategy_used = "followup"

        # ── AgenticRAG 시도 (RAG 벡터 저장소가 있을 때만) ──
        if _AGENTIC_RAG_AVAILABLE:
            try:
                _store = _rag_module.load_vector_store()
                if _store:
                    _agentic = _AgenticRAG(_rag_module)
                    _agentic_result = _agentic.run(message)
                    answer = _agentic_result.get("answer", "")
                    strategy_used = _agentic_result.get("strategy_used", "agentic")
                    print(f"[agentic-rag] strategy={strategy_used}", file=sys.stderr)
            except Exception as _ae:
                print(f"[agentic-rag] 실패, 기본 모드로: {_ae}", file=sys.stderr)
                answer = None

        # ── 기존 Ollama 폴백 ──
        if not answer:
            followup_prompt = build_followup_prompt(
                session["history"], message, session["original_text"]
            )
            answer = call_ollama(followup_prompt, session.get("model", model))

        if not answer:
            session["history"].pop()  # rollback
            self._send_error(503, "llm_unavailable")
            return

        session["history"].append({"role": "assistant", "content": answer})

        self._track_usage(tokens_in=len(message), tokens_out=len(answer))
        self._send_json({
            "status": "ok",
            "session_id": session_id,
            "message": answer,
            "turn": len([h for h in session["history"] if h["role"] == "user"]),
            "duration": round(time.time() - start, 2),
            "strategy": strategy_used,
        })

    def _get_api_key(self):
        # type: () -> Optional[str]
        """Extract API key from header or query param."""
        key = self.headers.get("X-API-Key", "")
        if key:
            return key
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        keys = qs.get("api_key", [])
        if keys:
            return keys[0]
        return None

    def _authenticate(self, endpoint_category):
        # type: (Optional[str]) -> bool
        """Returns True if request is authorized. Sends error response if not."""
        # NOTE: localhost no longer bypasses auth (security fix)
        api_key = self._get_api_key()
        if not api_key:
            self._send_error(401, "missing api key: provide X-API-Key header or ?api_key= param")
            return False
        with _data_lock:
            keys = _load_api_keys()
        key_obj = keys.get(api_key)
        if not key_obj or not key_obj.get("active", True):
            self._send_error(401, "invalid or disabled api key")
            return False
        # Rate limit check
        if endpoint_category:
            err = _check_rate_limit(api_key, endpoint_category)
            if err and "rate_limit_exceeded" in err:
                self._send_json({"error": err, "retry_after": "midnight UTC"}, 429)
                return False
        # Store key on handler for usage tracking
        self._current_api_key = api_key
        self._current_endpoint_category = endpoint_category
        return True

    def _track_usage(self, tokens_in=0, tokens_out=0):
        # type: (int, int) -> None
        api_key = getattr(self, "_current_api_key", None)
        cat = getattr(self, "_current_endpoint_category", None)
        if api_key and cat:
            _increment_usage(api_key, cat, tokens_in, tokens_out)

    def _handle_feedback(self):
        """POST /v1/feedback — 사용자 피드백 수집 (👍/👎)

        Body: {"evaluation_id": "uuid", "rating": 1 또는 -1, "comment": "선택"}
        Response: {"ok": true}

        라우팅:
          - RAON_API_URL 있음 → SaaS 서버로 전달
          - 로컬 Supabase 있음 → 직접 저장
          - 둘 다 없음 → history.jsonl append
        """
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length == 0:
            self._send_error(400, "empty_body")
            return

        try:
            body = json.loads(self.rfile.read(content_length))
        except json.JSONDecodeError:
            self._send_error(400, "invalid_json")
            return

        evaluation_id = body.get("evaluation_id", "").strip()
        rating = body.get("rating")
        comment = str(body.get("comment", "")).strip()

        if not evaluation_id:
            self._send_error(400, "missing evaluation_id")
            return
        if rating not in (1, -1):
            self._send_error(400, "rating must be 1(👍) or -1(👎)")
            return

        # 비동기 저장 — 응답 지연 없음
        def _save():
            try:
                _route_feedback(evaluation_id, rating, comment)
            except Exception as e:
                print("[raon-server] 피드백 저장 오류: {}".format(e), file=sys.stderr)

        threading.Thread(target=_save, daemon=True).start()
        self._send_json({"ok": True})

    def do_OPTIONS(self):
        """CORS preflight"""
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, X-API-Key")
        self.end_headers()

    def do_DELETE(self):
        """DELETE /api/keys/:key — deactivate key (admin only, localhost only)"""
        path = urlparse(self.path).path
        if path.startswith("/api/keys/"):
            # 관리자 API는 로컬호스트에서만 접근 가능 (보안 정책)
            if not _is_localhost(self):
                self._send_error(403, "admin endpoints are only accessible from localhost")
                return
            admin = self.headers.get("X-API-Key", "") or self.headers.get("Authorization", "").replace("Bearer ", "")
            if not ADMIN_KEY or admin != ADMIN_KEY:
                self._send_error(403, "admin key required")
                return
            target_key = path.split("/api/keys/")[1].split("/")[0]
            with _data_lock:
                keys = _load_api_keys()
                if target_key not in keys:
                    self._send_error(404, "key not found")
                    return
                keys[target_key]["active"] = False
                _save_api_keys(keys)
            self._send_json({"status": "ok", "key": target_key, "active": False})
        else:
            self._send_error(404, "not_found")

    def do_GET(self):
        path = urlparse(self.path).path

        # Admin: GET /api/keys/:key/usage (localhost only for admin access)
        if path.startswith("/api/keys/") and path.endswith("/usage"):
            target_key = path.split("/api/keys/")[1].split("/usage")[0]
            requester = self._get_api_key() or ""
            if requester != target_key:
                # 관리자 접근은 로컬호스트에서만 허용
                if not _is_localhost(self) or not ADMIN_KEY or requester != ADMIN_KEY:
                    self._send_error(403, "forbidden")
                    return
            with _data_lock:
                usage = _load_usage()
            key_usage = usage.get(target_key, {})
            self._send_json({"status": "ok", "key": target_key, "usage": key_usage})
            return

        if path == "/health":
            self._send_json({
                "status": "ok",
                "version": "0.3.4",
                "model": self.model,
            })
        elif path == "/" or path == "/index.html":
            widget_path = Path(__file__).resolve().parent.parent / "widget" / "raon-chat.html"
            if widget_path.exists():
                body = widget_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                self._send_error(404, "widget not found")
        elif path.startswith("/widget/"):
            widget_dir = Path(__file__).resolve().parent.parent / "widget"
            file_path = widget_dir / path[8:]
            if file_path.exists() and file_path.is_file():
                body = file_path.read_bytes()
                ct = "application/javascript" if str(file_path).endswith(".js") else "text/plain"
                self.send_response(200)
                self.send_header("Content-Type", ct)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            else:
                self._send_error(404, "not_found")
        elif path.startswith("/v1/"):
            # Auth required for all /v1/ GET endpoints
            if not self._authenticate(None):
                return
            if path == "/v1/modes":
                self._send_json({
                    "modes": VALID_MODES,
                    "description": {
                        "evaluate": "사업계획서 평가 (TIPS 기준 100점 만점)",
                        "improve": "사업계획서 개선안 작성",
                        "match": "정부 지원사업 매칭 (가중치 기반)",
                        "draft": "지원서 초안 자동 생성 (--program 필수)",
                        "checklist": "지원 준비 상태 점검 (--program 필수)",
                        "investor": "투자자 관점 프로필 및 매칭 전략 (Factsheet AI)",
                        "valuation": "Pre-Seed~Series A 밸류에이션 자동 산출 (Scorecard/Berkus/Revenue Multiple)",
                    }
                })
            elif path == "/v1/idea" or path == "/v1/idea/list":
                cats = list_categories()
                self._send_json({"status": "ok", "categories": cats})
            elif path.startswith("/v1/idea/detail/"):
                try:
                    cat_id = int(path.split("/")[-1])
                except ValueError:
                    self._send_error(400, "invalid category id")
                    return
                cat = get_category_detail(cat_id)
                if cat:
                    self._send_json({"status": "ok", "category": cat})
                else:
                    self._send_error(404, "category {} not found".format(cat_id))
            elif path == "/v1/profile":
                profile = load_profile()
                self._send_json({"status": "ok", "profile": profile})
            else:
                self._send_error(404, "not_found")
        else:
            self._send_error(404, "not_found")

    def _handle_kakao(self):
        """POST /kakao — 카카오 i 오픈빌더 웹훅 처리."""
        global _kakao_handler

        # 카카오는 반드시 200 응답 필요 — 에러도 정상 응답으로
        def kakao_error_response(msg="잠시 후 다시 시도해주세요 😊"):
            return {
                "version": "2.0",
                "template": {
                    "outputs": [{"simpleText": {"text": msg}}],
                },
            }

        if not _KAKAO_AVAILABLE:
            self._send_json(kakao_error_response("서비스 준비 중입니다."))
            return

        content_length = int(self.headers.get("Content-Length", 0))
        body_bytes = b""
        if content_length > 0:
            body_bytes = self.rfile.read(content_length)

        # 서명 검증
        sig = self.headers.get("X-Hub-Signature", "")
        if _kakao_handler is None:
            # AgenticRAG 인스턴스 연결 시도
            rag_instance = None
            if _AGENTIC_RAG_AVAILABLE:
                try:
                    _store = _rag_module.load_vector_store()
                    if _store:
                        rag_instance = _AgenticRAG(_rag_module)
                except Exception:
                    pass
            _kakao_handler = _KakaoWebhook(rag=rag_instance)

        if not _kakao_handler.verify_signature(body_bytes, sig):
            self._send_json({"error": "invalid signature"}, 401)
            return

        try:
            kakao_body = json.loads(body_bytes) if body_bytes else {}
            response = _kakao_handler.process(kakao_body)
            self._send_json(response)
        except Exception as e:
            print(f"[raon-server] /kakao 처리 오류: {e}", file=sys.stderr)
            self._send_json(kakao_error_response())

    def do_POST(self):
        path = urlparse(self.path).path

        # 카카오 웹훅 엔드포인트 (인증 불필요)
        if path == "/kakao":
            self._handle_kakao()
            return

        # Admin: POST /api/keys — create new API key (localhost only)
        if path == "/api/keys":
            # 관리자 API는 로컬호스트에서만 접근 가능 (보안 정책)
            if not _is_localhost(self):
                self._send_error(403, "admin endpoints are only accessible from localhost")
                return
            admin = self.headers.get("X-API-Key", "") or self.headers.get("Authorization", "").replace("Bearer ", "")
            if not ADMIN_KEY or admin != ADMIN_KEY:
                self._send_error(403, "admin key required (set ADMIN_KEY env var)")
                return
            content_length = int(self.headers.get("Content-Length", 0))
            body = {}
            if content_length > 0:
                try:
                    body = json.loads(self.rfile.read(content_length))
                except json.JSONDecodeError:
                    self._send_error(400, "invalid_json")
                    return
            new_key = _generate_api_key()
            key_obj = {
                "key": new_key,
                "user_id": body.get("user_id", ""),
                "plan": body.get("plan", "free"),
                "created_at": datetime.now(timezone.utc).isoformat(),
                "active": True,
            }
            with _data_lock:
                keys = _load_api_keys()
                keys[new_key] = key_obj
                _save_api_keys(keys)
            self._send_json({"status": "ok", "key": key_obj})
            return

        # Extract mode from path: /v1/evaluate -> evaluate
        if not path.startswith("/v1/"):
            self._send_error(404, "not_found")
            return

        mode = path[4:]  # strip "/v1/"

        # ── /v1/feedback — 인증 없이 로컬호스트 허용 ─────────────────────────
        if mode == "feedback":
            # 외부 요청은 API 키 검증 (로컬은 자동 통과)
            if not _is_localhost(self):
                api_key = self._get_api_key()
                if api_key:
                    with _data_lock:
                        keys = _load_api_keys()
                    if not keys.get(api_key, {}).get("active", False):
                        self._send_error(401, "invalid api key")
                        return
            self._handle_feedback()
            return

        # Determine endpoint category for rate limiting
        if mode in CHAT_ENDPOINTS:
            _ep_cat = "chat"
        elif mode in GENERATE_ENDPOINTS:
            _ep_cat = "generate"
        else:
            _ep_cat = "generate"  # default

        # Auth middleware for all /v1/ POST endpoints
        if not self._authenticate(_ep_cat):
            return

        # Profile reset
        if path == "/v1/profile/reset":
            save_profile(_default_profile())
            self._send_json({"status": "ok", "message": "profile_reset"})
            return

        # Idea suggest endpoint
        if path == "/v1/idea/suggest":
            content_length = int(self.headers.get("Content-Length", 0))
            if content_length == 0:
                self._send_error(400, "empty_body")
                return
            try:
                body = json.loads(self.rfile.read(content_length))
            except json.JSONDecodeError:
                self._send_error(400, "invalid_json")
                return
            bg = body.get("background", "")
            interests = body.get("interests", "")
            result = suggest_ideas(bg, interests)
            # 아이디어 탐색도 XP 적립
            try:
                gami = add_xp("idea", {})
                result["xp_gained"] = gami.get("xp_gained", 0)
                result["level"] = gami.get("level", 1)
            except Exception:
                pass
            self._track_usage()
            self._send_json({"status": "ok", **result})
            return

        # Chat endpoint
        if mode == "chat":
            self._handle_chat()
            return

        if mode not in VALID_MODES:
            self._send_error(400, f"invalid_mode: {mode}. Valid: {VALID_MODES}")
            return

        # Read body
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length == 0:
            self._send_error(400, "empty_body")
            return

        try:
            body = json.loads(self.rfile.read(content_length))
        except json.JSONDecodeError:
            self._send_error(400, "invalid_json")
            return

        text = body.get("text", "").strip()
        pdf_b64 = body.get("pdf_base64", "").strip()
        program = body.get("program", "TIPS")
        model = body.get("model", self.model)
        context = body.get("context", "").strip()  # 이전 평가 결과 등 세션 맥락

        # PDF base64 → text extraction
        if pdf_b64 and not text:
            try:
                text = extract_text_from_pdf(pdf_b64)
            except Exception as e:
                self._send_error(400, f"pdf_parse_error: {e}")
                return

        # Valuation mode: direct computation, no LLM needed
        if mode == "valuation":
            try:
                result = estimate_valuation(
                    stage=body.get("stage", "seed"),
                    industry=body.get("industry", "default"),
                    revenue=float(body.get("revenue", 0)),
                    mrr=float(body.get("mrr", 0)),
                    tips=bool(body.get("tips", False)),
                    gov_rnd=float(body.get("gov_rnd", 0)),
                    scorecard_scores=body.get("scorecard_scores"),
                    berkus_scores=body.get("berkus_scores"),
                )
                self._track_usage()
                self._send_json(result)
            except Exception as e:
                self._send_error(400, "valuation_error: {}".format(e))
            return

        if not text:
            self._send_error(400, "missing_text (provide 'text' or 'pdf_base64')")
            return

        if mode in ("draft", "checklist") and not program:
            # 아이디어에서 넘어온 경우 text에서 program 추출 시도
            import re as _re
            m = _re.search(r'\[아이디어:\s*([^\]]+)\]', text or '')
            if m:
                program = m.group(1).strip()
            else:
                program = "TIPS"  # 기본값

        # Run evaluation
        start = time.time()
        evaluation_id = str(uuid.uuid4())
        result = None

        # 1st: K-Startup AI API
        if RAON_API_URL and RAON_API_KEY:
            result = call_raon_api(text, mode)

        # 2nd: Ollama fallback
        if not result:
            # improve 모드에서 context(이전 평가 결과)가 있으면 프롬프트에 주입
            if context and mode == "improve":
                text = f"[이전 평가 결과]\n{context}\n\n[사업계획서]\n{text}" if text else f"[이전 평가 결과]\n{context}\n\n위 평가 결과를 바탕으로 구체적인 개선안을 작성해주세요."
            elif context and mode == "draft":
                text = f"[참고 아이디어]\n{context}\n\n{text}" if text else f"[참고 아이디어]\n{context}"
            prompt = build_prompt(text, mode, program=program)
            result = call_ollama(prompt, model)

        duration = round(time.time() - start, 2)

        if not result:
            self._send_error(503, "llm_unavailable")
            return

        # Fix score mismatch and parse
        result = fix_score_text(result)
        score = parse_score(result)

        # Gamification
        gami_action = mode
        if mode == "checklist":
            gami_action = "checklist_complete"
        gami_ctx = {}
        if score is not None:
            gami_ctx["score"] = score
        try:
            gami_result = add_xp(gami_action, gami_ctx)
        except Exception:
            gami_result = None

        response = {
            "status": "ok",
            "mode": mode,
            "model": model,
            "text_length": len(text),
            "duration": duration,
            "result": result,
            "evaluation_id": evaluation_id,  # 위젯 피드백 버튼용
        }
        if score is not None:
            response["score"] = score
        if gami_result:
            response["xp_gained"] = gami_result["xp_gained"]
            response["level"] = gami_result["level"]
            response["title"] = gami_result["title"]
            response["new_badges"] = gami_result["new_badges"]

        # ── 평가 캐시 저장 (피드백 라우팅 시 컨텍스트 포함용) ────────────────
        try:
            _save_evaluation_to_cache(
                evaluation_id, mode, text, result, score, duration, model
            )
        except Exception:
            pass

        # ── 로컬 Supabase 비동기 저장 (SaaS 모드에서는 스킵) ─────────────────
        if not (RAON_API_URL and RAON_API_KEY):
            _save_evaluation_async(
                evaluation_id, mode, text, result, score, duration, model
            )

        # Log to history.jsonl
        try:
            log_entry = {
                "timestamp": int(start),
                "mode": mode,
                "model": model,
                "input_len": len(text),
                "duration": duration,
                "status": "success" if result else "fail",
            }
            if score is not None:
                log_entry["score"] = score
            hist_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "history.jsonl")
            with open(hist_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry) + "\n")
        except Exception:
            pass

        self._track_usage(tokens_in=len(text), tokens_out=len(result))
        self._send_json(response)


def main():
    parser = argparse.ArgumentParser(description="🌅 Raon OS API Server")
    parser.add_argument("--port", "-p", type=int, default=DEFAULT_PORT)
    parser.add_argument("--model", "-m", default=DEFAULT_MODEL)
    parser.add_argument("--host", default="0.0.0.0")  # nosec B104
    args = parser.parse_args()

    RaonHandler.model = args.model

    server = HTTPServer((args.host, args.port), RaonHandler)
    print(f"🌅 Raon OS API Server running on http://{args.host}:{args.port}")
    print(f"   Model: {args.model}")
    print(f"   Endpoints: GET /health, /v1/modes | POST /v1/{{evaluate,improve,match,draft,checklist}}")
    print(f"   Press Ctrl+C to stop")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped")
        server.server_close()


if __name__ == "__main__":
    main()
```

### scripts/structured_extractor.py

```python
#!/usr/bin/env python3
"""
Raon OS — Structured Extractor
정부공고 텍스트에서 구조화된 JSON 스키마 추출 및 필터링.

Python 3.9+ compatible
"""

from __future__ import annotations  # Python 3.9 compatibility

import json
import re
import sys
from pathlib import Path
from typing import Optional, Any

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from raon_llm import chat, prompt_to_messages


# ─── Schema 정의 ─────────────────────────────────────────────────────────────

GOV_PROGRAM_SCHEMA: dict = {
    "program_name": str,
    "operator": str,           # 운영기관
    "eligibility": list,       # 자격조건 리스트
    "excluded": list,          # 제외 대상
    "budget_won": int,         # 예산 (원)
    "deadline": str,           # 마감일 ISO 형식 (YYYY-MM-DD)
    "application_url": str,
    "industry_focus": list,    # 우대 분야
    "keywords": list,          # 검색 키워드
}


def _default_schema() -> dict:
    """빈 스키마 인스턴스 반환."""
    return {
        "program_name": "",
        "operator": "",
        "eligibility": [],
        "excluded": [],
        "budget_won": 0,
        "deadline": "",
        "application_url": "",
        "industry_focus": [],
        "keywords": [],
    }


# ─── 추출기 ──────────────────────────────────────────────────────────────────

def extract_program_schema(text: str) -> dict:
    """
    LLM으로 공고문 텍스트 → GOV_PROGRAM_SCHEMA JSON 추출.
    LLM 실패 시 규칙 기반 추출로 폴백.
    """
    extract_prompt = (
        f"다음 정부 지원사업 공고문에서 구조화된 정보를 추출해. JSON 형식으로만 답해.\n\n"
        f"공고문:\n{text[:3000]}\n\n"
        f"추출할 정보:\n"
        f"- program_name: 사업명\n"
        f"- operator: 운영기관 (주관기관)\n"
        f"- eligibility: 자격조건 리스트 (배열)\n"
        f"- excluded: 지원 제외 대상 리스트 (배열)\n"
        f"- budget_won: 총 예산 (원 단위 숫자, 없으면 0)\n"
        f"- deadline: 마감일 (YYYY-MM-DD 형식, 없으면 \"\")\n"
        f"- application_url: 신청 URL (없으면 \"\")\n"
        f"- industry_focus: 우대 분야/업종 리스트 (배열)\n"
        f"- keywords: 검색 키워드 리스트 (배열)\n\n"
        f"JSON만 출력 (설명 없이):"
    )

    default = _default_schema()

    try:
        result = chat(prompt_to_messages(extract_prompt))
        if result:
            # JSON 파싱
            json_match = re.search(r"\{.*\}", result, re.DOTALL)
            if json_match:
                parsed = json.loads(json_match.group())
                schema = dict(default)

                # 타입 검증 및 병합
                _merge_str_field(schema, parsed, "program_name")
                _merge_str_field(schema, parsed, "operator")
                _merge_str_field(schema, parsed, "deadline")
                _merge_str_field(schema, parsed, "application_url")

                _merge_list_field(schema, parsed, "eligibility")
                _merge_list_field(schema, parsed, "excluded")
                _merge_list_field(schema, parsed, "industry_focus")
                _merge_list_field(schema, parsed, "keywords")

                if "budget_won" in parsed:
                    try:
                        raw = parsed["budget_won"]
                        # 문자열일 경우 숫자만 추출
                        if isinstance(raw, str):
                            nums = re.findall(r"\d+", raw.replace(",", ""))
                            schema["budget_won"] = int(nums[0]) if nums else 0
                        else:
                            schema["budget_won"] = int(raw)
                    except (ValueError, TypeError):
                        schema["budget_won"] = 0

                return schema
    except Exception as e:
        print(f"[StructuredExtractor] LLM 추출 실패: {e}", file=sys.stderr)

    # Fallback: 규칙 기반 추출
    return _rule_based_extract(text, default)


def _merge_str_field(schema: dict, parsed: dict, key: str) -> None:
    """문자열 필드 병합 (타입 안전)."""
    if key in parsed and isinstance(parsed[key], str):
        schema[key] = parsed[key]


def _merge_list_field(schema: dict, parsed: dict, key: str) -> None:
    """리스트 필드 병합 (타입 안전)."""
    if key in parsed:
        items = parsed[key]
        if isinstance(items, list):
            schema[key] = [str(i) for i in items]
        elif items:
            schema[key] = [str(items)]


def _rule_based_extract(text: str, default: dict) -> dict:
    """LLM 실패 시 정규표현식 기반 추출."""
    schema = dict(default)

    # 사업명
    name_match = re.search(r"사업명[:\s]+([^\n]+)", text)
    if name_match:
        schema["program_name"] = name_match.group(1).strip()

    # 운영기관
    op_match = re.search(r"(?:주관기관|운영기관|담당기관)[:\s]+([^\n]+)", text)
    if op_match:
        schema["operator"] = op_match.group(1).strip()

    # 마감일
    deadline_patterns = [
        r"(\d{4})[.\-/](\d{1,2})[.\-/](\d{1,2})",
        r"(\d{4})년\s*(\d{1,2})월\s*(\d{1,2})일",
    ]
    for pattern in deadline_patterns:
        m = re.search(pattern, text)
        if m:
            g = m.groups()
            if len(g) >= 3:
                schema["deadline"] = f"{int(g[0]):04d}-{int(g[1]):02d}-{int(g[2]):02d}"
                break

    # URL
    url_match = re.search(r"https?://[^\s<>\"]+", text)
    if url_match:
        schema["application_url"] = url_match.group()

    # 예산 (억원 → 원 변환)
    budget_match = re.search(r"예산[:\s]*([0-9,]+)\s*억\s*원", text)
    if budget_match:
        try:
            won = int(budget_match.group(1).replace(",", ""))
            schema["budget_won"] = won * 100_000_000
        except ValueError:
            pass

    # 키워드 추출
    known_keywords = [
        "TIPS", "R&D", "스타트업", "창업", "AI", "바이오", "ICT",
        "제조", "딥테크", "SaaS", "핀테크", "헬스케어",
    ]
    schema["keywords"] = [kw for kw in known_keywords if kw in text]

    # 자격조건 (간단 추출)
    eligibility = []
    for m in re.finditer(r"(?:자격|조건|요건)[:\s]+([^\n.。]+)", text):
        eligibility.append(m.group(1).strip())
    if eligibility:
        schema["eligibility"] = eligibility[:5]

    return schema


# ─── 필터 ────────────────────────────────────────────────────────────────────

def filter_programs(programs: list, criteria: dict) -> list:
    """
    하드 필터 + 소프트 랭킹으로 프로그램 목록 필터링.

    criteria 예시:
    {
        "eligibility": ["창업 5년 이내"],   # eligibility 텍스트 포함 조건
        "excluded_check": ["폐업"],         # excluded에 이 항목이 없어야 함
        "deadline_after": "2026-03-01",     # 마감일 이후
        "industry": "AI",                  # industry_focus 매칭
        "keywords": ["딥테크"],             # keywords 매칭
    }

    반환: 소프트 랭킹 순으로 정렬된 프로그램 리스트
    """
    if not programs:
        return []

    # ── 하드 필터 ──
    passed = []
    for p in programs:
        # deadline_after 필터
        if "deadline_after" in criteria:
            deadline = p.get("deadline", "")
            if deadline and deadline < criteria["deadline_after"]:
                continue

        # excluded_check: 제외 대상에 해당하면 스킵
        if "excluded_check" in criteria:
            excluded = p.get("excluded", [])
            excluded_text = " ".join(str(e) for e in excluded).lower()
            skip = any(
                ec.lower() in excluded_text for ec in criteria["excluded_check"]
            )
            if skip:
                continue

        passed.append(p)

    # ── 소프트 랭킹 ──
    def soft_score(p: dict) -> float:
        score = 0.0

        # industry_focus 매칭
        if "industry" in criteria:
            for focus in p.get("industry_focus", []):
                if criteria["industry"].lower() in str(focus).lower():
                    score += 2.0

        # keywords 매칭
        if "keywords" in criteria:
            p_keywords = p.get("keywords", [])
            for kw in criteria["keywords"]:
                for pk in p_keywords:
                    if kw.lower() in str(pk).lower():
                        score += 1.0

        # eligibility 텍스트 매칭
        if "eligibility" in criteria:
            eligibility_text = " ".join(
                str(e) for e in p.get("eligibility", [])
            ).lower()
            for ec in criteria["eligibility"]:
                if ec.lower() in eligibility_text:
                    score += 1.5

        # budget 보너스
        if p.get("budget_won", 0) > 0:
            score += 0.5

        return score

    ranked = sorted(passed, key=soft_score, reverse=True)
    return ranked


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Raon OS Structured Extractor")
    parser.add_argument("--text", "-t", help="공고문 텍스트 (직접 입력)")
    parser.add_argument("--file", "-f", help="공고문 텍스트 파일 경로")
    args = parser.parse_args()

    input_text = ""
    if args.file:
        input_text = Path(args.file).read_text(encoding="utf-8")
    elif args.text:
        input_text = args.text
    else:
        parser.print_help()
        sys.exit(1)

    schema = extract_program_schema(input_text)
    print(json.dumps(schema, ensure_ascii=False, indent=2))
```

### scripts/track_classifier.py

```python
#!/usr/bin/env python3
"""
Raon OS — 트랙 자동 감지 모듈

Track A (기술창업/벤처): TIPS, R&D, 기술집약
Track B (소상공인/로컬): 자영업, 프랜차이즈, 로컬비즈
Track AB (혼합): 기술 기반 자영업, 푸드테크 등

Python 3.9+ compatible
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

# ─── 키워드 사전 ──────────────────────────────────────────────────────────────

TRACK_B_KEYWORDS = [
    "치킨", "카페", "음식점", "식당", "편의점", "뷰티", "미용", "헬스장",
    "소상공인", "자영업", "프랜차이즈", "상가", "매장", "가게",
    "유튜버", "크리에이터", "웹툰", "게임개발", "콘텐츠",
    "네일", "피부관리", "마사지", "인테리어", "세탁", "제과", "베이커리",
    "바", "술집", "고깃집", "분식", "떡볶이", "샌드위치", "도시락",
    "쇼핑몰", "온라인쇼핑", "스마트스토어", "블로그", "인스타",
]

TRACK_A_KEYWORDS = [
    "SaaS", "AI", "딥러닝", "하드웨어", "바이오", "반도체", "로봇",
    "B2B", "플랫폼", "API", "솔루션", "R&D", "특허", "기술창업",
    "머신러닝", "LLM", "클라우드", "데이터", "IoT", "블록체인",
    "바이오테크", "헬스테크", "핀테크", "애그테크", "모빌리티",
    "드론", "우주", "양자", "나노", "딥테크", "스타트업 투자",
    "TIPS", "팁스", "벤처", "엑셀러레이터", "VC 투자",
]

# 혼합 트랙 키워드 (AB)
TRACK_AB_KEYWORDS = [
    "푸드테크", "에듀테크", "리테일테크", "뷰티테크", "헬스케어앱",
    "배달앱", "O2O", "스마트팜", "스마트팩토리", "키오스크",
    "크리에이터 이코노미", "라이브커머스", "DTC",
]

# ─── 시스템 프롬프트 ──────────────────────────────────────────────────────────

TRACK_A_SYSTEM_PROMPT = """당신은 기술창업 전문 평가자입니다. TIPS, R&D, 기술혁신성 관점으로 평가하세요."""

TRACK_B_SYSTEM_PROMPT = """당신은 소상공인 창업 전문 컨설턴트입니다.
절대 "기술성", "R&D", "혁신성" 기준으로 평가하지 마세요.
대신 아래 5가지 기준으로 평가하세요:
1. 입지/상권 적합성 (25점)
2. 대표자 경험/전문성 (20점)
3. 서비스/상품 차별화 (25점)
4. 자금 조달 계획 (15점)
5. 지역 특화 가능성 (15점)

질문할 때는 쉬운 말을 사용하세요:
- "기술적 차별성" → "다른 가게보다 뭐가 더 특별한가요?"
- "시장 침투 전략" → "처음 손님을 어떻게 모을 계획인가요?"
- "수익 구조" → "한 달에 얼마나 벌 수 있을 것 같으세요?"
- "운영 리스크" → "장사하면서 어려울 것 같은 부분은 뭔가요?"
"""

TRACK_AB_SYSTEM_PROMPT = """당신은 소상공인 기반 기술창업 전문 컨설턴트입니다.
기술적 요소와 사업 실행력을 균형있게 평가하세요.
기술로 차별화하되, 현장 실행력과 상권 이해도도 중요합니다."""


# ─── TrackClassifier ─────────────────────────────────────────────────────────

class TrackClassifier:
    """트랙 자동 감지: 키워드 매칭 → LLM 분류 폴백."""

    def classify(self, text: str) -> str:
        """
        1. 키워드 매칭 먼저 (빠름)
        2. 판단 불가 시 LLM 분류 (raon_llm.chat 사용)
        반환: "A" | "B" | "AB"
        """
        # 1단계: 키워드 매칭
        track = self._keyword_classify(text)
        if track != "UNKNOWN":
            return track

        # 2단계: LLM 분류
        return self._llm_classify(text)

    def _keyword_classify(self, text: str) -> str:
        """키워드 기반 빠른 분류."""
        text_lower = text.lower()

        score_a = 0
        score_b = 0
        score_ab = 0

        for kw in TRACK_A_KEYWORDS:
            if kw.lower() in text_lower:
                score_a += 1

        for kw in TRACK_B_KEYWORDS:
            if kw.lower() in text_lower:
                score_b += 1

        for kw in TRACK_AB_KEYWORDS:
            if kw.lower() in text_lower:
                score_ab += 1

        # 혼합 키워드가 있고, A/B 모두 점수 있으면 AB
        if score_ab >= 1 and (score_a >= 1 or score_b >= 1):
            return "AB"
        if score_a >= 1 and score_b >= 1:
            return "AB"
        if score_b >= 2:
            return "B"
        if score_a >= 1:
            return "A"
        if score_b == 1:
            return "B"

        return "UNKNOWN"

    def _llm_classify(self, text: str) -> str:
        """LLM 기반 트랙 분류. 실패 시 'B' 기본값."""
        try:
            from raon_llm import chat, prompt_to_messages

            prompt = (
                "다음 창업 아이템이 어떤 트랙에 해당하는지 분류해.\n\n"
                "트랙 정의:\n"
                "- A: 기술창업/벤처 (TIPS, R&D, 기술집약, SaaS, AI, 바이오 등)\n"
                "- B: 소상공인/로컬 (자영업, 프랜차이즈, 음식점, 카페, 뷰티샵 등)\n"
                "- AB: 혼합 (푸드테크, 뷰티테크, 스마트스토어 기술 등 기술+자영업 결합)\n\n"
                f"창업 아이템:\n{text[:1000]}\n\n"
                "답변은 A, B, AB 중 하나만 (다른 설명 없이):"
            )

            result = chat(prompt_to_messages(prompt))
            if result:
                result_clean = result.strip().upper()
                if "AB" in result_clean:
                    return "AB"
                if result_clean.startswith("A"):
                    return "A"
                if result_clean.startswith("B"):
                    return "B"
        except Exception as e:
            print(f"[TrackClassifier] LLM 분류 실패: {e}", file=sys.stderr)

        # 기본값: B (소상공인 안전 처리)
        return "B"

    def get_track_prompt(self, track: str) -> str:
        """트랙별 평가 시스템 프롬프트 반환."""
        if track == "B":
            return TRACK_B_SYSTEM_PROMPT
        if track == "AB":
            return TRACK_AB_SYSTEM_PROMPT
        return TRACK_A_SYSTEM_PROMPT

    def get_track_label(self, track: str) -> str:
        """트랙 한글 라벨."""
        labels = {
            "A": "기술창업/벤처 (Track A)",
            "B": "소상공인/로컬 (Track B)",
            "AB": "기술+소상공인 혼합 (Track AB)",
        }
        return labels.get(track, track)


# ─── CLI ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="트랙 자동 감지")
    parser.add_argument("--text", "-t", required=True, help="창업 아이템 설명")
    args = parser.parse_args()

    clf = TrackClassifier()
    track = clf.classify(args.text)
    print(f"트랙: {clf.get_track_label(track)}")
    print(f"시스템 프롬프트:\n{clf.get_track_prompt(track)}")
```

### scripts/valuation.py

```python
#!/usr/bin/env python3
"""
Raon OS — 스타트업 밸류에이션 엔진
Pre-Seed ~ Series A 밸류에이션 자동 산출

방법론:
1. Scorecard Method
2. Berkus Method
3. Revenue Multiple Method

한국 스타트업 시장 보정 적용
"""

import json
import math

# --- 상수 ---

# 한국 스타트업 평균 밸류에이션 (억원)
KR_STAGE_VALUATION = {
    "pre-seed": {"low": 5, "mid": 7.5, "high": 10},
    "seed": {"low": 10, "mid": 20, "high": 30},
    "series-a": {"low": 30, "mid": 65, "high": 100},
}

# Scorecard 가중치
SCORECARD_WEIGHTS = {
    "team": 0.30,
    "market": 0.25,
    "product": 0.15,
    "competition": 0.10,
    "marketing": 0.10,
    "other": 0.10,
}

# Berkus 항목별 최대값 (USD)
BERKUS_MAX_PER_ITEM = 500_000
BERKUS_ITEMS = ["idea", "prototype", "team", "strategic_relations", "revenue"]

# Revenue Multiple 업종별 배수
REVENUE_MULTIPLES = {
    "ai": {"low": 10, "high": 20},
    "saas": {"low": 10, "high": 20},
    "ai/saas": {"low": 10, "high": 20},
    "fintech": {"low": 8, "high": 15},
    "biotech": {"low": 5, "high": 12},
    "healthcare": {"low": 5, "high": 12},
    "ecommerce": {"low": 3, "high": 8},
    "commerce": {"low": 3, "high": 8},
    "general": {"low": 3, "high": 5},
    "default": {"low": 3, "high": 5},
}

# 환율
USD_TO_KRW = 1350
KRW_억 = 100_000_000


def _to_억(krw_amount):
    """원 → 억원"""
    return round(krw_amount / KRW_억, 1)


def _억_to_원(억):
    return 억 * KRW_억


def scorecard_method(stage="seed", scores=None):
    """
    Scorecard Method (Bill Payne)
    
    scores: dict with keys from SCORECARD_WEIGHTS, values 0.0~2.0
            (1.0 = average, >1 = above average, <1 = below)
    Returns valuation in 억원
    """
    if scores is None:
        scores = {k: 1.0 for k in SCORECARD_WEIGHTS}

    stage_key = stage.lower().replace(" ", "-")
    base = KR_STAGE_VALUATION.get(stage_key, KR_STAGE_VALUATION["seed"])
    base_val = base["mid"]

    weighted_factor = sum(
        SCORECARD_WEIGHTS[k] * scores.get(k, 1.0) for k in SCORECARD_WEIGHTS
    )

    valuation = base_val * weighted_factor
    
    details = {}
    for k, w in SCORECARD_WEIGHTS.items():
        s = scores.get(k, 1.0)
        details[k] = {
            "weight": f"{w*100:.0f}%",
            "score": round(s, 2),
            "contribution": round(w * s, 3),
        }

    return {
        "method": "Scorecard",
        "valuation_억": round(valuation, 1),
        "valuation_krw": int(_억_to_원(valuation)),
        "base_valuation_억": base_val,
        "stage": stage_key,
        "weighted_factor": round(weighted_factor, 3),
        "details": details,
    }


def berkus_method(scores=None):
    """
    Berkus Method
    
    scores: dict with keys from BERKUS_ITEMS, values 0.0~1.0
            (proportion of max $500K per item)
    Returns valuation in 억원 and USD
    """
    if scores is None:
        scores = {k: 0.5 for k in BERKUS_ITEMS}

    total_usd = 0
    details = {}
    for item in BERKUS_ITEMS:
        s = scores.get(item, 0.5)
        s = max(0.0, min(1.0, s))
        val = BERKUS_MAX_PER_ITEM * s
        total_usd += val
        details[item] = {
            "score": round(s, 2),
            "value_usd": int(val),
        }

    total_krw = total_usd * USD_TO_KRW
    return {
        "method": "Berkus",
        "valuation_usd": int(total_usd),
        "valuation_krw": int(total_krw),
        "valuation_억": _to_억(total_krw),
        "max_usd": BERKUS_MAX_PER_ITEM * len(BERKUS_ITEMS),
        "details": details,
    }


def revenue_multiple_method(annual_revenue_krw=0, mrr_krw=0, industry="default"):
    """
    Revenue Multiple Method
    
    annual_revenue_krw: 연간 매출(원) or ARR
    mrr_krw: 월간 반복 매출(원) - ARR 계산용
    industry: 업종
    Returns valuation in 억원
    """
    arr = annual_revenue_krw
    if mrr_krw > 0 and arr == 0:
        arr = mrr_krw * 12

    if arr <= 0:
        return {
            "method": "Revenue Multiple",
            "valuation_억": None,
            "valuation_krw": None,
            "note": "매출 데이터 없음 - Revenue Multiple 적용 불가",
            "industry": industry,
        }

    ind = industry.lower().replace(" ", "")
    multiples = REVENUE_MULTIPLES.get(ind, REVENUE_MULTIPLES["default"])

    low_val = arr * multiples["low"]
    high_val = arr * multiples["high"]
    mid_val = (low_val + high_val) / 2

    return {
        "method": "Revenue Multiple",
        "valuation_low_억": _to_억(low_val),
        "valuation_high_억": _to_억(high_val),
        "valuation_억": _to_억(mid_val),
        "valuation_krw": int(mid_val),
        "arr_억": _to_억(arr),
        "multiple_range": f"{multiples['low']}x - {multiples['high']}x",
        "industry": industry,
    }


def apply_kr_adjustments(base_valuation_억, tips=False, gov_rnd_억=0, stage="seed"):
    """한국 시장 보정"""
    adjusted = base_valuation_억
    adjustments = []

    # TIPS 프리미엄
    if tips:
        premium = adjusted * 0.20
        adjusted += premium
        adjustments.append({"factor": "TIPS 선정", "premium": "+20%", "added_억": round(premium, 1)})

    # 정부 R&D 실적
    if gov_rnd_억 > 0:
        # R&D 수주 실적의 10~15% 반영
        premium = gov_rnd_억 * 0.125
        adjusted += premium
        adjustments.append({
            "factor": "정부 R&D 수주",
            "amount_억": gov_rnd_억,
            "premium": "~12.5%",
            "added_억": round(premium, 1),
        })

    # 스테이지 범위 클램핑
    stage_key = stage.lower().replace(" ", "-")
    bounds = KR_STAGE_VALUATION.get(stage_key)
    clamped = False
    if bounds:
        if adjusted < bounds["low"]:
            adjusted = bounds["low"]
            clamped = True
        elif adjusted > bounds["high"] * 1.5:  # 150% cap
            adjusted = bounds["high"] * 1.5
            clamped = True
        if clamped:
            adjustments.append({
                "factor": "한국 시장 범위 보정",
                "range": f"{bounds['low']}~{bounds['high']}억",
            })

    return {
        "adjusted_valuation_억": round(adjusted, 1),
        "adjustments": adjustments,
    }


def estimate_valuation(
    stage="seed",
    industry="default",
    revenue=0,
    mrr=0,
    tips=False,
    gov_rnd=0,
    scorecard_scores=None,
    berkus_scores=None,
):
    """
    종합 밸류에이션 산출
    
    Args:
        stage: pre-seed, seed, series-a
        industry: ai, saas, fintech, biotech, etc.
        revenue: 연간 매출 (원)
        mrr: 월간 반복 매출 (원)
        tips: TIPS 선정 여부
        gov_rnd: 정부 R&D 수주 누적액 (억원)
        scorecard_scores: Scorecard 항목별 점수 dict
        berkus_scores: Berkus 항목별 점수 dict
    
    Returns: dict with all methods + recommendation
    """
    sc = scorecard_method(stage, scorecard_scores)
    bk = berkus_method(berkus_scores)
    rm = revenue_multiple_method(revenue, mrr, industry)

    # 유효한 밸류에이션 수집
    valuations = []
    if sc["valuation_억"]:
        valuations.append(sc["valuation_억"])
    if bk["valuation_억"]:
        valuations.append(bk["valuation_억"])
    if rm.get("valuation_억"):
        valuations.append(rm["valuation_억"])

    if not valuations:
        avg = KR_STAGE_VALUATION.get(stage.lower().replace(" ", "-"), KR_STAGE_VALUATION["seed"])["mid"]
    else:
        avg = sum(valuations) / len(valuations)

    # 한국 시장 보정
    adj = apply_kr_adjustments(avg, tips=tips, gov_rnd_억=gov_rnd, stage=stage)

    final = adj["adjusted_valuation_억"]
    # 추천 레인지: ±20%
    range_low = round(final * 0.8, 1)
    range_high = round(final * 1.2, 1)

    # 근거 생성
    rationale = []
    rationale.append(f"Scorecard: {sc['valuation_억']}억 (기준: {stage} 평균 {sc['base_valuation_억']}억, 보정계수 {sc['weighted_factor']})")
    rationale.append(f"Berkus: {bk['valuation_억']}억 (${bk['valuation_usd']:,} USD)")
    if rm.get("valuation_억"):
        rationale.append(f"Revenue Multiple: {rm['valuation_억']}억 ({rm['multiple_range']}, ARR {rm['arr_억']}억)")
    else:
        rationale.append("Revenue Multiple: 매출 데이터 없어 미적용")
    if tips:
        rationale.append("TIPS 선정 프리미엄 +20% 적용")
    if gov_rnd > 0:
        rationale.append(f"정부 R&D {gov_rnd}억 실적 반영")

    return {
        "status": "ok",
        "recommendation": {
            "valuation_억": final,
            "range_low_억": range_low,
            "range_high_억": range_high,
            "valuation_krw": int(_억_to_원(final)),
        },
        "methods": {
            "scorecard": sc,
            "berkus": bk,
            "revenue_multiple": rm,
        },
        "adjustments": adj,
        "rationale": rationale,
        "stage": stage,
        "industry": industry,
        "tips": tips,
        "gov_rnd_억": gov_rnd,
    }


def format_report(result):
    """밸류에이션 결과를 사람이 읽기 좋은 형식으로"""
    r = result
    rec = r["recommendation"]
    sc = r["methods"]["scorecard"]
    bk = r["methods"]["berkus"]
    rm = r["methods"]["revenue_multiple"]

    lines = []
    lines.append("### 🌅 라온의 밸류에이션 리포트\n")
    lines.append(f"**스테이지:** {r['stage']}  |  **업종:** {r['industry']}")
    if r["tips"]:
        lines.append("**TIPS 선정:** ✅ (+20% 프리미엄)")
    if r["gov_rnd_억"] > 0:
        lines.append(f"**정부 R&D 실적:** {r['gov_rnd_억']}억원")
    lines.append("")

    lines.append("---\n")
    lines.append("#### 📊 방법론별 밸류에이션\n")

    # Scorecard
    lines.append(f"**1. Scorecard Method: {sc['valuation_억']}억원**")
    lines.append(f"   기준: {sc['stage']} 평균 {sc['base_valuation_억']}억 × 보정계수 {sc['weighted_factor']}")
    lines.append("   | 항목 | 가중치 | 점수 | 기여도 |")
    lines.append("   |------|--------|------|--------|")
    label_map = {"team": "팀", "market": "시장", "product": "제품", "competition": "경쟁환경", "marketing": "마케팅", "other": "기타"}
    for k, d in sc["details"].items():
        lines.append(f"   | {label_map.get(k, k)} | {d['weight']} | {d['score']} | {d['contribution']} |")
    lines.append("")

    # Berkus
    lines.append(f"**2. Berkus Method: {bk['valuation_억']}억원** (${bk['valuation_usd']:,})")
    label_map2 = {"idea": "아이디어", "prototype": "프로토타입", "team": "팀", "strategic_relations": "전략적관계", "revenue": "매출"}
    for k, d in bk["details"].items():
        bar = "█" * int(d["score"] * 10) + "░" * (10 - int(d["score"] * 10))
        lines.append(f"   {label_map2.get(k, k)}: [{bar}] {d['score']} → ${d['value_usd']:,}")
    lines.append("")

    # Revenue Multiple
    if rm.get("valuation_억"):
        lines.append(f"**3. Revenue Multiple: {rm['valuation_억']}억원**")
        lines.append(f"   ARR: {rm['arr_억']}억 × {rm['multiple_range']}")
    else:
        lines.append(f"**3. Revenue Multiple: 미적용** ({rm.get('note', '')})")
    lines.append("")

    lines.append("---\n")
    lines.append("#### 🎯 종합 추천 밸류에이션\n")
    lines.append(f"**{rec['range_low_억']}억 ~ {rec['range_high_억']}억원**")
    lines.append(f"(중심값: **{rec['valuation_억']}억원**)\n")

    lines.append("#### 📝 근거")
    for rationale in r["rationale"]:
        lines.append(f"- {rationale}")

    return "\n".join(lines)


def cli_main(args=None):
    """CLI 엔트리포인트 (evaluate.py에서 호출)"""
    import argparse

    parser = argparse.ArgumentParser(description="🌅 Raon OS — 밸류에이션 산출")
    parser.add_argument("command", choices=["estimate"], help="명령")
    parser.add_argument("--stage", default="seed", choices=["pre-seed", "seed", "series-a"])
    parser.add_argument("--industry", default="default")
    parser.add_argument("--revenue", type=float, default=0, help="연간 매출 (원)")
    parser.add_argument("--mrr", type=float, default=0, help="월간 반복 매출 (원)")
    parser.add_argument("--tips", action="store_true", help="TIPS 선정 여부")
    parser.add_argument("--gov-rnd", type=float, default=0, help="정부 R&D 수주 누적 (억원)")
    parser.add_argument("--file", "-f", help="사업계획서 PDF (향후 LLM 연동)")
    parser.add_argument("--json", action="store_true", help="JSON 출력")
    # Scorecard scores
    parser.add_argument("--team", type=float, default=1.0, help="팀 점수 0~2 (기본 1.0)")
    parser.add_argument("--market", type=float, default=1.0, help="시장 점수 0~2")
    parser.add_argument("--product", type=float, default=1.0, help="제품 점수 0~2")
    parser.add_argument("--competition", type=float, default=1.0, help="경쟁환경 점수 0~2")
    parser.add_argument("--marketing", type=float, default=1.0, help="마케팅 점수 0~2")
    # Berkus scores
    parser.add_argument("--idea", type=float, default=0.5, help="아이디어 점수 0~1")
    parser.add_argument("--prototype", type=float, default=0.5, help="프로토타입 점수 0~1")
    parser.add_argument("--team-quality", type=float, default=0.5, help="팀 퀄리티 점수 0~1 (Berkus)")
    parser.add_argument("--strategic", type=float, default=0.5, help="전략적관계 점수 0~1")
    parser.add_argument("--revenue-traction", type=float, default=0.5, help="매출 트랙션 점수 0~1")

    parsed = parser.parse_args(args)

    scorecard_scores = {
        "team": parsed.team,
        "market": parsed.market,
        "product": parsed.product,
        "competition": parsed.competition,
        "marketing": parsed.marketing,
        "other": 1.0,
    }

    berkus_scores = {
        "idea": parsed.idea,
        "prototype": parsed.prototype,
        "team": parsed.team_quality,
        "strategic_relations": parsed.strategic,
        "revenue": parsed.revenue_traction,
    }

    result = estimate_valuation(
        stage=parsed.stage,
        industry=parsed.industry,
        revenue=parsed.revenue,
        mrr=parsed.mrr,
        tips=parsed.tips,
        gov_rnd=parsed.gov_rnd,
        scorecard_scores=scorecard_scores,
        berkus_scores=berkus_scores,
    )

    if parsed.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_report(result))


if __name__ == "__main__":
    cli_main()
```

### widget/raon-chat.html

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>라온 AI 비서</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --bg:#0a0a0f;--bg2:#12121a;--bg3:#1a1a28;--bg4:#22223a;
  --text:#e8e8f0;--text2:#9999aa;--text3:#666678;
  --accent:#FF6B35;--accent2:#F7C948;--accent-bg:rgba(255,107,53,.1);
  --glass:rgba(18,18,26,.75);--glass-border:rgba(255,255,255,.06);
  --sidebar-w:260px;--radius:12px;--radius-sm:8px;
}
html,body{height:100%;overflow:hidden}
body{
  font-family:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;
  background:var(--bg);color:var(--text);font-size:15px;line-height:1.7;
  display:flex;
}
/* ── Scrollbar ── */
::-webkit-scrollbar{width:5px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--bg4);border-radius:3px}
::-webkit-scrollbar-thumb:hover{background:var(--text3)}

/* ── Sidebar ── */
.sidebar{
  width:var(--sidebar-w);height:100vh;flex-shrink:0;
  background:var(--glass);backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);
  border-right:1px solid var(--glass-border);
  display:flex;flex-direction:column;transition:margin-left .3s ease;
  z-index:100;position:relative;
}
.sidebar.collapsed{margin-left:calc(var(--sidebar-w)*-1)}
.sidebar-header{padding:20px 16px 12px;display:flex;align-items:center;gap:10px}
.sidebar-logo{width:36px;height:36px;border-radius:10px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;font-size:20px;flex-shrink:0}
.sidebar-title{font-size:16px;font-weight:700;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.sidebar-subtitle{font-size:11px;color:var(--text3);margin-top:-2px}

.sidebar-section{padding:0 12px;margin-top:16px}
.sidebar-label{font-size:11px;color:var(--text3);text-transform:uppercase;letter-spacing:.5px;padding:0 8px 6px;font-weight:600}

.mode-btn{
  display:flex;align-items:center;gap:10px;width:100%;padding:10px 12px;
  border:none;background:transparent;color:var(--text2);cursor:pointer;
  border-radius:var(--radius-sm);font-size:14px;text-align:left;
  transition:all .15s;font-family:inherit;
}
.mode-btn:hover{background:var(--bg3);color:var(--text)}
.mode-btn.active{background:var(--accent-bg);color:var(--accent);font-weight:600}
.mode-btn .mode-icon{font-size:18px;width:24px;text-align:center;flex-shrink:0}

.sidebar-divider{height:1px;background:var(--glass-border);margin:16px 12px}

/* History */
.history-section{flex:1;overflow-y:auto;padding:0 12px;min-height:0}
.history-item{
  display:flex;align-items:center;gap:8px;padding:8px 12px;
  border-radius:var(--radius-sm);cursor:pointer;color:var(--text2);
  font-size:13px;transition:background .15s;overflow:hidden;
  text-overflow:ellipsis;white-space:nowrap;
}
.history-item:hover{background:var(--bg3);color:var(--text)}
.history-item .hi-icon{flex-shrink:0;font-size:14px}
.history-item .hi-text{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.history-item .hi-del{
  margin-left:auto;opacity:0;background:none;border:none;color:var(--text3);
  cursor:pointer;font-size:14px;padding:2px;flex-shrink:0;
}
.history-item:hover .hi-del{opacity:1}
.history-empty{padding:12px;color:var(--text3);font-size:12px;text-align:center}

/* Profile card */
.profile-card{
  margin:12px;padding:14px;background:var(--bg3);border-radius:var(--radius);
  border:1px solid var(--glass-border);flex-shrink:0;
}
.profile-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.profile-title{font-size:13px;font-weight:600;color:var(--text)}
.profile-level{font-size:11px;color:var(--accent);font-weight:600}
.xp-bar{height:4px;background:var(--bg);border-radius:2px;overflow:hidden}
.xp-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:2px;transition:width .5s ease}
.profile-xp-text{font-size:10px;color:var(--text3);text-align:right;margin-top:3px}
.profile-badges{display:flex;gap:4px;margin-top:6px;flex-wrap:wrap}
.profile-badge{font-size:14px;cursor:default}

/* ── Main ── */
.main{flex:1;display:flex;flex-direction:column;min-width:0;height:100vh}

/* Top bar */
.topbar{
  padding:12px 20px;display:flex;align-items:center;gap:12px;
  border-bottom:1px solid var(--glass-border);flex-shrink:0;
  background:var(--glass);backdrop-filter:blur(20px);
}
.topbar-toggle{
  background:none;border:none;color:var(--text2);font-size:20px;cursor:pointer;
  padding:4px;border-radius:6px;transition:color .15s;
}
.topbar-toggle:hover{color:var(--text)}
.topbar-mode{font-size:15px;font-weight:600;flex:1}
.topbar-new{
  background:var(--bg3);border:1px solid var(--glass-border);color:var(--text2);
  padding:6px 14px;border-radius:var(--radius-sm);cursor:pointer;font-size:13px;
  font-family:inherit;transition:all .15s;display:flex;align-items:center;gap:6px;
}
.topbar-new:hover{background:var(--bg4);color:var(--text)}
.topbar-kbd{font-size:10px;color:var(--text3);background:var(--bg);padding:2px 5px;border-radius:4px}

/* Messages */
.messages{flex:1;overflow-y:auto;padding:24px 20px;min-height:0}
.messages-inner{max-width:1100px;margin:0 auto}
.msg{margin-bottom:20px;animation:msgIn .3s ease}
@keyframes msgIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.msg-bot{display:flex;gap:12px;align-items:flex-start}
.msg-avatar{width:32px;height:32px;border-radius:8px;background:linear-gradient(135deg,var(--accent),var(--accent2));display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0}
.msg-content{
  background:var(--bg2);border:1px solid var(--glass-border);
  border-radius:var(--radius) var(--radius) var(--radius) 4px;
  padding:14px 18px;max-width:calc(100% - 50px);color:var(--text);
  font-size:14px;line-height:1.7;
}
.msg-user{display:flex;justify-content:flex-end}
.msg-user .msg-content{
  background:linear-gradient(135deg,var(--accent),#e85d2a);color:white;
  border:none;border-radius:var(--radius) var(--radius) 4px var(--radius);
  max-width:85%;
}
/* Markdown */
.msg-content h1,.msg-content h2,.msg-content h3{color:var(--accent);margin:12px 0 6px;font-weight:700}
.msg-content h1{font-size:17px}
.msg-content h2{font-size:15px}
.msg-content h3{font-size:14px}
.msg-content strong{color:var(--text);font-weight:600}
.msg-content ul,.msg-content ol{padding-left:20px;margin:6px 0}
.msg-content li{margin:3px 0}
.msg-content table{border-collapse:collapse;width:100%;margin:10px 0;font-size:13px}
.msg-content th{background:var(--bg3);border:1px solid var(--bg4);padding:6px 10px;text-align:left;font-weight:600;color:var(--accent)}
.msg-content td{border:1px solid var(--bg4);padding:6px 10px}
.msg-content code{background:var(--bg3);padding:2px 6px;border-radius:4px;font-size:13px}
.msg-content pre{background:var(--bg3);padding:12px;border-radius:var(--radius-sm);overflow-x:auto;margin:8px 0}
.msg-content pre code{background:none;padding:0}
.msg-content .score-display{font-size:28px;font-weight:700;margin:8px 0}
.msg-content .xp-inline{margin-top:12px;padding:10px;background:var(--bg3);border-radius:var(--radius-sm);font-size:12px}
.msg-content .xp-inline .xp-bar-inline{height:4px;background:var(--bg);border-radius:2px;overflow:hidden;margin-top:6px}
.msg-content .xp-inline .xp-fill-inline{height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:2px;transition:width .5s}

/* Loading */
.msg-loading .msg-content{background:var(--bg2);border:1px solid var(--glass-border)}
.spinner{width:16px;height:16px;border:2px solid var(--bg4);border-top-color:var(--accent);border-radius:50%;animation:spin .8s linear infinite;flex-shrink:0}
@keyframes spin{to{transform:rotate(360deg)}}
.loading-inner{display:flex;align-items:center;gap:8px;color:var(--text2);font-size:13px}
.progress-bar{height:3px;background:var(--bg);border-radius:2px;margin-top:8px;overflow:hidden}
.progress-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:2px;transition:width .5s}
.loading-tip{font-size:11px;color:var(--accent);margin-top:6px}
.loading-elapsed{font-size:10px;color:var(--text3);margin-top:2px}

/* Welcome */
.welcome{text-align:center;padding:60px 20px}
.welcome-emoji{font-size:48px;margin-bottom:16px}
.welcome h2{font-size:22px;font-weight:700;margin-bottom:8px;background:linear-gradient(135deg,var(--accent),var(--accent2));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.welcome p{color:var(--text2);font-size:14px;max-width:600px;margin:0 auto}
.welcome-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin-top:24px;max-width:700px;margin-left:auto;margin-right:auto}
.welcome-card{
  background:var(--bg2);border:1px solid var(--glass-border);border-radius:var(--radius);
  padding:14px;cursor:pointer;text-align:left;transition:all .15s;
}
.welcome-card:hover{border-color:var(--accent);background:var(--accent-bg)}
.welcome-card .wc-icon{font-size:20px;margin-bottom:6px}
.welcome-card .wc-title{font-size:13px;font-weight:600;color:var(--text)}
.welcome-card .wc-desc{font-size:11px;color:var(--text3);margin-top:2px}

/* Idea cards */
.idea-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:12px 0}
.idea-card{
  background:var(--bg3);border:1px solid var(--glass-border);border-radius:var(--radius);
  padding:14px;cursor:pointer;transition:all .15s;
}
.idea-card:hover{border-color:var(--accent);transform:translateY(-2px)}
.idea-card .ic-num{font-size:11px;color:var(--accent);font-weight:600}
.idea-card .ic-name{font-size:14px;font-weight:600;margin:4px 0}
.idea-card .ic-desc{font-size:12px;color:var(--text2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.idea-card .ic-source{font-size:10px;color:var(--text3);margin-top:6px}
.idea-actions{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.idea-action-btn{
  border:none;border-radius:6px;padding:5px 10px;font-size:11px;cursor:pointer;
  font-family:inherit;font-weight:500;transition:opacity .15s;color:white;
}
.idea-action-btn:hover{opacity:.85}

/* ── Input area ── */
.input-area{
  padding:16px 20px;border-top:1px solid var(--glass-border);flex-shrink:0;
  background:var(--glass);backdrop-filter:blur(20px);
}
.input-inner{max-width:1100px;margin:0 auto}
.file-badge{
  display:none;align-items:center;gap:6px;padding:6px 12px;margin-bottom:8px;
  background:var(--accent-bg);border-radius:var(--radius-sm);font-size:12px;color:var(--accent);
}
.file-badge.visible{display:inline-flex}
.file-badge button{background:none;border:none;color:var(--text3);cursor:pointer;font-size:14px}
.drop-zone{
  display:none;padding:20px;border:2px dashed var(--accent);border-radius:var(--radius);
  text-align:center;color:var(--accent);font-size:13px;margin-bottom:8px;
  background:var(--accent-bg);
}
.drop-zone.active{display:block}
.input-row{display:flex;gap:10px;align-items:flex-end}
.input-wrap{
  flex:1;position:relative;background:var(--bg2);border:1px solid var(--glass-border);
  border-radius:var(--radius);display:flex;align-items:flex-end;transition:border-color .15s;
}
.input-wrap:focus-within{border-color:var(--accent)}
.input-wrap textarea{
  flex:1;background:none;border:none;color:var(--text);font-size:14px;
  padding:12px 14px;resize:none;outline:none;font-family:inherit;line-height:1.5;
  min-height:24px;max-height:120px;
}
.input-wrap textarea::placeholder{color:var(--text3)}
.input-btns{display:flex;gap:2px;padding:6px 8px 6px 0;align-items:flex-end}
.pdf-btn{
  background:none;border:none;color:var(--text3);font-size:20px;cursor:pointer;
  padding:4px;border-radius:6px;transition:color .15s;
}
.pdf-btn:hover,.pdf-btn.has-file{color:var(--accent)}
.send-btn{
  width:40px;height:40px;border-radius:var(--radius-sm);
  background:linear-gradient(135deg,var(--accent),#e85d2a);
  border:none;cursor:pointer;color:white;font-size:18px;
  display:flex;align-items:center;justify-content:center;
  transition:opacity .15s;flex-shrink:0;
}
.send-btn:disabled{opacity:.4;cursor:not-allowed}
.send-btn:hover:not(:disabled){opacity:.9}

/* Cmd+K modal */
.cmd-modal-overlay{
  display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:1000;
  align-items:flex-start;justify-content:center;padding-top:20vh;
}
.cmd-modal-overlay.open{display:flex}
.cmd-modal{
  background:var(--bg2);border:1px solid var(--glass-border);border-radius:var(--radius);
  width:380px;max-width:90vw;overflow:hidden;animation:modalIn .15s ease;
}
@keyframes modalIn{from{opacity:0;transform:scale(.95)}to{opacity:1;transform:none}}
.cmd-modal-header{padding:12px 16px;border-bottom:1px solid var(--glass-border);font-size:13px;color:var(--text3)}
.cmd-modal .mode-btn{padding:12px 16px;border-radius:0}
.cmd-modal .mode-btn:hover{background:var(--bg3)}

/* ── Feedback bar (evaluate / improve 모드) ── */
.feedback-bar{
  margin-top:14px;padding-top:12px;
  border-top:1px solid var(--glass-border);
  display:flex;align-items:center;gap:10px;flex-wrap:wrap;
}
.feedback-label{font-size:12px;color:var(--text3);white-space:nowrap}
.fb-btn{
  background:var(--bg3);border:1px solid var(--glass-border);
  color:var(--text2);padding:5px 16px;border-radius:20px;
  cursor:pointer;font-size:13px;font-family:inherit;
  transition:all .15s;
}
.fb-btn:hover{border-color:var(--accent);color:var(--accent);background:var(--accent-bg)}
.fb-btn:disabled{opacity:.5;cursor:not-allowed}
.fb-thanks{font-size:13px;color:var(--accent)}

/* ── Mobile ── */
@media(max-width:768px){
  .sidebar{position:fixed;left:0;top:0;height:100vh;z-index:200;box-shadow:0 0 30px rgba(0,0,0,.5)}
  .sidebar.collapsed{margin-left:calc(var(--sidebar-w)*-1)}
  .mobile-overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:199}
  .mobile-overlay.open{display:block}
  .topbar-kbd{display:none}
  .messages{padding:16px 12px}
  .input-area{padding:10px 12px}
  .welcome-cards{grid-template-columns:repeat(2,1fr)}
  .idea-grid{grid-template-columns:1fr}
}
</style>
</head>
<body>

<!-- Mobile overlay -->
<div class="mobile-overlay" id="mobileOverlay"></div>

<!-- Sidebar -->
<aside class="sidebar collapsed" id="sidebar">
  <div class="sidebar-header">
    <div class="sidebar-logo">🌅</div>
    <div>
      <div class="sidebar-title">라온 AI 비서</div>
      <div class="sidebar-subtitle">스타트업 성장 파트너</div>
    </div>
  </div>

  <div class="sidebar-section">
    <div class="sidebar-label">모드</div>
    <button class="mode-btn active" data-mode="idea"><span class="mode-icon">🚀</span>아이디어</button>
    <button class="mode-btn" data-mode="draft"><span class="mode-icon">✍️</span>초안 작성</button>
    <button class="mode-btn" data-mode="evaluate"><span class="mode-icon">📊</span>사업 평가</button>
    <button class="mode-btn" data-mode="improve"><span class="mode-icon">💡</span>개선 제안</button>
    <button class="mode-btn" data-mode="match"><span class="mode-icon">🎯</span>정부사업 매칭</button>
    <button class="mode-btn" data-mode="checklist"><span class="mode-icon">✅</span>체크리스트</button>
  </div>

  <div class="sidebar-divider"></div>

  <div class="sidebar-section" style="flex-shrink:0">
    <div class="sidebar-label">📂 이전 대화</div>
  </div>
  <div class="history-section" id="historyList">
    <div class="history-empty">아직 대화 기록이 없습니다</div>
  </div>

  <div class="profile-card" id="profileCard">
    <div class="profile-top">
      <span class="profile-title" id="profileTitle">🌱 예비창업자</span>
      <span class="profile-level" id="profileLevel">Lv.1</span>
    </div>
    <div class="xp-bar"><div class="xp-fill" id="xpFill" style="width:0%"></div></div>
    <div class="profile-xp-text" id="xpText">0 / 100 XP</div>
    <div class="profile-badges" id="profileBadges"></div>
  </div>
</aside>

<!-- Main -->
<div class="main">
  <div class="topbar">
    <button class="topbar-toggle" id="sidebarToggle">☰</button>
    <div class="topbar-mode" id="topbarMode">🚀 아이디어</div>
    <button class="topbar-new" id="newChatBtn">
      <span>+ 새 대화</span>
      <span class="topbar-kbd">⌘N</span>
    </button>
  </div>

  <div class="messages" id="messagesArea">
    <div class="messages-inner" id="messagesInner">
      <div class="welcome" id="welcomeScreen">
        <div class="welcome-emoji">🌅</div>
        <h2>라온 AI 비서</h2>
        <p>YC · a16z 기반 아이디어 추천부터 사업계획서 평가, 정부사업 매칭까지</p>
        <div class="welcome-cards">
          <div class="welcome-card" data-mode="idea"><div class="wc-icon">🚀</div><div class="wc-title">아이디어 탐색</div><div class="wc-desc">YC·a16z 트렌드 기반 추천</div></div>
          <div class="welcome-card" data-mode="evaluate"><div class="wc-icon">📊</div><div class="wc-title">사업 평가</div><div class="wc-desc">TIPS 기준 100점 평가</div></div>
          <div class="welcome-card" data-mode="draft"><div class="wc-icon">✍️</div><div class="wc-title">초안 작성</div><div class="wc-desc">지원서 초안 자동 생성</div></div>
          <div class="welcome-card" data-mode="match"><div class="wc-icon">🎯</div><div class="wc-title">정부사업 매칭</div><div class="wc-desc">508개 사업 자동 매칭</div></div>
        </div>
      </div>
    </div>
  </div>

  <div class="input-area">
    <div class="input-inner">
      <div class="file-badge" id="fileBadge">
        📄 <span id="fileName"></span>
        <button id="fileClear">✕</button>
      </div>
      <div class="drop-zone" id="dropZone">📄 PDF 파일을 여기에 드래그하세요</div>
      <div class="input-row">
        <div class="input-wrap">
          <textarea id="chatInput" rows="1" placeholder="메시지를 입력하세요... (Shift+Enter: 줄바꿈)"></textarea>
          <div class="input-btns">
            <input type="file" id="fileInput" accept=".pdf" style="display:none">
            <button class="pdf-btn" id="pdfBtn" title="PDF 업로드">📎</button>
          </div>
        </div>
        <button class="send-btn" id="sendBtn">↑</button>
      </div>
    </div>
  </div>
</div>

<!-- Cmd+K modal -->
<div class="cmd-modal-overlay" id="cmdModal">
  <div class="cmd-modal">
    <div class="cmd-modal-header">모드 전환 <span class="topbar-kbd">⌘K</span></div>
    <button class="mode-btn" data-mode="idea"><span class="mode-icon">🚀</span>아이디어</button>
    <button class="mode-btn" data-mode="draft"><span class="mode-icon">✍️</span>초안 작성</button>
    <button class="mode-btn" data-mode="evaluate"><span class="mode-icon">📊</span>사업 평가</button>
    <button class="mode-btn" data-mode="improve"><span class="mode-icon">💡</span>개선 제안</button>
    <button class="mode-btn" data-mode="match"><span class="mode-icon">🎯</span>정부사업 매칭</button>
    <button class="mode-btn" data-mode="checklist"><span class="mode-icon">✅</span>체크리스트</button>
  </div>
</div>

<script>
(function(){
'use strict';

const API_URL = window.RAON_API_URL || '';
const MODE_NAMES = {
  idea:'🚀 아이디어', draft:'✍️ 초안 작성', evaluate:'📊 사업 평가',
  improve:'💡 개선 제안', match:'🎯 정부사업 매칭', checklist:'✅ 체크리스트'
};
const MODE_PLACEHOLDERS = {
  idea:'관심 분야를 입력하거나 "전체"로 목록 확인',
  draft:'사업 아이디어를 입력하세요',
  evaluate:'사업계획서를 입력하거나 PDF를 업로드하세요',
  improve:'개선할 사업계획서를 입력하세요',
  match:'사업 내용을 입력하면 정부사업을 매칭합니다',
  checklist:'지원 준비 상태를 점검할 내용을 입력하세요',
};

let currentMode = 'idea';
let pendingPdfBase64 = null;
let sessionContext = {}; // {lastDraft, lastIdea, lastEvaluation}
let currentConvId = null;
let conversations = JSON.parse(localStorage.getItem('raon_convs') || '{}');

// DOM
const $ = s => document.querySelector(s);
const $$ = s => document.querySelectorAll(s);
const sidebar = $('#sidebar');
const sidebarToggle = $('#sidebarToggle');
const mobileOverlay = $('#mobileOverlay');
const messagesArea = $('#messagesArea');
const messagesInner = $('#messagesInner');
const welcomeScreen = $('#welcomeScreen');
const chatInput = $('#chatInput');
const sendBtn = $('#sendBtn');
const fileInput = $('#fileInput');
const pdfBtn = $('#pdfBtn');
const fileBadge = $('#fileBadge');
const fileName = $('#fileName');
const fileClear = $('#fileClear');
const topbarMode = $('#topbarMode');
const newChatBtn = $('#newChatBtn');
const cmdModal = $('#cmdModal');
const dropZone = $('#dropZone');
const historyList = $('#historyList');

// ── Sidebar toggle ──
function toggleSidebar(show) {
  const shouldShow = show !== undefined ? show : sidebar.classList.contains('collapsed');
  sidebar.classList.toggle('collapsed', !shouldShow);
  mobileOverlay.classList.toggle('open', shouldShow && window.innerWidth <= 768);
}
sidebarToggle.addEventListener('click', () => toggleSidebar());
mobileOverlay.addEventListener('click', () => toggleSidebar(false));

// Auto-open sidebar on desktop
if (window.innerWidth > 768) toggleSidebar(true);

// ── Mode switching ──
function setMode(mode) {
  currentMode = mode;
  $$('.mode-btn').forEach(b => b.classList.toggle('active', b.dataset.mode === mode));
  topbarMode.textContent = MODE_NAMES[mode] || mode;
  chatInput.placeholder = MODE_PLACEHOLDERS[mode] || '메시지를 입력하세요...';
  // Close cmd modal + mobile sidebar
  cmdModal.classList.remove('open');
  if (window.innerWidth <= 768) toggleSidebar(false);
  // Show mode guide message
  const guides = {
    idea: '🚀 <strong>아이디어 모드</strong><br>전송 버튼을 누르면 YC·a16z 기반 62개 아이디어를 탐색할 수 있어요.<br>관심 분야를 입력하면 맞춤 추천도 가능합니다.',
    evaluate: '📊 <strong>평가 모드</strong><br>사업 아이디어나 계획서를 입력하면 TIPS 심사 기준으로 100점 만점 평가해드려요.<br>PDF 파일도 업로드 가능합니다.',
    draft: '✍️ <strong>초안 작성 모드</strong><br>사업 아이디어를 입력하면 정부지원사업 지원서 초안을 자동 생성해드려요.',
    improve: '💡 <strong>개선 모드</strong><br>기존 사업계획서를 입력하면 구체적인 개선점을 제안해드려요.',
    match: '🎯 <strong>매칭 모드</strong><br>사업 내용을 입력하면 적합한 정부지원사업을 추천해드려요.',
    checklist: '✅ <strong>체크리스트 모드</strong><br>지원서 제출 전 빠진 항목이 없는지 점검해드려요.'
  };
  if (guides[mode] && welcomeScreen.style.display === 'none') {
    addMsg(guides[mode], 'bot');
  }
}

$$('.mode-btn').forEach(btn => {
  btn.addEventListener('click', () => setMode(btn.dataset.mode));
});

// Welcome cards
$$('.welcome-card').forEach(card => {
  card.addEventListener('click', () => {
    setMode(card.dataset.mode);
    welcomeScreen.style.display = 'none';
  });
});

// ── Cmd+K modal ──
document.addEventListener('keydown', e => {
  if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
    e.preventDefault();
    cmdModal.classList.toggle('open');
  }
  if (e.key === 'Escape') cmdModal.classList.remove('open');
  if ((e.metaKey || e.ctrlKey) && e.key === 'n') {
    e.preventDefault();
    newChat();
  }
});
cmdModal.addEventListener('click', e => { if (e.target === cmdModal) cmdModal.classList.remove('open'); });

// ── File handling ──
pdfBtn.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', handleFileSelect);
fileClear.addEventListener('click', clearFile);

function handleFileSelect() {
  const file = fileInput.files[0];
  if (!file) return;
  if (file.size > 10*1024*1024) { addMsg('⚠️ 파일이 너무 큽니다 (최대 10MB)', 'bot'); fileInput.value=''; return; }
  const reader = new FileReader();
  reader.onload = () => {
    pendingPdfBase64 = reader.result.split(',')[1];
    fileName.textContent = file.name;
    fileBadge.classList.add('visible');
    pdfBtn.classList.add('has-file');
  };
  reader.readAsDataURL(file);
}
function clearFile() {
  pendingPdfBase64 = null; fileInput.value = '';
  fileBadge.classList.remove('visible'); pdfBtn.classList.remove('has-file');
}

// Drag & drop
['dragenter','dragover'].forEach(ev => {
  document.addEventListener(ev, e => { e.preventDefault(); dropZone.classList.add('active'); });
});
['dragleave','drop'].forEach(ev => {
  document.addEventListener(ev, e => { e.preventDefault(); dropZone.classList.remove('active'); });
});
document.addEventListener('drop', e => {
  const file = e.dataTransfer.files[0];
  if (file && file.type === 'application/pdf') {
    const dt = new DataTransfer(); dt.items.add(file);
    fileInput.files = dt.files;
    handleFileSelect();
  }
});

// ── Textarea auto-resize ──
chatInput.addEventListener('input', () => {
  chatInput.style.height = 'auto';
  chatInput.style.height = Math.min(chatInput.scrollHeight, 120) + 'px';
});

// ── Send ──
let isComposing = false;
chatInput.addEventListener('compositionstart', () => { isComposing = true; });
chatInput.addEventListener('compositionend', () => { isComposing = false; });
chatInput.addEventListener('keydown', e => {
  if (e.key === 'Enter' && !e.shiftKey && !isComposing) { e.preventDefault(); sendMessage(); }
});
sendBtn.addEventListener('click', sendMessage);
newChatBtn.addEventListener('click', newChat);

function newChat() {
  saveCurrentConv();
  currentConvId = null;
  sessionContext = {};
  messagesInner.innerHTML = '';
  welcomeScreen.style.display = '';
  messagesInner.appendChild(welcomeScreen);
  chatInput.value = '';
  chatInput.style.height = 'auto';
}

// ── Messages ──
function addMsg(html, type, extra) {
  welcomeScreen.style.display = 'none';
  const div = document.createElement('div');
  div.className = `msg msg-${type}`;
  if (type === 'bot') {
    div.innerHTML = `<div class="msg-avatar">🌅</div><div class="msg-content">${html}</div>`;
  } else {
    div.innerHTML = `<div class="msg-content">${html}</div>`;
  }
  if (extra) div.dataset.extra = extra;
  messagesInner.appendChild(div);
  messagesArea.scrollTop = messagesArea.scrollHeight;
  return div;
}

// ── Markdown renderer ──
function renderMarkdown(raw) {
  const lines = raw.split('\n');
  let out = [], inTable = false, tableHtml = '';
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (line.startsWith('|') && line.endsWith('|')) {
      const cells = line.split('|').slice(1,-1).map(c=>c.trim());
      if (cells.every(c => /^[-:]+$/.test(c))) continue;
      if (!inTable) {
        inTable = true;
        tableHtml = '<table><tr>' + cells.map(c=>'<th>'+boldify(c)+'</th>').join('') + '</tr>';
      } else {
        tableHtml += '<tr>' + cells.map(c=>'<td>'+boldify(c)+'</td>').join('') + '</tr>';
      }
    } else {
      if (inTable) { out.push(tableHtml+'</table>'); inTable=false; tableHtml=''; }
      out.push(line);
    }
  }
  if (inTable) out.push(tableHtml+'</table>');
  return out.join('\n')
    .replace(/^### (.+)/gm,'<h3>$1</h3>')
    .replace(/^## (.+)/gm,'<h2>$1</h2>')
    .replace(/^# (.+)/gm,'<h1>$1</h1>')
    .replace(/\*\*(.*?)\*\*/g,'<strong>$1</strong>')
    .replace(/\*(.*?)\*/g,'<em>$1</em>')
    .replace(/`([^`]+)`/g,'<code>$1</code>')
    .replace(/^- (.+)/gm,'<li>$1</li>')
    .replace(/(<li>.*<\/li>\n?)+/g, m => '<ul>'+m+'</ul>')
    .replace(/\n/g,'<br>');
}
function boldify(s){ return s.replace(/\*\*(.*?)\*\*/g,'<strong>$1</strong>'); }

// ── Loading UX ──
const tips = [
  '💡 TIPS 운영사는 AC/VC 60+개사가 참여해요',
  '💡 2026년 창업지원사업 총 예산: 3.46조원!',
  '💡 사업계획서에 정량 수치가 있으면 합격률 2배↑',
  '💡 TAM-SAM-SOM 프레임워크로 시장 규모를 보여주세요',
  '💡 TIPS 최대 8억원 (2026년 기준)',
  '💡 고객 PoC/LOI가 있으면 심사에서 압도적 유리!',
  '💡 520x 같은 효율 수치는 강력한 차별화 포인트',
  '💡 2026년 508개 정부 창업지원사업이 운영 중',
];
const modeStages = {
  evaluate:['📄 사업계획서 읽는 중','🔍 핵심 지표 분석 중','📊 TIPS 심사기준 대조 중','🏛️ 정부사업 매칭 중','✍️ 결과 정리 중'],
  improve:['📄 사업계획서 분석 중','🔍 약점 파악 중','💡 개선안 생성 중','✍️ 결과 정리 중'],
  match:['📄 사업 내용 분석 중','🏛️ 508개 정부사업 검색 중','🎯 적합도 매칭 중','✍️ 결과 정리 중'],
  draft:['📄 아이디어 분석 중','🏛️ 지원사업 요건 확인 중','✍️ 지원서 초안 작성 중','📝 항목별 내용 채우는 중','🔍 최종 검토 중'],
  checklist:['📄 사업 요건 확인 중','✅ 체크리스트 생성 중','✍️ 결과 정리 중'],
};

function createLoading(mode) {
  const stages = modeStages[mode] || ['⏳ 처리 중'];
  const el = addMsg(`<div class="loading-inner"><div class="spinner"></div><span>${stages[0]}...</span></div>`, 'bot');
  el.classList.add('msg-loading');
  const start = Date.now();
  let stageIdx = 0, tipIdx = 0;
  const timer = setInterval(() => {
    const elapsed = Math.round((Date.now()-start)/1000);
    stageIdx++;
    const pct = Math.min(95, (stageIdx/(stages.length+2))*100);
    const content = el.querySelector('.msg-content');
    if (stageIdx < stages.length) {
      content.innerHTML = `<div class="loading-inner"><div class="spinner"></div><span>${stages[stageIdx]}...</span></div><div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div><div class="loading-elapsed">⏱ ${elapsed}초 경과</div>`;
    } else {
      const tip = tips[tipIdx++ % tips.length];
      content.innerHTML = `<div class="loading-inner"><div class="spinner"></div><span>AI가 열심히 작성 중...</span></div><div class="progress-bar"><div class="progress-fill" style="width:${Math.min(95,70+tipIdx*3)}%"></div></div><div class="loading-tip">${tip}</div><div class="loading-elapsed">⏱ ${elapsed}초 경과 — 문서 길이에 따라 수 분 소요</div>`;
    }
    messagesArea.scrollTop = messagesArea.scrollHeight;
  }, 3000);
  return { el, timer };
}

// ── XP display ──
const levelThresholds = [0,100,300,600,1000,1500,2500,5000];
function updateProfileCard(profile) {
  if (!profile) return;
  const lvl = profile.level || 1;
  const title = profile.title || '🌱 예비창업자';
  const xp = profile.xp || 0;
  const badges = profile.badges || [];
  const cur = levelThresholds[Math.min(lvl-1, levelThresholds.length-1)] || 0;
  const next = levelThresholds[Math.min(lvl, levelThresholds.length-1)] || (cur+100);
  const inLevel = xp - cur;
  const needed = next - cur;
  const pct = Math.min(100, Math.round(inLevel/needed*100));

  $('#profileTitle').textContent = title;
  $('#profileLevel').textContent = 'Lv.' + lvl;
  $('#xpFill').style.width = pct + '%';
  $('#xpText').textContent = `${inLevel} / ${needed} XP`;
  const badgesEl = $('#profileBadges');
  badgesEl.innerHTML = badges.map(b => `<span class="profile-badge" title="${b}">${b}</span>`).join('');
}

async function fetchProfile() {
  try {
    const r = await fetch(API_URL+'/v1/profile');
    const d = await r.json();
    if (d.status==='ok' && d.profile) updateProfileCard(d.profile);
  } catch(e){}
}
fetchProfile();

function buildXpHtml(data, profile) {
  if (!data.xp_gained) return '';
  const lvl = profile?.level || data.level || 1;
  const title = profile?.title || data.title || '🌱 예비창업자';
  const xp = profile?.xp || 0;
  const cur = levelThresholds[Math.min(lvl-1,levelThresholds.length-1)]||0;
  const next = levelThresholds[Math.min(lvl,levelThresholds.length-1)]||(cur+100);
  const inLevel = xp-cur, needed = next-cur;
  const pct = Math.min(100, Math.round(inLevel/needed*100));
  let html = `<div class="xp-inline"><div style="display:flex;justify-content:space-between"><span>${title} Lv.${lvl}</span><span style="color:var(--accent)">+${data.xp_gained} XP</span></div><div class="xp-bar-inline"><div class="xp-fill-inline" style="width:${pct}%"></div></div><div style="text-align:right;color:var(--text3);font-size:10px;margin-top:2px">${inLevel}/${needed} XP</div>`;
  if (data.new_badges?.length) html += `<div style="margin-top:4px;color:var(--accent2)">🏆 새 뱃지: ${data.new_badges.join(', ')}</div>`;
  html += '</div>';
  return html;
}

// ── Send message ──
let _lastRequest = {};
function retryLast() {
  if (_lastRequest.text) chatInput.value = _lastRequest.text;
  if (_lastRequest.pdf) pendingPdfBase64 = _lastRequest.pdf;
  if (_lastRequest.mode) setMode(_lastRequest.mode);
  sendMessage();
}
async function sendMessage() {
  const text = chatInput.value.trim();
  if (!text && !pendingPdfBase64 && currentMode !== 'idea') return;
  _lastRequest = { text, pdf: pendingPdfBase64, mode: currentMode };

  const displayText = pendingPdfBase64
    ? `📄 ${fileName.textContent}${text?' — '+text:''}`
    : text;
  if (displayText) addMsg(displayText, 'user');
  chatInput.value = '';
  chatInput.style.height = 'auto';
  sendBtn.disabled = true;

  // Ensure conversation id
  if (!currentConvId) {
    currentConvId = Date.now().toString(36) + Math.random().toString(36).slice(2,6);
  }

  // ── Idea mode ──
  if (currentMode === 'idea') {
    try {
      let res, data;
      if (!text || text.length < 2) {
        res = await fetch(`${API_URL}/v1/idea/list`);
        data = await res.json();
        if (data.status === 'ok') {
          const cats = data.categories || [];
          let html = `<h2>YC · a16z 아이디어 목록 (${cats.length}개)</h2><div class="idea-grid">`;
          cats.forEach(c => {
            html += `<div class="idea-card" onclick="window._raonViewIdea(${c.id})">
              <div class="ic-num">#${c.id}</div>
              <div class="ic-name">${c.name}</div>
              <div class="ic-desc">${c.subtitle||c.description||''}</div>
              <div class="ic-source">${c.source||''}</div>
            </div>`;
          });
          html += '</div><p style="color:var(--text2);font-size:13px;margin-top:8px">카드를 클릭하면 상세 설명을 볼 수 있어요!</p>';
          addMsg(html, 'bot');
        } else {
          addMsg('⚠️ '+(data.error||'목록을 불러올 수 없습니다.'), 'bot');
        }
      } else if (/^\d+$/.test(text.trim())) {
        await showIdeaDetail(text.trim());
      } else {
        const loading = createLoading('idea');
        res = await fetch(`${API_URL}/v1/idea/suggest`, {
          method:'POST', headers:{'Content-Type':'application/json'},
          body: JSON.stringify({background:text,interests:text})
        });
        data = await res.json();
        clearInterval(loading.timer); loading.el.remove();
        if (data.status === 'ok') {
          const items = data.suggestions || data.matches || [];
          let html = '<h2>💡 맞춤 아이디어 추천</h2><div class="idea-grid">';
          items.forEach((s,i) => {
            const desc = s.reason||s.why_now||s.description||s.subtitle||'';
            const sName = (s.name||'').replace(/'/g,"\\'");
            const sDesc = (s.subtitle||desc||'').replace(/'/g,"\\'").substring(0,200);
            html += `<div class="idea-card">
              <div class="ic-num">#${i+1}</div>
              <div class="ic-name">${s.name}</div>
              <div class="ic-desc">${desc}</div>
              <div class="ic-source">${s.source||''}</div>
              <div class="idea-actions">
                <button class="idea-action-btn" style="background:#FF6B35" onclick="window._raonIdeaAction('evaluate','${sName}','${sDesc}')">📊 평가</button>
                <button class="idea-action-btn" style="background:#6366f1" onclick="window._raonIdeaAction('match','${sName}','${sDesc}')">🎯 매칭</button>
                <button class="idea-action-btn" style="background:#f59e0b" onclick="window._raonIdeaAction('draft','${sName}','${sDesc}')">✍️ 초안</button>
              </div>
            </div>`;
          });
          html += '</div>';
          if (!items.length) html = '<p>매칭되는 아이디어가 없습니다. 다른 키워드로 시도해보세요!</p>';
          addMsg(html, 'bot');
        } else {
          addMsg('⚠️ '+(data.error||'추천을 불러올 수 없습니다.'), 'bot');
        }
      }
    } catch(e) {
      addMsg('⚠️ 서버에 연결할 수 없습니다. <button onclick="sendMessage()" style="margin-left:8px;padding:4px 14px;background:var(--accent);color:#fff;border:none;border-radius:8px;cursor:pointer;font-size:13px;">🔄 재시도</button>', 'bot');
    }
    sendBtn.disabled = false;
    chatInput.focus();
    saveCurrentConv();
    return;
  }

  // ── Other modes ──
  const loading = createLoading(currentMode);
  const payload = { model: 'qwen3:8b' };

  if ((currentMode === 'draft' || currentMode === 'checklist') && window._raonPendingProgram) {
    payload.program = window._raonPendingProgram;
    window._raonPendingProgram = null;
  }

  // 개선 제안 모드: 이전 평가 결과를 context로 전달
  if (currentMode === 'improve' && sessionContext.lastEvaluation) {
    payload.context = sessionContext.lastEvaluation;
  }
  // 초안 작성 모드: 이전 아이디어를 context로 전달
  if (currentMode === 'draft' && sessionContext.lastIdea) {
    payload.context = JSON.stringify(sessionContext.lastIdea);
  }

  if (pendingPdfBase64) {
    payload.pdf_base64 = pendingPdfBase64;
    if (text) payload.text = text;
    clearFile();
  } else {
    payload.text = text;
  }

  try {
    const res = await fetch(`${API_URL}/v1/${currentMode}`, {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    clearInterval(loading.timer); loading.el.remove();

    if (data.status === 'ok') {
      const result = renderMarkdown(data.result || data.response || '');
      const scoreHtml = data.score ? `<div class="score-display">📊 ${data.score}점</div>` : '';

      // Store session context
      if (currentMode === 'draft') sessionContext.lastDraft = data.result;
      if (currentMode === 'evaluate') sessionContext.lastEvaluation = data.result;

      // Fetch profile for XP
      let profile = null;
      try {
        const pr = await fetch(API_URL+'/v1/profile');
        const pd = await pr.json();
        if (pd.status==='ok') { profile = pd.profile; updateProfileCard(profile); }
      } catch(e){}

      const xpHtml = buildXpHtml(data, profile);
      const msgEl = addMsg(scoreHtml + result + xpHtml, 'bot');

      // ── 피드백 버튼 (evaluate / improve 모드만 표시) ──────────────────────
      if ((currentMode === 'evaluate' || currentMode === 'improve') && data.evaluation_id) {
        const evalId = data.evaluation_id;
        const fbBar = document.createElement('div');
        fbBar.className = 'feedback-bar';
        fbBar.innerHTML =
          '<span class="feedback-label">이 평가가 도움이 됐나요?</span>' +
          '<button class="fb-btn" data-rating="1">👍 도움됐어요</button>' +
          '<button class="fb-btn" data-rating="-1">👎 아니에요</button>';
        msgEl.querySelector('.msg-content').appendChild(fbBar);

        fbBar.querySelectorAll('.fb-btn').forEach(function(btn) {
          btn.addEventListener('click', async function() {
            const rating = parseInt(this.dataset.rating);
            // 즉시 UI 업데이트 (중복 클릭 방지)
            fbBar.querySelectorAll('.fb-btn').forEach(function(b) { b.disabled = true; });
            fbBar.innerHTML = '<span class="fb-thanks">감사합니다! 🙏</span>';
            try {
              await fetch((API_URL || '') + '/v1/feedback', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({evaluation_id: evalId, rating: rating})
              });
            } catch(e) { /* UI는 이미 업데이트됨 — 무시 */ }
          });
        });
      }
    } else {
      addMsg(`⚠️ ${data.error||'오류가 발생했습니다.'}`, 'bot');
    }
  } catch(e) {
    clearInterval(loading.timer); loading.el.remove();
    addMsg('⚠️ 서버에 연결할 수 없습니다. <button onclick="sendMessage()" style="margin-left:8px;padding:4px 14px;background:var(--accent);color:#fff;border:none;border-radius:8px;cursor:pointer;font-size:13px;">🔄 재시도</button>', 'bot');
  }
  sendBtn.disabled = false;
  chatInput.focus();
  saveCurrentConv();
}

// ── Idea detail ──
async function showIdeaDetail(id) {
  try {
    const res = await fetch(`${API_URL}/v1/idea/detail/${id}`);
    const data = await res.json();
    if (data.status === 'ok') {
      const d = data.category || data.detail || data;
      sessionContext.lastIdea = d;
      const ideaName = (d.name||'').replace(/'/g,"\\'");
      const ideaDesc = (d.description||d.subtitle||'').replace(/'/g,"\\'").substring(0,200);
      let html = `<h2>🚀 [${d.id||id}] ${d.name||''}</h2>`;
      if (d.subtitle) html += `<p style="color:var(--text2);margin-bottom:12px">${d.subtitle}</p>`;
      if (d.description) html += `<h3>📋 설명</h3><p>${d.description.replace(/\n/g,'<br>')}</p>`;
      if (d.why_now) html += `<h3>⏰ 왜 지금</h3><p>${d.why_now.replace(/\n/g,'<br>')}</p>`;
      if (d.founder_profile) html += `<h3>👤 적합한 창업자</h3><p>${d.founder_profile}</p>`;
      if (d.korea_market) html += `<h3>🇰🇷 한국 시장</h3><p>${d.korea_market.replace(/\n/g,'<br>')}</p>`;
      html += `<div class="idea-actions" style="margin-top:16px">
        <button class="idea-action-btn" style="background:#FF6B35" onclick="window._raonIdeaAction('evaluate','${ideaName}','${ideaDesc}')">📊 이걸로 평가받기</button>
        <button class="idea-action-btn" style="background:#10b981" onclick="window._raonIdeaAction('improve','${ideaName}','${ideaDesc}')">💡 사업계획서 개선</button>
        <button class="idea-action-btn" style="background:#6366f1" onclick="window._raonIdeaAction('match','${ideaName}','${ideaDesc}')">🎯 정부사업 매칭</button>
        <button class="idea-action-btn" style="background:#f59e0b" onclick="window._raonIdeaAction('draft','${ideaName}','${ideaDesc}')">✍️ 지원서 초안</button>
      </div>`;
      addMsg(html, 'bot');
    } else {
      addMsg('⚠️ '+(data.error||'상세 정보를 불러올 수 없습니다.'), 'bot');
    }
  } catch(e) {
    addMsg('⚠️ 서버에 연결할 수 없습니다. <button onclick="sendMessage()" style="margin-left:8px;padding:4px 14px;background:var(--accent);color:#fff;border:none;border-radius:8px;cursor:pointer;font-size:13px;">🔄 재시도</button>', 'bot');
  }
}

window._raonViewIdea = id => showIdeaDetail(id);

// ── Idea → mode action ──
window._raonIdeaAction = function(mode, name, desc) {
  setMode(mode);
  if (mode === 'draft' || mode === 'checklist') window._raonPendingProgram = name;
  const prompt = '[아이디어: '+name+'] '+desc;
  chatInput.value = prompt;
  sendMessage();
};

// ── Conversation history ──
function saveCurrentConv() {
  if (!currentConvId) return;
  const msgs = [];
  messagesInner.querySelectorAll('.msg').forEach(m => {
    if (m.classList.contains('msg-loading') || m === welcomeScreen) return;
    msgs.push({ type: m.classList.contains('msg-user')?'user':'bot', html: m.querySelector('.msg-content')?.innerHTML || '' });
  });
  if (msgs.length === 0) return;
  const firstUserMsg = msgs.find(m => m.type === 'user');
  const title = firstUserMsg ? firstUserMsg.html.replace(/<[^>]*>/g,'').substring(0,40) : '새 대화';
  conversations[currentConvId] = { title, mode: currentMode, msgs, ts: Date.now() };
  // Keep max 30
  const keys = Object.keys(conversations).sort((a,b) => conversations[b].ts - conversations[a].ts);
  if (keys.length > 30) { keys.slice(30).forEach(k => delete conversations[k]); }
  localStorage.setItem('raon_convs', JSON.stringify(conversations));
  renderHistory();
}

function renderHistory() {
  const keys = Object.keys(conversations).sort((a,b) => conversations[b].ts - conversations[a].ts);
  if (!keys.length) { historyList.innerHTML = '<div class="history-empty">아직 대화 기록이 없습니다</div>'; return; }
  historyList.innerHTML = keys.map(k => {
    const c = conversations[k];
    const icon = MODE_NAMES[c.mode]?.split(' ')[0] || '💬';
    return `<div class="history-item" data-id="${k}">
      <span class="hi-icon">${icon}</span>
      <span class="hi-text">${c.title}</span>
      <button class="hi-del" data-del="${k}" title="삭제">✕</button>
    </div>`;
  }).join('');
  historyList.querySelectorAll('.history-item').forEach(item => {
    item.addEventListener('click', e => {
      if (e.target.dataset.del) {
        delete conversations[e.target.dataset.del];
        localStorage.setItem('raon_convs', JSON.stringify(conversations));
        renderHistory();
        return;
      }
      loadConversation(item.dataset.id);
    });
  });
}

function loadConversation(id) {
  const conv = conversations[id];
  if (!conv) return;
  currentConvId = id;
  setMode(conv.mode);
  messagesInner.innerHTML = '';
  welcomeScreen.style.display = 'none';
  conv.msgs.forEach(m => addMsg(m.html, m.type));
  if (window.innerWidth <= 768) toggleSidebar(false);
}

renderHistory();

})();
</script>
</body>
</html>
```

### widget/raon-chat.js

```javascript
/**
 * Raon Chat Widget — Embeddable JS
 * 
 * Usage: <script src="https://your-domain/raon-chat.js" data-api="https://api.k-startup.ai"></script>
 * 
 * Options (data attributes on script tag):
 *   data-api     — API base URL (default: http://localhost:8400)
 *   data-title   — Widget title (default: 라온 AI 비서)
 *   data-model   — LLM model (default: qwen3:8b)
 */
(function() {
  'use strict';
  if (document.getElementById('raon-chat-widget')) return; // prevent double init

  const scriptTag = document.currentScript;
  const API_URL = (scriptTag && scriptTag.dataset.api) || 'http://localhost:8400';
  const TITLE = (scriptTag && scriptTag.dataset.title) || '라온 AI 비서';
  const MODEL = (scriptTag && scriptTag.dataset.model) || 'qwen3:8b';

  const container = document.createElement('div');
  container.id = 'raon-chat-widget';
  document.body.appendChild(container);

  const style = document.createElement('style');
  style.textContent = `
    #raon-chat-toggle{position:fixed;bottom:24px;right:24px;z-index:10000;width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#FF6B35,#F7C948);border:none;cursor:pointer;box-shadow:0 4px 12px rgba(0,0,0,.2);font-size:24px;color:#fff;transition:transform .2s}
    #raon-chat-toggle:hover{transform:scale(1.1)}
    #raon-chat-panel{position:fixed;bottom:92px;right:24px;z-index:10000;width:380px;max-height:520px;background:#fff;border-radius:16px;box-shadow:0 8px 32px rgba(0,0,0,.15);display:none;flex-direction:column;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,sans-serif}
    #raon-chat-panel.open{display:flex}
    .raon-header{background:linear-gradient(135deg,#FF6B35,#F7C948);color:#fff;padding:16px 20px;font-size:16px;font-weight:600;display:flex;justify-content:space-between;align-items:center}
    .raon-header button{background:none;border:none;color:#fff;font-size:20px;cursor:pointer;padding:0}
    .raon-messages{flex:1;overflow-y:auto;padding:16px;min-height:300px;max-height:360px}
    .raon-msg{margin-bottom:12px;max-width:85%;padding:10px 14px;border-radius:12px;font-size:14px;line-height:1.5;word-break:break-word}
    .raon-msg.bot{background:#f0f0f0;color:#333;border-bottom-left-radius:4px}
    .raon-msg.user{background:#FF6B35;color:#fff;margin-left:auto;border-bottom-right-radius:4px}
    .raon-msg.loading{color:#999;font-style:italic}
    .raon-input-area{display:flex;border-top:1px solid #eee;padding:12px;gap:8px;align-items:center}
    .raon-input-area input[type="text"]{flex:1;border:1px solid #ddd;border-radius:8px;padding:10px 14px;font-size:14px;outline:none}
    .raon-input-area input[type="text"]:focus{border-color:#FF6B35}
    .raon-input-area button{background:#FF6B35;color:#fff;border:none;border-radius:8px;padding:10px 16px;font-size:14px;cursor:pointer;font-weight:600}
    .raon-input-area button:disabled{opacity:.5;cursor:not-allowed}
    .raon-pdf-btn{background:none!important;color:#999!important;border:none!important;font-size:20px!important;padding:8px!important;cursor:pointer;border-radius:8px!important;transition:color .2s}
    .raon-pdf-btn:hover{color:#FF6B35!important}
    .raon-pdf-btn.has-file{color:#FF6B35!important}
    .raon-file-badge{font-size:11px;color:#FF6B35;padding:2px 8px;background:#FFF3ED;border-radius:8px;display:none;align-items:center;gap:4px}
    .raon-file-badge.visible{display:flex}
    .raon-file-badge button{background:none!important;border:none!important;color:#999!important;font-size:14px!important;padding:0!important;cursor:pointer}
    .raon-mode-selector{display:flex;gap:6px;padding:8px 16px;background:#fafafa;border-bottom:1px solid #eee;overflow-x:auto}
    .raon-mode-btn{background:#eee;border:none;border-radius:16px;padding:4px 12px;font-size:12px;cursor:pointer;white-space:nowrap;color:#555}
    .raon-mode-btn.active{background:#FF6B35;color:#fff}
    @media(max-width:480px){#raon-chat-panel{width:calc(100vw - 32px);right:16px;bottom:88px}}
  `;
  document.head.appendChild(style);

  container.innerHTML = `
    <button id="raon-chat-toggle">🌅</button>
    <div id="raon-chat-panel">
      <div class="raon-header"><span>${TITLE}</span><button id="raon-close">✕</button></div>
      <div class="raon-mode-selector">
        <button class="raon-mode-btn active" data-mode="evaluate">📊 평가</button>
        <button class="raon-mode-btn" data-mode="improve">💡 개선</button>
        <button class="raon-mode-btn" data-mode="match">🎯 매칭</button>
        <button class="raon-mode-btn" data-mode="checklist">✅ 체크리스트</button>
      </div>
      <div class="raon-messages" id="raon-messages"><div class="raon-msg bot">안녕하세요! 라온입니다 🌅<br>사업계획서를 붙여넣거나 PDF를 첨부해주세요.</div></div>
      <div class="raon-file-badge" id="raon-file-badge"><span id="raon-file-name"></span><button id="raon-file-clear">✕</button></div>
      <div class="raon-input-area">
        <input type="file" id="raon-file-input" accept=".pdf" style="display:none"/>
        <button class="raon-pdf-btn" id="raon-pdf-btn" title="PDF 업로드">📎</button>
        <input type="text" id="raon-input" placeholder="사업 아이디어를 입력하세요..."/>
        <button id="raon-send">전송</button>
      </div>
    </div>`;

  let mode = 'evaluate';
  let pendingPdfBase64 = null;
  const panel = document.getElementById('raon-chat-panel');
  const msgs = document.getElementById('raon-messages');
  const inp = document.getElementById('raon-input');
  const sendBtn = document.getElementById('raon-send');
  const fileInput = document.getElementById('raon-file-input');
  const pdfBtn = document.getElementById('raon-pdf-btn');
  const fileBadge = document.getElementById('raon-file-badge');
  const fileNameEl = document.getElementById('raon-file-name');
  const fileClear = document.getElementById('raon-file-clear');

  document.getElementById('raon-chat-toggle').onclick = () => panel.classList.toggle('open');
  document.getElementById('raon-close').onclick = () => panel.classList.remove('open');
  document.querySelectorAll('.raon-mode-btn').forEach(b => b.onclick = () => {
    document.querySelectorAll('.raon-mode-btn').forEach(x => x.classList.remove('active'));
    b.classList.add('active'); mode = b.dataset.mode;
  });

  pdfBtn.onclick = () => fileInput.click();
  fileInput.onchange = () => {
    const file = fileInput.files[0];
    if (!file) return;
    if (file.size > 10 * 1024 * 1024) {
      addMsg('⚠️ 파일이 너무 큽니다 (최대 10MB)', 'bot');
      fileInput.value = ''; return;
    }
    const reader = new FileReader();
    reader.onload = () => {
      pendingPdfBase64 = reader.result.split(',')[1];
      fileNameEl.textContent = file.name;
      fileBadge.classList.add('visible');
      pdfBtn.classList.add('has-file');
    };
    reader.readAsDataURL(file);
  };
  fileClear.onclick = () => {
    pendingPdfBase64 = null; fileInput.value = '';
    fileBadge.classList.remove('visible');
    pdfBtn.classList.remove('has-file');
  };

  function addMsg(html, cls) {
    const d = document.createElement('div'); d.className = 'raon-msg ' + cls;
    d.innerHTML = html; msgs.appendChild(d); msgs.scrollTop = msgs.scrollHeight; return d;
  }

  async function send() {
    const t = inp.value.trim();
    if (!t && !pendingPdfBase64) return;

    const displayText = pendingPdfBase64
      ? '📄 ' + fileNameEl.textContent + (t ? ' — ' + t : '')
      : t;
    addMsg(displayText, 'user'); inp.value = ''; sendBtn.disabled = true;
    const ld = addMsg('분석 중...', 'bot loading');

    const payload = { model: MODEL };
    if (pendingPdfBase64) {
      payload.pdf_base64 = pendingPdfBase64;
      if (t) payload.text = t;
      pendingPdfBase64 = null; fileInput.value = '';
      fileBadge.classList.remove('visible');
      pdfBtn.classList.remove('has-file');
    } else {
      payload.text = t;
    }

    try {
      const r = await fetch(API_URL + '/v1/' + mode, {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify(payload)
      });
      const d = await r.json(); ld.remove();
      if (d.status === 'ok') {
        const res = (d.result||d.response||'').replace(/\n/g,'<br>').replace(/\*\*(.*?)\*\*/g,'<strong>$1</strong>');
        addMsg((d.score ? '<div style="font-size:20px;margin-bottom:8px">📊 '+d.score+'점</div>' : '') + res, 'bot');
      } else addMsg('⚠️ ' + (d.error||'오류'), 'bot');
    } catch(e) { ld.remove(); addMsg('⚠️ 서버 연결 실패', 'bot'); }
    sendBtn.disabled = false; inp.focus();
  }

  sendBtn.onclick = send;
  inp.onkeydown = e => { if (e.key === 'Enter') send(); };
})();
```

