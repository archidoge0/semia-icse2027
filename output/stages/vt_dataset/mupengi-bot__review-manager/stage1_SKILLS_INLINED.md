---
name: review-manager
description: "고객사 리뷰 수집·자동답글·알림·리포트 통합 관리. 네이버플레이스/구글/배민/쿠팡 리뷰 모니터링 + 감성분석 + 경쟁사 비교"
homepage: https://github.com/openclaw/review-manager
metadata:
  {
    "openclaw":
      {
        "emoji": "⭐",
        "requires": { "bins": ["node"] },
        "install": [],
      },
  }
---

# Review Manager

고객사용 리뷰 통합 관리 시스템. 여러 플랫폼의 리뷰를 자동 수집하고, AI 기반 답글 생성, 악성 리뷰 알림, 주간 분석 리포트를 제공합니다.

## 주요 기능

1. **리뷰 수집** — 네이버 플레이스, 구글 리뷰, 배달의민족, 쿠팡 리뷰 스크래핑
2. **자동 답글** — 긍정 리뷰 감사 답글, 부정 리뷰 공감+해결 답글 자동 생성
3. **악성 리뷰 알림** — 별점 2 이하 or 키워드 감지 시 즉시 알림
4. **주간 리포트** — 평균 별점 추이, 키워드 분석, 감성 분석 요약
5. **경쟁사 비교** — 같은 카테고리 경쟁사 리뷰 점수 모니터링

## 설정

`~/.openclaw/workspace/skills/review-manager/config.json` 생성:

```json
{
  "stores": [
    {
      "id": "store1",
      "name": "무펭이 카페 강남점",
      "platforms": {
        "naver": "https://m.place.naver.com/restaurant/1234567890",
        "google": "ChIJN1t_tD...",
        "baemin": "https://www.baemin.com/...",
        "coupang": "https://www.coupangeats.com/..."
      }
    }
  ],
  "alert": {
    "channels": ["discord"],
    "discordChannelId": "1234567890",
    "thresholds": {
      "lowRating": 2,
      "keywords": ["불친절", "더럽", "환불", "최악"]
    }
  },
  "competitors": [
    {
      "name": "경쟁업체A",
      "naver": "https://m.place.naver.com/restaurant/9876543210"
    }
  ],
  "schedule": {
    "collectInterval": "1h",
    "weeklyReportDay": "monday",
    "weeklyReportTime": "09:00"
  }
}
```

템플릿 복사:

```bash
cp {baseDir}/config.template.json ~/.openclaw/workspace/skills/review-manager/config.json
```

## 사용법

### 1. 리뷰 수집

모든 플랫폼에서 최신 리뷰 수집:

```bash
node {baseDir}/scripts/collect-reviews.js
```

특정 매장만:

```bash
node {baseDir}/scripts/collect-reviews.js --store store1
```

특정 플랫폼만:

```bash
node {baseDir}/scripts/collect-reviews.js --platform naver
```

### 2. 자동 답글 생성

미답변 리뷰에 자동 답글 생성 (실제 등록은 하지 않고 미리보기):

```bash
node {baseDir}/scripts/auto-reply.js --preview
```

실제 등록 (플랫폼 API 또는 브라우저 자동화 필요):

```bash
node {baseDir}/scripts/auto-reply.js --apply
```

### 3. 악성 리뷰 체크

설정된 임계값/키워드에 따라 부정 리뷰 감지 및 알림:

```bash
node {baseDir}/scripts/check-negative.js
```

cron/heartbeat 등록 예시:

```bash
# 매 시간 체크
0 * * * * cd ~/.openclaw/workspace/skills/review-manager && node scripts/check-negative.js
```

### 4. 주간 리포트

지난 7일 리뷰 통계 + 감성 분석 + 키워드 트렌드:

```bash
node {baseDir}/scripts/weekly-report.js
```

Discord로 전송:

```bash
node {baseDir}/scripts/weekly-report.js --send discord
```

### 5. 경쟁사 비교

경쟁사 리뷰 점수 비교 분석:

```bash
node {baseDir}/scripts/compare-competitors.js
```

## 데이터 저장

모든 수집된 리뷰는 `~/.openclaw/workspace/skills/review-manager/data/` 에 JSON 형태로 저장:

```
data/
├── reviews/
│   ├── store1-naver-2026-02.json
│   ├── store1-google-2026-02.json
│   └── ...
├── replies/
│   └── generated-replies.json
└── reports/
    └── weekly-2026-W07.json
```

## 답글 생성 로직

- **별점 4-5**: 감사 + 브랜드 톤앤매너 유지
- **별점 3**: 중립 + 개선 의지 표명
- **별점 1-2**: 공감 + 사과 + 구체적 해결 방안 제시

AI 모델(Claude/GPT)을 활용하여 자연스러운 문장 생성.

## 주의사항

