---
name: kr-document-reviewer
description: "한국 비즈니스 서류(세금계산서, 계약서, 통장사본, 견적서, 거래명세서, 사업자등록증, 사업비 요청 공문, 지원금 신청서, 검수조서, 이체확인증, 결과보고서) 검토 및 검증. Use when reviewing Korean business documents for format compliance, required fields, value accuracy, and cross-document consistency. Triggers on: 서류 검토, 문서 확인, 세금계산서 검증, 계약서 리뷰, 견적서 확인, 통장사본 검증, 거래명세서 확인, 사업자등록증 확인, 검수조서 검토, 이체확인증 검증, 결과보고서 검토, document review, invoice check."
---

# 한국 비즈니스 서류 검토 스킬

서류를 이미지 또는 PDF로 받아 검토한다. 각 서류 유형별 필수 항목과 검증 규칙을 따른다.

## 워크플로우 — 서브에이전트 분산 처리 (권장)

서류가 3종 이상이면 **Sonnet 서브에이전트 분산 처리** 방식을 사용한다.
비용이 약 1/30로 절감되며 병렬 처리로 속도도 빠르다.

### Phase 1: 전처리

1. PDF를 이미지로 변환 (`pdftoppm -png -r 200`)
2. **문서 유형 확인**: UUID 파일명인 경우 파일명만으로 문서 유형 판별 불가 → Phase 2에서 자동 판별하도록 지시
3. 서류를 2~3종씩 그룹으로 묶는다 (관련 서류끼리)
   - 파일-문서 매핑이 불확실하면, 그룹 구분 없이 전체를 2~3개씩 나눠서 "읽고 문서 유형부터 판별하라"고 지시

### Phase 2: Sonnet 서브에이전트 OCR + 개별 검토

각 그룹을 `sessions_spawn`으로 Sonnet 서브에이전트에 위임한다:

```
sessions_spawn(
  model: "anthropic/claude-sonnet-4-5",
  task: "이미지 파일을 read tool로 읽고, 체크리스트 기반 검토 후 JSON 반환"
)
```

**그룹 분배 예시 (11종 기준):**
- 그룹1: 세금계산서 + 이체확인증 (금액 대조 가능)
- 그룹2: 계약서 + 견적서 (금액/품목 대조 가능)
- 그룹3: 검수조서 + 거래명세서 (납품/검수 대조 가능)
- 그룹4: 통장사본×2 + 사업자등록증 (기관 정보 대조 가능)
- 그룹5: 지원금 신청서 (또는 사업비 요청 공문, 결과보고서)

**서브에이전트 태스크 작성 규칙:**
- 이미지 파일 경로를 명시하고 "Read tool로 읽어라"고 지시
- 서류 유형별 체크리스트를 태스크에 포함
- **반환 형식을 JSON으로 지정** (교차 검증에 필요한 핵심 값)
- 핵심 필드: 사업자등록번호, 상호, 대표자, 금액, 날짜, 계좌번호
- **문서 유형 자동 판별** 지시 포함 (UUID 파일명이면 유형 모를 수 있음)
- 문서 유형이 예상과 다르면 실제 유형으로 추출하라고 지시

### Phase 3: 교차 검증 (Sonnet 서브에이전트)

서브에이전트 결과가 도착하면:
1. JSON 결과를 수집하고 실제 문서 유형 기준으로 재정리
2. **교차검증 전용 Sonnet 서브에이전트를 추가 스폰** — 추출 데이터 전체 + 검증 항목을 텍스트로 전달
3. 교차검증 에이전트가 최종 리포트 생성

**교차검증 에이전트에 전달할 내용:**
- Phase 2의 추출 JSON 전체 (텍스트로)
- 검증 항목 목록 (사업자번호, 금액, 날짜, 당사자, 계좌, 누락서류)
- 리포트 출력 형식 지정

**주의:** 교차검증 에이전트에는 이미지를 보내지 않는다 (텍스트만 → 토큰 절약).
의심스러운 OCR 결과는 메인 세션에서 원본 이미지를 직접 확인한다.

### 비용 비교

| 방식 | 비용 | 비고 |
|------|------|------|
| Opus 메인에서 직접 처리 | ~$12 | 컨텍스트 누적으로 비용 급증 |
| Sonnet 서브에이전트 분산 | ~$0.7 | **약 94% 절감** (실측, 11종 14페이지 기준) |

---

## 워크플로우 — 단일 세션 (서류 1~2종)

서류가 1~2종이면 메인 세션에서 직접 처리해도 무방하다:

1. 서류 유형 판별
2. 해당 유형의 체크리스트 로드: `references/<type>.md`
3. OCR 또는 텍스트 추출 (이미지→vision, PDF→pdftoppm+read)
4. 체크리스트 항목별 검증
5. 검토 결과 리포트 출력

---

## 서류 유형별 레퍼런스

- **세금계산서**: [references/tax-invoice.md](references/tax-invoice.md)
- **계약서**: [references/contract.md](references/contract.md)
- **통장사본**: [references/bank-account.md](references/bank-account.md)
- **견적서**: [references/estimate.md](references/estimate.md)
- **거래명세서**: [references/transaction-statement.md](references/transaction-statement.md)
- **사업자등록증**: [references/business-registration.md](references/business-registration.md)
- **사업비 요청 공문**: [references/expense-request.md](references/expense-request.md)
- **지원금 신청서**: [references/subsidy-application.md](references/subsidy-application.md)
- **검수조서**: [references/inspection-report.md](references/inspection-report.md)
- **이체확인증**: [references/transfer-confirmation.md](references/transfer-confirmation.md)
- **결과보고서**: [references/result-report.md](references/result-report.md)

## 검토 결과 출력 형식

### JSON 정형 출력 (기본)

JSON 스키마: [`schema/review-result.schema.json`](schema/review-result.schema.json)
샘플 출력: [`schema/sample-output.json`](schema/sample-output.json)

**구조:**
```
{
  "meta": { reviewDate, reviewId, transaction: { summary, buyer, supplier, totalAmount } },
  "documents": [
    {
      docId, docType, party, status(pass|warning|fail),
      extractedData: { businessRegNo, companyName, representative, address,
                       supplyAmount, taxAmount, totalAmount, date,
                       bankName, accountNo, accountHolder, items },
      checklist: [ { item, status(pass|warning|fail|na), value?, note? } ]
    }
  ],
  "crossValidation": [
    {
      category(금액흐름|당사자정보|계좌정보|날짜정합성|누락서류),
      item, status, expected, actual, docs[], note?
    }
  ],
  "summary": { totalDocs, pass, warning, fail, criticalIssues[], actionRequired[], opinion }
}
```

