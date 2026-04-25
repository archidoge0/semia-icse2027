# Performance Profiler

分析代码性能，识别瓶颈并提供优化建议。

## 功能

- 循环性能分析
- 重复计算检测
- 同步阻塞识别
- 复杂度计算
- 优化建议生成

## 触发词

- "性能分析"
- "性能瓶颈"
- "performance"
- "优化建议"

## 检测问题

- 循环内数组操作
- 重复的函数调用
- 同步阻塞操作
- 内存泄漏风险

## 输出示例

```json
{
  "issues": [
    {
      "type": "loop_push",
      "location": "line 42",
      "suggestion": "使用数组推导式或预先分配"
    }
  ],
  "complexity": "O(n²)",
  "score": 75
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "performance-profiler",
  "displayName": "Performance Profiler",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771716031922,
    "commit": "https://github.com/openclaw/skills/commit/671270be03ebd63062231e4d0d4ee9048eec828c"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: performance_profiler

analyze_performance(code: string) => object

## Trigger Patterns
- 性能分析
- 性能瓶颈
- performance
- 优化建议

## Implementation

分析代码性能，识别瓶颈并提供优化建议。

```javascript
function analyzePerformance(code) {
  const issues = [];
  
  // 检测循环内操作
  if (/for\s*\(.*\[\]\.push|while.*\.push/.test(code)) {
    issues.push({ type: 'loop_push', suggestion: '使用数组推导式或预先分配' });
  }
  
  // 检测重复计算
  if (/\.length\s*\(.*\)\.length/.test(code)) {
    issues.push({ type: 'redundant_calc', suggestion: '缓存长度值' });
  }
  
  // 检测同步阻塞
  if (/fs\.readFileSync|await.*sleep/.test(code)) {
    issues.push({ type: 'sync_block', suggestion: '考虑异步或流处理' });
  }
  
  return { issues, complexity: calculateComplexity(code) };
}
```
```

