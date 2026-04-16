---
name: agent-avengers
description: |
  올인원 멀티에이전트 오케스트레이션. 복잡한 태스크를 자동으로 분해하고, 전문 에이전트들을 즉석에서 생성/스폰하여 병렬 처리 후 결과를 통합합니다.
  
  TRIGGERS: avengers assemble, 어벤저스, agent-avengers, 멀티에이전트 자동화, 에이전트 팀 구성, 자동 에이전트
version: 1.0.0
author: 카라얀
---

# 🦸 Agent Avengers

> "어벤저스, 어셈블!" — 복잡한 태스크를 자동으로 에이전트 팀이 처리

## 핵심 기능

1. **자동 태스크 분해** — 큰 작업을 독립적 서브태스크로 분할
2. **동적 에이전트 생성** — 각 태스크에 맞는 전문 에이전트 즉석 생성
3. **병렬 실행** — 독립 태스크는 동시 처리
4. **자동 통합** — 결과 수집, 검증, 병합
5. **완료 후 정리** — 임시 에이전트 자동 해제

## 사용법

### 기본 사용
```
사용자: "어벤저스 어셈블! [복잡한 태스크 설명]"
```

### 예시
```
"어벤저스 어셈블! 경쟁사 A, B, C 분석해서 비교 리포트 만들어줘"

→ 자동으로:
  1. 태스크 분해 (3개 리서치 + 1개 통합)
  2. 에이전트 3개 스폰 (각 회사 담당)
  3. 병렬 리서치 실행
  4. 결과 통합 에이전트가 최종 리포트 생성
  5. 완료 보고
```

---

## 워크플로우

```
┌─────────────────────────────────────────────────────────────────┐
│                    🦸 AVENGERS ASSEMBLE                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  1️⃣  ANALYZE — 태스크 분석 및 분해                              │
│      └─ 목표 파악 → 서브태스크 도출 → 의존성 매핑                 │
│                                                                 │
│  2️⃣  RECRUIT — 에이전트 팀 구성                                 │
│      └─ 각 서브태스크에 최적 에이전트 프로필 생성                 │
│      └─ 에이전트 역할: 🔬연구 🖊️작성 🔍분석 ✅검토 🔧통합        │
│                                                                 │
│  3️⃣  DEPLOY — 에이전트 스폰 및 태스크 할당                      │
│      └─ sessions_spawn으로 병렬 실행                            │
│      └─ 각 에이전트에 명확한 입력/출력 지정                      │
│                                                                 │
│  4️⃣  MONITOR — 진행 상황 추적                                   │
│      └─ 완료 대기, 실패 시 재시도 또는 대체                      │
│                                                                 │
│  5️⃣  ASSEMBLE — 결과 통합                                       │
│      └─ 모든 산출물 수집 → 검증 → 병합                          │
│                                                                 │
│  6️⃣  REPORT — 최종 보고 및 정리                                 │
│      └─ 사용자에게 결과 전달, 임시 리소스 정리                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 에이전트 모드

### 🔷 Mode 1: 기존 에이전트 활용
Gateway에 등록된 에이전트들을 조합하여 사용

```javascript
// 기존 에이전트에게 태스크 전달
sessions_send({
  label: "watson",      // 기존 에이전트 ID
  message: "X 리서치해줘",
  timeoutSeconds: 300
})
```

**장점:** 
- 에이전트별 전문성/기억 유지
- Discord 채널 바인딩 활용 가능
- 지속적인 컨텍스트

### 🔶 Mode 2: 임시 에이전트 스폰
태스크별로 일회성 에이전트 생성

```javascript
// 임시 서브에이전트 스폰
sessions_spawn({
  task: "X 분석해줘",
  model: "sonnet",
  runTimeoutSeconds: 1800,
  cleanup: "delete"
})
```

**장점:**
- 격리된 실행
- 완료 후 자동 정리
- 유연한 모델 선택

### 🟣 Mode 3: 멀티 프로필 (봇 인스턴스)
다른 OpenClaw 프로필/봇을 팀에 참여시킴

```yaml
# 프로필 목록 예시
profiles:
  - name: "main"           # 메인 봇 (카라얀)
    specialty: ["조율", "통합"]
    
  - name: "research-bot"   # 리서치 전용 봇
    specialty: ["심층조사", "데이터수집"]
    model: opus
    
  - name: "code-bot"       # 코딩 전용 봇
    specialty: ["개발", "테스트"]
    model: opus
    
  - name: "creative-bot"   # 크리에이티브 봇
    specialty: ["디자인", "콘텐츠"]
    model: gemini
```

**봇 간 통신:**
```javascript
// 다른 프로필의 봇에게 태스크 전달
sessions_send({
  sessionKey: "research-bot:main",  // 프로필:세션
  message: "심층 리서치 요청: X",
  timeoutSeconds: 600
})
```

**장점:**
- 봇별 전용 모델/설정
- 병렬 처리 능력 극대화
- 각 봇의 전문 스킬 활용
- 부하 분산

### 🔷🔶🟣 Mode 4: 풀 하이브리드 (권장)
기존 에이전트 + 임시 스폰 + 멀티 프로필 통합

```
예시: "대규모 경쟁 분석 프로젝트"

┌─────────────────────────────────────────┐
│  🟣 research-bot (별도 봇)              │
│     └── 🔬 watson (에이전트) → A사 조사  │
│     └── 🔶 temp-1 (스폰) → B사 조사      │
├─────────────────────────────────────────┤
│  🟣 code-bot (별도 봇)                  │
│     └── 💻 분석 스크립트 작성            │
├─────────────────────────────────────────┤
│  🔷 main (카라얀)                       │
│     └── 🔧 결과 통합 + 리포트 생성       │
└─────────────────────────────────────────┘
```

---

## 프로필 설정

### `avengers.yaml` 프로필 섹션

```yaml
profiles:
  # 메인 봇 (오케스트레이터 역할)
  main:
    role: orchestrator
    canSpawn: true
    canDelegate: true
    
  # 리서치 전용 봇
  research-bot:
    role: specialist
    specialty: ["research", "analysis", "data"]
    model: "anthropic/claude-opus-4-5"
    gateway: "localhost:3001"  # 별도 포트
    
  # 코딩 전용 봇  
  code-bot:
    role: specialist
    specialty: ["coding", "testing", "debugging"]
    model: "anthropic/claude-opus-4-5"
    gateway: "localhost:3002"
    
  # 크리에이티브 봇
  creative-bot:
    role: specialist
    specialty: ["design", "image", "content"]
    model: "google/gemini-2.5-pro"
    gateway: "localhost:3003"
```

### 프로필 간 통신 프로토콜

```javascript
// 1. 프로필 상태 확인
const profiles = await checkProfileStatus([
  "research-bot",
  "code-bot", 
  "creative-bot"
])

// 2. 사용 가능한 프로필에 태스크 분배
for (const task of tasks) {
  const bestProfile = matchProfileToTask(task, profiles)
  
  if (bestProfile.type === "external") {
    // 다른 봇에게 전달
    await sendToProfile(bestProfile.name, task)
  } else if (bestProfile.type === "agent") {
    // 현재 봇의 에이전트에게
    await sessions_send({ label: bestProfile.agentId, message: task })
  } else {
    // 임시 스폰
    await sessions_spawn({ task: task.description })
  }
}

// 3. 모든 프로필 완료 대기
await waitForAllProfiles(assignedTasks)

// 4. 결과 수집 및 통합
const results = await collectFromProfiles(assignedTasks)
```

---

## 에이전트 타입

| 타입 | 이모지 | 역할 | 모델 추천 |
|------|--------|------|-----------|
| **Researcher** | 🔬 | 웹 검색, 데이터 수집 | sonnet |
| **Analyst** | 🔍 | 데이터 분석, 패턴 발견 | opus |
| **Writer** | 🖊️ | 콘텐츠 작성, 문서화 | sonnet |
| **Coder** | 💻 | 코드 구현, 테스트 | opus |
| **Reviewer** | ✅ | 품질 검토, 피드백 | opus |
| **Integrator** | 🔧 | 결과 병합, 최종 산출물 | sonnet |

---

## 기존 에이전트 연동

### 에이전트 목록 확인
```javascript
// 활성 에이전트 조회
sessions_list({ kinds: ["agent"], limit: 10 })

// 또는 agents_list()로 등록된 에이전트 ID 확인
agents_list()
```

### 에이전트별 전문 분야 매핑
`avengers.yaml`에 정의:

```yaml
agents:
  watson:
    type: researcher
    specialty: "심층 리서치, 경쟁 분석"
    priority: high
  
  picasso:
    type: creator
    specialty: "이미지 생성, 디자인"
    priority: medium
  
  coder-bot:
    type: coder
    specialty: "코드 구현, 디버깅"
    priority: high
```

### 자동 에이전트 선택

태스크 분석 시 적합한 기존 에이전트 자동 매칭:

```
태스크: "A사 경쟁 분석"
  → watson (researcher, 심층 리서치) ✅ 매칭

태스크: "인포그래픽 만들기"  
  → picasso (creator, 디자인) ✅ 매칭

태스크: "API 연동 코드 작성"
  → coder-bot (coder) ✅ 매칭
  
태스크: "B사 조사" (전문 에이전트 없음)
  → temp-researcher 스폰 🔶
