# Code Flow Visualizer

将代码转换为 Mermaid 流程图表示，便于理解代码逻辑流程。

## 功能

- 分析代码逻辑结构
- 生成 Mermaid 流程图
- 支持 Python、JavaScript、TypeScript

## 使用方式

当用户需要可视化代码流程时说"可视化代码"或"生成流程图"。

## 示例

```
用户: 帮我把这个Python函数生成流程图
助手: (使用 code_flow_visualizer skill)
```

## 工具

使用 Mermaid JS 或 PlantUML 生成图表。

## 限制

- 仅处理单一函数/方法
- 不支持 goto 语句
- 复杂循环可能简化显示

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "code-flow-visualizer",
  "displayName": "Code Flow Visualizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771715594531,
    "commit": "https://github.com/openclaw/skills/commit/f9a211fbccf602c5fe663e8cd6bef779db3a3334"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: code_flow_visualizer

transform_code_to_flowchart(code: string, language: string) => string

## Trigger Patterns
- 可视化代码
- 生成流程图
- 代码流程图
- flowchart
- 代码结构图

## Implementation

使用正则表达式和 AST 分析提取代码逻辑，生成 Mermaid 流程图代码。

```javascript
// 简化实现示例
function transformToFlowchart(code, language) {
  // 分析代码结构
  const lines = code.split('\n');
  let mermaid = 'flowchart TD\n';
  let id = 1;
  
  for (const line of lines) {
    if (line.includes('if')) {
      mermaid += `  A${id}[${line.trim()}] --> |condition| `;
      id++;
    } else if (line.includes('for') || line.includes('while')) {
      mermaid += `  A${id}[${line.trim()}] --> |loop| `;
      id++;
    } else {
      mermaid += `  A${id}[${line.trim()}] --> \n`;
      id++;
    }
  }
  
  return mermaid;
}
```

返回 Mermaid 格式的流程图代码，用户可以在支持 Mermaid 的编辑器中查看。
```