**서브에이전트에 JSON 스키마를 포함하여 지시:**
- Phase 2 OCR 서브에이전트: `documents[]` 배열만 반환하도록 지시
- Phase 3 교차검증 서브에이전트: `crossValidation[]` + `summary` 반환하도록 지시
- 메인 세션에서 `meta` 추가 후 최종 JSON 조립

**출력 파일:**
- JSON 결과를 workspace에 저장: `reviews/REV-{YYYYMMDD}-{NNN}.json`
- 채팅에는 summary 기반 요약만 전달 (Discord 등 채널 특성에 맞게 포매팅)

### 채팅용 요약 출력 (보조)

JSON 결과의 summary를 기반으로 채팅 채널에 맞는 형태로 요약:

```
## 📋 서류 검토 결과 (N건)

**거래 개요**: (요약)

### ✅ 일치 확인 항목
- (항목): (설명)

### ⚠️ 주의 항목
- (항목): (설명)

### ❌ 누락/오류 항목
- (항목): (설명)

### 💡 조치 필요
1. 🔴 (high) ...
2. 🟡 (medium) ...
```

## 교차 검증 항목

여러 서류가 함께 제출된 경우 서류 간 교차 검증 수행:

### 금액 흐름
- 견적서 실행가 ↔ 계약서 계약금액
- 계약서 금액 ↔ 세금계산서 공급가액
- 세금계산서 합계(VAT포함) ↔ 이체확인증 금액
- 검수조서 금액 ↔ 세금계산서 공급가액
- 거래명세서 공급가액 ↔ 세금계산서 공급가액
- 신청서 집행내역 ↔ 세금계산서/계약서 금액
- 결과보고서 사업비 ↔ 계약서/세금계산서

### 당사자 정보
- 사업자등록번호 일치 (모든 서류 간)
- 업체명/대표자명 일치
- 사업자등록증 ↔ 세금계산서/계약서/견적서 정보
- 법인/개인 사업자 유형 일치 (사업자등록증 ↔ 계약서)

### 계좌 정보
- 이체확인증 출금계좌 ↔ 지원기업 통장사본
- 이체확인증 입금계좌 ↔ 공급기관 통장사본
- 신청서 입금계좌 ↔ 지원기업 통장사본
- 통장 예금주 ↔ 계약 당사자

### 날짜 정합성
- 견적일 → 계약일 → 세금계산서/이체일 → 검수일 → 신청일 (순서 확인)
- 선급 구조인 경우 세금계산서가 검수보다 선행 가능 (소명 필요 표시)

### Sonnet OCR 오류 보정 패턴 (실측 기반)
- 계좌번호 앞자리 누락 (601- → 01-)
- 한글 인명 오독 ("홍길동" → "홍길등", "김철수" → "김첼수", "박영희" → "박영의")
- 상호명 오독 ("대성테크" → "대상테크", "대성데코")
- 업태 오독 ("제조업" → "현대")
- 관리점명/전화번호 혼동
- 예금종류 오독
- 주소 세부 오독 ("외동읍" → "안동읍", "문산산단" → "문산2산1")
- **대조 원칙**: OCR 결과가 다른 문서와 불일치 시, 원본 이미지 직접 확인 후 판정

## [Additional Markdown]

### references/bank-account.md

# 통장사본 검토 체크리스트

## 필수 확인 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 은행명 | 유효한 국내 은행명 |
| 2 | 계좌번호 | 숫자, 은행별 자릿수 확인 |
| 3 | 예금주명 | 비어있지 않을 것 |
| 4 | 계좌 종류 | 보통예금, 기업자유예금 등 |

## 검증 규칙

### 예금주 확인
- 예금주가 계약 당사자(법인명 또는 대표자명)와 일치하는지
- 법인 계좌: 법인명으로 개설되었는지
- 개인사업자: 대표자 개인명 또는 상호

### 계좌번호 형식 (주요 은행)
- 국민은행: 12~14자리
- 신한은행: 12자리
- 우리은행: 13자리
- 하나은행: 14자리
- 기업은행: 14자리
- 농협: 13자리
- 카카오뱅크: 13자리

### 통장사본 유효성
- 발급일/캡처일이 최근인지 (보통 3개월 이내)
- 계좌 상태 확인 불가 시 유의사항 기재
- 워터마크, 은행 로고 등 위변조 의심 여부

## 흔한 오류
- 해지된 계좌 제출
- 예금주명과 계약자명 불일치
- 개인 계좌를 법인 거래에 사용
- 사본이 잘려서 일부 정보 누락

### references/business-registration.md

# 사업자등록증 검토 체크리스트

지원기업/공급기관 모두 동일한 형식으로 검토한다.

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 등록번호 | 사업자등록번호 10자리, XXX-XX-XXXXX |
| 2 | 상호(법인명) | 비어있지 않을 것 |
| 3 | 대표자 | 비어있지 않을 것 |
| 4 | 개업년월일 | 유효한 날짜 |
| 5 | 법인등록번호 | 법인인 경우 13자리 |
| 6 | 사업장 소재지 | 비어있지 않을 것 |
| 7 | 본점 소재지 | 법인인 경우 기재 |
| 8 | 사업의 종류 (업태) | 비어있지 않을 것 |
| 9 | 사업의 종류 (종목) | 비어있지 않을 것 |
| 10 | 교부일/발급일 | 유효한 날짜 |
| 11 | 관할 세무서장 | 기재 여부 |

## 검증 규칙

### 사업자등록번호 검증
- 10자리 숫자
- 체크섬: 가중치 [1,3,7,1,3,7,1,3,5] 적용 후 mod 10

### 법인등록번호 검증
- 13자리 숫자 (XXXXXX-XXXXXXX)
- 앞 6자리: 등기소 코드 + 법인 종류

### 유효성 확인
- 발급일이 최근인지 (보통 3개월 이내 권장)
- 휴업/폐업 여부 확인 불가 시 유의사항 기재
- 국세청 홈택스에서 사업자 상태 조회 권장

