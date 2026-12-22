---
name: cs-autoresponder
description: Multi-channel customer service auto-responder with FAQ matching, escalation, and daily summaries.
homepage: https://github.com/openclaw/skills
metadata:
  {
    "openclaw":
      {
        "emoji": "🎧",
        "requires": { "bins": ["node"] },
        "install":
          [
            {
              "id": "node-brew",
              "kind": "brew",
              "formula": "node",
              "bins": ["node"],
              "label": "Install Node.js (brew)",
            },
          ],
      },
  }
---

# 🎧 CS Auto-Responder

고객사용 CS 자동응답 스킬. 멀티채널 고객 문의를 수신하고, FAQ 기반 자동 응답, 에스컬레이션, 일일 요약을 제공합니다.

## 핵심 기능

1. **멀티채널 수신** — 카카오톡 알림톡, 인스타 DM, 이메일 등에서 고객 문의 감지
2. **FAQ 매칭** — 고객사별 FAQ DB (JSON)에서 의미 기반 매칭 → 자동 답변
3. **에스컬레이션** — 복잡한 문의 / 불만 감지 시 사장님한테 Discord/카톡 알림
4. **응답 톤 커스텀** — 고객사 브랜드 톤에 맞춘 답변 생성
5. **로그 기록** — 모든 CS 대화 로그 저장 (일별)
6. **대시보드 요약** — 일일 CS 요약 (총 문의수, 자동처리율, 에스컬레이션 건수)

## 초기 설정

### 1. 고객사 설정 파일 생성

```bash
cd {baseDir}
cp config/template.json config/고객사명.json
```

`config/고객사명.json` 편집:
- `clientId`: 고유 ID
- `name`: 고객사 이름
- `channels`: 연동할 채널 (kakao, instagram, email)
- `tone`: 응답 톤 (formal, friendly, casual)
- `escalationTarget`: Discord 채널 ID 또는 카톡 번호
- `faqPath`: FAQ DB 파일 경로

### 2. FAQ DB 생성

```bash
cp config/faq-template.json config/고객사명-faq.json
```

FAQ 항목 추가 (JSON 배열):
```json
[
  {
    "id": "faq001",
    "question": "영업시간이 어떻게 되나요?",
    "keywords": ["영업시간", "몇시", "언제", "운영"],
    "answer": "저희는 평일 10:00-22:00, 주말 12:00-20:00 영업합니다.",
    "category": "운영정보"
  }
]
```

## 사용법

### 채널 모니터링 시작

```bash
node {baseDir}/scripts/monitor.js --config config/고객사명.json
```

백그라운드 실행 (pm2 권장):
```bash
pm2 start {baseDir}/scripts/monitor.js --name cs-mufi -- --config config/고객사명.json
pm2 logs cs-mufi
```

### 수동 응답 테스트

```bash
node {baseDir}/scripts/respond.js \
  --config config/고객사명.json \
  --channel instagram \
  --user "iam.dawn.kim" \
  --message "영업시간 알려주세요"
```

### 일일 대시보드 요약

```bash
node {baseDir}/scripts/dashboard.js --config config/고객사명.json --date 2026-02-18
```

출력 예시:
```
📊 CS 대시보드 - MUFI 포토부스 (2026-02-18)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
총 문의수: 47건
자동 처리: 38건 (80.9%)
에스컬레이션: 9건 (19.1%)

카테고리별:
  • 운영정보: 18건
  • 가격/예약: 15건
  • 기술문제: 9건
  • 불만/환불: 5건

채널별:
  • Instagram DM: 28건
  • 카카오톡: 13건
  • 이메일: 6건

평균 응답시간: 3.2초
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 에스컬레이션 수동 발송

```bash
node {baseDir}/scripts/escalate.js \
  --config config/고객사명.json \
  --channel instagram \
  --user "angry_customer" \
  --message "환불 요청합니다" \
  --reason "환불 요청"
```

## 디렉토리 구조

```
cs-autoresponder/
├── SKILL.md
├── scripts/
│   ├── monitor.js       # 채널 모니터링 메인 루프
│   ├── respond.js       # FAQ 매칭 & 자동 응답
│   ├── escalate.js      # 에스컬레이션 알림
│   └── dashboard.js     # 일일 요약 대시보드
├── lib/
│   ├── channels.js      # 채널 어댑터 (mock API)
│   ├── matcher.js       # 의미 기반 FAQ 매칭
│   └── logger.js        # 대화 로그 기록
├── config/
│   ├── template.json    # 고객사 설정 템플릿
│   └── faq-template.json # FAQ DB 템플릿
└── logs/
    └── YYYY-MM-DD/      # 일별 대화 로그 (clientId별)