```

---

## 실행 방법

### Phase 1: 태스크 분석

사용자의 요청을 받으면:

```markdown
## 태스크 분석

**원본 요청:** [사용자 요청 전문]

**목표:** [최종 산출물]

**서브태스크:**
1. [태스크1] - 담당: [에이전트타입] - 의존성: 없음
2. [태스크2] - 담당: [에이전트타입] - 의존성: 없음
3. [태스크3] - 담당: [에이전트타입] - 의존성: 1,2

**병렬 실행 가능:** 1, 2
**순차 실행 필요:** 3 (1,2 완료 후)
```

### Phase 2: 에이전트 구성

#### Step 2a: 기존 에이전트 확인
```javascript
// 사용 가능한 에이전트 목록
const availableAgents = agents_list()
const activeAgents = sessions_list({ kinds: ["agent"] })
```

#### Step 2b: 태스크-에이전트 매칭
```markdown
## 에이전트 배정

| 서브태스크 | 배정 | 모드 | 이유 |
|------------|------|------|------|
| A사 리서치 | watson | 기존 | 리서치 전문가 |
| B사 리서치 | temp-1 | 스폰 | 추가 리소스 필요 |
| C사 리서치 | temp-2 | 스폰 | 추가 리소스 필요 |
| 통합 리포트 | temp-integ | 스폰 | 일회성 작업 |
```

#### Step 2c: 실행 계획
```markdown
## 실행 순서

**Phase A (병렬):**
- watson → A사 리서치
- temp-1 → B사 리서치  
- temp-2 → C사 리서치

**Phase B (순차, Phase A 완료 후):**
- temp-integrator → 결과 통합
```

### Phase 3: 에이전트 디스패치

#### 기존 에이전트 활용
```javascript
// 기존 에이전트에게 태스크 전달
sessions_send({
  label: "watson",
  message: `
## 태스크: A사 경쟁 분석

### 요청
- 회사 개요
- 주요 제품/서비스
- 시장 포지션
- 강점/약점

### 출력 형식
마크다운 리포트

### 완료 후
"A사 분석 완료" 라고 알려줘
  `,
  timeoutSeconds: 600
})
```

#### 임시 에이전트 스폰

```javascript
sessions_spawn({
  task: `
    [에이전트 역할 설명]
    
    ## 태스크
    ${subtask.description}
    
    ## 입력
    ${subtask.inputs}
    
    ## 기대 출력
    ${subtask.expectedOutput}
    
    ## 완료 조건
    ${subtask.successCriteria}
  `,
  model: subtask.recommendedModel,
  runTimeoutSeconds: 1800,
  cleanup: "delete"
})
```

### Phase 3: 결과 통합

모든 에이전트 완료 후:

1. 각 에이전트의 산출물 수집
2. 품질 검증 (성공 기준 충족 여부)
3. 충돌 해결 (겹치는 내용)
4. 최종 산출물 생성
5. 사용자에게 전달

---

## 예시 시나리오

### 시나리오 1: 경쟁사 분석 (하이브리드 모드)

```
입력: "어벤저스 어셈블! A사, B사, C사 경쟁 분석 리포트"

에이전트 구성:
├── 🔬 watson (기존) → A사 조사 (전문성 활용)
├── 🔬 temp-researcher-1 (스폰) → B사 조사
├── 🔬 temp-researcher-2 (스폰) → C사 조사
└── 🔧 temp-integrator (스폰) → 비교 리포트 작성

실행:
1. watson에게 sessions_send로 A사 태스크 전달
2. temp-1, temp-2 병렬 스폰
3. 3개 모두 완료 대기
4. temp-integrator 스폰, 결과 통합
5. 최종 리포트 전달
```

### 시나리오 2: 앱 개발 (전체 스폰)

```
입력: "어벤저스 어셈블! 날씨 앱 만들어줘"

에이전트 구성:
├── 🔍 temp-analyst → 요구사항 정의
├── 💻 temp-frontend → UI 구현
├── 💻 temp-backend → API 연동
├── ✅ temp-reviewer → 코드 리뷰
└── 🔧 temp-integrator → 통합 및 테스트

실행:
1. Analyst 먼저 (요구사항 도출)
2. Frontend/Backend 2명 병렬
3. Reviewer가 검토
4. Integrator가 통합 테스트
5. 완성된 앱 전달
```

### 시나리오 3: 기존 에이전트 팀 활용

```
입력: "어벤저스 어셈블! watson이랑 picasso 써서 리서치 + 인포그래픽"

에이전트 구성:
├── 🔬 watson (기존) → 심층 리서치
└── 🎨 picasso (기존) → 인포그래픽 제작 (watson 완료 후)

실행:
1. sessions_send(watson, "리서치 태스크")
2. watson 완료 대기
3. sessions_send(picasso, "인포그래픽 태스크 + watson 결과")
4. 최종 전달
```

### 시나리오 4: 멀티 프로필 대규모 프로젝트

```
입력: "어벤저스 어셈블! 전체 봇 동원해서 신규 서비스 기획부터 개발까지"

프로필 구성:
┌─────────────────────────────────────────┐
│  🟣 research-bot                        │
│     └── 시장 조사 + 경쟁사 분석          │
├─────────────────────────────────────────┤
│  🟣 creative-bot                        │
│     └── UI/UX 디자인 + 브랜딩            │
├─────────────────────────────────────────┤
│  🟣 code-bot                            │
│     └── 프론트엔드 + 백엔드 개발         │
├─────────────────────────────────────────┤
│  🔷 main (카라얀)                       │
│     └── 오케스트레이션 + 최종 통합        │
└─────────────────────────────────────────┘

실행:
1. research-bot에 시장 조사 요청
2. 조사 완료 → creative-bot에 디자인 요청
3. 디자인 완료 → code-bot에 개발 요청
4. main이 전체 통합 및 QA
5. 최종 산출물 전달
```

---

## 가드레일

### 자동 중단 조건
- 에이전트 실패 3회 연속
- 전체 타임아웃 초과 (기본 2시간)
- 사용자 취소 요청

### 안전 장치
- 각 에이전트는 격리된 세션에서 실행
- 파일 수정은 지정된 출력 경로만 허용
- 외부 API 호출은 승인된 것만

---

## 설정

### 기본값
```yaml
avengers:
  maxAgents: 5              # 동시 에이전트 수 (기존+스폰 합산)
  maxProfiles: 4            # 동시 사용 프로필 수
  timeoutMinutes: 120       # 전체 타임아웃
  retryCount: 2             # 실패 시 재시도
  defaultModel: "sonnet"    # 스폰 에이전트 기본 모델
  cleanupOnComplete: true   # 완료 후 임시 에이전트 정리
  preferExisting: true      # 기존 에이전트 우선 사용
  useMultiProfile: true     # 멀티 프로필 모드 활성화
```

### 프로필 설정
```yaml
profiles:
  main:
    role: orchestrator
    gateway: "localhost:3000"
    
  research-bot:
    role: specialist
    specialty: ["research", "analysis"]
    model: opus
    gateway: "localhost:3001"
    
  code-bot:
    role: specialist
    specialty: ["coding", "testing"]
    model: opus
    gateway: "localhost:3002"
    
  creative-bot:
    role: specialist
    specialty: ["design", "content"]
    model: gemini
    gateway: "localhost:3003"
```

### 에이전트 매핑
```yaml
agents:
  # 기존 에이전트 정의
  watson:
    type: researcher
    specialty: ["리서치", "경쟁분석", "시장조사"]
    model: opus
    
  picasso:
    type: creator  
    specialty: ["이미지", "디자인", "인포그래픽"]
    model: gemini-flash
    
  coder-bot:
    type: coder
    specialty: ["코딩", "API", "백엔드", "프론트엔드"]
    model: opus

  # 스폰 에이전트 템플릿
  templates:
    researcher:
      model: sonnet
      timeout: 1800
    analyst:
      model: opus
      timeout: 1200
    writer:
      model: sonnet
      timeout: 900
    coder:
      model: opus
      timeout: 2400
```

---

## 🌟 창발적 협업 패턴

### 1. 🗳️ 경쟁 드래프트 (Competitive Draft)
동일 태스크를 여러 에이전트가 독립적으로 수행 → 결과 비교 → 최고안 선택

```
태스크: "마케팅 전략 수립"

├── 🔷 watson → 전략 A (데이터 기반)
├── 🔶 temp-strategist-1 → 전략 B (창의적)
├── 🟣 creative-bot → 전략 C (감성적)
└── 🗳️ 투표/평가 → 최고안 선택 또는 하이브리드

장점: 다양한 관점, 최적해 도출
```

### 2. 🎭 역할 순환 (Role Rotation)
진행 중 역할을 바꿔서 신선한 시각 확보

```
Round 1:
├── Agent A: 아이디어 제안
├── Agent B: 비평
└── Agent C: 개선

Round 2 (순환):
├── Agent B: 아이디어 제안
├── Agent C: 비평
└── Agent A: 개선

→ 고착화 방지, 다각적 검토
```

### 3. ⚔️ 적대적 협력 (Adversarial Collaboration)
한 에이전트가 만들면 다른 에이전트가 공격적으로 비판 → 반복

```
Creator ──→ 초안 작성
    ↓
Critic ──→ "이건 왜 틀렸는가" 공격
    ↓