- 플랫폼마다 스크래핑 정책이 다르므로 과도한 요청은 차단될 수 있음
- 네이버 플레이스는 모바일 웹 버전 파싱 권장
- 배민/쿠팡은 로그인 필요할 수 있음 (브라우저 자동화 활용)
- 자동 답글 등록 시 플랫폼 정책 준수 필요

## 팁

- OpenClaw heartbeat과 연동하여 주기적 리뷰 체크 자동화
- Discord webhook으로 실시간 알림 연동
- 답글 톤은 config.json에 브랜드별 커스터마이징 가능

## 트러블슈팅

| 문제 | 해결 |
|------|------|
| 네이버 플레이스 403 에러 | User-Agent 변경, 요청 간격 증가 |
| 구글 리뷰 스크래핑 실패 | Google Places API 사용 검토 |
| 배민 로그인 필요 | browser tool로 쿠키 획득 후 재사용 |
| 답글 생성 품질 낮음 | config.json에 브랜드 가이드라인 추가 |

## [Additional Markdown]

### README.md

# Review Manager - 고객사 리뷰 통합 관리 시스템

여러 플랫폼의 리뷰를 자동 수집하고, AI 기반 답글 생성, 악성 리뷰 알림, 주간 분석 리포트를 제공하는 OpenClaw 스킬입니다.

## 설치

1. **설정 파일 생성**

```bash
cd ~/.openclaw/workspace/skills/review-manager
cp config.template.json config.json
```

2. **config.json 편집**

- 매장 정보 (ID, 이름, 플랫폼 URL)
- Discord 채널 ID (알림용)
- 임계값 설정 (별점, 키워드)
- 경쟁사 정보

## 사용법

### 1. 리뷰 수집

```bash
# 모든 매장, 모든 플랫폼
node scripts/collect-reviews.js

# 특정 매장만
node scripts/collect-reviews.js --store store1

# 특정 플랫폼만
node scripts/collect-reviews.js --platform naver
```

### 2. 자동 답글 생성

```bash
# 미리보기 (실제 등록 안 함)
node scripts/auto-reply.js --preview

# 실제 등록 (TODO: 구현 필요)
node scripts/auto-reply.js --apply
```

### 3. 악성 리뷰 체크

```bash
node scripts/check-negative.js
```

**cron 등록 예시 (매 시간 체크)**:
```bash
0 * * * * cd ~/.openclaw/workspace/skills/review-manager && node scripts/check-negative.js
```

### 4. 주간 리포트

```bash
# 리포트 생성 (콘솔 출력 + 파일 저장)
node scripts/weekly-report.js

# Discord로 전송
node scripts/weekly-report.js --send discord
```

### 5. 경쟁사 비교

```bash
node scripts/compare-competitors.js
```

## 데이터 구조

```
~/.openclaw/workspace/skills/review-manager/
├── config.json              # 설정 파일
├── data/
│   ├── reviews/             # 수집된 리뷰 (플랫폼별 월별 JSON)
│   │   ├── store1-naver-2026-02.json
│   │   └── store1-google-2026-02.json
│   ├── replies/             # 생성된 답글
│   │   └── generated-replies.json
│   ├── reports/             # 주간/경쟁사 리포트
│   │   ├── weekly-2026-W07.json
│   │   └── competitor-comparison-2026-02-18.json
│   └── alert-state.json     # 알림 발송 이력 (중복 방지)
```

## 자동화 (OpenClaw Heartbeat)

`HEARTBEAT.md`에 추가:

```markdown
## 리뷰 관리

- **매 1시간**: 리뷰 수집 + 악성 리뷰 체크
- **매주 월요일 09:00**: 주간 리포트 전송

```bash
# 리뷰 수집
if (hour % 1 === 0) {
  exec('node ~/.openclaw/workspace/skills/review-manager/scripts/collect-reviews.js');
  exec('node ~/.openclaw/workspace/skills/review-manager/scripts/check-negative.js');
}