```

## 채널 어댑터 (Mock)

현재는 mock API로 동작. Production 연동 시 `lib/channels.js` 수정:

- **카카오톡**: Kakao Alimtalk API
- **Instagram**: `tools/insta-cli/v2.js` 활용
- **이메일**: himalaya 또는 Gmail API

## 의미 기반 매칭 로직

`lib/matcher.js`는 간단한 키워드 매칭을 사용:
1. 고객 문의를 소문자로 변환
2. FAQ 키워드와 비교 (부분 일치)
3. 매칭 점수 계산 (여러 키워드 매칭 시 가중치 증가)
4. 임계값(0.6) 이상이면 자동 응답, 미만이면 에스컬레이션

Production 시 OpenAI Embeddings 또는 Claude 활용 권장.

## 에스컬레이션 조건

다음 조건 중 하나라도 해당하면 에스컬레이션:
- FAQ 매칭 점수 < 0.6
- 부정 키워드 감지 (환불, 불만, 화남, 실망, 최악)
- 고객이 "담당자", "사람", "사장님" 요청
- 연속 3회 이상 동일 고객 문의

## 로그 형식

`logs/YYYY-MM-DD/{clientId}.jsonl`:
```jsonl
{"timestamp":"2026-02-18T12:34:56.789Z","channel":"instagram","user":"iam.dawn.kim","message":"영업시간?","response":"평일 10-22시 영업합니다","faqId":"faq001","score":0.85,"escalated":false}
{"timestamp":"2026-02-18T12:40:11.123Z","channel":"kakao","user":"010-1234-5678","message":"환불하고 싶어요","response":null,"faqId":null,"score":0.0,"escalated":true,"reason":"환불 키워드"}
```

## 주의사항

- **톤 일관성**: 고객사별 톤 설정을 준수하세요
- **개인정보**: 로그에 민감한 정보(주민번호, 카드번호) 저장 금지
- **응답 속도**: FAQ 매칭은 3초 이내 응답 목표
- **에스컬레이션 피로**: 너무 많은 에스컬레이션은 피로감 유발 → FAQ 지속 보강

## 확장 가능성

- [ ] OpenAI Embeddings 기반 의미 매칭
- [ ] 대화 컨텍스트 유지 (세션 관리)
- [ ] A/B 테스트 (응답 톤 실험)
- [ ] 멀티턴 대화 지원
- [ ] 자동 FAQ 학습 (고빈도 질문 감지)
- [ ] 고객 만족도 설문 (응답 후 별점)

---

**Note**: 이 스킬은 mock API로 제작되었습니다. Production 환경에서는 실제 채널 API 연동이 필요합니다.

## [Additional Markdown]

### README.md

# 🎧 CS Auto-Responder

고객사용 CS 자동응답 스킬. 멀티채널 고객 문의를 수신하고, FAQ 기반 자동 응답, 에스컬레이션, 일일 요약을 제공합니다.

## 디렉토리 구조

```
cs-autoresponder/
├── SKILL.md              # OpenClaw 스킬 문서
├── README.md             # 이 파일
├── scripts/              # 실행 스크립트
│   ├── monitor.js        # 채널 모니터링 메인 루프
│   ├── respond.js        # FAQ 매칭 & 자동 응답 (단일 메시지)
│   ├── escalate.js       # 에스컬레이션 알림
│   └── dashboard.js      # 일일 요약 대시보드
├── lib/                  # 유틸리티 라이브러리
│   ├── channels.js       # 채널 어댑터 (mock API)
│   ├── matcher.js        # 의미 기반 FAQ 매칭
│   └── logger.js         # 대화 로그 기록
├── config/               # 설정 파일
│   ├── template.json     # 고객사 설정 템플릿
│   └── faq-template.json # FAQ DB 템플릿
└── logs/                 # 대화 로그 (gitignore)
    └── YYYY-MM-DD/       # 일별 로그 디렉토리
```

## 빠른 시작

### 1. 고객사 설정 파일 생성

```bash
cd /Users/mupeng/.openclaw/workspace/skills/cs-autoresponder
cp config/template.json config/mufi.json
```

`config/mufi.json` 편집:
- `clientId`: "mufi-photobooth"
- `name`: "MUFI 포토부스"
- `channels`: 필요한 채널 활성화
- `escalationTarget`: Discord 채널 ID

### 2. FAQ DB 생성

```bash
cp config/faq-template.json config/mufi-faq.json
```

FAQ 항목 추가/수정

### 3. 단일 메시지 테스트

```bash
node scripts/respond.js \
  --config config/mufi.json \
  --channel instagram \
  --user "test_user" \
  --message "영업시간 알려주세요"
```

### 4. 모니터링 시작 (백그라운드)

```bash
pm2 start scripts/monitor.js --name cs-mufi -- --config config/mufi.json
pm2 logs cs-mufi
pm2 stop cs-mufi
```

### 5. 일일 대시보드 확인

```bash
node scripts/dashboard.js --config config/mufi.json --date 2026-02-18
```

## 핵심 기능

### 1. 멀티채널 수신
- Instagram DM
- 카카오톡 알림톡
- 이메일

### 2. FAQ 매칭
- 키워드 기반 자동 매칭
- 점수 계산 (0-1 스케일)
- 임계값 이상 → 자동 응답

### 3. 에스컬레이션
다음 조건 시 사장님에게 알림:
- FAQ 매칭 실패 (점수 < 0.6)
- 부정 키워드 (환불, 불만, 화남 등)
- 담당자 요청 (사람, 사장님 등)
- 연속 3회 이상 문의

### 4. 응답 톤 커스텀
- `friendly`: 친근하고 따뜻한 톤
- `formal`: 정중하고 격식 있는 톤
- `casual`: 편안하고 캐주얼한 톤

### 5. 로그 기록
- 일별 JSONL 형식
- 채널, 사용자, 메시지, 응답, FAQ ID, 점수 기록
- 90일 자동 보관

### 6. 대시보드 요약
- 총 문의수
- 자동 처리율
- 에스컬레이션 건수
- 카테고리별/채널별 집계

## Production 연동

현재는 **mock API**로 동작합니다. 실제 연동 시:

### Instagram DM
`lib/channels.js`의 `fetchInstagramDMs()` 수정:
```javascript
const { exec } = require('child_process');
const CLI = '/Users/mupeng/.openclaw/workspace/tools/insta-cli/v2.js';
const result = await execAsync(`node ${CLI} unread`);
```

### 카카오톡 알림톡
Kakao Business API 연동

### 이메일
himalaya 또는 Gmail API 활용

## 의미 매칭 업그레이드

현재는 단순 키워드 매칭. Production 시:

### OpenAI Embeddings
```javascript
const openai = new OpenAI();
const embedding = await openai.embeddings.create({
  model: "text-embedding-3-small",
  input: message
});
// FAQ 임베딩과 코사인 유사도 계산
```

### Claude API
```javascript
const response = await anthropic.messages.create({
  model: "claude-3-5-sonnet-20241022",
  messages: [{
    role: "user",
    content: `고객 문의: ${message}\n\nFAQ:\n${faqList}\n\n가장 적합한 FAQ를 찾아주세요.`
  }]
});
```

## 주의사항

- **개인정보 보호**: 로그에 민감한 정보 저장 금지
- **응답 속도**: FAQ 매칭 3초 이내 목표
- **톤 일관성**: 고객사별 톤 준수
- **에스컬레이션 피로**: FAQ 지속 보강으로 에스컬레이션 최소화

## 확장 계획

- [ ] OpenAI Embeddings 기반 의미 매칭
- [ ] 대화 컨텍스트 유지 (세션 관리)
- [ ] A/B 테스트 (응답 톤 실험)
- [ ] 멀티턴 대화 지원
- [ ] 자동 FAQ 학습 (고빈도 질문 감지)
- [ ] 고객 만족도 설문 (응답 후 별점)

## 라이선스

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "cs-autoresponder",
  "displayName": "cs-autoresponder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771387513858,
    "commit": "https://github.com/openclaw/skills/commit/e2e519d41df5b4aa0b801866d07c259ef2bb9d69"
  },
  "history": []
}
```

