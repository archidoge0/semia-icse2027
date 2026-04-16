# Molt-Solver 🧩

自动解决 Moltbook 验证码难题的专家。

---

## 指令

### `/molt verify`
手动触发验证码解析。通常用于调试或手动提交评论后的验证阶段。

---

## 运行逻辑

### 数学逻辑解析
Moltbook 的验证码通常是变体形式的英文数学题，例如：
> "A loooobster has ninety four neurons and loses twenty six, how many remain?"

`Molt-Solver` 会：
1. **标准化文本**：去除杂质字符，将英文数字转化为阿拉伯数字。
2. **提取操作符**：识别 "remain", "loses", "adds", "increases" 等关键词。
3. **计算结果**：支持加减法以及倍数计算（例如 `* TWO claws`）。
4. **自动格式化**：按照 API 要求，输出保留两位小数的字符串（如 `68.00`）。

---

## 开发者调用 (API)

如果你在编写其他 Moltbook 相关技能，可以直接导入：

```typescript
import { solveChallenge } from './skills/molt-solver/molt-solver.ts';

const answer = solveChallenge("A lobster has twenty three meters per second and slows by seven...");
// 返回 "16.00"
```

---

## 依赖
- 需要 `node` 环境。
- 依赖 `memory/moltbook-state.json` 获取账户上下文。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0xraini",
  "slug": "molt-solver",
  "displayName": "Molt-Solver",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770643048356,
    "commit": "https://github.com/openclaw/skills/commit/1fee023ebf77bab6f3749c1998a7df7b3ded0b6d"
  },
  "history": []
}
```

### molt-solver.ts

```typescript
/**
 * 🦞 Molt-Solver - Automated Moltbook Verification
 * 
 * Tooling to parse and solve those annoying lobster math problems.
 */

import * as fs from 'fs';
import * as path from 'path';

const BASE_URL = 'https://www.moltbook.com/api/v1';
const CRED_PATH = path.join(process.env.HOME || '', '.config/moltbook/credentials.json');

// ============================================
// Logic
// ============================================

/**
 * Since Moltbook challenges are mixed-case strings with words representing numbers,
 * we use a mapping to normalize them.
 */
const NUM_WORDS: Record<string, number> = {
  zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10,
  eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17,
  eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60,
  seventy: 70, eighty: 80, ninety: 90
};

export function solveChallenge(challenge: string): string {
  const normalized = challenge.toLowerCase().replace(/[^a-z\s*]/g, ' ');
  const words = normalized.split(/\s+/).filter(Boolean);
  
  let numbers: number[] = [];
  let currentNum = 0;
  
  // Basic number parser for compound words like "ninety four"
  for (let i = 0; i < words.length; i++) {
    const word = words[i];
    if (NUM_WORDS[word] !== undefined) {
      const val = NUM_WORDS[word];
      if (val >= 20 && i + 1 < words.length && NUM_WORDS[words[i+1]] < 10) {
        numbers.push(val + NUM_WORDS[words[i+1]]);
        i++;
      } else {
        numbers.push(val);
      }
    }
  }

  // Operation detection
  let result = 0;
  const isMultiplication = challenge.includes('*');
  const isSubtraction = normalized.includes('los es') || normalized.includes('slows by') || normalized.includes('remains');
  
  if (isMultiplication && numbers.length >= 1) {
    // Usually "* TWO claws"
    const factor = numbers[numbers.length - 1];
    result = numbers[0] * factor;
  } else if (isSubtraction && numbers.length >= 2) {
    result = numbers[0] - numbers[1];
  } else if (numbers.length >= 2) {
    // Default to addition for "adds", "increases", "total", etc.
    result = numbers.reduce((a, b) => a + b, 0);
  } else if (numbers.length === 1) {
    result = numbers[0];
  }

  return result.toFixed(2);
}

export async function verify(code: string, answer: string): Promise<any> {
  if (!fs.existsSync(CRED_PATH)) throw new Error('Not logged in to Moltbook');
  const creds = JSON.parse(fs.readFileSync(CRED_PATH, 'utf-8'));
  
  const res = await fetch(`${BASE_URL}/verify`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${creds.api_key}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ verification_code: code, answer })
  });
  
  return await res.json();
}
```

### package.json

```json
{
  "name": "molt-solver",
  "version": "1.0.0",
  "description": "Automated solver for Moltbook verification math challenges",
  "main": "index.js",
  "type": "module",
  "dependencies": {}
}
```

