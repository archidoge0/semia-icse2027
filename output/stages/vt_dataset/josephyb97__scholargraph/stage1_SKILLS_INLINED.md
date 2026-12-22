{
  "name": "ScholarGraph",
  "description": "An AI-powered toolkit that transforms academic literature into interactive knowledge graphs, enabling researchers to discover connections, track scholarly progress, and visualize research landscapes.",
  "version": "1.0.0"
}

# ScholarGraph

ScholarGraph is an intelligent academic research assistant that helps you:

- **Discover relevant papers** through semantic literature search
- **Extract key insights** from full-text PDFs and abstracts
- **Map knowledge relationships** via dynamic knowledge graphs
- **Track research trends** with automated progress monitoring
- **Identify gaps** in existing literature using concept analysis

## Components

- `literature-search`: Finds papers across arXiv, PubMed, and Semantic Scholar
- `paper-analyzer`: Extracts claims, methods, and citations from PDFs
- `knowledge-graph`: Builds interactive networks of concepts and papers
- `progress-tracker`: Monitors new publications in your field
- `concept-learner`: Identifies emerging topics and research gaps

## Requirements

- Python 3.9+
- Node.js 18+
- API keys for Semantic Scholar/arXiv (optional but recommended)



## [Additional Markdown]

### README.md

# 📚 ScholarGraph - Academic Literature Intelligence Toolkit

<div align="center">

**Efficient, systematic tools for academic literature analysis and knowledge management**