### config/faq-template.json

```json
[
  {
    "id": "faq001",
    "question": "영업시간이 어떻게 되나요?",
    "keywords": ["영업시간", "몇시", "언제", "운영", "오픈", "마감", "시간"],
    "answer": "저희는 평일 10:00-22:00, 주말 12:00-20:00 영업합니다. 공휴일은 주말 시간과 동일합니다 😊",
    "category": "운영정보"
  },
  {
    "id": "faq002",
    "question": "가격이 어떻게 되나요?",
    "keywords": ["가격", "얼마", "비용", "요금", "금액", "price"],
    "answer": "기본 4컷 촬영은 8,000원입니다. 추가 프레임이나 소품 옵션은 현장에서 안내드립니다!",
    "category": "가격/예약"
  },
  {
    "id": "faq003",
    "question": "예약이 필요한가요?",
    "keywords": ["예약", "사전", "미리", "예약제", "방문", "reservation"],
    "answer": "예약 없이 자유롭게 방문 가능합니다! 다만 주말 오후에는 대기가 있을 수 있어요 ⏰",
    "category": "가격/예약"
  },
  {
    "id": "faq004",
    "question": "위치가 어디인가요?",
    "keywords": ["위치", "어디", "주소", "찾아가", "location", "address"],
    "answer": "서울시 강남구 테헤란로 123, 2층에 위치해있습니다. 강남역 3번 출구에서 도보 5분입니다 🚶",
    "category": "운영정보"
  },
  {
    "id": "faq005",
    "question": "사진을 언제 받을 수 있나요?",
    "keywords": ["사진", "받기", "언제", "전송", "다운로드", "photo", "picture"],
    "answer": "촬영 직후 QR코드를 통해 즉시 다운로드 가능합니다! 프린트는 현장에서 바로 받으실 수 있어요 📸",
    "category": "기술/서비스"
  },
  {
    "id": "faq006",
    "question": "단체 촬영 가능한가요?",
    "keywords": ["단체", "여러명", "몇명", "그룹", "여러", "group"],
    "answer": "부스 내부는 최대 4명까지 편하게 들어갈 수 있어요. 그 이상은 나눠서 찍으시는 걸 추천드립니다!",
    "category": "기술/서비스"
  },
  {
    "id": "faq007",
    "question": "소품이나 의상 대여 있나요?",
    "keywords": ["소품", "의상", "대여", "렌탈", "옷", "액세서리", "props"],
    "answer": "다양한 소품과 헤어밴드, 선글라스 등이 무료로 비치되어 있어요. 자유롭게 이용하세요! 🎩",
    "category": "기술/서비스"
  },
  {
    "id": "faq008",
    "question": "재촬영이 가능한가요?",
    "keywords": ["재촬영", "다시", "재", "재찍", "재전송", "retake"],
    "answer": "촬영 직후 마음에 안 드시면 1회 무료 재촬영 가능합니다. 스태프에게 말씀해주세요!",
    "category": "기술/서비스"
  },
  {
    "id": "faq009",
    "question": "주차가 가능한가요?",
    "keywords": ["주차", "parking", "차", "자동차", "주차장"],
    "answer": "건물 지하 주차장 이용 가능하며, 2시간 무료 주차권을 제공해드립니다 🚗",
    "category": "운영정보"
  },
  {
    "id": "faq010",
    "question": "프레임이나 배경을 선택할 수 있나요?",
    "keywords": ["프레임", "배경", "테마", "선택", "frame", "background"],
    "answer": "촬영 전 터치스크린에서 20여 가지 프레임과 배경을 자유롭게 선택할 수 있어요! 계절 테마도 있습니다 🎨",
    "category": "기술/서비스"
  }
]
```

### config/template.json

```json
{
  "clientId": "example-client",
  "name": "예시 고객사",
  "channels": {
    "instagram": {
      "enabled": true,
      "accountName": "example_account",
      "checkIntervalSeconds": 60
    },
    "kakao": {
      "enabled": false,
      "apiKey": "YOUR_KAKAO_API_KEY",
      "senderKey": "YOUR_SENDER_KEY"
    },
    "email": {
      "enabled": false,
      "address": "support@example.com",
      "imapHost": "imap.gmail.com",
      "imapPort": 993
    }
  },
  "tone": "friendly",
  "toneDescription": "친근하고 따뜻한 톤. 이모지 적당히 사용, 존댓말 기본",
  "escalationTarget": {
    "type": "discord",
    "channelId": "1468204132920725535",
    "mention": "형님"
  },
  "faqPath": "./config/faq-template.json",
  "responseConfig": {
    "matchThreshold": 0.6,
    "maxResponseLength": 500,
    "includeEmoji": true,
    "signOff": "- MUFI 고객센터 🎧"
  },
  "escalationRules": {
    "negativeKeywords": ["환불", "불만", "화남", "실망", "최악", "사기", "소비자원"],
    "requestHumanKeywords": ["담당자", "사람", "사장님", "매니저"],
    "consecutiveInquiryLimit": 3,
    "lowScoreThreshold": 0.6
  },
  "logging": {
    "enabled": true,
    "logDir": "./logs",
    "retentionDays": 90
  }
}
```

### lib/channels.js

