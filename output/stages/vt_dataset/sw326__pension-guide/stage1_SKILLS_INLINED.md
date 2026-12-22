---
name: pension-guide
description: '연금/노후설계 스킬. 9개 인텐트 라우팅(National Pension~Beginner Guide), 국민연금 예상 수령액 계산 + IRP/연금저축 절세 비교 + 노후 자금 역산 시뮬레이터. 트리거: "국민연금", "예상 수령액", "연금저축", "IRP", "퇴직금", "노후 준비", "은퇴 계획", "기초연금", "FIRE", "Pension Guide"'
version: 1.0.0
author: chumjibot
created: 2026-02-22
tags: [pension, 연금, 노후, IRP, 연금저축, 퇴직금, 기초연금, 은퇴]
connectors: [~~finance, ~~search, ~~notify, ~~docs, ~~law]
---

# 🏦 Pension Guide (연금/노후설계) 스킬

연금·노후 질문을 9개 인텐트로 분류하고, 국민연금 계산 + IRP/연금저축 비교 + 노후 시뮬레이션으로 리포트를 생성한다.

## 인텐트 라우터

| # | 인텐트 | 사용자 표현 예시 | 기본 산출물 |
|---|--------|-----------------|------------|
| 1 | Pension Estimate | "국민연금 얼마 받아?" | 예상 수령액 계산 Flash |
| 2 | Pension Guide | "국민연금 납부 방법" | 가입·납부·크레딧 안내 |
| 3 | IRP vs Savings | "IRP가 나아? 연금저축이 나아?" | 절세 효과 비교 Flash |
| 4 | Retirement Sim | "노후에 얼마 필요해?" | 필요 자금 역산 시뮬레이터 |
| 5 | Severance Pay | "퇴직금 얼마야?" | 퇴직금 계산 Flash |
| 6 | Basic Pension | "기초연금 얼마 받아?" | 수급 조건 + 금액 안내 |
| 7 | FIRE | "조기 은퇴 가능해?" | FIRE 전략 + 필요 자산 계산 |
| 8 | Retirement Portfolio | "은퇴 포트폴리오 짜줘" | finance-portfolio-counseling 연계 |
| 9 | Beginner Guide | "연금 처음인데" | 한국 연금 체계 입문 |

상세: [`references/intent_router.md`](references/intent_router.md)

## 연계 스킬

| 스킬 | 연계 인텐트 |
|------|-----------|
| `finance-portfolio-counseling` | Retirement Portfolio — 은퇴 포트폴리오 |
| `yahoo-finance-cli` | ETF/연금펀드 수익률 조회 |
| `welfare-guide` | Basic Pension — 기초연금 상세 |
| `tax-guide` | IRP/연금저축 세액공제 상세 |

## 출력 구조

- **Flash Layer**: 항상 출력
- **Deep-Dive Layer**: 명시 요청 시, 또는 Retirement Sim / IRP vs Savings / FIRE 인텐트

상세: [`references/output_templates.md`](references/output_templates.md)

## ⚠️ 면책

본 내용은 정보 제공 목적이며, 투자·재무 조언이 아닙니다.
국민연금 정확한 예상액은 국민연금공단(www.nps.or.kr) 또는 내연금(csa.nps.or.kr)에서 확인하세요.

## [Additional Markdown]

### playbook.md

# 연금/노후 플레이북

> 공통 Phase 구조: [`../common/playbook_base.md`](../common/playbook_base.md)

---

## Phase 1: 인텐트 분류 & 파라미터 확인

1. 사용자 요청을 [`references/intent_router.md`](references/intent_router.md)로 분류
2. **핵심 파라미터**:
   - **Pension Estimate**: 나이 + 평균 소득 (없으면 평균임금 350만원 기본값)
   - **Retirement Sim / FIRE**: 목표 월 생활비 또는 목표 은퇴 나이
   - **Severance Pay**: 근속 연수 + 최근 3개월 평균 임금
3. 파라미터 부족 시:
   ```
   예: "현재 나이와 국민연금 가입 기간(대략이라도)을 알려주시면 계산해드릴게요"
   예: "은퇴 후 월 생활비 목표가 얼마인지 알려주시면 필요 자산을 계산해드릴게요"
   ```

---

## Phase 2: 데이터 수집