Creator ──→ 방어 및 개선
    ↓
Critic ──→ 재공격
    ↓
(3라운드 반복)
    ↓
Arbiter ──→ 최종 판정

결과: 훨씬 견고한 산출물
```

### 4. 🧬 진화적 선택 (Evolutionary Selection)
여러 솔루션 생성 → 평가 → 상위권 교배 → 반복

```
Generation 1:
├── Solution A (점수: 7)
├── Solution B (점수: 8) ✓
├── Solution C (점수: 5)
└── Solution D (점수: 9) ✓

Generation 2:
├── B + D 하이브리드 → E
├── D 변형 → F
└── B 변형 → G

... 3세대 반복 → 최적해
```

### 5. 🐝 스웜 인텔리전스 (Swarm Intelligence)
많은 마이크로 에이전트가 작은 조각 처리 → 창발적 결과

```
태스크: "100개 기업 분석"

Swarm:
├── micro-1 → 기업 1-10
├── micro-2 → 기업 11-20
├── micro-3 → 기업 21-30
...
└── micro-10 → 기업 91-100

Aggregator → 패턴 발견, 통합 인사이트
```

### 6. 🔗 체인 릴레이 (Chain Relay)
한 에이전트의 출력이 다음 에이전트의 입력 (변형 전달)

```
Agent A: 원시 데이터 수집
    ↓ (데이터)
Agent B: 패턴 추출
    ↓ (패턴)
Agent C: 인사이트 도출
    ↓ (인사이트)
Agent D: 액션 아이템 생성
    ↓ (계획)
Agent E: 실행

각 단계에서 가치 증폭
```

### 7. 💭 합의 프로토콜 (Consensus Protocol)
모든 에이전트가 동의해야 진행

```
Proposal: "이 방향으로 가자"

├── Agent A: 동의 ✓
├── Agent B: 반대 ✗ (이유: X)
├── Agent C: 동의 ✓
└── Agent D: 조건부 동의

→ 반대 의견 해소 후 재투표
→ 만장일치 → 진행

위험한 결정에 안전장치
```

### 8. 🎪 크로스 도메인 잼 (Cross-Domain Jam)
완전히 다른 분야의 에이전트가 협업

```
태스크: "혁신적인 앱 아이디어"

├── 🎨 Art-Agent: 예술적 관점
├── 🔬 Science-Agent: 기술적 관점
├── 📚 History-Agent: 역사적 패턴
├── 🎮 Game-Agent: 게이미피케이션
└── 🧘 Philosophy-Agent: 윤리적 고려

→ 예상치 못한 조합에서 혁신 탄생
```

### 9. 🪞 메타 관찰자 (Meta Observer)
다른 에이전트들을 관찰하고 코칭하는 에이전트

```
Working Agents:
├── Agent A (작업 중)
├── Agent B (작업 중)
└── Agent C (작업 중)

Meta-Observer:
├── 패턴 감지: "A와 B가 중복 작업 중"
├── 개입: "B는 다른 방향 시도해봐"
├── 조언: "C의 접근법을 A도 참고해"
└── 학습: 성공 패턴 기록

팀 전체 효율성 향상
```

### 10. ⏰ 시간 분리 협업 (Time-Horizon Split)
같은 문제를 다른 시간 관점으로 접근

```
태스크: "비즈니스 전략"

├── 🏃 Sprint-Agent: 다음 주 할 일
├── 🚶 Quarter-Agent: 분기 계획
├── 🧘 Year-Agent: 연간 비전
└── 🔮 Decade-Agent: 장기 트렌드

→ 단기-장기 균형 잡힌 전략
```

### 11. 🎰 태스크 경매 (Task Auction)
에이전트가 자신감 기반으로 태스크에 입찰

```
Task: "복잡한 API 설계"

Bids:
├── code-bot: 신뢰도 92%, 예상 시간 2h
├── watson: 신뢰도 65%, 예상 시간 4h
└── temp-agent: 신뢰도 78%, 예상 시간 3h

→ code-bot 낙찰 (최고 신뢰도)
→ 실패 시 차순위 시도
```

### 12. 🧠 공유 메모리 실시간 동기화

```
Shared Memory Pool:
┌────────────────────────────────────────┐
│  discoveries/                          │
│  ├── agent-a-finding-1.md             │
│  ├── agent-b-insight-2.md             │
│  └── agent-c-connection-3.md          │
│                                        │
│  모든 에이전트가 실시간 읽기/쓰기        │
│  → 발견 즉시 공유 → 시너지              │
└────────────────────────────────────────┘
```

---

## 통합

이 스킬은 다음 스킬들의 기능을 통합:
- **agent-council** — 에이전트 생성 패턴
- **agent-orchestrator** — 태스크 분해 및 조율 패턴

기존 스킬들과 함께 사용 가능.

---

## 트리거 키워드

- `어벤저스 어셈블`
- `avengers assemble`
- `agent-avengers`
- `멀티에이전트 자동화`
- `에이전트 팀 구성`

---

## 예시 프롬프트

```
"어벤저스 어셈블! 다음 작업을 팀으로 처리해줘: [작업 설명]"

"avengers assemble - 이 프로젝트를 병렬로 진행해줘"

"멀티에이전트로 자동 처리해줘: [복잡한 요청]"
```

## [Additional Markdown]

### ANNOUNCEMENT.md

# 🦸 Agent Avengers - 멀티에이전트 오케스트레이션 스킬

안녕하세요! 새로운 스킬을 만들어서 공유합니다.

## 뭐하는 스킬?

**agent-council + agent-orchestrator의 장점을 하나로!**

복잡한 태스크를 자동으로:
1. 서브태스크로 분해
2. 전문 에이전트 팀 구성
3. 병렬/순차 실행
4. 결과 통합

## 핵심 기능

### 4가지 에이전트 모드
- 🔷 **기존 에이전트** — 등록된 에이전트 활용 (watson, picasso 등)
- 🔶 **임시 스폰** — 일회성 서브에이전트
- 🟣 **멀티 프로필** — 다른 OpenClaw 봇 인스턴스 참여!
- 🔷🔶🟣 **풀 하이브리드** — 전부 조합

### 12가지 창발적 협업 패턴
- 🗳️ 경쟁 드래프트 — 여러 에이전트가 독립 수행 → 최고안 선택
- ⚔️ 적대적 협력 — Creator vs Critic 핑퐁
- 🧬 진화적 선택 — 솔루션 교배/진화
- 🐝 스웜 인텔리전스 — 마이크로 에이전트 다수
- 🪞 메타 관찰자 — 팀 코칭 에이전트
- ... 외 7개

### 포함된 스크립트
```
scripts/
├── assemble.py     # 태스크 분해 + 계획 생성
├── execute.py      # 실행 명령어 생성
├── monitor.py      # 진행 상황 모니터링
└── consolidate.py  # 결과 통합
```

## 사용 예시

```
"어벤저스 어셈블! A사, B사, C사 경쟁 분석해서 비교 리포트 만들어줘"

→ 자동으로:
  🔬 Researcher x3 (병렬 조사)
  🔧 Integrator x1 (결과 통합)
  📄 최종 리포트 전달