## 교차 검증
- 상호/대표자명 ↔ 계약서 당사자 정보 일치
- 사업자등록번호 ↔ 세금계산서/거래명세서/견적서 번호 일치
- 사업장 소재지 ↔ 세금계산서 주소 일치
- 업태/종목 ↔ 세금계산서 업태/종목 일치

## 흔한 오류
- 오래된 사업자등록증 제출 (주소 변경, 대표자 변경 반영 안 됨)
- 세금계산서와 사업자등록번호 불일치
- 휴/폐업 사업자 등록증 제출

### references/contract.md

# 계약서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 계약 당사자 (갑/을) | 상호, 대표자명, 사업자등록번호, 주소 |
| 2 | 계약 목적/대상 | 구체적 기재 여부 |
| 3 | 계약 금액 | 숫자 + 한글 병기 권장 |
| 4 | 계약 기간 | 시작일~종료일 명시 |
| 5 | 대금 지급 조건 | 지급 시기, 방법, 계좌 정보 |
| 6 | 계약일 | 유효한 날짜 |
| 7 | 서명/날인 | 양 당사자 서명 또는 법인인감 |

## 검증 포인트

### 당사자 정보
- 사업자등록번호가 실제 존재하는 형식인지
- 상호와 대표자명이 다른 서류와 일치하는지

### 금액
- 계약금액이 숫자와 한글 모두 기재 시 일치 여부
- 부가세 포함/별도 명시 여부
- 견적서 금액과 일치 여부

### 기간
- 시작일이 종료일보다 이전인지
- 자동 갱신 조항 유무

### 법적 조항
- 해지/해제 조건
- 손해배상 조항
- 비밀유지 조항
- 관할법원 명시
- 분쟁해결 방법

## 흔한 오류
- 갑/을 표시가 중간에 바뀜
- 계약금액과 부가세 표기 모호
- 서명/날인 누락
- 계약일 미기재
- 첨부서류 목록은 있으나 실제 첨부 누락

### references/estimate.md

# 견적서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 견적 업체 정보 | 상호, 대표자, 사업자등록번호, 연락처 |
| 2 | 수신처 | 견적 요청 업체/담당자 |
| 3 | 견적일자 | 유효한 날짜 |
| 4 | 유효기간 | 견적 유효 만료일 |
| 5 | 품목 내역 | 품명, 규격, 수량, 단가 |
| 6 | 합계 금액 | 공급가액 + 부가세 |

## 검증 규칙

### 금액 계산
- 각 품목: 수량 × 단가 = 금액 일치 여부
- 소계: 모든 품목 금액의 합
- 부가세: 소계 × 10% (과세 품목)
- 합계: 소계 + 부가세
- 할인 적용 시 할인 전후 금액 확인

### 품목 내역
- 품명이 구체적으로 기재되었는지
- 규격/사양이 명시되었는지
- 수량 단위가 적절한지
- 단가가 시장 가격 대비 합리적인지 (이상치 확인)

### 유효기간
- 견적일로부터 유효기간이 설정되어 있는지
- 이미 만료된 견적인지

### 교차 검증
- 견적서 합계 ↔ 계약서 계약금액 일치
- 견적서 합계 ↔ 세금계산서 공급가액 일치
- 견적 업체 정보 ↔ 계약서 당사자 정보 일치

## 흔한 오류
- 수량 × 단가 ≠ 금액 (계산 오류)
- 부가세 포함/별도 혼동
- 유효기간 만료된 견적서 제출
- 견적서 업체와 계약서 업체 불일치

### references/expense-request.md

# 사업비 요청 공문 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 문서번호 | 비어있지 않을 것 |
| 2 | 발신 | 요청 기관/업체명 |
| 3 | 수신 | 지원/관리 기관명 |
| 4 | 제목 | 사업비 요청 관련 제목 |
| 5 | 사업명 | 구체적 사업/과제명 |
| 6 | 요청 금액 | 숫자 + 한글 병기 권장 |
| 7 | 요청 내역 | 세부 항목별 금액 |
| 8 | 입금 계좌 정보 | 은행, 계좌번호, 예금주 |
| 9 | 첨부서류 목록 | 제출 서류 리스트 |
| 10 | 작성일자 | 유효한 날짜 |
| 11 | 직인/서명 | 발신기관 직인 또는 대표자 서명 |

## 검증 규칙

### 금액 검증
- 요청 금액 합계가 세부 내역 합산과 일치하는지
- 부가세 포함/별도 명시 여부
- 숫자 금액과 한글 금액 일치 여부

### 계좌 정보
- 통장사본의 계좌번호와 일치하는지
- 예금주가 요청 기관명과 일치하는지

### 첨부서류
- 공문에 명시된 첨부서류가 실제로 모두 제출되었는지

## 교차 검증
- 요청 금액 ↔ 계약서 계약금액 일치
- 요청 금액 ↔ 세금계산서 합계 일치
- 입금 계좌 ↔ 통장사본 정보 일치
- 사업명 ↔ 계약서 계약 목적 일치

## 흔한 오류
- 요청 금액과 세금계산서 금액 불일치
- 입금 계좌 정보와 통장사본 불일치
- 첨부서류 목록에 있으나 실제 미제출
- 직인/서명 누락

### references/inspection-report.md

# 검수조서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 검수 대상 | 품명, 규격, 수량 구체적 기재 |
| 2 | 검수일자 | 유효한 날짜 |
| 3 | 납품일자 | 유효한 날짜, 검수일 이전 또는 동일 |
| 4 | 공급자(납품업체) 정보 | 상호, 대표자 |
| 5 | 검수자 | 성명, 소속, 서명 |
| 6 | 검수 결과 | 합격/불합격/조건부 합격 |
| 7 | 계약번호/발주번호 | 계약서와 대응 |
| 8 | 수량 확인 | 계약 수량과 납품 수량 일치 |
| 9 | 금액 | 계약금액 또는 납품금액 |
| 10 | 검수 항목별 결과 | 품질, 규격, 수량 등 항목별 판정 |

## 검증 규칙

### 날짜 검증
- 납품일 ≤ 검수일
- 검수일이 계약 기간 내인지
- 검수일이 세금계산서 발행일과 정합성 있는지

### 수량/규격 검증
- 검수 수량 = 계약서 수량
- 규격이 계약서/견적서 사양과 일치

### 서명 검증
- 검수자 서명 존재
- 입회자/확인자 서명 (있는 경우)