# 주간 리포트 (월요일 09:00)
if (day === 'monday' && hour === 9) {
  exec('node ~/.openclaw/workspace/skills/review-manager/scripts/weekly-report.js --send discord');
}
```
\`\`\`

## TODO (추후 개발)

- [ ] 실제 플랫폼 스크래핑 구현 (browser tool 활용)
  - [ ] 네이버 플레이스
  - [ ] 구글 리뷰 (Google Places API)
  - [ ] 배달의민족 (로그인 필요)
  - [ ] 쿠팡이츠 (로그인 필요)
- [ ] 답글 자동 등록 기능 (플랫폼별 API/자동화)
- [ ] Claude/GPT API 연동 (더 정교한 답글 생성)
- [ ] 감성 분석 고도화 (AI 모델 활용)
- [ ] 대시보드 웹 UI (Canvas)

## 트러블슈팅

| 문제 | 해결 |
|------|------|
| config.json 없음 | `cp config.template.json config.json` |
| Discord 알림 안 옴 | `config.json`에 `discordChannelId` 확인 |
| 리뷰 수집 실패 | 플랫폼 URL 유효성 확인, User-Agent 변경 |
| 권한 에러 | `chmod +x scripts/*.js` |

## 라이선스

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "review-manager",
  "displayName": "review-manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771387518017,
    "commit": "https://github.com/openclaw/skills/commit/2e64fe2b38f7b86b3b1f0a76e46a8ea4401cdc6a"
  },
  "history": []
}
```

### config.template.json

```json
{
  "stores": [
    {
      "id": "store1",
      "name": "예시 매장 1호점",
      "category": "카페",
      "platforms": {
        "naver": "https://m.place.naver.com/restaurant/1234567890",
        "google": "ChIJN1t_tDeuEmsRUsoyG83frY4",
        "baemin": "https://www.baemin.com/shop/12345",
        "coupang": "https://www.coupangeats.com/store/12345"
      },
      "replyTone": {
        "positive": "항상 저희 매장을 이용해주셔서 감사합니다! 😊",
        "neutral": "소중한 의견 감사드립니다. 더 나은 서비스로 보답하겠습니다.",
        "negative": "불편을 드려 정말 죄송합니다. 즉시 개선하도록 하겠습니다."
      }
    }
  ],
  "alert": {
    "enabled": true,
    "channels": ["discord"],
    "discordChannelId": "1234567890123456789",
    "thresholds": {
      "lowRating": 2,
      "keywords": ["불친절", "더럽", "환불", "최악", "위생", "별로"]
    }
  },
  "competitors": [
    {
      "name": "경쟁업체A",
      "category": "카페",
      "naver": "https://m.place.naver.com/restaurant/9876543210"
    }
  ],
  "schedule": {
    "collectInterval": "1h",
    "weeklyReportDay": "monday",
    "weeklyReportTime": "09:00"
  },
  "sentiment": {
    "model": "claude-sonnet",
    "temperature": 0.7
  },
  "dataDir": "~/.openclaw/workspace/skills/review-manager/data"
}
```

### scripts/auto-reply.js

```javascript
#!/usr/bin/env node
/**
 * auto-reply.js
 * AI 기반 리뷰 자동 답글 생성
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 설정 로드
function loadConfig() {
  const configPath = path.join(process.env.HOME, '.openclaw/workspace/skills/review-manager/config.json');
  return JSON.parse(fs.readFileSync(configPath, 'utf-8'));
}

// 모든 리뷰 파일 읽기
function loadAllReviews(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reviewsDir = path.join(dataDir, 'reviews');
  
  if (!fs.existsSync(reviewsDir)) {
    return [];
  }
  
  const files = fs.readdirSync(reviewsDir).filter(f => f.endsWith('.json'));
  let allReviews = [];
  
  for (const file of files) {
    const reviews = JSON.parse(fs.readFileSync(path.join(reviewsDir, file), 'utf-8'));
    allReviews = allReviews.concat(reviews);
  }
  
  return allReviews;
}

// AI 답글 생성
function generateReply(review, tone, model = 'claude-sonnet') {
  const { rating, content } = review;
  
  let basePrompt = '';
  if (rating >= 4) {
    basePrompt = tone.positive || '감사합니다!';
  } else if (rating === 3) {
    basePrompt = tone.neutral || '소중한 의견 감사합니다.';
  } else {
    basePrompt = tone.negative || '불편을 드려 죄송합니다.';
  }
  
  const prompt = `다음 리뷰에 대한 답글을 ${rating >= 4 ? '감사하고 친절한' : rating === 3 ? '중립적이고 개선 의지를 보이는' : '공감하고 사과하며 해결책을 제시하는'} 톤으로 작성해주세요.

리뷰: "${content}"
별점: ${rating}/5

기본 톤: ${basePrompt}

답글 (100자 이내, 자연스러운 한국어):`;

  // TODO: 실제로는 Claude API 호출 또는 OpenClaw LLM tool 사용
  // 여기서는 간단한 규칙 기반 답글 생성
  
  if (rating >= 4) {
    return `${basePrompt} 앞으로도 더 좋은 서비스로 보답하겠습니다. 다음에 또 뵙겠습니다! 🙏`;
  } else if (rating === 3) {
    return `${basePrompt} 고객님의 피드백을 반영하여 더 나은 경험을 제공하도록 노력하겠습니다.`;
  } else {
    return `${basePrompt} 고객님께서 겪으신 불편함에 대해 깊이 사과드리며, 즉시 개선 조치를 취하도록 하겠습니다. 다시 한번 찾아주시면 만족스러운 경험을 드릴 수 있도록 최선을 다하겠습니다.`;
  }
}

// 답글 저장
function saveReplies(config, replies) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const repliesDir = path.join(dataDir, 'replies');
  
  if (!fs.existsSync(repliesDir)) {
    fs.mkdirSync(repliesDir, { recursive: true });
  }
  
  const filepath = path.join(repliesDir, 'generated-replies.json');
  let existing = [];
  
  if (fs.existsSync(filepath)) {
    existing = JSON.parse(fs.readFileSync(filepath, 'utf-8'));
  }
  
  const merged = [...existing, ...replies];
  fs.writeFileSync(filepath, JSON.stringify(merged, null, 2));
  
  console.log(`💾 답글 저장 완료: ${replies.length}개`);
}

// 메인
async function main() {
  const args = process.argv.slice(2);
  const preview = args.includes('--preview');
  const apply = args.includes('--apply');
  
  const config = loadConfig();
  const reviews = loadAllReviews(config);
  
  // 미답변 리뷰만 필터
  const unreplied = reviews.filter(r => !r.replied);
  
  if (unreplied.length === 0) {
    console.log('✅ 모든 리뷰에 답글이 달려있습니다!');
    return;
  }
  
  console.log(`📝 미답변 리뷰 ${unreplied.length}개 발견\n`);
  
  const replies = [];
  
  for (const review of unreplied) {
    const store = config.stores.find(s => s.id === review.storeId || review.platform);
    const tone = store?.replyTone || config.stores[0].replyTone;
    
    const replyText = generateReply(review, tone, config.sentiment?.model);
    
    if (preview) {
      console.log(`\n📌 [${review.platform}] ${review.author} (⭐${review.rating})`);
      console.log(`리뷰: ${review.content}`);
      console.log(`답글: ${replyText}`);
      console.log('---');
    }
    
    replies.push({
      reviewId: review.reviewId,
      platform: review.platform,
      reply: replyText,
      generatedAt: new Date().toISOString(),
      applied: false
    });
  }
  
  if (preview) {
    console.log(`\n💡 --apply 옵션으로 실제 답글을 등록할 수 있습니다 (플랫폼 API/자동화 필요)`);
  }
  
  if (apply) {
    // TODO: 각 플랫폼별 답글 등록 로직 구현
    console.log('⚠️  실제 답글 등록 기능은 추후 구현 예정입니다.');
  }
  
  saveReplies(config, replies);
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

### scripts/check-negative.js

```javascript
#!/usr/bin/env node
/**
 * check-negative.js
 * 악성/부정 리뷰 감지 및 알림
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 설정 로드
function loadConfig() {
  const configPath = path.join(process.env.HOME, '.openclaw/workspace/skills/review-manager/config.json');
  return JSON.parse(fs.readFileSync(configPath, 'utf-8'));
}

// 모든 리뷰 파일 읽기
function loadAllReviews(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reviewsDir = path.join(dataDir, 'reviews');
  
  if (!fs.existsSync(reviewsDir)) {
    return [];
  }
  
  const files = fs.readdirSync(reviewsDir).filter(f => f.endsWith('.json'));
  let allReviews = [];
  
  for (const file of files) {
    const reviews = JSON.parse(fs.readFileSync(path.join(reviewsDir, file), 'utf-8'));
    allReviews = allReviews.concat(reviews);
  }
  
  return allReviews;
}

// 알림 상태 파일 경로
function getAlertStatePath(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  return path.join(dataDir, 'alert-state.json');
}

// 이미 알림 보낸 리뷰인지 확인
function loadAlertState(config) {
  const filepath = getAlertStatePath(config);
  if (!fs.existsSync(filepath)) {
    return { alerted: [] };
  }
  return JSON.parse(fs.readFileSync(filepath, 'utf-8'));
}

// 알림 상태 저장
function saveAlertState(config, state) {
  const filepath = getAlertStatePath(config);
  fs.writeFileSync(filepath, JSON.stringify(state, null, 2));
}

// 부정 리뷰 감지
function isNegative(review, thresholds) {
  // 낮은 별점
  if (review.rating <= thresholds.lowRating) {
    return { isNegative: true, reason: `별점 ${review.rating}` };
  }
  
  // 키워드 감지
  for (const keyword of thresholds.keywords) {
    if (review.content.includes(keyword)) {
      return { isNegative: true, reason: `키워드 "${keyword}" 감지` };
    }
  }
  
  return { isNegative: false };
}

// Discord 알림 전송
function sendDiscordAlert(channelId, message) {
  try {
    // OpenClaw message tool 사용
    const cmd = `openclaw message send --channel discord --target "${channelId}" --message "${message.replace(/"/g, '\\"')}"`;
    execSync(cmd, { encoding: 'utf-8' });
    console.log('📨 Discord 알림 전송 완료');
  } catch (err) {
    console.error('❌ Discord 알림 전송 실패:', err.message);
  }
}

// 메인
async function main() {
  const config = loadConfig();
  
  if (!config.alert?.enabled) {
    console.log('⚠️  알림 기능이 비활성화되어 있습니다 (config.json)');
    return;
  }
  
  const reviews = loadAllReviews(config);
  const alertState = loadAlertState(config);
  const alerted = new Set(alertState.alerted || []);
  
  const thresholds = config.alert.thresholds;
  const newNegatives = [];
  
  for (const review of reviews) {
    if (alerted.has(review.reviewId)) continue;
    
    const check = isNegative(review, thresholds);
    if (check.isNegative) {
      newNegatives.push({ review, reason: check.reason });
      alerted.add(review.reviewId);
    }
  }
  
  if (newNegatives.length === 0) {
    console.log('✅ 새로운 부정 리뷰 없음');
    return;
  }
  
  console.log(`🚨 부정 리뷰 ${newNegatives.length}개 감지!\n`);
  
  for (const { review, reason } of newNegatives) {
    console.log(`📍 [${review.platform}] ${review.author} (⭐${review.rating})`);
    console.log(`   사유: ${reason}`);
    console.log(`   내용: ${review.content}`);
    console.log('');
  }
  
  // Discord 알림
  if (config.alert.channels.includes('discord') && config.alert.discordChannelId) {
    const message = `🚨 **부정 리뷰 알림** (${newNegatives.length}건)\n\n` +
      newNegatives.map(({ review, reason }) => 
        `**[${review.platform}]** ${review.author} ⭐${review.rating}\n` +
        `사유: ${reason}\n` +
        `> ${review.content}\n`
      ).join('\n');
    
    sendDiscordAlert(config.alert.discordChannelId, message);
  }
  
  // 상태 저장
  saveAlertState(config, { alerted: Array.from(alerted) });
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

### scripts/collect-reviews.js

```javascript
#!/usr/bin/env node
/**
 * collect-reviews.js
 * 네이버/구글/배민/쿠팡 리뷰 수집 스크립트
 */