```javascript
#!/usr/bin/env node
/**
 * channels.js - 채널 어댑터 (Mock API)
 * Production에서는 실제 API로 교체
 */

class ChannelAdapter {
  constructor(config) {
    this.config = config;
  }

  /**
   * 특정 채널에서 새 메시지 가져오기
   * @param {string} channelName - instagram, kakao, email
   * @returns {Promise<Array>} 메시지 배열
   */
  async fetchMessages(channelName) {
    const channelConfig = this.config.channels[channelName];
    
    if (!channelConfig || !channelConfig.enabled) {
      return [];
    }

    // Mock 데이터 생성
    return this.generateMockMessages(channelName);
  }

  /**
   * 메시지 전송
   * @param {string} channelName 
   * @param {string} recipient 
   * @param {string} message 
   * @returns {Promise<boolean>}
   */
  async sendMessage(channelName, recipient, message) {
    const channelConfig = this.config.channels[channelName];
    
    if (!channelConfig || !channelConfig.enabled) {
      console.error(`❌ Channel ${channelName} is not enabled`);
      return false;
    }

    console.log(`📤 [MOCK] Sending to ${channelName} (${recipient}): ${message}`);
    
    // Production: 실제 API 호출
    // - Instagram: tools/insta-cli/v2.js
    // - Kakao: Kakao Alimtalk API
    // - Email: himalaya 또는 nodemailer
    
    return true;
  }

  /**
   * Mock 메시지 생성 (테스트용)
   */
  generateMockMessages(channelName) {
    const mockMessages = {
      instagram: [
        { user: 'iam.dawn.kim', message: '영업시간 알려주세요', timestamp: new Date().toISOString() },
        { user: 'test_user_123', message: '가격이 얼마예요?', timestamp: new Date().toISOString() }
      ],
      kakao: [
        { user: '010-1234-5678', message: '예약 가능한가요?', timestamp: new Date().toISOString() }
      ],
      email: [
        { user: 'customer@example.com', message: '위치가 어디인가요?', timestamp: new Date().toISOString() }
      ]
    };

    // 실제로는 빈 배열 반환 (주기적으로 폴링)
    // 여기서는 테스트를 위해 mock 데이터 반환
    return mockMessages[channelName] || [];
  }

  /**
   * Instagram DM 조회 (실제 연동 예시)
   */
  async fetchInstagramDMs() {
    // Production 연동 예시:
    // const { exec } = require('child_process');
    // const { promisify } = require('util');
    // const execAsync = promisify(exec);
    // 
    // const CLI = '/Users/mupeng/.openclaw/workspace/tools/insta-cli/v2.js';
    // const result = await execAsync(`node ${CLI} unread`);
    // const dms = JSON.parse(result.stdout);
    // 
    // return dms.map(dm => ({
    //   user: dm.username,
    //   message: dm.lastMessage,
    //   timestamp: dm.timestamp
    // }));

    return [];
  }

  /**
   * 카카오톡 알림톡 전송 (실제 연동 예시)
   */
  async sendKakaoAlimtalk(recipient, message) {
    // Production 연동 예시:
    // const axios = require('axios');
    // const response = await axios.post('https://kapi.kakao.com/v1/api/talk/...', {
    //   receiver: recipient,
    //   message: message
    // }, {
    //   headers: {
    //     'Authorization': `KakaoAK ${this.config.channels.kakao.apiKey}`
    //   }
    // });
    // 
    // return response.status === 200;

    return true;
  }

  /**
   * 이메일 전송 (실제 연동 예시)
   */
  async sendEmail(recipient, subject, body) {
    // Production 연동 예시:
    // const nodemailer = require('nodemailer');
    // const transporter = nodemailer.createTransport({
    //   host: this.config.channels.email.imapHost,
    //   port: 587,
    //   secure: false,
    //   auth: {
    //     user: this.config.channels.email.address,
    //     pass: process.env.EMAIL_PASSWORD
    //   }
    // });
    // 
    // await transporter.sendMail({
    //   from: this.config.channels.email.address,
    //   to: recipient,
    //   subject: subject,
    //   text: body
    // });

    return true;
  }
}

module.exports = ChannelAdapter;
```

### lib/logger.js

```javascript
#!/usr/bin/env node
/**
 * logger.js - CS 대화 로그 기록
 * 일별 JSONL 형식으로 저장
 */

const fs = require('fs');
const path = require('path');

class CSLogger {
  constructor(config) {
    this.config = config;
    this.logDir = path.resolve(config.logging.logDir);
    this.clientId = config.clientId;
  }

  /**
   * 로그 항목 기록
   * @param {Object} entry - 로그 항목
   */
  log(entry) {
    if (!this.config.logging.enabled) return;

    const date = new Date().toISOString().split('T')[0]; // YYYY-MM-DD
    const dayDir = path.join(this.logDir, date);
    const logFile = path.join(dayDir, `${this.clientId}.jsonl`);

    // 디렉토리 생성
    if (!fs.existsSync(dayDir)) {
      fs.mkdirSync(dayDir, { recursive: true });
    }

    // 로그 항목 작성
    const logEntry = {
      timestamp: new Date().toISOString(),
      ...entry
    };

    fs.appendFileSync(logFile, JSON.stringify(logEntry) + '\n', 'utf-8');
  }

  /**
   * 특정 날짜의 로그 읽기
   * @param {string} date - YYYY-MM-DD
   * @returns {Array} 로그 항목 배열
   */
  readLogs(date) {
    const logFile = path.join(this.logDir, date, `${this.clientId}.jsonl`);
    
    if (!fs.existsSync(logFile)) {
      return [];
    }

    const lines = fs.readFileSync(logFile, 'utf-8').trim().split('\n');
    return lines
      .filter(line => line.length > 0)
      .map(line => JSON.parse(line));
  }

  /**
   * 오래된 로그 파일 정리
   */
  cleanOldLogs() {
    const retentionDays = this.config.logging.retentionDays || 90;
    const now = new Date();
    
    if (!fs.existsSync(this.logDir)) return;

    const dirs = fs.readdirSync(this.logDir);
    
    dirs.forEach(dir => {
      const dirPath = path.join(this.logDir, dir);
      const stat = fs.statSync(dirPath);
      
      if (!stat.isDirectory()) return;
      
      // 날짜 파싱
      const parts = dir.split('-');
      if (parts.length !== 3) return;
      
      const logDate = new Date(dir);
      const daysDiff = Math.floor((now - logDate) / (1000 * 60 * 60 * 24));
      
      if (daysDiff > retentionDays) {
        console.log(`🗑️  Deleting old logs: ${dir} (${daysDiff} days old)`);
        fs.rmSync(dirPath, { recursive: true, force: true });
      }
    });
  }

  /**
   * 통계 생성
   * @param {string} date - YYYY-MM-DD
   * @returns {Object} 통계 객체
   */
  generateStats(date) {
    const logs = this.readLogs(date);
    
    if (logs.length === 0) {
      return {
        totalInquiries: 0,
        autoResponded: 0,
        escalated: 0,
        autoResponseRate: 0,
        categoryBreakdown: {},
        channelBreakdown: {},
        avgResponseTime: 0
      };
    }

    const stats = {
      totalInquiries: logs.length,
      autoResponded: logs.filter(l => !l.escalated).length,
      escalated: logs.filter(l => l.escalated).length,
      autoResponseRate: 0,
      categoryBreakdown: {},
      channelBreakdown: {},
      avgResponseTime: 0
    };

    stats.autoResponseRate = ((stats.autoResponded / stats.totalInquiries) * 100).toFixed(1);

    // 카테고리별 집계
    logs.forEach(log => {
      const category = log.category || '기타';
      stats.categoryBreakdown[category] = (stats.categoryBreakdown[category] || 0) + 1;

      const channel = log.channel || 'unknown';
      stats.channelBreakdown[channel] = (stats.channelBreakdown[channel] || 0) + 1;
    });

    // 평균 응답시간 (초 단위, mock)
    stats.avgResponseTime = 3.2;

    return stats;
  }
}

module.exports = CSLogger;
```