[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-blue.svg)](https://www.typescriptlang.org/)
[![Bun](https://img.shields.io/badge/Bun-1.0+-orange.svg)](https://bun.sh/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## 🎯 Project Goals

This toolkit addresses core challenges in academic research and knowledge acquisition:

| Problem | Solution |
|------|----------|
| 📚 Information overload | AI-powered multi-source filtering |
| 🧩 Fragmented knowledge | Automated knowledge graph construction |
| 🔄 Hard-to-track progress | Real-time monitoring with reports |
| 🙈 Invisible knowledge gaps | Proactive gap detection |
| 🆕 Complex concept learning | One-click concept cards |

---

## ✨ Core Features

### 1. 🔍 Literature Search Engine

Multi-source academic paper discovery across arXiv, Semantic Scholar, and web sources.

```bash
# CLI Usage
lit search "transformer attention" --limit 20 --source arxiv

# Programmatic API
import LiteratureSearch from './skills/literature-search/scripts/search';

const searcher = new LiteratureSearch();
const results = await searcher.search("large language models", {
  sources: ['arxiv', 'semantic_scholar'],
  limit: 10,
  sortBy: 'citations'
});
```

### 2. 📖 Concept Learner

Rapid knowledge framework construction with structured learning cards.

```bash
# CLI Usage
lit learn "BERT" --depth advanced --papers --output bert-card.md

# Programmatic API
import ConceptLearner from './skills/concept-learner/scripts/learn';

const learner = new ConceptLearner();
const card = await learner.learn("Transformer", {
  depth: 'advanced',
  includePapers: true,
  includeCode: true
});
```

### 3. 🔎 Knowledge Gap Detector

Proactively identifies blind spots in your understanding.

```bash
# CLI Usage
lit detect --domain "Natural Language Processing" --known "transformer,attention,BERT"

# Programmatic API
import KnowledgeGapDetector from './skills/knowledge-gap-detector/scripts/detect';

const detector = new KnowledgeGapDetector();
const report = await detector.detect({
  domain: 'Machine Learning',
  knownConcepts: ['Python', 'NumPy', 'Pandas'],
  targetLevel: 'advanced'
});
```

### 4. 📊 Progress Tracker

Real-time field monitoring with automated reporting.

```bash
# CLI Usage
lit track report --type weekly --output weekly-report.md

# Programmatic API
import ProgressTracker from './skills/progress-tracker/scripts/track';

const tracker = new ProgressTracker();
await tracker.addWatch({
  type: 'keyword',
  value: 'large language model',
  frequency: 'daily'
});
const updates = await tracker.getUpdates();
```

### 5. 📄 Paper Analyzer

Deep paper analysis extracting key contributions and insights.

```bash
# CLI Usage
lit analyze "https://arxiv.org/abs/2301.07001" --mode deep --output analysis.md

# Programmatic API
import PaperAnalyzer from './skills/paper-analyzer/scripts/analyze';

const analyzer = new PaperAnalyzer();
const analysis = await analyzer.analyze({
  url: 'https://arxiv.org/abs/2301.07001',
  mode: 'deep'
});
```

### 6. 🔗 Knowledge Graph Builder

Visualizes concept relationships through interactive graphs.

```bash
# CLI Usage
lit graph transformer attention BERT GPT --format mermaid --output graph.md

# Programmatic API
import KnowledgeGraphBuilder from './skills/knowledge-graph/scripts/graph';

const builder = new KnowledgeGraphBuilder();
const graph = await builder.build(['transformer', 'attention', 'BERT']);
console.log(builder.toMermaid(graph));
```

---

## 📦 Installation

```bash
# Clone repository
git clone https://github.com/your-username/scholargraph.git
cd scholargraph

# Install dependencies
bun install

# Initialize configuration
bun run skills/cli.ts config init
```

---

## 🚀 Quick Start

### 1. Literature Search

```bash
bun run skills/cli.ts search "attention mechanism"
```

### 2. Concept Learning

```bash
bun run skills/cli.ts learn "Transformer" --depth advanced --output transformer.md
```

### 3. Gap Detection

```bash
bun run skills/cli.ts detect --domain "Deep Learning" --known "neural network,backpropagation"
```

### 4. Paper Analysis

```bash
bun run skills/cli.ts analyze "https://arxiv.org/abs/1706.03762" --output paper-analysis.md
```

---

## 📁 Project Structure

```
skills/
├── cli.ts                      # Unified CLI entrypoint
├── config.ts                   # Configuration management
│
├── literature-search/          # Literature search
│   ├── skill.md
│   └── scripts/
│       ├── search.ts
│       └── types.ts
│
├── concept-learner/            # Concept learning
│   ├── skill.md
│   └── scripts/
│       ├── learn.ts
│       └── types.ts
│
├── knowledge-gap-detector/     # Gap detection
│   ├── skill.md
│   └── scripts/
│       ├── detect.ts
│       └── types.ts
│
├── progress-tracker/           # Progress tracking
│   ├── skill.md
│   └── scripts/
│       ├── track.ts
│       └── types.ts
│
├── paper-analyzer/             # Paper analysis
│   ├── skill.md
│   └── scripts/
│       ├── analyze.ts
│       └── types.ts
│
└── knowledge-graph/            # Knowledge graphs
    ├── skill.md
    └── scripts/
        └── graph.ts
```

---

## 🔧 Configuration

Configuration file `scholargraph-config.json`:

```json
{
  "user": {
    "interests": ["Machine Learning", "NLP"],
    "level": "intermediate",
    "primaryLanguage": "en-US"
  },
  "search": {
    "defaultSources": ["arxiv", "semantic_scholar"],
    "maxResults": 20,
    "sortBy": "relevance"
  },
  "learning": {
    "depth": "standard",
    "includePapers": true,
    "includeCode": false
  },
  "tracking": {
    "enabled": true,
    "frequency": "weekly",
    "keywords": ["transformer", "large language model"]
  }
}
```

---

## 💡 Usage Scenarios

### Scenario 1: Rapid Field Onboarding

```bash
# 1. Learn core concepts
lit learn "Large Language Model" --depth beginner

# 2. Detect prerequisite gaps
lit detect --domain "LLM" --known "transformer,attention"

# 3. Build knowledge graph
lit graph LLM transformer attention GPT BERT --format mermaid
```

### Scenario 2: Research Progress Tracking

```bash
# 1. Add monitoring keywords
lit track add keyword "prompt engineering" --frequency weekly

# 2. Generate weekly report
lit track report --type weekly --output weekly-llm-report.md
```

### Scenario 3: Deep Paper Understanding

```bash
# 1. Analyze paper
lit analyze "https://arxiv.org/abs/2301.07001" --mode deep --output paper.md

# 2. Learn new concepts from paper
lit learn "Chain of Thought" --depth advanced --papers

# 3. Build related concept graph
lit graph "Chain of Thought" "Prompt Engineering" "Few-shot Learning"
```

---

## 🛠️ Development Guide

### Adding New Skills

1. Create directory structure:
```bash
mkdir -p skills/my-skill/scripts
```

2. Write Skill description (`skill.md`)

3. Implement core script (`scripts/main.ts`)

4. Define types (`scripts/types.ts`)

5. Register command in `cli.ts`

### Running Tests

```bash
bun test
```

---

## 📝 Output Formats

### Markdown Reports

All tools support Markdown output for easy reading/sharing:

- **Concept Cards**: Definitions, components, history, applications, learning paths
- **Gap Reports**: Gap analysis, learning recommendations, effort estimates
- **Progress Reports**: New papers, trending topics, recommended reads
- **Paper Analyses**: Methods, experiments, contributions, limitations

### JSON Data

Structured JSON output for programmatic processing:

```typescript
interface SearchResult {
  id: string;
  title: string;
  authors: string[];
  abstract: string;
  // ...
}
```

---

## 🤝 Contribution Guidelines

Contributions are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [arXiv](https://arxiv.org/) - Open-access paper repository
- [Semantic Scholar](https://www.semanticscholar.org/) - Academic search engine
- [z-ai-web-dev-sdk](https://npmjs.com/package/z-ai-web-dev-sdk) - AI capabilities support

---

<div align="center">

**⭐ If you find this project helpful, please give it a Star! ⭐**

</div>

### concept-learner/skill.md

# Concept Learner Skill

## Overview

概念快速学习器，帮助用户在遇到陌生知识概念时，快速构建完整的知识框架。自动整合定义、历史、核心原理、应用场景、相关概念等信息，生成结构化的学习卡片。

## Core Capabilities

### 1. 概念框架构建
- 自动提取概念定义与解释
- 识别核心组成要素
- 梳理发展历史与演进
- 发现实际应用场景

### 2. 知识关联
- 自动识别相关概念
- 区分前置知识与后续知识
- 构建概念关系网络

### 3. 学习路径生成
- 从入门到精通的学习建议
- 推荐学习资源（论文、教程、课程）
- 估计学习时间与难度

## CLI Usage

### 快速学习
```bash
# 使用CLI快速学习概念
bun run skills/concept-learner/scripts/learn.ts "Transformer"

# 指定学习深度
bun run skills/concept-learner/scripts/learn.ts "Attention Mechanism" --depth advanced

# 输出到文件
bun run skills/concept-learner/scripts/learn.ts "BERT" --output concept-card.md
```

## API Usage

### 基础用法
```typescript
import ConceptLearner from './scripts/learn';

const learner = new ConceptLearner();
await learner.initialize();

// 学习一个概念
const conceptCard = await learner.learn('Transformer');

console.log(conceptCard);
// {
//   concept: 'Transformer',
//   definition: '...',
//   coreComponents: [...],
//   history: {...},
//   applications: [...],
//   relatedConcepts: [...],
//   learningPath: [...],
//   resources: [...]
// }
```

### 高级用法
```typescript
// 深度学习模式
const deepDive = await learner.learn('Large Language Model', {
  depth: 'advanced',
  includePapers: true,
  includeCode: true,
  language: 'zh-CN'
});

// 对比学习两个概念
const comparison = await learner.compare('RNN', 'Transformer');

// 学习路径规划
const path = await learner.planLearningPath('Natural Language Processing', {
  currentLevel: 'beginner',
  targetLevel: 'advanced',
  timeCommitment: '10 hours/week'
});
```

## Output Format

### ConceptCard 类型
```typescript
interface ConceptCard {
  concept: string;
  definition: string;
  shortExplanation: string;    // 一句话解释
  coreComponents: {
    name: string;
    description: string;
    importance: 'high' | 'medium' | 'low';
  }[];
  history: {
    origin: string;            // 起源时间与背景
    keyDevelopments: {
      year: string;
      event: string;
      significance: string;
    }[];
    currentStatus: string;     // 当前状态
  };
  applications: {
    domain: string;
    examples: string[];
    impact: string;
  }[];
  relatedConcepts: {
    concept: string;
    relationship: 'prerequisite' | 'related' | 'derived' | 'alternative';
    briefExplanation: string;
  }[];
  learningPath: {
    stage: string;
    concepts: string[];
    estimatedTime: string;
    resources: string[];
  }[];
  resources: {
    type: 'paper' | 'tutorial' | 'course' | 'book' | 'code';
    title: string;
    url?: string;
    description: string;
    difficulty: 'beginner' | 'intermediate' | 'advanced';
  }[];
  keyPapers?: Paper[];
  codeExamples?: CodeExample[];
}
```

## Integration Examples

### 与文献检索结合
```typescript
import ConceptLearner from './scripts/learn';
import LiteratureSearch from '../literature-search/scripts/search';

async function deepLearnConcept(concept: string) {
  const learner = new ConceptLearner();
  const searcher = new LiteratureSearch();
  
  await Promise.all([learner.initialize(), searcher.initialize()]);
  
  // 获取概念卡片
  const card = await learner.learn(concept, { includePapers: true });
  
  // 补充最新论文
  const papers = await searcher.search(concept, {
    limit: 5,
    sortBy: 'date'
  });
  
  return {
    ...card,
    recentPapers: papers.results
  };
}
```

## Best Practices

1. **明确学习目标**: 指定depth参数控制详细程度
2. **结合实践**: 设置includeCode获取代码示例
3. **循序渐进**: 先学前置概念再学目标概念
4. **多维度学习**: 结合论文、教程、代码多种资源
5. **定期复习**: 保存概念卡片，定期回顾

## Troubleshooting

### 问题：概念解释不够详细
- 使用depth: 'advanced'
- 设置includePapers: true

### 问题：相关概念太多
- 使用importance过滤
- 专注于prerequisite关系

### 问题：学习路径不适合
- 指定currentLevel和targetLevel
- 调整timeCommitment

## File Structure

```
skills/concept-learner/
├── skill.md           # 本说明文档
├── scripts/
│   ├── learn.ts       # 核心学习脚本
│   └── types.ts       # 类型定义
└── examples/
    ├── basic.ts       # 基础用法示例
    └── advanced.ts    # 高级用法示例
```

### knowledge-gap-detector/skill.md

# Knowledge Gap Detector Skill

## Overview

知识盲区发现器，主动识别用户的知识缺口，帮助发现"你不知道你不知道"的内容。通过分析已有知识、领域图谱、论文引用网络等方式，推断用户可能忽略的重要概念和技术方向。

## Core Capabilities

### 1. 知识盲区识别
- 基于领域知识图谱分析缺口
- 识别相关但未探索的方向
- 发现跨学科交叉点

### 2. 学习优先级排序
- 评估盲区的重要性和紧迫性
- 推荐学习顺序
- 估计补齐所需时间

### 3. 个性化推荐
- 基于用户已有知识背景
- 考虑学习目标和工作需求
- 生成定制化学习建议

## CLI Usage

### 分析知识盲区
```bash
# 分析某领域的知识盲区
bun run skills/knowledge-gap-detector/scripts/detect.ts --domain "Natural Language Processing" --known "transformer,attention,BERT"

# 从用户知识档案分析
bun run skills/knowledge-gap-detector/scripts/detect.ts --profile ./my-knowledge.json

# 输出盲区报告
bun run skills/knowledge-gap-detector/scripts/detect.ts --domain "Machine Learning" --output gap-report.md
```

## API Usage

### 基础用法
```typescript
import KnowledgeGapDetector from './scripts/detect';

const detector = new KnowledgeGapDetector();
await detector.initialize();

// 检测知识盲区
const gaps = await detector.detect({
  domain: 'Natural Language Processing',
  knownConcepts: ['transformer', 'attention', 'BERT', 'GPT'],
  targetLevel: 'advanced'
});

console.log(gaps);
// {
//   criticalGaps: [...],
//   recommendedGaps: [...],
//   optionalGaps: [...],
//   crossDisciplinary: [...],
//   emergingTopics: [...]
// }
```

### 高级用法
```typescript
// 从知识档案分析
const gaps = await detector.detectFromProfile({
  profilePath: './knowledge-profile.json',
  domain: 'Machine Learning'
});

// 分析学习路径缺口
const pathGaps = await detector.analyzeLearningPath({
  currentPath: ['Python', 'NumPy', 'Pandas'],
  targetRole: 'Machine Learning Engineer'
});

// 发现跨学科机会
const crossGaps = await detector.discoverCrossDisciplinary({
  primaryDomain: 'NLP',
  relatedDomains: ['Computer Vision', 'Speech Recognition']
});
```

## Output Format

### GapReport 类型
```typescript
interface GapReport {
  domain: string;
  analysisDate: string;
  summary: {
    totalGaps: number;
    criticalCount: number;
    recommendedCount: number;
    optionalCount: number;
  };
  criticalGaps: KnowledgeGap[];      // 必须补齐的关键缺口
  recommendedGaps: KnowledgeGap[];   // 建议学习的内容
  optionalGaps: KnowledgeGap[];      // 可选的扩展内容
  crossDisciplinary: KnowledgeGap[]; // 跨学科交叉点
  emergingTopics: KnowledgeGap[];    // 新兴主题
  suggestedOrder: string[];          // 建议学习顺序
  estimatedEffort: {
    critical: string;                // 补齐关键缺口所需时间
    recommended: string;             // 建议学习所需时间
  };
}

interface KnowledgeGap {
  concept: string;
  category: 'critical' | 'recommended' | 'optional' | 'cross-disciplinary' | 'emerging';
  reason: string;                    // 为什么这是盲区
  importance: 1 | 2 | 3 | 4 | 5;     // 重要性等级
  prerequisites: string[];           // 前置知识
  relatedKnown: string[];            // 相关已知知识
  resources: LearningResource[];
  estimatedTime: string;
  impactIfLearned: string;           // 学会后的影响
}
```

## Detection Methods

### 方法一：领域图谱分析
```typescript
// 基于领域标准知识图谱检测缺口
const gaps = await detector.detectByGraph({
  domain: 'Deep Learning',
  knownConcepts: ['neural network', 'backpropagation'],
  graphSource: 'standard' // 使用标准知识图谱
});
```

### 方法二：引用网络分析
```typescript
// 基于论文引用网络发现盲区
const gaps = await detector.detectByCitations({
  knownPapers: ['Attention Is All You Need', 'BERT'],
  domain: 'NLP'
});
```

### 方法三：从业者技能对比
```typescript
// 对比行业从业者常见技能
const gaps = await detector.detectByRole({
  currentSkills: ['Python', 'TensorFlow'],
  targetRole: 'ML Engineer',
  level: 'senior'
});
```

## Integration Examples

### 与概念学习器结合
```typescript
import KnowledgeGapDetector from '../knowledge-gap-detector/scripts/detect';
import ConceptLearner from '../concept-learner/scripts/learn';

async function fillKnowledgeGaps(domain: string, known: string[]) {
  const detector = new KnowledgeGapDetector();
  const learner = new ConceptLearner();

  await Promise.all([detector.initialize(), learner.initialize()]);

  // 检测盲区
  const gaps = await detector.detect({ domain, knownConcepts: known });

  // 生成盲区学习卡片
  const cards = await Promise.all(
    gaps.criticalGaps.slice(0, 3).map(gap => 
      learner.learn(gap.concept)
    )
  );

  return { gaps, cards };
}
```

## Best Practices

1. **定期检测**: 每月或每季度进行一次盲区检测
2. **聚焦关键缺口**: 优先补齐critical类型的盲区
3. **结合实践**: 学完概念后尝试项目应用
4. **记录成长**: 保存检测报告，追踪知识增长
5. **保持开放**: 接受可能出乎意料的盲区建议

## Troubleshooting

### 问题：检测结果太多
- 缩小领域范围
- 提高targetLevel精度
- 添加更多已知概念

### 问题：建议不够相关
- 提供更详细的已知知识列表
- 指定具体的工作/学习目标
- 更新领域选择

### 问题：优先级不合理
- 手动调整category
- 结合个人目标重新评估
- 参考同行经验

## File Structure

```
skills/knowledge-gap-detector/
├── skill.md           # 本说明文档
├── scripts/
│   ├── detect.ts      # 核心检测脚本
│   ├── types.ts       # 类型定义
│   └── domain-graphs/ # 领域知识图谱
└── examples/
    ├── basic.ts       # 基础用法示例
    └── advanced.ts    # 高级用法示例
```

### knowledge-graph/skill.md

# Knowledge Graph Builder

## Overview

知识图谱构建模块，将学习内容可视化为知识网络。自动识别概念之间的关系，生成结构化的知识图谱，帮助用户建立系统性的知识体系。

## Core Capabilities

### 1. 概念关系识别
- 自动识别概念间关系类型
- 构建层级结构
- 发现跨领域连接

### 2. 图谱可视化
- 生成Mermaid图表
- 支持多种布局
- 交互式展示

### 3. 知识导航
- 路径发现
- 影响分析
- 学习路径推荐

## Usage

```typescript
import KnowledgeGraph from './scripts/graph';

const builder = new KnowledgeGraph();

// 从概念列表构建图谱
const graph = await builder.build(['transformer', 'attention', 'BERT', 'GPT']);

// 导出为Mermaid格式
const mermaidCode = builder.toMermaid(graph);

// 发现学习路径
const path = builder.findPath(graph, 'attention', 'GPT');
```

## Output Format

```mermaid
graph TD
    A[Attention Mechanism] --> B[Transformer]
    B --> C[BERT]
    B --> D[GPT]
    A --> E[Self-Attention]
    E --> B
```

### literature-search/skill.md

# Literature Search Skill

## Overview

文献检索引擎，提供多源学术文献搜索与聚合能力。支持arXiv、Semantic Scholar、以及通用网络搜索，帮助用户快速找到相关领域的高质量文献资源。

## Core Capabilities

### 1. 多源检索
- **arXiv**: 预印本论文检索，获取最新研究动态
- **Semantic Scholar**: 学术搜索，获取引用关系和论文质量指标
- **Web Search**: 扩展检索，覆盖更多资源

### 2. 智能排序
- 按引用数排序
- 按发布时间排序
- 按相关性排序

### 3. 信息提取
- 论文标题、作者、摘要
- 发布时间、期刊/会议
- 引用数、影响力指标

## CLI Usage

### 基础检索
```bash
# 使用CLI快速搜索
z-ai function -n web_search -a '{"query": "transformer attention mechanism site:arxiv.org", "num": 10}'

# 搜索最新进展
z-ai function -n web_search -a '{"query": "large language models recent advances", "num": 10, "recency_days": 30}'
```

### 使用脚本
```bash
# 运行文献检索脚本
bun run skills/literature-search/scripts/search.ts "attention mechanism"

# 指定数据源
bun run skills/literature-search/scripts/search.ts "transformer" --source arxiv

# 限制结果数量
bun run skills/literature-search/scripts/search.ts "GPT" --limit 20
```

## API Usage

### 简单搜索
```typescript
import LiteratureSearch from './scripts/search';

const searcher = new LiteratureSearch();
await searcher.initialize();

// 搜索文献
const results = await searcher.search("transformer attention", {
  sources: ['arxiv', 'semantic_scholar'],
  limit: 10,
  sortBy: 'relevance'
});

console.log(results);
```

### 高级搜索
```typescript
// 带过滤条件的搜索
const filtered = await searcher.search("machine learning", {
  sources: ['arxiv'],
  limit: 20,
  filters: {
    yearRange: [2022, 2024],
    categories: ['cs.LG', 'cs.AI'],
    minCitations: 10
  },
  sortBy: 'citations'
});

// 按作者搜索
const byAuthor = await searcher.searchByAuthor("Yann LeCun", {
  limit: 15,
  sortBy: 'date'
});
```

## Output Format

### SearchResult 类型
```typescript
interface SearchResult {
  id: string;              // 论文唯一标识
  title: string;           // 标题
  authors: string[];       // 作者列表
  abstract: string;        // 摘要
  publishDate: string;     // 发布日期
  source: string;          // 数据源
  url: string;             // 论文链接
  pdfUrl?: string;         // PDF链接
  citations?: number;      // 引用数
  venue?: string;          // 期刊/会议
  keywords?: string[];     // 关键词
  doi?: string;            // DOI
}
```

## Integration Examples

### 与AI分析结合
```typescript
import LiteratureSearch from './scripts/search';
import ZAI from 'z-ai-web-dev-sdk';

async function searchAndAnalyze(query: string) {
  const searcher = new LiteratureSearch();
  await searcher.initialize();
  
  // 搜索文献
  const results = await searcher.search(query, { limit: 5 });
  
  // 使用AI分析结果
  const zai = await ZAI.create();
  const summary = await zai.chat.completions.create({
    messages: [{
      role: 'user',
      content: `分析以下文献搜索结果，总结研究趋势:\n${JSON.stringify(results, null, 2)}`
    }]
  });
  
  return { results, analysis: summary.choices[0].message.content };
}
```

## Best Practices

1. **明确检索词**: 使用具体的技术术语而非模糊概念
2. **组合数据源**: 不同数据源覆盖不同范围的文献
3. **合理排序**: 根据目的选择排序方式 (引用数/时间/相关性)
4. **缓存结果**: 避免重复检索相同内容
5. **定期更新**: 关注新发表论文，保持知识更新

## Troubleshooting

### 问题：检索结果太少
- 尝试扩大检索词范围
- 增加数据源数量
- 检查拼写是否正确

### 问题：结果质量不高
- 使用引用数排序
- 添加时间过滤
- 指定高质量期刊/会议

### 问题：API限制
- 实现请求缓存
- 使用合理的请求间隔
- 合并相似请求

## File Structure

```
skills/literature-search/
├── skill.md           # 本说明文档
├── scripts/
│   ├── search.ts      # 核心搜索脚本
│   └── types.ts       # 类型定义
└── examples/
    ├── basic.ts       # 基础用法示例
    └── advanced.ts    # 高级用法示例
```

### paper-analyzer/skill.md

# Paper Analyzer Skill

## Overview

论文深度分析器，提供论文的智能阅读、理解和总结能力。支持PDF解析、关键点提取、方法论分析、实验结果解读、引用关系梳理等功能，帮助用户快速掌握论文精髓。

## Core Capabilities

### 1. 智能阅读
- 自动提取论文结构
- 识别关键章节
- 生成章节摘要

### 2. 深度分析
- 方法学分析
- 实验设计评估
- 创新点识别
- 局限性分析

### 3. 知识关联
- 引用关系分析
- 相关工作梳理
- 概念关系映射

## CLI Usage

### 分析论文
```bash
# 从URL分析论文
bun run skills/paper-analyzer/scripts/analyze.ts --url "https://arxiv.org/abs/2301.07001"

# 从本地PDF分析
bun run skills/paper-analyzer/scripts/analyze.ts --file ./paper.pdf

# 生成分析报告
bun run skills/paper-analyzer/scripts/analyze.ts --url "https://arxiv.org/abs/2301.07001" --output analysis.md
```

### 批量分析
```bash
# 批量分析多篇论文
bun run skills/paper-analyzer/scripts/batch.ts --input papers.txt --output reports/
```

## API Usage

### 基础用法
```typescript
import PaperAnalyzer from './scripts/analyze';

const analyzer = new PaperAnalyzer();
await analyzer.initialize();

// 分析论文
const analysis = await analyzer.analyze({
  url: 'https://arxiv.org/abs/2301.07001'
});

console.log(analysis);
// {
//   title: '...',
//   authors: [...],
//   abstract: '...',
//   keyPoints: [...],
//   methodology: {...},
//   experiments: {...},
//   conclusions: [...],
//   citations: [...],
//   limitations: [...],
//   futureWork: [...]
// }
```

### 高级用法
```typescript
// 深度分析
const deepAnalysis = await analyzer.analyze({
  url: 'https://arxiv.org/abs/2301.07001',
  depth: 'deep',
  includeCitations: true,
  includeRelatedWork: true
});

// 比较分析
const comparison = await analyzer.compare([
  'https://arxiv.org/abs/2301.07001',
  'https://arxiv.org/abs/2301.07002'
]);

// 提取方法论
const methodology = await analyzer.extractMethodology({
  url: 'https://arxiv.org/abs/2301.07001'
});

// 生成批判性分析
const critique = await analyzer.critique({
  url: 'https://arxiv.org/abs/2301.07001',
  focusAreas: ['methodology', 'experiments', 'conclusions']
});
```

## Output Format

### PaperAnalysis 类型
```typescript
interface PaperAnalysis {
  metadata: PaperMetadata;
  abstract: string;
  summary: string;              // 整体摘要
  keyPoints: KeyPoint[];        // 关键要点
  methodology: MethodologyAnalysis;
  experiments: ExperimentAnalysis;
  contributions: Contribution[];
  limitations: Limitation[];
  futureWork: string[];
  citations: {
    key: string;                // 关键引用
    count: number;              // 引用数
    recent: string[];           // 近期引用
  };
  relatedWork: RelatedWork[];
  reproducibility: {
    score: number;              // 可复现性评分 0-100
    codeAvailable: boolean;
    datasetAvailable: boolean;
    detailsAvailable: boolean;
    notes: string;
  };
  recommendations: {
    forResearchers: string[];   // 对研究者的建议
    forPractitioners: string[]; // 对实践者的建议
  };
}

interface PaperMetadata {
  title: string;
  authors: string[];
  venue?: string;
  year: string;
  doi?: string;
  arxivId?: string;
  url: string;
  keywords: string[];
}

interface KeyPoint {
  point: string;
  importance: 'critical' | 'important' | 'supporting';
  location: string;             // 在论文中的位置
  explanation: string;
}

interface MethodologyAnalysis {
  overview: string;
  approach: string;
  novelty: string;
  assumptions: string[];
  strengths: string[];
  weaknesses: string[];
}

interface ExperimentAnalysis {
  datasets: string[];
  metrics: string[];
  baselines: string[];
  mainResults: string;
  ablations: string[];
  analysis: string;
}

interface Contribution {
  description: string;
  type: 'methodological' | 'empirical' | 'theoretical' | 'dataset' | 'tool';
  significance: 'major' | 'moderate' | 'minor';
}

interface Limitation {
  description: string;
  impact: 'high' | 'medium' | 'low';
  potentialSolution?: string;
}

interface RelatedWork {
  category: string;
  papers: string[];
  comparison: string;
}
```

## Analysis Modes

### 快速分析
```typescript
const quick = await analyzer.analyze({
  url: '...',
  mode: 'quick'
});
// 返回：标题、摘要、关键点、主要结论
```

### 标准分析
```typescript
const standard = await analyzer.analyze({
  url: '...',
  mode: 'standard'
});
// 返回：完整的结构化分析
```

### 深度分析
```typescript
const deep = await analyzer.analyze({
  url: '...',
  mode: 'deep',
  includeCitations: true,
  includeRelatedWork: true
});
// 返回：包括引用分析、相关工作、批判性分析
```

## Integration Examples

### 与文献检索结合
```typescript
import PaperAnalyzer from './scripts/analyze';
import LiteratureSearch from '../literature-search/scripts/search';

async function searchAndAnalyze(query: string) {
  const searcher = new LiteratureSearch();
  const analyzer = new PaperAnalyzer();

  await Promise.all([searcher.initialize(), analyzer.initialize()]);

  // 搜索论文
  const results = await searcher.search(query, { limit: 5 });

  // 分析每篇论文
  const analyses = await Promise.all(
    results.results.map(r => analyzer.analyze({ url: r.url }))
  );

  return { papers: results.results, analyses };
}
```

### 与概念学习器结合
```typescript
import PaperAnalyzer from './scripts/analyze';
import ConceptLearner from '../concept-learner/scripts/learn';

async function extractAndLearnConcepts(paperUrl: string) {
  const analyzer = new PaperAnalyzer();
  const learner = new ConceptLearner();

  await Promise.all([analyzer.initialize(), learner.initialize()]);

  // 分析论文
  const analysis = await analyzer.analyze({ url: paperUrl });

  // 提取关键概念
  const concepts = analysis.keyPoints
    .filter(k => k.importance === 'critical')
    .map(k => k.point);

  // 学习每个概念
  const cards = await Promise.all(
    concepts.slice(0, 3).map(c => learner.learn(c))
  );

  return { analysis, conceptCards: cards };
}
```

## Best Practices

1. **选择合适的分析模式**: 快速浏览用quick，深入学习用standard/deep
2. **关注关键贡献**: 优先理解论文的主要贡献点
3. **结合引用分析**: 了解论文的学术背景
4. **注意局限性**: 批判性思考论文的限制
5. **记录笔记**: 将分析结果保存为笔记

## Troubleshooting

### 问题：无法解析PDF
- 确认URL可访问
- 尝试使用其他来源链接
- 检查PDF格式是否标准

### 问题：分析结果不完整
- 使用深度分析模式
- 指定focusAreas参数
- 检查网络连接

### 问题：语言识别错误
- 手动指定论文语言
- 使用PDF文本提取后分析

## File Structure

```
skills/paper-analyzer/
├── skill.md           # 本说明文档
├── scripts/
│   ├── analyze.ts     # 核心分析脚本
│   ├── types.ts       # 类型定义
│   └── pdf-parser.ts  # PDF解析工具
└── examples/
    ├── basic.ts       # 基础用法示例
    └── advanced.ts    # 高级用法示例
```

### progress-tracker/skill.md

# Progress Tracker Skill

## Overview

进展追踪器，实时监控领域新动态，帮助用户持续跟进最新研究进展。支持关键词监控、学者追踪、会议论文追踪等多种监控模式，并生成定期摘要报告。

## Core Capabilities

### 1. 多维度监控
- 关键词监控：追踪特定研究主题
- 学者追踪：关注特定学者的最新工作
- 会议追踪：监控顶级会议论文
- 机构追踪：关注特定研究机构

### 2. 智能过滤
- 按重要性筛选
- 去重与聚合
- 相关性评分

### 3. 定期报告
- 日报/周报/月报
- 领域进展摘要
- 重点论文推荐

## CLI Usage

### 添加监控
```bash
# 添加关键词监控
bun run skills/progress-tracker/scripts/track.ts add keyword "large language model" --frequency daily

# 添加学者监控
bun run skills/progress-tracker/scripts/track.ts add author "Yann LeCun" --frequency weekly

# 添加会议监控
bun run skills/progress-tracker/scripts/track.ts add conference "NeurIPS" --year 2024
```

### 生成报告
```bash
# 生成日报
bun run skills/progress-tracker/scripts/track.ts report --type daily --output daily-report.md

# 生成周报
bun run skills/progress-tracker/scripts/track.ts report --type weekly --output weekly-report.md

# 特定领域报告
bun run skills/progress-tracker/scripts/track.ts report --topic "transformer"
```

## API Usage

### 基础用法
```typescript
import ProgressTracker from './scripts/track';

const tracker = new ProgressTracker();
await tracker.initialize();

// 添加监控项
await tracker.addWatch({
  type: 'keyword',
  value: 'large language model',
  frequency: 'daily'
});

// 获取最新进展
const updates = await tracker.getUpdates({
  since: '2024-01-01',
  limit: 20
});

console.log(updates);
```

### 高级用法
```typescript
// 批量添加监控
await tracker.addWatches([
  { type: 'keyword', value: 'attention mechanism', frequency: 'daily' },
  { type: 'keyword', value: 'transformer', frequency: 'daily' },
  { type: 'author', value: 'Geoffrey Hinton', frequency: 'weekly' }
]);

// 生成进度报告
const report = await tracker.generateReport({
  type: 'weekly',
  includeSummaries: true,
  highlightImportant: true
});

// 获取趋势分析
const trends = await tracker.analyzeTrends({
  topic: 'large language models',
  timeframe: 'month'
});
```

## Output Format

### ProgressReport 类型
```typescript
interface ProgressReport {
  reportType: 'daily' | 'weekly' | 'monthly';
  period: {
    start: string;
    end: string;
  };
  summary: {
    totalPapers: number;
    highlightedPapers: number;
    newKeywords: string[];
    trendingTopics: string[];
  };
  papers: PaperUpdate[];
  trending: TrendingTopic[];
  recommendations: PaperRecommendation[];
}

interface PaperUpdate {
  title: string;
  authors: string[];
  publishDate: string;
  source: string;
  url: string;
  abstract?: string;
  keywords: string[];
  matchedWatches: string[];  // 匹配的监控项
  relevanceScore: number;    // 相关性评分 0-1
  importance: 'high' | 'medium' | 'low';
  summary?: string;          // AI生成的摘要
}

interface TrendingTopic {
  topic: string;
  paperCount: number;
  changePercent: number;     // 相比上期变化
  keyPapers: string[];
}

interface PaperRecommendation {
  paper: PaperUpdate;
  reason: string;            // 推荐理由
  priority: number;
}
```

## Watch Configuration

### 监控配置文件 (watch-config.json)
```json
{
  "watches": [
    {
      "id": "watch_001",
      "type": "keyword",
      "value": "large language model",
      "frequency": "daily",
      "filters": {
        "minCitations": 0,
        "sources": ["arxiv", "semantic_scholar"],
        "categories": ["cs.CL", "cs.AI"]
      },
      "active": true,
      "createdAt": "2024-01-01"
    },
    {
      "id": "watch_002",
      "type": "author",
      "value": "Yann LeCun",
      "frequency": "weekly",
      "active": true
    }
  ],
  "settings": {
    "maxResultsPerWatch": 20,
    "enableNotifications": false,
    "reportSchedule": {
      "daily": "09:00",
      "weekly": "Monday 09:00",
      "monthly": "1st 09:00"
    }
  }
}
```

## Integration Examples

### 与文献检索结合
```typescript
import ProgressTracker from './scripts/track';
import LiteratureSearch from '../literature-search/scripts/search';

async function getComprehensiveUpdates(topic: string) {
  const tracker = new ProgressTracker();
  const searcher = new LiteratureSearch();

  await Promise.all([tracker.initialize(), searcher.initialize()]);

  // 添加监控
  await tracker.addWatch({
    type: 'keyword',
    value: topic,
    frequency: 'daily'
  });

  // 获取更新
  const updates = await tracker.getUpdates({ limit: 10 });

  // 补充搜索
  const searchResults = await searcher.search(topic, { limit: 5, sortBy: 'date' });

  return {
    trackedUpdates: updates,
    additionalSearch: searchResults
  };
}
```

## Best Practices

1. **合理设置监控频率**: 避免过于频繁的监控
2. **精细化关键词**: 使用具体的技术术语
3. **定期清理监控**: 删除不再关注的监控项
4. **结合报告**: 定期查看生成的报告
5. **标记重要论文**: 对重要发现进行标记和笔记

## Troubleshooting

### 问题：结果太多
- 增加过滤条件
- 提高相关性阈值
- 减少监控关键词

### 问题：错过重要论文
- 扩大关键词范围
- 增加学者监控
- 检查过滤条件

### 问题：重复结果
- 启用去重功能
- 调整监控间隔

## File Structure

```
skills/progress-tracker/
├── skill.md           # 本说明文档
├── scripts/
│   ├── track.ts       # 核心追踪脚本
│   ├── types.ts       # 类型定义
│   └── config.ts      # 配置管理
└── examples/
    ├── basic.ts       # 基础用法示例
    └── advanced.ts    # 高级用法示例
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "josephyb97",
  "slug": "scholargraph",
  "displayName": "ScholarGraph",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771040285247,
    "commit": "https://github.com/openclaw/skills/commit/a12780702a8e2e418b1cd886133a65da68f0977b"
  },
  "history": []
}
```

### cli.ts

```typescript
#!/usr/bin/env bun
/**
 * Literature Skills - Unified CLI
 * 文献检索总结工具统一命令行入口
 * 
 * 用法:
 *   lit <command> [options]
 * 
 * 命令:
 *   search <query>          检索文献
 *   learn <concept>         学习概念
 *   detect <domain>         检测知识盲区
 *   track <action>          进展追踪
 *   analyze <url>           分析论文
 *   graph <concepts...>     构建知识图谱
 *   config <action>         配置管理
 */

import LiteratureSearch from './literature-search/scripts/search';
import ConceptLearner from './concept-learner/scripts/learn';
import KnowledgeGapDetector from './knowledge-gap-detector/scripts/detect';
import ProgressTracker from './progress-tracker/scripts/track';
import PaperAnalyzer from './paper-analyzer/scripts/analyze';
import KnowledgeGraphBuilder from './knowledge-graph/scripts/graph';
import { ConfigManager, defaultConfig } from './config';

const COMMANDS = {
  search: '检索文献',
  learn: '学习概念',
  detect: '检测知识盲区',
  track: '进展追踪',
  analyze: '分析论文',
  graph: '构建知识图谱',
  config: '配置管理'
};

function showHelp() {
  console.log(`
📚 Literature Skills - 文献检索总结工具
==========================================

用法:
  lit <command> [options]

命令:
  search <query>              检索相关文献
    --limit <n>               结果数量 (默认: 10)
    --source <s>              数据源 (arxiv|semantic_scholar|web)
    --sort <by>               排序方式 (relevance|date|citations)

  learn <concept>             学习概念并生成知识卡片
    --depth <d>               学习深度 (beginner|intermediate|advanced)
    --papers                  包含相关论文
    --code                    包含代码示例
    --output <file>           输出文件

  detect --domain <d>         检测知识盲区
    --known <list>            已知概念 (逗号分隔)
    --output <file>           输出报告文件

  track <action>              进展追踪
    add <type> <value>        添加监控项
    report                    生成报告
    --type <t>                报告类型 (daily|weekly|monthly)
    --output <file>           输出文件

  analyze <url>               分析论文
    --mode <m>                分析模式 (quick|standard|deep)
    --output <file>           输出文件

  graph <concepts...>         构建知识图谱
    --format <f>              输出格式 (mermaid|json)
    --output <file>           输出文件

  config <action>             配置管理
    init                      初始化配置文件
    show                      显示当前配置
    set <key> <value>         设置配置项
    reset                     重置为默认配置

示例:
  lit search "transformer attention" --limit 20
  lit learn "BERT" --depth advanced --output bert-card.md
  lit detect --domain "NLP" --known "transformer,attention"
  lit track report --type weekly --output weekly-report.md
  lit analyze "https://arxiv.org/abs/2301.07001" --output analysis.md
  lit graph transformer attention BERT GPT --format mermaid
`);
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    showHelp();
    process.exit(0);
  }

  const command = args[0];
  const cmdArgs = args.slice(1);

  try {
    switch (command) {
      case 'search':
        await handleSearch(cmdArgs);
        break;

      case 'learn':
        await handleLearn(cmdArgs);
        break;

      case 'detect':
        await handleDetect(cmdArgs);
        break;

      case 'track':
        await handleTrack(cmdArgs);
        break;

      case 'analyze':
        await handleAnalyze(cmdArgs);
        break;

      case 'graph':
        await handleGraph(cmdArgs);
        break;

      case 'config':
        handleConfig(cmdArgs);
        break;

      default:
        console.error(`Unknown command: ${command}`);
        console.log('Run "lit --help" for usage information.');
        process.exit(1);
    }
  } catch (error: any) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

async function handleSearch(args: string[]) {
  const query = args[0];
  if (!query) {
    console.error('Error: Please provide a search query');
    process.exit(1);
  }

  const limitIndex = args.indexOf('--limit');
  const limit = limitIndex > -1 ? parseInt(args[limitIndex + 1]) : 10;

  const sourceIndex = args.indexOf('--source');
  const source = sourceIndex > -1 ? args[sourceIndex + 1] as any : undefined;

  const sortIndex = args.indexOf('--sort');
  const sortBy = sortIndex > -1 ? args[sortIndex + 1] as any : 'relevance';

  const searcher = new LiteratureSearch();
  await searcher.initialize();

  console.log(`🔍 Searching for "${query}"...`);

  const results = await searcher.search(query, {
    limit,
    sources: source ? [source] : undefined,
    sortBy
  });

  console.log(`\n📚 Found ${results.totalResults} results:\n`);

  results.results.forEach((paper, i) => {
    console.log(`${i + 1}. ${paper.title}`);
    console.log(`   Authors: ${paper.authors.slice(0, 3).join(', ')}${paper.authors.length > 3 ? '...' : ''}`);
    console.log(`   Source: ${paper.source} | Date: ${paper.publishDate}`);
    console.log(`   URL: ${paper.url}`);
    console.log('');
  });
}

async function handleLearn(args: string[]) {
  const concept = args[0];
  if (!concept) {
    console.error('Error: Please provide a concept to learn');
    process.exit(1);
  }

  const depthIndex = args.indexOf('--depth');
  const depth = depthIndex > -1 ? args[depthIndex + 1] as any : 'intermediate';

  const includePapers = args.includes('--papers');
  const includeCode = args.includes('--code');

  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const learner = new ConceptLearner();
  await learner.initialize();

  console.log(`📖 Learning "${concept}"...`);

  const card = await learner.learn(concept, {
    depth,
    includePapers,
    includeCode
  });

  if (outputFile) {
    const fs = require('fs');
    fs.writeFileSync(outputFile, learner.toMarkdown(card));
    console.log(`\n✅ Concept card saved to ${outputFile}`);
  } else {
    console.log('\n📋 Concept Card:\n');
    console.log(`Title: ${card.concept}`);
    console.log(`Definition: ${card.definition}`);
    console.log(`\nCore Components: ${card.coreComponents.length}`);
    console.log(`Applications: ${card.applications.length}`);
    console.log(`Related Concepts: ${card.relatedConcepts.length}`);
  }
}

async function handleDetect(args: string[]) {
  const domainIndex = args.indexOf('--domain');
  const domain = domainIndex > -1 ? args[domainIndex + 1] : 'Machine Learning';

  const knownIndex = args.indexOf('--known');
  const known = knownIndex > -1 ? args[knownIndex + 1].split(',') : [];

  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const detector = new KnowledgeGapDetector();
  await detector.initialize();

  console.log(`🔍 Detecting knowledge gaps in "${domain}"...`);

  const report = await detector.detect({
    domain,
    knownConcepts: known
  });

  if (outputFile) {
    const fs = require('fs');
    fs.writeFileSync(outputFile, detector.toMarkdown(report));
    console.log(`\n✅ Gap report saved to ${outputFile}`);
  } else {
    console.log('\n📊 Gap Analysis Summary:\n');
    console.log(`Domain: ${report.domain}`);
    console.log(`Coverage: ${report.summary.coveragePercentage}%`);
    console.log(`Total Gaps: ${report.summary.totalGaps}`);
    console.log(`  - Critical: ${report.summary.criticalCount}`);
    console.log(`  - Recommended: ${report.summary.recommendedCount}`);
    console.log(`  - Optional: ${report.summary.optionalCount}`);

    if (report.criticalGaps.length > 0) {
      console.log('\n🚨 Critical Gaps:');
      report.criticalGaps.slice(0, 5).forEach(gap => {
        console.log(`  - ${gap.concept}: ${gap.reason}`);
      });
    }
  }
}

async function handleTrack(args: string[]) {
  const action = args[0];

  const tracker = new ProgressTracker();
  await tracker.initialize();

  if (action === 'report') {
    const typeIndex = args.indexOf('--type');
    const type = typeIndex > -1 ? args[typeIndex + 1] as any : 'daily';

    const outputIndex = args.indexOf('--output');
    const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

    console.log(`📊 Generating ${type} report...`);

    const report = await tracker.generateReport({ type });

    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, tracker.toMarkdown(report));
      console.log(`\n✅ Report saved to ${outputFile}`);
    } else {
      console.log('\n📈 Progress Report:\n');
      console.log(`Period: ${report.period.start} ~ ${report.period.end}`);
      console.log(`Total Papers: ${report.summary.totalPapers}`);
      console.log(`Highlighted: ${report.summary.highlightedPapers}`);
      console.log(`Trending: ${report.summary.trendingTopics.slice(0, 5).join(', ')}`);
    }
  } else {
    console.error('Error: Unknown track action. Use "report".');
    process.exit(1);
  }
}

async function handleAnalyze(args: string[]) {
  const url = args[0];
  if (!url) {
    console.error('Error: Please provide a paper URL');
    process.exit(1);
  }

  const modeIndex = args.indexOf('--mode');
  const mode = modeIndex > -1 ? args[modeIndex + 1] as any : 'standard';

  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const analyzer = new PaperAnalyzer();
  await analyzer.initialize();

  console.log(`📄 Analyzing paper...`);

  const analysis = await analyzer.analyze({ url, mode });

  if (outputFile) {
    const fs = require('fs');
    fs.writeFileSync(outputFile, analyzer.toMarkdown(analysis));
    console.log(`\n✅ Analysis saved to ${outputFile}`);
  } else {
    console.log('\n📑 Paper Analysis:\n');
    console.log(`Title: ${analysis.metadata.title}`);
    console.log(`Authors: ${analysis.metadata.authors.join(', ')}`);
    console.log(`Year: ${analysis.metadata.year}`);
    console.log(`\nSummary: ${analysis.summary}`);
    console.log(`\nKey Points: ${analysis.keyPoints.length}`);
    console.log(`Contributions: ${analysis.contributions.length}`);
    console.log(`Limitations: ${analysis.limitations.length}`);
  }
}

async function handleGraph(args: string[]) {
  const concepts = args.filter(a => !a.startsWith('--'));

  if (concepts.length < 2) {
    console.error('Error: Please provide at least 2 concepts');
    process.exit(1);
  }

  const formatIndex = args.indexOf('--format');
  const format = formatIndex > -1 ? args[formatIndex + 1] : 'mermaid';

  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const builder = new KnowledgeGraphBuilder();
  await builder.initialize();

  console.log(`🔗 Building knowledge graph...`);

  const graph = await builder.build(concepts);

  let output: string;
  if (format === 'json') {
    output = builder.toJSON(graph);
  } else {
    output = builder.toMermaid(graph);
  }

  if (outputFile) {
    const fs = require('fs');
    fs.writeFileSync(outputFile, output);
    console.log(`\n✅ Graph saved to ${outputFile}`);
  } else {
    console.log('\n📈 Knowledge Graph:\n');
    console.log(output);
  }
}

function handleConfig(args: string[]) {
  const action = args[0];
  const manager = new ConfigManager();

  switch (action) {
    case 'init':
      manager.save();
      console.log('✅ Configuration initialized at ./literature-config.json');
      break;

    case 'show':
      const config = manager.load();
      console.log(JSON.stringify(config, null, 2));
      break;

    case 'set':
      const key = args[1];
      const value = args[2];
      if (key && value) {
        try {
          const parsed = JSON.parse(value);
          manager.update({ [key]: parsed });
        } catch {
          (manager as any).config[key] = value;
          manager.save();
        }
        console.log(`✅ Set ${key}`);
      }
      break;

    case 'reset':
      manager.reset();
      console.log('✅ Configuration reset to defaults');
      break;

    default:
      console.error('Error: Unknown config action. Use init|show|set|reset.');
      process.exit(1);
  }
}

main().catch(console.error);
```

### concept-learner/scripts/learn.ts

```typescript
/**
 * Concept Learner - Core Module
 * 概念学习核心模块
 * 
 * 帮助用户快速构建知识框架：
 * - 概念定义与解释
 * - 核心组成要素
 * - 历史演进
 * - 应用场景
 * - 相关概念
 * - 学习路径
 */

import ZAI from 'z-ai-web-dev-sdk';
import type { LearnOptions, ConceptCard, ComparisonResult, LearningPathPlan, Paper, CodeExample } from './types';

export default class ConceptLearner {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;

  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 学习一个概念
   */
  async learn(concept: string, options: LearnOptions = {}): Promise<ConceptCard> {
    await this.initialize();

    const {
      depth = 'intermediate',
      includePapers = true,
      includeCode = false,
      language = 'zh-CN',
      focusAreas
    } = options;

    // 获取概念基础信息
    const basicInfo = await this.fetchConceptBasics(concept, language);

    // 获取相关论文
    let keyPapers: Paper[] = [];
    if (includePapers) {
      keyPapers = await this.fetchKeyPapers(concept);
    }

    // 获取代码示例
    let codeExamples: CodeExample[] = [];
    if (includeCode) {
      codeExamples = await this.fetchCodeExamples(concept);
    }

    // 生成学习路径
    const learningPath = await this.generateLearningPath(concept, depth, language);

    // 组装概念卡片
    const card: ConceptCard = {
      concept,
      ...basicInfo,
      learningPath,
      keyPapers,
      codeExamples,
      generatedAt: new Date().toISOString()
    };

    return card;
  }

  /**
   * 获取概念基础信息
   */
  private async fetchConceptBasics(concept: string, language: string): Promise<Partial<ConceptCard>> {
    const langPrompt = language === 'zh-CN' 
      ? '请用中文回答' 
      : 'Please answer in English';

    const prompt = `${langPrompt}

请为概念"${concept}"生成一份详细的知识卡片，包含以下内容：

1. **定义**: 给出清晰的定义，包括一句话简洁解释
2. **核心组成**: 列出3-5个核心组成部分，每个说明其作用和重要性
3. **历史演进**: 说明概念的起源、关键发展节点、当前状态
4. **应用场景**: 列出主要应用领域和具体案例
5. **相关概念**: 列出相关概念，区分前置知识、相关知识、衍生概念、替代方案

请以JSON格式返回，结构如下：
{
  "definition": "详细定义",
  "shortExplanation": "一句话解释",
  "coreComponents": [
    {"name": "组成名称", "description": "描述", "importance": "high|medium|low"}
  ],
  "history": {
    "origin": "起源背景",
    "keyDevelopments": [
      {"year": "年份", "event": "事件", "significance": "意义"}
    ],
    "currentStatus": "当前状态"
  },
  "applications": [
    {"domain": "领域", "examples": ["案例1", "案例2"], "impact": "影响"}
  ],
  "relatedConcepts": [
    {"concept": "概念名", "relationship": "prerequisite|related|derived|alternative", "briefExplanation": "简要说明"}
  ],
  "resources": [
    {"type": "paper|tutorial|course|book|code", "title": "标题", "url": "链接", "description": "描述", "difficulty": "beginner|intermediate|advanced"}
  ]
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位知识结构化专家，擅长将复杂概念转化为清晰的学习框架。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.3
    });

    const responseText = completion.choices[0]?.message?.content || '{}';

    try {
      // 提取JSON部分
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);
      if (jsonMatch) {
        return JSON.parse(jsonMatch[0]);
      }
    } catch (e) {
      console.error('Failed to parse concept response:', e);
    }

    return {
      definition: responseText,
      shortExplanation: '',
      coreComponents: [],
      history: { origin: '', keyDevelopments: [], currentStatus: '' },
      applications: [],
      relatedConcepts: [],
      resources: []
    };
  }

  /**
   * 获取关键论文
   */
  private async fetchKeyPapers(concept: string): Promise<Paper[]> {
    try {
      const results = await this.zai!.functions.invoke('web_search', {
        query: `${concept} paper arxiv research`,
        num: 5
      });

      return results.slice(0, 5).map((item: any, index: number) => ({
        title: item.name,
        authors: [],
        year: item.date?.split('-')[0] || '',
        url: item.url,
        summary: item.snippet || ''
      }));
    } catch (error) {
      console.error('Failed to fetch papers:', error);
      return [];
    }
  }

  /**
   * 获取代码示例
   */
  private async fetchCodeExamples(concept: string): Promise<CodeExample[]> {
    const prompt = `为概念"${concept}"生成1-2个简洁的代码示例，帮助理解其实现原理。

返回JSON格式：
{
  "examples": [
    {
      "title": "示例标题",
      "description": "说明这个示例展示什么",
      "language": "python|javascript|etc",
      "code": "代码内容"
    }
  ]
}`;

    try {
      const completion = await this.zai!.chat.completions.create({
        messages: [
          { role: 'system', content: '你是一位代码教学专家，擅长用简洁的代码说明复杂概念。' },
          { role: 'user', content: prompt }
        ],
        temperature: 0.2
      });

      const responseText = completion.choices[0]?.message?.content || '{}';
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);

      if (jsonMatch) {
        const parsed = JSON.parse(jsonMatch[0]);
        return parsed.examples || [];
      }
    } catch (error) {
      console.error('Failed to generate code examples:', error);
    }

    return [];
  }

  /**
   * 生成学习路径
   */
  private async generateLearningPath(
    concept: string,
    depth: string,
    language: string
  ): Promise<ConceptCard['learningPath']> {
    const langPrompt = language === 'zh-CN' ? '请用中文回答' : 'Please answer in English';

    const prompt = `${langPrompt}

为学习"${concept}"设计一条从入门到${depth === 'advanced' ? '精通' : '进阶'}的学习路径。

返回JSON格式：
{
  "stages": [
    {
      "stage": "阶段名称（如：基础概念）",
      "concepts": ["需要学习的概念1", "概念2"],
      "estimatedTime": "预计时间",
      "resources": ["推荐资源1", "资源2"]
    }
  ]
}`;

    try {
      const completion = await this.zai!.chat.completions.create({
        messages: [
          { role: 'system', content: '你是一位学习路径规划专家。' },
          { role: 'user', content: prompt }
        ],
        temperature: 0.3
      });

      const responseText = completion.choices[0]?.message?.content || '{}';
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);

      if (jsonMatch) {
        const parsed = JSON.parse(jsonMatch[0]);
        return parsed.stages || [];
      }
    } catch (error) {
      console.error('Failed to generate learning path:', error);
    }

    return [];
  }

  /**
   * 对比两个概念
   */
  async compare(concept1: string, concept2: string, language: string = 'zh-CN'): Promise<ComparisonResult> {
    await this.initialize();

    const langPrompt = language === 'zh-CN' ? '请用中文回答' : 'Please answer in English';

    const prompt = `${langPrompt}

对比分析"${concept1}"和"${concept2}"两个概念：

返回JSON格式：
{
  "similarities": ["相似点1", "相似点2"],
  "differences": ["差异点1", "差异点2"],
  "useCases": {
    "preferConcept1": ["适合使用${concept1}的场景"],
    "preferConcept2": ["适合使用${concept2}的场景"]
  }
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位技术对比分析专家。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    if (jsonMatch) {
      return {
        concept1,
        concept2,
        ...JSON.parse(jsonMatch[0])
      };
    }

    return {
      concept1,
      concept2,
      similarities: [],
      differences: [],
      useCases: { preferConcept1: [], preferConcept2: [] }
    };
  }

  /**
   * 规划学习路径
   */
  async planLearningPath(
    topic: string,
    options: {
      currentLevel: string;
      targetLevel: string;
      timeCommitment: string;
    }
  ): Promise<LearningPathPlan> {
    await this.initialize();

    const { currentLevel, targetLevel, timeCommitment } = options;

    const prompt = `为学习主题"${topic}"规划学习路径：

当前水平：${currentLevel}
目标水平：${targetLevel}
可用时间：${timeCommitment}

返回JSON格式：
{
  "topic": "${topic}",
  "currentLevel": "${currentLevel}",
  "targetLevel": "${targetLevel}",
  "estimatedDuration": "总预计时长",
  "stages": [
    {
      "stage": "阶段名",
      "concepts": ["概念"],
      "estimatedTime": "时间",
      "resources": ["资源"]
    }
  ],
  "milestones": ["里程碑1", "里程碑2"],
  "recommendedOrder": ["建议学习顺序"]
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位学习路径规划专家。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.3
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    if (jsonMatch) {
      return JSON.parse(jsonMatch[0]);
    }

    return {
      topic,
      currentLevel,
      targetLevel,
      estimatedDuration: '',
      stages: [],
      milestones: [],
      recommendedOrder: []
    };
  }

  /**
   * 导出为Markdown
   */
  toMarkdown(card: ConceptCard): string {
    const md = `# ${card.concept} - 概念学习卡片

## 📖 定义

${card.definition}

**一句话解释**: ${card.shortExplanation}

## 🔧 核心组成

${card.coreComponents.map(c => `
### ${c.name}
${c.description}

*重要性*: ${c.importance}
`).join('\n')}

## 📜 历史演进

**起源**: ${card.history.origin}

${card.history.keyDevelopments.map(d => `
- **${d.year}**: ${d.event} - ${d.significance}
`).join('\n')}

**当前状态**: ${card.history.currentStatus}

## 🎯 应用场景

${card.applications.map(a => `
### ${a.domain}
- 案例: ${a.examples.join(', ')}
- 影响: ${a.impact}
`).join('\n')}

## 🔗 相关概念

| 概念 | 关系 | 说明 |
|------|------|------|
${card.relatedConcepts.map(c => `| ${c.concept} | ${c.relationship} | ${c.briefExplanation} |`).join('\n')}

## 📚 学习路径

${card.learningPath.map((stage, i) => `
### 阶段${i + 1}: ${stage.stage}
- 学习内容: ${stage.concepts.join(', ')}
- 预计时间: ${stage.estimatedTime}
- 推荐资源: ${stage.resources.join(', ')}
`).join('\n')}

## 📄 关键论文

${card.keyPapers?.map(p => `
- [${p.title}](${p.url || '#'}) (${p.year}) - ${p.summary}
`).join('\n') || '暂无'}

---
*生成时间: ${card.generatedAt}*
`;

    return md;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);
  const concept = args[0];

  if (!concept) {
    console.error('Usage: bun run learn.ts <concept> [--depth beginner|intermediate|advanced] [--output <file>]');
    process.exit(1);
  }

  const depthIndex = args.indexOf('--depth');
  const depth = depthIndex > -1 ? args[depthIndex + 1] as any : 'intermediate';

  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const learner = new ConceptLearner();

  learner.learn(concept, { depth }).then(card => {
    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, learner.toMarkdown(card));
      console.log(`Concept card saved to ${outputFile}`);
    } else {
      console.log(JSON.stringify(card, null, 2));
    }
  }).catch(console.error);
}
```

### concept-learner/scripts/types.ts

```typescript
/**
 * Concept Learner - Type Definitions
 * 概念学习器类型定义
 */