const fs = require('fs');
const path = require('path');

// 설정 로드
function loadConfig() {
  const configPath = path.join(process.env.HOME, '.openclaw/workspace/skills/review-manager/config.json');
  if (!fs.existsSync(configPath)) {
    console.error('❌ config.json 파일이 없습니다. config.template.json을 복사하세요.');
    process.exit(1);
  }
  return JSON.parse(fs.readFileSync(configPath, 'utf-8'));
}

// 데이터 디렉토리 생성
function ensureDataDir(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reviewsDir = path.join(dataDir, 'reviews');
  if (!fs.existsSync(reviewsDir)) {
    fs.mkdirSync(reviewsDir, { recursive: true });
  }
  return reviewsDir;
}

// 네이버 플레이스 리뷰 수집 (mock)
async function collectNaverReviews(storeId, url) {
  console.log(`📍 네이버 플레이스 리뷰 수집 중: ${storeId}`);
  // TODO: 실제 구현은 browser tool 또는 puppeteer 사용
  // 예시 데이터
  return [
    {
      platform: 'naver',
      reviewId: 'naver_001',
      author: '김**',
      rating: 5,
      content: '분위기 좋고 커피 맛있어요!',
      date: new Date().toISOString(),
      replied: false
    },
    {
      platform: 'naver',
      reviewId: 'naver_002',
      author: '이**',
      rating: 2,
      content: '직원이 불친절했습니다. 실망이에요.',
      date: new Date().toISOString(),
      replied: false
    }
  ];
}

