---
name: startup-guide
description: '창업/사업자 지원 스킬. 9개 인텐트 라우팅(Startup Checklist~Beginner Guide), 업종별 허가·신고 + 정책자금 + 사업자 등록 + 개인 vs 법인 비교. 트리거: "창업", "사업자 등록", "허가", "신고", "정책자금", "창업지원금", "개인사업자", "법인", "소호", "스타트업", "Startup Guide"'
version: 1.0.0
author: chumjibot
created: 2026-02-22
tags: [startup, 창업, 사업자, 허가, 정책자금, 법인, 개인사업자]
connectors: [~~law, ~~search, ~~notify, ~~docs, ~~finance]
---

# 🚀 Startup Guide (창업/사업자) 스킬

창업·사업자 질문을 9개 인텐트로 분류하고, 법제처 API + 기업마당/K-스타트업 정보 + company-info/tax-guide 연계로 리포트를 생성한다.

## 인텐트 라우터

| # | 인텐트 | 사용자 표현 예시 | 기본 산출물 |
|---|--------|-----------------|------------|
| 1 | Startup Checklist | "창업하려면 뭐부터 해?" | 단계별 체크리스트 Flash |
| 2 | Business Registration | "사업자 등록 어떻게 해?" | 등록 절차 + 서류 안내 |
| 3 | License Check | "이 업종 허가 필요해?" | 업종별 허가·신고 요건 |
| 4 | Support Programs | "창업지원금 뭐 있어?" | 정책자금·지원사업 목록 |
| 5 | Business Verify | "이 사업자 유효해?" | company-info 스킬 연계 |
| 6 | Tax Setup | "창업하면 세금 어떻게?" | tax-guide 스킬 연계 |
| 7 | Sole vs Corp | "개인사업자 vs 법인?" | 비교 분석 Flash |
| 8 | Startup Cost | "창업 비용 얼마야?" | 업종별 초기 비용 추정 |
| 9 | Beginner Guide | "창업 처음인데" | 창업 시스템 입문 Flash |

상세: [`references/intent_router.md`](references/intent_router.md)

## 연계 스킬

| 스킬 | 연계 인텐트 | 용도 |
|------|-----------|------|
| `company-info` | Business Verify | 사업자 번호 조회·재무 |
| `tax-guide` | Tax Setup | 부가세·종소세·원천징수 |
| `law-search` | License Check | 업종별 허가·신고 법령 |
| `korean-gov-programs` | Support Programs | 창업 지원사업 목록 |
| `welfare-guide` | Support Programs | 보조금24 지원사업 |

## 출력 구조

- **Flash Layer**: 항상 출력
- **Deep-Dive Layer**: 명시 요청 시, 또는 Sole vs Corp / License Check 인텐트

상세: [`references/output_templates.md`](references/output_templates.md)

## ⚠️ 면책

본 내용은 정보 제공 목적이며, 법적·세무 조언이 아닙니다.
허가·신고 요건은 변경될 수 있으므로 관할 기관에 최종 확인하세요.

## [Additional Markdown]

### playbook.md

# 창업/사업자 플레이북

> 공통 Phase 구조: [`../common/playbook_base.md`](../common/playbook_base.md)

---

## Phase 1: 인텐트 분류 & 파라미터 확인

1. 사용자 요청을 [`references/intent_router.md`](references/intent_router.md)로 분류
2. **연계 스킬 위임 판단**:
   - Business Verify → company-info 스킬
   - Tax Setup → tax-guide 스킬 (VAT Guide / Withholding)
3. 필수 파라미터:
   - **License Check**: 업종명 (없으면 질문)
   - **Startup Cost**: 업종
   - **Sole vs Corp**: 연 매출 수준 (없으면 일반 비교 제공)

---

## Phase 2: 데이터 수집

### 2-1. 허가·신고 법령 → law-search 연계
```bash
bash skills/law-search/scripts/law_search.sh "[업종] 허가 신고" 5
bash skills/law-search/scripts/law_search.sh "[법령명]" 3
```