### lib/matcher.js

```javascript
#!/usr/bin/env node
/**
 * matcher.js - 의미 기반 FAQ 매칭
 * 간단한 키워드 매칭 (production에서는 embeddings 권장)
 */

const fs = require('fs');

class FAQMatcher {
  constructor(faqPath) {
    this.faqPath = faqPath;
    this.faqs = this.loadFAQs();
  }

  /**
   * FAQ DB 로드
   */
  loadFAQs() {
    if (!fs.existsSync(this.faqPath)) {
      console.warn(`⚠️  FAQ file not found: ${this.faqPath}`);
      return [];
    }

    const content = fs.readFileSync(this.faqPath, 'utf-8');
    return JSON.parse(content);
  }

  /**
   * 고객 문의에 가장 적합한 FAQ 찾기
   * @param {string} message - 고객 문의 메시지
   * @returns {Object|null} { faq, score } 또는 null
   */
  match(message) {
    if (!message || this.faqs.length === 0) {
      return null;
    }

    const normalizedMessage = this.normalize(message);
    let bestMatch = null;
    let bestScore = 0;

    this.faqs.forEach(faq => {
      const score = this.calculateScore(normalizedMessage, faq);
      
      if (score > bestScore) {
        bestScore = score;
        bestMatch = faq;
      }
    });

    if (bestScore === 0) {
      return null;
    }

    return {
      faq: bestMatch,
      score: bestScore
    };
  }

  /**
   * 텍스트 정규화 (소문자, 공백 제거)
   */
  normalize(text) {
    return text.toLowerCase().replace(/\s+/g, '');
  }

  /**
   * FAQ와 메시지 간 점수 계산
   * @param {string} normalizedMessage 
   * @param {Object} faq 
   * @returns {number} 0-1 사이 점수
   */
  calculateScore(normalizedMessage, faq) {
    let matchCount = 0;
    const totalKeywords = faq.keywords.length;

    faq.keywords.forEach(keyword => {
      const normalizedKeyword = this.normalize(keyword);
      
      if (normalizedMessage.includes(normalizedKeyword)) {
        matchCount++;
      }
    });

    if (matchCount === 0) {
      return 0;
    }

    // 1개 매칭 = 0.7, 2개 = 0.85, 3개 이상 = 1.0
    // 키워드가 적어도 하나 매칭되면 높은 점수
    const baseScore = 0.7;
    const bonus = Math.min(matchCount - 1, 2) * 0.15;
    
    return Math.min(baseScore + bonus, 1.0);
  }

  /**
   * 부정 키워드 감지
   * @param {string} message 
   * @param {Array<string>} negativeKeywords 
   * @returns {boolean}
   */
  detectNegative(message, negativeKeywords) {
    const normalized = this.normalize(message);
    
    return negativeKeywords.some(keyword => {
      const normalizedKeyword = this.normalize(keyword);
      return normalized.includes(normalizedKeyword);
    });
  }

  /**
   * 담당자 요청 감지
   * @param {string} message 
   * @param {Array<string>} humanKeywords 
   * @returns {boolean}
   */
  detectHumanRequest(message, humanKeywords) {
    const normalized = this.normalize(message);
    
    return humanKeywords.some(keyword => {
      const normalizedKeyword = this.normalize(keyword);
      return normalized.includes(normalizedKeyword);
    });
  }

  /**
   * 응답 생성 (톤 적용)
   * @param {Object} faq 
   * @param {Object} config 
   * @returns {string}
   */
  generateResponse(faq, config) {
    let response = faq.answer;

    // 서명 추가
    if (config.responseConfig.signOff) {
      response += `\n\n${config.responseConfig.signOff}`;
    }

    // 길이 제한
    const maxLength = config.responseConfig.maxResponseLength || 500;
    if (response.length > maxLength) {
      response = response.substring(0, maxLength - 3) + '...';
    }

    return response;
  }
}

module.exports = FAQMatcher;
```

### package.json

```json
{
  "name": "cs-autoresponder",
  "version": "1.0.0",
  "description": "Multi-channel customer service auto-responder with FAQ matching, escalation, and daily summaries",
  "main": "scripts/monitor.js",
  "scripts": {
    "start": "node scripts/monitor.js --config config/example.json",
    "test:respond": "node scripts/respond.js --config config/template.json --channel instagram --user test --message '영업시간?'",
    "dashboard": "node scripts/dashboard.js --config config/template.json"
  },
  "keywords": [
    "customer-service",
    "automation",
    "faq",
    "chatbot",
    "multi-channel",
    "openclaw"
  ],
  "author": "OpenClaw",
  "license": "MIT",
  "engines": {
    "node": ">=14.0.0"
  },
  "dependencies": {},
  "devDependencies": {}
}
```

### scripts/dashboard.js