### 2-1. 국민연금 예상액 → 내장 계산식 (API 보조)
내장 계산식으로 즉시 계산. API는 가입 이력 상세 조회 시 활용.
```bash
# 키 활성화 후 사용
# bash skills/pension-guide/scripts/nps_query.sh "[주민번호 앞자리]"
```

### 2-2. 연금펀드/ETF 수익률 → yahoo-finance 연계
```bash
~/.npm-global/bin/yf quote 069500.KS  # KODEX 200 (연금펀드 벤치마크)
~/.npm-global/bin/yf quote 360750.KS  # TIGER 미국S&P500
```

### 2-3. 최신 세제 정보 → 웹 검색
```
web_search: "IRP 연금저축 세액공제 한도 2025"
web_search: "국민연금 소득대체율 2025"
```

---

## Phase 3: 핵심 계산식

### 국민연금 예상 수령액 계산 (간이식)
```
기본연금액 = 1.485 × (A + B) × (1 + 0.05n/12)

A = 전체 가입자 최근 3년 평균 소득 (2025년 기준: 약 286만원)
B = 본인 가입 기간 전체 평균 소득
n = 20년 초과 가입 월수

※ 20년 납부 기준 소득대체율 약 40%
※ 40년 납부 기준 소득대체율 약 40%(법정) → 실질 약 50%
```

**간편 추정 (20년 납부, 월 소득 X만원)**
| 평균 소득 | 20년 납부 | 30년 납부 | 40년 납부 |
|---------|---------|---------|---------|
| 200만원 | 약 40만원 | 약 55만원 | 약 70만원 |
| 300만원 | 약 55만원 | 약 75만원 | 약 95만원 |
| 400만원 | 약 70만원 | 약 95만원 | 약 120만원 |
| 500만원 | 약 80만원 | 약 110만원 | 약 140만원 |

### 퇴직금 계산 (근로자퇴직급여보장법)
```
퇴직금 = 평균임금 × 30일 × (근속연수)

평균임금 = 퇴직 전 3개월 총 급여 / 해당 기간 일수
※ 1년 미만이면 비례 계산
```

**퇴직소득세 (2025년 기준)**
| 근속 연수 | 공제액 |
|---------|------|
| 5년 이하 | 근속연수 × 30만원 |
| 10년 이하 | 150만원 + (근속연수 - 5) × 50만원 |
| 20년 이하 | 400만원 + (근속연수 - 10) × 80만원 |
| 20년 초과 | 1,200만원 + (근속연수 - 20) × 120만원 |

### FIRE 계산 (4% / 3.5% 룰)
```
필요 자산 = 연간 생활비 × 25  (4% 룰)
필요 자산 = 연간 생활비 × 28.6  (3.5% 룰, 한국 권장)

달성 기간 = log(목표자산 / 현재자산) / log(1 + 연수익률)
```

### 기초연금 수급 조건 (2025년)
- 만 65세 이상
- 소득인정액 기준 이하 (단독: 약 213만원/월, 부부: 약 340만원/월)
- 급여액: 최대 월 33만 4,810원 (단독, 2025년)
- 국민연금 수령액에 따라 감액 가능

### IRP/연금저축 세액공제 한도 (2025년)
| 소득 구간 | 공제율 | IRP+연금저축 한도 | 최대 공제액 |
|---------|------|--------------|---------|
| 5,500만원 이하 | 16.5% | 900만원 | 148.5만원 |
| 5,500만원 초과 | 13.2% | 900만원 | 118.8만원 |

---

## Phase 4: 출력

[`references/output_templates.md`](references/output_templates.md) 적용.

**Retirement Portfolio 인텐트**: finance-portfolio-counseling 스킬 위임
```
→ "은퇴 포트폴리오는 finance-portfolio-counseling 스킬이 전문이에요.
   나이와 은퇴까지 남은 기간을 알려주시면 맞춤 포트폴리오를 짜드릴게요!"
```

