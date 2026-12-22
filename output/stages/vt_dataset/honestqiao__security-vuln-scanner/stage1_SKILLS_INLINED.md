# Security Vulnerability Scanner

扫描代码中的安全漏洞，提供修复建议。

## 功能

- SQL 注入检测
- XSS 跨站脚本检测
- 硬编码密码/密钥检测
- 不安全随机数检测
- 命令注入检测
- 敏感信息泄露检测
- 安全评分

## 触发词

- "安全扫描"
- "漏洞检测"
- "security scan"
- "vulnerability"

## 检测模式

```javascript
const patterns = {
  sqlInjection: /query\s*\(\s*['"`].*\$\{/,
  xss: /innerHTML\s*=|document\.write/,
  hardcodedSecret: /password\s*=\s*['"][^'"]+['"]/,
  insecureRandom: /Math\.random\(\)/,
  commandInjection: /exec\s*\(\s*\$\{/
};
```

## 输出示例

```json
{
  "vulnerabilities": [
    {
      "type": "sql_injection",
      "line": 42,
      "severity": "high",
      "message": "检测到SQL注入风险"
    }
  ],
  "score": 65
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "security-vuln-scanner",
  "displayName": "Security Vulnerability Scanner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771715987380,
    "commit": "https://github.com/openclaw/skills/commit/fcbaaefa1bb9db05f59d5a6bb17ef164acbe1169"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: security_vulnerability_scanner

scan_vulnerabilities(code: string, language: string) => object

## Trigger Patterns
- 安全扫描
- 漏洞检测
- security scan
- vulnerability

## Implementation

扫描代码中的安全漏洞：SQL注入、XSS、硬编码密码、敏感信息泄露等。

```javascript
function scanVulnerabilities(code, language) {
  const patterns = {
    sqlInjection: /query\s*\(\s*['"`].*\$\{|execute.*\$\{/gi,
    xss: /innerHTML\s*=|document\.write/gi,
    hardcodedSecret: /password\s*=\s*['"][^'"]+['"]/gi,
    insecureRandom: /Math\.random\(\)/gi,
    commandInjection: /exec\s*\(\s*\$\{|system\s*\(\s*\$\{/gi
  };
  
  const vulnerabilities = [];
  
  for (const [type, pattern] of Object.entries(patterns)) {
    let match;
    while ((match = pattern.exec(code)) !== null) {
      vulnerabilities.push({
        type,
        line: code.substring(0, match.index).split('\n').length,
        severity: getSeverity(type),
        message: getMessage(type)
      });
    }
  }
  
  return { vulnerabilities, score: calculateScore(vulnerabilities) };
}
```
```