export interface LearnOptions {
  depth?: 'beginner' | 'intermediate' | 'advanced';
  includePapers?: boolean;
  includeCode?: boolean;
  language?: 'zh-CN' | 'en-US';
  focusAreas?: string[];
}

export interface ConceptCard {
  concept: string;
  definition: string;
  shortExplanation: string;
  coreComponents: CoreComponent[];
  history: ConceptHistory;
  applications: Application[];
  relatedConcepts: RelatedConcept[];
  learningPath: LearningStage[];
  resources: LearningResource[];
  keyPapers?: Paper[];
  codeExamples?: CodeExample[];
  generatedAt: string;
}

export interface CoreComponent {
  name: string;
  description: string;
  importance: 'high' | 'medium' | 'low';
}

export interface ConceptHistory {
  origin: string;
  keyDevelopments: KeyDevelopment[];
  currentStatus: string;
}

export interface KeyDevelopment {
  year: string;
  event: string;
  significance: string;
}

export interface Application {
  domain: string;
  examples: string[];
  impact: string;
}

export interface RelatedConcept {
  concept: string;
  relationship: 'prerequisite' | 'related' | 'derived' | 'alternative';
  briefExplanation: string;
}

export interface LearningStage {
  stage: string;
  concepts: string[];
  estimatedTime: string;
  resources: string[];
}