### 면책 문구 (모든 응답 필수)
> ⚠️ 본 내용은 정보 제공 목적이며, 투자·재무 조언이 아닙니다.
> 국민연금 정확한 예상액은 [내연금](https://csa.nps.or.kr)에서 확인하세요.

### references/intent_router.md

# 인텐트 라우터 (9개 모드)

> 공통 분류 규칙: [`../../common/intent_router_base.md`](../../common/intent_router_base.md)

## 분류 규칙
사용자 요청을 아래 9개 인텐트 중 하나로 분류한다.
복합 요청은 주 인텐트 + 보조 인텐트로 처리한다.
파라미터 부족 시 1회 질문, 추측 가능하면 추측 후 명시.

---

## 인텐트 목록

### 1. Pension Estimate (국민연금 예상 수령액)
- **표현:** "국민연금 얼마 받아?", "예상 수령액 계산해줘", "연금 얼마나 나와?"
- **산출물:** 가입 기간/소득 기반 예상 수령액 (내장 계산식 + API)
- **최소 데이터:** 현재 나이 또는 가입 기간
- **깊이:** Flash only
- **처리:** 내장 계산식 우선 → 국민연금 API 보조

### 2. Pension Guide (국민연금 제도)
- **표현:** "국민연금 어떻게 가입해?", "추납 하면 유리해?", "반납이 뭐야?", "크레딧 제도"
- **산출물:** 가입·납부·크레딧·특수 제도 안내
- **최소 데이터:** 없음 (상황 파악 후 맞춤)
- **깊이:** Flash + Deep-Dive 요청 시

### 3. IRP vs Savings (세액공제 연금 비교)
- **표현:** "IRP가 나아? 연금저축이 나아?", "세액공제 연금 추천", "DC형 어떻게 해?"
- **산출물:** IRP vs 연금저축 절세 효과 비교 + 상황별 추천
- **최소 데이터:** 없음 (소득 수준 있으면 세액공제율 정확하게)
- **깊이:** Flash + Deep-Dive 요청 시
- **연계:** tax-guide 스킬 (세액공제 상세)

### 4. Retirement Sim (노후 자금 시뮬레이터)
- **표현:** "노후에 얼마 필요해?", "은퇴하려면 얼마 모아야 해?", "노후 준비 됐어?"
- **산출물:** 월 생활비 기반 필요 자산 역산 + 현재 준비 현황 갭 분석
- **최소 데이터:** 희망 은퇴 나이 또는 목표 월 생활비
- **깊이:** Flash + Deep-Dive 요청 시

### 5. Severance Pay (퇴직금)
- **표현:** "퇴직금 얼마야?", "퇴직금 계산해줘", "중간정산 해도 돼?", "DC형 퇴직금"
- **산출물:** 퇴직금 계산 + 수령 방식 + 세금(퇴직소득세)
- **최소 데이터:** 근속 연수, 최근 3개월 평균 임금(선택)
- **깊이:** Flash + Deep-Dive 요청 시

### 6. Basic Pension (기초연금)
- **표현:** "기초연금 얼마야?", "기초연금 대상이야?", "노인연금"
- **산출물:** 수급 조건 + 급여액 + 신청 방법
- **최소 데이터:** 없음 (나이 있으면 대상 여부 확인)
- **깊이:** Flash only
- **연계:** welfare-guide 스킬 (노인 복지 상세)

### 7. FIRE (조기 은퇴)
- **표현:** "조기 은퇴 하고 싶어", "FIRE족 되려면?", "몇억 있으면 은퇴해?", "파이어 계산"
- **산출물:** 4% 룰 기반 필요 자산 + 달성 기간 시뮬레이션
- **최소 데이터:** 월 생활비 또는 목표 은퇴 나이
- **깊이:** Flash + Deep-Dive 요청 시

### 8. Retirement Portfolio (은퇴 포트폴리오)
- **표현:** "은퇴 포트폴리오 짜줘", "노후 자산배분", "TDF 뭐가 좋아?", "연금 투자"
- **산출물:** finance-portfolio-counseling 스킬로 위임 (은퇴 계획 인텐트)
- **최소 데이터:** 나이, 은퇴까지 남은 기간
- **깊이:** finance-portfolio-counseling 스킬 참조

### 9. Beginner Guide (입문)
- **표현:** "연금 처음인데", "국민연금 vs 사적연금", "연금 종류 알려줘"
- **산출물:** 한국 연금 3층 체계 입문 Flash (초보자 모드 강제)
- **최소 데이터:** 없음
- **깊이:** Flash only

---

## 공통 인텐트

### 🔰 Beginner Mode 자동 전환
키워드: "쉽게", "처음인데", "어려워"

### ❓ Scope Out
연금 외 → 관련 스킬 안내
예: "주식 투자" → finance-portfolio-counseling
예: "기초연금 신청 서류" → welfare-guide
예: "퇴직 후 건강보험" → health-guide

### references/output_templates.md

# 출력 템플릿

> 공통 Flash/Deep-Dive 구조: [`../../common/output_templates_base.md`](../../common/output_templates_base.md)

---

## Pension Estimate Flash

```markdown
### 🏦 국민연금 예상 수령액 추정 (내장 계산식 기준)

**입력 조건**
| 항목 | 값 |
|------|-----|
| 현재 나이 | XX세 |
| 가입 기간 | XX년 (추정) |
| 평균 소득 | 약 XXX만원/월 |
| 수령 시작 나이 | 63세 (1969년생↑) |

**예상 수령액 (추정)**
| 시나리오 | 월 수령액 |
|---------|---------|
| 최소 (가입 10년) | 약 XX만원 |
| 현재 추세 유지 | 약 XX만원 |
| 최대 (40년 납부) | 약 XX만원 |

📌 정확한 금액: [내연금](https://csa.nps.or.kr) → 로그인 → 예상연금 조회
⚠️ 추정치입니다. 실제 수령액은 가입 이력에 따라 다릅니다.
```

---

## IRP vs Savings Flash

```markdown
### 🏦 IRP vs 연금저축 절세 비교 (2025년 기준)

| 항목 | IRP | 연금저축 |
|------|-----|---------|
| 연간 납입 한도 | 1,800만원 | 1,800만원 |
| 세액공제 한도 | 900만원 | 600만원 |
| 세액공제율 (5,500만↓) | 16.5% | 16.5% |
| 세액공제율 (5,500만↑) | 13.2% | 13.2% |
| 최대 절세액 | 148.5만원/년 | 99만원/년 |
| 중도 인출 | 불가 (퇴직·사망 등 제한적) | 가능 (단, 세금 환수) |
| 운용 상품 | 예금·펀드·ETF·리츠 | 펀드·보험·신탁 |

**추천 전략**
- 연 600만원까지: 연금저축 우선 (인출 유연)
- 600~900만원: IRP 추가 (절세 극대화)
- 900만원↑: ISA 추가 고려

💡 세액공제율 16.5% 기준: IRP+연금저축 합산 900만원 납입 시 연 148.5만원 환급
```

---

## Retirement Sim Flash

```markdown
### 🏦 노후 자금 시뮬레이터

**입력 조건**
- 목표 은퇴 나이: XX세
- 기대 수명: 85~90세 (기준)
- 목표 월 생활비: XX만원
- 현재 나이: XX세 → 은퇴까지 XX년

**필요 총 자산**
| 항목 | 금액 |
|------|------|
| 은퇴 후 필요 기간 | XX년 |
| 목표 생활비 (총액) | XX억원 |
| 국민연금 예상 차감 | -XX억원 |
| **순 필요 자산** | **XX억원** |

**현재 준비 현황**
| 준비 | 예상 금액 |
|------|---------|
| 국민연금 (추정) | 월 XX만원 |
| IRP/연금저축 (현재 잔액↑) | — |
| 갭 | 월 XX만원 부족 |

**갭 메우는 방법**
- 매월 XX만원 추가 저축 시 X년 후 달성
- IRP+연금저축 최대 납입 시: 연 148.5만원 절세 + 복리 효과
```

---

## FIRE Flash

```markdown
### 🏦 FIRE 계산 — 조기 은퇴 가능 시점

**4% 룰 기반 필요 자산**
- 목표 월 생활비: XX만원
- 연간 생활비: XX만원
- **필요 총 자산 = 연간 생활비 × 25 = XX억원**

**현재 자산 기반 시뮬레이션**
| 저축률 | 달성까지 |
|--------|--------|
| 월 XXX만원 저축 (수익률 5%) | 약 XX년 |
| 월 XXX만원 저축 (수익률 7%) | 약 XX년 |

**주의사항**
- 국민연금: FIRE 후 임의가입 계속 권장 (수령 나이까지)
- 건강보험: 직장 탈퇴 시 지역가입자 전환 → 보험료 증가
- 인플레이션: 실제 인출액은 매년 소폭 증가 필요

⚠️ 4% 룰은 미국 시장 30년 데이터 기반 — 한국 적용 시 보수적으로 3~3.5% 권장
```

---

## 연금 3층 체계 (초보자 모드)

```markdown
### 🏦 한국 연금 3층 체계

| 층 | 종류 | 운영 주체 | 특징 |
|----|------|---------|------|
| 1층 | 국민연금 | 국가 | 소득의 9% 납부 → 평생 수령 |
| 2층 | 퇴직연금(IRP/DC/DB) | 회사+개인 | 퇴직금을 연금으로 운용 |
| 3층 | 연금저축·개인연금 | 개인 | 자발적 추가 저축 + 세액공제 |

→ 3층이 모두 있어야 든든한 노후!
국민연금만으로는 노후 생활비의 40~50%만 커버
```

### references/source_tiers.md

# 출처 신뢰도 티어

> 공통 Tier 구조 + 인용 형식: [`../../common/source_tiers_base.md`](../../common/source_tiers_base.md)

## Tier 1 — 최고 신뢰도 (공식)
- **국민연금공단** (nps.or.kr) / **내연금** (csa.nps.or.kr) — 국민연금 공식 정보
- **금융감독원** (fss.or.kr) — IRP·퇴직연금 규정
- **고용노동부** (moel.go.kr) — 퇴직급여보장법
- **법제처** (law.go.kr) — 국민연금법, 근로자퇴직급여보장법
- **기획재정부** — IRP·연금저축 세제 혜택 기준

## Tier 2 — 높은 신뢰도
- **금융투자협회** (kofia.or.kr) — TDF·연금펀드 정보
- **미래에셋투자와연금센터** — 연금 투자 리서치
- **한국경제** / **매일경제** 연금 섹션

## Tier 3 — 보강용
- 각 금융사(삼성증권·미래에셋·한투증권 등) 연금 가이드

## 금지 출처
- 개인 블로그·유튜브 재테크 채널 → 인용 금지
- 금융상품 광고성 콘텐츠 → 인용 금지

## 인용 형식
```markdown
# 계산 결과
(내장 계산식: 소득대체율 X%, 가입기간 Y년 기준 추정)
(4% 룰 기반 추정치 — 실제와 차이 있을 수 있음)

# 공식 출처
[국민연금공단](https://www.nps.or.kr)
[내연금 조회](https://csa.nps.or.kr)

# 추정
"추정치" 명시 필수 + 정확한 확인 경로 안내
```

### scripts/README.md

# 스크립트 디렉토리

## 결론: API 불필요, 내장 계산식으로 충분

| 방식 | 설명 |
|------|------|
| **내장 계산식** | 소득 × 가입기간 기반 즉시 추정 (playbook.md 참조) |
| **내연금 연계** | 정확한 개인 조회는 csa.nps.or.kr 링크 안내 |
| 연령별 평균 데이터 | `data.go.kr/15005710` — 필요 시 활용신청 가능 |

## 개인 예상 수령액 API가 없는 이유
국민연금 개인 데이터는 공인인증서/카카오페이 로그인 필요
→ 공개 REST API로 조회 불가 (프라이버시 보호)

*by 🦞 | CHM-239*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sw326",
  "slug": "pension-guide",
  "displayName": "한국 연금/노후 설계",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771769886846,
    "commit": "https://github.com/openclaw/skills/commit/5d4ff15be1e907ff757187956d86c6bcb59b4d66"
  },
  "history": []
}
```

### domain_config.yaml

```yaml
domain:
  name: "연금/노후"
  emoji: "🏦"
  disclaimer: |
    ⚠️ 본 내용은 정보 제공 목적이며, 투자·재무 조언이 아닙니다.
    국민연금 정확한 예상액은 내연금(csa.nps.or.kr)에서 확인하세요.
  beginner_alias:
    - "처음인데"
    - "모르겠어"
    - "쉽게"
    - "기초"
    - "초보"
    - "어려워"