### 2-2. 창업 지원사업 → korean-gov-programs 연계
```bash
python3 skills/korean-gov-programs/scripts/collect_programs.py
```

### 2-3. 사업자 조회 → company-info 연계
```bash
bash skills/company-info/scripts/biz_status.sh "[사업자번호]"
```

### 2-4. 웹 검색 보강 (최신 공고·트렌드)
```
web_search: "K-스타트업 창업지원사업 2026 공고"
web_search: "소상공인진흥공단 2026 지원사업"
web_search: "[업종] 허가 신고 요건 2026"
```

---

## Phase 3: 핵심 레퍼런스

### 사업자 등록 절차 (홈택스 온라인)
1. 홈택스(hometax.go.kr) → 사업자등록신청
2. 필요 서류: 신분증, 임대차계약서, 업종별 허가증(해당 시)
3. 처리 기간: 1~3 영업일 (일반), 당일 가능

### 주요 업종별 허가·신고 요건

| 업종 | 구분 | 근거 법령 | 담당 기관 |
|------|------|---------|---------|
| 음식점 | 영업 신고 | 식품위생법 제37조 | 시·군·구청 위생과 |
| 카페/제과점 | 영업 신고 | 식품위생법 제37조 | 시·군·구청 위생과 |
| 숙박업 | 영업 신고 | 공중위생관리법 | 시·군·구청 |
| 의료기기 판매 | 신고 | 의료기기법 | 시·도 보건당국 |
| 화장품 판매 | 신고 | 화장품법 | 식약처 |
| 통신판매 | 신고 | 전자상거래법 | 공정거래위원회 |
| 부동산 중개 | 등록 | 공인중개사법 | 시·군·구청 |
| 건설업 | 등록 | 건설산업기본법 | 시·도 건축과 |
| 어린이집 | 인가 | 영유아보육법 | 시·군·구청 |
| 노래방 | 신고 | 음악산업진흥법 | 시·군·구청 |
| 학원 | 등록 | 학원법 | 교육청 |

### 법인세 vs 종합소득세 비교 (2025년)

**법인세율**
| 과세표준 | 세율 |
|---------|------|
| 2억원 이하 | 9% |
| 200억원 이하 | 19% |
| 3,000억원 이하 | 21% |
| 3,000억원 초과 | 24% |

**개인사업자 종합소득세율** → tax-guide 스킬 참조 (6~45%)

**분기점 계산 예시**
- 순이익 5,000만원: 법인세 9% vs 종합소득세 24% → 법인 유리
- 순이익 1,000만원: 법인(9%) vs 종합소득세(15%) → 법인설립비용 감안하면 개인 유리

### 주요 창업 지원 프로그램
| 기관 | 프로그램 | 금액 | 대상 |
|------|---------|------|------|
| 창업진흥원 | 예비창업패키지 | 최대 1억원 | 예비창업자 |
| 창업진흥원 | 초기창업패키지 | 최대 1억원 | 창업 3년 이내 |
| 창업진흥원 | TIPS | R&D 최대 5억원 | 기술 스타트업 |
| 소상공인진흥공단 | 성장기반자금 | 최대 7천만원 | 소상공인 |
| 중소기업진흥공단 | 창업기업지원자금 | 최대 1억원 | 창업 7년 이내 |
| 기술보증기금 | 창업기업 보증 | 보증 한도 내 | 창업 기업 |

---

## Phase 4: 출력

[`references/output_templates.md`](references/output_templates.md) 적용.

### 위임 안내 문구
```markdown
# Business Verify → company-info 위임
→ "사업자 번호 조회는 company-info 스킬이 담당해요.
   [사업자번호]로 조회할게요!"

# Tax Setup → tax-guide 위임
→ "창업 세금은 tax-guide 스킬이 더 자세해요.
   부가세(간이과세 vs 일반과세) 기준부터 설명해드릴게요!"
```