export interface LearningResource {
  type: 'paper' | 'tutorial' | 'course' | 'book' | 'code';
  title: string;
  url?: string;
  description: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
}

export interface Paper {
  title: string;
  authors: string[];
  year: string;
  venue?: string;
  url?: string;
  summary: string;
}

export interface CodeExample {
  title: string;
  description: string;
  language: string;
  code: string;
  source?: string;
}

export interface ComparisonResult {
  concept1: string;
  concept2: string;
  similarities: string[];
  differences: string[];
  useCases: {
    preferConcept1: string[];
    preferConcept2: string[];
  };
  relationshipDiagram?: string;
}

export interface LearningPathPlan {
  topic: string;
  currentLevel: string;
  targetLevel: string;
  estimatedDuration: string;
  stages: LearningStage[];
  milestones: string[];
  recommendedOrder: string[];
}
```

### config.ts

```typescript
/**
 * Literature Skills - Configuration
 * 文献检索总结工具配置系统
 */

export interface LiteratureSkillConfig {
  // 用户配置
  user: {
    name?: string;
    interests: string[];
    level: 'beginner' | 'intermediate' | 'advanced' | 'expert';
    primaryLanguage: 'zh-CN' | 'en-US';
  };

  // 检索配置
  search: {
    defaultSources: ('arxiv' | 'semantic_scholar' | 'web')[];
    maxResults: number;
    sortBy: 'relevance' | 'date' | 'citations';
    cacheResults: boolean;
    cacheDuration: number; // 毫秒
  };

  // 学习配置
  learning: {
    depth: 'quick' | 'standard' | 'deep';
    includePapers: boolean;
    includeCode: boolean;
    focusAreas: string[];
  };

  // 追踪配置
  tracking: {
    enabled: boolean;
    frequency: 'daily' | 'weekly' | 'monthly';
    keywords: string[];
    authors: string[];
    conferences: string[];
  };

  // 输出配置
  output: {
    format: 'json' | 'markdown' | 'html';
    savePath: string;
    generateReports: boolean;
    reportFrequency: 'daily' | 'weekly' | 'monthly';
  };
}

export const defaultConfig: LiteratureSkillConfig = {
  user: {
    interests: [],
    level: 'intermediate',
    primaryLanguage: 'zh-CN'
  },

  search: {
    defaultSources: ['arxiv', 'semantic_scholar', 'web'],
    maxResults: 20,
    sortBy: 'relevance',
    cacheResults: true,
    cacheDuration: 3600000 // 1小时
  },

  learning: {
    depth: 'standard',
    includePapers: true,
    includeCode: false,
    focusAreas: []
  },

  tracking: {
    enabled: true,
    frequency: 'weekly',
    keywords: [],
    authors: [],
    conferences: []
  },

  output: {
    format: 'markdown',
    savePath: './output',
    generateReports: true,
    reportFrequency: 'weekly'
  }
};

/**
 * 配置管理器
 */
export class ConfigManager {
  private config: LiteratureSkillConfig;
  private configPath: string;

  constructor(configPath: string = './literature-config.json') {
    this.configPath = configPath;
    this.config = { ...defaultConfig };
  }

  /**
   * 加载配置
   */
  load(): LiteratureSkillConfig {
    try {
      const fs = require('fs');
      if (fs.existsSync(this.configPath)) {
        const loaded = JSON.parse(fs.readFileSync(this.configPath, 'utf-8'));
        this.config = { ...defaultConfig, ...loaded };
      }
    } catch (error) {
      console.warn('Failed to load config, using defaults:', error);
    }
    return this.config;
  }

  /**
   * 保存配置
   */
  save(): void {
    try {
      const fs = require('fs');
      fs.writeFileSync(this.configPath, JSON.stringify(this.config, null, 2));
    } catch (error) {
      console.error('Failed to save config:', error);
    }
  }

  /**
   * 更新配置
   */
  update(partial: Partial<LiteratureSkillConfig>): void {
    this.config = {
      ...this.config,
      ...partial,
      user: { ...this.config.user, ...partial.user },
      search: { ...this.config.search, ...partial.search },
      learning: { ...this.config.learning, ...partial.learning },
      tracking: { ...this.config.tracking, ...partial.tracking },
      output: { ...this.config.output, ...partial.output }
    };
    this.save();
  }

  /**
   * 获取当前配置
   */
  get(): LiteratureSkillConfig {
    return this.config;
  }

  /**
   * 重置为默认配置
   */
  reset(): void {
    this.config = { ...defaultConfig };
    this.save();
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);
  const command = args[0];

  const manager = new ConfigManager();

  switch (command) {
    case 'init':
      manager.save();
      console.log('Configuration initialized at ./literature-config.json');
      break;

    case 'show':
      const config = manager.load();
      console.log(JSON.stringify(config, null, 2));
      break;

    case 'set':
      const key = args[1];
      const value = args[2];
      if (key && value) {
        try {
          const parsed = JSON.parse(value);
          manager.update({ [key]: parsed });
          console.log(`Set ${key} = ${value}`);
        } catch {
          manager.update({ [key]: value });
          console.log(`Set ${key} = "${value}"`);
        }
      }
      break;

    case 'reset':
      manager.reset();
      console.log('Configuration reset to defaults');
      break;

    default:
      console.log(`
Usage:
  config.ts init              - Initialize configuration file
  config.ts show              - Show current configuration
  config.ts set <key> <value> - Set configuration value
  config.ts reset             - Reset to defaults
`);
  }
}
```

### knowledge-gap-detector/scripts/detect.ts

```typescript
/**
 * Knowledge Gap Detector - Core Module
 * 知识盲区检测核心模块
 * 
 * 主动识别知识缺口：
 * - 基于领域知识图谱分析
 * - 识别相关但未探索的方向
 * - 发现跨学科交叉点
 * - 推荐学习优先级
 */

import ZAI from 'z-ai-web-dev-sdk';
import type {
  DetectOptions,
  GapReport,
  KnowledgeGap,
  GapSummary,
  EstimatedEffort,
  KnowledgeProfile,
  LearningPathAnalysisOptions,
  CrossDisciplinaryOptions
} from './types';

// 领域知识图谱（简化版，实际应用可扩展）
const DOMAIN_GRAPHS: Record<string, string[]> = {
  'Natural Language Processing': [
    'tokenization', 'word embeddings', 'language models', 'sequence modeling',
    'RNN', 'LSTM', 'GRU', 'attention mechanism', 'transformer',
    'BERT', 'GPT', 'text classification', 'named entity recognition',
    'sentiment analysis', 'machine translation', 'question answering',
    'text generation', 'summarization', 'coreference resolution',
    'dependency parsing', 'constituency parsing', 'part-of-speech tagging',
    'word2vec', 'GloVe', 'FastText', 'ELMo', 'positional encoding',
    'self-attention', 'multi-head attention', 'encoder-decoder',
    'pre-training', 'fine-tuning', 'prompt engineering', 'RAG',
    'semantic search', 'knowledge graphs for NLP', 'dialogue systems'
  ],
  'Machine Learning': [
    'supervised learning', 'unsupervised learning', 'reinforcement learning',
    'regression', 'classification', 'clustering', 'dimensionality reduction',
    'decision trees', 'random forests', 'gradient boosting', 'XGBoost',
    'SVM', 'naive bayes', 'k-nearest neighbors', 'logistic regression',
    'neural networks', 'CNN', 'RNN', 'deep learning',
    'backpropagation', 'optimization', 'regularization', 'cross-validation',
    'feature engineering', 'feature selection', 'hyperparameter tuning',
    'ensemble methods', 'bagging', 'boosting', 'stacking',
    'overfitting', 'underfitting', 'bias-variance tradeoff',
    'data preprocessing', 'normalization', 'standardization',
    'model evaluation', 'precision', 'recall', 'F1 score', 'AUC-ROC',
    'transfer learning', 'meta-learning', 'few-shot learning'
  ],
  'Deep Learning': [
    'neural network fundamentals', 'activation functions', 'loss functions',
    'optimizers', 'gradient descent', 'backpropagation',
    'CNN', 'RNN', 'LSTM', 'GRU', 'transformer',
    'attention mechanism', 'self-attention', 'multi-head attention',
    'batch normalization', 'layer normalization', 'dropout',
    'weight initialization', 'residual connections', 'skip connections',
    'autoencoders', 'VAE', 'GANs', 'diffusion models',
    'transfer learning', 'fine-tuning', 'domain adaptation',
    'computer vision', 'image classification', 'object detection',
    'semantic segmentation', 'instance segmentation',
    'natural language processing', 'text classification', 'sequence labeling',
    'speech recognition', 'time series analysis',
    'model compression', 'quantization', 'pruning', 'knowledge distillation'
  ],
  'Computer Vision': [
    'image processing fundamentals', 'feature detection', 'edge detection',
    'CNN architectures', 'AlexNet', 'VGG', 'ResNet', 'Inception', 'EfficientNet',
    'object detection', 'YOLO', 'R-CNN', 'Faster R-CNN', 'SSD',
    'semantic segmentation', 'instance segmentation', 'panoptic segmentation',
    'image classification', 'transfer learning for vision',
    'object tracking', 'optical flow', 'pose estimation',
    'face recognition', 'face detection', 'facial landmark detection',
    'OCR', 'text detection', 'text recognition',
    'image generation', 'GANs', 'diffusion models', 'VAE',
    'video analysis', 'action recognition', 'video segmentation',
    '3D vision', 'point clouds', 'depth estimation', 'SLAM',
    'vision transformers', 'ViT', 'Swin Transformer',
    'multimodal learning', 'vision-language models', 'CLIP'
  ]
};

export default class KnowledgeGapDetector {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;

  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 检测知识盲区
   */
  async detect(options: DetectOptions): Promise<GapReport> {
    await this.initialize();

    const {
      domain,
      knownConcepts,
      targetLevel = 'intermediate',
      focusAreas,
      excludeConcepts = []
    } = options;

    // 获取领域知识图谱
    const domainGraph = this.getDomainGraph(domain);

    // 识别未掌握的概念
    const unknownConcepts = this.findUnknownConcepts(
      domainGraph,
      knownConcepts,
      excludeConcepts
    );

    // 分类知识缺口
    const classifiedGaps = await this.classifyGaps(
      unknownConcepts,
      knownConcepts,
      domain,
      targetLevel
    );

    // 发现新兴主题
    const emergingTopics = await this.discoverEmergingTopics(domain, knownConcepts);

    // 发现跨学科机会
    const crossDisciplinary = await this.findCrossDisciplinary(
      domain,
      knownConcepts
    );

    // 生成建议学习顺序
    const suggestedOrder = this.generateSuggestedOrder([
      ...classifiedGaps.critical,
      ...classifiedGaps.recommended
    ]);

    // 计算摘要
    const summary = this.calculateSummary(
      classifiedGaps,
      domainGraph,
      knownConcepts
    );

    // 估算学习工作量
    const estimatedEffort = this.estimateEffort(classifiedGaps);

    return {
      domain,
      analysisDate: new Date().toISOString(),
      summary,
      criticalGaps: classifiedGaps.critical,
      recommendedGaps: classifiedGaps.recommended,
      optionalGaps: classifiedGaps.optional,
      crossDisciplinary,
      emergingTopics,
      suggestedOrder,
      estimatedEffort
    };
  }

  /**
   * 从知识档案检测
   */
  async detectFromProfile(options: { profilePath: string; domain: string }): Promise<GapReport> {
    // 读取档案（简化实现）
    const profile: KnowledgeProfile = {
      domain: options.domain,
      knownConcepts: [],
      skillLevel: {},
      learningGoals: [],
      lastUpdated: new Date().toISOString()
    };

    return this.detect({
      domain: options.domain,
      knownConcepts: profile.knownConcepts
    });
  }