```

## 피드백 요청

- 실제 사용해보시고 피드백 주세요!
- 빠진 협업 패턴이나 개선 아이디어 환영
- 버그 제보도 감사히 받습니다

---

**제작:** 카라얀 🪄
**버전:** 1.0.0

### README-kr.md

# Agent Avengers

🦸 **올인원 멀티에이전트 오케스트레이션**

## 설치

이미 설치됨: `~/.openclaw/workspace/skills/agent-avengers/`

## 사용법

```
어벤저스 어셈블! [복잡한 태스크 설명]
```

## 예시

```
어벤저스 어셈블! A사, B사, C사 경쟁 분석해서 비교 리포트 만들어줘
```

## 작동 방식

1. **분해** — 태스크를 서브태스크로 분할
2. **구성** — 각 서브태스크에 전문 에이전트 할당
3. **실행** — 병렬/순차 실행
4. **통합** — 결과 수집 및 병합
5. **보고** — 최종 산출물 전달

## 에이전트 타입

| 타입 | 역할 |
|------|------|
| 🔬 Researcher | 조사, 데이터 수집 |
| 🔍 Analyst | 분석, 패턴 발견 |
| 🖊️ Writer | 문서 작성 |
| 💻 Coder | 코드 구현 |
| ✅ Reviewer | 품질 검토 |
| 🔧 Integrator | 결과 통합 |

## 설정

`avengers.yaml`:
```yaml
maxAgents: 5
timeoutMinutes: 120
retryCount: 2
defaultModel: sonnet
```

## 라이선스

MIT

### README.md

# Agent Avengers

🦸 **All-in-One Multi-Agent Orchestration**

> [한국어 README](./README-kr.md)

## Installation

```bash
clawhub install agent-avengers
```

Or clone directly:
```bash
git clone https://github.com/oozoofrog/agent-avengers.git ~/.openclaw/workspace/skills/agent-avengers
```

## Usage

```
Avengers assemble! [complex task description]
```

## Examples

```
Avengers assemble! Analyze competitors A, B, and C, then create a comparison report
```

```
Avengers assemble! Build a full-stack todo app with React frontend and Node.js backend
```

## How It Works

1. **Decompose** — Break down the task into subtasks
2. **Compose** — Assign specialized agents to each subtask
3. **Execute** — Run in parallel or sequential order
4. **Consolidate** — Collect and merge results
5. **Report** — Deliver final output

## Agent Types

| Type | Role |
|------|------|
| 🔬 Researcher | Investigation, data collection |
| 🔍 Analyst | Analysis, pattern discovery |
| 🖊️ Writer | Documentation, content creation |
| 💻 Coder | Code implementation |
| ✅ Reviewer | Quality review |
| 🔧 Integrator | Result consolidation |

## Agent Modes

| Mode | Description |
|------|-------------|
| 🔷 Existing | Use registered agents (watson, picasso, etc.) |
| 🔶 Spawned | Create one-off sub-agents on demand |
| 🟣 Multi-Profile | Involve other OpenClaw bot instances |
| 🔷🔶🟣 Hybrid | Combine all modes (recommended) |

## Emergent Collaboration Patterns

- 🗳️ **Competitive Draft** — Multiple agents work independently, best solution wins
- 🎭 **Role Rotation** — Agents swap roles each round
- ⚔️ **Adversarial Collaboration** — Creator vs Critic iterations
- 🧬 **Evolutionary Selection** — Solutions crossbreed and evolve
- 🐝 **Swarm Intelligence** — Many micro-agents tackle small chunks
- 🔗 **Chain Relay** — Output → Input chaining
- 💭 **Consensus Protocol** — Unanimous agreement required
- 🎪 **Cross-Domain Jam** — Combine different expertise areas
- 🪞 **Meta Observer** — Agent watches and coaches the team
- ⏰ **Temporal Split** — Short/mid/long-term parallel approaches
- 🎰 **Task Auction** — Confidence-based bidding
- 🧠 **Shared Memory** — Real-time discovery sharing

## Configuration

`avengers.yaml`:
```yaml
maxAgents: 5
timeoutMinutes: 120
retryCount: 2
defaultModel: sonnet
```

## Scripts

| Script | Description |
|--------|-------------|
| `scripts/assemble.py` | Task decomposition & plan generation |
| `scripts/execute.py` | Generate execution commands |
| `scripts/monitor.py` | Progress monitoring (supports --watch) |
| `scripts/consolidate.py` | Result consolidation |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oozoofrog",
  "slug": "agent-avengers",
  "displayName": "Agent Avengers",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770401158581,
    "commit": "https://github.com/openclaw/skills/commit/445e2a15d6a58857c3187296e05e08e2cecec095"
  },
  "history": []
}
```

### examples/app-development.json

```json
{
  "task": "날씨 앱 개발",
  "subtasks": [
    {
      "description": "날씨 앱 요구사항 분석: 기능 정의, 사용자 시나리오, 기술 스택 선정",
      "type": "analyst",
      "expected_output": "요구사항 명세서",
      "dependencies": [],
      "mode": "spawn"
    },
    {
      "description": "프론트엔드 UI 개발: React/HTML로 날씨 표시 화면 구현",
      "type": "coder",
      "expected_output": "프론트엔드 코드",
      "dependencies": ["agent_00"],
      "mode": "spawn"
    },
    {
      "description": "백엔드 API 연동: 날씨 API 호출 및 데이터 처리 로직 구현",
      "type": "coder",
      "expected_output": "백엔드/API 코드",
      "dependencies": ["agent_00"],
      "mode": "spawn"
    },
    {
      "description": "코드 리뷰: 프론트엔드/백엔드 코드 품질 검토 및 개선점 제안",
      "type": "reviewer",
      "expected_output": "코드 리뷰 리포트",
      "dependencies": ["agent_01", "agent_02"],
      "mode": "spawn"
    },
    {
      "description": "통합 및 테스트: 프론트/백엔드 통합, 기능 테스트, 최종 검증",
      "type": "integrator",
      "expected_output": "완성된 앱 + 테스트 결과",
      "dependencies": ["agent_03"],
      "mode": "spawn"
    }
  ]
}
```

### examples/competitor-analysis.json

```json
{
  "task": "경쟁사 A, B, C 분석해서 비교 리포트 만들기",
  "subtasks": [
    {
      "description": "A사 경쟁 분석: 회사 개요, 주요 제품, 시장 포지션, 강점/약점 조사",
      "type": "researcher",
      "expected_output": "A사 분석 리포트 (마크다운)",
      "dependencies": [],
      "mode": "spawn"
    },
    {
      "description": "B사 경쟁 분석: 회사 개요, 주요 제품, 시장 포지션, 강점/약점 조사",
      "type": "researcher",
      "expected_output": "B사 분석 리포트 (마크다운)",
      "dependencies": [],
      "mode": "spawn"
    },
    {
      "description": "C사 경쟁 분석: 회사 개요, 주요 제품, 시장 포지션, 강점/약점 조사",
      "type": "researcher",
      "expected_output": "C사 분석 리포트 (마크다운)",
      "dependencies": [],
      "mode": "spawn"
    },
    {
      "description": "A, B, C사 분석 결과를 종합하여 비교 리포트 작성",
      "type": "integrator",
      "expected_output": "3사 비교 분석 최종 리포트",
      "dependencies": ["agent_00", "agent_01", "agent_02"],
      "mode": "spawn"
    }
  ]
}
```

### package.json

```json
{
  "name": "agent-avengers",
  "version": "1.0.0",
  "description": "올인원 멀티에이전트 오케스트레이션 - 자동 분해, 생성, 실행, 통합",
  "author": "oozoofrog",
  "keywords": ["multi-agent", "orchestration", "automation", "avengers"],
  "openclaw": {
    "emoji": "🦸",
    "category": "automation",
    "triggers": [
      "어벤저스 어셈블",
      "avengers assemble", 
      "agent-avengers",
      "멀티에이전트 자동화",
      "에이전트 팀"
    ]
  },
  "config": {
    "maxAgents": 5,
    "timeoutMinutes": 120,
    "retryCount": 2,
    "defaultModel": "sonnet",
    "cleanupOnComplete": true
  }
}
```

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

### scripts/assemble.py

