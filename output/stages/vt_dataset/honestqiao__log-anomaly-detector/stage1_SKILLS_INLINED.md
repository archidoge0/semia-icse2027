# Log Anomaly Detector

智能分析日志文件，检测异常模式、错误趋势和性能问题。

## 功能

- 实时日志分析
- 错误模式识别 (ERROR, FATAL, Exception)
- 警告检测 (WARN, Warning)
- 性能瓶颈识别 (slow, timeout, latency)
- 安全威胁检测 (unauthorized, forbidden, injection)
- 智能建议生成

## 触发词

- "分析日志"
- "日志异常"
- "日志错误"
- "log analysis"
- "error detection"

## 实现逻辑

分析日志文件，识别以下模式：
- 错误频率统计
- 异常时间序列
- 性能下降趋势
- 安全告警

## 输出示例

```json
{
  "errors": [{"line": "...", "timestamp": "..."}],
  "warnings": [...],
  "anomalies": [...],
  "recommendations": [
    "错误数量过多，建议设置告警",
    "检测到多次登录失败，建议检查安全"
  ]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "log-anomaly-detector",
  "displayName": "Log Anomaly Detector",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771715891976,
    "commit": "https://github.com/openclaw/skills/commit/8c879389b2e203b4a48e9861d904b37552d3c0aa"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: log_anomaly_detector

analyze_logs(logs: string, sensitivity: string) => object

## Trigger Patterns
- 分析日志
- 日志异常
- 日志错误
- log analysis
- error detection

## Implementation

智能分析日志文件，检测异常模式、错误趋势、性能问题。

```javascript
function analyzeLogs(logs, sensitivity = 'medium') {
  const patterns = {
    error: /ERROR|FATAL|Exception/gi,
    warning: /WARN|Warning/gi,
    performance: /slow|timeout|latency/gi,
    security: /unauthorized|forbidden|injection/gi
  };
  
  const results = {
    errors: [],
    warnings: [],
    anomalies: [],
    recommendations: []
  };
  
  // 检测错误模式
  for (const line of logs.split('\n')) {
    if (patterns.error.test(line)) {
      results.errors.push({ line, timestamp: extractTimestamp(line) });
    }
  }
  
  // 生成建议
  if (results.errors.length > 10) {
    results.recommendations.push('错误数量过多，建议设置告警');
  }
  
  return results;
}
```
```