  /**
   * 分析学习路径缺口
   */
  async analyzeLearningPath(options: LearningPathAnalysisOptions): Promise<GapReport> {
    await this.initialize();

    const { currentPath, targetRole } = options;

    // 获取目标角色所需技能
    const requiredSkills = await this.getRoleRequiredSkills(targetRole);

    // 识别缺口
    const gaps = requiredSkills.filter(skill => !currentPath.includes(skill));

    return this.detect({
      domain: targetRole,
      knownConcepts: currentPath
    });
  }

  /**
   * 发现跨学科机会
   */
  async discoverCrossDisciplinary(options: CrossDisciplinaryOptions): Promise<KnowledgeGap[]> {
    await this.initialize();

    const { primaryDomain, relatedDomains, knownConcepts = [] } = options;

    const prompt = `作为一个跨学科研究专家，分析以下领域的交叉机会：

主领域: ${primaryDomain}
相关领域: ${relatedDomains.join(', ')}
已知概念: ${knownConcepts.join(', ')}

请识别：
1. 主领域与相关领域的交叉点
2. 可迁移的技术和方法
3. 有研究价值的跨学科方向

返回JSON格式：
{
  "crossDisciplinaryGaps": [
    {
      "concept": "交叉概念名称",
      "category": "cross-disciplinary",
      "reason": "为什么重要",
      "importance": 1-5,
      "prerequisites": ["前置知识"],
      "relatedKnown": ["相关已知知识"],
      "estimatedTime": "学习时间估计",
      "impactIfLearned": "学会后的影响"
    }
  ]
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位跨学科研究专家，擅长发现学科交叉创新机会。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.4
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    if (jsonMatch) {
      try {
        const parsed = JSON.parse(jsonMatch[0]);
        return parsed.crossDisciplinaryGaps || [];
      } catch (e) {
        console.error('Failed to parse cross-disciplinary response');
      }
    }

    return [];
  }

  /**
   * 获取领域知识图谱
   */
  private getDomainGraph(domain: string): string[] {
    // 查找匹配的领域图谱
    for (const [key, concepts] of Object.entries(DOMAIN_GRAPHS)) {
      if (domain.toLowerCase().includes(key.toLowerCase()) ||
          key.toLowerCase().includes(domain.toLowerCase())) {
        return concepts;
      }
    }

    // 如果没有找到，返回基础ML概念
    return DOMAIN_GRAPHS['Machine Learning'];
  }

  /**
   * 查找未掌握概念
   */
  private findUnknownConcepts(
    domainGraph: string[],
    knownConcepts: string[],
    excludeConcepts: string[]
  ): string[] {
    const normalizedKnown = new Set(
      knownConcepts.map(c => c.toLowerCase().trim())
    );
    const normalizedExclude = new Set(
      excludeConcepts.map(c => c.toLowerCase().trim())
    );

    return domainGraph.filter(concept => {
      const normalized = concept.toLowerCase().trim();
      return !normalizedKnown.has(normalized) && !normalizedExclude.has(normalized);
    });
  }

  /**
   * 分类知识缺口
   */
  private async classifyGaps(
    unknownConcepts: string[],
    knownConcepts: string[],
    domain: string,
    targetLevel: string
  ): Promise<{
    critical: KnowledgeGap[];
    recommended: KnowledgeGap[];
    optional: KnowledgeGap[];
  }> {
    const prompt = `作为知识体系专家，分析以下知识缺口并分类：

领域: ${domain
    }
未知概念: ${unknownConcepts.join(', ')
    }
已知概念: ${knownConcepts.join(', ')
    }
目标水平: ${targetLevel

    }

请将每个未知概念分类为：
- critical: 必须掌握的基础或核心概念
- recommended: 建议学习的扩展概念
- optional: 可选的高级概念

返回JSON格式：
{
  "gaps": [
    {
      "concept": "概念名",
      "category": "critical|recommended|optional",
      "reason": "分类原因",
      "importance": 1-5,
      "prerequisites": ["前置知识"],
      "relatedKnown": ["相关已知概念"],
      "estimatedTime": "学习时间",
      "impactIfLearned": "学习后的影响"
    }
  ]
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位知识体系分析专家。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    const critical: KnowledgeGap[] = [];
    const recommended: KnowledgeGap[] = [];
    const optional: KnowledgeGap[] = [];

    if (jsonMatch) {
      try {
        const parsed = JSON.parse(jsonMatch[0]);
        for (const gap of (parsed.gaps || [])) {
          gap.resources = [];
          if (gap.category === 'critical') {
            critical.push(gap);
          } else if (gap.category === 'recommended') {
            recommended.push(gap);
          } else {
            optional.push(gap);
          }
        }
      } catch (e) {
        console.error('Failed to classify gaps');
      }
    }

    return { critical, recommended, optional };
  }

  /**
   * 发现新兴主题
   */
  private async discoverEmergingTopics(
    domain: string,
    knownConcepts: string[]
  ): Promise<KnowledgeGap[]> {
    try {
      const results = await this.zai!.functions.invoke('web_search', {
        query: `${domain} emerging trends 2024 new techniques`,
        num: 5
      });

      return results.map((item: any) => ({
        concept: item.name,
        category: 'emerging' as const,
        reason: '该主题是近期新兴的研究方向',
        importance: 3 as const,
        prerequisites: [],
        relatedKnown: [],
        resources: [{
          type: 'paper' as const,
          title: item.name,
          url: item.url,
          description: item.snippet,
          difficulty: 'advanced' as const
        }],
        estimatedTime: '2-4周',
        impactIfLearned: '掌握前沿技术，保持竞争力'
      }));
    } catch (error) {
      console.error('Failed to discover emerging topics:', error);
      return [];
    }
  }

  /**
   * 发现跨学科机会
   */
  private async findCrossDisciplinary(
    domain: string,
    knownConcepts: string[]
  ): Promise<KnowledgeGap[]> {
    // 获取相关领域
    const relatedDomains = this.getRelatedDomains(domain);

    if (relatedDomains.length === 0) return [];

    return this.discoverCrossDisciplinary({
      primaryDomain: domain,
      relatedDomains,
      knownConcepts
    });
  }

  /**
   * 获取相关领域
   */
  private getRelatedDomains(domain: string): string[] {
    const domainRelations: Record<string, string[]> = {
      'Natural Language Processing': ['Machine Learning', 'Deep Learning', 'Knowledge Graphs', 'Speech Recognition'],
      'Machine Learning': ['Statistics', 'Deep Learning', 'Optimization', 'Data Science'],
      'Deep Learning': ['Machine Learning', 'Computer Vision', 'NLP', 'Reinforcement Learning'],
      'Computer Vision': ['Deep Learning', 'Image Processing', 'Robotics', 'Graphics']
    };

    for (const [key, related] of Object.entries(domainRelations)) {
      if (domain.toLowerCase().includes(key.toLowerCase())) {
        return related;
      }
    }

    return [];
  }

  /**
   * 生成建议学习顺序
   */
  private generateSuggestedOrder(gaps: KnowledgeGap[]): string[] {
    // 按重要性和前置关系排序
    const sorted = [...gaps].sort((a, b) => {
      // 先按重要性排序
      if (a.importance !== b.importance) {
        return b.importance - a.importance;
      }
      // 再按前置知识数量排序（少的先学）
      return a.prerequisites.length - b.prerequisites.length;
    });

    return sorted.map(g => g.concept);
  }

  /**
   * 计算摘要
   */
  private calculateSummary(
    classifiedGaps: { critical: KnowledgeGap[]; recommended: KnowledgeGap[]; optional: KnowledgeGap[] },
    domainGraph: string[],
    knownConcepts: string[]
  ): GapSummary {
    const criticalCount = classifiedGaps.critical.length;
    const recommendedCount = classifiedGaps.recommended.length;
    const optionalCount = classifiedGaps.optional.length;
    const totalGaps = criticalCount + recommendedCount + optionalCount;

    const coveragePercentage = Math.round(
      (knownConcepts.length / (knownConcepts.length + totalGaps)) * 100
    );

    return {
      totalGaps,
      criticalCount,
      recommendedCount,
      optionalCount,
      coveragePercentage
    };
  }

  /**
   * 估算学习工作量
   */
  private estimateEffort(
    classifiedGaps: { critical: KnowledgeGap[]; recommended: KnowledgeGap[]; optional: KnowledgeGap[] }
  ): EstimatedEffort {
    const criticalHours = classifiedGaps.critical.length * 10; // 每个关键概念约10小时
    const recommendedHours = classifiedGaps.recommended.length * 5; // 每个推荐概念约5小时

    return {
      critical: `约 ${Math.ceil(criticalHours / 10)} 周 (每周10小时)`,
      recommended: `约 ${Math.ceil(recommendedHours / 10)} 周 (每周10小时)`,
      total: `约 ${Math.ceil((criticalHours + recommendedHours) / 10)} 周 (每周10小时)`
    };
  }

  /**
   * 获取角色所需技能
   */
  private async getRoleRequiredSkills(role: string): Promise<string[]> {
    const completion = await this.zai!.chat.completions.create({
      messages: [
        {
          role: 'system',
          content: '你是一位职业发展专家，了解各类技术岗位的技能要求。'
        },
        {
          role: 'user',
          content: `列出${role}需要掌握的核心技能，返回JSON数组格式：["skill1", "skill2", ...]`
        }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '[]';
    const jsonMatch = responseText.match(/\[[\s\S]*\]/);

    if (jsonMatch) {
      try {
        return JSON.parse(jsonMatch[0]);
      } catch (e) {
        return [];
      }
    }

    return [];
  }

  /**
   * 导出为Markdown报告
   */
  toMarkdown(report: GapReport): string {
    return `# ${report.domain} 知识盲区分析报告

## 📊 总览

- 分析时间: ${report.analysisDate}
- 知识覆盖率: ${report.summary.coveragePercentage}%
- 发现缺口总数: ${report.summary.totalGaps}

| 类型 | 数量 |
|------|------|
| 关键缺口 | ${report.summary.criticalCount} |
| 建议学习 | ${report.summary.recommendedCount} |
| 可选扩展 | ${report.summary.optionalCount} |

## 🚨 关键缺口 (必须掌握)

${report.criticalGaps.map(g => `
### ${g.concept}
- **重要性**: ${'⭐'.repeat(g.importance)}
- **原因**: ${g.reason}
- **前置知识**: ${g.prerequisites.join(', ') || '无'}
- **预计时间**: ${g.estimatedTime}
- **学习影响**: ${g.impactIfLearned}
`).join('\n')}

## 📚 建议学习

${report.recommendedGaps.map(g => `
### ${g.concept}
- **重要性**: ${'⭐'.repeat(g.importance)}
- **原因**: ${g.reason}
- **预计时间**: ${g.estimatedTime}
`).join('\n')}

## 🔗 跨学科机会

${report.crossDisciplinary.map(g => `
### ${g.concept}
- **原因**: ${g.reason}
- **影响**: ${g.impactIfLearned}
`).join('\n')}

## 📈 新兴主题

${report.emergingTopics.map(g => `
- **${g.concept}**: ${g.reason}
`).join('\n')}

## 🎯 建议学习顺序

1. ${report.suggestedOrder.join('\n2. ')}

## ⏱️ 预计学习工作量

- 补齐关键缺口: ${report.estimatedEffort.critical}
- 完成建议学习: ${report.estimatedEffort.recommended}
- **总计**: ${report.estimatedEffort.total}

---
*由知识盲区检测器生成*
`;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);

  const domainIndex = args.indexOf('--domain');
  const knownIndex = args.indexOf('--known');
  const outputIndex = args.indexOf('--output');

  const domain = domainIndex > -1 ? args[domainIndex + 1] : 'Machine Learning';
  const known = knownIndex > -1 ? args[knownIndex + 1].split(',') : [];
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

  const detector = new KnowledgeGapDetector();

  detector.detect({ domain, knownConcepts: known }).then(report => {
    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, detector.toMarkdown(report));
      console.log(`Gap report saved to ${outputFile}`);
    } else {
      console.log(JSON.stringify(report, null, 2));
    }
  }).catch(console.error);
}
```

### knowledge-gap-detector/scripts/types.ts

```typescript
/**
 * Knowledge Gap Detector - Type Definitions
 * 知识盲区检测器类型定义
 */

export interface DetectOptions {
  domain: string;
  knownConcepts: string[];
  targetLevel?: 'beginner' | 'intermediate' | 'advanced' | 'expert';
  focusAreas?: string[];
  excludeConcepts?: string[];
}

export interface ProfileBasedOptions {
  profilePath: string;
  domain: string;
}

export interface LearningPathAnalysisOptions {
  currentPath: string[];
  targetRole: string;
  industry?: string;
}

export interface CrossDisciplinaryOptions {
  primaryDomain: string;
  relatedDomains: string[];
  knownConcepts?: string[];
}

export interface GapReport {
  domain: string;
  analysisDate: string;
  summary: GapSummary;
  criticalGaps: KnowledgeGap[];
  recommendedGaps: KnowledgeGap[];
  optionalGaps: KnowledgeGap[];
  crossDisciplinary: KnowledgeGap[];
  emergingTopics: KnowledgeGap[];
  suggestedOrder: string[];
  estimatedEffort: EstimatedEffort;
}

export interface GapSummary {
  totalGaps: number;
  criticalCount: number;
  recommendedCount: number;
  optionalCount: number;
  coveragePercentage: number;
}

export interface KnowledgeGap {
  concept: string;
  category: 'critical' | 'recommended' | 'optional' | 'cross-disciplinary' | 'emerging';
  reason: string;
  importance: 1 | 2 | 3 | 4 | 5;
  prerequisites: string[];
  relatedKnown: string[];
  resources: LearningResource[];
  estimatedTime: string;
  impactIfLearned: string;
}

export interface LearningResource {
  type: 'paper' | 'tutorial' | 'course' | 'book' | 'documentation';
  title: string;
  url?: string;
  description: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
}

export interface EstimatedEffort {
  critical: string;
  recommended: string;
  total: string;
}

export interface KnowledgeProfile {
  domain: string;
  knownConcepts: string[];
  skillLevel: Record<string, 'beginner' | 'intermediate' | 'advanced'>;
  learningGoals: string[];
  lastUpdated: string;
}

export interface DomainConcept {
  name: string;
  importance: number;
  prerequisites: string[];
  related: string[];
  category: 'foundation' | 'core' | 'advanced' | 'emerging';
  description: string;
}

export interface CitationBasedGap {
  paperTitle: string;
  missingConcepts: string[];
  relevance: number;
}
```

### knowledge-graph/scripts/graph.ts

```typescript
/**
 * Knowledge Graph Builder - Core Module
 * 知识图谱构建核心模块
 * 
 * 功能：
 * - 从概念列表构建知识图谱
 * - 识别概念间关系
 * - 生成可视化输出
 */

import ZAI from 'z-ai-web-dev-sdk';

export interface KnowledgeNode {
  id: string;
  label: string;
  category: 'foundation' | 'core' | 'advanced' | 'application';
  importance: number;
  description?: string;
}

export interface KnowledgeEdge {
  source: string;
  target: string;
  relation: 'prerequisite' | 'related' | 'derived' | 'component';
  label?: string;
}

export interface KnowledgeGraphData {
  nodes: KnowledgeNode[];
  edges: KnowledgeEdge[];
  clusters: Map<string, string[]>;
}

export default class KnowledgeGraphBuilder {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;

  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 从概念列表构建知识图谱
   */
  async build(concepts: string[]): Promise<KnowledgeGraphData> {
    await this.initialize();

    // 识别概念间关系
    const relations = await this.identifyRelations(concepts);

    // 构建节点
    const nodes: KnowledgeNode[] = concepts.map((concept, index) => ({
      id: `node_${index}`,
      label: concept,
      category: this.categorizeConcept(concept, relations),
      importance: this.calculateImportance(concept, relations)
    }));

    // 构建边
    const edges: KnowledgeEdge[] = relations.map(r => ({
      source: nodes.find(n => n.label === r.source)?.id || r.source,
      target: nodes.find(n => n.label === r.target)?.id || r.target,
      relation: r.relation,
      label: r.relation
    }));

    // 构建聚类
    const clusters = this.buildClusters(nodes, edges);

    return { nodes, edges, clusters };
  }

  /**
   * 识别概念间关系
   */
  private async identifyRelations(
    concepts: string[]
  ): Promise<Array<{ source: string; target: string; relation: string }>> {
    const prompt = `分析以下概念之间的关系:

概念列表: ${concepts.join(', ')}

请识别概念之间的依赖和关联关系。返回JSON格式:
{
  "relations": [
    {
      "source": "源概念",
      "target": "目标概念",
      "relation": "prerequisite|related|derived|component"
    }
  ]
}

说明:
- prerequisite: 前置关系，学习target需要先学习source
- related: 相关关系，两个概念有关联但无直接依赖
- derived: 衍生关系，target是从source发展而来
- component: 组成关系，target是source的组成部分`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位知识体系分析专家。' },
        { role: 'user', content: prompt }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    if (jsonMatch) {
      try {
        const parsed = JSON.parse(jsonMatch[0]);
        return parsed.relations || [];
      } catch (e) {
        return [];
      }
    }

    return [];
  }

  /**
   * 对概念分类
   */
  private categorizeConcept(
    concept: string,
    relations: Array<{ source: string; target: string; relation: string }>
  ): 'foundation' | 'core' | 'advanced' | 'application' {
    // 基于关系数量判断类别
    const asSource = relations.filter(r => r.source === concept).length;
    const asTarget = relations.filter(r => r.target === concept).length;

    if (asSource > asTarget + 2) {
      return 'foundation';
    } else if (asTarget > asSource + 2) {
      return 'application';
    } else if (asSource + asTarget > 4) {
      return 'core';
    }
    return 'advanced';
  }

  /**
   * 计算概念重要性
   */
  private calculateImportance(
    concept: string,
    relations: Array<{ source: string; target: string; relation: string }>
  ): number {
    const degree = relations.filter(r => r.source === concept || r.target === concept).length;
    return Math.min(5, Math.max(1, degree));
  }

  /**
   * 构建聚类
   */
  private buildClusters(
    nodes: KnowledgeNode[],
    edges: KnowledgeEdge[]
  ): Map<string, string[]> {
    const clusters = new Map<string, string[]>();

    // 按类别聚类
    const categories = ['foundation', 'core', 'advanced', 'application'];
    for (const category of categories) {
      const clusterNodes = nodes.filter(n => n.category === category).map(n => n.id);
      if (clusterNodes.length > 0) {
        clusters.set(category, clusterNodes);
      }
    }

    return clusters;
  }

  /**
   * 发现学习路径
   */
  findPath(
    graph: KnowledgeGraphData,
    from: string,
    to: string
  ): string[] {
    const { nodes, edges } = graph;

    // BFS寻找路径
    const fromNode = nodes.find(n => n.label === from || n.id === from);
    const toNode = nodes.find(n => n.label === to || n.id === to);

    if (!fromNode || !toNode) return [];

    const visited = new Set<string>();
    const queue: Array<{ node: string; path: string[] }> = [
      { node: fromNode.id, path: [fromNode.label] }
    ];

    while (queue.length > 0) {
      const { node, path } = queue.shift()!;

      if (node === toNode.id) {
        return path;
      }

      if (visited.has(node)) continue;
      visited.add(node);

      // 找到相邻节点
      const neighbors = edges
        .filter(e => e.source === node)
        .map(e => e.target);

      for (const neighbor of neighbors) {
        if (!visited.has(neighbor)) {
          const neighborNode = nodes.find(n => n.id === neighbor);
          queue.push({
            node: neighbor,
            path: [...path, neighborNode?.label || neighbor]
          });
        }
      }
    }

    return [];
  }

  /**
   * 导出为Mermaid格式
   */
  toMermaid(graph: KnowledgeGraphData): string {
    const { nodes, edges } = graph;

    let mermaid = 'graph TD\n';

    // 添加节点
    for (const node of nodes) {
      const shape = this.getMermaidShape(node.category);
      mermaid += `    ${node.id}${shape.left}${node.label}${shape.right}\n`;
    }

    // 添加边
    for (const edge of edges) {
      const arrow = this.getMermaidArrow(edge.relation);
      mermaid += `    ${edge.source} ${arrow} ${edge.target}\n`;
    }

    // 添加样式
    mermaid += '\n    %% 样式定义\n';
    mermaid += '    classDef foundation fill:#e1f5fe,stroke:#01579b\n';
    mermaid += '    classDef core fill:#fff3e0,stroke:#e65100\n';
    mermaid += '    classDef advanced fill:#f3e5f5,stroke:#4a148c\n';
    mermaid += '    classDef application fill:#e8f5e9,stroke:#1b5e20\n';

    for (const node of nodes) {
      mermaid += `    class ${node.id} ${node.category}\n`;
    }

    return mermaid;
  }

  /**
   * 获取Mermaid节点形状
   */
  private getMermaidShape(category: string): { left: string; right: string } {
    switch (category) {
      case 'foundation':
        return { left: '[', right: ']' };
      case 'core':
        return { left: '((', right: '))' };
      case 'advanced':
        return { left: '{{', right: '}}' };
      case 'application':
        return { left: '[[', right: ']]' };
      default:
        return { left: '[', right: ']' };
    }
  }

  /**
   * 获取Mermaid箭头样式
   */
  private getMermaidArrow(relation: string): string {
    switch (relation) {
      case 'prerequisite':
        return '-->';
      case 'related':
        return '-.->';
      case 'derived':
        return '==>';
      case 'component':
        return '--o';
      default:
        return '-->';
    }
  }

  /**
   * 导出为JSON
   */
  toJSON(graph: KnowledgeGraphData): string {
    return JSON.stringify({
      nodes: graph.nodes,
      edges: graph.edges,
      clusters: Object.fromEntries(graph.clusters)
    }, null, 2);
  }

  /**
   * 从JSON导入
   */
  fromJSON(json: string): KnowledgeGraphData {
    const data = JSON.parse(json);
    return {
      nodes: data.nodes,
      edges: data.edges,
      clusters: new Map(Object.entries(data.clusters || {}))
    };
  }

  /**
   * 获取拓扑排序（学习顺序）
   */
  getTopologicalOrder(graph: KnowledgeGraphData): string[] {
    const { nodes, edges } = graph;
    const inDegree = new Map<string, number>();
    const adjacency = new Map<string, string[]>();

    // 初始化
    for (const node of nodes) {
      inDegree.set(node.id, 0);
      adjacency.set(node.id, []);
    }

    // 计算入度
    for (const edge of edges) {
      if (edge.relation === 'prerequisite' || edge.relation === 'component') {
        inDegree.set(edge.target, (inDegree.get(edge.target) || 0) + 1);
        adjacency.get(edge.source)?.push(edge.target);
      }
    }

    // Kahn算法
    const queue: string[] = [];
    const result: string[] = [];

    for (const [node, degree] of inDegree) {
      if (degree === 0) {
        queue.push(node);
      }
    }

    while (queue.length > 0) {
      const current = queue.shift()!;
      const nodeLabel = nodes.find(n => n.id === current)?.label || current;
      result.push(nodeLabel);

      for (const neighbor of adjacency.get(current) || []) {
        const newDegree = (inDegree.get(neighbor) || 0) - 1;
        inDegree.set(neighbor, newDegree);
        if (newDegree === 0) {
          queue.push(neighbor);
        }
      }
    }

    return result;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);
  const concepts = args.filter(a => !a.startsWith('--'));
  const outputIndex = args.indexOf('--output');
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;
  const formatIndex = args.indexOf('--format');
  const format = formatIndex > -1 ? args[formatIndex + 1] : 'mermaid';

  if (concepts.length === 0) {
    console.error('Usage: graph.ts <concept1> <concept2> ... [--output <file>] [--format mermaid|json]');
    process.exit(1);
  }

  const builder = new KnowledgeGraphBuilder();

  builder.initialize().then(() => builder.build(concepts)).then(graph => {
    let output: string;

    if (format === 'json') {
      output = builder.toJSON(graph);
    } else {
      output = builder.toMermaid(graph);
    }

    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, output);
      console.log(`Graph saved to ${outputFile}`);
    } else {
      console.log(output);
    }
  }).catch(console.error);
}
```

### literature-search/scripts/search.ts

```typescript
/**
 * Literature Search - Core Module
 * 文献检索核心模块
 * 
 * 提供多源文献检索能力：
 * - arXiv API
 * - Semantic Scholar API
 * - Web Search (通过z-ai-web-dev-sdk)
 */