```python
#!/usr/bin/env python3
"""
Agent Avengers - Assemble Script
태스크 분해 → 에이전트 배정 → 스폰/디스패치
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

# 워크스페이스 경로
WORKSPACE = os.environ.get("AVENGERS_WORKSPACE", os.path.expanduser("~/.openclaw/workspace"))
MISSION_DIR = Path(WORKSPACE) / "avengers-missions"

# 에이전트 타입 정의
AGENT_TYPES = {
    "researcher": {
        "emoji": "🔬",
        "model": "sonnet",
        "timeout": 1800,
        "keywords": ["조사", "리서치", "검색", "수집", "분석"]
    },
    "analyst": {
        "emoji": "🔍",
        "model": "opus",
        "timeout": 1200,
        "keywords": ["분석", "패턴", "인사이트", "평가"]
    },
    "writer": {
        "emoji": "🖊️",
        "model": "sonnet",
        "timeout": 900,
        "keywords": ["작성", "문서", "리포트", "콘텐츠", "글"]
    },
    "coder": {
        "emoji": "💻",
        "model": "opus",
        "timeout": 2400,
        "keywords": ["코드", "개발", "구현", "API", "프로그래밍"]
    },
    "reviewer": {
        "emoji": "✅",
        "model": "opus",
        "timeout": 600,
        "keywords": ["검토", "리뷰", "피드백", "확인"]
    },
    "integrator": {
        "emoji": "🔧",
        "model": "sonnet",
        "timeout": 900,
        "keywords": ["통합", "병합", "조합", "최종"]
    }
}


def create_mission(task_description: str) -> dict:
    """미션 생성 및 초기화"""
    mission_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    mission_path = MISSION_DIR / mission_id
    mission_path.mkdir(parents=True, exist_ok=True)
    
    # 서브 디렉토리 생성
    (mission_path / "agents").mkdir(exist_ok=True)
    (mission_path / "outputs").mkdir(exist_ok=True)
    (mission_path / "logs").mkdir(exist_ok=True)
    
    mission = {
        "id": mission_id,
        "path": str(mission_path),
        "task": task_description,
        "status": "initializing",
        "created_at": datetime.now().isoformat(),
        "agents": [],
        "subtasks": []
    }
    
    # 미션 파일 저장
    with open(mission_path / "mission.json", "w") as f:
        json.dump(mission, f, indent=2, ensure_ascii=False)
    
    return mission


def detect_agent_type(subtask: str) -> str:
    """서브태스크 설명에서 에이전트 타입 추론"""
    subtask_lower = subtask.lower()
    
    for agent_type, config in AGENT_TYPES.items():
        for keyword in config["keywords"]:
            if keyword in subtask_lower:
                return agent_type
    
    return "researcher"  # 기본값


def decompose_task(task: str) -> list:
    """
    태스크를 서브태스크로 분해
    실제로는 LLM을 호출해야 하지만, 여기선 구조만 정의
    """
    # 이 부분은 실제로는 OpenClaw 세션에서 LLM이 처리
    # 스크립트에서는 구조화된 입력을 받음
    return []


def create_agent_config(subtask: dict, mission_id: str, index: int) -> dict:
    """에이전트 설정 생성"""
    agent_type = subtask.get("type") or detect_agent_type(subtask["description"])
    type_config = AGENT_TYPES.get(agent_type, AGENT_TYPES["researcher"])
    
    agent_id = f"{mission_id}_agent_{index:02d}"
    
    return {
        "id": agent_id,
        "type": agent_type,
        "emoji": type_config["emoji"],
        "model": subtask.get("model") or type_config["model"],
        "timeout": subtask.get("timeout") or type_config["timeout"],
        "description": subtask["description"],
        "inputs": subtask.get("inputs", []),
        "expected_output": subtask.get("expected_output", ""),
        "dependencies": subtask.get("dependencies", []),
        "status": "pending",
        "mode": subtask.get("mode", "spawn")  # spawn | existing | profile
    }


def generate_spawn_command(agent: dict, mission_path: str) -> dict:
    """sessions_spawn 호출용 파라미터 생성"""
    
    prompt = f"""
# 🦸 Avengers Mission

## 당신의 역할
{agent['emoji']} {agent['type'].upper()} 에이전트

## 태스크
{agent['description']}

## 입력 데이터
{json.dumps(agent['inputs'], ensure_ascii=False) if agent['inputs'] else '없음'}

## 기대 출력
{agent['expected_output'] or '태스크 완료 보고'}

## 출력 위치
{mission_path}/outputs/{agent['id']}.md

## 완료 시
1. 결과를 위 경로에 저장
2. "MISSION_COMPLETE: {agent['id']}" 메시지 출력
"""
    
    return {
        "task": prompt,
        "model": agent["model"],
        "runTimeoutSeconds": agent["timeout"],
        "cleanup": "keep",  # 결과 확인을 위해 유지
        "label": agent["id"]
    }


def generate_send_command(agent: dict, existing_agent_id: str) -> dict:
    """sessions_send 호출용 파라미터 생성 (기존 에이전트용)"""
    
    message = f"""
# 🦸 Avengers Mission 요청

## 태스크
{agent['description']}

## 입력 데이터
{json.dumps(agent['inputs'], ensure_ascii=False) if agent['inputs'] else '없음'}

## 기대 출력
{agent['expected_output'] or '태스크 완료 보고'}

## 완료 시
"MISSION_COMPLETE: {agent['id']}" 라고 알려줘
"""
    
    return {
        "label": existing_agent_id,
        "message": message,
        "timeoutSeconds": agent["timeout"]
    }


def save_execution_plan(mission: dict, agents: list) -> str:
    """실행 계획 저장"""
    mission_path = Path(mission["path"])
    
    # 의존성 기반 실행 순서 계산
    phases = []
    remaining = agents.copy()
    completed_ids = set()
    
    while remaining:
        # 의존성이 모두 해결된 에이전트 찾기
        ready = [a for a in remaining if all(d in completed_ids for d in a["dependencies"])]
        
        if not ready:
            # 순환 의존성 또는 오류
            ready = remaining[:1]
        
        phases.append(ready)
        for a in ready:
            completed_ids.add(a["id"])
            remaining.remove(a)
    
    plan = {
        "mission_id": mission["id"],
        "total_agents": len(agents),
        "phases": [
            {
                "phase": i + 1,
                "parallel": len(phase) > 1,
                "agents": [
                    {
                        "id": a["id"],
                        "type": a["type"],
                        "emoji": a["emoji"],
                        "mode": a["mode"],
                        "description": a["description"][:50] + "..." if len(a["description"]) > 50 else a["description"]
                    }
                    for a in phase
                ]
            }
            for i, phase in enumerate(phases)
        ],
        "commands": []
    }
    
    # 각 에이전트별 명령어 생성
    for agent in agents:
        if agent["mode"] == "spawn":
            cmd = generate_spawn_command(agent, str(mission_path))
            plan["commands"].append({
                "agent_id": agent["id"],
                "type": "spawn",
                "params": cmd
            })
        elif agent["mode"] == "existing":
            existing_id = agent.get("existing_agent_id", agent["type"])
            cmd = generate_send_command(agent, existing_id)
            plan["commands"].append({
                "agent_id": agent["id"],
                "type": "send",
                "params": cmd
            })
    
    # 계획 저장
    with open(mission_path / "execution_plan.json", "w") as f:
        json.dump(plan, f, indent=2, ensure_ascii=False)
    
    return str(mission_path / "execution_plan.json")


def print_plan_summary(plan_path: str):
    """실행 계획 요약 출력"""
    with open(plan_path) as f:
        plan = json.load(f)
    
    print("\n" + "="*60)
    print("🦸 AVENGERS ASSEMBLE - 실행 계획")
    print("="*60)
    print(f"미션 ID: {plan['mission_id']}")
    print(f"총 에이전트: {plan['total_agents']}명")
    print()
    
    for phase in plan["phases"]:
        parallel_tag = "⚡ 병렬" if phase["parallel"] else "➡️ 순차"
        print(f"Phase {phase['phase']} ({parallel_tag}):")
        for agent in phase["agents"]:
            mode_icon = "🔶" if agent["mode"] == "spawn" else "🔷"
            print(f"  {agent['emoji']} {agent['id']}: {agent['description']}")
        print()
    
    print("="*60)
    print(f"📄 상세 계획: {plan_path}")
    print("🚀 실행하려면: python3 scripts/execute.py --mission {mission_id}")
    print("="*60)


def main():
    parser = argparse.ArgumentParser(description="Agent Avengers - Assemble")
    parser.add_argument("--task", "-t", help="태스크 설명")
    parser.add_argument("--subtasks", "-s", help="서브태스크 JSON 파일")
    parser.add_argument("--interactive", "-i", action="store_true", help="대화형 모드")
    
    args = parser.parse_args()
    
    if args.subtasks:
        # JSON 파일에서 서브태스크 로드
        with open(args.subtasks) as f:
            data = json.load(f)
        
        task = data.get("task", "Avengers Mission")
        subtasks = data.get("subtasks", [])
        
    elif args.task:
        print("⚠️  태스크만 제공됨. 서브태스크는 OpenClaw 세션에서 분해 필요.")
        task = args.task
        subtasks = []
        
    else:
        print("사용법:")
        print("  python3 assemble.py --subtasks mission.json")
        print("  python3 assemble.py --task '복잡한 작업 설명'")
        sys.exit(1)
    
    # 미션 생성
    mission = create_mission(task)
    print(f"📁 미션 생성: {mission['id']}")
    
    if subtasks:
        # 에이전트 설정 생성
        agents = [
            create_agent_config(st, mission["id"], i)
            for i, st in enumerate(subtasks)
        ]
        
        # 실행 계획 저장
        plan_path = save_execution_plan(mission, agents)
        
        # 요약 출력
        print_plan_summary(plan_path)
    else:
        print(f"\n📝 서브태스크 정의 필요:")
        print(f"   {mission['path']}/subtasks.json 생성 후")
        print(f"   python3 assemble.py --subtasks {mission['path']}/subtasks.json")


if __name__ == "__main__":
    main()
```

### scripts/consolidate.py