## 교차 검증
- 검수 대상 품목 ↔ 계약서 계약물 일치
- 검수 수량 ↔ 거래명세서 수량 일치
- 검수 금액 ↔ 세금계산서 공급가액 일치
- 납품업체 ↔ 계약서 을(공급자) 일치
- 검수일 ↔ 세금계산서 작성일 정합성 (검수 후 세금계산서 발행이 일반적)

## 흔한 오류
- 검수일이 세금계산서 발행일보다 늦음 (역순)
- 검수 수량과 계약 수량 불일치
- 검수자 서명 누락
- 검수 결과(합격/불합격) 미기재
- 계약서 품목과 검수 대상 불일치

### references/result-report.md

# 결과보고서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 사업명/과제명 | 구체적 기재, 신청서와 일치 |
| 2 | 수행기관 정보 | 상호, 대표자, 사업자등록번호 |
| 3 | 사업 기간 | 시작일~종료일 |
| 4 | 총 사업비 | 지원금 + 자부담 내역 |
| 5 | 사업 내용/수행 결과 | 구체적 성과 기술 |
| 6 | 산출물/납품물 | 시제품, 보고서 등 목록 |
| 7 | 집행 내역 | 항목별 실 집행 금액 |
| 8 | 작성일자 | 유효한 날짜 |
| 9 | 대표자 서명/직인 | 존재 여부 |

## 검증 규칙

### 금액 검증
- 총 사업비 = 항목별 집행 내역 합계
- 집행 금액 ≤ 계약 금액 (초과 집행 확인)
- 지원금 + 자부담 = 총 사업비

### 사업 내용
- 신청서의 사업 목적/계획과 실제 수행 내용 대응
- 계약서 계약 목적과 일치
- 산출물이 구체적으로 명시되어 있는지

### 기간 검증
- 사업 기간이 계약서 기간과 일치
- 작성일이 사업 종료일 이후

## 교차 검증
- 사업명 ↔ 신청서/계약서 일치
- 수행기관 ↔ 사업자등록증 정보 일치
- 총 사업비 ↔ 계약서 계약금액 일치
- 집행 내역 ↔ 세금계산서/이체확인증 금액 대응
- 산출물 ↔ 검수조서 검수 대상 일치
- 사업 기간 ↔ 계약서 기간 일치

## 흔한 오류
- 집행 내역 합계와 총 사업비 불일치
- 사업명이 신청서/계약서와 미세하게 다름
- 산출물 목록과 검수조서 대상 불일치
- 서명/직인 누락
- 사업 기간 오기재

### references/subsidy-application.md

# 지원금 신청서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 신청기관/업체 정보 | 상호, 대표자, 사업자등록번호, 주소, 연락처 |
| 2 | 사업명/과제명 | 구체적 기재 |
| 3 | 신청 금액 | 숫자, 한글 병기 권장 |
| 4 | 신청 사유/목적 | 구체적 기재 |
| 5 | 사업 기간 | 시작일~종료일 |
| 6 | 세부 사용 계획 | 항목별 금액 내역 |
| 7 | 신청일자 | 유효한 날짜 |
| 8 | 대표자 서명/직인 | 존재 여부 |

## 검증 규칙

### 금액
- 신청 금액 = 세부 항목 합계
- 자부담/지원금 비율이 규정에 맞는지
- 항목별 금액이 합리적인지

### 기관 정보
- 사업자등록번호 형식 및 체크섬
- 사업자등록증 정보와 일치하는지

### 사업 기간
- 시작일 < 종료일
- 계약서 기간과 정합성

## 교차 검증
- 신청기관 정보 ↔ 사업자등록증 일치
- 신청 금액 ↔ 견적서/계약서 금액 정합성
- 사업명 ↔ 계약서 계약 목적 일치
- 사업 기간 ↔ 계약서 기간 일치

## 흔한 오류
- 신청 금액과 세부 내역 합계 불일치
- 사업자등록증 정보와 신청서 정보 불일치
- 서명/직인 누락
- 사업 기간 미기재 또는 계약 기간과 불일치

### references/tax-invoice.md

# 세금계산서 검토 체크리스트

## 필수 기재 항목 (부가가치세법 제32조)

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 공급자 등록번호 | 사업자등록번호 10자리, XXX-XX-XXXXX 형식 |
| 2 | 공급자 상호 | 비어있지 않을 것 |
| 3 | 공급자 성명(대표자) | 비어있지 않을 것 |
| 4 | 공급자 사업장 소재지 | 비어있지 않을 것 |
| 5 | 공급받는자 등록번호 | 사업자등록번호 10자리 |
| 6 | 공급받는자 상호 | 비어있지 않을 것 |
| 7 | 공급가액 | 숫자, 0 이상 |
| 8 | 세액 | 공급가액 × 10% (일반과세) |
| 9 | 작성일자 | 유효한 날짜, 미래 날짜 아닐 것 |
| 10 | 품목 | 1개 이상 기재 |

## 검증 규칙

### 사업자등록번호 검증
- 10자리 숫자
- 체크섬 검증: 가중치 [1,3,7,1,3,7,1,3,5] 적용 후 mod 10
- 국세청 진위확인 권장 (hometax.go.kr)

### 세액 검증
- 일반과세: 세액 = 공급가액 × 10%
- 영세율: 세액 = 0
- 합계금액 = 공급가액 + 세액

### 전자세금계산서 추가 확인
- 승인번호 24자리 존재 여부
- 국세청 전송 여부
- 발급일과 전송일 차이 (익월 11일까지)

## 흔한 오류
- 세액 계산 불일치 (반올림 차이)
- 사업자등록번호 오기재
- 작성일자와 실제 거래일 불일치
- 공급가액과 세액 위치 바뀜

### references/transaction-statement.md

# 거래명세서 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 공급자 정보 | 상호, 대표자, 사업자등록번호, 주소, 연락처 |
| 2 | 공급받는자 정보 | 상호, 대표자, 사업자등록번호 |
| 3 | 작성일자 | 유효한 날짜 |
| 4 | 거래일자 | 각 품목별 실제 거래일 |
| 5 | 품목 내역 | 품명, 규격, 수량, 단가, 금액 |
| 6 | 공급가액 합계 | 모든 품목 금액의 합 |
| 7 | 세액 | 공급가액 × 10% (일반과세) |
| 8 | 합계금액 | 공급가액 + 세액 |