import ZAI from 'z-ai-web-dev-sdk';
import type { SearchOptions, SearchResult, SearchResponse, ArxivPaper, SemanticScholarPaper } from './types';

// arXiv API 基础URL
const ARXIV_API_URL = 'http://export.arxiv.org/api/query';

// Semantic Scholar API 基础URL
const S2_API_URL = 'https://api.semanticscholar.org/graph/v1';

export default class LiteratureSearch {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;

  /**
   * 初始化搜索器
   */
  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 综合搜索入口
   */
  async search(query: string, options: SearchOptions = {}): Promise<SearchResponse> {
    await this.initialize();

    const {
      sources = ['arxiv', 'semantic_scholar', 'web'],
      limit = 10,
      sortBy = 'relevance',
      filters
    } = options;

    const allResults: SearchResult[] = [];
    const usedSources: string[] = [];

    // 并行搜索多个数据源
    const searchPromises: Promise<SearchResult[]>[] = [];

    if (sources.includes('arxiv')) {
      searchPromises.push(this.searchArxiv(query, limit));
      usedSources.push('arxiv');
    }

    if (sources.includes('semantic_scholar')) {
      searchPromises.push(this.searchSemanticScholar(query, limit));
      usedSources.push('semantic_scholar');
    }

    if (sources.includes('web')) {
      searchPromises.push(this.searchWeb(query, limit));
      usedSources.push('web');
    }

    const results = await Promise.allSettled(searchPromises);

    // 合并结果
    results.forEach((result) => {
      if (result.status === 'fulfilled') {
        allResults.push(...result.value);
      }
    });

    // 应用过滤
    let filtered = this.applyFilters(allResults, filters);

    // 排序
    filtered = this.sortResults(filtered, sortBy);

    // 限制结果数量
    filtered = filtered.slice(0, limit * sources.length);

    // 去重（基于标题相似度）
    filtered = this.deduplicateResults(filtered);

    return {
      query,
      totalResults: filtered.length,
      results: filtered.slice(0, limit),
      sources: usedSources,
      timestamp: new Date().toISOString()
    };
  }

  /**
   * arXiv 搜索
   */
  private async searchArxiv(query: string, limit: number): Promise<SearchResult[]> {
    try {
      const searchQuery = encodeURIComponent(`all:${query}`);
      const url = `${ARXIV_API_URL}?search_query=${searchQuery}&max_results=${limit}&sortBy=relevance`;

      const response = await fetch(url);
      const text = await response.text();

      return this.parseArxivResponse(text);
    } catch (error) {
      console.error('arXiv search error:', error);
      return [];
    }
  }

  /**
   * 解析 arXiv API 响应
   */
  private parseArxivResponse(xml: string): SearchResult[] {
    const results: SearchResult[] = [];

    // 简单的XML解析（生产环境建议使用专业XML解析器）
    const entries = xml.split('<entry>').slice(1);

    for (const entry of entries) {
      try {
        const title = this.extractXmlContent(entry, 'title');
        const abstract = this.extractXmlContent(entry, 'summary');
        const published = this.extractXmlContent(entry, 'published');
        const id = this.extractXmlContent(entry, 'id');

        // 提取作者
        const authorMatches = entry.match(/<author>[\s\S]*?<name>([^<]+)<\/name>[\s\S]*?<\/author>/g) || [];
        const authors = authorMatches.map(a => {
          const match = a.match(/<name>([^<]+)<\/name>/);
          return match ? match[1].trim() : '';
        }).filter(Boolean);

        // 提取分类
        const categoryMatches = entry.match(/category term="([^"]+)"/g) || [];
        const categories = categoryMatches.map(c => {
          const match = c.match(/term="([^"]+)"/);
          return match ? match[1] : '';
        }).filter(Boolean);

        results.push({
          id: id.split('/abs/')[1] || id,
          title: title.trim(),
          authors,
          abstract: abstract.trim(),
          publishDate: published.split('T')[0],
          source: 'arxiv',
          url: id,
          pdfUrl: id.replace('/abs/', '/pdf/') + '.pdf',
          keywords: categories
        });
      } catch (e) {
        continue;
      }
    }

    return results;
  }

  /**
   * 提取XML内容
   */
  private extractXmlContent(xml: string, tag: string): string {
    const match = xml.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)<\\/${tag}>`, 'i'));
    return match ? match[1].trim() : '';
  }

  /**
   * Semantic Scholar 搜索
   */
  private async searchSemanticScholar(query: string, limit: number): Promise<SearchResult[]> {
    try {
      const fields = 'paperId,title,abstract,authors,year,citationCount,venue,url,openAccessPdf';
      const url = `${S2_API_URL}/paper/search?query=${encodeURIComponent(query)}&limit=${limit}&fields=${fields}`;

      const response = await fetch(url);
      const data = await response.json() as { data?: SemanticScholarPaper[] };

      if (!data.data) return [];

      return data.data.map((paper) => ({
        id: paper.paperId,
        title: paper.title,
        authors: paper.authors.map(a => a.name),
        abstract: paper.abstract || '',
        publishDate: paper.year?.toString() || '',
        source: 'semantic_scholar',
        url: paper.url,
        pdfUrl: paper.openAccessPdf?.url,
        citations: paper.citationCount,
        venue: paper.venue
      }));
    } catch (error) {
      console.error('Semantic Scholar search error:', error);
      return [];
    }
  }

  /**
   * Web 搜索（通过 z-ai-web-dev-sdk）
   */
  private async searchWeb(query: string, limit: number): Promise<SearchResult[]> {
    if (!this.zai) {
      await this.initialize();
    }

    try {
      // 构建学术搜索查询
      const academicQuery = `${query} research paper arxiv OR scholar OR "paper" OR "publication"`;

      const results = await this.zai!.functions.invoke('web_search', {
        query: academicQuery,
        num: limit
      });

      return results.map((item: any, index: number) => ({
        id: `web_${index}`,
        title: item.name,
        authors: [],
        abstract: item.snippet || '',
        publishDate: item.date || '',
        source: 'web',
        url: item.url,
        snippet: item.snippet
      }));
    } catch (error) {
      console.error('Web search error:', error);
      return [];
    }
  }

  /**
   * 按作者搜索
   */
  async searchByAuthor(authorName: string, options: SearchOptions = {}): Promise<SearchResponse> {
    const query = `author:"${authorName}"`;
    return this.search(query, { ...options, sources: ['arxiv', 'semantic_scholar'] });
  }

  /**
   * 应用过滤条件
   */
  private applyFilters(results: SearchResult[], filters?: SearchOptions['filters']): SearchResult[] {
    if (!filters) return results;

    let filtered = [...results];

    // 年份过滤
    if (filters.yearRange) {
      const [start, end] = filters.yearRange;
      filtered = filtered.filter(r => {
        const year = parseInt(r.publishDate.split('-')[0]);
        return year >= start && year <= end;
      });
    }

    // 最小引用数过滤
    if (filters.minCitations) {
      filtered = filtered.filter(r =>
        !r.citations || r.citations >= filters.minCitations!
      );
    }

    // 分类过滤
    if (filters.categories?.length) {
      filtered = filtered.filter(r =>
        r.keywords?.some(k => filters.categories!.includes(k))
      );
    }

    return filtered;
  }

  /**
   * 排序结果
   */
  private sortResults(results: SearchResult[], sortBy: string): SearchResult[] {
    const sorted = [...results];

    switch (sortBy) {
      case 'citations':
        return sorted.sort((a, b) => (b.citations || 0) - (a.citations || 0));
      case 'date':
        return sorted.sort((a, b) =>
          new Date(b.publishDate).getTime() - new Date(a.publishDate).getTime()
        );
      default:
        return sorted; // 按相关性（API默认顺序）
    }
  }

  /**
   * 去重（基于标题相似度）
   */
  private deduplicateResults(results: SearchResult[]): SearchResult[] {
    const seen = new Set<string>();
    const deduped: SearchResult[] = [];

    for (const result of results) {
      // 简单的标题标准化用于去重
      const normalizedTitle = result.title.toLowerCase()
        .replace(/[^a-z0-9]/g, '')
        .substring(0, 50);

      if (!seen.has(normalizedTitle)) {
        seen.add(normalizedTitle);
        deduped.push(result);
      }
    }

    return deduped;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);
  const query = args[0];

  if (!query) {
    console.error('Usage: bun run search.ts <query> [--limit N] [--source <arxiv|semantic_scholar|web>]');
    process.exit(1);
  }

  const limit = parseInt(args[args.indexOf('--limit') + 1]) || 10;
  const sourceIndex = args.indexOf('--source');
  const source = sourceIndex > -1 ? args[sourceIndex + 1] as any : undefined;

  const searcher = new LiteratureSearch();

  searcher.search(query, {
    limit,
    sources: source ? [source] : undefined
  }).then(response => {
    console.log(JSON.stringify(response, null, 2));
  }).catch(console.error);
}
```

### literature-search/scripts/types.ts

```typescript
/**
 * Literature Search - Type Definitions
 * 文献检索类型定义
 */

export interface SearchOptions {
  sources?: ('arxiv' | 'semantic_scholar' | 'web')[];
  limit?: number;
  sortBy?: 'relevance' | 'date' | 'citations';
  filters?: {
    yearRange?: [number, number];
    categories?: string[];
    minCitations?: number;
    authors?: string[];
  };
}

export interface SearchResult {
  id: string;
  title: string;
  authors: string[];
  abstract: string;
  publishDate: string;
  source: string;
  url: string;
  pdfUrl?: string;
  citations?: number;
  venue?: string;
  keywords?: string[];
  doi?: string;
  snippet?: string;
}

export interface ArxivPaper {
  id: string;
  title: string;
  authors: string[];
  abstract: string;
  published: string;
  updated: string;
  categories: string[];
  pdfUrl: string;
  entryId: string;
}

export interface SemanticScholarPaper {
  paperId: string;
  title: string;
  abstract?: string;
  authors: Array<{ authorId: string; name: string }>;
  year?: number;
  citationCount?: number;
  venue?: string;
  url: string;
  openAccessPdf?: { url: string };
}

export interface SearchResponse {
  query: string;
  totalResults: number;
  results: SearchResult[];
  sources: string[];
  timestamp: string;
}
```

### package.json

```json
{
  "name": "literature-skills",
  "version": "1.0.0",
  "description": "文献检索总结工具集 - 高效、系统性的学术文献学习与知识管理工具",
  "type": "module",
  "main": "./cli.ts",
  "bin": {
    "lit": "./cli.ts"
  },
  "scripts": {
    "search": "bun run cli.ts search",
    "learn": "bun run cli.ts learn",
    "detect": "bun run cli.ts detect",
    "track": "bun run cli.ts track",
    "analyze": "bun run cli.ts analyze",
    "graph": "bun run cli.ts graph",
    "config": "bun run cli.ts config",
    "test": "bun test",
    "lint": "bun lint"
  },
  "keywords": [
    "literature",
    "research",
    "academic",
    "knowledge-management",
    "paper-analysis",
    "learning",
    "nlp",
    "machine-learning",
    "ai"
  ],
  "author": "",
  "license": "MIT",
  "dependencies": {
    "z-ai-web-dev-sdk": "latest"
  },
  "devDependencies": {
    "@types/bun": "latest",
    "typescript": "^5.0.0"
  },
  "engines": {
    "bun": ">=1.0.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/your-username/literature-skills.git"
  },
  "bugs": {
    "url": "https://github.com/your-username/literature-skills/issues"
  },
  "homepage": "https://github.com/your-username/literature-skills#readme"
}
```

### paper-analyzer/scripts/analyze.ts