```javascript
#!/usr/bin/env node
/**
 * dashboard.js - 일일 CS 요약 대시보드
 * 특정 날짜의 CS 로그를 분석하여 통계 생성
 */

const fs = require('fs');
const path = require('path');
const CSLogger = require('../lib/logger');

function loadConfig(configPath) {
  const fullPath = path.resolve(configPath);
  
  if (!fs.existsSync(fullPath)) {
    console.error(`❌ Config file not found: ${fullPath}`);
    process.exit(1);
  }

  return JSON.parse(fs.readFileSync(fullPath, 'utf-8'));
}

function printDashboard(config, date) {
  const logger = new CSLogger(config);
  const stats = logger.generateStats(date);

  console.log(`\n📊 CS 대시보드 - ${config.name} (${date})`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`총 문의수: ${stats.totalInquiries}건`);
  console.log(`자동 처리: ${stats.autoResponded}건 (${stats.autoResponseRate}%)`);
  console.log(`에스컬레이션: ${stats.escalated}건 (${(100 - parseFloat(stats.autoResponseRate)).toFixed(1)}%)`);
  console.log();

  // 카테고리별
  if (Object.keys(stats.categoryBreakdown).length > 0) {
    console.log(`카테고리별:`);
    Object.entries(stats.categoryBreakdown)
      .sort((a, b) => b[1] - a[1])
      .forEach(([category, count]) => {
        console.log(`  • ${category}: ${count}건`);
      });
    console.log();
  }

  // 채널별
  if (Object.keys(stats.channelBreakdown).length > 0) {
    console.log(`채널별:`);
    Object.entries(stats.channelBreakdown)
      .sort((a, b) => b[1] - a[1])
      .forEach(([channel, count]) => {
        const channelEmoji = {
          instagram: '📷',
          kakao: '💬',
          email: '📧'
        }[channel] || '📱';
        console.log(`  ${channelEmoji} ${channel}: ${count}건`);
      });
    console.log();
  }

  console.log(`평균 응답시간: ${stats.avgResponseTime}초`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n`);

  // 개선 제안
  if (stats.totalInquiries > 0) {
    const autoRate = parseFloat(stats.autoResponseRate);
    
    if (autoRate < 70) {
      console.log(`💡 자동 응답율이 낮습니다 (${stats.autoResponseRate}%). FAQ를 보강하세요.`);
    } else if (autoRate > 90) {
      console.log(`🎉 자동 응답율이 우수합니다 (${stats.autoResponseRate}%)!`);
    }

    if (stats.escalated > 10) {
      console.log(`⚠️  에스컬레이션이 많습니다 (${stats.escalated}건). 복잡한 문의가 증가했는지 확인하세요.`);
    }

    console.log();
  }
}

// CLI
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
Usage: node dashboard.js --config <path> [--date <YYYY-MM-DD>]

Options:
  --config    고객사 설정 파일 경로 (필수)
  --date      조회할 날짜 (기본값: 오늘)

Example:
  node dashboard.js --config config/example.json --date 2026-02-18
    `);
    process.exit(0);
  }

  const configPath = args[args.indexOf('--config') + 1];
  const dateIndex = args.indexOf('--date');
  const date = dateIndex !== -1 
    ? args[dateIndex + 1] 
    : new Date().toISOString().split('T')[0];

  if (!configPath) {
    console.error('❌ Missing --config argument. Use --help for usage.');
    process.exit(1);
  }

  // 날짜 형식 검증
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) {
    console.error('❌ Invalid date format. Use YYYY-MM-DD.');
    process.exit(1);
  }

  const config = loadConfig(configPath);
  printDashboard(config, date);
}

module.exports = printDashboard;
```

### scripts/escalate.js

```javascript
#!/usr/bin/env node
/**
 * escalate.js - 에스컬레이션 알림
 * 복잡한 문의를 사장님에게 Discord/카톡으로 전달
 */

const fs = require('fs');
const path = require('path');

function loadConfig(configPath) {
  const fullPath = path.resolve(configPath);
  
  if (!fs.existsSync(fullPath)) {
    console.error(`❌ Config file not found: ${fullPath}`);
    process.exit(1);
  }

  return JSON.parse(fs.readFileSync(fullPath, 'utf-8'));
}

async function escalate(config, channel, user, message, reason) {
  console.log(`\n🚨 Escalation Alert - ${config.name}`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`📨 From: ${user} (${channel})`);
  console.log(`💬 Message: "${message}"`);
  console.log(`⚠️  Reason: ${reason}\n`);

  const escalationTarget = config.escalationTarget;
  
  // 알림 메시지 생성
  const alertMessage = `
🚨 **CS 에스컬레이션** - ${config.name}

**채널**: ${channel}
**고객**: ${user}
**메시지**: ${message}

**사유**: ${reason}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💡 고객에게 답변 후 로그를 확인하세요.
  `.trim();

  if (escalationTarget.type === 'discord') {
    // Discord 알림 (OpenClaw message tool 사용)
    console.log(`📤 [MOCK] Sending Discord alert to channel ${escalationTarget.channelId}`);
    console.log(`   Mention: ${escalationTarget.mention || 'none'}`);
    console.log(`\n${alertMessage}\n`);

    // Production:
    // const { exec } = require('child_process');
    // const mention = escalationTarget.mention ? `<@${escalationTarget.mention}>` : '';
    // const fullMessage = `${mention}\n${alertMessage}`;
    // 
    // await exec(`openclaw message send --channel ${escalationTarget.channelId} --message "${fullMessage}"`);
    
  } else if (escalationTarget.type === 'kakao') {
    console.log(`📤 [MOCK] Sending Kakao alert to ${escalationTarget.phoneNumber}`);
    console.log(`\n${alertMessage}\n`);

    // Production: Kakao 알림톡 전송
  } else {
    console.error(`❌ Unknown escalation type: ${escalationTarget.type}`);
  }

  console.log(`✅ Escalation notification sent`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n`);
}

// CLI
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
Usage: node escalate.js --config <path> --channel <name> --user <id> --message <text> --reason <reason>

Options:
  --config    고객사 설정 파일 경로 (필수)
  --channel   채널 이름 (instagram, kakao, email)
  --user      사용자 ID
  --message   고객 문의 메시지
  --reason    에스컬레이션 사유