### 면책 문구 (모든 응답 필수)
> ⚠️ 본 내용은 정보 제공 목적이며, 법적·세무 조언이 아닙니다.
> 허가·신고 요건은 변경될 수 있으므로 관할 기관에 최종 확인하세요.

### references/intent_router.md

# 인텐트 라우터 (9개 모드)

> 공통 분류 규칙: [`../../common/intent_router_base.md`](../../common/intent_router_base.md)

## 분류 규칙
파라미터 부족 시 1회 질문. 연계 스킬 위임 시 명확히 안내.

---

## 인텐트 목록

### 1. Startup Checklist (창업 절차)
- **표현:** "창업하려면 뭐부터 해?", "창업 준비 절차", "창업 체크리스트"
- **산출물:** 아이디어 검증 → 사업자 등록 → 허가 → 운영 단계별 체크리스트
- **최소 데이터:** 없음 (업종 있으면 맞춤형)
- **깊이:** Flash + Deep-Dive 요청 시

### 2. Business Registration (사업자 등록)
- **표현:** "사업자 등록 어떻게?", "개인사업자 내는 방법", "홈택스 사업자 신청"
- **산출물:** 홈택스/세무서 등록 절차 + 필요 서류 + 소요 기간
- **최소 데이터:** 사업자 유형 (없으면 개인사업자 기준 안내)
- **깊이:** Flash only

### 3. License Check (허가·신고 조회)
- **표현:** "이 업종 허가 필요해?", "음식점 인허가", "영업 신고 어떻게?", "건강기능식품 판매"
- **산출물:** 업종별 허가·신고·등록 요건 + 담당 기관 + 법령
- **최소 데이터:** 업종명 (구체적일수록 정확)
- **깊이:** Flash + Deep-Dive 요청 시
- **처리:** law-search 스킬로 관련 법령 조회

### 4. Support Programs (정책자금·지원사업)
- **표현:** "창업지원금 뭐 있어?", "K-스타트업 공고", "소상공인 지원금", "TIPS 신청"
- **산출물:** 현재 모집 중인 지원사업 목록 + 신청 조건
- **최소 데이터:** 없음 (업종/단계 있으면 맞춤형)
- **깊이:** Flash + Deep-Dive 요청 시
- **처리:** korean-gov-programs 스킬 + web_search 보강

### 5. Business Verify (사업자 확인)
- **표현:** "이 사업자 살아있어?", "폐업했어?", "사업자 번호 확인", "거래처 사업자"
- **산출물:** company-info 스킬 호출 → 사업자 상태·업태·소재지
- **최소 데이터:** 사업자 번호 10자리
- **처리:** company-info 스킬로 위임

### 6. Tax Setup (창업 세금)
- **표현:** "창업하면 세금", "간이과세 vs 일반과세", "사업자 부가세", "원천징수"
- **산출물:** tax-guide 스킬 VAT Guide / Withholding 인텐트로 위임
- **처리:** tax-guide 스킬로 위임

### 7. Sole vs Corp (개인 vs 법인)
- **표현:** "개인사업자 vs 법인", "법인 설립해야 해?", "법인 전환 언제?", "절세 목적 법인"
- **산출물:** 세금·책임·비용·이미지·절차 5축 비교
- **최소 데이터:** 없음 (연 매출 있으면 절세 분기점 계산)
- **깊이:** Flash + Deep-Dive 요청 시

### 8. Startup Cost (창업 비용)
- **표현:** "창업 비용 얼마야?", "초기 자금 어느 정도?", "자본금 얼마?", "카페 창업 비용"
- **산출물:** 업종별 초기 비용 항목 추정 Flash
- **최소 데이터:** 업종
- **깊이:** Flash + Deep-Dive 요청 시

