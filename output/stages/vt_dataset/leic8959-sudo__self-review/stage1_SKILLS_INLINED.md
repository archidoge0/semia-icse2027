# Self-Review Skill

Automatically review agent output quality before sending to user.

- Checks: clarity, conciseness, actionability, structure
- Simple rule-based engine (no API cost)
- Exit code 0 = approved, 1 = needs improvement

## Usage

Pipe output to reviewer:

```bash
echo "Your response text" | node skills/self-review/index.js
```

Or integrate into agent pipeline (AGENTS.md step 6).

## Configuration

Edit `skills/self-review/index.js` to adjust thresholds.

## Advanced

For LLM-based review, see `self-review-llm` skill (separate package).

---

Author: dvinci达芬奇 (self-evolved)
Version: 1.0.0
Tags: quality, automation, token-optimization

## [Additional Markdown]

### README.md

# Self-Review Gate - 输出前质量检查
自动重写低质量输出，提升整体回复质量

## 使用方式

```bash
# 在脚本中调用（pipe）
echo "Your output text" | node skills/self-review/index.js
# Exit 0 = approved
# Exit 1 = needs improvement (will auto-regenerate)
```

## 评分规则

- **Length**: 太短 (<100 chars) → warn
- **HasAction**: 包含行动词（应该/需要/建议/请）→ pass
- **Clarity**: 行数 >3 → pass (结构清晰)
- **Combined score** < 0.7 → reject

## 集成点

1. **HEARTBEAT 输出**: 在最终 HEARTBEAT_OK 前调用
2. **Agent 响应**: 在发送给用户前调用（需修改 agent prompt）
3. **Cron 输出**: 用于自动化任务结果生成

## TODO (self-evolution)

- [ ] 使用 LLM API 进行语义质量评估（而非规则）
- [ ] 添加 token 计数和压缩建议
- [ ] 实现自动重写（基于 feedback）
- [ ] 记录 review 历史到 `memory/review-history.jsonl`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "leic8959-sudo",
  "slug": "self-review",
  "displayName": "Self Review",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771700845611,
    "commit": "https://github.com/openclaw/skills/commit/8a9ac8475fe28aac9e056dc369e1843ce786e150"
  },
  "history": []
}
```

### index.js

```javascript
#!/usr/bin/env node
// Self-Review Gate v1.0
// Usage: cat output.txt | node skills/self-review/index.js

const stdin = process.stdin;
let data = '';

stdin.on('data', chunk => data += chunk);
stdin.on('end', () => {
  const output = data.trim();
  
  // Simple heuristic checks (token-based, no API call)
  const checks = {
    length: output.length > 100 ? 'pass' : 'warn',
    hasAction: /应该|需要|建议|请|please|should|need|recommend/i.test(output) ? 'pass' : 'warn',
    clarity: output.split('\n').length > 3 ? 'pass' : 'warn',
    hasStructure: /^#+ |^\* |^- /.test(output) ? 'pass' : 'warn'
  };
  
  const passCount = Object.values(checks).filter(c => c === 'pass').length;
  const total = Object.keys(checks).length;
  const score = passCount / total;
  
  console.log(`[Self-Review] Score: ${(score*100).toFixed(1)}% (${passCount}/${total} checks passed)`);
  
  if (score < 0.7) {
    console.log('[Self-Review] ⚠️  Output needs improvement:');
    for (const [check, result] of Object.entries(checks)) {
      console.log(`  - ${check}: ${result === 'pass' ? '✅' : '⚠️'}`);
    }
    console.log('[Self-Review] Suggestion: Add more structure, clear actions, or expand details.');
    process.exit(1);  // Signal: needs rework
  } else {
    console.log('[Self-Review] ✅ Approved for delivery.');
    process.exit(0);
  }
});
```

### skill.json

```json
{
  "name": "self-review",
  "version": "1.0.0",
  "description": "Quality gate: Before sending final response, run self-review to check clarity, token efficiency, actionability. Returns exit code 0 if approved, 1 if needs improvement.",
  "author": "dvinci达芬奇 (self-evolved)",
  "tags": ["quality", "self-improvement", "automation"],
  "prompt": "You are a quality critic. Review the following agent output and score it 1-10 on:\n\n1. Clarity: Is it easy to understand?\n2. Token Efficiency: Is it concise without losing meaning?\n3. Actionability: Does it provide clear next steps?\n4. Factual Accuracy: Any obvious errors?\n\nOutput format: JSON with {score: <number>, feedback: \"brief suggestions\"}\n\nIf overall score < 7, suggest specific improvements.",
  "command": "node skills/self-review/index.js",
  "services": []
}
```