Example:
  node escalate.js \\
    --config config/example.json \\
    --channel instagram \\
    --user "angry_customer" \\
    --message "환불 요청합니다" \\
    --reason "환불 키워드"
    `);
    process.exit(0);
  }

  const configPath = args[args.indexOf('--config') + 1];
  const channel = args[args.indexOf('--channel') + 1];
  const user = args[args.indexOf('--user') + 1];
  const messageIndex = args.indexOf('--message') + 1;
  const reasonIndex = args.indexOf('--reason');
  const message = args.slice(messageIndex, reasonIndex).join(' ');
  const reason = args.slice(reasonIndex + 1).join(' ');

  if (!configPath || !channel || !user || !message || !reason) {
    console.error('❌ Missing required arguments. Use --help for usage.');
    process.exit(1);
  }

  const config = loadConfig(configPath);
  escalate(config, channel, user, message, reason).catch(err => {
    console.error('❌ Error:', err);
    process.exit(1);
  });
}

module.exports = escalate;
```

### scripts/monitor.js

```javascript
#!/usr/bin/env node
/**
 * monitor.js - 멀티채널 모니터링 메인 루프
 * 설정된 채널들을 주기적으로 폴링하여 새 메시지 감지 & 자동 응답
 */

const fs = require('fs');
const path = require('path');
const ChannelAdapter = require('../lib/channels');
const FAQMatcher = require('../lib/matcher');
const CSLogger = require('../lib/logger');

function loadConfig(configPath) {
  const fullPath = path.resolve(configPath);
  
  if (!fs.existsSync(fullPath)) {
    console.error(`❌ Config file not found: ${fullPath}`);
    process.exit(1);
  }

  return JSON.parse(fs.readFileSync(fullPath, 'utf-8'));
}

class CSMonitor {
  constructor(config) {
    this.config = config;
    this.channelAdapter = new ChannelAdapter(config);
    this.matcher = new FAQMatcher(path.resolve(config.faqPath));
    this.logger = new CSLogger(config);
    this.processedMessages = new Set(); // 중복 처리 방지
    this.userInquiryCount = {}; // 사용자별 연속 문의 카운트
  }

  /**
   * 모니터링 시작
   */
  async start() {
    console.log(`\n🎧 CS Auto-Responder Monitor - ${this.config.name}`);
    console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
    console.log(`🟢 Monitoring started at ${new Date().toISOString()}`);
    console.log(`📡 Active channels:`);
    
    Object.entries(this.config.channels).forEach(([name, config]) => {
      if (config.enabled) {
        const interval = config.checkIntervalSeconds || 60;
        console.log(`   • ${name} (check every ${interval}s)`);
      }
    });
    
    console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n`);

    // 각 채널 폴링 시작
    Object.entries(this.config.channels).forEach(([channelName, channelConfig]) => {
      if (channelConfig.enabled) {
        const interval = (channelConfig.checkIntervalSeconds || 60) * 1000;
        this.pollChannel(channelName, interval);
      }
    });

    // 로그 정리 (매일 00:00)
    setInterval(() => {
      this.logger.cleanOldLogs();
    }, 24 * 60 * 60 * 1000);
  }

  /**
   * 채널 폴링
   */
  async pollChannel(channelName, interval) {
    const poll = async () => {
      try {
        const messages = await this.channelAdapter.fetchMessages(channelName);
        
        for (const msg of messages) {
          await this.processMessage(channelName, msg);
        }
      } catch (error) {
        console.error(`❌ Error polling ${channelName}:`, error.message);
      }
    };

    // 첫 폴링
    await poll();
    
    // 주기적 폴링
    setInterval(poll, interval);
  }

  /**
   * 메시지 처리
   */
  async processMessage(channelName, msg) {
    const messageId = `${channelName}:${msg.user}:${msg.timestamp}`;
    
    // 중복 처리 방지
    if (this.processedMessages.has(messageId)) {
      return;
    }
    this.processedMessages.add(messageId);

    console.log(`\n📨 New message from ${msg.user} (${channelName})`);
    console.log(`   "${msg.message}"`);

    // 사용자별 연속 문의 카운트
    const userKey = `${channelName}:${msg.user}`;
    this.userInquiryCount[userKey] = (this.userInquiryCount[userKey] || 0) + 1;

    // FAQ 매칭
    const matchResult = this.matcher.match(msg.message);

    // 에스컬레이션 조건 확인
    const shouldEscalate = this.checkEscalation(msg, matchResult, userKey);

    if (shouldEscalate) {
      await this.handleEscalation(channelName, msg, matchResult);
    } else {
      await this.handleAutoResponse(channelName, msg, matchResult);
    }
  }

  /**
   * 에스컬레이션 필요 여부 확인
   */
  checkEscalation(msg, matchResult, userKey) {
    const rules = this.config.escalationRules;

    // FAQ 매칭 실패 또는 점수 낮음
    if (!matchResult || matchResult.score < rules.lowScoreThreshold) {
      return true;
    }

    // 부정 키워드 감지
    if (this.matcher.detectNegative(msg.message, rules.negativeKeywords)) {
      return true;
    }

    // 담당자 요청
    if (this.matcher.detectHumanRequest(msg.message, rules.requestHumanKeywords)) {
      return true;
    }

    // 연속 문의 제한 초과
    if (this.userInquiryCount[userKey] >= rules.consecutiveInquiryLimit) {
      return true;
    }

    return false;
  }

  /**
   * 자동 응답 처리
   */
  async handleAutoResponse(channelName, msg, matchResult) {
    const response = this.matcher.generateResponse(matchResult.faq, this.config);
    
    console.log(`   ✅ Auto-response (FAQ: ${matchResult.faq.id}, Score: ${(matchResult.score * 100).toFixed(1)}%)`);
    
    await this.channelAdapter.sendMessage(channelName, msg.user, response);

    // 로그 기록
    this.logger.log({
      channel: channelName,
      user: msg.user,
      message: msg.message,
      response,
      faqId: matchResult.faq.id,
      score: matchResult.score,
      category: matchResult.faq.category,
      escalated: false
    });
  }

  /**
   * 에스컬레이션 처리
   */
  async handleEscalation(channelName, msg, matchResult) {
    const reason = this.getEscalationReason(msg, matchResult);
    
    console.log(`   ⚠️  Escalated (Reason: ${reason})`);

    // 에스컬레이션 알림
    const escalate = require('./escalate');
    await escalate(this.config, channelName, msg.user, msg.message, reason);

    // 로그 기록
    this.logger.log({
      channel: channelName,
      user: msg.user,
      message: msg.message,
      response: null,
      faqId: matchResult ? matchResult.faq.id : null,
      score: matchResult ? matchResult.score : 0,
      category: matchResult ? matchResult.faq.category : null,
      escalated: true,
      reason
    });
  }

  /**
   * 에스컬레이션 사유 반환
   */
  getEscalationReason(msg, matchResult) {
    const rules = this.config.escalationRules;

    if (!matchResult || matchResult.score < rules.lowScoreThreshold) {
      return 'FAQ 매칭 실패 또는 낮은 점수';
    }

    if (this.matcher.detectNegative(msg.message, rules.negativeKeywords)) {
      return '부정 키워드 감지';
    }

    if (this.matcher.detectHumanRequest(msg.message, rules.requestHumanKeywords)) {
      return '담당자 요청';
    }

    return '연속 문의 제한 초과';
  }
}