```python
#!/usr/bin/env python3
"""
Agent Avengers - Consolidate Script
에이전트 결과 수집, 검증, 통합
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

WORKSPACE = os.environ.get("AVENGERS_WORKSPACE", os.path.expanduser("~/.openclaw/workspace"))
MISSION_DIR = Path(WORKSPACE) / "avengers-missions"


def load_mission(mission_id: str) -> tuple:
    """미션 및 실행 계획 로드"""
    mission_path = MISSION_DIR / mission_id
    
    with open(mission_path / "mission.json") as f:
        mission = json.load(f)
    
    with open(mission_path / "execution_plan.json") as f:
        plan = json.load(f)
    
    return mission, plan


def collect_outputs(mission_path: Path, plan: dict) -> list:
    """에이전트 출력 수집"""
    outputs_dir = mission_path / "outputs"
    results = []
    
    for cmd in plan.get("commands", []):
        agent_id = cmd["agent_id"]
        output_file = outputs_dir / f"{agent_id}.md"
        
        if output_file.exists():
            with open(output_file) as f:
                content = f.read()
            
            results.append({
                "agent_id": agent_id,
                "status": "completed",
                "content": content,
                "file": str(output_file),
                "size": len(content)
            })
        else:
            results.append({
                "agent_id": agent_id,
                "status": "missing",
                "content": None,
                "file": str(output_file),
                "size": 0
            })
    
    return results


def validate_outputs(results: list) -> dict:
    """출력 검증"""
    validation = {
        "total": len(results),
        "completed": 0,
        "missing": 0,
        "empty": 0,
        "issues": []
    }
    
    for r in results:
        if r["status"] == "missing":
            validation["missing"] += 1
            validation["issues"].append(f"누락: {r['agent_id']}")
        elif r["size"] == 0:
            validation["empty"] += 1
            validation["issues"].append(f"빈 파일: {r['agent_id']}")
        else:
            validation["completed"] += 1
    
    validation["success"] = validation["completed"] == validation["total"]
    
    return validation


def generate_summary(mission: dict, results: list, validation: dict) -> str:
    """통합 리포트 생성"""
    
    report = f"""# 🦸 Avengers Mission Report

## 미션 정보
- **ID:** {mission['id']}
- **태스크:** {mission['task']}
- **생성:** {mission['created_at']}
- **완료:** {datetime.now().isoformat()}

## 실행 결과
- **총 에이전트:** {validation['total']}
- **완료:** {validation['completed']}
- **누락:** {validation['missing']}
- **빈 결과:** {validation['empty']}
- **성공 여부:** {'✅ 성공' if validation['success'] else '⚠️ 일부 실패'}

"""

    if validation["issues"]:
        report += "### ⚠️ 이슈\n"
        for issue in validation["issues"]:
            report += f"- {issue}\n"
        report += "\n"

    report += "---\n\n## 에이전트별 결과\n\n"
    
    for r in results:
        if r["status"] == "completed" and r["content"]:
            report += f"### {r['agent_id']}\n\n"
            report += r["content"]
            report += "\n\n---\n\n"
        else:
            report += f"### {r['agent_id']}\n\n"
            report += f"*결과 없음 ({r['status']})*\n\n---\n\n"
    
    report += f"""
## 메타데이터

```json
{json.dumps({
    "mission_id": mission["id"],
    "completed_at": datetime.now().isoformat(),
    "validation": validation
}, indent=2, ensure_ascii=False)}
```
"""
    
    return report


def update_mission_status(mission_path: Path, status: str, updates: dict = None):
    """미션 상태 업데이트"""
    with open(mission_path / "mission.json") as f:
        mission = json.load(f)
    
    mission["status"] = status
    mission["completed_at"] = datetime.now().isoformat()
    
    if updates:
        mission.update(updates)
    
    with open(mission_path / "mission.json", "w") as f:
        json.dump(mission, f, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(description="Agent Avengers - Consolidate")
    parser.add_argument("--mission", "-m", required=True, help="미션 ID")
    parser.add_argument("--output", "-o", help="출력 파일 경로")
    parser.add_argument("--force", "-f", action="store_true", help="미완료 에이전트 무시")
    parser.add_argument("--json", "-j", action="store_true", help="JSON 출력")
    
    args = parser.parse_args()
    
    try:
        mission, plan = load_mission(args.mission)
    except FileNotFoundError:
        print(f"❌ 미션을 찾을 수 없습니다: {args.mission}")
        sys.exit(1)
    
    mission_path = Path(mission["path"])
    
    print(f"\n🔧 결과 수집 중: {args.mission}")
    
    # 결과 수집
    results = collect_outputs(mission_path, plan)
    
    # 검증
    validation = validate_outputs(results)
    
    print(f"   완료: {validation['completed']}/{validation['total']}")
    
    if not validation["success"] and not args.force:
        print("\n⚠️  일부 에이전트가 완료되지 않았습니다:")
        for issue in validation["issues"]:
            print(f"   - {issue}")
        print("\n   --force 옵션으로 강제 통합 가능")
        sys.exit(1)
    
    # 리포트 생성
    report = generate_summary(mission, results, validation)
    
    # 저장
    if args.output:
        output_path = Path(args.output)
    else:
        output_path = mission_path / "FINAL_REPORT.md"
    
    with open(output_path, "w") as f:
        f.write(report)
    
    # 상태 업데이트
    update_mission_status(mission_path, "completed", {
        "validation": validation
    })
    
    if args.json:
        print(json.dumps({
            "mission_id": mission["id"],
            "report_path": str(output_path),
            "validation": validation
        }, indent=2, ensure_ascii=False))
    else:
        print(f"\n✅ 통합 완료!")
        print(f"📄 리포트: {output_path}")
        print(f"\n{'='*60}")
        print("미션 요약:")
        print(f"  - 총 에이전트: {validation['total']}")
        print(f"  - 성공: {validation['completed']}")
        print(f"  - 상태: {'✅ 완료' if validation['success'] else '⚠️ 부분 완료'}")
        print(f"{'='*60}")


if __name__ == "__main__":
    main()
```

### scripts/execute.py

```python
#!/usr/bin/env python3
"""
Agent Avengers - Execute Script
실행 계획에 따라 에이전트 스폰/디스패치 실행
"""

import json
import os
import sys
import time
import argparse
from datetime import datetime
from pathlib import Path

WORKSPACE = os.environ.get("AVENGERS_WORKSPACE", os.path.expanduser("~/.openclaw/workspace"))
MISSION_DIR = Path(WORKSPACE) / "avengers-missions"


def load_mission(mission_id: str) -> tuple:
    """미션 및 실행 계획 로드"""
    mission_path = MISSION_DIR / mission_id
    
    with open(mission_path / "mission.json") as f:
        mission = json.load(f)
    
    with open(mission_path / "execution_plan.json") as f:
        plan = json.load(f)
    
    return mission, plan


def update_mission_status(mission_path: Path, status: str, updates: dict = None):
    """미션 상태 업데이트"""
    with open(mission_path / "mission.json") as f:
        mission = json.load(f)
    
    mission["status"] = status
    mission["updated_at"] = datetime.now().isoformat()
    
    if updates:
        mission.update(updates)
    
    with open(mission_path / "mission.json", "w") as f:
        json.dump(mission, f, indent=2, ensure_ascii=False)


def log_event(mission_path: Path, event: str, data: dict = None):
    """이벤트 로깅"""
    log_file = mission_path / "logs" / "execution.jsonl"
    
    entry = {
        "timestamp": datetime.now().isoformat(),
        "event": event,
        "data": data or {}
    }
    
    with open(log_file, "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def generate_openclaw_commands(plan: dict) -> list:
    """OpenClaw에서 실행할 명령어 생성"""
    commands = []
    
    for phase in plan["phases"]:
        phase_commands = []
        
        for agent in phase["agents"]:
            # 해당 에이전트의 명령어 찾기
            cmd_info = next(
                (c for c in plan["commands"] if c["agent_id"] == agent["id"]),
                None
            )
            
            if cmd_info:
                if cmd_info["type"] == "spawn":
                    phase_commands.append({
                        "type": "spawn",
                        "agent_id": agent["id"],
                        "code": f"""sessions_spawn({{
  task: `{cmd_info['params']['task']}`,
  model: "{cmd_info['params']['model']}",
  runTimeoutSeconds: {cmd_info['params']['runTimeoutSeconds']},
  cleanup: "{cmd_info['params']['cleanup']}",
  label: "{cmd_info['params']['label']}"
}})"""
                    })
                    
                elif cmd_info["type"] == "send":
                    phase_commands.append({
                        "type": "send",
                        "agent_id": agent["id"],
                        "code": f"""sessions_send({{
  label: "{cmd_info['params']['label']}",
  message: `{cmd_info['params']['message']}`,
  timeoutSeconds: {cmd_info['params']['timeoutSeconds']}
}})"""
                    })
        
        commands.append({
            "phase": phase["phase"],
            "parallel": phase["parallel"],
            "commands": phase_commands
        })
    
    return commands


def print_execution_script(commands: list, mission_id: str):
    """실행 스크립트 출력"""
    print("\n" + "="*70)
    print("🦸 AVENGERS EXECUTE - OpenClaw 실행 명령어")
    print("="*70)
    print(f"미션: {mission_id}")
    print()
    print("아래 명령어들을 OpenClaw 세션에서 순서대로 실행하세요:")
    print("-"*70)
    
    for phase_info in commands:
        phase = phase_info["phase"]
        parallel = phase_info["parallel"]
        cmds = phase_info["commands"]
        
        print(f"\n### Phase {phase} {'(병렬 실행)' if parallel else '(순차 실행)'}")
        print()
        
        if parallel:
            print("// 아래 명령어들을 동시에 실행")
        
        for cmd in cmds:
            print(f"// {cmd['agent_id']}")
            print(cmd["code"])
            print()
        
        if phase_info != commands[-1]:
            print("// ⏳ 위 에이전트들 완료 대기 후 다음 Phase 진행")
            print("// sessions_list({ kinds: ['spawn'], messageLimit: 1 })")
    
    print("-"*70)
    print("\n📊 진행 모니터링:")
    print(f"   python3 scripts/monitor.py --mission {mission_id}")
    print("\n📦 결과 통합:")
    print(f"   python3 scripts/consolidate.py --mission {mission_id}")
    print("="*70)


def save_execution_script(commands: list, mission_path: Path):
    """실행 스크립트를 파일로 저장"""
    script_path = mission_path / "execute_commands.md"
    
    with open(script_path, "w") as f:
        f.write("# Avengers Execute Commands\n\n")
        f.write("OpenClaw 세션에서 아래 명령어들을 실행하세요.\n\n")
        
        for phase_info in commands:
            phase = phase_info["phase"]
            parallel = phase_info["parallel"]
            cmds = phase_info["commands"]
            
            f.write(f"## Phase {phase} {'(병렬)' if parallel else '(순차)'}\n\n")
            
            for cmd in cmds:
                f.write(f"### {cmd['agent_id']}\n\n")
                f.write("```javascript\n")
                f.write(cmd["code"])
                f.write("\n```\n\n")
    
    return script_path