## 검증 규칙

### 금액 계산
- 각 품목: 수량 × 단가 = 금액 일치 여부
- 공급가액: 모든 품목 금액의 합
- 세액: 공급가액 × 10%
- 합계: 공급가액 + 세액
- 월별/기간별 소계가 있으면 소계 합산 검증

### 품목 내역
- 품명이 구체적으로 기재되었는지
- 규격/사양 명시 여부
- 수량 단위 적절성
- 거래일자가 작성 기간 내인지

### 사업자등록번호
- 10자리 숫자, XXX-XX-XXXXX 형식
- 체크섬 검증 (가중치 [1,3,7,1,3,7,1,3,5] mod 10)

## 교차 검증

### 세금계산서와 대조
- 공급가액 일치 여부 (동일 기간 합산)
- 세액 일치 여부
- 공급자/공급받는자 정보 일치
- 품목 내역 대응 여부

### 계약서와 대조
- 거래 품목이 계약 범위 내인지
- 단가가 계약 단가와 일치하는지
- 거래 기간이 계약 기간 내인지

### 견적서와 대조
- 품목/규격 일치 여부
- 수량 및 단가 비교

## 흔한 오류
- 수량 × 단가 ≠ 금액 (계산 오류)
- 공급가액 합계 불일치
- 세액 계산 오류 (반올림 차이)
- 세금계산서와 거래명세서 금액 불일치
- 거래일자가 세금계산서 작성일자와 다른 월
- 공급자/공급받는자 정보 세금계산서와 불일치

### references/transfer-confirmation.md

# 이체확인증 검토 체크리스트

## 필수 기재 항목

| # | 항목 | 검증 규칙 |
|---|------|-----------|
| 1 | 이체일자 | 유효한 날짜 |
| 2 | 출금 계좌 | 은행명, 계좌번호, 예금주 |
| 3 | 입금 계좌 | 은행명, 계좌번호, 예금주 |
| 4 | 이체 금액 | 숫자, 0보다 클 것 |
| 5 | 적요/비고 | 이체 목적/내용 (선택) |
| 6 | 거래확인번호 | 은행 발급 고유번호 |

## 검증 규칙

### 금액 검증
- 이체 금액이 세금계산서 합계(공급가액+세액)와 일치하는지
- 계약서 대금 지급 조건과 일치하는지 (분할 지급 시 해당 회차 금액)

### 계좌 검증
- 출금 계좌 예금주 = 공급받는자(갑/매수인)
- 입금 계좌 예금주 = 공급자(을/매도인)
- 입금 계좌 = 공급기관 통장사본 계좌번호와 일치
- 출금 계좌 = 지원기업 통장사본 계좌번호와 일치

### 날짜 검증
- 이체일이 계약서 대금 지급 기한 내인지
- 이체일이 세금계산서 발행일 이후인지
- 이체일이 검수일 이후인지 (후불인 경우)

## 교차 검증
- 이체 금액 ↔ 세금계산서 합계 일치
- 이체 금액 ↔ 사업비 요청 금액 일치
- 출금 계좌 ↔ 지원기업 통장사본 일치
- 입금 계좌 ↔ 공급기관 통장사본 일치
- 입금 예금주 ↔ 계약서 을(공급자) 일치
- 이체일 ↔ 계약서 지급기한 이내

## 흔한 오류
- 이체 금액과 세금계산서 합계 불일치 (부가세 누락 등)
- 입금 계좌가 공급기관 통장사본과 다름
- 이체일이 계약서 지급기한 초과
- 적요에 관련 없는 내용 기재


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ustay-coder",
  "slug": "kr-document-reviewer",
  "displayName": "Korean Document Reviewer",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770992553023,
    "commit": "https://github.com/openclaw/skills/commit/9a52f01831a8602d23c74e43cf76cabe80810be8"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770860957417,
      "commit": "https://github.com/openclaw/skills/commit/49e25e42973d1f3d18ba97e01e664474f5d9a943"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770852197920,
      "commit": "https://github.com/openclaw/skills/commit/0efd824f27ec8325dd965b20104a5e4dc2049f57"
    }
  ]
}
```

### schema/review-result.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "한국 비즈니스 서류 검토 결과",
  "type": "object",
  "properties": {
    "meta": {
      "type": "object",
      "description": "검토 메타 정보",
      "properties": {
        "reviewDate": { "type": "string", "format": "date", "description": "검토일" },
        "reviewId": { "type": "string", "description": "검토 고유 ID" },
        "transaction": {
          "type": "object",
          "description": "거래 개요",
          "properties": {
            "summary": { "type": "string", "description": "거래 요약" },
            "buyer": { "type": "string", "description": "매수인/갑" },
            "supplier": { "type": "string", "description": "매도인/을" },
            "totalAmount": { "type": "number", "description": "계약 총액 (부가세 별도)" }
          }
        }
      }
    },
    "documents": {
      "type": "array",
      "description": "개별 서류 검토 결과",
      "items": {
        "type": "object",
        "properties": {
          "docId": { "type": "string", "description": "문서 식별자 (파일명 앞 8자리)" },
          "docType": {
            "type": "string",
            "enum": [
              "사업자등록증", "통장사본", "견적서", "계약서",
              "거래명세서", "세금계산서", "검수조서", "이체확인증",
              "지원금신청서", "사업비요청공문", "결과보고서", "기타"
            ]
          },
          "party": { "type": "string", "description": "해당 서류의 당사자 (갑/을/공통)" },
          "status": {
            "type": "string",
            "enum": ["pass", "warning", "fail"],
            "description": "종합 판정"
          },
          "extractedData": {
            "type": "object",
            "description": "OCR 추출 핵심 데이터",
            "properties": {
              "businessRegNo": { "type": "string", "description": "사업자등록번호" },
              "companyName": { "type": "string", "description": "상호" },
              "representative": { "type": "string", "description": "대표자" },
              "address": { "type": "string", "description": "소재지" },
              "supplyAmount": { "type": ["number", "null"], "description": "공급가액" },
              "taxAmount": { "type": ["number", "null"], "description": "세액" },
              "totalAmount": { "type": ["number", "null"], "description": "합계금액" },
              "date": { "type": "string", "description": "주요 날짜 (작성일/계약일/이체일 등)" },
              "bankName": { "type": ["string", "null"], "description": "은행명" },
              "accountNo": { "type": ["string", "null"], "description": "계좌번호" },
              "accountHolder": { "type": ["string", "null"], "description": "예금주" },
              "items": { "type": "string", "description": "품목 요약" }
            }
          },
          "checklist": {
            "type": "array",
            "description": "체크리스트 항목별 결과",
            "items": {
              "type": "object",
              "properties": {
                "item": { "type": "string", "description": "검증 항목명" },
                "status": { "type": "string", "enum": ["pass", "warning", "fail", "na"] },
                "value": { "type": "string", "description": "추출된 값 (있으면)" },
                "note": { "type": "string", "description": "비고/사유" }
              },
              "required": ["item", "status"]
            }
          }
        },
        "required": ["docId", "docType", "status", "extractedData", "checklist"]
      }
    },
    "crossValidation": {
      "type": "array",
      "description": "교차검증 결과",
      "items": {
        "type": "object",
        "properties": {
          "category": {
            "type": "string",
            "enum": ["금액흐름", "당사자정보", "계좌정보", "날짜정합성", "누락서류"],
            "description": "검증 카테고리"
          },
          "item": { "type": "string", "description": "검증 항목" },
          "status": { "type": "string", "enum": ["pass", "warning", "fail"] },
          "expected": { "type": "string", "description": "기대값" },
          "actual": { "type": "string", "description": "실제값" },
          "docs": {
            "type": "array",
            "items": { "type": "string" },
            "description": "관련 문서 docId 목록"
          },
          "note": { "type": "string", "description": "비고" }
        },
        "required": ["category", "item", "status"]
      }
    },
    "summary": {
      "type": "object",
      "description": "종합 결과",
      "properties": {
        "totalDocs": { "type": "integer" },
        "pass": { "type": "integer" },
        "warning": { "type": "integer" },
        "fail": { "type": "integer" },
        "criticalIssues": {
          "type": "array",
          "items": { "type": "string" },
          "description": "치명적 문제 목록"
        },
        "actionRequired": {
          "type": "array",
          "description": "조치 필요 사항",
          "items": {
            "type": "object",
            "properties": {
              "priority": { "type": "string", "enum": ["high", "medium", "low"] },
              "action": { "type": "string" },
              "relatedDocs": { "type": "array", "items": { "type": "string" } }
            }
          }
        },
        "opinion": { "type": "string", "description": "종합 의견" }
      }
    }
  },
  "required": ["meta", "documents", "crossValidation", "summary"]
}
```

