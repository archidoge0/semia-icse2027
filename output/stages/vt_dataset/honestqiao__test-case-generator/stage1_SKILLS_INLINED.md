# Test Case Generator

根据代码自动生成单元测试用例。

## 功能

- 从代码提取函数签名
- 自动生成测试框架代码
- 支持 Jest、Mocha、Pytest
- 智能生成测试参数

## 触发词

- "生成测试"
- "测试用例"
- "unit test"
- "generate test"

## 支持框架

```javascript
// Jest
test('functionName should work', () => {
  expect(result).toBe(expected);
});

// Mocha
it('functionName', () => {
  assert(result === expected);
});

// Python Pytest
def test_function_name():
    assert result is not None
```

## 输出

返回完整的测试文件代码，包含：
- 导入语句
- 测试用例
- Mock 数据
- 断言

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "test-case-generator",
  "displayName": "Test Case Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771719262453,
    "commit": "https://github.com/openclaw/skills/commit/f6046741223ad07cb8183c2119612bccb69c2025"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: test_case_generator

generate_tests(code: string, framework: string) => string

## Trigger Patterns
- 生成测试
- 测试用例
- unit test
- generate test

## Implementation

根据代码自动生成单元测试用例。

```javascript
function generateTests(code, framework = 'jest') {
  const functions = extractFunctions(code);
  const tests = [];
  
  for (const fn of functions) {
    const testTemplate = {
      jest: `test('${fn.name} should work', () => {
  const result = ${fn.name}(${fn.params.map(p => 'mock' + p).join(', ')});
  expect(result).toBe();
});`,
      pytest: `def test_${fn.name}():
    result = ${fn.name}(${fn.params.join(', ')})
    assert result is not None`,
      mocha: `it('${fn.name}', () => {
  const result = ${fn.name}(${fn.params.join(', ')});
  assert(result);
});`
    };
    
    tests.push(testTemplate[framework] || testTemplate.jest);
  }
  
  return tests.join('\n\n');
}
```
```