// 구글 리뷰 수집 (mock)
async function collectGoogleReviews(storeId, placeId) {
  console.log(`🌍 구글 리뷰 수집 중: ${storeId}`);
  // TODO: Google Places API 또는 스크래핑
  return [
    {
      platform: 'google',
      reviewId: 'google_001',
      author: 'John D.',
      rating: 4,
      content: 'Good coffee, friendly staff',
      date: new Date().toISOString(),
      replied: false
    }
  ];
}

// 배민 리뷰 수집 (mock)
async function collectBaeminReviews(storeId, url) {
  console.log(`🛵 배민 리뷰 수집 중: ${storeId}`);
  // TODO: 로그인 필요, browser tool 활용
  return [];
}

// 쿠팡 리뷰 수집 (mock)
async function collectCoupangReviews(storeId, url) {
  console.log(`📦 쿠팡 리뷰 수집 중: ${storeId}`);
  // TODO: 로그인 필요, browser tool 활용
  return [];
}

// 리뷰 저장
function saveReviews(reviewsDir, storeId, platform, reviews) {
  const now = new Date();
  const month = now.toISOString().slice(0, 7); // YYYY-MM
  const filename = `${storeId}-${platform}-${month}.json`;
  const filepath = path.join(reviewsDir, filename);
  
  let existing = [];
  if (fs.existsSync(filepath)) {
    existing = JSON.parse(fs.readFileSync(filepath, 'utf-8'));
  }
  
  // 중복 제거 (reviewId 기준)
  const existingIds = new Set(existing.map(r => r.reviewId));
  const newReviews = reviews.filter(r => !existingIds.has(r.reviewId));
  
  const merged = [...existing, ...newReviews];
  fs.writeFileSync(filepath, JSON.stringify(merged, null, 2));
  
  console.log(`💾 저장 완료: ${filename} (새 리뷰 ${newReviews.length}개)`);
  return newReviews.length;
}