### 9. Beginner Guide (입문)
- **표현:** "창업 처음인데", "사업자가 뭐야?", "창업 종류 알려줘"
- **산출물:** 창업 유형·사업자 등록 개념 입문 Flash (초보자 모드 강제)
- **최소 데이터:** 없음
- **깊이:** Flash only

---

## 공통 인텐트

### 🔰 Beginner Mode 자동 전환
키워드: "쉽게", "처음인데", "어려워"

### ❓ Scope Out
예: "직원 채용" → 고용노동부 안내
예: "특허 등록" → 특허청 안내
예: "투자 유치" → finance-company-analysis 스킬 안내

### references/output_templates.md

# 출력 템플릿

> 공통 Flash/Deep-Dive 구조: [`../../common/output_templates_base.md`](../../common/output_templates_base.md)

---

## Startup Checklist Flash

```markdown
### 🚀 창업 체크리스트 [업종명]

**Phase 1 — 사전 준비**
- [ ] 사업 아이디어 구체화 (타깃 고객, 수익 모델)
- [ ] 시장 조사 (경쟁사, 수요 확인)
- [ ] 자금 계획 (초기 자본금, 운영자금 최소 3개월치)
- [ ] 업종 허가·신고 요건 확인 → License Check 인텐트

**Phase 2 — 법적 설립**
- [ ] 개인사업자 vs 법인 결정 → Sole vs Corp 인텐트
- [ ] 사업장 확보 (임차 or 재택)
- [ ] 사업자 등록 (홈택스, 1~3일 소요)
- [ ] 업종별 허가·신고 완료
- [ ] 사업용 계좌 개설 (사업자 계좌)

**Phase 3 — 운영 준비**
- [ ] 세금 신고 방식 결정 (간이과세 vs 일반과세)
- [ ] 4대보험 가입 (직원 채용 시)
- [ ] 사업자 카드 발급 (비용 처리용)
- [ ] 회계 시스템 구축 (장부 기록)

**정책자금·지원금 검색** → Support Programs 인텐트
```

---

## Sole vs Corp Flash

```markdown
### 🚀 개인사업자 vs 법인 비교

| 항목 | 개인사업자 | 법인 (주식회사) |
|------|---------|--------------|
| 설립 기간 | 1~3일 (홈택스) | 2~4주 (법원 등기) |
| 설립 비용 | 거의 없음 | 최소 50~100만원 |
| 최소 자본금 | 없음 | 없음 (100원↑ 가능) |
| 세율 | 종합소득세 6~45% | 법인세 9~24% + 배당소득세 |
| 책임 범위 | **무한 책임** (개인 재산) | **유한 책임** (출자금 한도) |
| 신용도 | 낮음 | 높음 (투자·대출 유리) |
| 폐업 | 간단 | 청산 절차 필요 |

**법인 전환 검토 기준 (세금 분기점)**
- 연 순이익 약 **5,000만원↑** → 법인세율이 유리해지기 시작
- 연 순이익 약 **1억원↑** → 법인 전환 적극 검토 권장

⚠️ 절세 효과는 매출·비용 구조에 따라 다름. 세무사 상담 권장.
```

---

## License Check Flash

```markdown
### 🚀 업종별 허가·신고 요건 — [업종명]

| 구분 | 내용 | 담당 기관 | 근거 법령 |
|------|------|---------|---------|
| 필수 허가/신고 | [요건] | [기관] | [법령] |
| 추가 요건 | [시설기준 등] | | |
| 소요 기간 | XX일 | | |

**신청 방법**
- 온라인: 정부24 (gov.kr) 또는 민원24
- 방문: [담당 기관] 민원실

⚠️ 요건은 지역·규모·세부 업종에 따라 다를 수 있습니다. 관할 기관 확인 필수.
```

---

## Support Programs Flash