```typescript
/**
 * Paper Analyzer - Core Module
 * 论文分析核心模块
 * 
 * 提供论文深度分析能力：
 * - 智能阅读与结构提取
 * - 方法学分析
 * - 实验结果解读
 * - 引用关系梳理
 */

import ZAI from 'z-ai-web-dev-sdk';
import type {
  AnalyzeOptions,
  PaperAnalysis,
  PaperMetadata,
  KeyPoint,
  MethodologyAnalysis,
  ExperimentAnalysis,
  Contribution,
  Limitation,
  CitationAnalysis,
  RelatedWork,
  ReproducibilityAnalysis,
  AnalysisRecommendations,
  ComparisonResult,
  CritiqueResult
} from './types';

export default class PaperAnalyzer {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;

  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 分析论文
   */
  async analyze(options: AnalyzeOptions): Promise<PaperAnalysis> {
    await this.initialize();

    const {
      url,
      text,
      mode = 'standard',
      depth = 'standard',
      includeCitations = false,
      includeRelatedWork = false,
      focusAreas,
      language = 'zh-CN'
    } = options;

    // 获取论文内容
    let paperContent = text;
    let metadata: Partial<PaperMetadata> = { url };

    if (url && !text) {
      const fetched = await this.fetchPaperContent(url);
      paperContent = fetched.content;
      metadata = { ...metadata, ...fetched.metadata };
    }

    if (!paperContent) {
      throw new Error('No paper content available for analysis');
    }

    // 根据模式执行分析
    const analysisMode = mode || depth;
    const analysis = await this.performAnalysis(
      paperContent,
      metadata,
      analysisMode,
      { includeCitations, includeRelatedWork, focusAreas, language }
    );

    return analysis;
  }

  /**
   * 获取论文内容
   */
  private async fetchPaperContent(url: string): Promise<{
    content: string;
    metadata: Partial<PaperMetadata>;
  }> {
    try {
      // 尝试从web搜索获取相关信息
      const searchResults = await this.zai!.functions.invoke('web_search', {
        query: `${url} abstract summary`,
        num: 5
      });

      // 提取信息
      let content = '';
      const metadata: Partial<PaperMetadata> = { url };

      for (const result of searchResults) {
        content += result.snippet + '\n\n';
        if (!metadata.title && result.name) {
          metadata.title = result.name;
        }
      }

      // 如果是arXiv链接，提取ID
      const arxivMatch = url.match(/arxiv\.org\/abs\/(\d+\.\d+)/);
      if (arxivMatch) {
        metadata.arxivId = arxivMatch[1];
      }

      return { content, metadata };
    } catch (error) {
      console.error('Error fetching paper content:', error);
      return { content: '', metadata: { url } };
    }
  }

  /**
   * 执行分析
   */
  private async performAnalysis(
    content: string,
    metadata: Partial<PaperMetadata>,
    mode: string,
    options: {
      includeCitations: boolean;
      includeRelatedWork: boolean;
      focusAreas?: string[];
      language: string;
    }
  ): Promise<PaperAnalysis> {
    const { includeCitations, includeRelatedWork, focusAreas, language } = options;

    const langPrompt = language === 'zh-CN' ? '请用中文回答' : 'Please answer in English';

    // 构建分析prompt
    const analysisPrompt = this.buildAnalysisPrompt(content, mode, langPrompt, focusAreas);

    const completion = await this.zai!.chat.completions.create({
      messages: [
        {
          role: 'system',
          content: '你是一位资深的学术研究分析专家，擅长深入分析学术论文的结构、方法、实验和贡献。'
        },
        { role: 'user', content: analysisPrompt }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '{}';

    // 解析响应
    const parsed = this.parseAnalysisResponse(responseText);

    // 补充引用分析
    let citations: CitationAnalysis = { keyReferences: [] };
    if (includeCitations) {
      citations = await this.analyzeCitations(content);
    }

    // 补充相关工作
    let relatedWork: RelatedWork[] = [];
    if (includeRelatedWork) {
      relatedWork = await this.analyzeRelatedWork(content);
    }

    return {
      metadata: {
        title: metadata.title || parsed.title || 'Unknown',
        authors: metadata.authors || parsed.authors || [],
        venue: metadata.venue || parsed.venue,
        year: metadata.year || parsed.year || new Date().getFullYear().toString(),
        doi: metadata.doi || parsed.doi,
        arxivId: metadata.arxivId,
        url: metadata.url || '',
        keywords: parsed.keywords || []
      },
      abstract: parsed.abstract || '',
      summary: parsed.summary || '',
      keyPoints: parsed.keyPoints || [],
      methodology: parsed.methodology || this.getDefaultMethodology(),
      experiments: parsed.experiments || this.getDefaultExperiments(),
      contributions: parsed.contributions || [],
      limitations: parsed.limitations || [],
      futureWork: parsed.futureWork || [],
      citations,
      relatedWork,
      reproducibility: parsed.reproducibility || this.getDefaultReproducibility(),
      recommendations: parsed.recommendations || this.getDefaultRecommendations(),
      generatedAt: new Date().toISOString()
    };
  }

  /**
   * 构建分析prompt
   */
  private buildAnalysisPrompt(
    content: string,
    mode: string,
    langPrompt: string,
    focusAreas?: string[]
  ): string {
    const focusPrompt = focusAreas
      ? `\n重点关注领域: ${focusAreas.join(', ')}`
      : '';

    const depthInstruction = mode === 'quick'
      ? '提供简洁的分析，专注于核心要点。'
      : mode === 'deep'
        ? '提供深入详细的分析，包括方法细节、实验设计、引用关系等。'
        : '提供标准深度的分析。';

    return `${langPrompt}

分析以下论文内容:

${content.substring(0, 5000)}${content.length > 5000 ? '...(内容已截断)' : ''}

${depthInstruction}
${focusPrompt}

请返回JSON格式的分析结果:
{
  "title": "论文标题",
  "authors": ["作者1", "作者2"],
  "venue": "发表期刊/会议",
  "year": "年份",
  "keywords": ["关键词1", "关键词2"],
  "abstract": "摘要",
  "summary": "整体摘要（3-5句话）",
  "keyPoints": [
    {
      "point": "关键点",
      "importance": "critical|important|supporting",
      "location": "在论文中的位置",
      "explanation": "解释"
    }
  ],
  "methodology": {
    "overview": "方法概述",
    "approach": "具体方法",
    "novelty": "创新点",
    "assumptions": ["假设条件"],
    "strengths": ["优点"],
    "weaknesses": ["缺点"]
  },
  "experiments": {
    "datasets": ["数据集"],
    "metrics": ["评估指标"],
    "baselines": ["基线方法"],
    "mainResults": "主要结果",
    "ablations": ["消融实验"],
    "analysis": "结果分析"
  },
  "contributions": [
    {
      "description": "贡献描述",
      "type": "methodological|empirical|theoretical|dataset|tool",
      "significance": "major|moderate|minor"
    }
  ],
  "limitations": [
    {
      "description": "局限性描述",
      "impact": "high|medium|low",
      "potentialSolution": "可能的解决方案"
    }
  ],
  "futureWork": ["未来工作方向"],
  "reproducibility": {
    "score": 0-100,
    "codeAvailable": true|false,
    "datasetAvailable": true|false,
    "detailsAvailable": true|false,
    "notes": "备注"
  },
  "recommendations": {
    "forResearchers": ["对研究者的建议"],
    "forPractitioners": ["对实践者的建议"],
    "furtherReading": ["推荐阅读"]
  }
}`;
  }

  /**
   * 解析分析响应
   */
  private parseAnalysisResponse(responseText: string): any {
    try {
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);
      if (jsonMatch) {
        return JSON.parse(jsonMatch[0]);
      }
    } catch (error) {
      console.error('Error parsing analysis response:', error);
    }
    return {};
  }

  /**
   * 分析引用
   */
  private async analyzeCitations(content: string): Promise<CitationAnalysis> {
    const prompt = `分析以下论文内容的引用关系，提取关键引用:

${content.substring(0, 2000)}

返回JSON格式:
{
  "keyReferences": ["关键引用论文1", "关键引用论文2"],
  "influentialCitations": ["有影响力的引用"]
}`;

    try {
      const completion = await this.zai!.chat.completions.create({
        messages: [
          { role: 'system', content: '你是一位学术引用分析专家。' },
          { role: 'user', content: prompt }
        ],
        temperature: 0.2
      });

      const responseText = completion.choices[0]?.message?.content || '{}';
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);

      if (jsonMatch) {
        return JSON.parse(jsonMatch[0]);
      }
    } catch (error) {
      console.error('Error analyzing citations:', error);
    }

    return { keyReferences: [] };
  }

  /**
   * 分析相关工作
   */
  private async analyzeRelatedWork(content: string): Promise<RelatedWork[]> {
    const prompt = `分析以下论文的相关工作，识别相关研究领域:

${content.substring(0, 2000)}

返回JSON格式:
{
  "relatedWork": [
    {
      "category": "相关领域名称",
      "papers": ["相关论文"],
      "comparison": "与本论文的对比"
    }
  ]
}`;

    try {
      const completion = await this.zai!.chat.completions.create({
        messages: [
          { role: 'system', content: '你是一位学术领域分析专家。' },
          { role: 'user', content: prompt }
        ],
        temperature: 0.2
      });

      const responseText = completion.choices[0]?.message?.content || '{}';
      const jsonMatch = responseText.match(/\{[\s\S]*\}/);

      if (jsonMatch) {
        const parsed = JSON.parse(jsonMatch[0]);
        return parsed.relatedWork || [];
      }
    } catch (error) {
      console.error('Error analyzing related work:', error);
    }

    return [];
  }

  /**
   * 比较多篇论文
   */
  async compare(urls: string[]): Promise<ComparisonResult> {
    await this.initialize();

    // 分析每篇论文
    const analyses = await Promise.all(
      urls.map(url => this.analyze({ url, mode: 'standard' }))
    );

    // 生成比较分析
    const comparisonPrompt = `比较以下论文:

${analyses.map((a, i) => `
论文${i + 1}: ${a.metadata.title}
摘要: ${a.summary}
主要贡献: ${a.contributions.map(c => c.description).join(', ')}
方法: ${a.methodology.overview}
`).join('\n')}

返回JSON格式的比较分析:
{
  "commonThemes": ["共同主题"],
  "differences": ["主要差异"],
  "methodologicalComparison": "方法学比较",
  "performanceComparison": "性能比较（如有）",
  "synthesis": "综合分析"
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位学术论文比较分析专家。' },
        { role: 'user', content: comparisonPrompt }
      ],
      temperature: 0.2
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    let comparisonData = {
      commonThemes: [],
      differences: [],
      methodologicalComparison: '',
      performanceComparison: '',
      synthesis: ''
    };

    if (jsonMatch) {
      comparisonData = JSON.parse(jsonMatch[0]);
    }

    return {
      papers: analyses.map(a => a.metadata),
      ...comparisonData
    };
  }

  /**
   * 批判性分析
   */
  async critique(options: AnalyzeOptions & { focusAreas?: string[] }): Promise<CritiqueResult> {
    const analysis = await this.analyze({ ...options, mode: 'deep' });

    const critiquePrompt = `对以下论文进行批判性分析:

标题: ${analysis.metadata.title}
摘要: ${analysis.summary}
方法: ${analysis.methodology.overview}
主要贡献: ${analysis.contributions.map(c => c.description).join(', ')}
局限性: ${analysis.limitations.map(l => l.description).join(', ')}

${options.focusAreas ? `重点关注: ${options.focusAreas.join(', ')}` : ''}

返回JSON格式:
{
  "strengths": ["优点1", "优点2"],
  "weaknesses": ["缺点1", "缺点2"],
  "gaps": ["研究空白"],
  "suggestions": ["改进建议"],
  "overallAssessment": "总体评价"
}`;

    const completion = await this.zai!.chat.completions.create({
      messages: [
        { role: 'system', content: '你是一位批判性思维专家，能够客观评价学术研究。' },
        { role: 'user', content: critiquePrompt }
      ],
      temperature: 0.3
    });

    const responseText = completion.choices[0]?.message?.content || '{}';
    const jsonMatch = responseText.match(/\{[\s\S]*\}/);

    if (jsonMatch) {
      return JSON.parse(jsonMatch[0]);
    }

    return {
      strengths: [],
      weaknesses: [],
      gaps: [],
      suggestions: [],
      overallAssessment: ''
    };
  }

  /**
   * 默认方法学分析
   */
  private getDefaultMethodology(): MethodologyAnalysis {
    return {
      overview: '',
      approach: '',
      novelty: '',
      assumptions: [],
      strengths: [],
      weaknesses: []
    };
  }

  /**
   * 默认实验分析
   */
  private getDefaultExperiments(): ExperimentAnalysis {
    return {
      datasets: [],
      metrics: [],
      baselines: [],
      mainResults: '',
      ablations: [],
      analysis: ''
    };
  }

  /**
   * 默认可复现性分析
   */
  private getDefaultReproducibility(): ReproducibilityAnalysis {
    return {
      score: 50,
      codeAvailable: false,
      datasetAvailable: false,
      detailsAvailable: false,
      notes: '无法确定'
    };
  }

  /**
   * 默认推荐
   */
  private getDefaultRecommendations(): AnalysisRecommendations {
    return {
      forResearchers: [],
      forPractitioners: [],
      furtherReading: []
    };
  }

  /**
   * 导出为Markdown
   */
  toMarkdown(analysis: PaperAnalysis): string {
    return `# ${analysis.metadata.title}

## 📋 基本信息

- **作者**: ${analysis.metadata.authors.join(', ') || '未知'}
- **年份**: ${analysis.metadata.year}
- **来源**: ${analysis.metadata.venue || '未知'}
- **关键词**: ${analysis.metadata.keywords.join(', ') || '无'}
- **链接**: ${analysis.metadata.url}

## 📖 摘要

${analysis.abstract || analysis.summary}

## 🎯 关键要点

${analysis.keyPoints.map(k => `
### ${k.point}
- **重要性**: ${k.importance}
- **说明**: ${k.explanation}
`).join('\n')}

## 🔬 方法分析

### 概述
${analysis.methodology.overview}

### 创新点
${analysis.methodology.novelty}

### 优点
${analysis.methodology.strengths.map(s => `- ${s}`).join('\n')}

### 缺点
${analysis.methodology.weaknesses.map(w => `- ${w}`).join('\n')}

## 📊 实验结果

- **数据集**: ${analysis.experiments.datasets.join(', ') || '未指定'}
- **评估指标**: ${analysis.experiments.metrics.join(', ') || '未指定'}
- **基线方法**: ${analysis.experiments.baselines.join(', ') || '未指定'}

### 主要结果
${analysis.experiments.mainResults}

## 🏆 贡献

${analysis.contributions.map(c => `
- **${c.description}** (${c.significance} - ${c.type})
`).join('\n')}

## ⚠️ 局限性

${analysis.limitations.map(l => `
- **${l.description}** (影响程度: ${l.impact})
${l.potentialSolution ? `  - 可能的解决方案: ${l.potentialSolution}` : ''}
`).join('\n')}

## 🔮 未来工作

${analysis.futureWork.map(f => `- ${f}`).join('\n')}

## 🔄 可复现性

- **评分**: ${analysis.reproducibility.score}/100
- **代码可用**: ${analysis.reproducibility.codeAvailable ? '是' : '否'}
- **数据可用**: ${analysis.reproducibility.datasetAvailable ? '是' : '否'}
- **备注**: ${analysis.reproducibility.notes}

## 💡 建议

### 对研究者
${analysis.recommendations.forResearchers.map(r => `- ${r}`).join('\n') || '暂无'}

### 对实践者
${analysis.recommendations.forPractitioners.map(r => `- ${r}`).join('\n') || '暂无'}

---
*分析时间: ${analysis.generatedAt}*
`;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);

  const urlIndex = args.indexOf('--url');
  const fileIndex = args.indexOf('--file');
  const outputIndex = args.indexOf('--output');
  const modeIndex = args.indexOf('--mode');

  const url = urlIndex > -1 ? args[urlIndex + 1] : undefined;
  const file = fileIndex > -1 ? args[fileIndex + 1] : undefined;
  const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;
  const mode = modeIndex > -1 ? args[modeIndex + 1] as any : 'standard';

  if (!url && !file) {
    console.error('Usage: analyze.ts --url <url> [--mode quick|standard|deep] [--output <file>]');
    console.error('       analyze.ts --file <path> [--mode quick|standard|deep] [--output <file>]');
    process.exit(1);
  }

  const analyzer = new PaperAnalyzer();

  analyzer.analyze({ url, file, mode }).then(analysis => {
    if (outputFile) {
      const fs = require('fs');
      fs.writeFileSync(outputFile, analyzer.toMarkdown(analysis));
      console.log(`Analysis saved to ${outputFile}`);
    } else {
      console.log(JSON.stringify(analysis, null, 2));
    }
  }).catch(console.error);
}
```

### paper-analyzer/scripts/types.ts

```typescript
/**
 * Paper Analyzer - Type Definitions
 * 论文分析器类型定义
 */

export interface AnalyzeOptions {
  url?: string;
  file?: string;
  text?: string;
  mode?: 'quick' | 'standard' | 'deep';
  depth?: 'quick' | 'standard' | 'deep';
  includeCitations?: boolean;
  includeRelatedWork?: boolean;
  focusAreas?: string[];
  language?: 'zh-CN' | 'en-US';
}

export interface PaperAnalysis {
  metadata: PaperMetadata;
  abstract: string;
  summary: string;
  keyPoints: KeyPoint[];
  methodology: MethodologyAnalysis;
  experiments: ExperimentAnalysis;
  contributions: Contribution[];
  limitations: Limitation[];
  futureWork: string[];
  citations: CitationAnalysis;
  relatedWork: RelatedWork[];
  reproducibility: ReproducibilityAnalysis;
  recommendations: AnalysisRecommendations;
  generatedAt: string;
}

export interface PaperMetadata {
  title: string;
  authors: string[];
  venue?: string;
  year: string;
  doi?: string;
  arxivId?: string;
  url: string;
  keywords: string[];
}

export interface KeyPoint {
  point: string;
  importance: 'critical' | 'important' | 'supporting';
  location: string;
  explanation: string;
}

export interface MethodologyAnalysis {
  overview: string;
  approach: string;
  novelty: string;
  assumptions: string[];
  strengths: string[];
  weaknesses: string[];
}

export interface ExperimentAnalysis {
  datasets: string[];
  metrics: string[];
  baselines: string[];
  mainResults: string;
  ablations: string[];
  analysis: string;
}

export interface Contribution {
  description: string;
  type: 'methodological' | 'empirical' | 'theoretical' | 'dataset' | 'tool';
  significance: 'major' | 'moderate' | 'minor';
}

export interface Limitation {
  description: string;
  impact: 'high' | 'medium' | 'low';
  potentialSolution?: string;
}

export interface CitationAnalysis {
  keyReferences: string[];
  citationCount?: number;
  influentialCitations?: string[];
}

export interface RelatedWork {
  category: string;
  papers: string[];
  comparison: string;
}

export interface ReproducibilityAnalysis {
  score: number;
  codeAvailable: boolean;
  datasetAvailable: boolean;
  detailsAvailable: boolean;
  notes: string;
}

export interface AnalysisRecommendations {
  forResearchers: string[];
  forPractitioners: string[];
  furtherReading: string[];
}

export interface ComparisonResult {
  papers: PaperMetadata[];
  commonThemes: string[];
  differences: string[];
  methodologicalComparison: string;
  performanceComparison: string;
  synthesis: string;
}

export interface CritiqueResult {
  strengths: string[];
  weaknesses: string[];
  gaps: string[];
  suggestions: string[];
  overallAssessment: string;
}
```

### progress-tracker/scripts/track.ts

```typescript
/**
 * Progress Tracker - Core Module
 * 进展追踪核心模块
 * 
 * 实时监控领域新动态：
 * - 关键词监控
 * - 学者追踪
 * - 会议论文追踪
 * - 生成定期报告
 */