### schema/sample-output.json

```json
{
  "meta": {
    "reviewDate": "2026-02-12",
    "reviewId": "REV-20260212-001",
    "transaction": {
      "summary": "AB1-CAR 시작금형제작/수리 매매계약",
      "buyer": "한길산업 주식회사",
      "supplier": "대성테크",
      "totalAmount": 59000000
    }
  },
  "documents": [
    {
      "docId": "06fc682a",
      "docType": "사업자등록증",
      "party": "갑",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "123-45-67890",
        "companyName": "한길산업 주식회사",
        "representative": "홍길동",
        "address": "경상북도 경주시 ○○읍 ○○산단길 58",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": null,
        "date": "2023-10-06",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": ""
      },
      "checklist": [
        { "item": "등록번호(10자리)", "status": "pass", "value": "123-45-67890" },
        { "item": "상호", "status": "pass", "value": "한길산업 주식회사" },
        { "item": "대표자", "status": "pass", "value": "홍길동" },
        { "item": "개업년월일", "status": "pass", "value": "2014-01-08" },
        { "item": "소재지", "status": "pass", "value": "경상북도 경주시 ○○읍 ○○산단길 58" },
        { "item": "업태", "status": "pass", "value": "제조업, 도매 및 소매업" },
        { "item": "종목", "status": "pass", "value": "자동차부품, 합성수지 등" }
      ]
    },
    {
      "docId": "1f7da885",
      "docType": "통장사본",
      "party": "갑",
      "status": "warning",
      "extractedData": {
        "businessRegNo": "",
        "companyName": "한길산업 주식회사",
        "representative": "",
        "address": "",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": null,
        "date": "2017-04-14",
        "bankName": "IBK기업은행",
        "accountNo": "01-012345-01-010",
        "accountHolder": "한길산업 주식회사(추정)",
        "items": ""
      },
      "checklist": [
        { "item": "은행명", "status": "pass", "value": "IBK기업은행" },
        { "item": "계좌번호", "status": "pass", "value": "01-012345-01-010" },
        { "item": "예금주명", "status": "warning", "note": "이미지에서 명확히 확인 불가" },
        { "item": "계좌종류", "status": "warning", "note": "미확인" }
      ]
    },
    {
      "docId": "b238f9a6",
      "docType": "견적서",
      "party": "을",
      "status": "warning",
      "extractedData": {
        "businessRegNo": "",
        "companyName": "대성테크",
        "representative": "김철수",
        "address": "경상북도 경주시 ○○읍 ○○산단로 69-12",
        "supplyAmount": 59000000,
        "taxAmount": null,
        "totalAmount": 67255019,
        "date": "2025-07-01",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": "88PT5-DCL10 REINF TAILGATE LWR INR 금형(21,352,996) + AB1 중소물 압착설비(45,902,023)"
      },
      "checklist": [
        { "item": "견적업체정보", "status": "pass", "value": "대성테크 / 김철수" },
        { "item": "수신처", "status": "pass", "value": "한길산업" },
        { "item": "견적일자", "status": "pass", "value": "2025-07-01" },
        { "item": "품목내역", "status": "pass", "value": "금형 1벌 + 설비 1대" },
        { "item": "합계금액", "status": "pass", "value": "견적가 67,255,019 / 실행가 59,000,000", "note": "견적가·실행가 구분 정상" },
        { "item": "사업자등록번호", "status": "fail", "note": "미기재" }
      ]
    },
    {
      "docId": "1164aeb6",
      "docType": "계약서",
      "party": "공통",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "123-45-67890 / 987-65-43210",
        "companyName": "한길산업(주) / 대성테크",
        "representative": "홍길동 / 김철수",
        "address": "경주시 ○○읍 ○○산단길 58 / 경주시 ○○읍 ○○산단로 69-12",
        "supplyAmount": 59000000,
        "taxAmount": null,
        "totalAmount": 59000000,
        "date": "2025-08-12",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": "AB1 금형 19,000,000 + AB1 설비 40,000,000 = 59,000,000 (부가세별도)"
      },
      "checklist": [
        { "item": "갑 당사자 정보", "status": "pass", "value": "한길산업(주) / 홍길동" },
        { "item": "을 당사자 정보", "status": "pass", "value": "대성테크 / 김철수 / 987-65-43210" },
        { "item": "계약목적", "status": "pass", "value": "AB1-CAR 시작금형제작/수리 매매" },
        { "item": "계약금액", "status": "pass", "value": "59,000,000원" },
        { "item": "계약기간", "status": "pass" },
        { "item": "대금지급조건", "status": "pass", "value": "금형비 100% 선급, 설비비 30/50/20" },
        { "item": "계약일", "status": "pass", "value": "2025-08-12" },
        { "item": "서명/날인", "status": "pass" }
      ]
    },
    {
      "docId": "736f7a18",
      "docType": "거래명세서",
      "party": "공통",
      "status": "fail",
      "extractedData": {
        "businessRegNo": "987-65-43210 / 111-22-33444",
        "companyName": "대성테크 / 한길산업",
        "representative": "김철수 / 홍길동",
        "address": "경주시 ○○읍 ○○산단로 15 / ○○시 ○○구 ○○길 87-10",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": null,
        "date": "2025-09-30",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": "AB1 REINF TAILGATE LWR INR (88PT5-DCL10) MOULD × 1"
      },
      "checklist": [
        { "item": "공급자 정보", "status": "pass", "value": "대성테크 / 987-65-43210" },
        { "item": "공급받는자 정보", "status": "pass", "value": "한길산업 / 111-22-33444" },
        { "item": "작성일자", "status": "pass", "value": "2025-09-30 (필기)" },
        { "item": "품목내역", "status": "pass" },
        { "item": "공급가액", "status": "fail", "note": "미기재 (공란)" },
        { "item": "세액", "status": "fail", "note": "미기재 (공란)" },
        { "item": "합계금액", "status": "fail", "note": "미기재 (공란)" }
      ]
    },
    {
      "docId": "9610af16",
      "docType": "세금계산서",
      "party": "공통",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "987-65-43210 / 123-45-67890",
        "companyName": "대성테크 / 한길산업(주)",
        "representative": "김철수 / 홍길동",
        "address": "경주시 ○○읍 ○○산단로 69-12 / 경주시 ○○읍 ○○산단로4길 45",
        "supplyAmount": 19000000,
        "taxAmount": 1900000,
        "totalAmount": 20900000,
        "date": "2025-08-14",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": "AB1 REINF-TAILGATE LWR INR#시작금형"
      },
      "checklist": [
        { "item": "공급자 사업자등록번호", "status": "pass", "value": "987-65-43210" },
        { "item": "공급자 상호/대표자", "status": "pass", "value": "대성테크 / 김철수" },
        { "item": "공급받는자 사업자등록번호", "status": "pass", "value": "123-45-67890" },
        { "item": "공급가액", "status": "pass", "value": "19,000,000" },
        { "item": "세액(공급가액×10%)", "status": "pass", "value": "1,900,000" },
        { "item": "작성일자", "status": "pass", "value": "2025-08-14" },
        { "item": "품목", "status": "pass" },
        { "item": "승인번호", "status": "pass", "value": "20250814-10250814-00000000" }
      ]
    },
    {
      "docId": "e86a067f",
      "docType": "검수조서",
      "party": "공통",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "987-65-43210",
        "companyName": "한길산업(주)",
        "representative": "",
        "address": "",
        "supplyAmount": 19000000,
        "taxAmount": null,
        "totalAmount": 19000000,
        "date": "2025-09-30",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": "외주용역비 - 시금형 외주 가공비"
      },
      "checklist": [
        { "item": "검수대상", "status": "pass", "value": "AB1-CAR REINF TAILGATE LWR INR 시작금형" },
        { "item": "검수일자", "status": "pass", "value": "2025-09-30" },
        { "item": "공급자정보", "status": "pass", "value": "대성테크 / 987-65-43210" },
        { "item": "검수자서명", "status": "pass", "value": "이영희" },
        { "item": "금액", "status": "pass", "value": "19,000,000" },
        { "item": "검수사진", "status": "pass", "note": "첨부 확인됨 (page-2)" },
        { "item": "검수결과 명시", "status": "warning", "note": "합격/불합격 명시적 표시 없음" }
      ]
    },
    {
      "docId": "c5d81eba",
      "docType": "이체확인증",
      "party": "갑",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "",
        "companyName": "한길산업 주식회사",
        "representative": "",
        "address": "",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": 20900000,
        "date": "2025-08-14",
        "bankName": "IBK기업은행",
        "accountNo": "601-012345-01-010",
        "accountHolder": "한길산업 주식회사",
        "items": ""
      },
      "checklist": [
        { "item": "이체일자", "status": "pass", "value": "2025-08-14 10:54:12" },
        { "item": "출금계좌", "status": "pass", "value": "IBK기업은행 601-012345-01-010" },
        { "item": "입금계좌", "status": "pass", "value": "부산은행 1012345678901 / 대성테크 김철수" },
        { "item": "이체금액", "status": "pass", "value": "20,900,000" },
        { "item": "거래고유번호", "status": "pass", "value": "003EI00000000" }
      ]
    },
    {
      "docId": "37a4f6c6",
      "docType": "사업자등록증",
      "party": "을",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "987-65-43210",
        "companyName": "대성테크",
        "representative": "김철수",
        "address": "경상북도 경주시 ○○읍 ○○산단로 69-12",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": null,
        "date": "2020-10-19",
        "bankName": null,
        "accountNo": null,
        "accountHolder": null,
        "items": ""
      },
      "checklist": [
        { "item": "등록번호(10자리)", "status": "pass", "value": "987-65-43210" },
        { "item": "상호", "status": "pass", "value": "대성테크" },
        { "item": "대표자", "status": "pass", "value": "김철수" },
        { "item": "개업년월일", "status": "pass", "value": "2018-07-02" },
        { "item": "소재지", "status": "pass", "value": "경상북도 경주시 ○○읍 ○○산단로 69-12" },
        { "item": "업태", "status": "pass", "value": "제조업/도매업" },
        { "item": "종목", "status": "pass", "value": "선박부품/자동차 지그·조립/상품중개" }
      ]
    },
    {
      "docId": "5aaf66ff",
      "docType": "통장사본",
      "party": "을",
      "status": "pass",
      "extractedData": {
        "businessRegNo": "",
        "companyName": "대성테크",
        "representative": "김철수",
        "address": "",
        "supplyAmount": null,
        "taxAmount": null,
        "totalAmount": null,
        "date": "2018-06-26",
        "bankName": "BNK부산은행",
        "accountNo": "101-2345-6789-01",
        "accountHolder": "대성테크 김철수",
        "items": ""
      },
      "checklist": [
        { "item": "은행명", "status": "pass", "value": "BNK부산은행" },
        { "item": "계좌번호", "status": "pass", "value": "101-2345-6789-01" },
        { "item": "예금주명", "status": "pass", "value": "대성테크 김철수" },
        { "item": "계좌종류", "status": "warning", "note": "이미지 해상도 문제로 확인 불가" }
      ]
    }
  ],
  "crossValidation": [
    {
      "category": "금액흐름",
      "item": "견적서 실행가 ↔ 계약서 계약금액",
      "status": "pass",
      "expected": "59,000,000",
      "actual": "59,000,000",
      "docs": ["b238f9a6", "1164aeb6"]
    },
    {
      "category": "금액흐름",
      "item": "계약서 금형비 ↔ 세금계산서 공급가액",
      "status": "pass",
      "expected": "19,000,000",
      "actual": "19,000,000",
      "docs": ["1164aeb6", "9610af16"]
    },
    {
      "category": "금액흐름",
      "item": "세금계산서 합계 ↔ 이체확인증 금액",
      "status": "pass",
      "expected": "20,900,000",
      "actual": "20,900,000",
      "docs": ["9610af16", "c5d81eba"]
    },
    {
      "category": "금액흐름",
      "item": "검수조서 금액 ↔ 세금계산서 공급가액",
      "status": "pass",
      "expected": "19,000,000",
      "actual": "19,000,000",
      "docs": ["e86a067f", "9610af16"]
    },
    {
      "category": "금액흐름",
      "item": "설비비 증빙 존재 여부",
      "status": "fail",
      "expected": "설비비 40,000,000원 관련 세금계산서/이체/검수 존재",
      "actual": "해당 증빙 전무",
      "docs": ["1164aeb6"],
      "note": "계약 총액의 68%에 해당하는 설비비 증빙 없음"
    },
    {
      "category": "당사자정보",
      "item": "대성테크 사업자등록번호 일관성",
      "status": "pass",
      "expected": "987-65-43210",
      "actual": "987-65-43210 (전 서류 일치)",
      "docs": ["37a4f6c6", "1164aeb6", "736f7a18", "9610af16", "e86a067f"]
    },
    {
      "category": "당사자정보",
      "item": "한길산업 사업자등록번호 일관성",
      "status": "warning",
      "expected": "동일 번호 사용",
      "actual": "123-45-67890(사업자등록증/세금계산서) vs 111-22-33444(거래명세서)",
      "docs": ["06fc682a", "9610af16", "736f7a18"],
      "note": "복수 사업장 번호로 추정. 동일 거래 내 혼용 주의"
    },
    {
      "category": "당사자정보",
      "item": "대표자명 일관성",
      "status": "pass",
      "expected": "홍길동(갑) / 김철수(을)",
      "actual": "전 서류 일치",
      "docs": ["06fc682a", "37a4f6c6", "1164aeb6", "9610af16"]
    },
    {
      "category": "계좌정보",
      "item": "이체확인증 출금계좌 ↔ 갑 통장사본",
      "status": "pass",
      "expected": "01-012345-01-010",
      "actual": "601-012345-01-010 (601=기업은행코드, 실질 일치)",
      "docs": ["c5d81eba", "1f7da885"]
    },
    {
      "category": "계좌정보",
      "item": "이체확인증 입금계좌 ↔ 을 통장사본",
      "status": "pass",
      "expected": "101-2345-6789-01",
      "actual": "1012345678901 (하이픈 제거 시 일치)",
      "docs": ["c5d81eba", "5aaf66ff"]
    },
    {
      "category": "날짜정합성",
      "item": "견적→계약→세금계산서/이체→검수 순서",
      "status": "pass",
      "expected": "시간순 정상",
      "actual": "7/1 → 8/12 → 8/14 → 9/30",
      "docs": ["b238f9a6", "1164aeb6", "9610af16", "c5d81eba", "e86a067f"]
    },
    {
      "category": "날짜정합성",
      "item": "이체일 vs 검수일 (선지급 여부)",
      "status": "warning",
      "expected": "검수 후 이체 (일반적)",
      "actual": "이체(8/14) → 검수(9/30) = 46일 선지급",
      "docs": ["c5d81eba", "e86a067f"],
      "note": "계약서에 금형비 100% 선지급 명시되어 계약상 정상"
    },
    {
      "category": "누락서류",
      "item": "거래명세서 금액 기재",
      "status": "fail",
      "expected": "공급가액/세액/합계 기재",
      "actual": "전부 공란",
      "docs": ["736f7a18"],
      "note": "재발행 필요"
    }
  ],
  "summary": {
    "totalDocs": 10,
    "pass": 7,
    "warning": 2,
    "fail": 1,
    "criticalIssues": [
      "설비비 40,000,000원 관련 증빙(세금계산서/이체확인증/검수조서) 전무 - 계약 총액의 68%"
    ],
    "actionRequired": [
      {
        "priority": "high",
        "action": "설비비 40,000,000원 관련 세금계산서, 이체확인증, 검수조서 수집",
        "relatedDocs": ["1164aeb6"]
      },
      {
        "priority": "medium",
        "action": "거래명세서 금액(공급가액/세액/합계) 기재 후 재발행",
        "relatedDocs": ["736f7a18"]
      },
      {
        "priority": "medium",
        "action": "한길산업 사업자번호 동일 거래 내 통일 (123-45-67890 또는 111-22-33444)",
        "relatedDocs": ["736f7a18", "9610af16"]
      }
    ],
    "opinion": "금형비 19,000,000원 거래는 견적→계약→세금계산서→이체→검수까지 증빙 체계 완전. 설비비 40,000,000원 증빙 부재가 가장 큰 문제로, 미이행 또는 미제출 여부 확인 필요."
  }
}
```