def main():
    parser = argparse.ArgumentParser(description="Agent Avengers - Execute")
    parser.add_argument("--mission", "-m", required=True, help="미션 ID")
    parser.add_argument("--dry-run", "-d", action="store_true", help="명령어만 출력")
    parser.add_argument("--save", "-s", action="store_true", help="스크립트 파일 저장")
    
    args = parser.parse_args()
    
    try:
        mission, plan = load_mission(args.mission)
    except FileNotFoundError:
        print(f"❌ 미션을 찾을 수 없습니다: {args.mission}")
        print(f"   경로: {MISSION_DIR / args.mission}")
        sys.exit(1)
    
    mission_path = Path(mission["path"])
    
    # 실행 명령어 생성
    commands = generate_openclaw_commands(plan)
    
    # 실행 시작 로깅
    log_event(mission_path, "execution_started", {
        "total_phases": len(commands),
        "total_agents": plan["total_agents"]
    })
    
    # 상태 업데이트
    update_mission_status(mission_path, "executing")
    
    # 명령어 출력
    print_execution_script(commands, args.mission)
    
    # 파일 저장
    if args.save:
        script_path = save_execution_script(commands, mission_path)
        print(f"\n📄 스크립트 저장됨: {script_path}")


if __name__ == "__main__":
    main()