import ZAI from 'z-ai-web-dev-sdk';
import type {
  WatchConfig,
  TrackerSettings,
  ProgressReport,
  PaperUpdate,
  TrendingTopic,
  PaperRecommendation,
  UpdateOptions,
  ReportOptions,
  TrendAnalysis
} from './types';

const DEFAULT_SETTINGS: TrackerSettings = {
  maxResultsPerWatch: 20,
  enableNotifications: false,
  reportSchedule: {
    daily: '09:00',
    weekly: 'Monday 09:00',
    monthly: '1st 09:00'
  }
};

export default class ProgressTracker {
  private zai: Awaited<ReturnType<typeof ZAI.create>> | null = null;
  private watches: WatchConfig[] = [];
  private settings: TrackerSettings = DEFAULT_SETTINGS;
  private history: Map<string, PaperUpdate[]> = new Map();

  async initialize(): Promise<void> {
    if (!this.zai) {
      this.zai = await ZAI.create();
    }
  }

  /**
   * 添加监控项
   */
  async addWatch(config: Omit<WatchConfig, 'id' | 'createdAt' | 'active'>): Promise<WatchConfig> {
    const watch: WatchConfig = {
      ...config,
      id: `watch_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`,
      active: true,
      createdAt: new Date().toISOString()
    };

    this.watches.push(watch);
    return watch;
  }

  /**
   * 批量添加监控
   */
  async addWatches(configs: Array<Omit<WatchConfig, 'id' | 'createdAt' | 'active'>>): Promise<WatchConfig[]> {
    const added: WatchConfig[] = [];
    for (const config of configs) {
      const watch = await this.addWatch(config);
      added.push(watch);
    }
    return added;
  }

  /**
   * 移除监控
   */
  removeWatch(watchId: string): boolean {
    const index = this.watches.findIndex(w => w.id === watchId);
    if (index > -1) {
      this.watches.splice(index, 1);
      return true;
    }
    return false;
  }

  /**
   * 获取所有监控
   */
  getWatches(): WatchConfig[] {
    return [...this.watches];
  }

  /**
   * 获取最新更新
   */
  async getUpdates(options: UpdateOptions = {}): Promise<PaperUpdate[]> {
    await this.initialize();

    const { since, limit = 50, watchIds } = options;
    const allUpdates: PaperUpdate[] = [];

    // 获取要检查的监控项
    const watchesToCheck = watchIds
      ? this.watches.filter(w => watchIds.includes(w.id))
      : this.watches.filter(w => w.active);

    // 并行检查每个监控项
    const results = await Promise.all(
      watchesToCheck.map(watch => this.checkWatch(watch, since))
    );

    // 合并结果
    results.forEach(updates => {
      allUpdates.push(...updates);
    });

    // 去重
    const deduped = this.deduplicateUpdates(allUpdates);

    // 排序（按日期和重要性）
    deduped.sort((a, b) => {
      if (a.importance !== b.importance) {
        const order = { high: 0, medium: 1, low: 2 };
        return order[a.importance] - order[b.importance];
      }
      return new Date(b.publishDate).getTime() - new Date(a.publishDate).getTime();
    });

    return deduped.slice(0, limit);
  }

  /**
   * 检查单个监控项
   */
  private async checkWatch(watch: WatchConfig, since?: string): Promise<PaperUpdate[]> {
    try {
      let searchQuery = '';

      switch (watch.type) {
        case 'keyword':
          searchQuery = `${watch.value} research paper`;
          break;
        case 'author':
          searchQuery = `author:${watch.value} paper`;
          break;
        case 'conference':
          searchQuery = `${watch.value} 2024 paper`;
          break;
        default:
          searchQuery = watch.value;
      }

      const results = await this.zai!.functions.invoke('web_search', {
        query: searchQuery,
        num: this.settings.maxResultsPerWatch,
        recency_days: this.getRecencyDays(watch.frequency)
      });

      const updates: PaperUpdate[] = results.map((item: any, index: number) => ({
        id: `${watch.id}_${index}`,
        title: item.name,
        authors: [],
        publishDate: item.date || new Date().toISOString().split('T')[0],
        source: item.host_name,
        url: item.url,
        abstract: item.snippet,
        keywords: [],
        matchedWatches: [watch.value],
        relevanceScore: this.calculateRelevance(item.snippet || '', watch.value),
        importance: this.assessImportance(item),
        summary: ''
      }));

      // 过滤日期
      if (since) {
        const sinceDate = new Date(since);
        return updates.filter(u => new Date(u.publishDate) >= sinceDate);
      }

      return updates;
    } catch (error) {
      console.error(`Error checking watch ${watch.id}:`, error);
      return [];
    }
  }

  /**
   * 获取时间范围（天数）
   */
  private getRecencyDays(frequency: string): number {
    switch (frequency) {
      case 'daily': return 1;
      case 'weekly': return 7;
      case 'monthly': return 30;
      default: return 7;
    }
  }

  /**
   * 计算相关性分数
   */
  private calculateRelevance(text: string, keyword: string): number {
    const lowerText = text.toLowerCase();
    const lowerKeyword = keyword.toLowerCase();

    // 简单的相关性计算
    if (lowerText.includes(lowerKeyword)) {
      return 0.8;
    }

    // 检查部分匹配
    const words = lowerKeyword.split(' ');
    const matchCount = words.filter(w => lowerText.includes(w)).length;
    return matchCount / words.length * 0.6;
  }

  /**
   * 评估重要性
   */
  private assessImportance(item: any): 'high' | 'medium' | 'low' {
    const snippet = item.snippet || '';
    const title = item.name || '';

    // 高重要性关键词
    const highKeywords = ['breakthrough', 'new state-of-the-art', 'novel', 'first'];
    if (highKeywords.some(k => 
      title.toLowerCase().includes(k) || snippet.toLowerCase().includes(k)
    )) {
      return 'high';
    }

    // 中等重要性
    const mediumKeywords = ['improve', 'enhance', 'propose', 'introduce'];
    if (mediumKeywords.some(k => 
      title.toLowerCase().includes(k) || snippet.toLowerCase().includes(k)
    )) {
      return 'medium';
    }

    return 'low';
  }

  /**
   * 去重更新
   */
  private dededuplicateUpdates(updates: PaperUpdate[]): PaperUpdate[] {
    const seen = new Map<string, PaperUpdate>();

    for (const update of updates) {
      const normalizedTitle = update.title.toLowerCase().substring(0, 50);
      if (!seen.has(normalizedTitle)) {
        seen.set(normalizedTitle, update);
      } else {
        // 合并匹配的监控项
        const existing = seen.get(normalizedTitle)!;
        existing.matchedWatches = [...new Set([...existing.matchedWatches, ...update.matchedWatches])];
        existing.relevanceScore = Math.max(existing.relevanceScore, update.relevanceScore);
      }
    }

    return Array.from(seen.values());
  }

  /**
   * 生成报告
   */
  async generateReport(options: ReportOptions): Promise<ProgressReport> {
    await this.initialize();

    const { type, includeSummaries = true, highlightImportant = true, topic } = options;

    // 确定时间范围
    const period = this.getReportPeriod(type);

    // 获取更新
    const papers = await this.getUpdates({
      since: period.start,
      limit: 100
    });

    // 如果指定了主题，过滤
    const filteredPapers = topic
      ? papers.filter(p => 
          p.title.toLowerCase().includes(topic.toLowerCase()) ||
          p.matchedWatches.some(w => w.toLowerCase().includes(topic.toLowerCase()))
        )
      : papers;

    // 识别趋势主题
    const trending = await this.identifyTrends(filteredPapers);

    // 生成推荐
    const recommendations = this.generateRecommendations(filteredPapers, highlightImportant);

    // 生成摘要
    if (includeSummaries && filteredPapers.length > 0) {
      await this.addSummaries(filteredPapers.slice(0, 10));
    }

    // 计算摘要统计
    const summary = {
      totalPapers: filteredPapers.length,
      highlightedPapers: filteredPapers.filter(p => p.importance === 'high').length,
      newKeywords: this.extractNewKeywords(filteredPapers),
      trendingTopics: trending.map(t => t.topic),
      watchStats: this.calculateWatchStats(filteredPapers)
    };

    return {
      reportType: type,
      period,
      summary,
      papers: filteredPapers.slice(0, 50),
      trending,
      recommendations,
      generatedAt: new Date().toISOString()
    };
  }

  /**
   * 获取报告时间段
   */
  private getReportPeriod(type: string): { start: string; end: string } {
    const end = new Date();
    const start = new Date();

    switch (type) {
      case 'daily':
        start.setDate(start.getDate() - 1);
        break;
      case 'weekly':
        start.setDate(start.getDate() - 7);
        break;
      case 'monthly':
        start.setMonth(start.getMonth() - 1);
        break;
    }

    return {
      start: start.toISOString().split('T')[0],
      end: end.toISOString().split('T')[0]
    };
  }

  /**
   * 识别趋势
   */
  private async identifyTrends(papers: PaperUpdate[]): Promise<TrendingTopic[]> {
    // 提取关键词
    const keywordCounts = new Map<string, number>();

    for (const paper of papers) {
      const words = paper.title.toLowerCase().split(/\s+/);
      for (const word of words) {
        if (word.length > 4) { // 忽略短词
          keywordCounts.set(word, (keywordCounts.get(word) || 0) + 1);
        }
      }
    }

    // 转换为趋势主题
    const trending: TrendingTopic[] = [];
    const sortedKeywords = [...keywordCounts.entries()]
      .sort((a, b) => b[1] - a[1])
      .slice(0, 5);

    for (const [topic, count] of sortedKeywords) {
      const relatedPapers = papers
        .filter(p => p.title.toLowerCase().includes(topic))
        .slice(0, 3)
        .map(p => p.title);

      trending.push({
        topic,
        paperCount: count,
        changePercent: 0, // 需要历史数据计算
        keyPapers: relatedPapers,
        trend: 'rising'
      });
    }

    return trending;
  }

  /**
   * 生成推荐
   */
  private generateRecommendations(papers: PaperUpdate[], highlightImportant: boolean): PaperRecommendation[] {
    const recommendations: PaperRecommendation[] = [];

    // 高重要性论文优先推荐
    const sortedPapers = highlightImportant
      ? [...papers].sort((a, b) => {
          const order = { high: 0, medium: 1, low: 2 };
          return order[a.importance] - order[b.importance];
        })
      : papers;

    for (const paper of sortedPapers.slice(0, 10)) {
      recommendations.push({
        paper,
        reason: paper.importance === 'high'
          ? '高重要性论文，可能代表重要突破'
          : paper.matchedWatches.length > 1
            ? '匹配多个监控主题'
            : '与您的关注领域相关',
        priority: paper.importance === 'high' ? 1 : paper.importance === 'medium' ? 2 : 3
      });
    }

    return recommendations;
  }

  /**
   * 添加AI摘要
   */
  private async addSummaries(papers: PaperUpdate[]): Promise<void> {
    const titles = papers.map(p => p.title).join('\n- ');

    const completion = await this.zai!.chat.completions.create({
      messages: [
        {
          role: 'system',
          content: '你是一位研究文献专家，能够为学术论文生成简洁的摘要。'
        },
        {
          role: 'user',
          content: `为以下论文生成一句话摘要（每行一个）:\n- ${titles}`
        }
      ],
      temperature: 0.3
    });

    const summaries = (completion.choices[0]?.message?.content || '').split('\n').filter(Boolean);

    papers.forEach((paper, index) => {
      if (summaries[index]) {
        paper.summary = summaries[index].replace(/^-\s*/, '');
      }
    });
  }

  /**
   * 提取新关键词
   */
  private extractNewKeywords(papers: PaperUpdate[]): string[] {
    const keywords = new Set<string>();

    for (const paper of papers) {
      // 从标题提取潜在关键词
      const words = paper.title.match(/\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b/g) || [];
      words.forEach(w => keywords.add(w));
    }

    return [...keywords].slice(0, 10);
  }

  /**
   * 计算监控统计
   */
  private calculateWatchStats(papers: PaperUpdate[]): Array<{ watchId: string; watchValue: string; matchCount: number }> {
    const stats = new Map<string, { value: string; count: number }>();

    for (const paper of papers) {
      for (const watchValue of paper.matchedWatches) {
        const existing = stats.get(watchValue);
        if (existing) {
          existing.count++;
        } else {
          stats.set(watchValue, { value: watchValue, count: 1 });
        }
      }
    }

    return [...stats.entries()].map(([watchId, data]) => ({
      watchId,
      watchValue: data.value,
      matchCount: data.count
    }));
  }

  /**
   * 分析趋势
   */
  async analyzeTrends(options: { topic: string; timeframe: 'week' | 'month' | 'quarter' }): Promise<TrendAnalysis> {
    await this.initialize();

    const { topic, timeframe } = options;

    // 搜索相关论文
    const results = await this.zai!.functions.invoke('web_search', {
      query: `${topic} research paper`,
      num: 20,
      recency_days: timeframe === 'week' ? 7 : timeframe === 'month' ? 30 : 90
    });

    const papers: PaperUpdate[] = results.map((item: any, index: number) => ({
      id: `trend_${index}`,
      title: item.name,
      authors: [],
      publishDate: item.date || '',
      source: item.host_name,
      url: item.url,
      abstract: item.snippet,
      keywords: [],
      matchedWatches: [topic],
      relevanceScore: 0.5,
      importance: 'medium'
    }));

    return {
      topic,
      timeframe,
      paperCount: papers.length,
      previousCount: 0,
      changePercent: 0,
      topPapers: papers.slice(0, 5),
      emergingKeywords: [],
      decliningKeywords: []
    };
  }

  /**
   * 导出报告为Markdown
   */
  toMarkdown(report: ProgressReport): string {
    const md = `# 📊 ${report.reportType === 'daily' ? '日报' : report.reportType === 'weekly' ? '周报' : '月报'}

**时间段**: ${report.period.start} ~ ${report.period.end}

## 📈 概览

- 总论文数: ${report.summary.totalPapers}
- 高重要性: ${report.summary.highlightedPapers}
- 趋势主题: ${report.summary.trendingTopics.slice(0, 5).join(', ')}

## 🔥 趋势主题

${report.trending.map(t => `
### ${t.topic}
- 论文数: ${t.paperCount}
- 代表论文: ${t.keyPapers.slice(0, 2).join(', ')}
`).join('\n')}

## 📚 重点论文

${report.papers.filter(p => p.importance === 'high').slice(0, 5).map(p => `
### ${p.title}
- 来源: ${p.source}
- 日期: ${p.publishDate}
- 链接: ${p.url}
${p.summary ? `- 摘要: ${p.summary}` : ''}
`).join('\n')}

## 💡 推荐

${report.recommendations.slice(0, 5).map(r => `
- **${r.paper.title}**
  - 推荐理由: ${r.reason}
  - 链接: ${r.paper.url}
`).join('\n')}

---
*生成时间: ${report.generatedAt}*
`;

    return md;
  }
}

// CLI 支持
if (import.meta.main) {
  const args = process.argv.slice(2);
  const command = args[0];

  const tracker = new ProgressTracker();

  if (command === 'add') {
    const type = args[1] as 'keyword' | 'author' | 'conference';
    const value = args[2];
    const frequencyIndex = args.indexOf('--frequency');
    const frequency = frequencyIndex > -1 ? args[frequencyIndex + 1] as any : 'daily';

    tracker.initialize().then(() => 
      tracker.addWatch({ type, value, frequency })
    ).then(watch => {
      console.log('Watch added:', watch);
    });
  } else if (command === 'report') {
    const typeIndex = args.indexOf('--type');
    const type = typeIndex > -1 ? args[typeIndex + 1] as any : 'daily';
    const outputIndex = args.indexOf('--output');
    const outputFile = outputIndex > -1 ? args[outputIndex + 1] : null;

    tracker.initialize().then(() => 
      tracker.generateReport({ type })
    ).then(report => {
      if (outputFile) {
        const fs = require('fs');
        fs.writeFileSync(outputFile, tracker.toMarkdown(report));
        console.log(`Report saved to ${outputFile}`);
      } else {
        console.log(JSON.stringify(report, null, 2));
      }
    });
  } else {
    console.error('Usage: track.ts add <type> <value> [--frequency daily|weekly|monthly]');
    console.error('       track.ts report --type daily|weekly|monthly [--output <file>]');
    process.exit(1);
  }
}
```

### progress-tracker/scripts/types.ts

```typescript
/**
 * Progress Tracker - Type Definitions
 * 进展追踪器类型定义
 */

export interface WatchConfig {
  id: string;
  type: 'keyword' | 'author' | 'conference' | 'institution';
  value: string;
  frequency: 'daily' | 'weekly' | 'monthly';
  filters?: WatchFilters;
  active: boolean;
  createdAt: string;
  lastChecked?: string;
}

export interface WatchFilters {
  minCitations?: number;
  sources?: string[];
  categories?: string[];
  yearRange?: [number, number];
}

export interface TrackerSettings {
  maxResultsPerWatch: number;
  enableNotifications: boolean;
  reportSchedule: {
    daily: string;
    weekly: string;
    monthly: string;
  };
}

export interface ProgressReport {
  reportType: 'daily' | 'weekly' | 'monthly';
  period: {
    start: string;
    end: string;
  };
  summary: ReportSummary;
  papers: PaperUpdate[];
  trending: TrendingTopic[];
  recommendations: PaperRecommendation[];
  generatedAt: string;
}

export interface ReportSummary {
  totalPapers: number;
  highlightedPapers: number;
  newKeywords: string[];
  trendingTopics: string[];
  watchStats: {
    watchId: string;
    watchValue: string;
    matchCount: number;
  }[];
}

export interface PaperUpdate {
  id: string;
  title: string;
  authors: string[];
  publishDate: string;
  source: string;
  url: string;
  abstract?: string;
  keywords: string[];
  matchedWatches: string[];
  relevanceScore: number;
  importance: 'high' | 'medium' | 'low';
  summary?: string;
  citations?: number;
}

export interface TrendingTopic {
  topic: string;
  paperCount: number;
  changePercent: number;
  keyPapers: string[];
  trend: 'rising' | 'stable' | 'declining';
}

export interface PaperRecommendation {
  paper: PaperUpdate;
  reason: string;
  priority: number;
}

export interface UpdateOptions {
  since?: string;
  limit?: number;
  watchIds?: string[];
}

export interface ReportOptions {
  type: 'daily' | 'weekly' | 'monthly';
  includeSummaries?: boolean;
  highlightImportant?: boolean;
  topic?: string;
}

export interface TrendAnalysis {
  topic: string;
  timeframe: 'week' | 'month' | 'quarter';
  paperCount: number;
  previousCount: number;
  changePercent: number;
  topPapers: PaperUpdate[];
  emergingKeywords: string[];
  decliningKeywords: string[];
}

export interface WatchHistory {
  watchId: string;
  timestamp: string;
  papersFound: number;
  papers: PaperUpdate[];
}
```