intents:
  - id: pension_estimate
    label: "Pension Estimate"
    triggers: ["국민연금 얼마 받아?", "예상 수령액", "연금 얼마?", "국민연금 계산"]
    output: "가입 기간/소득 기반 예상 수령액 계산 Flash"
    min_data: ["현재 나이 또는 가입 기간", "평균 소득(선택)"]
    depth: flash

  - id: pension_guide
    label: "Pension Guide"
    triggers: ["국민연금 납부", "국민연금 가입", "추납", "반납", "크레딧", "임의가입"]
    output: "가입·납부·크레딧·예외 제도 안내"
    min_data: []
    depth: both

  - id: irp_vs_savings
    label: "IRP vs Savings"
    triggers: ["IRP", "연금저축", "퇴직연금", "세액공제 연금", "DC형 DB형", "절세 연금"]
    output: "IRP vs 연금저축 절세 효과 비교 + 추천 전략"
    min_data: ["소득 수준(선택)"]
    depth: both

  - id: retirement_sim
    label: "Retirement Sim"
    triggers: ["노후 자금", "은퇴하려면 얼마?", "노후 준비", "은퇴 자금 계산", "몇 살에 은퇴?"]
    output: "목표 생활비 기반 필요 자산 역산 + 현재 준비 현황 비교"
    min_data: ["희망 은퇴 나이 또는 월 생활비"]
    depth: both

  - id: severance_pay
    label: "Severance Pay"
    triggers: ["퇴직금", "퇴직급여", "퇴직금 계산", "중간정산", "DC형 퇴직금"]
    output: "퇴직금 계산 + 수령 방법 + 세금 Flash"
    min_data: ["근속 연수", "평균 임금(선택)"]
    depth: both

  - id: basic_pension
    label: "Basic Pension"
    triggers: ["기초연금", "노인연금", "기초연금 얼마?", "기초연금 대상"]
    output: "수급 조건 + 금액 + 신청 방법 Flash"
    min_data: ["나이(선택)"]
    depth: flash

  - id: fire
    label: "FIRE"
    triggers: ["조기 은퇴", "FIRE", "파이어족", "은퇴 일찍 하고 싶어", "몇억 있으면 은퇴해?"]
    output: "FIRE 계산 (4% 룰 기반) + 필요 자산 + 전략"
    min_data: ["월 생활비 또는 목표 나이"]
    depth: both

  - id: retirement_portfolio
    label: "Retirement Portfolio"
    triggers: ["은퇴 포트폴리오", "노후 투자", "연금 자산배분", "TDF"]
    output: "finance-portfolio-counseling 스킬 연계 (은퇴 계획 인텐트)"
    min_data: ["나이", "은퇴까지 남은 기간"]
    depth: both

  - id: beginner_guide
    label: "Beginner Guide"
    triggers: ["연금 처음인데", "연금이 뭐야?", "국민연금 vs 사적연금", "연금 종류"]
    output: "한국 연금 3층 체계 입문 Flash (초보자 모드 강제)"
    min_data: []
    depth: flash