```

### scripts/monitor.py

```python
#!/usr/bin/env python3
"""
Agent Avengers - Monitor Script
에이전트 진행 상황 모니터링
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

WORKSPACE = os.environ.get("AVENGERS_WORKSPACE", os.path.expanduser("~/.openclaw/workspace"))
MISSION_DIR = Path(WORKSPACE) / "avengers-missions"


def load_mission(mission_id: str) -> tuple:
    """미션 및 실행 계획 로드"""
    mission_path = MISSION_DIR / mission_id
    
    with open(mission_path / "mission.json") as f:
        mission = json.load(f)
    
    plan_file = mission_path / "execution_plan.json"
    plan = None
    if plan_file.exists():
        with open(plan_file) as f:
            plan = json.load(f)
    
    return mission, plan


def check_agent_outputs(mission_path: Path, plan: dict) -> list:
    """에이전트 출력 파일 확인"""
    outputs_dir = mission_path / "outputs"
    results = []
    
    if not plan:
        return results
    
    for cmd in plan.get("commands", []):
        agent_id = cmd["agent_id"]
        output_file = outputs_dir / f"{agent_id}.md"
        
        status = "pending"
        output_size = 0
        
        if output_file.exists():
            status = "completed"
            output_size = output_file.stat().st_size
        
        results.append({
            "agent_id": agent_id,
            "status": status,
            "output_file": str(output_file),
            "output_size": output_size
        })
    
    return results


def read_logs(mission_path: Path, limit: int = 20) -> list:
    """실행 로그 읽기"""
    log_file = mission_path / "logs" / "execution.jsonl"
    
    if not log_file.exists():
        return []
    
    logs = []
    with open(log_file) as f:
        for line in f:
            if line.strip():
                logs.append(json.loads(line))
    
    return logs[-limit:]


def print_status(mission: dict, plan: dict, agent_results: list, logs: list):
    """상태 출력"""
    print("\n" + "="*70)
    print("🦸 AVENGERS MONITOR - 미션 상태")
    print("="*70)
    
    print(f"\n📋 미션 정보:")
    print(f"   ID: {mission['id']}")
    print(f"   상태: {mission['status']}")
    print(f"   생성: {mission['created_at']}")
    if mission.get('updated_at'):
        print(f"   업데이트: {mission['updated_at']}")
    
    if plan:
        print(f"\n📊 에이전트 현황:")
        
        completed = sum(1 for r in agent_results if r["status"] == "completed")
        total = len(agent_results)
        
        print(f"   진행률: {completed}/{total} ({completed/total*100:.0f}%)")
        print()
        
        # 진행바
        bar_width = 40
        filled = int(bar_width * completed / total) if total > 0 else 0
        bar = "█" * filled + "░" * (bar_width - filled)
        print(f"   [{bar}]")
        print()
        
        # 에이전트별 상태
        for phase in plan["phases"]:
            print(f"   Phase {phase['phase']}:")
            for agent in phase["agents"]:
                result = next((r for r in agent_results if r["agent_id"] == agent["id"]), None)
                if result:
                    status_icon = "✅" if result["status"] == "completed" else "⏳"
                    size_info = f"({result['output_size']} bytes)" if result["status"] == "completed" else ""
                    print(f"     {status_icon} {agent['emoji']} {agent['id']} {size_info}")
            print()
    
    if logs:
        print(f"📜 최근 로그 (최대 5개):")
        for log in logs[-5:]:
            print(f"   [{log['timestamp'][:19]}] {log['event']}")
    
    print("\n" + "="*70)
    
    # 다음 단계 안내
    if plan:
        if completed == total:
            print("🎉 모든 에이전트 완료!")
            print(f"📦 결과 통합: python3 scripts/consolidate.py --mission {mission['id']}")
        else:
            print("⏳ 진행 중...")
            print(f"🔄 새로고침: python3 scripts/monitor.py --mission {mission['id']}")
    
    print("="*70)


def watch_mode(mission_id: str, interval: int = 10):
    """실시간 모니터링 모드"""
    import time
    
    print(f"👀 실시간 모니터링 시작 (갱신 간격: {interval}초)")
    print("   종료하려면 Ctrl+C")
    
    try:
        while True:
            os.system('clear' if os.name == 'posix' else 'cls')
            
            mission, plan = load_mission(mission_id)
            mission_path = Path(mission["path"])
            agent_results = check_agent_outputs(mission_path, plan)
            logs = read_logs(mission_path)
            
            print_status(mission, plan, agent_results, logs)
            print(f"\n⏰ 다음 갱신: {interval}초 후...")
            
            # 완료 확인
            if plan:
                completed = sum(1 for r in agent_results if r["status"] == "completed")
                if completed == len(agent_results):
                    print("\n🎉 미션 완료! 모니터링 종료.")
                    break
            
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n\n👋 모니터링 종료")


def main():
    parser = argparse.ArgumentParser(description="Agent Avengers - Monitor")
    parser.add_argument("--mission", "-m", required=True, help="미션 ID")
    parser.add_argument("--watch", "-w", action="store_true", help="실시간 모니터링")
    parser.add_argument("--interval", "-i", type=int, default=10, help="갱신 간격(초)")
    parser.add_argument("--json", "-j", action="store_true", help="JSON 출력")
    
    args = parser.parse_args()
    
    try:
        mission, plan = load_mission(args.mission)
    except FileNotFoundError:
        print(f"❌ 미션을 찾을 수 없습니다: {args.mission}")
        sys.exit(1)
    
    mission_path = Path(mission["path"])
    agent_results = check_agent_outputs(mission_path, plan)
    logs = read_logs(mission_path)
    
    if args.json:
        output = {
            "mission": mission,
            "agents": agent_results,
            "logs": logs
        }
        print(json.dumps(output, indent=2, ensure_ascii=False))
    elif args.watch:
        watch_mode(args.mission, args.interval)
    else:
        print_status(mission, plan, agent_results, logs)


if __name__ == "__main__":
    main()
```

### tests/__init__.py

```python
# Agent Avengers Tests
```

### tests/test_assemble.py

```python
#!/usr/bin/env python3
"""Tests for assemble.py"""

import json
import os
import sys
import tempfile
import pytest
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from assemble import (
    AGENT_TYPES,
    detect_agent_type,
    create_agent_config,
    create_mission,
    generate_spawn_command,
    generate_send_command,
)


class TestAgentTypes:
    """Test AGENT_TYPES configuration"""
    
    def test_all_agent_types_have_required_fields(self):
        required_fields = {"emoji", "model", "timeout", "keywords"}
        for agent_type, config in AGENT_TYPES.items():
            assert required_fields.issubset(config.keys()), f"{agent_type} missing fields"
    
    def test_agent_types_have_valid_models(self):
        valid_models = {"sonnet", "opus", "haiku"}
        for agent_type, config in AGENT_TYPES.items():
            assert config["model"] in valid_models, f"{agent_type} has invalid model"
    
    def test_agent_types_have_positive_timeout(self):
        for agent_type, config in AGENT_TYPES.items():
            assert config["timeout"] > 0, f"{agent_type} has non-positive timeout"


class TestDetectAgentType:
    """Test agent type detection from subtask description"""
    
    def test_detect_researcher(self):
        assert detect_agent_type("사용자 데이터 조사") == "researcher"
        assert detect_agent_type("경쟁사 리서치") == "researcher"
        assert detect_agent_type("정보 수집하기") == "researcher"
    
    def test_detect_analyst(self):
        assert detect_agent_type("패턴 발견") == "analyst"
        assert detect_agent_type("인사이트 도출") == "analyst"
    
    def test_detect_writer(self):
        assert detect_agent_type("리포트 작성") == "writer"
        assert detect_agent_type("문서 만들기") == "writer"
    
    def test_detect_coder(self):
        assert detect_agent_type("API 개발") == "coder"
        assert detect_agent_type("코드 구현") == "coder"
    
    def test_detect_reviewer(self):
        assert detect_agent_type("품질 검토") == "reviewer"
        assert detect_agent_type("피드백 확인") == "reviewer"
    
    def test_detect_integrator(self):
        assert detect_agent_type("결과 통합") == "integrator"
        assert detect_agent_type("최종 병합") == "integrator"
    
    def test_default_to_researcher(self):
        assert detect_agent_type("알 수 없는 작업") == "researcher"
        assert detect_agent_type("") == "researcher"


class TestCreateAgentConfig:
    """Test agent configuration creation"""
    
    def test_create_basic_config(self):
        subtask = {"description": "데이터 조사하기"}
        config = create_agent_config(subtask, "test_mission", 0)
        
        assert config["id"] == "test_mission_agent_00"
        assert config["type"] == "researcher"
        assert config["status"] == "pending"
        assert config["mode"] == "spawn"
    
    def test_override_type(self):
        subtask = {"description": "무언가 하기", "type": "coder"}
        config = create_agent_config(subtask, "test", 1)
        
        assert config["type"] == "coder"
        assert config["emoji"] == "💻"
    
    def test_override_model(self):
        subtask = {"description": "분석", "model": "haiku"}
        config = create_agent_config(subtask, "test", 0)
        
        assert config["model"] == "haiku"
    
    def test_dependencies(self):
        subtask = {
            "description": "통합",
            "dependencies": ["agent_01", "agent_02"]
        }
        config = create_agent_config(subtask, "test", 3)
        
        assert config["dependencies"] == ["agent_01", "agent_02"]
    
    def test_agent_index_formatting(self):
        config = create_agent_config({"description": "test"}, "m", 5)
        assert config["id"] == "m_agent_05"
        
        config = create_agent_config({"description": "test"}, "m", 99)
        assert config["id"] == "m_agent_99"


class TestCreateMission:
    """Test mission creation"""
    
    def test_create_mission_structure(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            os.environ["AVENGERS_WORKSPACE"] = tmpdir
            
            # Reload module to pick up new env
            import importlib
            import assemble
            importlib.reload(assemble)
            
            mission = assemble.create_mission("Test task")
            
            assert "id" in mission
            assert "path" in mission
            assert mission["task"] == "Test task"
            assert mission["status"] == "initializing"
            
            # Check directories created
            mission_path = Path(mission["path"])
            assert mission_path.exists()
            assert (mission_path / "agents").exists()
            assert (mission_path / "outputs").exists()
            assert (mission_path / "logs").exists()
            assert (mission_path / "mission.json").exists()


class TestGenerateCommands:
    """Test command generation for agents"""
    
    def test_spawn_command_structure(self):
        agent = {
            "id": "test_agent_01",
            "type": "researcher",
            "emoji": "🔬",
            "model": "sonnet",
            "timeout": 1800,
            "description": "Research competitors",
            "inputs": ["Company A", "Company B"],
            "expected_output": "Comparison report"
        }
        
        cmd = generate_spawn_command(agent, "/tmp/mission")
        
        assert "task" in cmd
        assert cmd["model"] == "sonnet"
        assert cmd["runTimeoutSeconds"] == 1800
        assert cmd["cleanup"] == "keep"
        assert cmd["label"] == "test_agent_01"
        assert "Research competitors" in cmd["task"]
    
    def test_send_command_structure(self):
        agent = {
            "id": "test_agent_01",
            "type": "analyst",
            "description": "Analyze data",
            "inputs": [],
            "expected_output": "Analysis",
            "timeout": 600
        }
        
        cmd = generate_send_command(agent, "watson")
        
        assert cmd["label"] == "watson"
        assert "Analyze data" in cmd["message"]
        assert cmd["timeoutSeconds"] == 600


class TestIntegration:
    """Integration tests"""
    
    def test_full_workflow(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            os.environ["AVENGERS_WORKSPACE"] = tmpdir
            
            import importlib
            import assemble
            importlib.reload(assemble)
            
            # Create mission
            mission = assemble.create_mission("Competitor analysis")
            
            # Define subtasks
            subtasks = [
                {"description": "조사: Company A", "type": "researcher"},
                {"description": "조사: Company B", "type": "researcher"},
                {"description": "결과 분석", "type": "analyst", "dependencies": []},
                {"description": "리포트 작성", "type": "writer"}
            ]
            
            # Create agent configs
            agents = [
                assemble.create_agent_config(st, mission["id"], i)
                for i, st in enumerate(subtasks)
            ]
            
            assert len(agents) == 4
            assert agents[0]["type"] == "researcher"
            assert agents[2]["type"] == "analyst"
            assert agents[3]["type"] == "writer"
            
            # Save execution plan
            plan_path = assemble.save_execution_plan(mission, agents)
            assert Path(plan_path).exists()
            
            with open(plan_path) as f:
                plan = json.load(f)
            
            assert plan["total_agents"] == 4
            assert len(plan["commands"]) == 4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

### tests/test_consolidate.py

```python
#!/usr/bin/env python3
"""Tests for consolidate.py"""

import json
import os
import sys
import tempfile
import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from consolidate import (
    collect_outputs,
    validate_outputs,
    generate_summary,
)


class TestCollectOutputs:
    """Test collecting agent output files"""
    
    def test_collect_existing_outputs(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_path = Path(tmpdir)
            outputs_dir = mission_path / "outputs"
            outputs_dir.mkdir()
            
            # Create sample output files
            (outputs_dir / "agent_01.md").write_text("# Agent 1 Output\nResult A")
            (outputs_dir / "agent_02.md").write_text("# Agent 2 Output\nResult B")
            
            plan = {
                "commands": [
                    {"agent_id": "agent_01"},
                    {"agent_id": "agent_02"}
                ]
            }
            
            results = collect_outputs(mission_path, plan)
            
            assert len(results) == 2
            assert results[0]["status"] == "completed"
            assert results[1]["status"] == "completed"
            assert "Result A" in results[0]["content"]
    
    def test_handle_missing_output(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_path = Path(tmpdir)
            outputs_dir = mission_path / "outputs"
            outputs_dir.mkdir()
            
            plan = {
                "commands": [
                    {"agent_id": "missing_agent"}
                ]
            }
            
            results = collect_outputs(mission_path, plan)
            
            assert len(results) == 1
            assert results[0]["status"] == "missing"
            assert results[0]["content"] is None


class TestValidateOutputs:
    """Test output validation"""
    
    def test_all_completed(self):
        results = [
            {"agent_id": "a1", "status": "completed", "size": 100},
            {"agent_id": "a2", "status": "completed", "size": 200}
        ]
        
        validation = validate_outputs(results)
        
        assert validation["total"] == 2
        assert validation["completed"] == 2
        assert validation["missing"] == 0
        assert validation["success"] is True
    
    def test_some_missing(self):
        results = [
            {"agent_id": "a1", "status": "completed", "size": 100},
            {"agent_id": "a2", "status": "missing", "size": 0}
        ]
        
        validation = validate_outputs(results)
        
        assert validation["completed"] == 1
        assert validation["missing"] == 1
        assert validation["success"] is False
        assert len(validation["issues"]) == 1
    
    def test_empty_outputs(self):
        results = [
            {"agent_id": "a1", "status": "completed", "size": 0}
        ]
        
        validation = validate_outputs(results)
        
        assert validation["empty"] == 1
        assert validation["success"] is False


class TestGenerateSummary:
    """Test summary generation"""
    
    def test_summary_structure(self):
        mission = {
            "id": "test_123",
            "task": "Test mission",
            "created_at": "2026-02-06T12:00:00"
        }
        
        results = [
            {
                "agent_id": "agent_01",
                "status": "completed",
                "content": "Research findings here",
                "size": 50
            }
        ]
        
        validation = {
            "total": 1,
            "completed": 1,
            "missing": 0,
            "empty": 0,
            "success": True,
            "issues": []
        }
        
        summary = generate_summary(mission, results, validation)
        
        assert "test_123" in summary
        assert "Test mission" in summary
        assert "Research findings here" in summary
        assert "✅ 성공" in summary
    
    def test_summary_with_issues(self):
        mission = {
            "id": "test_456",
            "task": "Failed mission",
            "created_at": "2026-02-06T12:00:00"
        }
        
        results = [
            {"agent_id": "a1", "status": "missing", "content": None, "size": 0}
        ]
        
        validation = {
            "total": 1,
            "completed": 0,
            "missing": 1,
            "empty": 0,
            "success": False,
            "issues": ["누락: a1"]
        }
        
        summary = generate_summary(mission, results, validation)
        
        assert "⚠️ 일부 실패" in summary
        assert "누락: a1" in summary


class TestConsolidateIntegration:
    """Integration tests for consolidation"""
    
    def test_full_consolidation_workflow(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            mission_path = Path(tmpdir)
            outputs_dir = mission_path / "outputs"
            outputs_dir.mkdir()
            
            # Create mission file
            mission = {
                "id": "integration_test",
                "task": "Test consolidation workflow",
                "created_at": "2026-02-06T12:00:00",
                "agents": [
                    {"id": "agent_01", "type": "researcher"},
                    {"id": "agent_02", "type": "analyst"}
                ]
            }
            (mission_path / "mission.json").write_text(json.dumps(mission))
            
            # Create plan
            plan = {
                "commands": [
                    {"agent_id": "agent_01"},
                    {"agent_id": "agent_02"}
                ]
            }
            
            # Create output files
            (outputs_dir / "agent_01.md").write_text("# Research\nFound important data about X.")
            (outputs_dir / "agent_02.md").write_text("# Analysis\nData shows trend Y.")
            
            # Collect outputs
            results = collect_outputs(mission_path, plan)
            assert len(results) == 2
            
            # Validate
            validation = validate_outputs(results)
            assert validation["success"] is True
            
            # Generate summary
            summary = generate_summary(mission, results, validation)
            
            assert "integration_test" in summary
            assert "Found important data" in summary
            assert "Data shows trend" in summary


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