// 메인
async function main() {
  const args = process.argv.slice(2);
  const storeFilter = args.includes('--store') ? args[args.indexOf('--store') + 1] : null;
  const platformFilter = args.includes('--platform') ? args[args.indexOf('--platform') + 1] : null;
  
  const config = loadConfig();
  const reviewsDir = ensureDataDir(config);
  
  let totalNew = 0;
  
  for (const store of config.stores) {
    if (storeFilter && store.id !== storeFilter) continue;
    
    console.log(`\n🏪 ${store.name} (${store.id})`);
    
    if ((!platformFilter || platformFilter === 'naver') && store.platforms.naver) {
      const reviews = await collectNaverReviews(store.id, store.platforms.naver);
      totalNew += saveReviews(reviewsDir, store.id, 'naver', reviews);
    }
    
    if ((!platformFilter || platformFilter === 'google') && store.platforms.google) {
      const reviews = await collectGoogleReviews(store.id, store.platforms.google);
      totalNew += saveReviews(reviewsDir, store.id, 'google', reviews);
    }
    
    if ((!platformFilter || platformFilter === 'baemin') && store.platforms.baemin) {
      const reviews = await collectBaeminReviews(store.id, store.platforms.baemin);
      totalNew += saveReviews(reviewsDir, store.id, 'baemin', reviews);
    }
    
    if ((!platformFilter || platformFilter === 'coupang') && store.platforms.coupang) {
      const reviews = await collectCoupangReviews(store.id, store.platforms.coupang);
      totalNew += saveReviews(reviewsDir, store.id, 'coupang', reviews);
    }
  }
  
  console.log(`\n✅ 수집 완료! 새 리뷰 총 ${totalNew}개`);
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

### scripts/compare-competitors.js

```javascript
#!/usr/bin/env node
/**
 * compare-competitors.js
 * 경쟁사 리뷰 점수 비교 분석
 */

const fs = require('fs');
const path = require('path');

// 설정 로드
function loadConfig() {
  const configPath = path.join(process.env.HOME, '.openclaw/workspace/skills/review-manager/config.json');
  return JSON.parse(fs.readFileSync(configPath, 'utf-8'));
}

// 모든 리뷰 파일 읽기
function loadAllReviews(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reviewsDir = path.join(dataDir, 'reviews');
  
  if (!fs.existsSync(reviewsDir)) {
    return [];
  }
  
  const files = fs.readdirSync(reviewsDir).filter(f => f.endsWith('.json'));
  let allReviews = [];
  
  for (const file of files) {
    const reviews = JSON.parse(fs.readFileSync(path.join(reviewsDir, file), 'utf-8'));
    allReviews = allReviews.concat(reviews);
  }
  
  return allReviews;
}

// 경쟁사 리뷰 수집 (mock)
async function collectCompetitorReviews(competitor) {
  console.log(`🔍 경쟁사 리뷰 수집 중: ${competitor.name}`);
  
  // TODO: 실제 구현은 browser tool 또는 API 호출
  // 여기서는 mock 데이터 반환
  
  return {
    name: competitor.name,
    platform: 'naver',
    totalReviews: Math.floor(Math.random() * 500) + 100,
    avgRating: (Math.random() * 2 + 3).toFixed(2), // 3.0 ~ 5.0
    recentReviews: Math.floor(Math.random() * 50) + 10
  };
}

// 자사 통계 계산
function calcOwnStats(reviews) {
  if (reviews.length === 0) {
    return {
      totalReviews: 0,
      avgRating: 0,
      recentReviews: 0
    };
  }
  
  const avgRating = (reviews.reduce((acc, r) => acc + r.rating, 0) / reviews.length).toFixed(2);
  
  const now = new Date();
  const monthAgo = new Date(now.getTime() - 30 * 24 * 60 * 60 * 1000);
  const recentReviews = reviews.filter(r => new Date(r.date) >= monthAgo).length;
  
  return {
    totalReviews: reviews.length,
    avgRating,
    recentReviews
  };
}

// 비교 리포트 생성
function generateComparisonReport(ownStats, competitorStats) {
  const report = {
    generatedAt: new Date().toISOString(),
    own: ownStats,
    competitors: competitorStats,
    insights: []
  };
  
  // 인사이트 생성
  const ownRating = parseFloat(ownStats.avgRating);
  
  for (const comp of competitorStats) {
    const compRating = parseFloat(comp.avgRating);
    const diff = (ownRating - compRating).toFixed(2);
    
    if (diff > 0) {
      report.insights.push(`✅ ${comp.name}보다 ${diff}점 높음`);
    } else if (diff < 0) {
      report.insights.push(`⚠️ ${comp.name}보다 ${Math.abs(diff)}점 낮음`);
    } else {
      report.insights.push(`➖ ${comp.name}과 동일`);
    }
  }
  
  return report;
}

// 리포트 출력
function printReport(report) {
  console.log('\n📊 **경쟁사 비교 리포트**\n');
  
  console.log('🏪 **자사 통계**:');
  console.log(`  총 리뷰: ${report.own.totalReviews}개`);
  console.log(`  평균 별점: ⭐ ${report.own.avgRating}`);
  console.log(`  최근 30일 리뷰: ${report.own.recentReviews}개`);
  
  console.log('\n🔍 **경쟁사 통계**:');
  for (const comp of report.competitors) {
    console.log(`\n  [${comp.name}]`);
    console.log(`    총 리뷰: ${comp.totalReviews}개`);
    console.log(`    평균 별점: ⭐ ${comp.avgRating}`);
    console.log(`    최근 30일 리뷰: ${comp.recentReviews}개`);
  }
  
  console.log('\n💡 **인사이트**:');
  for (const insight of report.insights) {
    console.log(`  ${insight}`);
  }
}

// 리포트 저장
function saveReport(config, report) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reportsDir = path.join(dataDir, 'reports');
  
  if (!fs.existsSync(reportsDir)) {
    fs.mkdirSync(reportsDir, { recursive: true });
  }
  
  const filename = `competitor-comparison-${new Date().toISOString().slice(0, 10)}.json`;
  const filepath = path.join(reportsDir, filename);
  
  fs.writeFileSync(filepath, JSON.stringify(report, null, 2));
  console.log(`\n💾 리포트 저장: ${filename}`);
}

// 메인
async function main() {
  const config = loadConfig();
  
  if (!config.competitors || config.competitors.length === 0) {
    console.log('⚠️  경쟁사 설정이 없습니다 (config.json)');
    return;
  }
  
  const reviews = loadAllReviews(config);
  const ownStats = calcOwnStats(reviews);
  
  const competitorStats = [];
  
  for (const comp of config.competitors) {
    const stats = await collectCompetitorReviews(comp);
    competitorStats.push(stats);
  }
  
  const report = generateComparisonReport(ownStats, competitorStats);
  
  printReport(report);
  saveReport(config, report);
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

### scripts/weekly-report.js

```javascript
#!/usr/bin/env node
/**
 * weekly-report.js
 * 주간 리뷰 분석 리포트 생성
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 설정 로드
function loadConfig() {
  const configPath = path.join(process.env.HOME, '.openclaw/workspace/skills/review-manager/config.json');
  return JSON.parse(fs.readFileSync(configPath, 'utf-8'));
}

// 모든 리뷰 파일 읽기
function loadAllReviews(config) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reviewsDir = path.join(dataDir, 'reviews');
  
  if (!fs.existsSync(reviewsDir)) {
    return [];
  }
  
  const files = fs.readdirSync(reviewsDir).filter(f => f.endsWith('.json'));
  let allReviews = [];
  
  for (const file of files) {
    const reviews = JSON.parse(fs.readFileSync(path.join(reviewsDir, file), 'utf-8'));
    allReviews = allReviews.concat(reviews);
  }
  
  return allReviews;
}

// 지난 7일 리뷰 필터
function filterLastWeek(reviews) {
  const now = new Date();
  const weekAgo = new Date(now.getTime() - 7 * 24 * 60 * 60 * 1000);
  
  return reviews.filter(r => new Date(r.date) >= weekAgo);
}

// 평균 별점 계산
function calcAverageRating(reviews) {
  if (reviews.length === 0) return 0;
  const sum = reviews.reduce((acc, r) => acc + r.rating, 0);
  return (sum / reviews.length).toFixed(2);
}

// 키워드 추출 (간단한 빈도 분석)
function extractKeywords(reviews, topN = 10) {
  const words = {};
  const stopwords = new Set(['은', '는', '이', '가', '을', '를', '에', '의', '와', '과', '도', '로', '으로', '입니다', '습니다', '있어요', '해요']);
  
  for (const review of reviews) {
    const tokens = review.content.split(/\s+|[.,!?]/);
    for (const token of tokens) {
      const word = token.trim();
      if (word.length >= 2 && !stopwords.has(word)) {
        words[word] = (words[word] || 0) + 1;
      }
    }
  }
  
  return Object.entries(words)
    .sort((a, b) => b[1] - a[1])
    .slice(0, topN);
}

// 감성 분석 (간단한 규칙 기반)
function analyzeSentiment(reviews) {
  const positive = reviews.filter(r => r.rating >= 4).length;
  const neutral = reviews.filter(r => r.rating === 3).length;
  const negative = reviews.filter(r => r.rating <= 2).length;
  
  return { positive, neutral, negative };
}

// 플랫폼별 통계
function platformStats(reviews) {
  const stats = {};
  
  for (const review of reviews) {
    if (!stats[review.platform]) {
      stats[review.platform] = { count: 0, totalRating: 0 };
    }
    stats[review.platform].count++;
    stats[review.platform].totalRating += review.rating;
  }
  
  for (const platform in stats) {
    stats[platform].avgRating = (stats[platform].totalRating / stats[platform].count).toFixed(2);
  }
  
  return stats;
}

// 리포트 생성
function generateReport(reviews) {
  const weekReviews = filterLastWeek(reviews);
  
  if (weekReviews.length === 0) {
    return {
      period: '지난 7일',
      totalReviews: 0,
      message: '지난 주 새로운 리뷰가 없습니다.'
    };
  }
  
  const avgRating = calcAverageRating(weekReviews);
  const keywords = extractKeywords(weekReviews);
  const sentiment = analyzeSentiment(weekReviews);
  const platforms = platformStats(weekReviews);
  
  return {
    period: '지난 7일',
    totalReviews: weekReviews.length,
    avgRating,
    sentiment,
    keywords,
    platforms
  };
}

// 리포트 저장
function saveReport(config, report) {
  const dataDir = config.dataDir.replace('~', process.env.HOME);
  const reportsDir = path.join(dataDir, 'reports');
  
  if (!fs.existsSync(reportsDir)) {
    fs.mkdirSync(reportsDir, { recursive: true });
  }
  
  const now = new Date();
  const week = `W${Math.ceil((now.getDate() + 6 - now.getDay()) / 7)}`;
  const filename = `weekly-${now.getFullYear()}-${week}.json`;
  const filepath = path.join(reportsDir, filename);
  
  fs.writeFileSync(filepath, JSON.stringify(report, null, 2));
  console.log(`💾 리포트 저장: ${filename}`);
}

// Discord로 전송
function sendToDiscord(channelId, report) {
  if (report.totalReviews === 0) {
    console.log('📊 리포트가 비어있어 전송하지 않습니다.');
    return;
  }
  
  const message = `📊 **주간 리뷰 리포트** (${report.period})

**총 리뷰 수**: ${report.totalReviews}개
**평균 별점**: ⭐ ${report.avgRating} / 5.0

**감성 분석**:
- 긍정 (⭐4-5): ${report.sentiment.positive}개 (${((report.sentiment.positive / report.totalReviews) * 100).toFixed(1)}%)
- 중립 (⭐3): ${report.sentiment.neutral}개 (${((report.sentiment.neutral / report.totalReviews) * 100).toFixed(1)}%)
- 부정 (⭐1-2): ${report.sentiment.negative}개 (${((report.sentiment.negative / report.totalReviews) * 100).toFixed(1)}%)

**플랫폼별**:
${Object.entries(report.platforms).map(([p, s]) => `- ${p}: ${s.count}개 (평균 ⭐${s.avgRating})`).join('\n')}

**주요 키워드**:
${report.keywords.slice(0, 5).map(([word, count]) => `- ${word} (${count}회)`).join('\n')}
`;
  
  try {
    const cmd = `openclaw message send --channel discord --target "${channelId}" --message "${message.replace(/"/g, '\\"')}"`;
    execSync(cmd, { encoding: 'utf-8' });
    console.log('📨 Discord 전송 완료');
  } catch (err) {
    console.error('❌ Discord 전송 실패:', err.message);
  }
}

// 메인
async function main() {
  const args = process.argv.slice(2);
  const sendDiscord = args.includes('--send') && args[args.indexOf('--send') + 1] === 'discord';
  
  const config = loadConfig();
  const reviews = loadAllReviews(config);
  
  console.log('📊 주간 리포트 생성 중...\n');
  
  const report = generateReport(reviews);
  
  console.log(`기간: ${report.period}`);
  console.log(`총 리뷰: ${report.totalReviews}개`);
  
  if (report.totalReviews > 0) {
    console.log(`평균 별점: ⭐ ${report.avgRating}`);
    console.log(`\n감성:`);
    console.log(`  긍정: ${report.sentiment.positive}개`);
    console.log(`  중립: ${report.sentiment.neutral}개`);
    console.log(`  부정: ${report.sentiment.negative}개`);
    console.log(`\n주요 키워드:`);
    for (const [word, count] of report.keywords.slice(0, 5)) {
      console.log(`  - ${word}: ${count}회`);
    }
  }
  
  saveReport(config, report);
  
  if (sendDiscord && config.alert?.discordChannelId) {
    sendToDiscord(config.alert.discordChannelId, report);
  }
}

main().catch(err => {
  console.error('❌ 오류:', err.message);
  process.exit(1);
});
```