```markdown
### 🚀 창업 지원사업 현황 [단계: 예비/초기/성장]

**중앙부처 지원 (상시)**
| 기관 | 사업명 | 지원 내용 | 대상 |
|------|--------|---------|------|
| 창업진흥원 | 예비창업패키지 | 최대 1억원 사업화 지원 | 예비창업자 |
| 창업진흥원 | 초기창업패키지 | 최대 1억원 | 3년 이내 창업자 |
| 소상공인진흥공단 | 소공인 특화자금 | 저금리 대출 | 소상공인 |
| 기술보증기금 | 창업기업 보증 | 보증 지원 | 창업 기업 |

**공고 조회 방법**
- [K-스타트업](https://www.k-startup.go.kr) → 지원사업 공고
- [기업마당](https://www.bizinfo.go.kr) → 지원사업 검색
- [중소기업지원사업통합관리시스템](https://www.smes.go.kr)

⚠️ 지원사업은 공고 기간이 있습니다. 최신 공고 직접 확인 권장.
```

### references/source_tiers.md

# 출처 신뢰도 티어

> 공통 Tier 구조 + 인용 형식: [`../../common/source_tiers_base.md`](../../common/source_tiers_base.md)

## Tier 1 — 최고 신뢰도 (공식)
- **법제처** (law.go.kr) — 업종별 허가·신고 법령
- **국세청 홈택스** (hometax.go.kr) — 사업자 등록 공식 절차
- **중소벤처기업부** (mss.go.kr) — 창업 정책·지원사업
- **창업진흥원** (kised.or.kr) / **K-스타트업** (k-startup.go.kr) — 창업 지원공고
- **소상공인시장진흥공단** (semas.or.kr) — 소상공인 지원
- **기업마당** (bizinfo.go.kr) — 정부 지원사업 통합 공시

## Tier 2 — 높은 신뢰도
- **대한상공회의소** — 창업 가이드
- **중소기업중앙회** — 소상공인 정책 정보

## Tier 3 — 보강용
- 스타트업 미디어 (플래텀, 벤처스퀘어) — 트렌드·공고 참고

## 금지 출처
- 창업 대행 광고성 블로그 → 인용 금지
- 유튜브 창업 채널 → 인용 금지

## 인용 형식
```markdown
# 법령
[식품위생법](https://www.law.go.kr/법령/식품위생법) 제36조 (영업허가 등)

# 지원사업
[K-스타트업](https://www.k-startup.go.kr) — 공고명
[기업마당](https://www.bizinfo.go.kr) — 지원사업명

# 추정 비용
"업종·지역·규모에 따라 상이 — 추정치" 명시
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sw326",
  "slug": "startup-guide",
  "displayName": "Startup Guide",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771803723126,
    "commit": "https://github.com/openclaw/skills/commit/b7b13a63ba0a15e750c06fc2c8decd01e5860079"
  },
  "history": []
}
```

### domain_config.yaml