data_sources:
  primary:
    - "국민연금공단 API (data.go.kr/15083533) [활용신청 필요]"
    - "yahoo-finance-cli 스킬 — 연금펀드/ETF 수익률"
    - "내장 계산식 — 국민연금 예상액, 퇴직금, FIRE 계산"
  secondary:
    - "web_search: 국민연금 예상 수령액 계산기"
    - "web_search: IRP 연금저축 세액공제 2025"
    - "web_search: TDF 수익률 비교"

flash:
  max_lines: 40
  always: true

deep_dive:
  trigger: request
  trigger_intents:
    - retirement_sim
    - irp_vs_savings
    - fire
    - severance_pay
    - pension_guide

beginner_mode:
  max_table_rows: 5
  conclusion_first: true
  glossary:
    국민연금: "국가가 운영하는 공적 연금. 소득의 9%를 납부하고 나중에 평생 받는 제도"
    IRP: "개인형 퇴직연금계좌. 퇴직금을 이전하거나 추가 납입해 세액공제 받고 노후에 연금으로 받는 계좌"
    연금저축: "세액공제 받으면서 노후 자금을 쌓는 장기 저축 상품 (펀드·보험·신탁)"
    소득대체율: "은퇴 전 소득 대비 연금 수령액 비율. 국민연금 목표는 40~50%"
    퇴직급여: "회사에서 1년 이상 근무 후 퇴직 시 받는 돈. 퇴직금 또는 퇴직연금 형태"
    TDF: "Target Date Fund. 목표 은퇴 연도에 맞춰 자동으로 자산배분을 바꿔주는 펀드"
    4퍼센트룰: "은퇴 자산의 4%를 매년 인출해도 30년 이상 버틸 수 있다는 경험칙"
    추납: "과거에 납부하지 못한 국민연금 보험료를 나중에 추가로 납부하는 제도"
```