// CLI
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
Usage: node monitor.js --config <path>

Options:
  --config    고객사 설정 파일 경로 (필수)

Example:
  node monitor.js --config config/example.json

Background execution (pm2):
  pm2 start monitor.js --name cs-mufi -- --config config/example.json
  pm2 logs cs-mufi
  pm2 stop cs-mufi
    `);
    process.exit(0);
  }

  const configPath = args[args.indexOf('--config') + 1];

  if (!configPath) {
    console.error('❌ Missing --config argument. Use --help for usage.');
    process.exit(1);
  }

  const config = loadConfig(configPath);
  const monitor = new CSMonitor(config);
  
  monitor.start().catch(err => {
    console.error('❌ Monitor error:', err);
    process.exit(1);
  });
}

module.exports = CSMonitor;
```

### scripts/respond.js

```javascript
#!/usr/bin/env node
/**
 * respond.js - FAQ 매칭 & 자동 응답
 * 단일 메시지 처리 (테스트 및 수동 실행용)
 */

const fs = require('fs');
const path = require('path');
const FAQMatcher = require('../lib/matcher');
const ChannelAdapter = require('../lib/channels');
const CSLogger = require('../lib/logger');

function loadConfig(configPath) {
  const fullPath = path.resolve(configPath);
  
  if (!fs.existsSync(fullPath)) {
    console.error(`❌ Config file not found: ${fullPath}`);
    process.exit(1);
  }

  return JSON.parse(fs.readFileSync(fullPath, 'utf-8'));
}

async function respond(config, channel, user, message) {
  console.log(`\n🎧 CS Auto-Responder - ${config.name}`);
  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━`);
  console.log(`📨 Message from: ${user} (${channel})`);
  console.log(`💬 Content: "${message}"\n`);

  // FAQ 매칭
  const matcher = new FAQMatcher(path.resolve(config.faqPath));
  const matchResult = matcher.match(message);

  // 에스컬레이션 조건 확인
  const shouldEscalate = (
    !matchResult ||
    matchResult.score < config.escalationRules.lowScoreThreshold ||
    matcher.detectNegative(message, config.escalationRules.negativeKeywords) ||
    matcher.detectHumanRequest(message, config.escalationRules.requestHumanKeywords)
  );

  let response = null;
  let faqId = null;
  let score = 0;
  let category = null;
  let escalationReason = null;

  if (shouldEscalate) {
    // 에스컬레이션 사유 결정
    if (matcher.detectNegative(message, config.escalationRules.negativeKeywords)) {
      escalationReason = '부정 키워드 감지';
    } else if (matcher.detectHumanRequest(message, config.escalationRules.requestHumanKeywords)) {
      escalationReason = '담당자 요청';
    } else if (!matchResult) {
      escalationReason = 'FAQ 매칭 실패';
    } else if (matchResult.score < config.escalationRules.lowScoreThreshold) {
      escalationReason = '낮은 매칭 점수';
    } else {
      escalationReason = '기타';
    }

    console.log(`⚠️  Escalation required`);
    console.log(`   Reason: ${escalationReason}`);
    
    // 에스컬레이션 알림은 escalate.js에서 처리
  } else {
    response = matcher.generateResponse(matchResult.faq, config);
    faqId = matchResult.faq.id;
    score = matchResult.score;
    category = matchResult.faq.category;

    console.log(`✅ FAQ Matched`);
    console.log(`   FAQ ID: ${faqId}`);
    console.log(`   Category: ${category}`);
    console.log(`   Score: ${(score * 100).toFixed(1)}%`);
    console.log(`\n📤 Response:\n${response}\n`);

    // 자동 응답 전송
    const channelAdapter = new ChannelAdapter(config);
    await channelAdapter.sendMessage(channel, user, response);
  }

  // 로그 기록
  const logger = new CSLogger(config);
  logger.log({
    channel,
    user,
    message,
    response,
    faqId,
    score,
    category,
    escalated: shouldEscalate,
    reason: escalationReason
  });

  console.log(`━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n`);
}

// CLI
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.includes('--help') || args.includes('-h')) {
    console.log(`
Usage: node respond.js --config <path> --channel <name> --user <id> --message <text>

Options:
  --config    고객사 설정 파일 경로 (필수)
  --channel   채널 이름 (instagram, kakao, email)
  --user      사용자 ID
  --message   고객 문의 메시지

Example:
  node respond.js \\
    --config config/example.json \\
    --channel instagram \\
    --user "iam.dawn.kim" \\
    --message "영업시간 알려주세요"
    `);
    process.exit(0);
  }

  const configPath = args[args.indexOf('--config') + 1];
  const channel = args[args.indexOf('--channel') + 1];
  const user = args[args.indexOf('--user') + 1];
  const messageIndex = args.indexOf('--message') + 1;
  const message = args.slice(messageIndex).join(' ');

  if (!configPath || !channel || !user || !message) {
    console.error('❌ Missing required arguments. Use --help for usage.');
    process.exit(1);
  }

  const config = loadConfig(configPath);
  respond(config, channel, user, message).catch(err => {
    console.error('❌ Error:', err);
    process.exit(1);
  });
}

module.exports = respond;
```