```yaml
domain:
  name: "창업/사업자"
  emoji: "🚀"
  disclaimer: |
    ⚠️ 본 내용은 정보 제공 목적이며, 법적·세무 조언이 아닙니다.
    허가·신고 요건은 변경될 수 있으므로 관할 기관에 최종 확인하세요.
  beginner_alias:
    - "처음인데"
    - "모르겠어"
    - "쉽게"
    - "기초"
    - "초보"
    - "어려워"

intents:
  - id: startup_checklist
    label: "Startup Checklist"
    triggers: ["창업하려면", "뭐부터 해?", "창업 절차", "창업 준비"]
    output: "아이디어 → 사업자등록 → 운영 단계별 체크리스트"
    min_data: ["업종(선택)"]
    depth: both

  - id: business_registration
    label: "Business Registration"
    triggers: ["사업자 등록", "사업자 내는 방법", "홈택스 사업자", "사업자 서류"]
    output: "등록 절차 + 필요 서류 + 소요 기간 Flash"
    min_data: ["사업자 유형(개인/법인)"]
    depth: flash

  - id: license_check
    label: "License Check"
    triggers: ["허가 필요해?", "신고 해야 해?", "인허가", "업종 허가", "이 업종 창업하려면"]
    output: "업종별 허가·신고·등록 요건 + 담당 기관"
    min_data: ["업종명"]
    depth: both

  - id: support_programs
    label: "Support Programs"
    triggers: ["창업지원금", "정책자금", "K-스타트업", "TIPS", "소상공인 지원", "창업 보조금"]
    output: "현재 모집 중인 지원사업 목록 + 신청 방법"
    min_data: ["업종 또는 단계(예비/초기/성장)"]
    depth: both

  - id: business_verify
    label: "Business Verify"
    triggers: ["사업자 번호 확인", "이 회사 살아있어?", "사업자 유효", "폐업했어?"]
    output: "company-info 스킬 호출 → 사업자 상태 조회"
    min_data: ["사업자 번호 10자리"]
    depth: flash

  - id: tax_setup
    label: "Tax Setup"
    triggers: ["창업하면 세금", "부가세 신고", "사업자 세금", "간이과세 일반과세"]
    output: "tax-guide 스킬 연계 (VAT Guide / Withholding Tax 인텐트)"
    min_data: []
    depth: flash

  - id: sole_vs_corp
    label: "Sole vs Corp"
    triggers: ["개인사업자 vs 법인", "법인 설립", "개인이 나아 법인이 나아?", "법인 전환"]
    output: "세금·책임·비용·이미지 4축 비교 Flash"
    min_data: ["연 매출 수준(선택)"]
    depth: both

  - id: startup_cost
    label: "Startup Cost"
    triggers: ["창업 비용", "초기 자금 얼마?", "자본금 얼마?", "창업 자금 계획"]
    output: "업종별 초기 비용 항목 추정 Flash"
    min_data: ["업종"]
    depth: both

  - id: beginner_guide
    label: "Beginner Guide"
    triggers: ["창업 처음인데", "사업자가 뭐야?", "창업 유형", "1인 창업"]
    output: "창업 유형 + 사업자 등록 개념 입문 Flash (초보자 모드 강제)"
    min_data: []
    depth: flash

data_sources:
  primary:
    - "law-search 스킬 — 업종별 허가·신고 법령 (식품위생법, 건축법, 의료법 등)"
    - "company-info 스킬 — 사업자 번호 조회 (NTS API)"
    - "korean-gov-programs 스킬 — 창업 지원사업 목록"
    - "보조금24 API (welfare-guide와 공유) — 사업자 대상 지원금"
  secondary:
    - "web_search: K-스타트업 창업지원사업 공고"
    - "web_search: 소상공인진흥공단 지원사업 2026"
    - "web_search: [업종] 허가 신고 요건"

flash:
  max_lines: 40
  always: true

deep_dive:
  trigger: request
  trigger_intents:
    - startup_checklist
    - license_check
    - sole_vs_corp
    - support_programs
    - startup_cost

beginner_mode:
  max_table_rows: 5
  conclusion_first: true
  glossary:
    개인사업자: "사업주가 개인인 사업 형태. 설립 쉽고 비용 적지만 무한 책임"
    법인사업자: "별도 법인격을 가진 회사 (주식회사 등). 유한 책임이지만 설립 비용 있음"
    사업자등록: "세무서에 사업 개시를 신고하는 절차. 홈택스로 온라인 신청 가능"
    허가: "사업 시작 전 정부의 사전 승인이 필요한 업종 (음식점·의료·건설 등)"
    신고: "허가보다 간단한 의무 통보 절차. 영업 시작 전/후 신고"
    간이과세: "연 매출 1억400만원 이하 소규모 사업자. 부가세 계산 간소화"
    정책자금: "정부가 창업·중소기업에 저금리로 지원하는 대출 또는 보조금"
    TIPS: "민간 투자사가 선발한 스타트업에 정부가 R&D 자금을 매칭 지원하는 프로그램"
```

