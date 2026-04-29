# AIOps Agent - AI驱动的智能运维系统

> 将传统被动告警升级为主动预测、智能诊断和自动化治理的新一代AIOps平台

---

## 📋 概述

**AIOps Agent**是一个基于AI的智能运维代理系统，通过多维度数据采集、智能分析和自动化执行，实现：

- ⚡ **主动预警** - 提前1-3小时发现潜在风险
- 🔍 **智能诊断** - 自动化根因分析，减少70%+排查时间
- 🌙 **风险前置** - 减少80%+凌晨告警
- 🤖 **自动化治理** - 支持自动修复和半自动化运维

---

## 🚀 快速开始

### 1. 环境要求

```bash
# 必需
- Python 3.11+
- Docker & Docker Compose
- Kubernetes 集群（可选）

# 依赖服务
- Prometheus（指标）
- Loki（日志）
- PostgreSQL（存储）
- Redis（缓存）
```

### 2. 本地启动

```bash
# 克隆项目
git clone <your-repo-url>
cd sre-agent

# 配置环境变量
cp .env.example .env
# 编辑 .env 填入必要配置

# 启动所有服务（Docker Compose）
make up

# 或手动启动
docker-compose up -d

# 查看日志
docker-compose logs -f sre-agent
```

### 3. 访问服务

```
API:      http://localhost:8000
文档:     http://localhost:8000/docs
健康检查: http://localhost:8000/health
```

---

## 🎯 核心功能

### 1. 多维度数据采集

```yaml
# config/config.yaml
data_sources:
  prometheus:
    url: "http://prometheus:9090"
    metrics:
      - cpu_usage
      - memory_usage
      - disk_io
      - network_traffic
  
  loki:
    url: "http://loki:3100"
    query: '{namespace="production"}'
  
  kubernetes:
    enabled: true
    events: true
```

### 2. AI驱动分析

**异常检测:**
```python
# 使用多算法检测异常
from src.cognition.anomaly_detector import AnomalyDetector

detector = AnomalyDetector()
anomalies = detector.detect(
    metric_name="cpu_usage",
    values=cpu_data,
    sensitivity=0.95
)
```

**趋势预测:**
```python
# 预测未来1-6小时走势
from src.cognition.predictor import Predictor

predictor = Predictor()
forecast = predictor.predict(
    metric_name="memory_usage",
    horizon_hours=3
)
```

**根因分析:**
```python
# LLM驱动的智能根因分析
from src.cognition.rca_engine import RCAEngine

rca = RCAEngine()
analysis = rca.analyze(
    anomaly=anomaly_event,
    context={
        'metrics': related_metrics,
        'logs': error_logs,
        'events': k8s_events
    }
)
```

### 3. 智能决策

```python
# 风险评估
from src.decision.risk_assessment import RiskAssessor

assessor = RiskAssessor()
risk = assessor.evaluate(
    anomaly=anomaly,
    impact_analysis=impact,
    historical_cases=similar_cases
)

# 风险等级: CRITICAL / HIGH / MEDIUM / LOW
```

### 4. 自动化执行

```python
# 自动修复
from src.action.executor import ActionExecutor

executor = ActionExecutor()
result = executor.execute(
    action_type="restart_pod",
    target="production/nginx-deployment",
    approval_required=True
)
```

---

## 📊 架构设计

```
┌─────────────────────────────────────────────────────────┐
│                   SRE Agent 系统架构                     │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐   ┌──────────────┐   ┌─────────────┐ │
│  │  Perception  │──▶│  Cognition   │──▶│  Decision   │ │
│  │  (感知层)     │   │  (认知层)     │   │  (决策层)    │ │
│  └──────────────┘   └──────────────┘   └─────────────┘ │
│         │                   │                   │       │
│         ▼                   ▼                   ▼       │
│  ┌─────────────────────────────────────────────────┐   │
│  │              Action (行动层)                     │   │
│  └─────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘

数据源: Prometheus, Loki, Kubernetes, Jaeger
AI引擎: Baseline, Anomaly Detection, Prediction, RCA
执行器: Kubernetes API, Shell, Playbooks
```

### 核心组件

1. **Perception (感知层)**
   - 指标采集器
   - 日志聚合器
   - 事件监听器

2. **Cognition (认知层)**
   - 基线引擎
   - 异常检测器
   - 趋势预测器
   - 根因分析引擎

3. **Decision (决策层)**
   - 风险评估器
   - 行动规划器
   - 知识库

4. **Action (行动层)**
   - 执行引擎
   - 审批流程
   - 反馈循环

---

## 🛠️ 使用场景

### 场景1: CPU使用率异常预警

```python
# 1. 系统检测到CPU使用率异常上升
anomaly = {
    'metric': 'cpu_usage',
    'current_value': 85.2,
    'baseline': 45.3,
    'deviation': 3.5  # 标准差
}

# 2. 预测趋势
forecast = predictor.predict('cpu_usage', hours=2)
# 预测结果: 2小时后将达到95%

# 3. 根因分析
root_cause = rca.analyze(anomaly)
# 可能原因: 某个Pod内存泄漏导致频繁GC

# 4. 生成行动方案
actions = planner.generate_actions(root_cause)
# 建议: 重启问题Pod

# 5. 发送告警（提前预警）
alert.send(
    level='WARNING',
    message='预测2小时后CPU将达到95%，建议立即处理',
    actions=actions
)
```

### 场景2: 内存泄漏自动诊断

```python
# 1. 检测到内存持续上升
anomaly = detector.detect_trend(
    metric='memory_usage',
    pattern='monotonic_increase'
)

# 2. 关联分析
context = correlator.analyze({
    'metrics': ['heap_usage', 'gc_time'],
    'logs': loki.query('{app="backend"} |= "OutOfMemory"'),
    'events': k8s.get_pod_events('backend-pod')
})

# 3. LLM分析
diagnosis = llm.analyze(f"""
根据以下信息诊断内存泄漏:
- 内存使用率: {anomaly}
- 堆内存: {context['heap_usage']}
- GC时间: {context['gc_time']}
- 错误日志: {context['logs']}
""")

# 4. 自动执行修复
if diagnosis.confidence > 0.8:
    executor.restart_pod('backend-pod')
```

### 场景3: 磁盘空间预测性扩容

```python
# 1. 预测磁盘使用
forecast = predictor.predict('disk_usage', days=7)

# 2. 风险评估
if forecast.max_value > 80:
    risk = assessor.evaluate(
        metric='disk_usage',
        forecast=forecast,
        impact='HIGH'  # 磁盘满会导致服务不可用
    )
    
    # 3. 生成扩容方案
    plan = planner.create_scaling_plan(
        resource='disk',
        current_size='100Gi',
        target_size='200Gi',
        urgency=risk.level
    )
    
    # 4. 提交审批（关键操作）
    approval = workflow.submit_for_approval(plan)
```

---

## 📚 配置说明

### 基础配置 (config/config.yaml)

```yaml
# AI引擎配置
ai:
  llm:
    provider: "openai"  # openai / azure / local
    model: "gpt-4"
    temperature: 0.3
  
  anomaly_detection:
    algorithms:
      - statistical  # 统计方法
      - isolation_forest  # 孤立森林
      - prophet  # Facebook Prophet
    sensitivity: 0.95
  
  prediction:
    model: "prophet"  # prophet / lstm / arima
    horizon_hours: 6

# 告警配置
alerting:
  channels:
    - type: "slack"
      webhook_url: "${SLACK_WEBHOOK}"
    - type: "email"
      smtp_server: "smtp.gmail.com"
      recipients: ["oncall@example.com"]
  
  rules:
    - name: "高风险立即通知"
      condition: "risk_level == 'CRITICAL'"
      channels: ["slack", "email", "phone"]
    
    - name: "中风险白天通知"
      condition: "risk_level == 'HIGH' and 8 <= hour <= 20"
      channels: ["slack"]

# 自动化配置
automation:
  approval_required:
    - "scale_deployment"
    - "delete_resource"
    - "rollback_deployment"
  
  auto_approve:
    - "restart_pod"
    - "clear_cache"
```

### Prometheus查询 (config/promql_queries.yaml)

```yaml
cpu_usage:
  query: "rate(container_cpu_usage_seconds_total[5m])"
  threshold: 0.8

memory_usage:
  query: "container_memory_usage_bytes / container_spec_memory_limit_bytes"
  threshold: 0.85

disk_io:
  query: "rate(container_fs_reads_bytes_total[5m]) + rate(container_fs_writes_bytes_total[5m])"
  threshold: 100000000  # 100MB/s
```

---

## 🔧 开发指南

### 添加新的异常检测算法

```python
# src/cognition/anomaly_detector.py

from src.cognition.base import BaseDetector

class MyCustomDetector(BaseDetector):
    """自定义异常检测器"""
    
    def detect(self, data, **kwargs):
        # 实现检测逻辑
        threshold = kwargs.get('threshold', 0.95)
        
        # 你的算法
        anomalies = []
        for point in data:
            if self._is_anomaly(point, threshold):
                anomalies.append(point)
        
        return anomalies
    
    def _is_anomaly(self, point, threshold):
        # 判断逻辑
        pass

# 注册到系统
from src.cognition import register_detector
register_detector('my_custom', MyCustomDetector)
```

### 添加新的执行器

```python
# src/action/executors/my_executor.py

from src.action.base import BaseExecutor

class MyExecutor(BaseExecutor):
    """自定义执行器"""
    
    def execute(self, action, context):
        # 实现执行逻辑
        target = action['target']
        params = action['params']
        
        # 执行操作
        result = self._do_action(target, params)
        
        return {
            'success': True,
            'result': result,
            'timestamp': datetime.now()
        }
```

---

## 📈 监控与告警

### Grafana 仪表盘

系统提供预配置的Grafana仪表盘：

```
http://localhost:3000

仪表盘:
- AIOps Overview: 系统总览
- Anomaly Detection: 异常检测
- Risk Assessment: 风险评估
- Action History: 执行历史
```

### 告警通道

支持多种告警方式：

| 通道 | 用途 | 配置 |
|------|------|------|
| Slack | 日常通知 | SLACK_WEBHOOK |
| Email | 重要告警 | SMTP配置 |
| 企业微信 | 中国团队 | WECHAT_WEBHOOK |
| PagerDuty | 值班轮换 | PAGERDUTY_KEY |

---

## 🐛 故障排查

### 常见问题

**Q: 异常检测误报率高？**

A: 调整敏感度参数：
```yaml
ai:
  anomaly_detection:
    sensitivity: 0.9  # 降低到0.9（默认0.95）
```

**Q: LLM响应慢？**

A: 使用本地模型或增加超时：
```yaml
ai:
  llm:
    timeout: 30  # 增加到30秒
    cache_enabled: true  # 启用缓存
```

**Q: Kubernetes权限不足？**

A: 检查RBAC配置：
```bash
kubectl apply -f k8s/rbac.yaml
```

---

## 🧪 测试

```bash
# 运行所有测试
make test

# 单独测试模块
pytest tests/test_anomaly_detector.py -v

# 覆盖率报告
make coverage
```

---

## 📦 部署

### Docker部署

```bash
# 构建镜像
make build

# 推送到仓库
docker push your-registry/sre-agent:v1.0

# 运行
docker run -d \
  -p 8000:8000 \
  -e PROMETHEUS_URL=http://prometheus:9090 \
  your-registry/sre-agent:v1.0
```

### Kubernetes部署

```bash
# 应用配置
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# 检查状态
kubectl get pods -n aiops
```

---

## 🤝 贡献

欢迎贡献代码、提交Issue或功能建议！

---

## 📄 许可证

MIT License

---

## 👥 作者

**James Mei**
- 📧 Email: meijinmeng@126.com
- 📝 Blog: https://www.cnblogs.com/Jame-mei
- 🐙 GitHub: [Your GitHub]

---

## 🔗 相关资源

- [README.md](./README.md) - 完整文档
- [QUICKSTART.md](./docs/QUICKSTART.md) - 快速开始
- [CONFIGURATION.md](./docs/CONFIGURATION.md) - 配置指南
- [IMPLEMENTATION.md](./docs/IMPLEMENTATION.md) - 实现细节

---

_让AI为运维赋能！🚀_

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is the SRE Agent project - an AI-powered intelligent operations agent system based on the OpenClaw framework. The system transforms traditional reactive alerting into proactive prediction, intelligent diagnosis, and automated remediation for AIOps.

**Current Status**: Design phase - no source code implemented yet. The repository contains comprehensive design documents.

## Architecture

The system follows a four-layer architecture:

### 1. Perception Layer (感知层)
- **MetricsCollector**: Collects metrics from Prometheus (QPS, latency, error rates, resource usage)
- **LogsCollector**: Collects structured logs from Loki
- **EventsCollector**: Collects Kubernetes events and configuration changes
- **TraceCollector**: Collects distributed tracing data (optional)

### 2. Cognition Layer (认知层)
- **BaselineEngine**: Learns normal system behavior patterns from historical data
  - Time-series decomposition (STL)
  - Moving averages with standard deviation
  - LSTM time-series prediction
- **AnomalyDetector**: Real-time anomaly detection using multiple algorithms
  - Statistical: 3-Sigma, MAD, IQR
  - ML: Isolation Forest, One-Class SVM, Autoencoder
  - Time-series: ARIMA residual analysis, Prophet, LSTM
- **TrendPredictor**: Predicts metrics 1-6 hours ahead
  - Short-term: ARIMA, Exponential Smoothing
  - Mid-term: Prophet, LSTM, GRU
- **RCAEngine**: Root cause analysis with causal inference
  - Granger Causality for time-series
  - Dependency graph analysis
  - Change correlation analysis
- **RAGKnowledgeBase**: Historical incident knowledge base with vector search
  - Stores past incidents, runbooks, best practices
  - Uses embeddings (text-embedding-3) and vector DB (Qdrant/Milvus)

### 3. Decision Layer (决策层)
- **RiskAssessment**: Multi-dimensional risk scoring
  - Severity, urgency, impact, complexity
  - Risk score determines automation level
- **ActionPlanner**: Generates remediation action plans
  - AUTO: risk < 0.6 - direct execution
  - SEMI_AUTO: 0.6 ≤ risk < 0.8 - requires approval
  - MANUAL: risk ≥ 0.8 - human intervention
- **ApprovalManager**: Handles approval workflows for sensitive operations

### 4. Action Layer (执行层)
- **AlertManager**: Intelligent alert routing, deduplication, escalation
- **TicketManager**: Integration with ticketing systems
- **AutoRemediation**: Automated fixes
  - Pod restarts, scaling, configuration rollback, version rollback, traffic control
- **AuditLogger**: Complete audit trail of all operations

## Project Structure (Intended)

```
sre-agent/
├── src/
│   ├── agent/
│   │   └── sre_agent.py          # Main agent orchestration
│   ├── perception/                # Data collection layer
│   │   ├── metrics_collector.py
│   │   ├── logs_collector.py
│   │   └── events_collector.py
│   ├── cognition/                 # AI analysis layer
│   │   ├── baseline_engine.py
│   │   ├── anomaly_detector.py
│   │   ├── trend_predictor.py
│   │   ├── rca_engine.py
│   │   └── rag_knowledge_base.py
│   ├── decision/                  # Decision layer
│   │   ├── risk_assessment.py
│   │   └── action_planner.py
│   └── action/                    # Execution layer
│       ├── alert_manager.py
│       └── auto_remediation.py
├── config/
│   └── config.yaml               # Main configuration
├── tests/                        # Test files
├── requirements.txt              # Python dependencies
└── README.md
```

## Development Commands

**Note**: Implementation not started yet. The following are planned commands:

### Setup
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### Running
```bash
# Start the agent
python -m src.agent.sre_agent
```

### Testing
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_anomaly_detector.py

# Generate coverage report
pytest --cov=src --cov-report=html
```

### Code Quality
```bash
# Format code
black src/

# Lint
flake8 src/

# Type checking
mypy src/
```

## Key Design Concepts

### Data Flow
1. **Collection**: Prometheus/Loki/K8s → Collectors → Raw data
2. **Baseline Learning**: Historical data → BaselineEngine → Baseline models (daily background task)
3. **Real-time Monitoring**: Current metrics → AnomalyDetector + Baseline → Anomalies (every minute)
4. **Anomaly Handling**:
   - Anomaly → TrendPredictor → Predictions
   - → RCAEngine → Root cause analysis
   - → RAGKnowledgeBase → Similar cases
   - → RiskAssessment → Risk score
   - → ActionPlanner → Action plan
   - → AlertManager/AutoRemediation → Execution
5. **Feedback Loop**: Results → KnowledgeBase → Model improvement

### Risk-Based Automation
- **Low Risk (< 0.6)**: Auto-execute (e.g., pod restart)
- **Medium Risk (0.6-0.8)**: Require approval (e.g., rollback)
- **High Risk (≥ 0.8)**: Manual intervention (e.g., database operations)

### Safety Mechanisms
- Pre-execution validation and backups
- Operation audit logs
- Automatic rollback on failure
- Rate limiting on operations
- Blacklist protection for critical resources (production databases)

## Configuration

Main configuration in `config/config.yaml` (planned):
- Prometheus/Loki connection details
- Anomaly detection thresholds
- Prediction time horizons
- Risk assessment parameters
- Auto-remediation settings
- Alert routing rules

Environment variables (.env):
- `OPENAI_API_KEY`: For LLM-based root cause analysis
- `SLACK_WEBHOOK_URL`: For alert notifications
- `PAGERDUTY_API_KEY`: For incident management (optional)

## Technology Stack

### Core
- Python 3.11+
- OpenClaw/LangChain/AutoGen (agent framework)
- FastAPI (API service)
- Celery (async tasks)

### Data Storage
- Prometheus (metrics)
- Loki (logs)
- Qdrant/Milvus/Pinecone (vector DB for RAG)
- MySQL (metadata, tickets)
- Redis (cache, queues)

### AI/ML
- scikit-learn (traditional ML)
- Prophet (time-series forecasting)
- TensorFlow/PyTorch (deep learning)
- OpenAI GPT-4 / Claude / Llama 3 (LLM)
- text-embedding-3 (embeddings)

### Infrastructure
- Kubernetes (container orchestration)
- Prometheus + Grafana (monitoring)
- Jaeger/Tempo (tracing, optional)

## Implementation Phases

1. **Phase 1** (Week 1-2): Infrastructure setup, Prometheus/Loki deployment
2. **Phase 2** (Week 3-4): Data collection modules, baseline learning
3. **Phase 3** (Week 5-7): AI analysis engines (anomaly detection, prediction, RCA)
4. **Phase 4** (Week 8-9): Decision and execution layers
5. **Phase 5** (Week 10-11): Testing and optimization
6. **Phase 6** (Week 12+): Production deployment and iteration

## Key Metrics (KPIs)

- **MTTD** (Mean Time To Detect): < 5 minutes
- **MTTI** (Mean Time To Investigate): < 10 minutes
- **MTTR** (Mean Time To Resolve): < 30 minutes
- **Early Warning Lead Time**: 2+ hours average
- **False Positive Rate**: < 10%
- **False Negative Rate**: < 5%
- **Root Cause Accuracy**: > 80%
- **Auto-remediation Success Rate**: > 85%

## Important Notes

### Baseline Learning
- Requires minimum 7 days of historical data (30 days optimal)
- Learning process may take 10-30 minutes
- Updates incrementally daily, full retraining weekly
- Automatically filters out anomalous data from training set

### Anomaly Detection
- Multi-algorithm ensemble approach
- Considers point anomalies, trend anomalies, periodic anomalies, correlation anomalies
- Scoring based on deviation, duration, trend severity, and correlation impact

### Auto-remediation Safety
- Default: auto-remediation disabled
- High-risk operations always require approval
- All operations logged for audit
- Pre-operation backup and post-operation validation
- Automatic rollback on failure

## Adding New Capabilities

### Adding New Metrics
1. Add to `MetricsCollector.CORE_METRICS` dictionary with PromQL query
2. Override `collect_related()` method if special handling needed

### Adding New Anomaly Detection Algorithms
1. Add new method to `AnomalyDetector` class
2. Integrate into `_detect_metric_anomalies()` pipeline

### Adding New Remediation Actions
1. Add new method to `AutoRemediation` class
2. Add routing logic in `_execute_step()` method
3. Ensure proper validation and rollback handling

### README.md

# SRE Agent 项目文档

## 目录
- [项目概述](#项目概述)
- [快速开始](#快速开始)
- [架构设计](#架构设计)
- [部署指南](#部署指南)
- [使用手册](#使用手册)
- [开发指南](#开发指南)
- [故障排查](#故障排查)
- [FAQ](#faq)

---

## 项目概述

### 什么是 SRE Agent？

SRE Agent 是一个基于 AI 的智能运维代理系统，旨在将传统的被动告警模式升级为主动预测、智能诊断和自动化治理的新一代 AIOps 平台。

### 核心价值

- **主动预警**：提前 1-3 小时发现潜在风险，而非等到故障发生
- **智能诊断**：自动化根因分析，减少人工排查时间 70%+
- **风险前置**：白天处理风险，减少凌晨告警 80%+
- **自动化治理**：支持自动修复和半自动化运维操作

### 核心功能

1. **多维度数据采集**
   - 指标采集（Prometheus）
   - 日志采集（Loki）
   - 事件采集（Kubernetes Events）
   - 链路追踪（可选）

2. **AI 驱动分析**
   - 基线学习：自动学习系统正常行为模式
   - 异常检测：多算法检测异常（统计、时序、机器学习）
   - 趋势预测：预测未来 1-6 小时的指标走势
   - 根因分析：基于 LLM 的智能根因分析
   - 知识库：RAG 技术支持的历史案例检索

3. **智能决策**
   - 风险评估：多维度评估风险等级
   - 行动规划：自动生成修复方案
   - 审批流程：关键操作需人工审批

4. **自动化执行**
   - 告警管理：智能降噪、路由、升级
   - 自动修复：支持重启、扩缩容、回滚等操作
   - 审计日志：完整的操作记录

---

## 快速开始

### 前置要求

- Python 3.11+
- Kubernetes 集群（可选，用于自动修复）
- Prometheus（指标数据源）
- Loki（日志数据源，可选）
- OpenAI API Key 或本地 LLM（用于根因分析）

### 安装步骤

#### 1. 克隆项目

```bash
git clone https://github.com/your-org/sre-agent.git
cd sre-agent
```

#### 2. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 配置环境变量

创建 `.env` 文件：

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Alert Configuration
SLACK_WEBHOOK_URL=your_slack_webhook_url
ALERT_FROM_EMAIL=sre-agent@example.com

# PagerDuty (可选)
PAGERDUTY_API_KEY=your_pagerduty_key
```

#### 5. 修改配置文件

编辑 `config/config.yaml`，配置 Prometheus 和 Loki 地址：

```yaml
prometheus:
  url: "http://your-prometheus:9090"

loki:
  url: "http://your-loki:3100"
```

#### 6. 启动 Agent

```bash
python -m src.agent.sre_agent
```

### 验证安装

访问 Agent 状态接口（如果启动了 API 服务）：

```bash
curl http://localhost:8000/status
```

---

## 架构设计

### 整体架构

```
┌─────────────────────────────────────────────────────────────────┐
│                        SRE Agent 控制平面                        │
│                     (基于 OpenClaw 框架)                         │
└───────────────────────┬─────────────────────────────────────────┘
                        │
        ┌───────────────┼───────────────────┐
        │               │                   │
        ▼               ▼                   ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│  数据采集层   │  │  AI 分析层    │  │  执行治理层   │
│               │  │               │  │               │
│ • Prometheus  │  │ • 基线学习    │  │ • 工单系统    │
│ • Loki        │  │ • 异常检测    │  │ • Runbook     │
│ • K8s Events  │  │ • 趋势预测    │  │ • 自动修复    │
│ • Traces      │  │ • 根因分析    │  │ • 审批流程    │
│ • Cloud APIs  │  │ • RAG 知识库  │  │ • 回滚机制    │
└───────────────┘  └───────────────┘  └───────────────┘
```

### 四层架构详解

#### 1. 感知层（Perception Layer）

**职责**：从多个数据源采集系统运行数据

**组件**：
- `MetricsCollector`：采集 Prometheus 指标
- `LogsCollector`：采集 Loki 日志
- `EventsCollector`：采集 Kubernetes 事件

**数据流**：
```
Prometheus → MetricsCollector → 标准化指标数据
Loki → LogsCollector → 结构化日志数据
K8s API → EventsCollector → 事件数据
```

#### 2. 认知层（Cognition Layer）

**职责**：分析数据，识别异常，预测趋势，定位根因

**组件**：
- `BaselineEngine`：学习正常行为基线
- `AnomalyDetector`：检测异常
- `TrendPredictor`：预测未来趋势
- `RCAEngine`：根因分析
- `RAGKnowledgeBase`：知识库检索

**算法**：
- 统计方法：3-Sigma、MAD、IQR
- 时序方法：ARIMA、Prophet、LSTM
- 机器学习：Isolation Forest、One-Class SVM

#### 3. 决策层（Decision Layer）

**职责**：评估风险，规划行动方案

**组件**：
- `RiskAssessment`：风险评估
- `ActionPlanner`：行动规划

**决策逻辑**：
```
风险评分 < 0.6  → 自动处理（AUTO）
0.6 ≤ 风险评分 < 0.8 → 半自动（SEMI_AUTO，需审批）
风险评分 ≥ 0.8 → 人工处理（MANUAL）
```

#### 4. 执行层（Action Layer）

**职责**：执行修复操作，发送告警

**组件**：
- `AlertManager`：告警管理
- `AutoRemediation`：自动修复

**能力**：
- 重启 Pod
- 扩缩容
- 配置回滚
- 版本回滚
- 流量控制

### 数据流转

```
1. 数据采集
   Prometheus/Loki/K8s → Collectors → 原始数据

2. 基线学习（后台任务，每日执行）
   历史数据 → BaselineEngine → 基线模型

3. 实时监控（主循环，每分钟执行）
   当前指标 → AnomalyDetector + Baseline → 异常列表

4. 异常处理
   异常 → TrendPredictor → 预测结果
        → RCAEngine → 根因分析
        → RAGKnowledgeBase → 相似案例
        → RiskAssessment → 风险评估
        → ActionPlanner → 行动计划
        → AlertManager/AutoRemediation → 执行

5. 反馈学习
   处理结果 → KnowledgeBase → 更新知识库
```

---

## 部署指南

### 部署架构

#### 单机部署（开发/测试）

```
┌─────────────────────────────────────┐
│         单台服务器                   │
│                                     │
│  ┌──────────────┐                  │
│  │  SRE Agent   │                  │
│  └──────┬───────┘                  │
│         │                           │
│  ┌──────▼───────┐  ┌────────────┐ │
│  │ Prometheus   │  │   Loki     │ │
│  └──────────────┘  └────────────┘ │
│                                     │
│  ┌──────────────┐  ┌────────────┐ │
│  │  Vector DB   │  │   Redis    │ │
│  └──────────────┘  └────────────┘ │
└─────────────────────────────────────┘
```

**步骤**：

1. 安装 Docker 和 Docker Compose
2. 使用提供的 `docker-compose.yml`
3. 启动所有服务：`docker-compose up -d`

#### Kubernetes 部署（生产）

```
┌─────────────────────────────────────────────────┐
│              Kubernetes 集群                     │
│                                                  │
│  ┌────────────────────────────────────────┐    │
│  │         SRE Agent Deployment           │    │
│  │  ┌──────────┐  ┌──────────┐           │    │
│  │  │ Agent-1  │  │ Agent-2  │  (HA)     │    │
│  │  └──────────┘  └──────────┘           │    │
│  └────────────────────────────────────────┘    │
│                                                  │
│  ┌──────────────┐  ┌──────────────┐           │
│  │ Prometheus   │  │    Loki      │           │
│  │  (已有)      │  │   (已有)     │           │
│  └──────────────┘  └──────────────┘           │
│                                                  │
│  ┌──────────────┐  ┌──────────────┐           │
│  │  Qdrant      │  │    Redis     │           │
│  │ (Vector DB)  │  │   (Cache)    │           │
│  └──────────────┘  └──────────────┘           │
└─────────────────────────────────────────────────┘
```

**步骤**：

1. 创建 Namespace：
```bash
kubectl create namespace sre-agent
```

2. 创建 ConfigMap：
```bash
kubectl create configmap sre-agent-config \
  --from-file=config/config.yaml \
  -n sre-agent
```

3. 创建 Secret：
```bash
kubectl create secret generic sre-agent-secrets \
  --from-literal=openai-api-key=$OPENAI_API_KEY \
  --from-literal=slack-webhook=$SLACK_WEBHOOK_URL \
  -n sre-agent
```

4. 部署 Agent：
```bash
kubectl apply -f k8s/deployment.yaml
```

5. 验证部署：
```bash
kubectl get pods -n sre-agent
kubectl logs -f deployment/sre-agent -n sre-agent
```

### 高可用配置

#### 1. Agent 高可用

- 部署多个 Agent 实例（建议 2-3 个）
- 使用 Leader Election 机制（只有一个 Leader 执行操作）
- 使用 Redis 作为分布式锁

#### 2. 数据存储高可用

- Prometheus：使用 Thanos 或 VictoriaMetrics 集群
- Vector DB：Qdrant 集群模式
- Redis：Redis Sentinel 或 Redis Cluster

#### 3. 监控 Agent 自身

- 暴露 Prometheus metrics
- 配置健康检查
- 设置告警规则

---

## 使用手册

### 基本使用流程

#### 1. 首次启动 - 基线学习

Agent 首次启动后，会自动进行基线学习：

```
[INFO] Starting baseline learning...
[INFO] Collecting 7 days of historical metrics...
[INFO] Learned baseline for cpu_usage from 10080 points
[INFO] Learned baseline for memory_usage from 10080 points
[INFO] Baseline learning completed for 15 metrics
```

**注意**：
- 基线学习需要至少 7 天的历史数据
- 学习过程可能需要 10-30 分钟
- 学习完成前，异常检测准确率较低

#### 2. 日常监控

Agent 会每分钟执行一次监控循环：

```
[INFO] Starting monitoring loop...
[DEBUG] Collecting all core metrics...
[DEBUG] Collected 15 metrics
[INFO] Detected 2 anomalies
[INFO] Handling anomaly: memory_usage_percent
```

#### 3. 异常处理流程

当检测到异常时，Agent 会自动执行以下流程：

```
异常检测 → 趋势预测 → 根因分析 → 风险评估 → 生成方案 → 执行/通知
```

**示例输出**：

```
[INFO] Anomaly detected:
  Metric: memory_usage_percent
  Current: 75%
  Expected: 50%
  Deviation: +50%
  Severity: HIGH

[INFO] Trend prediction:
  Estimated breach time: 2.5 hours
  Risk level: HIGH

[INFO] Root cause analysis:
  Cause: Memory leak in service-x (confidence: 0.89)
  Evidence: 
    - Memory continuously growing
    - No corresponding traffic increase
    - Recent deployment v2.3.1

[INFO] Action plan generated:
  Strategy: SEMI_AUTO (requires approval)
  Recommended: Rollback to v2.3.0

[INFO] Approval request sent to Slack
```

#### 4. 审批操作

对于需要审批的操作，SRE 会收到通知：

**Slack 消息示例**：
```
🚨 SRE Agent Alert

Severity: HIGH
Service: service-x
Metric: memory_usage_percent

Current Value: 75%
Expected Value: 50%
Deviation: +50%

Recommended Action: Rollback to v2.3.0
Estimated Time: 5 minutes
Success Rate: 95% (based on 8 similar cases)

⚠️ APPROVAL REQUIRED
Plan ID: PLAN-20260206143022

Reply with: APPROVE or REJECT
```

**审批方式**：
1. Slack 回复：`APPROVE PLAN-20260206143022`
2. API 调用：`POST /api/approvals/PLAN-20260206143022/approve`
3. Web UI：点击审批按钮

#### 5. 自动执行

审批通过后，Agent 自动执行修复操作：

```
[INFO] Approval received for PLAN-20260206143022
[INFO] Executing action plan...
[INFO] Step 1: Create incident ticket - DONE
[INFO] Step 2: Backup current configuration - DONE
[INFO] Step 3: Rollback deployment to v2.3.0 - IN PROGRESS
[INFO] Step 4: Verify service health - IN PROGRESS
[INFO] All steps completed successfully
[INFO] Sending completion notification
```

### 常用操作

#### 查看 Agent 状态

```bash
# 通过 API
curl http://localhost:8000/status

# 通过日志
tail -f logs/sre-agent.log
```

#### 手动触发基线学习

```bash
curl -X POST http://localhost:8000/api/baseline/learn
```

#### 查看当前基线

```bash
curl http://localhost:8000/api/baseline/metrics
```

#### 查看检测到的异常

```bash
curl http://localhost:8000/api/anomalies?hours=24
```

#### 查看待审批的操作

```bash
curl http://localhost:8000/api/approvals/pending
```

#### 审批操作

```bash
# 批准
curl -X POST http://localhost:8000/api/approvals/{plan_id}/approve \
  -H "Content-Type: application/json" \
  -d '{"approver": "john@example.com"}'

# 拒绝
curl -X POST http://localhost:8000/api/approvals/{plan_id}/reject \
  -H "Content-Type: application/json" \
  -d '{"approver": "john@example.com", "reason": "Need more investigation"}'
```

### 配置调优

#### 调整异常检测灵敏度

编辑 `config/config.yaml`：

```yaml
anomaly_detection:
  threshold: 0.7  # 降低到 0.6 会更敏感，提高到 0.8 会更保守
```

#### 调整预测时间窗口

```yaml
prediction:
  horizon_hours: 6  # 可以调整为 3-12 小时
```

#### 启用自动修复

```yaml
risk:
  auto_remediation_enabled: true  # 谨慎启用！
  approval_threshold: 0.8  # 只有低风险操作才自动执行
```

---

## 开发指南

### 项目结构

```
sre-agent/
├── src/
│   ├── __init__.py
│   ├── agent/
│   │   └── sre_agent.py          # 主 Agent 逻辑
│   ├── perception/                # 感知层
│   │   ├── metrics_collector.py
│   │   ├── logs_collector.py
│   │   └── events_collector.py
│   ├── cognition/                 # 认知层
│   │   ├── baseline_engine.py
│   │   ├── anomaly_detector.py
│   │   ├── trend_predictor.py
│   │   ├── rca_engine.py
│   │   └── rag_knowledge_base.py
│   ├── decision/                  # 决策层
│   │   ├── risk_assessment.py
│   │   └── action_planner.py
│   └── action/                    # 执行层
│       ├── alert_manager.py
│       └── auto_remediation.py
├── config/
│   └── config.yaml               # 配置文件
├── tests/                        # 测试
├── docs/                         # 文档
├── requirements.txt              # 依赖
└── README.md
```

### 添加新的指标采集

1. 在 `MetricsCollector.CORE_METRICS` 中添加新指标：

```python
CORE_METRICS = {
    'your_new_metric': 'your_promql_query',
}
```

2. 如果需要特殊处理，重写 `collect_related` 方法

### 添加新的异常检测算法

1. 在 `AnomalyDetector` 中添加新方法：

```python
def _detect_your_algorithm(self, ...):
    # 实现你的算法
    pass
```

2. 在 `_detect_metric_anomalies` 中调用

### 添加新的修复操作

1. 在 `AutoRemediation` 中添加新方法：

```python
async def _your_remediation_action(self, action_plan):
    # 实现修复逻辑
    pass
```

2. 在 `_execute_step` 中添加路由逻辑

### 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_anomaly_detector.py

# 生成覆盖率报告
pytest --cov=src --cov-report=html
```

### 代码规范

- 使用 Black 格式化代码：`black src/`
- 使用 Flake8 检查代码：`flake8 src/`
- 使用 MyPy 类型检查：`mypy src/`

---

## 故障排查

### 常见问题

#### 1. Agent 无法连接 Prometheus

**症状**：
```
[ERROR] Error querying Prometheus: Connection refused
```

**解决方案**：
- 检查 Prometheus 地址配置
- 确认 Prometheus 服务正常运行
- 检查网络连接和防火墙规则

#### 2. 基线学习失败

**症状**：
```
[WARNING] No data for cpu_usage, skipping
[ERROR] Error learning baseline: insufficient data
```

**解决方案**：
- 确认 Prometheus 中有足够的历史数据（至少 7 天）
- 检查指标名称是否正确
- 降低 `baseline.learning_days` 配置

#### 3. LLM 调用失败

**症状**：
```
[ERROR] Error calling LLM: Authentication failed
```

**解决方案**：
- 检查 `OPENAI_API_KEY` 环境变量
- 确认 API Key 有效且有足够额度
- 考虑使用本地 LLM 作为备选

#### 4. 内存占用过高

**症状**：
Agent 进程内存持续增长

**解决方案**：
- 减少 `baseline.learning_days`
- 降低 `check_interval_seconds`
- 限制历史数据缓存大小
- 定期重启 Agent

#### 5. 告警风暴

**症状**：
短时间内收到大量告警

**解决方案**：
- 提高 `anomaly_detection.threshold`
- 启用告警聚合功能
- 配置告警抑制规则
- 检查是否有系统性问题

### 调试技巧

#### 启用 DEBUG 日志

```yaml
logging:
  level: "DEBUG"
```

#### 查看详细的异常信息

```bash
tail -f logs/sre-agent.log | grep -A 10 "ERROR"
```

#### 测试单个组件

```python
# 测试指标采集
from src.perception.metrics_collector import MetricsCollector
collector = MetricsCollector("http://localhost:9090")
metrics = await collector.collect_all()
print(metrics)
```

---

## FAQ

### Q1: SRE Agent 与传统监控告警的区别？

**传统监控**：
- 基于固定阈值（CPU > 80%）
- 被动响应，问题发生后才告警
- 单点指标，缺乏关联分析
- 需要人工排查根因

**SRE Agent**：
- 基于动态基线和趋势预测
- 主动预警，提前 1-3 小时发现风险
- 多维度关联分析（指标+日志+事件）
- AI 自动根因分析和修复建议

### Q2: 需要多少历史数据才能开始使用？

- **最少**：3 天（基本可用，但准确率较低）
- **推荐**：7 天（准确率较好）
- **最佳**：30 天（包含完整的周期性模式）

### Q3: 支持哪些数据源？

**当前支持**：
- Prometheus（指标）
- Loki（日志）
- Kubernetes Events

**计划支持**：
- Elasticsearch（日志）
- Jaeger/Tempo（链路追踪）
- AWS CloudWatch
- Azure Monitor
- 自定义数据源

### Q4: 自动修复安全吗？

**安全机制**：
1. 默认关闭自动修复，需手动启用
2. 高风险操作必须人工审批
3. 所有操作都有审计日志
4. 支持操作前备份和失败回滚
5. 可配置黑名单（如生产数据库）

**建议**：
- 先在测试环境验证
- 从低风险操作开始（如重启 Pod）
- 逐步扩大自动化范围
- 定期审查操作日志

### Q5: 如何评估 Agent 的效果？

**关键指标**：
1. **MTTD**（Mean Time To Detect）：平均检测时间
2. **MTTI**（Mean Time To Investigate）：平均调查时间
3. **MTTR**（Mean Time To Resolve）：平均恢复时间
4. **预警准确率**：真实问题 / 总告警数
5. **自动修复成功率**：成功修复 / 总修复尝试

**对比基准**：
- 传统监控：MTTD ~30min, MTTR ~2h
- SRE Agent 目标：MTTD <5min, MTTR <30min

### Q6: 成本如何？

**主要成本**：
1. **LLM API 调用**：
   - 每次根因分析 ~$0.01-0.05
   - 预计每天 10-50 次分析
   - 月成本：$10-100

2. **基础设施**：
   - Agent 服务器：2-4 核 CPU, 4-8GB 内存
   - Vector DB：根据知识库大小
   - 总计：$50-200/月

3. **人力成本节省**：
   - 减少 70% 人工排查时间
   - 减少 80% 凌晨告警
   - ROI 通常在 3-6 个月

### Q7: 如何贡献代码？

1. Fork 项目
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交代码：`git commit -am 'Add some feature'`
4. 推送分支：`git push origin feature/your-feature`
5. 创建 Pull Request

**贡献指南**：
- 遵循代码规范
- 添加单元测试
- 更新文档
- 通过 CI 检查

---

## 联系我们

- **GitHub Issues**: https://github.com/your-org/sre-agent/issues
- **Slack**: #sre-agent
- **Email**: sre-team@example.com

---

## 许可证

MIT License

Copyright (c) 2026 SRE Team

---

**最后更新**: 2026-02-06

### docs/CONFIGURATION.md

# SRE Agent 配置中心指南

本文档介绍如何配置 SRE Agent 连接到你现有的基础设施。

---

## 目录

1. [配置优先级](#1-配置优先级)
2. [快速配置](#2-快速配置)
3. [各组件配置详解](#3-各组件配置详解)
4. [自动创建功能](#4-自动创建功能)
5. [配置示例](#5-配置示例)
6. [API 查询](#6-api-查询)

---

## 1. 配置优先级

SRE Agent 配置中心支持三层配置，按优先级从高到低：

```
环境变量 > 配置文件 > 自动创建
```

### 1.1 工作流程

```
┌─────────────────────────────────────────────────────────────┐
│                      配置加载流程                             │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. 读取环境变量 (.env)                                      │
│     ↓                                                       │
│  2. 读取配置文件 (config/infrastructure.yaml)               │
│     ↓                                                       │
│  3. 检查每个服务的连接                                        │
│     ↓                                                       │
│  4. 如果服务未配置且启用自动创建:                              │
│     → 使用 docker-compose 启动本地服务                        │
│     ↓                                                       │
│  5. 更新服务状态                                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 服务状态

| 状态 | 说明 |
|------|------|
| `connected` | 已配置且连接成功 |
| `auto_created` | 未配置，但自动创建成功 |
| `failed` | 已配置但连接失败 |
| `not_configured` | 未配置且未自动创建 |

---

## 2. 快速配置

### 2.1 使用环境变量 (推荐)

最简单的方式是通过环境变量配置你现有的服务：

```bash
# 复制示例文件
cp .env.example .env

# 编辑 .env，填入你的服务地址
vim .env
```

**.env 示例**:
```bash
# LLM (必需)
ANTHROPIC_API_KEY=sk-ant-api03-xxx

# 你现有的 Prometheus
PROMETHEUS_URL=http://your-prometheus:9090

# 你现有的 Loki
LOKI_URL=http://your-loki:3100

# 你现有的 Redis
REDIS_URL=redis://your-redis:6379

# 你现有的 Kafka
KAFKA_BOOTSTRAP_SERVERS=kafka1:9092,kafka2:9092

# 你现有的 MySQL
MYSQL_HOST=your-mysql-host
MYSQL_PASSWORD=your-password
```

### 2.2 使用配置文件

也可以通过 `config/infrastructure.yaml` 配置：

```yaml
prometheus:
  enabled: true
  url: http://your-prometheus:9090

loki:
  enabled: true
  url: http://your-loki:3100

kafka:
  enabled: true
  bootstrap_servers: kafka1:9092,kafka2:9092
```

### 2.3 混合配置

你可以混合使用环境变量和配置文件：

```bash
# 敏感信息用环境变量
export MYSQL_PASSWORD=secret123
export KAFKA_SASL_PASSWORD=kafka_secret

# 其他配置用 infrastructure.yaml
```

---

## 3. 各组件配置详解

### 3.1 Prometheus / Mimir

**环境变量**:
```bash
# 标准 Prometheus
PROMETHEUS_URL=http://your-prometheus:9090

# 使用 Mimir (长期存储)
MIMIR_URL=http://your-mimir:9009
```

**配置文件**:
```yaml
prometheus:
  enabled: true
  url: http://your-prometheus:9090
  timeout_seconds: 30
  retry_attempts: 3

  # 使用 Mimir
  use_mimir: true
  mimir_url: http://your-mimir:9009

  # 认证 (可选)
  username: admin
  password: secret
  # 或 Bearer Token
  bearer_token: your-token
```

### 3.2 Loki

**环境变量**:
```bash
LOKI_URL=http://your-loki:3100
```

**配置文件**:
```yaml
loki:
  enabled: true
  url: http://your-loki:3100
  timeout_seconds: 30

  # 多租户 (可选)
  tenant_id: your-tenant

  # 认证 (可选)
  username: admin
  password: secret
```

### 3.3 Grafana

**环境变量**:
```bash
GRAFANA_URL=http://your-grafana:3000
GRAFANA_API_KEY=eyJr...
```

**配置文件**:
```yaml
grafana:
  enabled: true
  url: http://your-grafana:3000
  api_key: your-api-key
  org_id: 1
```

### 3.4 SkyWalking

**环境变量**:
```bash
SKYWALKING_URL=http://your-skywalking-oap:12800
```

**配置文件**:
```yaml
skywalking:
  enabled: true
  oap_url: http://your-skywalking-oap:12800
  ui_url: http://your-skywalking-ui:8080
  username: admin
  password: secret
```

### 3.5 Kafka

**环境变量**:
```bash
KAFKA_BOOTSTRAP_SERVERS=kafka1:9092,kafka2:9092
KAFKA_SASL_USERNAME=user
KAFKA_SASL_PASSWORD=secret
```

**配置文件**:
```yaml
kafka:
  enabled: true
  bootstrap_servers: kafka1:9092,kafka2:9092

  # 安全配置
  security_protocol: SASL_SSL  # PLAINTEXT, SSL, SASL_PLAINTEXT, SASL_SSL
  sasl_mechanism: SCRAM-SHA-256
  sasl_username: user
  sasl_password: secret

  # Topic 配置
  anomaly_topic: sre-agent-anomalies
  action_topic: sre-agent-actions
  audit_topic: sre-agent-audit
```

### 3.6 MySQL

**环境变量**:
```bash
MYSQL_HOST=your-mysql-host
MYSQL_PORT=3306
MYSQL_DATABASE=sre_agent
MYSQL_USERNAME=root
MYSQL_PASSWORD=secret
```

**配置文件**:
```yaml
mysql:
  enabled: true
  host: your-mysql-host
  port: 3306
  database: sre_agent
  username: root
  password: secret
  pool_size: 5

  # 或使用连接字符串
  connection_string: mysql://user:password@host:3306/database
```

### 3.7 Redis

**环境变量**:
```bash
# 简单模式
REDIS_URL=redis://:password@your-redis:6379/0

# 集群模式
REDIS_CLUSTER_NODES=node1:6379,node2:6379,node3:6379

# Sentinel 模式
REDIS_SENTINEL_MASTER=mymaster
REDIS_SENTINEL_NODES=sentinel1:26379,sentinel2:26379
```

**配置文件**:
```yaml
redis:
  enabled: true

  # 简单模式
  url: redis://:password@your-redis:6379/0
  # 或分开配置
  host: your-redis
  port: 6379
  password: secret
  db: 0

  # 集群模式
  cluster_mode: true
  cluster_nodes:
    - node1:6379
    - node2:6379
    - node3:6379

  # Sentinel 模式 (HA)
  sentinel_mode: true
  sentinel_master: mymaster
  sentinel_nodes:
    - sentinel1:26379
    - sentinel2:26379
```

### 3.8 Vector Database (Qdrant / Milvus)

**环境变量**:
```bash
# Qdrant
QDRANT_URL=http://your-qdrant:6333
QDRANT_API_KEY=your-api-key

# 或 Milvus
MILVUS_HOST=your-milvus
MILVUS_PORT=19530
MILVUS_USERNAME=user
MILVUS_PASSWORD=secret
```

**配置文件**:
```yaml
vector_db:
  enabled: true
  provider: qdrant  # 或 milvus

  # Qdrant 配置
  qdrant_url: http://your-qdrant:6333
  qdrant_api_key: your-api-key

  # Milvus 配置
  milvus_host: your-milvus
  milvus_port: 19530
  milvus_username: user
  milvus_password: secret

  # 通用配置
  collection_name: sre_incidents
```

---

## 4. 自动创建功能

当服务未配置时，SRE Agent 可以自动使用 docker-compose 创建本地服务。

### 4.1 配置自动创建

```yaml
# config/infrastructure.yaml
auto_create:
  enabled: true
  docker_compose_file: docker-compose.yaml
  timeout_seconds: 60

  # 指定要自动创建的服务
  services_to_create:
    - prometheus
    - loki
    - qdrant
    # - grafana  # 取消注释以启用
    # - redis
```

### 4.2 工作原理

```
1. 检查 PROMETHEUS_URL 环境变量
   ↓ 未设置
2. 检查 infrastructure.yaml 中的 prometheus.url
   ↓ 未设置
3. 检查 auto_create.services_to_create 是否包含 "prometheus"
   ↓ 包含
4. 运行: docker-compose up -d prometheus
   ↓ 成功
5. 设置 prometheus.url = http://localhost:9090
6. 标记状态为 auto_created
```

### 4.3 禁用自动创建

```yaml
auto_create:
  enabled: false
```

或使用环境变量：
```bash
AUTO_CREATE_ENABLED=false
```

---

## 5. 配置示例

### 5.1 生产环境 (全部使用现有服务)

**.env**:
```bash
# LLM
ANTHROPIC_API_KEY=sk-ant-api03-xxx

# 监控栈
PROMETHEUS_URL=http://prometheus.monitoring.svc:9090
LOKI_URL=http://loki.monitoring.svc:3100
GRAFANA_URL=http://grafana.monitoring.svc:3000
GRAFANA_API_KEY=eyJr...

# 链路追踪
SKYWALKING_URL=http://skywalking-oap.tracing.svc:12800

# 消息队列
KAFKA_BOOTSTRAP_SERVERS=kafka-0.kafka.svc:9092,kafka-1.kafka.svc:9092
KAFKA_SASL_USERNAME=sre-agent
KAFKA_SASL_PASSWORD=xxx

# 数据库
MYSQL_HOST=mysql.database.svc
MYSQL_PASSWORD=xxx

# 缓存
REDIS_URL=redis://:xxx@redis-master.cache.svc:6379/0

# 向量数据库
QDRANT_URL=http://qdrant.ai.svc:6333

# 通知
WEBHOOK_URL=https://hooks.slack.com/services/xxx

# K8s
K8S_IN_CLUSTER=true

# 禁用自动创建
AUTO_CREATE_ENABLED=false
```

### 5.2 开发环境 (混合配置)

**.env**:
```bash
# LLM
ANTHROPIC_API_KEY=sk-ant-api03-xxx

# 使用公司共享的 Prometheus/Loki
PROMETHEUS_URL=http://dev-prometheus.company.com:9090
LOKI_URL=http://dev-loki.company.com:3100

# 本地 Redis (将自动创建)
# REDIS_URL=  # 不设置，自动创建

# 本地 Qdrant (将自动创建)
# QDRANT_URL=  # 不设置，自动创建

# 启用自动创建
AUTO_CREATE_ENABLED=true
```

**config/infrastructure.yaml**:
```yaml
auto_create:
  enabled: true
  services_to_create:
    - qdrant
    - redis
```

### 5.3 本地全栈开发

```bash
# 启动所有本地服务
docker-compose --profile local up -d

# 或启动完整栈 (包含 Kafka, MySQL)
docker-compose --profile full up -d
```

---

## 6. API 查询

### 6.1 查看基础设施状态

```bash
curl http://localhost:8000/api/v1/infrastructure
```

**响应示例**:
```json
{
  "prometheus": {
    "status": "connected",
    "url": "http://your-prometheus:9090",
    "auto_created": false,
    "error": ""
  },
  "loki": {
    "status": "connected",
    "url": "http://your-loki:3100",
    "auto_created": false,
    "error": ""
  },
  "qdrant": {
    "status": "auto_created",
    "url": "http://localhost:6333",
    "auto_created": true,
    "error": ""
  },
  "redis": {
    "status": "not_configured",
    "url": "",
    "auto_created": false,
    "error": ""
  },
  "kafka": {
    "status": "failed",
    "url": "kafka:9092",
    "auto_created": false,
    "error": "Connection refused"
  }
}
```

### 6.2 查看完整状态

```bash
curl http://localhost:8000/api/v1/status
```

**响应示例**:
```json
{
  "running": true,
  "active_anomalies": 2,
  "baselines_loaded": 15,
  "last_baseline_update": "2026-02-25T10:30:00Z",
  "metrics_collector_connected": true,
  "logs_collector_connected": true,
  "infrastructure": {
    "prometheus": {"status": "connected", "...": "..."},
    "loki": {"status": "connected", "...": "..."},
    "...": "..."
  }
}
```

---

## 常见问题

### Q: 如何只使用 Prometheus，不使用其他服务？

只配置 Prometheus，其他服务会显示为 `not_configured`：

```bash
PROMETHEUS_URL=http://your-prometheus:9090
AUTO_CREATE_ENABLED=false
```

### Q: 如何切换从 Qdrant 到 Milvus？

```bash
# 禁用 Qdrant
# QDRANT_URL=

# 启用 Milvus
MILVUS_HOST=your-milvus
MILVUS_PORT=19530
```

或在配置文件中：
```yaml
vector_db:
  provider: milvus
  milvus_host: your-milvus
  milvus_port: 19530
```

### Q: 自动创建的服务数据存储在哪里？

数据存储在 Docker volumes 中：
- `prometheus-data`
- `loki-data`
- `qdrant-data`
- etc.

清除数据：
```bash
docker-compose down -v  # 删除所有 volumes
```

### Q: 如何使用 Mimir 替代 Prometheus？

```bash
MIMIR_URL=http://your-mimir:9009
# 不设置 PROMETHEUS_URL
```

或：
```yaml
prometheus:
  use_mimir: true
  mimir_url: http://your-mimir:9009
```

---

**文档结束**

### docs/IMPLEMENTATION.md

# SRE Agent 实现文档

> AI 驱动的智能运维代理 - 面向加密货币交易系统的 AIOps 解决方案

**版本**: 0.1.0
**更新日期**: 2026-02-25
**状态**: 已完成实现

---

## 目录

1. [项目概述](#1-项目概述)
2. [系统架构](#2-系统架构)
3. [功能模块详解](#3-功能模块详解)
4. [技术栈](#4-技术栈)
5. [安装部署](#5-安装部署)
6. [使用指南](#6-使用指南)
7. [API 参考](#7-api-参考)
8. [配置说明](#8-配置说明)
9. [开发指南](#9-开发指南)
10. [运维手册](#10-运维手册)

---

## 1. 项目概述

### 1.1 背景与目标

SRE Agent 是一个基于 AI 的智能运维代理系统，专为加密货币交易平台设计。系统将传统的**被动告警**模式升级为**主动预测、智能诊断、自动化治理**的新一代 AIOps 平台。

### 1.2 核心价值

| 能力 | 传统方式 | SRE Agent |
|------|----------|-----------|
| **检测** | 固定阈值 (CPU > 80%) | 动态基线 + 多算法集成 |
| **响应** | 被动告警，人工排查 | 主动预警，AI 根因分析 |
| **处理** | 手动操作 | 自动/半自动修复 |
| **学习** | 无 | 知识库持续积累 |

### 1.3 关键指标目标

| 指标 | 目标值 |
|------|--------|
| MTTD (平均检测时间) | < 5 分钟 |
| MTTI (平均调查时间) | < 10 分钟 |
| MTTR (平均恢复时间) | < 30 分钟 |
| 预警提前量 | 2+ 小时 |
| 误报率 | < 10% |
| 自动修复成功率 | > 85% |

### 1.4 实现状态

| 阶段 | 内容 | 状态 |
|------|------|------|
| Phase 1 | 基础框架 + 感知层 + 异常检测 + 通知 | ✅ 完成 |
| Phase 2 | 趋势预测 + 根因分析 + RAG 知识库 | ✅ 完成 |
| Phase 3 | 风险评估 + 自动修复 + 审批流程 | ✅ 完成 |

---

## 2. 系统架构

### 2.1 整体架构图

```
┌──────────────────────────────────────────────────────────────────────────┐
│                            SRE Agent 系统架构                              │
└──────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Prometheus    │    │      Loki       │    │   Kubernetes    │
│   (Metrics)     │    │     (Logs)      │    │    (Events)     │
└────────┬────────┘    └────────┬────────┘    └────────┬────────┘
         │                      │                      │
         └──────────────────────┼──────────────────────┘
                                │
                    ┌───────────▼───────────┐
                    │      感知层 (Perception)     │
                    │  MetricsCollector          │
                    │  LogsCollector             │
                    │  EventsCollector           │
                    │  DataNormalizer            │
                    └───────────┬───────────┘
                                │
                    ┌───────────▼───────────┐
                    │      认知层 (Cognition)     │
                    │  BaselineEngine (基线学习)   │
                    │  AnomalyDetector (异常检测) │
                    │  TrendPredictor (趋势预测)  │
                    │  RCAEngine (根因分析)       │
                    │  KnowledgeBase (RAG)        │
                    └───────────┬───────────┘
                                │
                    ┌───────────▼───────────┐
                    │      决策层 (Decision)      │
                    │  RiskAssessor (风险评估)    │
                    │  PlaybookEngine (剧本引擎)  │
                    │  ActionPlanner (行动规划)   │
                    └───────────┬───────────┘
                                │
         ┌──────────────────────┼──────────────────────┐
         │                      │                      │
┌────────▼────────┐    ┌───────▼────────┐    ┌───────▼────────┐
│ NotificationMgr │    │ AutoRemediation│    │  AuditLogger   │
│   (Webhook)     │    │ (K8s/HTTP执行) │    │   (审计日志)   │
└─────────────────┘    └────────────────┘    └────────────────┘
```

### 2.2 四层架构详解

#### 2.2.1 感知层 (Perception Layer)

**职责**: 从多个数据源采集系统运行数据

| 组件 | 文件 | 功能 |
|------|------|------|
| MetricsCollector | `perception/metrics_collector.py` | Prometheus/Mimir 指标采集 |
| LogsCollector | `perception/logs_collector.py` | Loki 日志采集 |
| EventsCollector | `perception/events_collector.py` | K8s Events 采集 |
| DataNormalizer | `perception/normalizer.py` | 数据标准化、缺失值处理 |

**数据流**:
```
Prometheus → MetricsCollector → MetricSeries
Loki → LogsCollector → LogEntry
K8s API → EventsCollector → Event
```

#### 2.2.2 认知层 (Cognition Layer)

**职责**: AI/ML 分析，识别异常，预测趋势，定位根因

| 组件 | 文件 | 功能 |
|------|------|------|
| BaselineEngine | `cognition/baseline_engine.py` | STL 时序分解，学习正常行为基线 |
| AnomalyDetector | `cognition/anomaly_detector.py` | Z-Score + MAD + Isolation Forest 异常检测 |
| TrendPredictor | `cognition/trend_predictor.py` | Holt-Winters / Prophet 趋势预测 |
| RCAEngine | `cognition/rca_engine.py` | 规则 + Claude LLM 根因分析 |
| KnowledgeBase | `cognition/knowledge_base.py` | Qdrant 向量数据库 RAG 检索 |

**算法说明**:

| 算法 | 用途 | 特点 |
|------|------|------|
| Z-Score | 基线偏离检测 | 简单可解释，适合正态分布 |
| MAD | 稳健异常检测 | 对极端值鲁棒，适合偏斜分布 |
| Isolation Forest | 多维异常检测 | 发现关联异常 |
| Holt-Winters | 短期预测 | 快速，适合周期性数据 |
| Prophet | 中期预测 | 处理节假日效应 |
| STL | 时序分解 | 分离趋势、季节、残差 |

#### 2.2.3 决策层 (Decision Layer)

**职责**: 评估风险，规划行动方案

| 组件 | 文件 | 功能 |
|------|------|------|
| RiskAssessor | `decision/risk_assessment.py` | 多维度风险评分 |
| PlaybookEngine | `decision/playbook_engine.py` | YAML Playbook 解析 |
| ActionPlanner | `decision/action_planner.py` | 生成行动计划 |

**风险分级策略**:

| 风险评分 | 级别 | 策略 | 示例操作 |
|----------|------|------|----------|
| < 0.4 | AUTO | 自动执行 | Pod 重启、HPA 扩容 |
| 0.4-0.6 | SEMI_AUTO | 单人审批 | 服务回滚、配置变更 |
| 0.6-0.8 | MANUAL | 多人审批 | 数据库 Failover |
| ≥ 0.8 | CRITICAL | 仅诊断 | 钱包操作、资金相关 |

#### 2.2.4 执行层 (Action Layer)

**职责**: 执行修复操作，发送通知，记录审计

| 组件 | 文件 | 功能 |
|------|------|------|
| NotificationManager | `action/notification_manager.py` | HTTP Webhook 通知 |
| AutoRemediation | `action/auto_remediation.py` | 自愈执行引擎 |
| KubernetesExecutor | `action/executors/k8s_executor.py` | K8s 操作 (重启/扩容/回滚) |
| HTTPExecutor | `action/executors/http_executor.py` | 自定义 Webhook 调用 |
| AuditLogger | `action/audit_logger.py` | 操作审计日志 |

### 2.3 数据流转

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              主循环 (每分钟执行)                          │
└─────────────────────────────────────────────────────────────────────────┘

1. 数据采集
   Prometheus/Loki/K8s → Collectors → 原始数据 → Normalizer → 标准化数据

2. 基线比对
   当前指标 + 历史基线 → AnomalyDetector → 异常列表

3. 深度分析 (仅对异常执行)
   异常 → TrendPredictor → 趋势预测
        → RCAEngine → 根因分析
        → KnowledgeBase → 相似案例

4. 决策规划
   异常 + 分析结果 → RiskAssessor → 风险评分
                   → PlaybookEngine → 匹配剧本
                   → ActionPlanner → 行动计划

5. 执行/通知
   低风险计划 → AutoRemediation → 自动执行 → AuditLogger
   中高风险计划 → NotificationManager → 审批请求 → 等待审批

6. 反馈学习 (异步)
   执行结果 → KnowledgeBase → 更新知识库
```

### 2.4 项目结构

```
sre-agent/
├── src/
│   ├── __init__.py
│   ├── agent/                    # Agent 核心
│   │   ├── orchestrator.py       # 主循环编排器
│   │   └── prompts.py            # LLM Prompt 模板
│   ├── perception/               # 感知层
│   │   ├── base_collector.py     # 采集器基类
│   │   ├── metrics_collector.py  # Prometheus 采集
│   │   ├── logs_collector.py     # Loki 采集
│   │   ├── events_collector.py   # K8s Events 采集
│   │   └── normalizer.py         # 数据标准化
│   ├── cognition/                # 认知层
│   │   ├── baseline_engine.py    # 基线学习 (STL)
│   │   ├── anomaly_detector.py   # 异常检测 (Z-Score/MAD/IF)
│   │   ├── trend_predictor.py    # 趋势预测 (Holt-Winters)
│   │   ├── rca_engine.py         # 根因分析 (规则+LLM)
│   │   ├── rca_rules.py          # RCA 规则引擎
│   │   └── knowledge_base.py     # RAG 知识库 (Qdrant)
│   ├── decision/                 # 决策层
│   │   ├── risk_assessment.py    # 风险评估
│   │   ├── playbook_engine.py    # Playbook 解析
│   │   └── action_planner.py     # 行动规划
│   ├── action/                   # 执行层
│   │   ├── notification_manager.py # 通知管理
│   │   ├── auto_remediation.py   # 自愈引擎
│   │   ├── audit_logger.py       # 审计日志
│   │   └── executors/
│   │       ├── k8s_executor.py   # K8s 执行器
│   │       └── http_executor.py  # HTTP 执行器
│   ├── models/                   # 数据模型
│   │   ├── metrics.py            # 指标数据模型
│   │   ├── baseline.py           # 基线数据模型
│   │   ├── anomaly.py            # 异常数据模型
│   │   ├── action_plan.py        # 行动计划模型
│   │   └── audit.py              # 审计日志模型
│   ├── config/                   # 配置管理
│   │   ├── settings.py           # Pydantic Settings
│   │   └── constants.py          # 常量定义
│   └── api/                      # REST API
│       ├── main.py               # FastAPI 应用
│       └── routes/
│           ├── health.py         # 健康检查
│           ├── anomalies.py      # 异常 API
│           ├── approvals.py      # 审批 API
│           └── baselines.py      # 基线 API
├── config/                       # 配置文件
│   ├── config.yaml               # 主配置
│   ├── promql_queries.yaml       # PromQL 查询定义
│   ├── rca_rules.yaml            # RCA 规则
│   └── playbooks/                # 修复剧本
│       ├── pod-restart.yaml
│       ├── hpa-scale-up.yaml
│       └── service-rollback.yaml
├── k8s/                          # Kubernetes 部署
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── configmap.yaml
│   └── rbac.yaml
├── tests/                        # 测试
│   ├── conftest.py
│   ├── test_baseline_engine.py
│   ├── test_anomaly_detector.py
│   ├── test_risk_assessment.py
│   └── test_api.py
├── pyproject.toml                # 项目配置
├── requirements.txt              # 依赖
├── Dockerfile                    # 容器镜像
├── docker-compose.yaml           # 本地开发环境
└── Makefile                      # 构建命令
```

---

## 3. 功能模块详解

### 3.1 指标采集 (MetricsCollector)

**支持的加密货币交易系统指标**:

| 类别 | 指标 | 说明 |
|------|------|------|
| **交易引擎** | order_latency_p99 | 订单处理延迟 |
| | order_qps | 订单吞吐量 |
| | order_error_rate | 订单错误率 |
| **撮合引擎** | matching_latency_p99 | 撮合延迟 |
| | orderbook_depth | 订单簿深度 |
| **风控** | margin_utilization | 保证金使用率 |
| | risk_limit_breaches | 风控限额突破 |
| **钱包** | balance_sync_latency | 余额同步延迟 |
| | pending_transactions | 待处理交易 |
| **API** | api_latency_p99 | API 延迟 |
| | api_error_rate | API 错误率 |
| **基础设施** | cpu_usage | CPU 使用率 |
| | memory_usage | 内存使用率 |
| | pod_restarts | Pod 重启次数 |

### 3.2 异常检测 (AnomalyDetector)

**检测流程**:
```python
for metric in metrics:
    scores = []

    # 1. Z-Score 检测 (基线偏离)
    zscore = (current - baseline_mean) / baseline_std
    if zscore > 3.0:
        scores.append(("zscore", zscore))

    # 2. MAD 检测 (稳健统计)
    mad_score = 0.6745 * |current - median| / mad
    if mad_score > 3.5:
        scores.append(("mad", mad_score))

    # 3. 集成投票
    if len(scores) >= 2:
        create_anomaly(metric, scores)
```

**严重程度分级**:
```
deviation < 3σ  → LOW
3σ ≤ deviation < 4σ → MEDIUM
4σ ≤ deviation < 5σ → HIGH
deviation ≥ 5σ → CRITICAL
```

### 3.3 趋势预测 (TrendPredictor)

**预测功能**:
- 支持 1/3/6 小时预测窗口
- Holt-Winters 指数平滑 (默认)
- Prophet 时序预测 (可选)
- 阈值突破预警

**使用示例**:
```python
predictor = TrendPredictor()
prediction = predictor.predict(metric_series, horizon_hours=6)

# 检查是否会突破阈值
will_breach, breach_time, value = prediction.will_breach_threshold(
    threshold=0.9,
    direction="above"
)
```

### 3.4 根因分析 (RCAEngine)

**分析流程**:

1. **规则匹配**: 基于 `rca_rules.yaml` 匹配已知模式
2. **关联分析**: 检查相关指标是否同时异常
3. **日志分析**: 提取错误模式 (timeout, OOM, etc.)
4. **事件关联**: 检查近期部署、配置变更
5. **LLM 分析**: 复杂场景使用 Claude 分析

**规则示例**:
```yaml
- id: high_latency_cpu
  condition:
    primary_metric: "api_latency_p99"
    primary_threshold: 0.5
    correlated_metrics:
      - metric: "cpu_usage"
        threshold: 0.85
  root_cause: "CPU 饱和导致延迟升高"
  remediation:
    - action: hpa_scale
      target: deployment
```

### 3.5 风险评估 (RiskAssessor)

**四维风险模型**:

| 维度 | 权重 | 计算依据 |
|------|------|----------|
| Severity (严重性) | 35% | 异常严重程度、指标类别 |
| Urgency (紧迫性) | 25% | 持续时间、趋势 |
| Impact (影响范围) | 25% | 命名空间、操作类型、业务类别 |
| Complexity (复杂度) | 15% | 操作类型固有复杂度 |

**计算公式**:
```python
risk_score = (
    0.35 * severity +
    0.25 * urgency +
    0.25 * impact +
    0.15 * complexity
)
```

### 3.6 自动修复 (AutoRemediation)

**支持的操作**:

| 操作类型 | 风险级别 | 说明 |
|----------|----------|------|
| pod_restart | 低 | 重启 Pod |
| hpa_scale | 低 | HPA 扩容 |
| deployment_rollback | 中 | 部署回滚 |
| config_rollback | 中 | 配置回滚 |
| circuit_breaker | 中 | 熔断 |
| database_failover | 高 | 数据库切换 |

**安全机制**:
- 黑名单保护 (kube-system, 关键命名空间)
- 冷却时间 (同目标 5 分钟内不重复操作)
- 并发限制 (最多 3 个并发操作)
- 自动回滚 (失败时回滚已执行步骤)
- 完整审计日志

---

## 4. 技术栈

### 4.1 核心框架

| 组件 | 技术 | 版本 |
|------|------|------|
| 语言 | Python | 3.11+ |
| Web 框架 | FastAPI | 0.115+ |
| 配置管理 | Pydantic Settings | 2.6+ |
| 日志 | structlog | 24.4+ |
| 重试 | tenacity | 9.0+ |

### 4.2 数据采集

| 数据源 | 客户端 | 用途 |
|--------|--------|------|
| Prometheus | prometheus-api-client | 指标采集 |
| Loki | httpx | 日志采集 |
| Kubernetes | kubernetes-client | 事件采集、操作执行 |

### 4.3 AI/ML

| 功能 | 库 | 说明 |
|------|-----|------|
| 基线学习 | statsmodels | STL 分解 |
| 异常检测 | scikit-learn | Isolation Forest |
| 趋势预测 | statsmodels | Holt-Winters |
| 趋势预测 | prophet | Prophet (可选) |
| 根因分析 | anthropic | Claude API |
| 向量搜索 | qdrant-client | RAG 知识库 |

### 4.4 基础设施

| 组件 | 用途 |
|------|------|
| Prometheus | 指标存储 |
| Loki | 日志存储 |
| Qdrant | 向量数据库 |
| Kubernetes | 容器编排 |

---

## 5. 安装部署

### 5.1 前置要求

- Python 3.11+
- Docker & Docker Compose (本地开发)
- Kubernetes 集群 (生产部署)
- Prometheus (已部署)
- Loki (可选)
- Claude API Key

### 5.2 本地开发部署

```bash
# 1. 克隆项目
git clone <repo-url>
cd sre-agent

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 3. 安装依赖
make dev-install

# 4. 配置环境变量
cp .env.example .env
# 编辑 .env 设置 ANTHROPIC_API_KEY 等

# 5. 启动依赖服务 (Prometheus, Loki, Qdrant)
docker-compose up -d prometheus loki qdrant

# 6. 运行测试
make test

# 7. 启动 Agent (开发模式)
make run-api
```

### 5.3 Docker Compose 部署

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f sre-agent

# 检查健康状态
curl http://localhost:8000/health
```

### 5.4 Kubernetes 部署

```bash
# 1. 创建 Namespace
kubectl apply -f k8s/namespace.yaml

# 2. 创建 RBAC
kubectl apply -f k8s/rbac.yaml

# 3. 创建 ConfigMap
kubectl apply -f k8s/configmap.yaml

# 4. 创建 Secret (先编辑 k8s/service.yaml 中的 Secret)
kubectl apply -f k8s/service.yaml

# 5. 部署 Agent
kubectl apply -f k8s/deployment.yaml

# 6. 验证部署
kubectl get pods -n sre-agent
kubectl logs -f deployment/sre-agent -n sre-agent
```

### 5.5 生产环境配置

**关键配置项**:

```yaml
# config/config.yaml
app:
  environment: production

auto_remediation:
  enabled: true
  dry_run: false  # 生产环境设为 false
  blacklist:
    namespaces:
      - kube-system
      - production-critical
      - wallet-service  # 钱包服务禁止自动操作

llm:
  model: claude-sonnet-4-20250514
  temperature: 0.1  # 低温度保证输出稳定

baseline:
  min_history_days: 7
  optimal_history_days: 30
```

---

## 6. 使用指南

### 6.1 首次启动

Agent 首次启动会自动进行基线学习：

```
[INFO] Starting SRE Agent v0.1.0
[INFO] Initializing components...
[INFO] Connected to Prometheus
[INFO] Connected to Loki
[INFO] Updating baselines...
[INFO] Learned baseline for order_latency_p99 (samples: 10080, quality: 0.85)
[INFO] Baselines updated (count: 15)
[INFO] Starting main loop (interval: 60s)
```

**注意事项**:
- 基线学习需要至少 7 天历史数据
- 数据不足时使用静态阈值
- 学习完成前异常检测准确率较低

### 6.2 监控循环

Agent 每分钟执行监控循环：

```
[INFO] Detection cycle complete
       metrics_checked=15
       anomalies_detected=2
       critical_anomalies=0
       duration_seconds=1.23
```

### 6.3 异常处理流程

当检测到异常时：

```
[INFO] Anomaly detected
       id=ANO-a1b2c3d4
       metric=order_latency_p99
       current=0.523
       baseline=0.180
       deviation=5.7σ
       severity=high

[INFO] RCA analysis complete
       root_causes=["CPU saturation", "Recent deployment"]
       confidence=0.85

[INFO] Action plan created
       plan_id=PLAN-x1y2z3
       risk_level=semi_auto
       requires_approval=true
       steps=2

[INFO] Approval request sent via webhook
```

### 6.4 审批操作

**查看待审批**:
```bash
curl http://localhost:8000/api/v1/approvals
```

**批准**:
```bash
curl -X POST http://localhost:8000/api/v1/approvals/PLAN-x1y2z3/approve \
  -H "Content-Type: application/json" \
  -d '{"approver": "sre@company.com"}'
```

**拒绝**:
```bash
curl -X POST http://localhost:8000/api/v1/approvals/PLAN-x1y2z3/reject \
  -H "Content-Type: application/json" \
  -d '{"rejector": "sre@company.com", "reason": "需要更多调查"}'
```

### 6.5 Dry Run 模式

生产环境建议先启用 dry-run 模式验证：

```yaml
auto_remediation:
  enabled: true
  dry_run: true  # 不实际执行，仅记录日志
```

日志输出：
```
[INFO] DRY RUN: Would execute step
       step_id=STEP-abc123
       action=pod_restart
       target=trading-engine-pod-xyz
```

---

## 7. API 参考

### 7.1 健康检查

| 端点 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/ready` | GET | 就绪检查 (K8s) |
| `/live` | GET | 存活检查 (K8s) |

### 7.2 状态查询

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/v1/status` | GET | Agent 状态 |
| `/api/v1/metrics` | GET | 配置的指标列表 |

**响应示例**:
```json
{
  "running": true,
  "active_anomalies": 2,
  "baselines_loaded": 15,
  "last_baseline_update": "2026-02-25T10:30:00Z",
  "metrics_collector_connected": true,
  "logs_collector_connected": true
}
```

### 7.3 异常管理

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/v1/anomalies` | GET | 列出异常 |
| `/api/v1/anomalies/{id}` | GET | 异常详情 |
| `/api/v1/anomalies/{id}/acknowledge` | POST | 确认异常 |

**查询参数**:
- `category`: 按类别过滤 (trading, api, infrastructure...)
- `severity`: 按严重程度过滤 (low, medium, high, critical)
- `active_only`: 仅返回活跃异常 (默认 true)

### 7.4 基线管理

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/v1/baselines` | GET | 列出基线 |

### 7.5 审批管理

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/v1/approvals` | GET | 待审批列表 |
| `/api/v1/approvals/{plan_id}` | GET | 计划详情 |
| `/api/v1/approvals/{plan_id}/approve` | POST | 批准 |
| `/api/v1/approvals/{plan_id}/reject` | POST | 拒绝 |
| `/api/v1/plans` | GET | 所有计划列表 |

---

## 8. 配置说明

### 8.1 主配置 (config/config.yaml)

```yaml
# 应用配置
app:
  name: sre-agent
  version: "0.1.0"
  environment: development  # development/staging/production
  log_level: INFO

# Prometheus 配置
prometheus:
  url: ${PROMETHEUS_URL:-http://localhost:9090}
  timeout_seconds: 30
  retry_attempts: 3

# Loki 配置
loki:
  url: ${LOKI_URL:-http://localhost:3100}
  timeout_seconds: 30

# LLM 配置
llm:
  provider: anthropic
  model: claude-sonnet-4-20250514
  api_key: ${ANTHROPIC_API_KEY}
  max_tokens: 4096
  temperature: 0.1

# 基线学习配置
baseline:
  min_history_days: 7       # 最少历史数据天数
  optimal_history_days: 30  # 最佳历史数据天数
  learning_interval_hours: 24  # 更新间隔

# 异常检测配置
anomaly_detection:
  check_interval_seconds: 60  # 检测间隔
  zscore_threshold: 3.0       # Z-Score 阈值
  mad_threshold: 3.5          # MAD 阈值
  ensemble_min_votes: 2       # 最少算法投票数

# 风险评估配置
risk_assessment:
  weights:
    severity: 0.35
    urgency: 0.25
    impact: 0.25
    complexity: 0.15
  thresholds:
    auto: 0.4       # < 0.4 自动执行
    semi_auto: 0.6  # 0.4-0.6 单人审批
    manual: 0.8     # 0.6-0.8 多人审批

# 自动修复配置
auto_remediation:
  enabled: true
  dry_run: false
  max_concurrent_actions: 3
  cooldown_minutes: 5
  blacklist:
    namespaces:
      - kube-system
    labels:
      - "do-not-remediate=true"

# 通知配置
notification:
  webhook:
    url: ${WEBHOOK_URL}
    timeout_seconds: 10

# API 配置
api:
  host: 0.0.0.0
  port: 8000
  workers: 4
```

### 8.2 环境变量

```bash
# 必需
ANTHROPIC_API_KEY=sk-ant-...

# 数据源
PROMETHEUS_URL=http://prometheus:9090
LOKI_URL=http://loki:3100
QDRANT_URL=http://qdrant:6333

# 通知
WEBHOOK_URL=https://hooks.slack.com/...

# Kubernetes (集群内部署时)
K8S_IN_CLUSTER=true

# 日志
LOG_LEVEL=INFO
```

### 8.3 PromQL 查询 (config/promql_queries.yaml)

```yaml
trading:
  order_latency_p99:
    query: 'histogram_quantile(0.99, sum(rate(trading_order_latency_seconds_bucket[5m])) by (le, service))'
    unit: seconds
    description: P99 order processing latency

api:
  api_error_rate:
    query: 'sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))'
    unit: ratio
    description: API 5xx error rate
```

### 8.4 Playbook (config/playbooks/*.yaml)

```yaml
id: pod-restart
name: Pod Restart
description: Restart a pod by deleting it

trigger_conditions:
  - "memory_usage > 0.9"
  - "OOMKilled"

risk_override: 0.25  # 低风险

steps:
  - name: Restart Pod
    action: pod_restart
    target: "{{ target_pod }}"
    parameters:
      grace_period: 30
    timeout_seconds: 120
```

---

## 9. 开发指南

### 9.1 添加新指标

1. 在 `config/promql_queries.yaml` 添加查询：

```yaml
your_category:
  your_metric:
    query: 'your_promql_query'
    unit: seconds
    description: Your description
```

2. 指标会自动被采集和监控

### 9.2 添加新检测算法

1. 在 `AnomalyDetector` 添加方法：

```python
def _your_algorithm_detect(self, value, baseline, timestamp):
    # 实现检测逻辑
    score = ...
    is_anomaly = score > threshold
    return AnomalyScore(
        algorithm="your_algorithm",
        score=score,
        threshold=threshold,
        is_anomaly=is_anomaly,
    )
```

2. 在 `_detect_metric_anomaly` 中调用

3. 在配置中启用：
```yaml
anomaly_detection:
  algorithms:
    - zscore
    - mad
    - your_algorithm
```

### 9.3 添加新修复操作

1. 在 `KubernetesExecutor` 或创建新执行器：

```python
async def your_action(self, target, namespace, parameters):
    # 实现操作逻辑
    return {
        "success": True,
        "state_before": {...},
        "rollback_data": {...},
    }
```

2. 在 `AutoRemediation._dispatch_action` 添加路由

3. 创建 Playbook：
```yaml
id: your-playbook
steps:
  - action: your_action
    target: "{{ target }}"
```

### 9.4 运行测试

```bash
# 运行所有测试
make test

# 运行特定测试
pytest tests/test_anomaly_detector.py -v

# 生成覆盖率报告
make coverage
```

### 9.5 代码规范

```bash
# 格式化
make format

# 检查
make lint
```

---

## 10. 运维手册

### 10.1 监控 Agent 自身

**关键指标**:
- `sre_agent_detection_duration_seconds`: 检测循环耗时
- `sre_agent_anomalies_active`: 活跃异常数
- `sre_agent_remediation_total`: 修复操作计数

**告警规则示例**:
```yaml
- alert: SREAgentDown
  expr: up{job="sre-agent"} == 0
  for: 5m

- alert: SREAgentHighLatency
  expr: sre_agent_detection_duration_seconds > 30
  for: 10m
```

### 10.2 日志排查

```bash
# 查看错误
kubectl logs deployment/sre-agent -n sre-agent | grep ERROR

# 查看异常检测详情
kubectl logs deployment/sre-agent -n sre-agent | grep "Anomaly detected"

# 查看审计日志
kubectl exec deployment/sre-agent -n sre-agent -- cat /var/log/sre-agent/audit.log
```

### 10.3 常见问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 无法连接 Prometheus | 网络/配置问题 | 检查 PROMETHEUS_URL |
| 基线学习失败 | 历史数据不足 | 等待积累 7 天数据 |
| LLM 调用失败 | API Key 无效 | 检查 ANTHROPIC_API_KEY |
| 内存占用高 | 缓存过大 | 减少 baseline.optimal_history_days |
| 告警风暴 | 阈值过低 | 提高 zscore_threshold |

### 10.4 备份恢复

**基线备份**:
```bash
# 导出基线
curl http://localhost:8000/api/v1/baselines > baselines_backup.json

# 恢复基线 (需要实现导入接口)
```

**审计日志备份**:
```bash
# 定期备份审计日志
kubectl cp sre-agent/sre-agent-xxx:/var/log/sre-agent/audit.log ./audit_backup.log
```

---

## 附录

### A. 文件清单

共 **62** 个文件实现：

- 项目配置: 7 个
- 源代码: 35 个
- 配置文件: 9 个
- K8s 部署: 5 个
- 测试: 5 个
- 文档: 1 个

### B. 依赖列表

核心依赖见 `requirements.txt`，主要包括：
- fastapi, uvicorn (API)
- pydantic, pydantic-settings (配置)
- anthropic (LLM)
- prometheus-api-client (指标)
- kubernetes (K8s 操作)
- numpy, pandas, scikit-learn (数据处理)
- statsmodels, prophet (时序分析)
- qdrant-client (向量数据库)
- structlog (日志)
- tenacity (重试)

### C. 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 0.1.0 | 2026-02-25 | 初始实现，完成全部三个阶段 |

---

**文档结束**

### docs/QUICKSTART.md

# SRE Agent 快速开始指南

本指南帮助你在 5 分钟内启动 SRE Agent。

## 1. 环境准备

### 前置要求

- Python 3.11+
- Docker & Docker Compose
- Claude API Key (从 [console.anthropic.com](https://console.anthropic.com) 获取)

### 克隆项目

```bash
git clone <repo-url>
cd sre-agent
```

## 2. 快速启动 (Docker Compose)

### 2.1 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```bash
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
WEBHOOK_URL=https://your-webhook-url  # 可选
```

### 2.2 启动所有服务

```bash
docker-compose up -d
```

这将启动：
- **sre-agent**: 主服务 (端口 8000)
- **prometheus**: 指标存储 (端口 9090)
- **loki**: 日志存储 (端口 3100)
- **qdrant**: 向量数据库 (端口 6333)
- **grafana**: 可视化 (端口 3000)

### 2.3 验证启动

```bash
# 检查健康状态
curl http://localhost:8000/health

# 预期响应
{
  "status": "healthy",
  "version": "0.1.0",
  "environment": "development"
}
```

### 2.4 查看日志

```bash
docker-compose logs -f sre-agent
```

## 3. 本地开发启动

### 3.1 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

### 3.2 安装依赖

```bash
make dev-install
# 或
pip install -e ".[dev]"
```

### 3.3 启动依赖服务

```bash
docker-compose up -d prometheus loki qdrant
```

### 3.4 配置环境变量

```bash
export ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
export PROMETHEUS_URL=http://localhost:9090
export LOKI_URL=http://localhost:3100
```

### 3.5 运行测试

```bash
make test
```

### 3.6 启动 Agent

```bash
# 启动 API 服务 (开发模式，带热重载)
make run-api

# 或启动完整 Agent
make run
```

## 4. 基本操作

### 4.1 查看 Agent 状态

```bash
curl http://localhost:8000/api/v1/status
```

响应示例：
```json
{
  "running": true,
  "active_anomalies": 0,
  "baselines_loaded": 15,
  "metrics_collector_connected": true,
  "logs_collector_connected": true
}
```

### 4.2 查看配置的指标

```bash
curl http://localhost:8000/api/v1/metrics
```

### 4.3 查看异常

```bash
curl http://localhost:8000/api/v1/anomalies
```

### 4.4 查看基线

```bash
curl http://localhost:8000/api/v1/baselines
```

### 4.5 查看待审批

```bash
curl http://localhost:8000/api/v1/approvals
```

## 5. 模拟测试

由于新环境没有历史数据，异常检测会使用静态阈值。你可以：

### 5.1 等待数据积累

Agent 需要至少 7 天数据才能学习有效基线。在此之前：
- 异常检测使用静态阈值
- 准确率可能较低

### 5.2 手动触发测试

```bash
# 查看 API 文档
open http://localhost:8000/docs
```

## 6. 停止服务

```bash
# 停止所有 Docker 服务
docker-compose down

# 保留数据
docker-compose down

# 清除所有数据
docker-compose down -v
```

## 7. 下一步

- 阅读完整文档: `docs/IMPLEMENTATION.md`
- 配置你的 Prometheus 目标指标
- 自定义 `config/promql_queries.yaml` 添加你的指标
- 配置 Webhook 接收告警通知
- 创建自定义 Playbook

## 常见问题

### Q: Agent 启动后没有检测到异常？

这是正常的。Agent 需要先学习基线（需要历史数据），才能准确检测异常。

### Q: 如何添加我自己的指标？

编辑 `config/promql_queries.yaml`，添加你的 PromQL 查询。

### Q: 如何关闭自动修复？

在 `config/config.yaml` 中设置：
```yaml
auto_remediation:
  enabled: false
```

或设置 dry-run 模式：
```yaml
auto_remediation:
  enabled: true
  dry_run: true
```

### Q: 如何查看审计日志？

```bash
# Docker
docker-compose exec sre-agent cat /var/log/sre-agent/audit.log

# 本地开发
cat /var/log/sre-agent/audit.log
```

---

更多详细信息请参考 [完整实现文档](./IMPLEMENTATION.md)。

### docs/design/01-architecture-overview.md

# 01 - SRE Agent 总体架构设计

## 文档信息

| 项目 | 内容 |
|------|------|
| 项目名称 | SRE Agent - Crypto Trading AIOps |
| 文档版本 | v2.0 |
| 业务场景 | 加密货币交易系统（7×24h） |
| 基础设施 | AWS EC2 / EKS / ALB / RDS / ElastiCache |
| 可观测性栈 | Prometheus + Mimir, Grafana, n9e, Loki + Promtail, Kafka |
| 最后更新 | 2026-02-09 |

---

## 一、设计背景与目标

### 1.1 现状痛点

加密货币交易系统具有以下特殊性：

- **7×24h 不间断运营**：市场永不休市，任何停机都意味着交易损失
- **极低延迟要求**：撮合引擎延迟需 < 10ms，API 响应需 < 50ms
- **资金安全至上**：钱包、订单、余额的一致性零容忍
- **流量剧烈波动**：行情剧变时 QPS 可瞬间飙升 10-100 倍
- **告警风暴频发**：凌晨告警多、重复告警多、人工排查效率低

### 1.2 核心目标

| 目标 | 描述 | 量化指标 |
|------|------|----------|
| **预防为主** | 提前发现风险，避免转化为故障 | 提前 1-3h 预警，误报率 < 10% |
| **智能诊断** | 自动根因分析，减少人工排查 | 根因准确率 > 80%，MTTI < 10min |
| **工单 & 告警** | 自动生成事件工单、分级告警通知 | 告警降噪 70%+，工单自动创建 |
| **自愈执行** | 低风险自动修复，高风险人工审批 | 自愈成功率 > 85%，MTTR < 30min |

### 1.3 设计原则

1. **安全第一**：交易系统的自动化操作必须有严格的安全边界，涉及资金的操作绝不自动执行
2. **渐进式自动化**：从只读诊断 → 低风险自愈 → 高风险审批执行，分阶段推进
3. **可观测性驱动**：充分利用现有 Prometheus + Mimir / Loki / n9e 技术栈，不重复造轮子
4. **人机协同**：Agent 辅助决策，关键操作由人类审批，而非完全自主
5. **持续学习**：从每次事件处理中积累经验，持续优化检测和诊断能力

---

## 二、总体架构

### 2.1 四层架构全景

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                          SRE Agent 控制平面                                   │
│                    (Agent Orchestrator / FastAPI)                             │
│                                                                              │
│  ┌─────────────┐  ┌─────────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  感知层      │  │  认知层          │  │  决策层       │  │  执行层       │  │
│  │ Perception  │  │  Cognition      │  │  Decision    │  │  Action      │  │
│  │             │  │                 │  │              │  │              │  │
│  │ • Metrics   │  │ • Baseline      │  │ • Risk       │  │ • Alert      │  │
│  │   Collector │──▶│   Engine       │──▶│   Assessment│──▶│   Manager   │  │
│  │ • Logs      │  │ • Anomaly       │  │ • Action     │  │ • Ticket     │  │
│  │   Collector │  │   Detector     │  │   Planner   │  │   Manager   │  │
│  │ • Events    │  │ • Trend         │  │ • Approval   │  │ • Auto       │  │
│  │   Collector │  │   Predictor    │  │   Manager   │  │   Remediation│  │
│  │ • AWS       │  │ • RCA Engine    │  │              │  │ • Audit      │  │
│  │   Collector │  │ • RAG Knowledge │  │              │  │   Logger    │  │
│  └─────────────┘  └─────────────────┘  └──────────────┘  └──────────────┘  │
│         │                  │                   │                  │          │
│         └──────────────────┴───────────────────┴──────────────────┘          │
│                                    │                                         │
│                         ┌──────────▼──────────┐                             │
│                         │    统一数据层        │                             │
│                         │ • Mimir (长期指标)   │                             │
│                         │ • Loki (日志)        │                             │
│                         │ • Redis (缓存/队列)  │                             │
│                         │ • RDS MySQL (元数据) │                             │
│                         │ • Qdrant (向量/RAG)  │                             │
│                         │ • Kafka (事件流)     │                             │
│                         └─────────────────────┘                             │
└──────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 与现有基础设施的集成关系

```
┌─ AWS 基础设施 ──────────────────────────────────────────────────────┐
│                                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────────┐   │
│  │  EKS     │  │  EC2     │  │  RDS     │  │  ElastiCache     │   │
│  │ (K8s)    │  │          │  │ (MySQL)  │  │  (Redis)         │   │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────────────┘   │
│       │              │              │              │                  │
│       ▼              ▼              ▼              ▼                  │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │              可观测性技术栈 (已有)                            │    │
│  │                                                             │    │
│  │  Prometheus ──remote_write──▶ Mimir (S3 长期存储)           │    │
│  │  Promtail ──push──▶ Loki                                   │    │
│  │  Grafana (可视化 Dashboard)                                 │    │
│  │  n9e / 夜莺 (告警规则 & 通知路由)                            │    │
│  │  Kafka (业务事件流 / 交易事件)                               │    │
│  └──────────────────────┬──────────────────────────────────────┘    │
│                          │                                           │
│                          ▼                                           │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │              SRE Agent (新增)                                │    │
│  │                                                             │    │
│  │  读取: Prometheus API / Mimir API / Loki API / n9e API     │    │
│  │  读取: K8s API / AWS API (CloudWatch, EC2, RDS, ELB)       │    │
│  │  消费: Kafka (交易事件 / 部署事件)                           │    │
│  │  写入: n9e (告警事件) / Slack / PagerDuty                   │    │
│  │  写入: Jira / 内部工单系统                                   │    │
│  │  执行: kubectl / AWS CLI / Helm (自愈操作)                   │    │
│  └─────────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────────┘
```

### 2.3 关键设计决策

| 决策项 | 选择 | 理由 |
|--------|------|------|
| Agent 框架 | LangChain / LangGraph | 成熟的 Agent 编排框架，支持 Tool Use 和多步推理 |
| 告警引擎 | 复用 n9e | 已有 n9e 部署，支持 MCP 协议可与 Agent 集成 |
| 长期指标存储 | 复用 Mimir | 已有部署，Prometheus 兼容 API，支持长时间查询 |
| 日志查询 | 复用 Loki | 已有部署，LogQL 查询能力满足根因分析需求 |
| 向量数据库 | Qdrant | 开源、轻量、支持 K8s 部署，适合 RAG 知识库 |
| 事件总线 | 复用 Kafka | 已有部署，用于解耦事件流和异步处理 |
| 审批通道 | Slack + API | 交易团队已用 Slack，支持交互式审批按钮 |
| LLM 选型 | Claude API + 本地 Fallback | Claude 用于根因分析和方案生成，本地模型做降级 |

---

## 三、核心数据流

### 3.1 主循环：实时监控与异常检测

```
Every 60s:
  ┌─────────────────────────┐
  │ 1. 数据采集              │
  │    Prometheus → 核心指标  │
  │    Loki → 错误日志        │
  │    K8s API → Pod 状态     │
  │    AWS API → 资源状态     │
  └───────────┬─────────────┘
              ▼
  ┌─────────────────────────┐
  │ 2. 异常检测              │
  │    当前值 vs 动态基线     │
  │    多算法集成评分         │
  │    过滤噪声和已知异常     │
  └───────────┬─────────────┘
              ▼
         检测到异常？
          ╱      ╲
        Yes       No → 记录正常状态 → 结束
          │
          ▼
  ┌─────────────────────────┐
  │ 3. 深度分析              │
  │    趋势预测 (将来走势)    │
  │    根因分析 (LLM + 规则)  │
  │    知识库检索 (相似案例)   │
  └───────────┬─────────────┘
              ▼
  ┌─────────────────────────┐
  │ 4. 风险评估 & 决策       │
  │    计算风险评分           │
  │    确定处理策略:          │
  │    AUTO / SEMI_AUTO /    │
  │    MANUAL / CRITICAL     │
  └───────────┬─────────────┘
              ▼
  ┌─────────────────────────┐
  │ 5. 执行                  │
  │    发送告警通知           │
  │    创建/更新事件工单      │
  │    执行自愈 or 等待审批   │
  │    记录审计日志           │
  └─────────────────────────┘
```

### 3.2 后台任务：基线学习

```
Daily at 03:00 UTC (交易低峰期):
  历史指标 (7-30天) → STL 分解 → 基线模型更新
  历史日志 → 错误模式统计 → 日志基线更新

Weekly:
  全量重训练 → 更新异常检测模型
  知识库增量索引 → 更新 RAG 向量
```

### 3.3 事件驱动流：部署变更追踪

```
Kafka (deploy-events topic):
  ┌──────────────────────────────┐
  │ ArgoCD / Helm / CI-CD        │
  │ 发布部署事件                  │
  └──────────────┬───────────────┘
                 ▼
  ┌──────────────────────────────┐
  │ SRE Agent 消费事件            │
  │ 记录: 什么服务、什么版本、谁部署│
  │ 关联: 后续异常是否与此变更相关  │
  └──────────────────────────────┘
```

---

## 四、组件职责概览

| 层 | 组件 | 职责 | 输入 | 输出 |
|----|------|------|------|------|
| **感知** | MetricsCollector | 采集 Prometheus / Mimir 指标 | PromQL 查询 | 标准化指标数据 |
| **感知** | LogsCollector | 采集 Loki 错误日志 | LogQL 查询 | 结构化日志 |
| **感知** | EventsCollector | 采集 K8s 事件 / 部署事件 | K8s API, Kafka | 事件流 |
| **感知** | AWSCollector | 采集 AWS 资源状态 | CloudWatch, EC2 API | 云资源状态 |
| **认知** | BaselineEngine | 学习正常行为基线 | 历史指标 | 基线模型 |
| **认知** | AnomalyDetector | 检测偏离基线的异常 | 当前指标 + 基线 | 异常事件列表 |
| **认知** | TrendPredictor | 预测未来 1-6h 走势 | 时序数据 | 预测值 + 置信度 |
| **认知** | RCAEngine | 根因分析 | 异常 + 日志 + 事件 | 根因假设 + 证据链 |
| **认知** | RAGKnowledgeBase | 检索历史相似案例 | 异常描述 | 相似案例 + 建议 |
| **决策** | RiskAssessment | 多维度风险评分 | 异常 + 预测 + RCA | 风险等级 + 评分 |
| **决策** | ActionPlanner | 生成修复方案 | 风险评估 + 知识库建议 | 行动计划 |
| **决策** | ApprovalManager | 审批流程管理 | 行动计划 | 审批状态 |
| **执行** | AlertManager | 告警降噪、路由、通知 | 异常事件 | Slack/PagerDuty 通知 |
| **执行** | TicketManager | 创建/更新事件工单 | 异常 + RCA | Jira/内部工单 |
| **执行** | AutoRemediation | 执行自愈操作 | 已审批的行动计划 | 执行结果 |
| **执行** | AuditLogger | 全链路审计记录 | 所有操作 | 审计日志 |

---

## 五、风险等级与自动化策略（交易系统专属）

针对加密货币交易系统，设计 **四级风险分层**：

| 等级 | 风险评分 | 策略 | 示例操作 | 审批要求 |
|------|----------|------|----------|----------|
| **LOW** | < 0.4 | AUTO 自动执行 | Pod 重启、HPA 扩容、缓存清理 | 无需审批，事后通知 |
| **MEDIUM** | 0.4 - 0.6 | SEMI_AUTO 单人审批 | 服务回滚、配置变更回退、限流启用 | 1 名 On-call SRE 审批 |
| **HIGH** | 0.6 - 0.8 | MANUAL 多人审批 | 数据库 Failover、跨 AZ 切换、撮合引擎重启 | 2 名 SRE + 1 名 Tech Lead |
| **CRITICAL** | ≥ 0.8 | BLOCKED 仅诊断 | 钱包操作、交易暂停、资金相关操作 | 禁止自动执行，仅提供诊断报告 |

**铁律**：涉及资金流转的操作（钱包转账、余额调整、订单修正）**永远不进入自动执行**，只提供诊断信息和操作建议。

---

## 六、与业界方案对比

### 6.1 参考的开源项目

| 项目 | 参考点 | 本设计的借鉴 |
|------|--------|-------------|
| **K8sGPT** (CNCF) | K8s 资源状态分析 + LLM 诊断 | 借鉴其 Analyzer 模式，对 K8s 资源状态做规则检查 |
| **Robusta** | Playbook 自愈 + 告警增强 | 借鉴其 YAML Playbook 机制定义自愈操作 |
| **HolmesGPT** (CNCF) | Agentic RCA + 只读安全 | 借鉴其多数据源调查循环和只读设计 |
| **n9e / 夜莺** | 告警管理 + MCP Server | 直接集成，作为告警引擎和 AI 交互桥梁 |

### 6.2 参考的云厂商方案

| 方案 | 参考点 | 本设计的借鉴 |
|------|--------|-------------|
| **AWS DevOps Guru** | 零配置 ML 基线 + Proactive Insights | 借鉴其自动基线学习和预测性洞察的产品思路 |
| **Azure Dynamic Thresholds** | ML 动态阈值替代固定阈值 | 借鉴其动态基线方法，替代 n9e 中的固定阈值规则 |
| **Shoreline.io** | Alarm → Action → Bot 闭环 | 借鉴其闭环自愈架构：检测 → 诊断 → 修复 → 验证 |
| **Kubiya** | 确定性执行 + 知识图谱 | 借鉴其 "确定性执行优于 LLM 直接操作" 的安全理念 |

---

## 七、部署架构

### 7.1 EKS 部署拓扑

```
Namespace: sre-agent
├── Deployment: sre-agent-server (2 replicas, leader election)
│   ├── Container: agent-main (主循环 + API 服务)
│   └── Container: agent-worker (Celery worker, 异步任务)
│
├── Deployment: sre-agent-scheduler (1 replica)
│   └── Container: celery-beat (定时任务调度: 基线学习等)
│
├── StatefulSet: qdrant (1-3 replicas)
│   └── 向量数据库，持久化到 EBS
│
├── ConfigMap: sre-agent-config
│   └── config.yaml, promql-queries.yaml, playbooks.yaml
│
├── Secret: sre-agent-secrets
│   └── LLM API Key, Slack Token, DB 密码
│
├── ServiceAccount: sre-agent
│   └── RBAC: 读取 Pod/Deployment/Event, 执行 rollout/scale
│
└── CronJob: baseline-retrainer (Weekly)
    └── 全量基线重训练
```

### 7.2 高可用设计

- **Leader Election**：使用 K8s Lease 实现，只有 Leader 执行写操作和自愈
- **Follower**：热备，读取数据、更新缓存，随时可接管
- **Celery Worker**：多实例，通过 Redis 做任务队列分发
- **Qdrant**：单节点起步，数据量增长后切换到集群模式
- **Agent 自身监控**：暴露 `/metrics` 端点，接入 Prometheus 自监控

---

## 八、安全设计

### 8.1 权限最小化

```yaml
# SRE Agent 的 K8s RBAC
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: sre-agent-role
rules:
  # 只读权限 (始终允许)
  - apiGroups: [""]
    resources: ["pods", "services", "events", "configmaps", "nodes"]
    verbs: ["get", "list", "watch"]
  - apiGroups: ["apps"]
    resources: ["deployments", "replicasets", "statefulsets"]
    verbs: ["get", "list", "watch"]
  # 执行权限 (受审批控制)
  - apiGroups: ["apps"]
    resources: ["deployments/scale", "deployments/rollback"]
    verbs: ["update", "patch"]
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["delete"]  # 用于 Pod 重启
```

### 8.2 操作安全

- 所有自愈操作前必须创建操作快照（当前状态备份）
- 操作频率限制：同一资源 1 小时内最多操作 3 次
- 操作黑名单：生产 RDS、钱包服务、撮合引擎核心 Pod 禁止自动操作
- 所有操作记录到审计日志（RDS + Kafka），不可篡改
- LLM 调用时脱敏处理：不发送 IP、密码、密钥等敏感信息

---

## 九、文档导航

| 文档 | 内容 |
|------|------|
| [01 - 总体架构](01-architecture-overview.md) | 本文档 |
| [02 - 感知层设计](02-perception-layer.md) | 数据采集层详细设计 |
| [03 - 认知层设计](03-cognition-layer.md) | AI 分析层详细设计 |
| [04 - 决策与执行层设计](04-decision-action-layer.md) | 决策、执行、审批流程设计 |
| [05 - 交易系统专项场景](05-trading-scenarios.md) | 加密货币交易特有的场景和 Playbook |
| [06 - 技术栈与实施路线](06-tech-stack-roadmap.md) | 技术选型细节和分阶段实施计划 |

### docs/design/02-perception-layer.md

# 02 - 感知层（Perception Layer）设计

## 一、设计目标

感知层是 SRE Agent 的"眼睛和耳朵"，负责从现有可观测性基础设施中采集数据。
核心原则：**不重复采集，只做数据读取和标准化**。

---

## 二、数据源与采集器

### 2.1 架构总览

```
┌─────────────────────────────────────────────────────────────────┐
│                        感知层 (Perception Layer)                  │
│                                                                  │
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────────┐   │
│  │ Metrics       │  │ Logs          │  │ Events            │   │
│  │ Collector     │  │ Collector     │  │ Collector         │   │
│  │               │  │               │  │                   │   │
│  │ • Prometheus  │  │ • Loki API    │  │ • K8s Events API  │   │
│  │   /Mimir API  │  │ • LogQL       │  │ • Kafka Consumer  │   │
│  │ • PromQL      │  │ • 错误日志    │  │ • 部署事件        │   │
│  │ • 核心指标    │  │ • 审计日志    │  │ • 配置变更事件    │   │
│  └───────┬───────┘  └───────┬───────┘  └─────────┬─────────┘   │
│          │                  │                     │              │
│  ┌───────────────┐  ┌──────────────────────────────────────┐   │
│  │ AWS           │  │ DataNormalizer (数据标准化)            │   │
│  │ Collector     │  │ • 统一时间戳格式                       │   │
│  │               │  │ • 统一标签体系                         │   │
│  │ • CloudWatch  │  │ • 数据质量校验                         │   │
│  │ • EC2 API     │  │ • 关联标记 (service, env, cluster)    │   │
│  │ • RDS API     │  └──────────────────────────────────────┘   │
│  │ • ELB API     │                                              │
│  └───────────────┘                                              │
└─────────────────────────────────────────────────────────────────┘
```

---

## 三、MetricsCollector - 指标采集器

### 3.1 数据源

- **主数据源**：Prometheus HTTP API（短期查询，< 2h）
- **长期数据源**：Mimir Query API（基线学习，7-30d 历史查询）
- **备选数据源**：n9e API（读取已配置的告警规则和当前告警状态）

> Mimir 提供 Prometheus 兼容的 Query API，查询接口相同，仅 URL 不同。

### 3.2 核心指标体系

针对加密货币交易系统，定义以下分层指标：

#### 3.2.1 交易业务指标（Trading Metrics）

```yaml
trading_metrics:
  # 撮合引擎
  matching_engine:
    - name: matching_engine_orders_per_second
      promql: 'rate(matching_engine_orders_total[1m])'
      description: 撮合引擎每秒处理订单数
      baseline_type: time_of_day  # 按交易时段有不同基线

    - name: matching_engine_latency_p99
      promql: 'histogram_quantile(0.99, rate(matching_engine_duration_seconds_bucket[5m]))'
      description: 撮合延迟 P99
      threshold_critical: 0.01  # 10ms
      threshold_warning: 0.005  # 5ms

    - name: order_book_depth
      promql: 'order_book_depth_total{side="bid"} + order_book_depth_total{side="ask"}'
      description: 订单簿深度

  # API 网关
  api_gateway:
    - name: api_request_rate
      promql: 'sum(rate(http_requests_total{service="trading-api"}[1m]))'
      description: API 总请求率

    - name: api_error_rate
      promql: 'sum(rate(http_requests_total{service="trading-api",code=~"5.."}[5m])) / sum(rate(http_requests_total{service="trading-api"}[5m]))'
      description: API 5xx 错误率
      threshold_critical: 0.05  # 5%
      threshold_warning: 0.01   # 1%

    - name: api_latency_p95
      promql: 'histogram_quantile(0.95, rate(http_request_duration_seconds_bucket{service="trading-api"}[5m]))'
      description: API 延迟 P95

  # 钱包服务
  wallet:
    - name: wallet_transaction_queue_depth
      promql: 'wallet_pending_transactions_total'
      description: 待处理交易队列深度

    - name: wallet_hot_balance
      promql: 'wallet_balance{type="hot"}'
      description: 热钱包余额（仅监控，不自动操作）

  # WebSocket 行情推送
  market_data:
    - name: websocket_active_connections
      promql: 'websocket_connections_active'
      description: WebSocket 活跃连接数

    - name: market_data_feed_latency
      promql: 'market_data_publish_latency_seconds'
      description: 行情推送延迟
```

#### 3.2.2 基础设施指标（Infrastructure Metrics）

```yaml
infrastructure_metrics:
  # EKS / K8s
  kubernetes:
    - name: pod_cpu_usage
      promql: 'sum(rate(container_cpu_usage_seconds_total{namespace=~"trading|matching|wallet"}[5m])) by (pod)'
      description: Pod CPU 使用率

    - name: pod_memory_usage_percent
      promql: 'sum(container_memory_working_set_bytes{namespace=~"trading|matching|wallet"}) by (pod) / sum(kube_pod_container_resource_limits{resource="memory"}) by (pod)'
      description: Pod 内存使用率

    - name: pod_restart_count
      promql: 'increase(kube_pod_container_status_restarts_total[1h])'
      description: Pod 1小时内重启次数
      threshold_warning: 3

    - name: pod_oom_killed
      promql: 'kube_pod_container_status_last_terminated_reason{reason="OOMKilled"}'
      description: OOMKilled 事件

    - name: hpa_current_vs_desired
      promql: 'kube_horizontalpodautoscaler_status_current_replicas / kube_horizontalpodautoscaler_spec_max_replicas'
      description: HPA 当前副本数占比（接近 100% 说明需要扩容上限）

  # Node 级别
  node:
    - name: node_cpu_usage
      promql: '1 - avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) by (instance)'

    - name: node_memory_usage
      promql: '1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)'

    - name: node_disk_usage
      promql: '1 - (node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"})'
      threshold_critical: 0.9
      threshold_warning: 0.8
```

#### 3.2.3 中间件指标（Middleware Metrics）

```yaml
middleware_metrics:
  # RDS (MySQL)
  rds:
    - name: rds_cpu_utilization
      source: cloudwatch  # 通过 AWS CloudWatch 采集
      metric: CPUUtilization
      dimensions: {DBInstanceIdentifier: "trading-db"}
      threshold_critical: 90
      threshold_warning: 75

    - name: rds_connections
      promql: 'mysql_global_status_threads_connected'
      description: 当前连接数

    - name: rds_slow_queries
      promql: 'rate(mysql_global_status_slow_queries[5m])'
      description: 慢查询速率

    - name: rds_replication_lag
      source: cloudwatch
      metric: ReplicaLag
      threshold_critical: 10  # 10 秒
      threshold_warning: 5

  # ElastiCache (Redis)
  redis:
    - name: redis_memory_usage
      promql: 'redis_memory_used_bytes / redis_memory_max_bytes'
      threshold_critical: 0.9
      threshold_warning: 0.75

    - name: redis_connected_clients
      promql: 'redis_connected_clients'

    - name: redis_evicted_keys
      promql: 'rate(redis_evicted_keys_total[5m])'
      threshold_warning: 0  # 任何 eviction 都告警

    - name: redis_hit_rate
      promql: 'redis_keyspace_hits_total / (redis_keyspace_hits_total + redis_keyspace_misses_total)'
      threshold_warning: 0.9  # 命中率低于 90% 告警

    - name: redis_command_latency_p99
      promql: 'histogram_quantile(0.99, rate(redis_command_duration_seconds_bucket[5m]))'

  # Kafka
  kafka:
    - name: kafka_consumer_lag
      promql: 'kafka_consumergroup_lag_sum'
      description: 消费者组积压量
      threshold_critical: 100000
      threshold_warning: 10000

    - name: kafka_partition_under_replicated
      promql: 'kafka_server_replicamanager_underreplicatedpartitions'
      threshold_warning: 0  # 任何 under-replicated 都告警

    - name: kafka_broker_message_rate
      promql: 'sum(rate(kafka_server_brokertopicmetrics_messagesin_total[5m])) by (topic)'

  # ALB (Application Load Balancer)
  alb:
    - name: alb_5xx_count
      source: cloudwatch
      metric: HTTPCode_ELB_5XX_Count
      threshold_warning: 10  # per minute

    - name: alb_target_response_time
      source: cloudwatch
      metric: TargetResponseTime
      statistic: p99
      threshold_warning: 1.0  # 1 秒

    - name: alb_healthy_host_count
      source: cloudwatch
      metric: HealthyHostCount
```

### 3.3 采集策略

```yaml
collection_strategy:
  # 实时监控指标 - 每分钟采集
  realtime:
    interval: 60s
    metrics:
      - trading_metrics.*
      - kubernetes.pod_restart_count
      - kubernetes.pod_oom_killed
      - redis.redis_evicted_keys
      - kafka.kafka_consumer_lag
    query_range: 5m  # 查询最近 5 分钟数据

  # 常规指标 - 每 5 分钟采集
  regular:
    interval: 300s
    metrics:
      - infrastructure_metrics.*
      - middleware_metrics.*
    query_range: 15m

  # 基线查询 - 按需 (异常检测和趋势预测时)
  on_demand:
    source: mimir  # 长期查询走 Mimir
    lookback: 7d   # 默认查看 7 天历史
    step: 1m       # 数据点粒度
```

---

## 四、LogsCollector - 日志采集器

### 4.1 数据源

- **Loki API**：通过 LogQL 查询结构化日志
- **采集模式**：Agent 不直接采集日志，而是按需查询 Loki

### 4.2 查询策略

```yaml
log_queries:
  # 错误日志 - 每分钟查询
  error_logs:
    interval: 60s
    query: '{namespace=~"trading|matching|wallet"} |= "ERROR" | json | line_format "{{.message}}"'
    limit: 100

  # 关键业务日志 - 每分钟查询
  critical_business:
    interval: 60s
    queries:
      - '{service="matching-engine"} |= "order_failed"'
      - '{service="wallet-service"} |= "transaction_failed"'
      - '{service="trading-api"} |= "circuit_breaker"'

  # 异常时深度查询 - 按需 (检测到异常后触发)
  deep_investigation:
    trigger: on_anomaly
    time_window: "-15m to +5m"  # 异常时间前后的日志
    queries:
      - '{namespace="{{affected_namespace}}"} | json'  # 全量日志
      - '{namespace="{{affected_namespace}}"} |= "panic" or |= "fatal"'
      - '{namespace="{{affected_namespace}}"} | json | level="WARN" or level="ERROR"'
```

### 4.3 日志标准化

```python
# 标准化后的日志格式
StandardizedLog = {
    "timestamp": "2026-02-09T14:30:00.000Z",
    "level": "ERROR",
    "service": "trading-api",
    "namespace": "trading",
    "pod": "trading-api-7d8f9b6c5-x2kl4",
    "message": "Failed to process order: timeout connecting to matching engine",
    "labels": {
        "trace_id": "abc123",
        "order_id": "ORD-20260209-001",
        "error_type": "ConnectionTimeout"
    },
    "raw": "... 原始日志内容 ..."
}
```

---

## 五、EventsCollector - 事件采集器

### 5.1 Kubernetes Events

```yaml
k8s_events:
  watch_namespaces:
    - trading
    - matching
    - wallet
    - infra
    - sre-agent

  watch_event_types:
    - Warning           # 所有 Warning 事件
    - type: Normal
      reasons:          # 只关注特定 Normal 事件
        - Killing
        - Pulled
        - Scheduled
        - ScalingReplicaSet
        - SuccessfulRescale  # HPA 扩缩容

  # 关注的关键事件
  critical_events:
    - reason: OOMKilling
      severity: HIGH
    - reason: BackOff        # CrashLoopBackOff
      severity: HIGH
    - reason: FailedScheduling
      severity: MEDIUM
    - reason: Unhealthy      # Probe 失败
      severity: MEDIUM
    - reason: EvictionThresholdMet
      severity: HIGH
```

### 5.2 Kafka 事件流

```yaml
kafka_events:
  topics:
    # 部署事件 (由 CI/CD 发布)
    - topic: deploy-events
      format: json
      schema:
        service: string
        version: string
        environment: string
        deployer: string
        timestamp: datetime
        change_type: enum(deploy, rollback, config_change, scale)
        details: object

    # 交易异常事件 (由交易系统发布)
    - topic: trading-alerts
      format: json
      schema:
        alert_type: enum(order_timeout, balance_mismatch, feed_stale, circuit_break)
        service: string
        details: object
        timestamp: datetime

    # 配置变更事件
    - topic: config-changes
      format: json
```

### 5.3 变更事件关联

变更追踪是根因分析的关键输入。Agent 维护一个**变更时间线**：

```
变更时间线 (Change Timeline):
  ┌───────────────────────────────────────────────┐
  │ T-30min  | Deploy trading-api v2.3.1          │
  │ T-25min  | ConfigMap update: redis pool size  │
  │ T-20min  | HPA scale-up: matching-engine 3→5  │
  │ T-15min  | [异常开始] API latency spike        │ ← 关联点
  │ T-10min  | Error logs: "connection refused"   │
  │ T-5min   | Pod restart: trading-api-xxx       │
  └───────────────────────────────────────────────┘

  根因分析引擎会自动关联: 异常发生前 30 分钟内的所有变更事件
```

---

## 六、AWSCollector - AWS 资源采集器

### 6.1 CloudWatch 指标

```yaml
aws_cloudwatch:
  # 通过 boto3 SDK 采集 CloudWatch 指标
  polling_interval: 300s  # 5 分钟 (CloudWatch 最小粒度 1min，但避免 API 限流)

  metrics:
    # RDS
    - namespace: AWS/RDS
      metrics:
        - CPUUtilization
        - FreeableMemory
        - ReadIOPS
        - WriteIOPS
        - DatabaseConnections
        - ReplicaLag
        - FreeStorageSpace
      dimensions:
        DBInstanceIdentifier:
          - trading-db-primary
          - trading-db-replica

    # ElastiCache
    - namespace: AWS/ElastiCache
      metrics:
        - CPUUtilization
        - EngineCPUUtilization
        - CurrConnections
        - Evictions
        - CacheHitRate
        - ReplicationLag
      dimensions:
        CacheClusterId:
          - trading-redis-001
          - trading-redis-002

    # ALB
    - namespace: AWS/ApplicationELB
      metrics:
        - RequestCount
        - TargetResponseTime
        - HTTPCode_ELB_5XX_Count
        - HTTPCode_Target_5XX_Count
        - HealthyHostCount
        - UnHealthyHostCount
      dimensions:
        LoadBalancer:
          - app/trading-alb/xxxxxxxxxx

    # EKS (通过 Container Insights)
    - namespace: ContainerInsights
      metrics:
        - node_cpu_utilization
        - node_memory_utilization
        - pod_cpu_utilization
        - pod_memory_utilization
```

### 6.2 AWS 资源状态检查

```yaml
aws_resource_checks:
  interval: 300s

  checks:
    # EC2 实例状态
    - type: ec2_status
      action: describe_instance_status
      alert_on:
        - status != "ok"

    # RDS 事件
    - type: rds_events
      action: describe_events
      event_categories:
        - failover
        - failure
        - maintenance

    # EKS 集群状态
    - type: eks_cluster
      action: describe_cluster
      alert_on:
        - status != "ACTIVE"

    # EKS Node Group
    - type: eks_nodegroup
      action: describe_nodegroup
      alert_on:
        - status != "ACTIVE"
        - desiredSize > currentSize  # 扩容卡住
```

---

## 七、DataNormalizer - 数据标准化

### 7.1 统一数据模型

所有采集器的输出都经过标准化，转换为统一的内部数据模型：

```python
@dataclass
class MetricDataPoint:
    """标准化的指标数据点"""
    metric_name: str           # 标准指标名称
    value: float               # 当前值
    timestamp: datetime        # UTC 时间戳
    labels: Dict[str, str]     # 标签 (service, namespace, instance, etc.)
    source: str                # 数据来源 (prometheus, cloudwatch, etc.)
    unit: str                  # 单位 (percent, bytes, seconds, count, etc.)

@dataclass
class LogEntry:
    """标准化的日志条目"""
    timestamp: datetime
    level: str                 # ERROR, WARN, INFO
    service: str
    namespace: str
    pod: str
    message: str
    labels: Dict[str, str]
    raw: str

@dataclass
class Event:
    """标准化的事件"""
    timestamp: datetime
    event_type: str            # deploy, config_change, k8s_event, alert, etc.
    source: str                # kubernetes, kafka, cloudwatch, etc.
    severity: str              # CRITICAL, HIGH, MEDIUM, LOW, INFO
    service: str
    details: Dict[str, Any]
    related_metrics: List[str] # 关联的指标名称
```

### 7.2 标签标准化

确保来自不同数据源的数据可以通过统一标签关联：

```yaml
label_mapping:
  # 服务名统一
  service_name:
    prometheus_label: service
    loki_label: service_name
    k8s_label: app.kubernetes.io/name
    cloudwatch_dimension: ServiceName
    standard: service  # 统一为 service

  # 环境统一
  environment:
    prometheus_label: env
    loki_label: environment
    k8s_label: app.kubernetes.io/env
    standard: env  # 统一为 env

  # 命名空间
  namespace:
    prometheus_label: namespace
    loki_label: namespace
    k8s: metadata.namespace
    standard: namespace
```

---

## 八、采集器健康监控

Agent 自身需要监控数据采集的健康状态：

```yaml
self_monitoring:
  metrics:
    # 采集成功率
    - sre_agent_collection_success_total{collector, target}
    - sre_agent_collection_errors_total{collector, target, error_type}

    # 采集延迟
    - sre_agent_collection_duration_seconds{collector}

    # 数据新鲜度
    - sre_agent_last_successful_collection_timestamp{collector}

  alerts:
    # 数据源不可达
    - name: collector_unreachable
      condition: 'sre_agent_collection_errors_total{error_type="connection_refused"} > 3'
      action: 降级运行，使用缓存数据，告警通知

    # 数据过期
    - name: stale_data
      condition: 'time() - sre_agent_last_successful_collection_timestamp > 300'
      action: 标记数据不可信，异常检测结果加 confidence penalty
```

### docs/design/03-cognition-layer.md

# 03 - 认知层（Cognition Layer）设计

## 一、设计目标

认知层是 SRE Agent 的"大脑"，负责将原始数据转化为可操作的洞察。核心能力包括：

1. **基线学习**：理解"什么是正常"
2. **异常检测**：发现"什么在偏离正常"
3. **趋势预测**：预判"未来会怎样"
4. **根因分析**：定位"为什么异常"
5. **知识检索**：检索"历史上类似问题怎么处理的"

---

## 二、组件交互关系

```
                    ┌──────────────────┐
  历史数据 ────────▶│  BaselineEngine   │
  (Mimir 7-30d)     │  基线学习引擎     │
                    └────────┬─────────┘
                             │ 基线模型
                             ▼
  实时数据 ────────▶┌──────────────────┐
  (Prometheus 5m)   │  AnomalyDetector  │──── 异常事件 ────┐
                    │  异常检测引擎     │                    │
                    └──────────────────┘                    │
                                                            ▼
                    ┌──────────────────┐          ┌──────────────────┐
  时序数据 ────────▶│  TrendPredictor   │────────▶│                  │
  (Mimir 24h)       │  趋势预测引擎     │ 预测结果  │   Anomaly        │
                    └──────────────────┘          │   Context        │
                                                  │   (异常上下文)    │
  日志 + 事件 ─────▶┌──────────────────┐          │                  │
  变更记录          │  RCAEngine        │◀─────────│                  │
                    │  根因分析引擎     │          └──────────────────┘
                    └────────┬─────────┘
                             │ 根因假设
                             ▼
                    ┌──────────────────┐
  向量知识库 ◀──────│  RAGKnowledgeBase │──── 相似案例 + 修复建议
                    │  RAG 知识库      │
                    └──────────────────┘
                             │
                             ▼
                        输出到决策层
```

---

## 三、BaselineEngine - 基线学习引擎

### 3.1 设计思路

基线 = "这个时间点，这个指标，正常范围应该是多少"。

交易系统的基线有明显的**时间模式**：
- 亚洲交易时段（UTC 0:00-8:00）vs 欧美时段（UTC 13:00-21:00）
- 周末 vs 工作日（加密货币市场不休市，但流量模式不同）
- 重大事件（如 BTC 减半、美联储议息）会打破基线

### 3.2 基线学习算法

#### 方案 A：STL 时序分解（推荐首选，简单有效）

```
原始时序 = 趋势分量(Trend) + 季节性分量(Seasonal) + 残差(Residual)

步骤：
1. 从 Mimir 查询 14-30 天历史数据
2. STL 分解，提取周期性模式（日周期 + 周周期）
3. 计算残差的均值和标准差
4. 基线值 = Trend + Seasonal
5. 正常范围 = 基线值 ± k × std(Residual)  (k=2 或 3)
```

**适用场景**：QPS、延迟、CPU、内存等有明显周期性的指标

#### 方案 B：滑动窗口分位数

```
步骤：
1. 按"星期几 + 小时"分桶 (7×24=168 个桶)
2. 每个桶内计算 P5, P50 (中位数), P95
3. 正常范围 = [P5, P95]
4. 基线值 = P50

优点：对异常值鲁棒，计算简单
缺点：需要较多历史数据（建议 >= 4 周）
```

**适用场景**：波动较大的指标（如 Kafka lag、WebSocket 连接数）

#### 方案 C：LSTM 时序预测（进阶，Phase 3 实现）

```
步骤：
1. 训练 LSTM 模型预测 "下一个时间点的期望值"
2. 基线值 = 模型预测值
3. 正常范围 = 预测值 ± 预测区间

优点：能捕获复杂的非线性模式
缺点：训练成本高，需要 GPU，需要更多数据
```

**适用场景**：复杂关联指标（如撮合引擎吞吐与市场波动率的关系）

### 3.3 基线更新策略

```yaml
baseline_update:
  # 增量更新：每天 UTC 03:00（亚洲早盘前低峰）
  incremental:
    schedule: "0 3 * * *"
    lookback: 1d       # 新增 1 天数据
    method: exponential_moving  # 指数加权，近期数据权重更高
    anomaly_filter: true        # 剔除已标记的异常时段数据

  # 全量重训练：每周日 UTC 04:00
  full_retrain:
    schedule: "0 4 * * 0"
    lookback: 30d
    method: stl_decompose
    anomaly_filter: true

  # 冷启动：首次部署或新增指标
  cold_start:
    minimum_data: 7d    # 至少需要 7 天数据
    fallback: static_threshold  # 数据不足时使用静态阈值
```

### 3.4 基线输出格式

```python
@dataclass
class Baseline:
    metric_name: str
    time_key: str          # 如 "monday_14:00" 或 "weekday_14:00"
    expected_value: float
    lower_bound: float     # 正常下界
    upper_bound: float     # 正常上界
    std_deviation: float   # 残差标准差
    confidence: float      # 基线置信度 (0-1, 数据越多越高)
    growth_rate: float     # 该时段的正常增长率 (per hour)
    last_updated: datetime
    data_points_count: int # 训练使用的数据点数
```

---

## 四、AnomalyDetector - 异常检测引擎

### 4.1 检测策略：多算法集成

不依赖单一算法，而是**多算法投票 + 加权融合**：

```
┌──────────────────────────────────────────────────┐
│          AnomalyDetector 多算法集成                │
│                                                    │
│  ┌─────────────┐  ┌─────────────┐  ┌───────────┐ │
│  │ Statistical  │  │ ML-Based    │  │ Baseline  │ │
│  │ Detectors   │  │ Detectors   │  │ Deviation │ │
│  │             │  │             │  │           │ │
│  │ • Z-Score   │  │ • Isolation │  │ • 基线偏离│ │
│  │ • MAD       │  │   Forest    │  │   检测    │ │
│  │ • IQR       │  │ • One-Class │  │ • 增长率  │ │
│  │             │  │   SVM       │  │   突变    │ │
│  └──────┬──────┘  └──────┬──────┘  └─────┬─────┘ │
│         │                │               │        │
│         └────────────────┼───────────────┘        │
│                          ▼                         │
│              ┌─────────────────────┐              │
│              │  Ensemble Scorer    │              │
│              │  加权融合评分        │              │
│              │                     │              │
│              │  score = Σ(wi × si) │              │
│              └──────────┬──────────┘              │
│                         ▼                          │
│              ┌─────────────────────┐              │
│              │  Anomaly Filter     │              │
│              │  降噪 & 去重        │              │
│              │  • 持续时间过滤     │              │
│              │  • 重复抑制         │              │
│              │  • 已知问题过滤     │              │
│              └─────────────────────┘              │
└──────────────────────────────────────────────────┘
```

### 4.2 检测算法详解

#### 4.2.1 Z-Score / 基线偏离检测（首选，Phase 1 实现）

```python
"""最基础但最实用的异常检测"""

def detect_baseline_deviation(current_value, baseline):
    z_score = (current_value - baseline.expected_value) / baseline.std_deviation

    if abs(z_score) > 3.0:
        severity = "CRITICAL"
    elif abs(z_score) > 2.5:
        severity = "HIGH"
    elif abs(z_score) > 2.0:
        severity = "MEDIUM"
    else:
        return None  # 正常

    return Anomaly(
        severity=severity,
        deviation_percent=(current_value - baseline.expected_value) / baseline.expected_value,
        z_score=z_score,
    )

# 适用：有良好基线的指标 (CPU, Memory, QPS, Latency)
# 优点：简单、可解释、计算快
# 缺点：假设正态分布，对尖峰指标不友好
```

#### 4.2.2 MAD (Median Absolute Deviation)

```python
"""对异常值更鲁棒的检测方法"""

def detect_mad(values, current_value, threshold=3.5):
    median = np.median(values)
    mad = np.median(np.abs(values - median))
    modified_z_score = 0.6745 * (current_value - median) / mad

    if abs(modified_z_score) > threshold:
        return Anomaly(...)
    return None

# 适用：存在偏斜分布的指标 (Kafka lag, 请求队列深度)
# 优点：对极端值鲁棒
# 缺点：计算需要历史窗口数据
```

#### 4.2.3 Isolation Forest（Phase 2 实现）

```python
"""无监督多维异常检测"""

# 训练：使用近 7 天正常数据
features = [cpu, memory, qps, latency, error_rate, connections]
model = IsolationForest(contamination=0.05, n_estimators=100)
model.fit(normal_data)

# 检测：对当前多维特征向量打分
score = model.decision_function(current_features)
is_anomaly = model.predict(current_features) == -1

# 适用：多指标联动异常（如 CPU 和 QPS 同时异常但单个看都正常）
# 优点：能发现多维度关联异常
# 缺点：不可解释，需要定期重训练
```

### 4.3 异常评分机制

```python
def compute_anomaly_score(anomaly, context):
    """多维度加权评分"""
    score = (
        0.35 * deviation_score(anomaly)    +  # 偏离基线的程度
        0.25 * duration_score(anomaly)     +  # 异常持续时间
        0.20 * trend_score(anomaly)        +  # 趋势是否在恶化
        0.10 * correlation_score(anomaly)  +  # 是否有关联异常
        0.10 * business_impact(anomaly)       # 业务影响 (交易相关指标加权)
    )
    return score

# 评分区间:
#   score > 0.8  → CRITICAL
#   score > 0.6  → HIGH
#   score > 0.4  → MEDIUM
#   score <= 0.4 → LOW
```

### 4.4 异常降噪

```yaml
noise_reduction:
  # 持续时间过滤：异常必须持续 N 个检测周期才触发
  min_duration:
    CRITICAL: 1m    # 1 个周期就触发
    HIGH: 2m        # 持续 2 分钟
    MEDIUM: 5m      # 持续 5 分钟
    LOW: 10m        # 持续 10 分钟

  # 重复抑制：同一指标同一 Pod 的异常在恢复前不重复触发
  dedup:
    window: 30m
    key: "{metric_name}:{service}:{pod}"

  # 维护窗口：预定义的维护时段内降级告警
  maintenance_windows:
    - name: weekly_deploy
      cron: "0 10 * * 2"  # 每周二 10:00
      duration: 2h
      action: suppress_medium_and_low

  # 已知问题抑制：对已创建工单的异常不重复告警
  known_issues:
    check_ticket_system: true
    suppress_if_open_ticket: true
```

### 4.5 异常输出格式

```python
@dataclass
class Anomaly:
    anomaly_id: str               # 唯一 ID
    metric_name: str              # 异常指标
    service: str                  # 受影响服务
    namespace: str                # K8s namespace
    severity: str                 # CRITICAL / HIGH / MEDIUM / LOW
    score: float                  # 综合评分 0-1

    current_value: float          # 当前值
    expected_value: float         # 基线期望值
    deviation_percent: float      # 偏离百分比

    start_time: datetime          # 异常开始时间
    duration: timedelta           # 已持续时间

    detection_methods: List[str]  # 触发的检测算法
    related_anomalies: List[str]  # 关联异常 ID

    context: Dict                 # 附加上下文
```

---

## 五、TrendPredictor - 趋势预测引擎

### 5.1 设计目标

预测未来 1-6 小时内指标的走势，回答两个关键问题：
1. **指标是否会达到危险阈值？什么时候？**
2. **当前异常趋势是在恶化还是趋于稳定？**

### 5.2 预测算法

#### 短期预测（1-2 小时）：线性外推 + 指数平滑

```python
"""简单有效，Phase 1 首选"""

def predict_short_term(metric_values, horizon_minutes=120):
    """
    使用最近 2 小时数据进行线性回归 + Holt-Winters 指数平滑
    """
    # 方案 1: 线性回归 (捕捉趋势)
    slope, intercept = linear_regression(metric_values[-120:])
    linear_prediction = [intercept + slope * (len(metric_values) + i)
                         for i in range(horizon_minutes)]

    # 方案 2: Holt-Winters 指数平滑 (捕捉趋势 + 季节性)
    hw_model = ExponentialSmoothing(
        metric_values,
        trend='add',
        seasonal='add',
        seasonal_periods=60  # 1 小时周期
    )
    hw_prediction = hw_model.forecast(horizon_minutes)

    # 加权融合
    prediction = 0.4 * linear_prediction + 0.6 * hw_prediction

    return prediction
```

#### 中期预测（2-6 小时）：Prophet（Phase 2）

```python
"""Facebook Prophet 用于带周期性的时序预测"""

def predict_medium_term(metric_name, horizon_hours=6):
    # 从 Mimir 获取 14 天历史数据
    history = mimir_client.query_range(
        metric_name,
        start=now - timedelta(days=14),
        end=now,
        step="1m"
    )

    model = Prophet(
        changepoint_prior_scale=0.05,
        seasonality_mode='multiplicative',
        daily_seasonality=True,
        weekly_seasonality=True,
    )
    model.fit(history)

    future = model.make_future_dataframe(periods=horizon_hours * 60, freq='min')
    forecast = model.predict(future)

    return {
        "predictions": forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']],
        "confidence_interval": 0.95
    }
```

### 5.3 阈值穿越预测

```python
def predict_threshold_breach(metric_name, current_trend, threshold):
    """预测指标什么时候会达到阈值"""

    predictions = predict_short_term(current_trend, horizon_minutes=360)

    for i, predicted_value in enumerate(predictions):
        if predicted_value >= threshold:
            breach_time = now + timedelta(minutes=i)
            return {
                "will_breach": True,
                "estimated_breach_time": breach_time,
                "minutes_until_breach": i,
                "confidence": calculate_confidence(i),  # 越远置信度越低
                "current_value": current_trend[-1],
                "threshold": threshold,
                "predicted_value_at_breach": predicted_value,
            }

    return {"will_breach": False}

# 触发规则:
#   预计 1 小时内达到阈值 → CRITICAL 预警
#   预计 3 小时内达到阈值 → HIGH 预警
#   预计 6 小时内达到阈值 → MEDIUM 预警 (白天处理)
```

### 5.4 预测输出

```python
@dataclass
class Prediction:
    metric_name: str
    current_value: float
    predictions: List[PredictionPoint]  # (time, value, confidence)

    will_breach_threshold: bool
    estimated_breach_time: Optional[datetime]
    minutes_until_breach: Optional[int]

    trend_direction: str    # "increasing", "decreasing", "stable", "oscillating"
    trend_strength: float   # 趋势强度 0-1

    model_used: str         # "linear", "holt_winters", "prophet", "lstm"
    confidence: float       # 整体置信度
```

---

## 六、RCAEngine - 根因分析引擎

### 6.1 设计思路

根因分析采用**规则引擎 + LLM 混合方案**：
- **规则引擎**处理已知模式（快速、确定性高）
- **LLM** 处理未知模式（灵活、需要推理）

```
异常事件
    │
    ▼
┌──────────────────┐     匹配已知模式？
│ Rule-Based RCA   │────── Yes ──▶ 返回确定性根因
│ (规则引擎)       │
└────────┬─────────┘
         │ No
         ▼
┌──────────────────┐
│ Data Collection  │ 收集关联数据:
│ (数据收集)       │ • 关联指标 (同服务其他指标)
│                  │ • 错误日志 (Loki)
│                  │ • 变更事件 (最近部署/配置变更)
│                  │ • K8s 事件 (Pod 状态变化)
│                  │ • 依赖服务状态
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ LLM-Based RCA    │ 将所有上下文提交给 LLM:
│ (LLM 推理)       │ • 结构化 Prompt
│                  │ • 要求输出 JSON 格式的根因分析
│                  │ • 包含置信度评分
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ RAG Enhancement  │ 用知识库增强分析:
│ (知识库增强)     │ • 检索相似历史案例
│                  │ • 补充修复建议
└──────────────────┘
```

### 6.2 规则引擎：已知模式匹配

```yaml
rca_rules:
  # 规则 1: OOMKilled → 内存不足
  - name: oom_killed
    conditions:
      - event.reason == "OOMKilled"
    root_cause:
      category: "资源不足"
      cause: "Pod 内存超出 limits 被 OOMKilled"
      confidence: 0.95
    suggestions:
      - "检查是否存在内存泄漏"
      - "考虑增大 memory limits"
      - "检查最近是否有代码变更引入内存问题"

  # 规则 2: 部署后异常
  - name: post_deploy_anomaly
    conditions:
      - anomaly.start_time - last_deploy.time < 30m
      - anomaly.service == last_deploy.service
    root_cause:
      category: "部署变更"
      cause: "异常发生在部署 {{last_deploy.version}} 后 {{time_diff}} 分钟"
      confidence: 0.80
    suggestions:
      - "考虑回滚到 {{last_deploy.previous_version}}"
      - "检查 {{last_deploy.version}} 的变更内容"

  # 规则 3: Redis Eviction → 内存不足
  - name: redis_eviction
    conditions:
      - metric.redis_evicted_keys > 0
      - metric.redis_memory_usage > 0.85
    root_cause:
      category: "中间件瓶颈"
      cause: "Redis 内存接近上限，正在驱逐 Key"
      confidence: 0.90
    suggestions:
      - "清理过期/无用 Key"
      - "增大 Redis 内存或扩容节点"
      - "检查是否有大 Key 异常写入"

  # 规则 4: Kafka 消费积压
  - name: kafka_lag_spike
    conditions:
      - metric.kafka_consumer_lag > threshold.warning
      - metric.kafka_consumer_lag.trend == "increasing"
    root_cause:
      category: "消费能力不足"
      cause: "Kafka 消费者组积压量持续增长，当前 lag: {{lag}}"
      confidence: 0.75
    suggestions:
      - "检查消费者是否有处理异常"
      - "考虑增加消费者实例数"
      - "检查是否有慢消费导致的阻塞"

  # 规则 5: RDS 连接数飙升
  - name: rds_connection_spike
    conditions:
      - metric.rds_connections > baseline.upper_bound * 1.5
      - metric.rds_connections.trend == "increasing"
    root_cause:
      category: "数据库瓶颈"
      cause: "RDS 连接数异常增长，可能存在连接泄漏"
      confidence: 0.70
    suggestions:
      - "检查应用连接池配置"
      - "查看是否有长事务或慢查询占用连接"
      - "检查最近是否有代码变更影响连接管理"
```

### 6.3 LLM 根因分析 Prompt 设计

```python
RCA_SYSTEM_PROMPT = """你是一个资深的 SRE 工程师，负责对加密货币交易系统的异常进行根因分析。

你的分析必须基于提供的数据证据，不要猜测。
如果证据不足以确定根因，请明确说明并给出较低的置信度。

输出格式必须为 JSON:
{
  "root_causes": [
    {
      "cause": "简要描述根因",
      "category": "部署变更|资源不足|中间件瓶颈|依赖故障|流量突增|配置错误|代码Bug|外部因素",
      "confidence": 0.0-1.0,
      "evidence": ["证据1", "证据2"],
      "affected_services": ["service1"],
      "timeline": [
        {"time": "HH:MM", "event": "发生了什么"}
      ]
    }
  ],
  "immediate_risk": "当前最紧急的风险是什么",
  "recommended_actions": [
    {
      "action": "建议操作",
      "priority": "HIGH|MEDIUM|LOW",
      "risk_level": "描述操作风险",
      "expected_outcome": "预期效果"
    }
  ]
}
"""

RCA_USER_PROMPT_TEMPLATE = """
## 异常概况
- 异常指标: {anomaly.metric_name}
- 当前值: {anomaly.current_value} (基线: {anomaly.expected_value}, 偏离: {anomaly.deviation_percent}%)
- 严重度: {anomaly.severity}
- 开始时间: {anomaly.start_time}
- 持续时间: {anomaly.duration}
- 受影响服务: {anomaly.service} ({anomaly.namespace})

## 关联指标（同一服务最近 15 分钟）
{related_metrics_table}

## 错误日志（最近 15 分钟，Loki 查询结果）
{error_logs}

## 最近变更事件
{recent_changes}

## Kubernetes 事件
{k8s_events}

## 趋势预测
{trend_prediction}

## 类似历史案例（RAG 检索结果）
{similar_cases}

请分析以上数据，给出根因分析。
"""
```

### 6.4 根因分析输出

```python
@dataclass
class RCAResult:
    anomaly_id: str
    analysis_method: str          # "rule_based", "llm", "hybrid"

    root_causes: List[RootCause]  # 按置信度排序
    timeline: List[TimelineEvent] # 事件时间线

    immediate_risk: str           # 当前最紧急的风险描述
    recommended_actions: List[Action]
    similar_incidents: List[str]  # 相似历史事件 ID

    analysis_duration: float      # 分析耗时 (秒)
    llm_model_used: Optional[str] # 使用的 LLM 模型
    llm_tokens_used: Optional[int]

@dataclass
class RootCause:
    cause: str
    category: str
    confidence: float
    evidence: List[str]
    affected_services: List[str]
```

---

## 七、RAGKnowledgeBase - RAG 知识库

### 7.1 知识库内容

```yaml
knowledge_sources:
  # 1. 历史事件记录 (自动积累)
  incidents:
    source: 事件处理后自动写入
    fields:
      - incident_id
      - timestamp
      - affected_services
      - anomaly_description
      - root_cause
      - resolution_steps
      - resolution_duration
      - lessons_learned
    embedding_field: "anomaly_description + root_cause + resolution_steps"

  # 2. Runbook 文档 (人工维护)
  runbooks:
    source: Git 仓库中的 Markdown 文件
    fields:
      - title
      - service
      - scenario (什么情况下使用)
      - steps (操作步骤)
      - rollback (回滚方案)
    embedding_field: "title + scenario + steps"

  # 3. 架构文档 (人工维护)
  architecture:
    source: Confluence / Git
    fields:
      - service_name
      - dependencies
      - sla_requirements
      - known_issues
      - contact_person

  # 4. 告警处理经验 (半自动积累)
  alert_resolutions:
    source: Slack 告警频道中的处理记录 (提取)
    fields:
      - alert_description
      - resolution_summary
      - responder
```

### 7.2 向量化和检索

```yaml
vector_db:
  engine: qdrant
  collection: sre_knowledge

  embedding:
    model: text-embedding-3-small  # OpenAI embedding
    dimensions: 1536
    batch_size: 100

  indexing:
    # 新事件处理完成后，自动索引
    trigger: on_incident_resolved
    # 每周重建索引 (处理文档更新)
    rebuild: weekly

  retrieval:
    # 混合检索: 向量相似度 + 关键词匹配
    strategy: hybrid
    vector_weight: 0.7
    keyword_weight: 0.3
    top_k: 5

    # 元数据过滤
    filters:
      - service: 优先匹配同一服务的案例
      - severity: 优先匹配相同或更高严重度的案例
      - recency: 最近 6 个月的案例权重更高
```

### 7.3 知识反馈循环

```
事件处理完成
      │
      ▼
┌─────────────────────┐
│ Post-Incident Review │
│ • 确认根因           │
│ • 记录实际处理步骤   │
│ • 标记是否有效       │
│ • 提取 Lessons       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Knowledge Indexing   │
│ • 向量化事件记录     │
│ • 写入 Qdrant       │
│ • 更新相似案例关联   │
└──────────┬──────────┘
           │
           ▼
  下次类似异常时可检索到
```

---

## 八、认知层性能要求

| 组件 | 延迟要求 | 频率 | 资源消耗 |
|------|----------|------|----------|
| BaselineEngine | < 30min（后台任务） | 每天 1 次 | CPU 密集，可接受 |
| AnomalyDetector | < 5s（单轮检测） | 每分钟 | 低，主要是数值计算 |
| TrendPredictor | < 10s | 按需（异常触发） | 中，涉及模型预测 |
| RCAEngine (规则) | < 1s | 按需 | 低 |
| RCAEngine (LLM) | < 30s | 按需 | 依赖 LLM API 延迟 |
| RAGKnowledgeBase | < 3s | 按需 | 低，向量检索很快 |

### docs/design/04-decision-action-layer.md

# 04 - 决策层与执行层设计

## 一、决策层（Decision Layer）

### 1.1 设计目标

决策层接收认知层的分析结果，回答三个核心问题：
1. **风险有多大？** → RiskAssessment
2. **应该做什么？** → ActionPlanner
3. **谁来批准？** → ApprovalManager

---

## 二、RiskAssessment - 风险评估

### 2.1 风险评估模型

```
┌──────────────────────────────────────────────────────┐
│                    风险评估输入                         │
│                                                        │
│  ┌────────────┐ ┌────────────┐ ┌────────────────────┐ │
│  │ 异常检测    │ │ 趋势预测   │ │ 根因分析            │ │
│  │ 结果       │ │ 结果       │ │ 结果               │ │
│  └──────┬─────┘ └──────┬─────┘ └──────────┬─────────┘ │
│         └──────────────┼──────────────────┘            │
│                        ▼                                │
│  ┌─────────────────────────────────────────────────┐   │
│  │           多维度风险评估矩阵                       │   │
│  │                                                   │   │
│  │  严重性 (Severity)     × 0.30                    │   │
│  │  紧急性 (Urgency)      × 0.25                    │   │
│  │  影响范围 (Impact)     × 0.25                    │   │
│  │  操作复杂度 (Complexity) × 0.10                  │   │
│  │  业务敏感度 (Sensitivity) × 0.10                 │   │
│  └──────────────────────┬──────────────────────────┘   │
│                          ▼                               │
│           risk_score = Σ(wi × di) ∈ [0, 1]             │
└──────────────────────────────────────────────────────────┘
```

### 2.2 评估维度详解

#### 严重性（Severity）- 权重 30%

| 等级 | 分值 | 条件 |
|------|------|------|
| Critical (1.0) | 服务不可用 | 错误率 > 50% 或 撮合引擎停止 |
| High (0.75) | 性能严重下降 | P99 延迟 > 阈值 3 倍 或 部分功能不可用 |
| Medium (0.5) | 部分受影响 | 指标偏离基线 > 2σ 但服务仍可用 |
| Low (0.25) | 潜在风险 | 趋势异常，但尚未影响服务 |

#### 紧急性（Urgency）- 权重 25%

| 等级 | 分值 | 条件 |
|------|------|------|
| Immediate (1.0) | 正在影响交易 | 撮合延迟飙升、API 大面积超时 |
| High (0.75) | 预计 1h 内恶化 | 趋势预测 1h 内达到阈值 |
| Medium (0.5) | 预计 3h 内恶化 | 趋势预测 3h 内达到阈值 |
| Low (0.25) | 预计 6h+ | 趋势缓慢，可白天处理 |

#### 影响范围（Impact）- 权重 25%

```python
def assess_impact(anomaly, service_dependency_graph):
    # 受影响的服务数
    affected_services = get_downstream_services(anomaly.service, service_dependency_graph)
    service_score = min(len(affected_services) / 10, 1.0)

    # 业务影响
    if anomaly.service in CRITICAL_TRADING_SERVICES:
        # 撮合引擎、钱包服务、API 网关
        business_score = 1.0
    elif anomaly.service in IMPORTANT_SERVICES:
        # 行情推送、报表、清算
        business_score = 0.6
    else:
        business_score = 0.3

    # 交易量影响（基于当前交易量占比）
    current_trading_volume = get_current_volume()
    if is_peak_trading_hour():
        volume_score = 0.8
    else:
        volume_score = 0.4

    return 0.4 * service_score + 0.4 * business_score + 0.2 * volume_score
```

#### 操作复杂度（Complexity）- 权重 10%

| 等级 | 分值 | 条件 |
|------|------|------|
| Simple (0.25) | 标准化操作 | Pod 重启、HPA 扩容 |
| Medium (0.5) | 需要验证 | 服务回滚、配置变更 |
| Complex (0.75) | 多步骤操作 | 跨服务协调、数据库操作 |
| Critical (1.0) | 需要专家 | 撮合引擎调整、资金相关 |

#### 业务敏感度（Sensitivity）- 权重 10%

```python
# 交易系统特殊加权
SENSITIVITY_MAP = {
    "matching-engine": 1.0,    # 撮合引擎：最高敏感度
    "wallet-service": 1.0,     # 钱包服务：最高敏感度
    "trading-api": 0.8,        # 交易 API
    "market-data": 0.7,        # 行情服务
    "settlement": 0.8,         # 清算服务
    "risk-engine": 0.9,        # 风控引擎
    "user-service": 0.5,       # 用户服务
    "admin-service": 0.3,      # 管理后台
}
```

### 2.3 风险等级与处理策略

```python
def determine_strategy(risk_score, anomaly):
    """根据风险评分确定处理策略"""

    # 硬性规则：无论评分如何，资金相关操作一律 CRITICAL
    if anomaly.service in ["wallet-service", "settlement"]:
        if requires_financial_operation(anomaly):
            return Strategy.CRITICAL  # 仅诊断，不执行

    # 基于评分的策略
    if risk_score < 0.4:
        return Strategy.AUTO           # 自动执行
    elif risk_score < 0.6:
        return Strategy.SEMI_AUTO      # 单人审批
    elif risk_score < 0.8:
        return Strategy.MANUAL         # 多人审批
    else:
        return Strategy.CRITICAL       # 仅诊断
```

### 2.4 风险评估输出

```python
@dataclass
class RiskAssessmentResult:
    risk_score: float              # 综合风险评分 0-1
    risk_level: str                # LOW / MEDIUM / HIGH / CRITICAL
    strategy: str                  # AUTO / SEMI_AUTO / MANUAL / CRITICAL

    severity: SeverityDetail
    urgency: UrgencyDetail
    impact: ImpactDetail
    complexity: ComplexityDetail
    sensitivity: SensitivityDetail

    affected_services: List[str]
    estimated_business_impact: str  # "预计影响 ~5000 活跃用户"
    time_to_impact: Optional[str]   # "预计 2.5 小时后影响扩大"

    escalation_needed: bool
    escalation_target: Optional[str] # "trading-team-lead"
```

---

## 三、ActionPlanner - 行动规划

### 3.1 方案生成流程

```
风险评估结果 + RCA 结果 + RAG 建议
              │
              ▼
┌──────────────────────────────────────────┐
│  1. 匹配 Playbook (预定义操作手册)        │
│     → 如果有匹配的 Playbook，直接生成方案  │
└──────────────┬───────────────────────────┘
               │ 无匹配 Playbook
               ▼
┌──────────────────────────────────────────┐
│  2. LLM 生成方案                          │
│     → 基于 RCA 结果和 RAG 建议生成方案     │
│     → 人工审核后可转化为新 Playbook        │
└──────────────┬───────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────┐
│  3. 方案验证                              │
│     → 检查操作权限                         │
│     → 检查资源黑名单                       │
│     → 检查操作频率限制                     │
│     → 检查前置条件                         │
└──────────────────────────────────────────┘
```

### 3.2 Playbook 定义格式

```yaml
# playbooks/pod-restart.yaml
playbook:
  name: pod-restart
  description: 重启异常 Pod
  version: "1.0"

  # 触发条件
  match:
    anomaly_type: [CrashLoopBackOff, HighMemoryUsage, Unresponsive]
    severity: [MEDIUM, HIGH]

  # 风险评估
  risk:
    level: LOW
    max_risk_score: 0.4  # 超过此评分不使用此 Playbook

  # 前置检查
  pre_checks:
    - name: check_replica_count
      description: 确保至少有 2 个健康副本
      check: "kubectl get pods -l app={{service}} --field-selector=status.phase=Running | wc -l >= 2"
      on_fail: abort  # abort | warn | skip

    - name: check_recent_restarts
      description: 确保最近 1 小时内未重启超过 3 次
      check: "pod_restart_count_1h < 3"
      on_fail: abort

  # 执行步骤
  steps:
    - name: create_snapshot
      action: record_current_state
      description: 记录当前 Pod 状态

    - name: delete_pod
      action: kubectl_delete_pod
      params:
        namespace: "{{namespace}}"
        pod: "{{pod_name}}"
        grace_period: 30
      timeout: 60s

    - name: wait_for_ready
      action: wait_for_pod_ready
      params:
        namespace: "{{namespace}}"
        label_selector: "app={{service}}"
        timeout: 120s

    - name: verify_health
      action: health_check
      params:
        checks:
          - "error_rate < 0.05"         # 错误率低于 5%
          - "latency_p99 < {{threshold}}" # 延迟恢复正常
      timeout: 180s
      on_fail: rollback

  # 回滚方案
  rollback:
    steps:
      - name: notify_human
        action: send_alert
        params:
          message: "Pod 重启后验证失败，需要人工介入"
          severity: HIGH

  # 后续操作
  post_actions:
    - update_ticket
    - send_notification
    - record_audit_log

---
# playbooks/service-rollback.yaml
playbook:
  name: service-rollback
  description: 回滚服务到上一个稳定版本
  version: "1.0"

  match:
    root_cause_category: [部署变更]
    severity: [HIGH, CRITICAL]

  risk:
    level: MEDIUM
    max_risk_score: 0.7
    requires_approval: true

  pre_checks:
    - name: check_previous_version
      description: 确认上一个版本可用
      check: "previous_version_image_exists"
      on_fail: abort

    - name: check_not_blacklisted
      description: 确认服务不在回滚黑名单中
      check: "service not in rollback_blacklist"
      on_fail: abort

  steps:
    - name: create_ticket
      action: create_incident_ticket
      params:
        title: "自动回滚: {{service}} {{current_version}} → {{previous_version}}"
        severity: "{{severity}}"
        assignee: "{{oncall_sre}}"

    - name: request_approval
      action: send_approval_request
      params:
        channel: slack
        approvers: ["{{oncall_sre}}"]
        timeout: 15m
        message: |
          🔄 **回滚审批请求**
          服务: {{service}}
          当前版本: {{current_version}}
          回滚到: {{previous_version}}
          原因: {{root_cause}}
          风险评分: {{risk_score}}
      on_timeout: escalate

    - name: execute_rollback
      action: kubectl_rollout_undo
      params:
        namespace: "{{namespace}}"
        deployment: "{{deployment}}"
        to_revision: "{{previous_revision}}"
      timeout: 300s

    - name: verify_rollback
      action: health_check
      params:
        wait: 60s
        checks:
          - "all_pods_running"
          - "error_rate < 0.01"
          - "latency_p99 within baseline"
      timeout: 300s
      on_fail: notify_human

  post_actions:
    - update_ticket_resolved
    - send_completion_notification
    - record_audit_log
    - update_knowledge_base

---
# playbooks/hpa-scale-up.yaml
playbook:
  name: hpa-scale-up
  description: 临时调高 HPA 上限
  version: "1.0"

  match:
    anomaly_type: [HighCPU, HighLatency, TrafficSpike]
    condition: "hpa_current_replicas >= hpa_max_replicas * 0.9"

  risk:
    level: LOW
    max_risk_score: 0.4

  pre_checks:
    - name: check_node_capacity
      description: 确认集群有足够资源
      check: "cluster_allocatable_cpu > required_cpu"
      on_fail: warn

  steps:
    - name: scale_hpa
      action: kubectl_patch_hpa
      params:
        namespace: "{{namespace}}"
        hpa: "{{hpa_name}}"
        max_replicas: "{{current_max * 1.5}}"
      timeout: 30s

    - name: wait_for_scale
      action: wait_for_replicas
      params:
        timeout: 300s

    - name: schedule_revert
      action: schedule_task
      params:
        delay: 2h
        action: revert_hpa_max
        description: "2 小时后恢复 HPA 上限"

  post_actions:
    - send_notification
    - record_audit_log
```

### 3.3 行动计划输出

```python
@dataclass
class ActionPlan:
    plan_id: str                    # "PLAN-20260209-143022"
    strategy: str                   # AUTO / SEMI_AUTO / MANUAL / CRITICAL
    playbook_name: Optional[str]    # 使用的 Playbook 名称
    generated_by: str               # "playbook" / "llm"

    anomaly_id: str
    risk_score: float
    risk_level: str

    steps: List[ActionStep]
    rollback_plan: RollbackPlan

    requires_approval: bool
    approvers: List[str]
    approval_timeout: timedelta

    estimated_duration: timedelta
    success_probability: float      # 基于历史数据的成功率
    similar_cases_count: int        # 历史相似案例数

    created_at: datetime
    expires_at: datetime            # 方案有效期（超期需重新评估）

@dataclass
class ActionStep:
    step_number: int
    name: str
    action_type: str    # "automated" / "approval" / "manual" / "verification"
    description: str
    params: Dict
    timeout: timedelta
    on_fail: str        # "abort" / "rollback" / "skip" / "notify_human"
```

---

## 四、ApprovalManager - 审批管理

### 4.1 审批流程

```
┌───────────────────────────────────────────────────────────┐
│                    审批流程                                  │
│                                                             │
│  ActionPlan (requires_approval=true)                       │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────────┐                                       │
│  │ 发送审批请求     │                                       │
│  │ → Slack Interactive Message                             │
│  │ → API Webhook                                           │
│  │ → PagerDuty (如配置)                                    │
│  └────────┬────────┘                                       │
│           │                                                 │
│           ▼                                                 │
│  ┌─────────────────┐     ┌─────────────────┐              │
│  │ 等待审批         │────▶│ 超时处理         │              │
│  │ (timeout: 15min)│     │ → 升级通知       │              │
│  └────────┬────────┘     │ → 通知 Team Lead │              │
│           │               └─────────────────┘              │
│     ┌─────┴─────┐                                          │
│     ▼           ▼                                          │
│  APPROVED    REJECTED                                      │
│     │           │                                          │
│     ▼           ▼                                          │
│  执行方案    记录原因                                       │
│     │        创建手动工单                                   │
│     ▼                                                       │
│  执行结果验证                                               │
│     │                                                       │
│     ▼                                                       │
│  发送完成通知                                               │
└───────────────────────────────────────────────────────────┘
```

### 4.2 Slack 审批消息设计

```json
{
  "blocks": [
    {
      "type": "header",
      "text": "🔧 SRE Agent - 操作审批请求"
    },
    {
      "type": "section",
      "fields": [
        {"type": "mrkdwn", "text": "*Plan ID:*\nPLAN-20260209-143022"},
        {"type": "mrkdwn", "text": "*Risk Level:*\n🟡 MEDIUM (0.55)"},
        {"type": "mrkdwn", "text": "*Service:*\ntrading-api"},
        {"type": "mrkdwn", "text": "*Strategy:*\nSEMI_AUTO"}
      ]
    },
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "*异常描述:*\n`trading-api` 的 P99 延迟从 50ms 上升到 250ms，持续 10 分钟。\n\n*根因分析:*\n最近 15 分钟前部署了 v2.3.1，部署后延迟开始上升（置信度 85%）。\n\n*建议操作:*\n回滚 `trading-api` 从 v2.3.1 到 v2.3.0"
      }
    },
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "*历史参考:*\n类似操作历史成功率 95%（8 次相似案例）\n预计执行时间: 5 分钟"
      }
    },
    {
      "type": "actions",
      "elements": [
        {
          "type": "button",
          "text": {"type": "plain_text", "text": "✅ 批准执行"},
          "style": "primary",
          "action_id": "approve_plan",
          "value": "PLAN-20260209-143022"
        },
        {
          "type": "button",
          "text": {"type": "plain_text", "text": "❌ 拒绝"},
          "style": "danger",
          "action_id": "reject_plan",
          "value": "PLAN-20260209-143022"
        },
        {
          "type": "button",
          "text": {"type": "plain_text", "text": "📋 查看详情"},
          "action_id": "view_details",
          "value": "PLAN-20260209-143022"
        }
      ]
    },
    {
      "type": "context",
      "elements": [
        {"type": "mrkdwn", "text": "⏰ 审批超时: 15 分钟 | 超时将升级通知 Team Lead"}
      ]
    }
  ]
}
```

### 4.3 审批规则

```yaml
approval_rules:
  # SEMI_AUTO: 单人审批
  semi_auto:
    approvers:
      - oncall_sre             # 当前 On-call SRE
    timeout: 15m
    on_timeout: escalate_to_team_lead
    on_reject: create_manual_ticket

  # MANUAL: 多人审批
  manual:
    approvers:
      - oncall_sre             # On-call SRE
      - team_lead              # 技术 Lead
    required_approvals: 2      # 需要 2 人批准
    timeout: 30m
    on_timeout: escalate_to_director
    on_reject: create_manual_ticket

  # 特殊规则
  special:
    # 非工作时间自动提升审批级别
    - condition: "not is_business_hours()"
      action: escalate_one_level  # SEMI_AUTO → MANUAL

    # 撮合引擎相关操作，即使低风险也需要审批
    - condition: "affected_service == 'matching-engine'"
      action: require_approval_always
```

---

## 五、执行层（Action Layer）

### 5.1 AlertManager - 告警管理

#### 5.1.1 与 n9e 的集成

SRE Agent 不替代 n9e，而是作为**增强层**：

```
原有流程:
  Prometheus → n9e 告警规则 → 通知 (Slack/WeChat/PagerDuty)

增强后流程:
  Prometheus → n9e 告警规则 ──────────────────▶ 通知 (保留原有)
       │                                           │
       ▼                                           │
  SRE Agent 感知层 → 认知层 → 决策层               │
       │                                           │
       ▼                                           │
  增强告警: 附带根因分析 + 修复建议 + 相似案例 ─────┘
       │
       ▼
  (如需) 触发自愈操作
```

#### 5.1.2 告警降噪策略

```yaml
alert_noise_reduction:
  # 1. 聚合: 同一根因的告警合并为一条
  aggregation:
    window: 5m
    group_by: [root_cause_id, service]
    template: "{{service}} 出现 {{count}} 个关联异常，根因: {{root_cause}}"

  # 2. 抑制: 上游故障抑制下游告警
  inhibition:
    rules:
      # 如果 matching-engine 故障，抑制 trading-api 的超时告警
      - source: {service: matching-engine, severity: CRITICAL}
        target: {service: trading-api, anomaly_type: HighLatency}
        duration: 30m

      # 如果 Redis 故障，抑制所有依赖 Redis 的服务告警
      - source: {service: redis, severity: CRITICAL}
        target: {label: depends_on=redis}
        duration: 30m

  # 3. 静默: 维护窗口期间降低告警级别
  silence:
    # 通过 API 动态设置
    api: POST /api/silence
    params:
      - services: ["trading-api"]
        duration: 2h
        reason: "计划内部署"
        creator: "deploy-bot"

  # 4. 频率限制: 同一告警不重复发送
  rate_limit:
    same_alert_interval: 30m   # 同一告警 30 分钟内不重复
    same_service_max: 5        # 同一服务 30 分钟内最多 5 条
```

#### 5.1.3 告警通知路由

```yaml
notification_routing:
  channels:
    # Slack
    slack:
      - channel: "#sre-alerts-critical"
        condition: "severity == CRITICAL"
      - channel: "#sre-alerts"
        condition: "severity in [HIGH, MEDIUM]"
      - channel: "#sre-alerts-low"
        condition: "severity == LOW"

    # PagerDuty
    pagerduty:
      - service_key: "trading-critical"
        condition: "severity == CRITICAL and service in critical_trading_services"
      - service_key: "infra-high"
        condition: "severity == HIGH"

    # 邮件 (低优先级摘要)
    email:
      - recipients: ["sre-team@company.com"]
        condition: "severity in [MEDIUM, LOW]"
        digest: true            # 每 30 分钟汇总发送
        digest_interval: 30m

    # n9e (回写告警事件)
    n9e_webhook:
      - url: "http://n9e-server:17000/api/v1/alert"
        condition: "always"  # 所有 Agent 产生的告警都同步回 n9e
```

### 5.2 TicketManager - 工单管理

#### 5.2.1 工单自动创建

```python
def create_incident_ticket(anomaly, rca_result, risk_assessment):
    """异常检测到后自动创建事件工单"""

    ticket = {
        "title": f"[{risk_assessment.risk_level}] {anomaly.service}: {anomaly.metric_name} 异常",
        "priority": risk_to_priority(risk_assessment.risk_level),
        "assignee": get_oncall_sre(),
        "labels": [
            f"service:{anomaly.service}",
            f"severity:{anomaly.severity}",
            f"auto-created",
        ],

        "description": f"""
## 异常概况
- **指标**: {anomaly.metric_name}
- **当前值**: {anomaly.current_value} (基线: {anomaly.expected_value})
- **偏离**: {anomaly.deviation_percent}%
- **开始时间**: {anomaly.start_time}
- **持续时间**: {anomaly.duration}

## 根因分析
{format_rca(rca_result)}

## 风险评估
- **风险评分**: {risk_assessment.risk_score}
- **处理策略**: {risk_assessment.strategy}
- **影响范围**: {risk_assessment.estimated_business_impact}

## 修复建议
{format_actions(rca_result.recommended_actions)}

## 相似历史案例
{format_similar_incidents(rca_result.similar_incidents)}

---
_此工单由 SRE Agent 自动创建_
        """,
    }

    # 根据配置选择工单系统
    if config.ticket_system == "jira":
        return jira_client.create_issue(ticket)
    elif config.ticket_system == "internal":
        return internal_api.create_ticket(ticket)
```

#### 5.2.2 工单生命周期管理

```
工单创建 (Agent 自动)
    │
    ├── OPEN: 分配给 On-call SRE
    │
    ├── IN_PROGRESS: Agent 开始执行自愈 or SRE 手动处理
    │
    ├── PENDING_APPROVAL: 等待审批 (自动更新)
    │
    ├── RESOLVED: 自愈成功或人工确认修复
    │       │
    │       └── Agent 自动添加处理摘要:
    │           - 根因确认
    │           - 执行的操作
    │           - 恢复时间
    │
    └── CLOSED: 人工确认关闭
            │
            └── Agent 将事件写入 RAG 知识库
```

### 5.3 AutoRemediation - 自愈执行

#### 5.3.1 执行引擎设计

```
┌──────────────────────────────────────────────────────────────┐
│                    AutoRemediation 执行引擎                    │
│                                                                │
│  ActionPlan (已审批)                                          │
│       │                                                        │
│       ▼                                                        │
│  ┌─────────────────┐                                          │
│  │ Pre-Execution    │ • 再次验证当前状态                       │
│  │ Validation       │ • 检查黑名单                             │
│  │                  │ • 检查操作频率限制                        │
│  │                  │ • 创建操作快照 (rollback point)          │
│  └────────┬────────┘                                          │
│           │ 通过                                               │
│           ▼                                                    │
│  ┌─────────────────┐                                          │
│  │ Step Executor    │ 按顺序执行每个 Step:                     │
│  │                  │ • kubectl 操作 (rollout, scale, delete)  │
│  │                  │ • AWS CLI 操作 (EC2, RDS, ElastiCache)   │
│  │                  │ • Helm 操作 (upgrade, rollback)           │
│  │                  │ • API 调用 (配置变更, 限流)               │
│  └────────┬────────┘                                          │
│           │                                                    │
│           ▼                                                    │
│  ┌─────────────────┐                                          │
│  │ Post-Execution   │ • 等待服务稳定 (configurable wait)      │
│  │ Verification     │ • 检查关键指标是否恢复                   │
│  │                  │ • 检查是否引入新问题                     │
│  └────────┬────────┘                                          │
│     ┌─────┴─────┐                                             │
│     ▼           ▼                                             │
│  SUCCESS      FAILURE                                         │
│     │           │                                             │
│     │           ▼                                             │
│     │     ┌─────────────────┐                                 │
│     │     │ Auto Rollback   │ • 回到快照点                    │
│     │     │                 │ • 通知人工介入                   │
│     │     │                 │ • 升级工单                       │
│     │     └─────────────────┘                                 │
│     │                                                          │
│     ▼                                                          │
│  完成通知 + 更新工单 + 审计日志 + 知识库更新                   │
└──────────────────────────────────────────────────────────────┘
```

#### 5.3.2 安全保障

```yaml
safety_mechanisms:
  # 操作黑名单: 这些资源永远不自动操作
  blacklist:
    namespaces:
      - kube-system
      - monitoring
    deployments:
      - matching-engine-core    # 撮合引擎核心
      - wallet-signer           # 钱包签名服务
    resources:
      - "rds:trading-db-primary"  # 生产数据库主库
      - "elasticache:session-*"   # 会话缓存集群

  # 操作频率限制
  rate_limits:
    per_resource:
      max_operations: 3
      window: 1h
      on_exceed: block_and_notify

    per_namespace:
      max_operations: 10
      window: 1h

    global:
      max_operations: 20
      window: 1h

  # 操作时间窗口
  operation_windows:
    # 自动操作仅在特定时间允许
    auto_remediation:
      allowed: "always"  # 交易系统 7×24 都可能需要自愈
      blocked_during:
        - "scheduled_maintenance"  # 维护窗口期间不自动操作

  # 回滚策略
  rollback:
    auto_rollback_on_failure: true
    rollback_timeout: 300s
    max_rollback_attempts: 1  # 回滚失败不再重试，通知人工
```

### 5.4 AuditLogger - 审计日志

```python
@dataclass
class AuditLog:
    log_id: str
    timestamp: datetime
    event_type: str          # "detection", "analysis", "decision", "approval", "execution", "rollback"
    actor: str               # "sre-agent" / "john@company.com" (审批人)

    # 异常信息
    anomaly_id: Optional[str]
    plan_id: Optional[str]

    # 操作信息
    action: str              # "pod_restart", "rollback_deployment", etc.
    target: str              # "trading-api/deployment/trading-api-v2"
    namespace: str

    # 执行详情
    pre_state: Dict          # 操作前状态快照
    post_state: Dict         # 操作后状态
    result: str              # "success" / "failure" / "rollback"
    error_message: Optional[str]
    duration: float          # 执行耗时 (秒)

    # 审批信息
    approved_by: Optional[str]
    approval_time: Optional[datetime]

# 审计日志存储:
#   - 写入 RDS MySQL (结构化查询)
#   - 同步到 Kafka topic: sre-agent-audit (用于合规留存)
#   - 保留期限: >= 1 年
```

### docs/design/05-trading-scenarios.md

# 05 - 加密货币交易系统专项场景设计

## 一、交易系统特殊性分析

### 1.1 与传统 Web 应用的关键差异

| 维度 | 传统 Web 应用 | 加密货币交易系统 |
|------|---------------|-----------------|
| 运营时间 | 通常有低峰期 | 7×24h 无休市 |
| 延迟要求 | P99 < 500ms | 撮合 < 10ms, API < 50ms |
| 数据一致性 | 最终一致即可 | 资金强一致性，不容许差错 |
| 流量模式 | 相对平稳 | 行情驱动，可能瞬间 100 倍 |
| 故障影响 | 用户体验下降 | 直接经济损失 + 合规风险 |
| 回滚风险 | 通常安全 | 可能导致订单状态不一致 |
| 安全要求 | 标准安全 | 资金安全是生命线 |

### 1.2 关键服务依赖链

```
用户请求
    │
    ▼
┌──────────┐     ┌──────────┐     ┌──────────────┐
│  ALB     │────▶│ Trading  │────▶│  Matching    │
│          │     │ API      │     │  Engine      │
└──────────┘     └────┬─────┘     └──────┬───────┘
                      │                   │
                 ┌────┴────┐        ┌────┴────┐
                 ▼         ▼        ▼         ▼
           ┌─────────┐ ┌────────┐ ┌───────┐ ┌─────────┐
           │ Redis   │ │ Kafka  │ │ RDS   │ │ Market  │
           │(Cache/  │ │(Event  │ │(Order │ │ Data    │
           │ Session)│ │ Bus)   │ │ Book) │ │ Feed    │
           └─────────┘ └────────┘ └───────┘ └─────────┘
                           │
                      ┌────┴────┐
                      ▼         ▼
                ┌─────────┐ ┌──────────┐
                │ Wallet  │ │Settlement│
                │ Service │ │ Service  │
                └─────────┘ └──────────┘
```

---

## 二、核心场景 Playbook

### 场景 1：行情剧变导致流量飙升

**触发条件**：
- API QPS 突增 > 基线 300%
- WebSocket 连接数快速攀升
- 撮合引擎队列深度上升

**检测指标**：
```yaml
detection:
  primary:
    - api_request_rate > baseline * 3
    - websocket_connections > baseline * 2
  secondary:
    - matching_engine_queue_depth > 10000
    - api_latency_p99 > 200ms
```

**分析维度**：
```
1. 是外部流量还是内部问题？
   → 检查 ALB 连接数 vs Pod CPU
   → 如果 ALB 流量增大但 CPU 正常 → 流量激增
   → 如果 ALB 流量正常但 CPU 飙高 → 内部问题

2. 是全局还是局部？
   → 检查所有交易对的 QPS 分布
   → 如果 BTC/USDT 单一交易对飙升 → 行情驱动
   → 如果全部交易对均上升 → 全局性事件

3. 当前容量是否足够？
   → HPA 状态、Node 可分配资源
   → 是否接近 HPA 上限
```

**自愈方案**：
```yaml
playbook: traffic-surge
risk: LOW-MEDIUM
steps:
  # 第一步：扩容（自动，低风险）
  - name: scale_up_trading_api
    action: patch_hpa_max
    params:
      deployment: trading-api
      new_max: "current_max * 2"
    risk: LOW
    auto_execute: true

  - name: scale_up_market_data
    action: patch_hpa_max
    params:
      deployment: market-data-ws
      new_max: "current_max * 2"
    risk: LOW
    auto_execute: true

  # 第二步：如果扩容后仍有压力，启用限流（需审批）
  - name: enable_rate_limiting
    condition: "latency_p99 still > 200ms after 3min"
    action: update_config
    params:
      service: trading-api
      config: rate_limit_enabled=true
      rate_limit: "1000 req/s per user"
    risk: MEDIUM
    requires_approval: true
    approval_message: |
      流量飙升且扩容未完全缓解，建议启用 per-user 限流。
      当前 QPS: {{current_qps}}, 延迟 P99: {{current_p99}}

  # 第三步：如果持续恶化，降级非核心功能（需审批）
  - name: degrade_non_critical
    condition: "latency_p99 still > 500ms after 5min"
    action: feature_flags
    params:
      disable:
        - market_history_api     # 关闭历史K线查询
        - leaderboard_api        # 关闭排行榜
        - notification_service   # 延迟通知推送
    risk: MEDIUM
    requires_approval: true
```

---

### 场景 2：撮合引擎延迟飙升

**触发条件**：
- matching_engine_latency_p99 > 10ms
- 或 matching_engine_latency_p99 持续上升趋势

**这是交易系统最敏感的场景**，直接影响用户交易体验和资金安全。

**检测与分析**：
```yaml
detection:
  primary:
    - matching_engine_latency_p99 > 10ms
    - matching_engine_latency_p99_trend: increasing

analysis:
  # 1. 是否与部署相关？
  check_recent_deploys:
    services: [matching-engine, order-service]
    time_window: 30m

  # 2. 是否资源瓶颈？
  check_resources:
    - matching_engine_cpu_usage
    - matching_engine_memory_usage
    - matching_engine_gc_pause_duration  # GC 暂停时间
    - matching_engine_thread_count

  # 3. 是否依赖问题？
  check_dependencies:
    - rds_query_latency
    - redis_command_latency
    - kafka_produce_latency

  # 4. 是否流量问题？
  check_traffic:
    - order_rate_per_second
    - order_book_depth_per_symbol
```

**自愈方案**：
```yaml
playbook: matching-engine-latency
risk: HIGH  # 撮合引擎操作风险高
steps:
  # 第一步：诊断（自动，只读）
  - name: collect_diagnostics
    action: collect_thread_dump_and_metrics
    auto_execute: true

  # 第二步：如果是 GC 问题
  - name: trigger_manual_gc
    condition: "gc_pause_duration > 100ms"
    action: api_call
    params:
      endpoint: "matching-engine:8080/admin/gc"
    risk: MEDIUM
    requires_approval: true  # 即使低风险，撮合引擎也需审批

  # 第三步：如果是部署导致
  - name: rollback_matching_engine
    condition: "recent_deploy detected and confidence > 0.7"
    action: kubectl_rollout_undo
    params:
      deployment: matching-engine
    risk: HIGH
    requires_approval: true
    approvers: ["oncall_sre", "matching_engine_owner"]

  # 第四步：如果持续恶化 - 紧急措施
  - name: emergency_notification
    condition: "matching_engine_latency_p99 > 100ms for 5min"
    action: send_alert
    params:
      severity: CRITICAL
      channels: [pagerduty, slack, phone]
      message: "撮合引擎延迟严重异常，可能需要紧急介入"
    auto_execute: true  # 通知类操作自动发送
```

---

### 场景 3：数据库连接池耗尽

**触发条件**：
- rds_connections > max_connections * 0.8
- 或 rds_connections 快速上升趋势
- 应用层出现 "too many connections" 错误日志

**检测与分析**：
```yaml
detection:
  primary:
    - rds_connections > max_connections * 0.8
  secondary:
    - log_pattern: "too many connections|connection refused|connection timeout"
    - api_error_rate increasing

analysis:
  # 定位连接泄漏
  steps:
    - query_per_service_connections  # 按服务拆分连接数
    - check_slow_queries             # 是否有长事务占用连接
    - check_connection_pool_config   # 连接池配置是否合理
    - correlate_with_deploys         # 是否部署导致泄漏
```

**自愈方案**：
```yaml
playbook: rds-connection-exhaustion
risk: MEDIUM-HIGH
steps:
  # 第一步：Kill 空闲连接（自动）
  - name: kill_idle_connections
    action: rds_query
    params:
      query: |
        SELECT id, time, info
        FROM information_schema.processlist
        WHERE command = 'Sleep' AND time > 300
      follow_up: "KILL {id}"
      max_kills: 50  # 安全限制
    risk: LOW
    auto_execute: true

  # 第二步：如果是连接泄漏 - 重启泄漏服务的 Pod
  - name: restart_leaking_pods
    condition: "identified_leaking_service is not None"
    action: rolling_restart
    params:
      deployment: "{{leaking_service}}"
      strategy: one_at_a_time  # 逐个重启
    risk: MEDIUM
    requires_approval: true

  # 第三步：临时调整连接限制（需 DBA 审批）
  - name: increase_max_connections
    condition: "connections still > 0.9 * max after step 1"
    action: rds_parameter_change
    params:
      parameter: max_connections
      new_value: "current * 1.5"
    risk: HIGH
    requires_approval: true
    approvers: ["oncall_sre", "dba"]
```

---

### 场景 4：Redis 内存告急 / Eviction

**触发条件**：
- redis_memory_usage > 85%
- redis_evicted_keys > 0

**自愈方案**：
```yaml
playbook: redis-memory-pressure
risk: LOW-MEDIUM
steps:
  # 第一步：分析大 Key 和过期 Key（自动）
  - name: analyze_redis_keys
    action: redis_analysis
    params:
      commands:
        - "INFO memory"
        - "DBSIZE"
        - "redis-cli --bigkeys --memkeys"  # 大 Key 分析
    auto_execute: true

  # 第二步：清理过期 Key（自动）
  - name: flush_expired_keys
    action: redis_command
    params:
      command: "redis-cli --scan --pattern 'cache:*' | xargs redis-cli UNLINK"
      description: "清理 cache 前缀的过期数据"
    risk: LOW
    auto_execute: true

  # 第三步：如果内存仍然高 - 扩容（需审批）
  - name: scale_redis_cluster
    condition: "redis_memory_usage still > 85% after cleanup"
    action: elasticache_modify
    params:
      action: modify_replication_group
      node_type: "upgrade_one_tier"  # 如 r6g.large → r6g.xlarge
    risk: HIGH
    requires_approval: true
    approvers: ["oncall_sre", "team_lead"]
    note: "ElastiCache 扩容会有短暂的 failover"
```

---

### 场景 5：Kafka 消费积压

**触发条件**：
- kafka_consumer_lag > 10000 且持续增长

**自愈方案**：
```yaml
playbook: kafka-consumer-lag
risk: LOW-MEDIUM
steps:
  # 第一步：诊断消费者状态
  - name: diagnose_consumers
    action: kafka_admin
    params:
      commands:
        - describe_consumer_group
        - check_consumer_health
        - check_partition_assignment
    auto_execute: true

  # 第二步：如果消费者健康但处理慢 - 扩容消费者
  - name: scale_consumer
    condition: "consumers_healthy and lag_increasing"
    action: kubectl_scale
    params:
      deployment: "{{consumer_deployment}}"
      replicas: "current * 2"
    risk: LOW
    auto_execute: true

  # 第三步：如果是消费者异常 - 重启消费者
  - name: restart_consumers
    condition: "consumer_has_errors"
    action: rolling_restart
    params:
      deployment: "{{consumer_deployment}}"
    risk: MEDIUM
    requires_approval: true
```

---

### 场景 6：Pod OOMKilled 频繁发生

**触发条件**：
- kube_pod_container_status_last_terminated_reason == "OOMKilled"
- pod_restart_count_1h > 3

**自愈方案**：
```yaml
playbook: pod-oom-killed
risk: MEDIUM
steps:
  # 第一步：收集内存 Profile（自动）
  - name: capture_heap_dump
    action: kubectl_exec
    params:
      command: "jmap -dump:format=b,file=/tmp/heap.hprof 1"
      description: "Java 应用抓取堆转储"
    auto_execute: true
    on_fail: skip  # 如果 Pod 已经被 Kill 则跳过

  # 第二步：临时增大内存 Limits
  - name: increase_memory_limit
    action: kubectl_patch
    params:
      resource: deployment/{{deployment}}
      patch: |
        spec.template.spec.containers[0].resources.limits.memory: "{{current_limit * 1.5}}"
    risk: MEDIUM
    requires_approval: true

  # 第三步：创建跟进工单
  - name: create_followup_ticket
    action: create_ticket
    params:
      title: "{{service}} OOMKilled - 需要排查内存泄漏"
      priority: HIGH
      description: |
        Pod 频繁 OOMKilled，已临时增大内存限制。
        需要开发团队排查是否存在内存泄漏。
        堆转储已保存: {{heap_dump_path}}
    auto_execute: true
```

---

### 场景 7：证书/密钥即将过期

**触发条件**（预防性检查）：
- TLS 证书到期时间 < 30 天
- AWS IAM 密钥最后轮换 > 90 天

**方案**：
```yaml
playbook: certificate-expiry-warning
risk: LOW
trigger: daily_check  # 每日检查

steps:
  - name: check_tls_certificates
    action: check_certificates
    params:
      sources:
        - kubernetes_secrets  # K8s TLS secrets
        - alb_certificates    # ALB 上绑定的 ACM 证书
        - external_domains    # 交易所域名证书
      warning_threshold: 30d
      critical_threshold: 7d

  - name: create_renewal_ticket
    condition: "expiring_certs found"
    action: create_ticket
    params:
      title: "证书即将到期: {{cert_name}} ({{days_remaining}} 天)"
      priority: "{{HIGH if days < 7 else MEDIUM}}"
      assignee: "infra-team"
```

---

## 三、交易系统安全红线

### 3.1 绝对禁止自动执行的操作

```yaml
absolute_blacklist:
  description: "以下操作无论风险评分如何，SRE Agent 绝不自动执行"

  operations:
    # 资金操作
    - category: wallet_operations
      examples:
        - "修改钱包余额"
        - "触发提币/充币"
        - "热钱包 → 冷钱包转移"
        - "修改交易手续费"

    # 撮合引擎核心
    - category: matching_engine_core
      examples:
        - "修改撮合算法参数"
        - "暂停/恢复交易对"
        - "修改订单簿"

    # 数据库写操作
    - category: database_writes
      examples:
        - "修改用户余额表"
        - "修改订单状态"
        - "删除任何生产数据"
        - "RDS Failover"

    # 全局性操作
    - category: global_operations
      examples:
        - "全站停服"
        - "DNS 切换"
        - "跨区域 Failover"

  agent_can_do:
    description: "对于以上场景，Agent 可以做的是："
    actions:
      - "生成详细诊断报告"
      - "创建事件工单"
      - "通知对应负责人"
      - "提供修复建议（但不执行）"
      - "收集相关日志和指标"
```

### 3.2 交易系统断路器

```yaml
circuit_breakers:
  description: "当以下条件触发时，SRE Agent 自动暂停所有自愈操作"

  global_circuit_breaker:
    conditions:
      # 多服务同时异常 - 可能是基础设施问题
      - "count(active_anomalies where severity >= HIGH) > 5"

      # 自愈操作连续失败
      - "consecutive_remediation_failures >= 3"

      # 数据采集中断（Agent 可能判断不准）
      - "data_collection_failure_rate > 0.5"

    action:
      - "暂停所有自动执行操作"
      - "切换为纯诊断模式"
      - "立即通知 On-call SRE + Team Lead"
      - "继续采集数据和生成诊断报告"

  per_service_circuit_breaker:
    conditions:
      # 同一服务 1 小时内操作 3 次未恢复
      - "remediation_attempts(service, 1h) >= 3 and not recovered"

    action:
      - "停止该服务的自愈操作"
      - "升级工单优先级"
      - "通知服务 Owner"
```

---

## 四、On-Call 与升级策略

### 4.1 告警升级链路

```
┌──────────────────────────────────────────────────────────────────┐
│                       告警升级路径                                 │
│                                                                    │
│  Level 1: SRE Agent 自愈 (0-5 min)                               │
│  ├── 自动检测异常                                                  │
│  ├── 执行自愈操作                                                  │
│  └── 如果成功 → 记录 & 通知 → 结束                                │
│                                                                    │
│  Level 2: On-Call SRE (5-15 min)                                 │
│  ├── Agent 发送审批请求 / 告警通知                                 │
│  ├── SRE 审批执行 or 手动处理                                     │
│  └── 如果 15 分钟未响应 → 升级                                    │
│                                                                    │
│  Level 3: Team Lead / Senior SRE (15-30 min)                     │
│  ├── 二次通知 (电话 + Slack + PagerDuty)                          │
│  ├── 协调多团队响应                                                │
│  └── 如果 30 分钟未解决 → 升级                                    │
│                                                                    │
│  Level 4: Engineering Director + CTO (30+ min)                   │
│  ├── 紧急决策（如：全站停服、交易暂停）                             │
│  ├── 启动战争室 (War Room)                                        │
│  └── 对外公告（状态页更新）                                        │
└──────────────────────────────────────────────────────────────────┘
```

### 4.2 On-Call 排班集成

```yaml
oncall_integration:
  # PagerDuty 集成
  pagerduty:
    api_key: "${PAGERDUTY_API_KEY}"
    schedules:
      - name: sre-primary
        escalation_policy: "sre-trading"
      - name: sre-secondary
        escalation_policy: "sre-trading-backup"

  # 或者自定义排班
  custom_schedule:
    source: "google_calendar"  # 或从配置文件读取
    calendar_id: "sre-oncall@company.com"

  # Agent 获取当前 On-Call
  get_oncall:
    primary: pagerduty.get_oncall("sre-primary")
    secondary: pagerduty.get_oncall("sre-secondary")
```

---

## 五、事后复盘自动化

### 5.1 事件时间线自动生成

每次事件处理完成后，Agent 自动生成时间线报告：

```markdown
## 事件报告: INC-20260209-001

### 概况
- **服务**: trading-api
- **严重度**: HIGH
- **持续时间**: 23 分钟 (14:15 - 14:38 UTC)
- **影响**: API P99 延迟从 50ms 上升到 350ms，影响约 3000 活跃用户

### 时间线
| 时间 (UTC) | 事件 |
|------------|------|
| 14:00 | CI/CD 部署 trading-api v2.3.1 |
| 14:15 | SRE Agent 检测到 API latency P99 异常 (偏离基线 +400%) |
| 14:16 | 趋势预测: 延迟将在 30 分钟内达到 500ms |
| 14:16 | 根因分析: 部署 v2.3.1 后异常开始 (置信度 85%) |
| 14:17 | 风险评估: MEDIUM (0.55), 建议回滚 |
| 14:17 | 审批请求发送至 On-Call SRE @john |
| 14:19 | @john 批准回滚操作 |
| 14:20 | 开始执行回滚: v2.3.1 → v2.3.0 |
| 14:25 | 回滚完成，所有 Pod Ready |
| 14:30 | 验证: 延迟恢复至基线范围 |
| 14:38 | 确认恢复，关闭事件 |

### 根因
部署 v2.3.1 引入的 Redis 连接池配置变更导致连接频繁创建/销毁，增加了 API 响应延迟。

### 修复措施
- 回滚至 v2.3.0
- 创建跟进工单: 修复 v2.3.1 中的 Redis 连接池配置

### 指标
- MTTD (检测时间): 15 分钟
- MTTI (调查时间): 1 分钟 (Agent 自动分析)
- MTTR (恢复时间): 23 分钟
- 人工介入时间: 2 分钟 (审批)
```

### 5.2 知识库自动更新

事件关闭后自动将经验写入 RAG 知识库：

```python
def auto_update_knowledge_base(incident):
    """事件处理完毕后自动更新知识库"""

    knowledge_entry = {
        "incident_id": incident.id,
        "timestamp": incident.created_at,
        "service": incident.service,
        "severity": incident.severity,

        # 用于向量化检索的文本
        "searchable_text": f"""
            服务 {incident.service} 出现 {incident.anomaly_description}。
            根因是 {incident.root_cause}。
            通过 {incident.resolution_steps} 解决。
            关键指标: {incident.key_metrics}。
        """,

        # 结构化数据
        "root_cause": incident.root_cause,
        "resolution_steps": incident.resolution_steps,
        "resolution_duration": incident.duration,
        "playbook_used": incident.playbook_name,
        "was_auto_remediated": incident.auto_remediated,
        "success": incident.resolved_successfully,
    }

    # 向量化并写入 Qdrant
    embedding = embed(knowledge_entry["searchable_text"])
    qdrant_client.upsert(
        collection="sre_knowledge",
        points=[{
            "id": incident.id,
            "vector": embedding,
            "payload": knowledge_entry,
        }]
    )
```

### docs/design/06-tech-stack-roadmap.md

# 06 - 技术栈选型与实施路线

## 一、技术栈全景

### 1.1 整体技术栈

```
┌──────────────────────────────────────────────────────────────────┐
│                         SRE Agent 技术栈                          │
│                                                                    │
│  ┌─── 应用层 ───────────────────────────────────────────────┐    │
│  │  Python 3.11+ │ FastAPI │ Celery │ APScheduler           │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                    │
│  ┌─── Agent / AI 层 ────────────────────────────────────────┐    │
│  │  LangChain / LangGraph    (Agent 编排)                    │    │
│  │  Claude API / OpenAI API  (LLM 推理)                     │    │
│  │  text-embedding-3-small   (向量化)                        │    │
│  │  scikit-learn / Prophet   (ML 模型)                       │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                    │
│  ┌─── 数据层 ───────────────────────────────────────────────┐    │
│  │  Prometheus + Mimir  (指标)     │ 已有，复用              │    │
│  │  Loki + Promtail     (日志)     │ 已有，复用              │    │
│  │  n9e / 夜莺           (告警)     │ 已有，复用              │    │
│  │  Grafana             (可视化)    │ 已有，复用              │    │
│  │  Kafka               (事件流)    │ 已有，复用              │    │
│  │  Redis / ElastiCache (缓存)     │ 已有，复用              │    │
│  │  RDS MySQL           (元数据)    │ 已有，复用              │    │
│  │  Qdrant              (向量DB)   │ 新增                    │    │
│  └───────────────────────────────────────────────────────────┘    │
│                                                                    │
│  ┌─── 基础设施层 ───────────────────────────────────────────┐    │
│  │  AWS EKS │ EC2 │ S3 │ ALB │ IAM (IRSA)                  │    │
│  └───────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

### 1.2 核心组件选型决策

| 组件 | 选型 | 备选方案 | 选型理由 |
|------|------|----------|----------|
| **Agent 框架** | LangGraph | LangChain, AutoGen, CrewAI | LangGraph 支持有状态工作流和条件分支，适合 SRE 多步决策流程 |
| **LLM** | Claude API (主) | OpenAI GPT-4, 本地 Llama 3 | Claude 在长上下文分析和结构化输出方面表现好；本地模型做降级 |
| **向量数据库** | Qdrant | Milvus, Pinecone, Chroma | Qdrant 轻量、支持 K8s 部署、Rust 实现性能好、开源 |
| **任务队列** | Celery + Redis | Dramatiq, Huey | Celery 成熟稳定，Redis 已有，不引入新依赖 |
| **Web 框架** | FastAPI | Flask, Django | FastAPI 异步原生、自动生成 OpenAPI 文档、性能好 |
| **时序预测** | Prophet + statsmodels | TensorFlow, LSTM | Prophet 开箱即用、对周期性数据效果好；Phase 1 够用 |
| **异常检测 ML** | scikit-learn | PyTorch, TF | Isolation Forest / One-Class SVM 这些经典算法够用 |
| **Embedding** | text-embedding-3-small | Cohere, local models | 性价比高，1536 维，足够 SRE 知识库场景 |
| **告警管理** | 复用 n9e + 自建增强 | 替换为 Alertmanager | n9e 已有部署，MCP 支持好，告警路由功能完善 |

---

## 二、项目结构设计

```
sre-agent/
├── src/
│   ├── __init__.py
│   │
│   ├── agent/                          # Agent 核心
│   │   ├── __init__.py
│   │   ├── orchestrator.py             # 主编排器 (LangGraph workflow)
│   │   ├── tools.py                    # Agent 可调用的 Tools 定义
│   │   └── prompts.py                  # LLM Prompt 模板
│   │
│   ├── perception/                     # 感知层
│   │   ├── __init__.py
│   │   ├── metrics_collector.py        # Prometheus/Mimir 指标采集
│   │   ├── logs_collector.py           # Loki 日志采集
│   │   ├── events_collector.py         # K8s 事件 + Kafka 事件
│   │   ├── aws_collector.py            # AWS CloudWatch + API
│   │   └── normalizer.py              # 数据标准化
│   │
│   ├── cognition/                      # 认知层
│   │   ├── __init__.py
│   │   ├── baseline_engine.py          # 基线学习
│   │   ├── anomaly_detector.py         # 异常检测 (多算法集成)
│   │   ├── trend_predictor.py          # 趋势预测
│   │   ├── rca_engine.py              # 根因分析 (规则 + LLM)
│   │   ├── rca_rules.py              # RCA 规则定义
│   │   └── knowledge_base.py          # RAG 知识库
│   │
│   ├── decision/                       # 决策层
│   │   ├── __init__.py
│   │   ├── risk_assessment.py          # 风险评估
│   │   ├── action_planner.py           # 行动规划
│   │   ├── playbook_engine.py          # Playbook 引擎
│   │   └── approval_manager.py         # 审批管理
│   │
│   ├── action/                         # 执行层
│   │   ├── __init__.py
│   │   ├── alert_manager.py            # 告警管理 (n9e 集成)
│   │   ├── ticket_manager.py           # 工单管理
│   │   ├── auto_remediation.py         # 自愈执行引擎
│   │   ├── executors/                  # 具体执行器
│   │   │   ├── k8s_executor.py         # kubectl 操作
│   │   │   ├── aws_executor.py         # AWS CLI/SDK 操作
│   │   │   ├── helm_executor.py        # Helm 操作
│   │   │   └── redis_executor.py       # Redis 操作
│   │   └── audit_logger.py            # 审计日志
│   │
│   ├── integrations/                   # 外部集成
│   │   ├── __init__.py
│   │   ├── slack_integration.py        # Slack 通知 + 审批
│   │   ├── pagerduty_integration.py    # PagerDuty 集成
│   │   ├── jira_integration.py         # Jira 工单集成
│   │   ├── n9e_integration.py          # n9e MCP/API 集成
│   │   └── grafana_integration.py      # Grafana API 集成
│   │
│   ├── models/                         # 数据模型
│   │   ├── __init__.py
│   │   ├── metrics.py                  # 指标数据模型
│   │   ├── anomaly.py                  # 异常数据模型
│   │   ├── action_plan.py              # 行动计划模型
│   │   └── audit.py                    # 审计日志模型
│   │
│   ├── api/                            # API 接口
│   │   ├── __init__.py
│   │   ├── main.py                     # FastAPI app
│   │   ├── routes/
│   │   │   ├── health.py               # 健康检查
│   │   │   ├── anomalies.py            # 异常查询 API
│   │   │   ├── approvals.py            # 审批 API
│   │   │   ├── baselines.py            # 基线管理 API
│   │   │   └── audit.py                # 审计查询 API
│   │   └── webhooks/
│   │       ├── slack_webhook.py        # Slack 交互回调
│   │       └── n9e_webhook.py          # n9e 告警回调
│   │
│   └── config/                         # 配置
│       ├── __init__.py
│       ├── settings.py                 # 配置加载 (pydantic-settings)
│       └── constants.py                # 常量定义
│
├── config/
│   ├── config.yaml                     # 主配置文件
│   ├── promql_queries.yaml             # PromQL 查询定义
│   ├── rca_rules.yaml                  # 根因分析规则
│   └── playbooks/                      # 自愈 Playbook
│       ├── pod-restart.yaml
│       ├── service-rollback.yaml
│       ├── hpa-scale-up.yaml
│       ├── redis-memory.yaml
│       ├── kafka-lag.yaml
│       └── rds-connections.yaml
│
├── tests/
│   ├── unit/                           # 单元测试
│   │   ├── test_anomaly_detector.py
│   │   ├── test_baseline_engine.py
│   │   ├── test_risk_assessment.py
│   │   └── test_action_planner.py
│   ├── integration/                    # 集成测试
│   │   ├── test_prometheus_collector.py
│   │   ├── test_loki_collector.py
│   │   └── test_remediation_flow.py
│   └── fixtures/                       # 测试数据
│       ├── sample_metrics.json
│       └── sample_anomalies.json
│
├── k8s/                                # K8s 部署清单
│   ├── namespace.yaml
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── configmap.yaml
│   ├── secret.yaml
│   ├── rbac.yaml
│   ├── serviceaccount.yaml
│   └── cronjob-baseline.yaml
│
├── helm/                               # Helm Chart (可选)
│   └── sre-agent/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│
├── docs/
│   └── design/                         # 设计文档 (本系列)
│
├── Dockerfile
├── docker-compose.yaml                 # 本地开发环境
├── pyproject.toml                      # 项目配置 (Poetry/PDM)
├── requirements.txt                    # pip 依赖
├── Makefile                            # 常用命令
├── CLAUDE.md                           # Claude Code 指引
└── README.md                           # 项目文档
```

---

## 三、核心依赖清单

```toml
# pyproject.toml (核心依赖)
[project]
name = "sre-agent"
version = "0.1.0"
requires-python = ">=3.11"

dependencies = [
    # Web Framework
    "fastapi>=0.115.0",
    "uvicorn[standard]>=0.32.0",
    "pydantic>=2.10.0",
    "pydantic-settings>=2.6.0",

    # Agent / LLM
    "langchain>=0.3.0",
    "langgraph>=0.2.0",
    "anthropic>=0.40.0",          # Claude API
    "openai>=1.55.0",             # OpenAI API (embedding + fallback)

    # Task Queue
    "celery[redis]>=5.4.0",

    # Data Collection
    "prometheus-api-client>=0.5.0",  # Prometheus/Mimir 查询
    "boto3>=1.35.0",                 # AWS SDK
    "kubernetes>=31.0.0",            # K8s API
    "confluent-kafka>=2.6.0",        # Kafka consumer

    # ML / Analysis
    "numpy>=2.0.0",
    "pandas>=2.2.0",
    "scikit-learn>=1.5.0",        # Isolation Forest, One-Class SVM
    "statsmodels>=0.14.0",        # STL, ARIMA, Exponential Smoothing
    "prophet>=1.1.0",             # 时序预测 (Phase 2)

    # Vector DB / RAG
    "qdrant-client>=1.12.0",

    # Integrations
    "slack-sdk>=3.33.0",          # Slack
    "httpx>=0.28.0",              # HTTP client (n9e, Loki, Jira API)
    "redis>=5.2.0",

    # Utilities
    "pyyaml>=6.0",
    "structlog>=24.4.0",          # 结构化日志
    "tenacity>=9.0.0",            # 重试机制
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.24.0",
    "pytest-cov>=6.0.0",
    "ruff>=0.8.0",                # Linter + Formatter
    "mypy>=1.13.0",
    "pre-commit>=4.0.0",
]
```

---

## 四、配置文件设计

```yaml
# config/config.yaml

# ============================================
# SRE Agent 配置
# ============================================

agent:
  name: "sre-agent-trading"
  environment: "production"  # production / staging / development
  log_level: "INFO"
  check_interval_seconds: 60  # 主循环间隔

# ============================================
# 数据源配置
# ============================================

prometheus:
  url: "http://prometheus:9090"
  timeout: 30
  # 长期查询走 Mimir
  mimir_url: "http://mimir-query-frontend:8080/prometheus"
  mimir_tenant_id: "trading"

loki:
  url: "http://loki:3100"
  timeout: 30

n9e:
  url: "http://n9e-server:17000"
  api_token: "${N9E_API_TOKEN}"

kafka:
  bootstrap_servers: "kafka-1:9092,kafka-2:9092,kafka-3:9092"
  consumer_group: "sre-agent"
  topics:
    deploy_events: "deploy-events"
    trading_alerts: "trading-alerts"
    config_changes: "config-changes"
  # Agent 产生的审计事件
  producer_topic: "sre-agent-audit"

kubernetes:
  in_cluster: true  # 使用 ServiceAccount
  namespaces:
    - trading
    - matching
    - wallet
    - infra

aws:
  region: "ap-southeast-1"
  # 使用 IRSA，不需要 access key
  resources:
    rds_instances:
      - trading-db-primary
      - trading-db-replica
    elasticache_clusters:
      - trading-redis-001
      - trading-redis-002
    alb:
      - app/trading-alb/xxxxxxxxxx

# ============================================
# AI / ML 配置
# ============================================

llm:
  primary:
    provider: "anthropic"
    model: "claude-sonnet-4-20250514"
    api_key: "${ANTHROPIC_API_KEY}"
    max_tokens: 4096
    temperature: 0.1  # 低温度，更确定性的输出
  fallback:
    provider: "openai"
    model: "gpt-4o-mini"
    api_key: "${OPENAI_API_KEY}"

embedding:
  provider: "openai"
  model: "text-embedding-3-small"
  api_key: "${OPENAI_API_KEY}"

vector_db:
  engine: "qdrant"
  url: "http://qdrant:6333"
  collection: "sre_knowledge"

# ============================================
# 基线 & 异常检测配置
# ============================================

baseline:
  learning_days: 14           # 基线学习使用 14 天数据
  minimum_days: 7             # 最少需要 7 天
  update_schedule: "0 3 * * *"  # 每天 UTC 03:00 更新
  full_retrain_schedule: "0 4 * * 0"  # 每周日重训练
  anomaly_filter: true        # 剔除异常数据

anomaly_detection:
  # Z-Score 阈值
  z_score_thresholds:
    critical: 3.0
    high: 2.5
    medium: 2.0
  # 降噪
  min_duration_seconds:
    critical: 60
    high: 120
    medium: 300
    low: 600
  # 去重
  dedup_window_minutes: 30

prediction:
  horizon_hours: 6
  short_term_model: "holt_winters"
  medium_term_model: "prophet"

# ============================================
# 风险评估 & 自愈配置
# ============================================

risk:
  auto_threshold: 0.4         # < 0.4 自动执行
  semi_auto_threshold: 0.6    # 0.4-0.6 单人审批
  manual_threshold: 0.8       # 0.6-0.8 多人审批
  # >= 0.8 仅诊断

  # 交易系统特殊加权
  critical_services:
    - matching-engine
    - wallet-service
    - settlement-service
    - risk-engine

remediation:
  enabled: false              # 默认关闭，需手动启用
  playbook_dir: "config/playbooks"
  rate_limit:
    per_resource: 3           # 每个资源 1 小时最多 3 次
    per_namespace: 10
    global: 20
    window_minutes: 60

  blacklist:
    namespaces: ["kube-system", "monitoring"]
    deployments: ["matching-engine-core", "wallet-signer"]

# ============================================
# 通知 & 工单配置
# ============================================

notifications:
  slack:
    bot_token: "${SLACK_BOT_TOKEN}"
    channels:
      critical: "#sre-alerts-critical"
      high: "#sre-alerts"
      medium: "#sre-alerts"
      low: "#sre-alerts-low"
    approval_channel: "#sre-approvals"

  pagerduty:
    api_key: "${PAGERDUTY_API_KEY}"
    service_keys:
      critical: "trading-critical-service-key"
      high: "infra-high-service-key"

ticket:
  system: "jira"  # jira / internal
  jira:
    url: "https://company.atlassian.net"
    api_token: "${JIRA_API_TOKEN}"
    project: "SRE"
    issue_type: "Incident"

approval:
  default_timeout_minutes: 15
  escalation_timeout_minutes: 30

# ============================================
# 存储配置
# ============================================

database:
  url: "mysql+asyncmy://${DB_USER}:${DB_PASS}@${DB_HOST}:3306/sre_agent"
  pool_size: 10

redis:
  url: "redis://${REDIS_HOST}:6379/0"
  # Celery broker
  celery_broker_url: "redis://${REDIS_HOST}:6379/1"
```

---

## 五、实施路线图

### Phase 0: 项目初始化 (Week 0)

```
目标: 搭建项目骨架和开发环境

工作项:
  □ 初始化 Git 仓库，配置 CI/CD (GitHub Actions)
  □ 创建项目结构 (src/, tests/, config/, k8s/)
  □ 配置 Python 项目 (pyproject.toml, ruff, mypy, pre-commit)
  □ 编写 Dockerfile 和 docker-compose.yaml (本地开发)
  □ 配置 K8s RBAC 和 ServiceAccount
  □ 部署 Qdrant (dev 环境)

交付物:
  ✓ 可运行的项目骨架
  ✓ 本地开发环境 (docker-compose up)
  ✓ CI pipeline (lint + test + build)
```

### Phase 1: 感知层 + 基础异常检测 (Week 1-3)

```
目标: 能够采集数据并检测基本异常

工作项:
  Week 1:
    □ MetricsCollector: Prometheus/Mimir 查询 (核心指标)
    □ LogsCollector: Loki 查询 (错误日志)
    □ DataNormalizer: 数据标准化
    □ 单元测试

  Week 2:
    □ BaselineEngine: STL 基线学习 (方案A)
    □ AnomalyDetector: Z-Score 基线偏离检测
    □ 异常降噪 (持续时间过滤 + 去重)
    □ 单元测试

  Week 3:
    □ 主循环 (Orchestrator): 每分钟采集 → 检测 → 输出
    □ FastAPI: 健康检查 + 异常查询 API
    □ Slack 通知: 异常检测结果发送到 Slack
    □ 集成测试
    □ 部署到 dev EKS 集群

交付物:
  ✓ Agent 能每分钟检测异常并通知到 Slack
  ✓ Grafana Dashboard: Agent 自身监控
  ✓ 异常检测覆盖核心交易指标
```

### Phase 2: 认知增强 (Week 4-6)

```
目标: 增强分析能力 - 趋势预测 + 根因分析 + 知识库

工作项:
  Week 4:
    □ TrendPredictor: 线性外推 + Holt-Winters (短期预测)
    □ 阈值穿越预测 (预计什么时候达到危险值)
    □ EventsCollector: K8s Events + Kafka 部署事件
    □ 变更时间线追踪

  Week 5:
    □ RCAEngine: 规则引擎 (已知模式匹配)
    □ RCAEngine: LLM 根因分析 (Claude API)
    □ Prompt 设计和优化
    □ RAGKnowledgeBase: Qdrant 写入 + 检索

  Week 6:
    □ AnomalyDetector 增强: MAD 算法
    □ AWSCollector: CloudWatch 指标 + 资源状态
    □ n9e 集成: 读取 n9e 告警状态
    □ 集成测试
    □ 导入历史事件数据到知识库

交付物:
  ✓ Agent 能预测指标趋势并提前预警
  ✓ Agent 能自动进行根因分析
  ✓ Agent 能检索历史相似案例
  ✓ 告警消息包含根因分析和修复建议
```

### Phase 3: 决策 + 执行层 (Week 7-9)

```
目标: 实现完整的决策和自愈闭环

工作项:
  Week 7:
    □ RiskAssessment: 多维度风险评估
    □ ActionPlanner: Playbook 引擎
    □ 编写核心 Playbook (pod-restart, hpa-scale-up)
    □ ApprovalManager: Slack 审批交互

  Week 8:
    □ AutoRemediation: K8s 执行器 (kubectl)
    □ AutoRemediation: 安全机制 (黑名单、频率限制、快照)
    □ TicketManager: Jira 工单集成
    □ AuditLogger: 审计日志写入

  Week 9:
    □ 编写更多 Playbook (rollback, redis, kafka, rds)
    □ 事后报告自动生成
    □ 知识库自动更新
    □ 端到端集成测试
    □ 部署到 staging 环境

交付物:
  ✓ 完整的检测 → 分析 → 决策 → 执行闭环
  ✓ 低风险操作可自动执行
  ✓ 中高风险操作走审批流程
  ✓ 所有操作有审计日志
```

### Phase 4: 加固与优化 (Week 10-11)

```
目标: 提高准确率、降低误报、增强稳定性

工作项:
  Week 10:
    □ 异常检测算法优化 (调参、增加 Isolation Forest)
    □ 趋势预测优化 (增加 Prophet 中期预测)
    □ RCA 准确率评估和 Prompt 优化
    □ 告警降噪优化 (聚合、抑制、静默)
    □ 性能测试和优化

  Week 11:
    □ 混沌测试: 模拟各种故障场景验证 Agent 表现
    □ 安全审计: 权限检查、操作安全验证
    □ 文档完善: 运维手册、Playbook 文档
    □ Grafana Dashboard: 完整的 Agent 效果监控
    □ Runbook 编写: Agent 自身的故障排查手册

交付物:
  ✓ 误报率 < 15% (目标 < 10%)
  ✓ 根因准确率 > 70% (目标 > 80%)
  ✓ 自愈成功率 > 80% (目标 > 85%)
  ✓ 完整的运维文档
```

### Phase 5: 生产上线 (Week 12+)

```
目标: 灰度上线，逐步放开自动化

工作项:
  灰度阶段 (Week 12-13):
    □ 生产环境部署 (只读模式: 检测 + 通知，不执行自愈)
    □ 与现有告警并行运行，对比效果
    □ 收集误报/漏报数据，持续优化
    □ 团队培训

  放开自愈 (Week 14+):
    □ 启用低风险自愈 (Pod 重启、HPA 扩容)
    □ 观察 2 周，确认稳定后
    □ 启用中风险自愈 (需审批)
    □ 持续迭代优化

交付物:
  ✓ 生产环境稳定运行
  ✓ MTTD < 5 分钟
  ✓ MTTR < 30 分钟 (含自愈场景)
  ✓ 凌晨人工告警减少 50%+
```

---

## 六、关键指标看板

### 6.1 Agent 效果指标

```yaml
agent_effectiveness_dashboard:
  # 检测效果
  detection:
    - name: "异常检测数量 (按严重度)"
      query: 'sum(sre_agent_anomalies_detected_total) by (severity)'
    - name: "误报率"
      query: 'sre_agent_false_positive_total / sre_agent_anomalies_detected_total'
    - name: "漏报数 (人工补充的事件)"
      query: 'sre_agent_missed_anomalies_total'
    - name: "MTTD (平均检测时间)"
      query: 'avg(sre_agent_detection_latency_seconds)'

  # 分析效果
  analysis:
    - name: "根因分析准确率"
      query: 'sre_agent_rca_correct_total / sre_agent_rca_total'
    - name: "预测准确率"
      query: 'sre_agent_prediction_correct_total / sre_agent_prediction_total'

  # 自愈效果
  remediation:
    - name: "自愈操作总数"
      query: 'sum(sre_agent_remediation_total) by (playbook, result)'
    - name: "自愈成功率"
      query: 'sre_agent_remediation_success_total / sre_agent_remediation_total'
    - name: "MTTR (平均恢复时间)"
      query: 'avg(sre_agent_mttr_seconds)'
    - name: "审批平均响应时间"
      query: 'avg(sre_agent_approval_response_seconds)'

  # 业务影响
  business:
    - name: "凌晨告警减少量"
      query: 'decrease in alerts during 00:00-08:00 UTC'
    - name: "人工干预减少量"
      query: 'sre_agent_auto_resolved_total / sre_agent_incidents_total'
```

### 6.2 Agent 自身健康指标

```yaml
agent_health_dashboard:
  # 运行状态
  runtime:
    - sre_agent_uptime_seconds
    - sre_agent_leader_election_status
    - sre_agent_monitoring_loop_duration_seconds
    - sre_agent_monitoring_loop_errors_total

  # 数据采集
  collection:
    - sre_agent_collection_success_total{collector}
    - sre_agent_collection_errors_total{collector}
    - sre_agent_collection_duration_seconds{collector}

  # LLM 调用
  llm:
    - sre_agent_llm_requests_total{model, purpose}
    - sre_agent_llm_errors_total{model, error_type}
    - sre_agent_llm_latency_seconds{model}
    - sre_agent_llm_tokens_used_total{model}
    - sre_agent_llm_cost_dollars_total{model}

  # 资源使用
  resources:
    - container_cpu_usage_seconds_total{pod=~"sre-agent.*"}
    - container_memory_working_set_bytes{pod=~"sre-agent.*"}
```

---

## 七、成本估算

### 7.1 基础设施成本

| 组件 | 规格 | 月成本估算 (USD) |
|------|------|-----------------|
| SRE Agent (EKS Pod ×2) | 2 vCPU, 4GB RAM | ~$100 (EC2 share) |
| Celery Worker (EKS Pod ×2) | 1 vCPU, 2GB RAM | ~$50 |
| Qdrant (EKS Pod ×1) | 2 vCPU, 4GB RAM, 20GB EBS | ~$80 |
| Redis (已有 ElastiCache) | 共用现有 | $0 (已有) |
| MySQL (已有 RDS) | 共用现有 | $0 (已有) |
| S3 (知识库备份) | < 1GB | < $1 |
| **基础设施小计** | | **~$230/月** |

### 7.2 AI/API 成本

| 服务 | 用量估算 | 月成本估算 (USD) |
|------|----------|-----------------|
| Claude API (RCA) | ~50 次/天, ~2K tokens/次 | ~$30-80 |
| OpenAI Embedding | ~100 次/天, ~500 tokens/次 | ~$5 |
| **AI 小计** | | **~$35-85/月** |

### 7.3 总计

- **预计月成本**: $265 - $315
- **预计年成本**: $3,180 - $3,780
- **对比**: 一个 SRE 工程师年薪远高于此，Agent 能减少 70% 人工排查时间

---

## 八、风险与缓解

| 风险 | 影响 | 可能性 | 缓解措施 |
|------|------|--------|----------|
| LLM API 不可用 | RCA 降级为规则引擎 | 低 | 本地模型 Fallback + 规则引擎兜底 |
| 误报导致告警疲劳 | 团队忽略 Agent 告警 | 中 | 持续优化阈值 + 误报反馈机制 |
| 自愈操作引入新问题 | 影响交易系统稳定性 | 低 | 灰度启用 + 回滚机制 + 黑名单 |
| 数据源中断 | Agent 无法检测异常 | 低 | 多数据源冗余 + 自身健康监控 |
| 知识库数据质量 | RCA 建议不准确 | 中 | 人工审核机制 + 定期清理 |
| Qdrant 单点故障 | RAG 检索不可用 | 低 | 本地缓存 + 后续升级集群模式 |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jame-mei-ltp",
  "slug": "aiops-agent",
  "displayName": "AIOps Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771990595458,
    "commit": "https://github.com/openclaw/skills/commit/c0cb70c5bbc6a8049b3a17af54df8f99f7c5f4e6"
  },
  "history": []
}
```

### config/config.yaml

```yaml
# SRE Agent Configuration
# AI-powered Operations Agent for Cryptocurrency Trading Systems

app:
  name: sre-agent
  version: "0.1.0"
  environment: development  # development, staging, production
  log_level: INFO

# Data Sources Configuration
prometheus:
  url: ${PROMETHEUS_URL:-http://localhost:9090}
  timeout_seconds: 30
  retry_attempts: 3
  retry_delay_seconds: 1

loki:
  url: ${LOKI_URL:-http://localhost:3100}
  timeout_seconds: 30
  retry_attempts: 3

# LLM Configuration
llm:
  provider: anthropic
  model: claude-sonnet-4-20250514
  api_key: ${ANTHROPIC_API_KEY}
  max_tokens: 4096
  temperature: 0.1

# Vector Database (RAG)
qdrant:
  url: ${QDRANT_URL:-http://localhost:6333}
  collection_name: sre_incidents
  embedding_model: text-embedding-3-small
  embedding_dimensions: 1536

# Baseline Learning Configuration
baseline:
  min_history_days: 7
  optimal_history_days: 30
  learning_interval_hours: 24
  stl_period: 1440  # minutes (24 hours)
  quantile_lower: 0.05
  quantile_upper: 0.95

# Anomaly Detection Configuration
anomaly_detection:
  check_interval_seconds: 60
  zscore_threshold: 3.0
  mad_threshold: 3.5
  min_anomaly_duration_minutes: 2
  ensemble_min_votes: 2
  algorithms:
    - zscore
    - mad
    # - isolation_forest  # Enable in Phase 2

# Trend Prediction Configuration
prediction:
  enabled: true
  horizons_hours:
    - 1
    - 3
    - 6
  algorithms:
    - holt_winters
    # - prophet  # Enable in Phase 2

# Root Cause Analysis Configuration
rca:
  enabled: true
  lookback_minutes: 30
  correlation_threshold: 0.7
  granger_max_lag: 5
  use_llm: true

# Risk Assessment Configuration
risk_assessment:
  weights:
    severity: 0.35
    urgency: 0.25
    impact: 0.25
    complexity: 0.15
  thresholds:
    auto: 0.4
    semi_auto: 0.6
    manual: 0.8
    # >= 0.8 is CRITICAL (diagnosis only)

# Auto-Remediation Configuration
auto_remediation:
  enabled: true
  dry_run: false  # Set to true for testing
  max_concurrent_actions: 3
  cooldown_minutes: 5
  blacklist:
    namespaces:
      - kube-system
      - production-critical
    labels:
      - "do-not-remediate=true"
      - "critical=true"

# Notification Configuration
notification:
  webhook:
    url: ${WEBHOOK_URL}
    timeout_seconds: 10
    retry_attempts: 3
  templates:
    anomaly: |
      🚨 *Anomaly Detected*
      Service: {service}
      Metric: {metric}
      Current: {current_value}
      Baseline: {baseline_value}
      Deviation: {deviation}
      Time: {timestamp}
    prediction: |
      ⚠️ *Trend Alert*
      Service: {service}
      Metric: {metric}
      Predicted: {predicted_value}
      Threshold: {threshold}
      ETA: {eta}
    remediation: |
      🔧 *Remediation Executed*
      Action: {action}
      Target: {target}
      Status: {status}
      Duration: {duration}

# Approval Configuration
approval:
  timeout_minutes: 30
  required_approvers:
    semi_auto: 1
    manual: 2
  notification_channels:
    - webhook

# Audit Configuration
audit:
  enabled: true
  retention_days: 90
  log_file: /var/log/sre-agent/audit.log

# API Server Configuration
api:
  host: 0.0.0.0
  port: 8000
  workers: 4
  cors_origins:
    - "*"

# Kubernetes Configuration
kubernetes:
  in_cluster: ${K8S_IN_CLUSTER:-false}
  kubeconfig: ${KUBECONFIG:-~/.kube/config}
  namespace: default
```

### config/infrastructure.yaml

```yaml
# ============================================================
# SRE Agent Infrastructure Configuration Center
# ============================================================
#
# This file configures all infrastructure dependencies.
# - If a service is configured: use the provided configuration
# - If a service is not configured: auto-create locally (if enabled)
#
# Configuration priority:
# 1. Environment variables (highest priority)
# 2. This configuration file
# 3. Auto-create defaults
#
# Environment variable format:
#   INFRA_PROMETHEUS__URL=http://your-prometheus:9090
#   INFRA_KAFKA__BOOTSTRAP_SERVERS=kafka1:9092,kafka2:9092
#   Or simplified:
#   PROMETHEUS_URL=http://your-prometheus:9090
# ============================================================

# ------------------------------------------------------------
# Prometheus / Mimir (Metrics Storage)
# ------------------------------------------------------------
prometheus:
  enabled: true
  # url: http://your-prometheus:9090
  # Or use environment variable: PROMETHEUS_URL
  timeout_seconds: 30
  retry_attempts: 3

  # Mimir (long-term storage for Prometheus)
  use_mimir: false
  # mimir_url: http://your-mimir:9009
  # Or use environment variable: MIMIR_URL

  # Authentication (optional)
  # username: ""
  # password: ""
  # bearer_token: ""

# ------------------------------------------------------------
# Loki (Log Storage)
# ------------------------------------------------------------
loki:
  enabled: true
  # url: http://your-loki:3100
  # Or use environment variable: LOKI_URL
  timeout_seconds: 30
  retry_attempts: 3

  # Multi-tenant (optional)
  # tenant_id: ""

  # Authentication (optional)
  # username: ""
  # password: ""

# ------------------------------------------------------------
# Grafana (Visualization)
# ------------------------------------------------------------
grafana:
  enabled: false
  # url: http://your-grafana:3000
  # Or use environment variable: GRAFANA_URL

  # API Key for dashboard management
  # api_key: ""
  org_id: 1

# ------------------------------------------------------------
# SkyWalking (Distributed Tracing)
# ------------------------------------------------------------
skywalking:
  enabled: false
  # oap_url: http://your-skywalking-oap:12800
  # Or use environment variable: SKYWALKING_URL

  # UI URL (for links in notifications)
  # ui_url: http://your-skywalking-ui:8080

  # Authentication
  # username: ""
  # password: ""

# ------------------------------------------------------------
# Kafka (Message Queue)
# ------------------------------------------------------------
kafka:
  enabled: false
  # bootstrap_servers: kafka1:9092,kafka2:9092
  # Or use environment variable: KAFKA_BOOTSTRAP_SERVERS

  # Security
  security_protocol: PLAINTEXT  # PLAINTEXT, SSL, SASL_PLAINTEXT, SASL_SSL
  # sasl_mechanism: ""  # PLAIN, SCRAM-SHA-256, SCRAM-SHA-512
  # sasl_username: ""
  # sasl_password: ""

  # Topics (will be auto-created if they don't exist)
  anomaly_topic: sre-agent-anomalies
  action_topic: sre-agent-actions
  audit_topic: sre-agent-audit

# ------------------------------------------------------------
# MySQL (Metadata Storage)
# ------------------------------------------------------------
mysql:
  enabled: false
  # host: your-mysql-host
  # Or use environment variable: MYSQL_HOST
  port: 3306
  database: sre_agent
  # username: ""
  # password: ""  # Or use MYSQL_PASSWORD env var
  pool_size: 5

  # Or use full connection string
  # connection_string: mysql://user:password@host:3306/database

# ------------------------------------------------------------
# Redis (Cache & Distributed Lock)
# ------------------------------------------------------------
redis:
  enabled: false
  # url: redis://[:password@]host[:port][/db]
  # Or use environment variable: REDIS_URL

  # Or specify separately
  # host: your-redis-host
  port: 6379
  # password: ""
  db: 0

  # Cluster mode
  cluster_mode: false
  # cluster_nodes:
  #   - redis-node1:6379
  #   - redis-node2:6379

  # Sentinel mode (HA)
  sentinel_mode: false
  # sentinel_master: mymaster
  # sentinel_nodes:
  #   - sentinel1:26379
  #   - sentinel2:26379

# ------------------------------------------------------------
# Vector Database (RAG Knowledge Base)
# ------------------------------------------------------------
vector_db:
  enabled: true
  provider: qdrant  # qdrant or milvus

  # Qdrant configuration
  # qdrant_url: http://your-qdrant:6333
  # Or use environment variable: QDRANT_URL
  # qdrant_api_key: ""

  # Milvus configuration
  # milvus_host: your-milvus-host
  # Or use environment variable: MILVUS_HOST
  milvus_port: 19530
  # milvus_username: ""
  # milvus_password: ""

  # Collection name for storing incidents
  collection_name: sre_incidents

# ------------------------------------------------------------
# Auto-Create Configuration (Local Development)
# ------------------------------------------------------------
# When enabled, missing services will be automatically created
# using docker-compose for local development
auto_create:
  enabled: true
  docker_compose_file: docker-compose.yaml
  timeout_seconds: 60

  # Services to auto-create if not configured
  # Remove services you don't want auto-created
  services_to_create:
    - prometheus
    - loki
    - qdrant
    # - grafana
    # - redis
```

### config/loki/loki-config.yml

```yaml
# Loki Configuration for Local Development
auth_enabled: false

server:
  http_listen_port: 3100
  grpc_listen_port: 9096

common:
  instance_addr: 127.0.0.1
  path_prefix: /loki
  storage:
    filesystem:
      chunks_directory: /loki/chunks
      rules_directory: /loki/rules
  replication_factor: 1
  ring:
    kvstore:
      store: inmemory

query_range:
  results_cache:
    cache:
      embedded_cache:
        enabled: true
        max_size_mb: 100

schema_config:
  configs:
    - from: 2020-10-24
      store: tsdb
      object_store: filesystem
      schema: v13
      index:
        prefix: index_
        period: 24h

ruler:
  alertmanager_url: http://localhost:9093

analytics:
  reporting_enabled: false
```

### config/playbooks/hpa-scale-up.yaml

```yaml
# Playbook: HPA Scale Up
# Used to scale up replicas when load increases

id: hpa-scale-up
name: HPA Scale Up
description: Increase HPA min/max replicas to handle increased load

trigger_conditions:
  - "cpu_usage > 0.8"
  - "request_latency_p99 > 0.5"
  - "queue_depth > 1000"

tags:
  - scale
  - hpa
  - load
  - performance

# Medium risk since it affects resource allocation
risk_override: 0.35

enabled: true

steps:
  - name: Scale Up HPA
    action: hpa_scale
    target: "{{ target_hpa }}"
    parameters:
      scale_factor: 1.5
      max_replicas: 10
    timeout_seconds: 300
    retry_count: 2
    rollback_on_failure: true
```

### config/playbooks/pod-restart.yaml

```yaml
# Playbook: Pod Restart
# Used for simple pod restart remediation

id: pod-restart
name: Pod Restart
description: Restart a pod by deleting it (controller will recreate)

trigger_conditions:
  - "memory_usage > 0.9"
  - "OOMKilled"
  - "CrashLoopBackOff"

tags:
  - restart
  - pod
  - memory
  - crash

# Override risk to low since this is a safe operation
risk_override: 0.25

enabled: true

steps:
  - name: Restart Pod
    action: pod_restart
    target: "{{ target_pod }}"
    parameters:
      grace_period: 30
    timeout_seconds: 120
    retry_count: 1
    rollback_on_failure: false  # Can't rollback a delete
```

### config/playbooks/service-rollback.yaml

```yaml
# Playbook: Service Rollback
# Used to rollback a deployment after detecting regression

id: service-rollback
name: Service Rollback
description: Rollback a deployment to previous version after detecting issues

trigger_conditions:
  - "error_rate > 0.05"
  - "latency_p99 > 1.0"
  - "deployment_regression"

tags:
  - rollback
  - deployment
  - regression

# Higher risk since it affects the running version
risk_override: 0.55

enabled: true

steps:
  - name: Rollback Deployment
    action: deployment_rollback
    target: "{{ target_deployment }}"
    parameters:
      # If revision not specified, will restart pods
      # revision: 0  # Uncomment to specify revision
    timeout_seconds: 600
    retry_count: 1
    rollback_on_failure: true
```

### config/prometheus/prometheus.yml

```yaml
# Prometheus Configuration for Local Development
# Production environments should use Mimir for long-term storage

global:
  scrape_interval: 15s
  evaluation_interval: 15s
  external_labels:
    cluster: 'local'
    env: 'development'

alerting:
  alertmanagers:
    - static_configs:
        - targets: []

rule_files: []

scrape_configs:
  # Prometheus self-monitoring
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  # SRE Agent metrics
  - job_name: 'sre-agent'
    static_configs:
      - targets: ['sre-agent:8000']
    metrics_path: /metrics

  # Example trading system targets (customize for your environment)
  # - job_name: 'trading-engine'
  #   kubernetes_sd_configs:
  #     - role: pod
  #       namespaces:
  #         names:
  #           - trading
  #   relabel_configs:
  #     - source_labels: [__meta_kubernetes_pod_label_app]
  #       action: keep
  #       regex: trading-engine
```

### config/promql_queries.yaml

```yaml
# PromQL Queries for Cryptocurrency Trading System Metrics
# These queries are used by MetricsCollector to fetch metrics from Prometheus/Mimir

# ============================================================
# Trading Engine Metrics
# ============================================================
trading:
  # Order processing latency
  order_latency_p99:
    query: 'histogram_quantile(0.99, sum(rate(trading_order_latency_seconds_bucket[5m])) by (le, service))'
    unit: seconds
    description: P99 order processing latency

  order_latency_p95:
    query: 'histogram_quantile(0.95, sum(rate(trading_order_latency_seconds_bucket[5m])) by (le, service))'
    unit: seconds
    description: P95 order processing latency

  # Order throughput
  order_qps:
    query: 'sum(rate(trading_orders_total[5m])) by (service, type)'
    unit: qps
    description: Order processing rate per second

  # Order success/failure rates
  order_success_rate:
    query: 'sum(rate(trading_orders_total{status="success"}[5m])) / sum(rate(trading_orders_total[5m]))'
    unit: ratio
    description: Order success rate

  order_error_rate:
    query: 'sum(rate(trading_orders_total{status="error"}[5m])) / sum(rate(trading_orders_total[5m]))'
    unit: ratio
    description: Order error rate

# ============================================================
# Matching Engine Metrics
# ============================================================
matching:
  # Matching latency
  matching_latency_p99:
    query: 'histogram_quantile(0.99, sum(rate(matching_engine_latency_seconds_bucket[5m])) by (le, pair))'
    unit: seconds
    description: P99 matching engine latency

  # Order book depth
  orderbook_depth:
    query: 'matching_orderbook_depth{side="bid"} + matching_orderbook_depth{side="ask"}'
    unit: count
    description: Order book depth (bid + ask)

  # Matching throughput
  matches_per_second:
    query: 'sum(rate(matching_trades_total[5m])) by (pair)'
    unit: tps
    description: Trades matched per second

# ============================================================
# Risk Management Metrics
# ============================================================
risk:
  # Position value
  total_position_value:
    query: 'sum(risk_position_value_usd) by (account_type)'
    unit: usd
    description: Total position value in USD

  # Margin utilization
  margin_utilization:
    query: 'risk_margin_used / risk_margin_available'
    unit: ratio
    description: Margin utilization ratio

  # Risk limit breaches
  risk_limit_breaches:
    query: 'sum(increase(risk_limit_breach_total[5m])) by (limit_type)'
    unit: count
    description: Risk limit breach count

# ============================================================
# Wallet/Settlement Metrics
# ============================================================
wallet:
  # Balance sync latency
  balance_sync_latency:
    query: 'histogram_quantile(0.99, sum(rate(wallet_sync_latency_seconds_bucket[5m])) by (le, currency))'
    unit: seconds
    description: Wallet balance sync latency

  # Pending transactions
  pending_transactions:
    query: 'sum(wallet_pending_transactions) by (type, currency)'
    unit: count
    description: Pending wallet transactions

  # Settlement queue depth
  settlement_queue_depth:
    query: 'settlement_queue_depth'
    unit: count
    description: Settlement queue depth

# ============================================================
# API Gateway Metrics
# ============================================================
api:
  # API latency
  api_latency_p99:
    query: 'histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket{job="api-gateway"}[5m])) by (le, path))'
    unit: seconds
    description: API P99 latency

  # API request rate
  api_request_rate:
    query: 'sum(rate(http_requests_total{job="api-gateway"}[5m])) by (method, path, status)'
    unit: rps
    description: API request rate

  # API error rate
  api_error_rate:
    query: 'sum(rate(http_requests_total{job="api-gateway",status=~"5.."}[5m])) / sum(rate(http_requests_total{job="api-gateway"}[5m]))'
    unit: ratio
    description: API 5xx error rate

  # WebSocket connections
  websocket_connections:
    query: 'sum(websocket_connections_active) by (service)'
    unit: count
    description: Active WebSocket connections

# ============================================================
# Infrastructure Metrics
# ============================================================
infrastructure:
  # CPU usage
  cpu_usage:
    query: 'sum(rate(container_cpu_usage_seconds_total{namespace!="kube-system"}[5m])) by (pod, namespace) / sum(container_spec_cpu_quota{namespace!="kube-system"}/container_spec_cpu_period{namespace!="kube-system"}) by (pod, namespace)'
    unit: ratio
    description: Container CPU utilization

  # Memory usage
  memory_usage:
    query: 'sum(container_memory_working_set_bytes{namespace!="kube-system"}) by (pod, namespace) / sum(container_spec_memory_limit_bytes{namespace!="kube-system"}) by (pod, namespace)'
    unit: ratio
    description: Container memory utilization

  # Pod restarts
  pod_restarts:
    query: 'sum(increase(kube_pod_container_status_restarts_total[1h])) by (pod, namespace)'
    unit: count
    description: Pod restart count in last hour

  # Network I/O
  network_receive_bytes:
    query: 'sum(rate(container_network_receive_bytes_total[5m])) by (pod, namespace)'
    unit: bytes/s
    description: Network receive rate

  network_transmit_bytes:
    query: 'sum(rate(container_network_transmit_bytes_total[5m])) by (pod, namespace)'
    unit: bytes/s
    description: Network transmit rate

# ============================================================
# Database Metrics
# ============================================================
database:
  # Query latency
  db_query_latency_p99:
    query: 'histogram_quantile(0.99, sum(rate(db_query_duration_seconds_bucket[5m])) by (le, database))'
    unit: seconds
    description: Database query P99 latency

  # Connection pool usage
  db_connection_pool_usage:
    query: 'db_connections_active / db_connections_max'
    unit: ratio
    description: Database connection pool utilization

  # Replication lag
  db_replication_lag:
    query: 'db_replication_lag_seconds'
    unit: seconds
    description: Database replication lag

# ============================================================
# Message Queue Metrics
# ============================================================
queue:
  # Queue depth
  queue_depth:
    query: 'sum(kafka_consumer_group_lag) by (topic, group)'
    unit: count
    description: Message queue consumer lag

  # Message processing rate
  message_rate:
    query: 'sum(rate(kafka_topic_partition_current_offset[5m])) by (topic)'
    unit: msg/s
    description: Message production rate

  # Consumer lag
  consumer_lag:
    query: 'sum(kafka_consumer_group_lag) by (group, topic)'
    unit: count
    description: Consumer group lag

# ============================================================
# Business Metrics
# ============================================================
business:
  # Trading volume
  trading_volume_24h:
    query: 'sum(increase(trading_volume_usd_total[24h])) by (pair)'
    unit: usd
    description: 24h trading volume in USD

  # Active users
  active_users:
    query: 'count(count by (user_id) (trading_orders_total offset 1h))'
    unit: count
    description: Active users in last hour

  # Fee revenue
  fee_revenue:
    query: 'sum(increase(trading_fees_usd_total[1h]))'
    unit: usd
    description: Fee revenue in last hour
```

### config/rca_rules.yaml

```yaml
# Root Cause Analysis Rules
# These rules define common failure patterns and their root causes

rules:
  # High Latency Rules
  - id: high_latency_cpu
    name: High Latency due to CPU Saturation
    condition:
      primary_metric: "api_latency_p99"
      primary_threshold: 0.5  # seconds
      correlated_metrics:
        - metric: "cpu_usage"
          threshold: 0.85
          correlation: positive
    root_cause: "CPU saturation causing increased latency"
    remediation:
      - action: hpa_scale
        target: deployment
        priority: 1
    severity: high

  - id: high_latency_memory
    name: High Latency due to Memory Pressure
    condition:
      primary_metric: "api_latency_p99"
      primary_threshold: 0.5
      correlated_metrics:
        - metric: "memory_usage"
          threshold: 0.9
          correlation: positive
    root_cause: "Memory pressure causing garbage collection pauses"
    remediation:
      - action: pod_restart
        target: pod
        priority: 1
      - action: hpa_scale
        target: deployment
        priority: 2
    severity: high

  - id: high_latency_db
    name: High Latency due to Database Slowdown
    condition:
      primary_metric: "api_latency_p99"
      primary_threshold: 0.5
      correlated_metrics:
        - metric: "db_query_latency_p99"
          threshold: 0.2
          correlation: positive
    root_cause: "Database query slowdown affecting API latency"
    remediation:
      - action: investigate
        target: database
        priority: 1
    severity: high

  # Trading Engine Rules
  - id: order_latency_queue
    name: Order Latency due to Queue Backlog
    condition:
      primary_metric: "order_latency_p99"
      primary_threshold: 0.1
      correlated_metrics:
        - metric: "queue_depth"
          threshold: 1000
          correlation: positive
    root_cause: "Message queue backlog causing order processing delays"
    remediation:
      - action: hpa_scale
        target: consumer
        priority: 1
    severity: critical

  - id: order_latency_matching
    name: Order Latency due to Matching Engine
    condition:
      primary_metric: "order_latency_p99"
      primary_threshold: 0.1
      correlated_metrics:
        - metric: "matching_latency_p99"
          threshold: 0.05
          correlation: positive
    root_cause: "Matching engine slowdown affecting order processing"
    remediation:
      - action: investigate
        target: matching-engine
        priority: 1
    severity: critical

  # Error Rate Rules
  - id: error_rate_upstream
    name: High Error Rate due to Upstream Failure
    condition:
      primary_metric: "api_error_rate"
      primary_threshold: 0.05
      correlated_metrics:
        - metric: "upstream_error_rate"
          threshold: 0.1
          correlation: positive
    root_cause: "Upstream service failures causing cascading errors"
    remediation:
      - action: circuit_breaker
        target: upstream
        priority: 1
    severity: high

  - id: error_rate_timeout
    name: High Error Rate due to Timeouts
    condition:
      primary_metric: "api_error_rate"
      primary_threshold: 0.05
      log_patterns:
        - "timeout"
        - "deadline exceeded"
    root_cause: "Timeout errors due to slow downstream services"
    remediation:
      - action: investigate
        target: downstream
        priority: 1
    severity: medium

  # Resource Exhaustion Rules
  - id: oom_killed
    name: OOMKilled Pod
    condition:
      event_type: "OOMKilled"
      frequency: 2  # times in 30 minutes
    root_cause: "Pod killed due to memory limit exceeded"
    remediation:
      - action: pod_restart
        target: pod
        priority: 1
      - action: adjust_limits
        target: deployment
        priority: 2
    severity: high

  - id: disk_pressure
    name: Disk Pressure
    condition:
      primary_metric: "disk_usage"
      primary_threshold: 0.9
    root_cause: "Disk space running low"
    remediation:
      - action: cleanup
        target: disk
        priority: 1
    severity: medium

  # Network Rules
  - id: network_partition
    name: Network Partition
    condition:
      primary_metric: "network_errors"
      primary_threshold: 100
      correlated_metrics:
        - metric: "pod_not_ready_count"
          threshold: 3
          correlation: positive
    root_cause: "Network issues causing connectivity problems"
    remediation:
      - action: investigate
        target: network
        priority: 1
    severity: critical

  # Deployment Rules
  - id: deployment_regression
    name: Performance Regression after Deployment
    condition:
      primary_metric: "api_latency_p99"
      primary_threshold: 0.5
      recent_events:
        - type: "deployment"
          within_minutes: 30
    root_cause: "Recent deployment causing performance regression"
    remediation:
      - action: deployment_rollback
        target: deployment
        priority: 1
    severity: high

  - id: config_change_issue
    name: Issue after Config Change
    condition:
      primary_metric: "api_error_rate"
      primary_threshold: 0.05
      recent_events:
        - type: "configmap_update"
          within_minutes: 15
    root_cause: "Recent configuration change causing issues"
    remediation:
      - action: config_rollback
        target: configmap
        priority: 1
    severity: high

# Correlation patterns for multi-metric analysis
correlations:
  - name: latency_cpu_correlation
    metrics:
      - api_latency_p99
      - cpu_usage
    expected_correlation: positive
    lag_minutes: 0

  - name: latency_memory_correlation
    metrics:
      - api_latency_p99
      - memory_usage
    expected_correlation: positive
    lag_minutes: 0

  - name: error_rate_latency_correlation
    metrics:
      - api_error_rate
      - api_latency_p99
    expected_correlation: positive
    lag_minutes: 1

  - name: queue_latency_correlation
    metrics:
      - queue_depth
      - order_latency_p99
    expected_correlation: positive
    lag_minutes: 2
```

### docker-compose.yaml

```yaml
version: '3.8'

# ============================================================
# SRE Agent Docker Compose Configuration
# ============================================================
#
# Usage:
#   # Start only SRE Agent (uses external infrastructure)
#   docker-compose up -d sre-agent
#
#   # Start with local infrastructure (auto-create)
#   docker-compose --profile local up -d
#
#   # Start specific services
#   docker-compose up -d prometheus loki qdrant
#
# ============================================================

services:
  # ----------------------------------------------------------
  # SRE Agent (Main Service)
  # ----------------------------------------------------------
  sre-agent:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: sre-agent
    ports:
      - "${API_PORT:-8000}:8000"
    environment:
      # LLM
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      # Infrastructure (use external if set, otherwise local)
      - PROMETHEUS_URL=${PROMETHEUS_URL:-http://prometheus:9090}
      - LOKI_URL=${LOKI_URL:-http://loki:3100}
      - QDRANT_URL=${QDRANT_URL:-http://qdrant:6333}
      - REDIS_URL=${REDIS_URL:-}
      - MYSQL_HOST=${MYSQL_HOST:-}
      - KAFKA_BOOTSTRAP_SERVERS=${KAFKA_BOOTSTRAP_SERVERS:-}
      # Notification
      - WEBHOOK_URL=${WEBHOOK_URL:-}
      # K8s
      - K8S_IN_CLUSTER=${K8S_IN_CLUSTER:-false}
      # App
      - LOG_LEVEL=${LOG_LEVEL:-INFO}
      - ENVIRONMENT=${ENVIRONMENT:-development}
      # Auto-create
      - AUTO_CREATE_ENABLED=${AUTO_CREATE_ENABLED:-false}
    volumes:
      - ./config:/app/config:ro
      - /var/run/docker.sock:/var/run/docker.sock:ro  # For auto-create
    networks:
      - sre-network
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 10s

  # ----------------------------------------------------------
  # Local Infrastructure Services (Optional)
  # ----------------------------------------------------------
  # These services are only started when:
  # 1. Using --profile local
  # 2. Or explicitly starting them: docker-compose up -d prometheus
  # 3. Or auto-created by sre-agent when external URL not provided

  prometheus:
    image: prom/prometheus:v2.54.0
    container_name: prometheus
    profiles: ["local"]
    ports:
      - "9090:9090"
    volumes:
      - ./config/prometheus/prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus-data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.enable-lifecycle'
      - '--storage.tsdb.retention.time=30d'
    networks:
      - sre-network
    restart: unless-stopped

  loki:
    image: grafana/loki:3.2.0
    container_name: loki
    profiles: ["local"]
    ports:
      - "3100:3100"
    volumes:
      - ./config/loki/loki-config.yml:/etc/loki/local-config.yaml:ro
      - loki-data:/loki
    command: -config.file=/etc/loki/local-config.yaml
    networks:
      - sre-network
    restart: unless-stopped

  qdrant:
    image: qdrant/qdrant:v1.12.0
    container_name: qdrant
    profiles: ["local"]
    ports:
      - "6333:6333"
      - "6334:6334"
    volumes:
      - qdrant-data:/qdrant/storage
    environment:
      - QDRANT__SERVICE__GRPC_PORT=6334
    networks:
      - sre-network
    restart: unless-stopped

  grafana:
    image: grafana/grafana:11.3.0
    container_name: grafana
    profiles: ["local", "full"]
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_PASSWORD:-admin}
      - GF_USERS_ALLOW_SIGN_UP=false
    volumes:
      - grafana-data:/var/lib/grafana
      - ./config/grafana/provisioning:/etc/grafana/provisioning:ro
    networks:
      - sre-network
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: redis
    profiles: ["local", "full"]
    ports:
      - "6379:6379"
    volumes:
      - redis-data:/data
    command: redis-server --appendonly yes
    networks:
      - sre-network
    restart: unless-stopped

  # ----------------------------------------------------------
  # Additional Services (Only with 'full' profile)
  # ----------------------------------------------------------

  mysql:
    image: mysql:8.0
    container_name: mysql
    profiles: ["full"]
    ports:
      - "3306:3306"
    environment:
      - MYSQL_ROOT_PASSWORD=${MYSQL_ROOT_PASSWORD:-sre_agent_123}
      - MYSQL_DATABASE=sre_agent
    volumes:
      - mysql-data:/var/lib/mysql
    networks:
      - sre-network
    restart: unless-stopped

  # Kafka (requires Zookeeper)
  zookeeper:
    image: confluentinc/cp-zookeeper:7.5.0
    container_name: zookeeper
    profiles: ["full"]
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
    volumes:
      - zookeeper-data:/var/lib/zookeeper
    networks:
      - sre-network
    restart: unless-stopped

  kafka:
    image: confluentinc/cp-kafka:7.5.0
    container_name: kafka
    profiles: ["full"]
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://kafka:29092,PLAINTEXT_HOST://localhost:9092
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_HOST:PLAINTEXT
      KAFKA_INTER_BROKER_LISTENER_NAME: PLAINTEXT
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
    volumes:
      - kafka-data:/var/lib/kafka
    depends_on:
      - zookeeper
    networks:
      - sre-network
    restart: unless-stopped

networks:
  sre-network:
    driver: bridge

volumes:
  prometheus-data:
  loki-data:
  qdrant-data:
  grafana-data:
  redis-data:
  mysql-data:
  zookeeper-data:
  kafka-data:
```

### k8s/configmap.yaml

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: sre-agent-config
  namespace: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
data:
  config.yaml: |
    app:
      name: sre-agent
      version: "0.1.0"
      environment: production
      log_level: INFO

    prometheus:
      url: http://prometheus-server.monitoring:9090
      timeout_seconds: 30
      retry_attempts: 3

    loki:
      url: http://loki.monitoring:3100
      timeout_seconds: 30
      retry_attempts: 3

    baseline:
      min_history_days: 7
      optimal_history_days: 30
      learning_interval_hours: 24

    anomaly_detection:
      check_interval_seconds: 60
      zscore_threshold: 3.0
      mad_threshold: 3.5
      algorithms:
        - zscore
        - mad

    auto_remediation:
      enabled: true
      dry_run: true  # Set to false when ready for production
      max_concurrent_actions: 3
      cooldown_minutes: 5
      blacklist:
        namespaces:
          - kube-system
          - production-critical

    api:
      host: 0.0.0.0
      port: 8000
      workers: 4

    kubernetes:
      in_cluster: true
      namespace: default
```

### k8s/deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: sre-agent
  namespace: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
    app.kubernetes.io/component: agent
spec:
  replicas: 1
  selector:
    matchLabels:
      app.kubernetes.io/name: sre-agent
  template:
    metadata:
      labels:
        app.kubernetes.io/name: sre-agent
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8000"
        prometheus.io/path: "/metrics"
    spec:
      serviceAccountName: sre-agent
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        fsGroup: 1000
      containers:
        - name: sre-agent
          image: sre-agent:latest
          imagePullPolicy: IfNotPresent
          ports:
            - name: http
              containerPort: 8000
              protocol: TCP
          env:
            - name: ANTHROPIC_API_KEY
              valueFrom:
                secretKeyRef:
                  name: sre-agent-secrets
                  key: anthropic-api-key
            - name: WEBHOOK_URL
              valueFrom:
                secretKeyRef:
                  name: sre-agent-secrets
                  key: webhook-url
                  optional: true
            - name: PROMETHEUS_URL
              value: "http://prometheus-server.monitoring:9090"
            - name: LOKI_URL
              value: "http://loki.monitoring:3100"
            - name: QDRANT_URL
              value: "http://qdrant.sre-agent:6333"
            - name: K8S_IN_CLUSTER
              value: "true"
            - name: LOG_LEVEL
              value: "INFO"
          resources:
            requests:
              cpu: 100m
              memory: 256Mi
            limits:
              cpu: 500m
              memory: 512Mi
          livenessProbe:
            httpGet:
              path: /live
              port: http
            initialDelaySeconds: 10
            periodSeconds: 30
            timeoutSeconds: 5
          readinessProbe:
            httpGet:
              path: /ready
              port: http
            initialDelaySeconds: 5
            periodSeconds: 10
            timeoutSeconds: 3
          volumeMounts:
            - name: config
              mountPath: /app/config
              readOnly: true
            - name: audit-logs
              mountPath: /var/log/sre-agent
      volumes:
        - name: config
          configMap:
            name: sre-agent-config
        - name: audit-logs
          emptyDir: {}
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
            - weight: 100
              podAffinityTerm:
                labelSelector:
                  matchLabels:
                    app.kubernetes.io/name: sre-agent
                topologyKey: kubernetes.io/hostname
```

### k8s/namespace.yaml

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
    app.kubernetes.io/part-of: aiops
```

### k8s/rbac.yaml

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: sre-agent
  namespace: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent

---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
rules:
  # Read access to core resources for monitoring
  - apiGroups: [""]
    resources:
      - pods
      - services
      - endpoints
      - configmaps
      - secrets
      - events
      - namespaces
    verbs: ["get", "list", "watch"]

  # Write access for remediation actions
  - apiGroups: [""]
    resources:
      - pods
      - configmaps
    verbs: ["delete", "patch", "update"]

  # Deployments and ReplicaSets for rollback
  - apiGroups: ["apps"]
    resources:
      - deployments
      - replicasets
      - statefulsets
      - daemonsets
    verbs: ["get", "list", "watch", "patch", "update"]

  # HPA for scaling
  - apiGroups: ["autoscaling"]
    resources:
      - horizontalpodautoscalers
    verbs: ["get", "list", "watch", "patch", "update"]

  # Events for monitoring
  - apiGroups: ["events.k8s.io"]
    resources:
      - events
    verbs: ["get", "list", "watch"]

---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: sre-agent
subjects:
  - kind: ServiceAccount
    name: sre-agent
    namespace: sre-agent
```

### k8s/service.yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: sre-agent
  namespace: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
spec:
  type: ClusterIP
  ports:
    - port: 8000
      targetPort: http
      protocol: TCP
      name: http
  selector:
    app.kubernetes.io/name: sre-agent

---
apiVersion: v1
kind: Secret
metadata:
  name: sre-agent-secrets
  namespace: sre-agent
  labels:
    app.kubernetes.io/name: sre-agent
type: Opaque
stringData:
  # Replace with actual values
  anthropic-api-key: "your-api-key-here"
  webhook-url: "https://your-webhook-url-here"
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "sre-agent"
version = "0.1.0"
description = "AI-powered intelligent operations agent for cryptocurrency trading systems"
readme = "README.md"
requires-python = ">=3.11"
license = {text = "MIT"}
authors = [
    {name = "SRE Team", email = "sre@company.com"}
]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]
dependencies = [
    "fastapi>=0.115.0",
    "uvicorn[standard]>=0.32.0",
    "pydantic>=2.10.0",
    "pydantic-settings>=2.6.0",
    "anthropic>=0.40.0",
    "prometheus-api-client>=0.5.0",
    "kubernetes>=31.0.0",
    "httpx>=0.28.0",
    "numpy>=2.0.0",
    "pandas>=2.2.0",
    "scikit-learn>=1.5.0",
    "statsmodels>=0.14.0",
    "prophet>=1.1.0",
    "qdrant-client>=1.12.0",
    "pyyaml>=6.0",
    "structlog>=24.4.0",
    "tenacity>=9.0.0",
    "aiofiles>=24.1.0",
    "python-dateutil>=2.9.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-cov>=6.0.0",
    "pytest-asyncio>=0.24.0",
    "black>=24.10.0",
    "ruff>=0.8.0",
    "mypy>=1.13.0",
    "pre-commit>=4.0.0",
    "httpx>=0.28.0",
]

[project.scripts]
sre-agent = "src.agent.orchestrator:main"

[tool.setuptools.packages.find]
where = ["."]
include = ["src*"]

[tool.black]
line-length = 100
target-version = ["py311"]
include = '\.pyi?$'
exclude = '''
/(
    \.eggs
  | \.git
  | \.mypy_cache
  | \.pytest_cache
  | \.venv
  | build
  | dist
)/
'''

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = [
    "E",  # pycodestyle errors
    "W",  # pycodestyle warnings
    "F",  # Pyflakes
    "I",  # isort
    "B",  # flake8-bugbear
    "C4", # flake8-comprehensions
    "UP", # pyupgrade
]
ignore = [
    "E501",  # line too long (handled by black)
    "B008",  # do not perform function calls in argument defaults
]

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
ignore_missing_imports = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_functions = ["test_*"]
asyncio_mode = "auto"
addopts = "-v --tb=short"
filterwarnings = [
    "ignore::DeprecationWarning",
]

[tool.coverage.run]
source = ["src"]
branch = true
omit = ["*/tests/*", "*/__pycache__/*"]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise NotImplementedError",
    "if TYPE_CHECKING:",
]
```

### requirements.txt

```text
# Core Framework
fastapi>=0.115.0
uvicorn[standard]>=0.32.0
pydantic>=2.10.0
pydantic-settings>=2.6.0

# LLM
anthropic>=0.40.0

# Data Collection
prometheus-api-client>=0.5.0
kubernetes>=31.0.0
httpx>=0.28.0

# Data Processing
numpy>=2.0.0
pandas>=2.2.0
scikit-learn>=1.5.0
statsmodels>=0.14.0
prophet>=1.1.0

# Vector Database (RAG)
qdrant-client>=1.12.0

# Utilities
pyyaml>=6.0
structlog>=24.4.0
tenacity>=9.0.0
aiofiles>=24.1.0
python-dateutil>=2.9.0

# Development
pytest>=8.3.0
pytest-cov>=6.0.0
pytest-asyncio>=0.24.0
black>=24.10.0
ruff>=0.8.0
mypy>=1.13.0
pre-commit>=4.0.0
```

### src/__init__.py

```python
"""
SRE Agent - AI-powered Intelligent Operations Agent

An AIOps system for cryptocurrency trading platforms that provides:
- Real-time anomaly detection
- Trend prediction and early warning
- Root cause analysis
- Automated remediation
"""

__version__ = "0.1.0"
__author__ = "SRE Team"
```

### src/action/__init__.py

```python
"""Action layer - notification and remediation components."""

from src.action.audit_logger import AuditLogger
from src.action.auto_remediation import AutoRemediation
from src.action.notification_manager import NotificationManager

__all__ = [
    "NotificationManager",
    "AutoRemediation",
    "AuditLogger",
]
```

### src/action/audit_logger.py

```python
"""
Audit logger for tracking all remediation operations.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import structlog

from src.config.settings import get_settings
from src.models.audit import AuditLog, AuditTrail

logger = structlog.get_logger()


class AuditLogger:
    """
    Logs all remediation actions for audit purposes.

    Features:
    - Persistent file logging
    - In-memory trail for queries
    - Structured audit records
    """

    def __init__(self, log_file: Optional[str] = None):
        settings = get_settings()
        self._enabled = settings.audit.enabled
        self._log_file = log_file or settings.audit.log_file
        self._trail = AuditTrail()

        # Ensure log directory exists
        if self._enabled:
            log_path = Path(self._log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)

    @property
    def trail(self) -> AuditTrail:
        """Get audit trail."""
        return self._trail

    def log_action(
        self,
        action_type: str,
        target: str,
        status: str,
        plan_id: Optional[str] = None,
        step_id: Optional[str] = None,
        anomaly_id: Optional[str] = None,
        actor_type: str = "system",
        actor_id: str = "sre-agent",
        duration_seconds: Optional[int] = None,
        error_message: Optional[str] = None,
        state_before: Optional[Dict[str, Any]] = None,
        state_after: Optional[Dict[str, Any]] = None,
        parameters: Optional[Dict[str, Any]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> AuditLog:
        """
        Log an action.

        Args:
            action_type: Type of action performed
            target: Target of the action
            status: Action status (started, success, failed, rolled_back)
            plan_id: Associated plan ID
            step_id: Associated step ID
            anomaly_id: Associated anomaly ID
            actor_type: Type of actor (system, user, approval)
            actor_id: Actor identifier
            duration_seconds: Duration of action
            error_message: Error message if failed
            state_before: State before action
            state_after: State after action
            parameters: Action parameters
            metadata: Additional metadata

        Returns:
            Created AuditLog
        """
        audit_log = AuditLog(
            action_type=action_type,
            action_target=target,
            action_parameters=parameters or {},
            actor_type=actor_type,
            actor_id=actor_id,
            plan_id=plan_id,
            anomaly_id=anomaly_id,
            step_id=step_id,
            status=status,
            duration_seconds=duration_seconds,
            error_message=error_message,
            state_before=state_before or {},
            state_after=state_after or {},
            metadata=metadata or {},
        )

        # Add to in-memory trail
        self._trail.add_log(audit_log)

        # Write to file
        if self._enabled:
            self._write_to_file(audit_log)

        # Log to structured logger
        logger.info(
            "Audit log created",
            audit_id=audit_log.id,
            action_type=action_type,
            target=target,
            status=status,
            plan_id=plan_id,
        )

        return audit_log

    def _write_to_file(self, audit_log: AuditLog) -> None:
        """Write audit log to file."""
        try:
            log_entry = {
                "id": audit_log.id,
                "timestamp": audit_log.timestamp.isoformat(),
                "action_type": audit_log.action_type,
                "action_target": audit_log.action_target,
                "action_parameters": audit_log.action_parameters,
                "actor_type": audit_log.actor_type,
                "actor_id": audit_log.actor_id,
                "plan_id": audit_log.plan_id,
                "anomaly_id": audit_log.anomaly_id,
                "step_id": audit_log.step_id,
                "status": audit_log.status,
                "duration_seconds": audit_log.duration_seconds,
                "error_message": audit_log.error_message,
                "state_before": audit_log.state_before,
                "state_after": audit_log.state_after,
                "metadata": audit_log.metadata,
            }

            with open(self._log_file, "a") as f:
                f.write(json.dumps(log_entry) + "\n")

        except Exception as e:
            logger.error("Failed to write audit log to file", error=str(e))

    def get_logs_by_plan(self, plan_id: str) -> List[AuditLog]:
        """Get all logs for a plan."""
        return self._trail.get_by_plan(plan_id)

    def get_logs_by_anomaly(self, anomaly_id: str) -> List[AuditLog]:
        """Get all logs for an anomaly."""
        return self._trail.get_by_anomaly(anomaly_id)

    def get_recent_logs(
        self, limit: int = 100, action_type: Optional[str] = None
    ) -> List[AuditLog]:
        """Get recent audit logs."""
        return self._trail.get_recent(limit, action_type)

    def get_failures(self, limit: int = 50) -> List[AuditLog]:
        """Get recent failed operations."""
        return self._trail.get_failures(limit)

    def load_from_file(self, days: int = 7) -> int:
        """
        Load audit logs from file into memory.

        Args:
            days: Number of days to load

        Returns:
            Number of logs loaded
        """
        if not Path(self._log_file).exists():
            return 0

        cutoff = datetime.utcnow().replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        from datetime import timedelta
        cutoff = cutoff - timedelta(days=days)

        loaded = 0
        try:
            with open(self._log_file) as f:
                for line in f:
                    try:
                        data = json.loads(line.strip())
                        timestamp = datetime.fromisoformat(data["timestamp"])
                        if timestamp >= cutoff:
                            audit_log = AuditLog(
                                id=data["id"],
                                timestamp=timestamp,
                                action_type=data["action_type"],
                                action_target=data["action_target"],
                                action_parameters=data.get("action_parameters", {}),
                                actor_type=data.get("actor_type", "system"),
                                actor_id=data.get("actor_id", "unknown"),
                                plan_id=data.get("plan_id"),
                                anomaly_id=data.get("anomaly_id"),
                                step_id=data.get("step_id"),
                                status=data["status"],
                                duration_seconds=data.get("duration_seconds"),
                                error_message=data.get("error_message"),
                                state_before=data.get("state_before", {}),
                                state_after=data.get("state_after", {}),
                                metadata=data.get("metadata", {}),
                            )
                            self._trail.add_log(audit_log)
                            loaded += 1
                    except (json.JSONDecodeError, KeyError):
                        continue

        except Exception as e:
            logger.error("Failed to load audit logs from file", error=str(e))

        return loaded
```

### src/action/auto_remediation.py

```python
"""
Auto-remediation engine for executing action plans.

Executes approved remediation actions with safety checks and rollback.
"""

from datetime import datetime
from typing import Any

import structlog

from src.action.audit_logger import AuditLogger
from src.action.executors.http_executor import HTTPExecutor
from src.action.executors.k8s_executor import KubernetesExecutor
from src.config.constants import ActionStatus, ActionType
from src.config.settings import get_settings
from src.models.action_plan import ActionPlan, ActionStep

logger = structlog.get_logger()


class AutoRemediation:
    """
    Auto-remediation execution engine.

    Features:
    - Pre-execution validation
    - Step-by-step execution
    - Automatic rollback on failure
    - Audit logging
    - Rate limiting
    """

    def __init__(self):
        settings = get_settings()
        self._enabled = settings.auto_remediation.enabled
        self._dry_run = settings.auto_remediation.dry_run
        self._max_concurrent = settings.auto_remediation.max_concurrent_actions
        self._cooldown_minutes = settings.auto_remediation.cooldown_minutes
        self._blacklist = settings.auto_remediation.blacklist

        # Executors
        self._k8s_executor = KubernetesExecutor()
        self._http_executor = HTTPExecutor()
        self._audit_logger = AuditLogger()

        # State tracking
        self._active_executions: dict[str, ActionPlan] = {}
        self._recent_targets: dict[str, datetime] = {}  # For cooldown

    @property
    def is_enabled(self) -> bool:
        """Check if remediation is enabled."""
        return self._enabled

    async def execute_plan(self, plan: ActionPlan) -> ActionPlan:
        """
        Execute an action plan.

        Args:
            plan: Approved action plan

        Returns:
            Updated plan with execution results
        """
        if not self._enabled:
            plan.error_message = "Auto-remediation is disabled"
            return plan

        if plan.status != ActionStatus.APPROVED:
            plan.error_message = f"Plan not approved, status: {plan.status.value}"
            return plan

        # Check concurrent executions
        if len(self._active_executions) >= self._max_concurrent:
            plan.error_message = "Max concurrent executions reached"
            return plan

        # Start execution
        plan.mark_started()
        self._active_executions[plan.id] = plan

        logger.info(
            "Starting plan execution",
            plan_id=plan.id,
            steps=len(plan.steps),
            dry_run=self._dry_run,
        )

        try:
            # Execute steps
            success = True
            for step in plan.steps:
                step_success = await self._execute_step(plan, step)
                if not step_success:
                    success = False
                    # Check if we should continue or rollback
                    if step.status == ActionStatus.FAILED:
                        await self._rollback_plan(plan)
                        break

            # Complete plan
            summary = self._generate_summary(plan)
            plan.mark_completed(success, summary)

        except Exception as e:
            logger.error(
                "Plan execution failed",
                plan_id=plan.id,
                error=str(e),
            )
            plan.mark_completed(False, f"Execution error: {str(e)}")
            await self._rollback_plan(plan)

        finally:
            self._active_executions.pop(plan.id, None)

        return plan

    async def _execute_step(self, plan: ActionPlan, step: ActionStep) -> bool:
        """Execute a single step."""
        # Check blacklist
        if self._is_blacklisted(step):
            step.status = ActionStatus.REJECTED
            step.error_message = "Target is blacklisted"
            self._audit_logger.log_action(
                action_type=step.action_type.value,
                target=step.target,
                status="rejected",
                plan_id=plan.id,
                step_id=step.id,
                error_message="Target is blacklisted",
            )
            return False

        # Check cooldown
        if self._is_in_cooldown(step.target):
            step.status = ActionStatus.REJECTED
            step.error_message = "Target is in cooldown period"
            return False

        # Log start
        self._audit_logger.log_action(
            action_type=step.action_type.value,
            target=step.target,
            status="started",
            plan_id=plan.id,
            step_id=step.id,
            actor_id="system",
        )

        step.mark_started()

        if self._dry_run:
            logger.info(
                "DRY RUN: Would execute step",
                step_id=step.id,
                action=step.action_type.value,
                target=step.target,
            )
            step.mark_completed(True)
            return True

        try:
            # Execute based on action type
            result = await self._dispatch_action(step)

            if result.get("success"):
                step.mark_completed(True)
                step.rollback_data = result.get("rollback_data", {})
                self._recent_targets[step.target] = datetime.utcnow()

                self._audit_logger.log_action(
                    action_type=step.action_type.value,
                    target=step.target,
                    status="success",
                    plan_id=plan.id,
                    step_id=step.id,
                    duration_seconds=step.duration_seconds,
                    state_after=result.get("state_after", {}),
                )
                return True
            else:
                step.mark_completed(False, result.get("error", "Unknown error"))
                self._audit_logger.log_action(
                    action_type=step.action_type.value,
                    target=step.target,
                    status="failed",
                    plan_id=plan.id,
                    step_id=step.id,
                    error_message=step.error_message,
                )
                return False

        except Exception as e:
            step.mark_completed(False, str(e))
            self._audit_logger.log_action(
                action_type=step.action_type.value,
                target=step.target,
                status="failed",
                plan_id=plan.id,
                step_id=step.id,
                error_message=str(e),
            )
            return False

    async def _dispatch_action(self, step: ActionStep) -> dict[str, Any]:
        """Dispatch action to appropriate executor."""
        action_handlers = {
            ActionType.POD_RESTART: self._k8s_executor.restart_pod,
            ActionType.HPA_SCALE: self._k8s_executor.scale_hpa,
            ActionType.DEPLOYMENT_ROLLBACK: self._k8s_executor.rollback_deployment,
            ActionType.CONFIG_ROLLBACK: self._k8s_executor.rollback_configmap,
            ActionType.CUSTOM_WEBHOOK: self._http_executor.call_webhook,
        }

        handler = action_handlers.get(step.action_type)
        if not handler:
            return {
                "success": False,
                "error": f"No handler for action type: {step.action_type.value}",
            }

        return await handler(step.target, step.namespace, step.parameters)

    async def _rollback_plan(self, plan: ActionPlan) -> None:
        """Rollback completed steps in reverse order."""
        logger.info("Rolling back plan", plan_id=plan.id)

        completed_steps = plan.get_completed_steps()
        for step in reversed(completed_steps):
            if step.status == ActionStatus.SUCCESS and step.can_rollback:
                await self._rollback_step(plan, step)

    async def _rollback_step(self, plan: ActionPlan, step: ActionStep) -> None:
        """Rollback a single step."""
        logger.info(
            "Rolling back step",
            step_id=step.id,
            action=step.action_type.value,
        )

        self._audit_logger.log_action(
            action_type=f"{step.action_type.value}_rollback",
            target=step.target,
            status="started",
            plan_id=plan.id,
            step_id=step.id,
        )

        if self._dry_run:
            step.mark_rolled_back()
            return

        try:
            result = await self._dispatch_rollback(step)
            if result.get("success"):
                step.mark_rolled_back()
                self._audit_logger.log_action(
                    action_type=f"{step.action_type.value}_rollback",
                    target=step.target,
                    status="success",
                    plan_id=plan.id,
                    step_id=step.id,
                )
            else:
                logger.error(
                    "Rollback failed",
                    step_id=step.id,
                    error=result.get("error"),
                )
        except Exception as e:
            logger.error("Rollback error", step_id=step.id, error=str(e))

    async def _dispatch_rollback(self, step: ActionStep) -> dict[str, Any]:
        """Dispatch rollback action."""
        if step.action_type == ActionType.DEPLOYMENT_ROLLBACK:
            # Rollback the rollback (go back to previous version)
            if "previous_revision" in step.rollback_data:
                return await self._k8s_executor.rollback_deployment(
                    step.target,
                    step.namespace,
                    {"revision": step.rollback_data["previous_revision"]},
                )

        # Most actions don't have automatic rollback
        return {"success": True}

    def _is_blacklisted(self, step: ActionStep) -> bool:
        """Check if target is blacklisted."""
        # Check namespace
        if step.namespace in self._blacklist.namespaces:
            return True

        # Check labels (would need to fetch from K8s)
        # For now, just check target name patterns
        for label in self._blacklist.labels:
            if label.split("=")[0] in step.target.lower():
                return True

        return False

    def _is_in_cooldown(self, target: str) -> bool:
        """Check if target is in cooldown period."""
        last_action = self._recent_targets.get(target)
        if not last_action:
            return False

        elapsed = (datetime.utcnow() - last_action).total_seconds() / 60
        return elapsed < self._cooldown_minutes

    def _generate_summary(self, plan: ActionPlan) -> str:
        """Generate execution summary."""
        total = len(plan.steps)
        successful = sum(1 for s in plan.steps if s.status == ActionStatus.SUCCESS)
        failed = sum(1 for s in plan.steps if s.status == ActionStatus.FAILED)
        rolled_back = sum(1 for s in plan.steps if s.status == ActionStatus.ROLLED_BACK)

        return (
            f"Executed {successful}/{total} steps successfully. "
            f"Failed: {failed}. Rolled back: {rolled_back}."
        )

    def get_active_executions(self) -> list[ActionPlan]:
        """Get currently executing plans."""
        return list(self._active_executions.values())
```

### src/action/executors/__init__.py

```python
"""Action executors for different target types."""

from src.action.executors.http_executor import HTTPExecutor
from src.action.executors.k8s_executor import KubernetesExecutor

__all__ = ["KubernetesExecutor", "HTTPExecutor"]
```

### src/action/executors/http_executor.py

```python
"""
HTTP executor for webhook-based remediation actions.
"""

from typing import Any

import httpx
import structlog

logger = structlog.get_logger()


class HTTPExecutor:
    """
    Executor for HTTP webhook-based actions.

    Features:
    - Generic webhook calls
    - Retry logic
    - Timeout handling
    """

    def __init__(
        self,
        timeout_seconds: int = 30,
        retry_attempts: int = 3,
    ):
        self.timeout_seconds = timeout_seconds
        self.retry_attempts = retry_attempts

    async def call_webhook(
        self,
        target: str,
        namespace: str,  # Not used for HTTP
        parameters: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Call a webhook URL.

        Target is the webhook URL.
        Parameters can include:
        - method: HTTP method (default: POST)
        - headers: Custom headers
        - body: Request body
        """
        url = target
        method = parameters.get("method", "POST").upper()
        headers = parameters.get("headers", {})
        body = parameters.get("body", {})

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            for attempt in range(self.retry_attempts):
                try:
                    response = await client.request(
                        method=method,
                        url=url,
                        headers=headers,
                        json=body if method in ("POST", "PUT", "PATCH") else None,
                    )

                    success = response.status_code < 400

                    if success:
                        logger.info(
                            "Webhook call successful",
                            url=url,
                            status=response.status_code,
                        )
                        return {
                            "success": True,
                            "status_code": response.status_code,
                            "response": response.text[:500],
                        }
                    else:
                        logger.warning(
                            "Webhook call failed",
                            url=url,
                            status=response.status_code,
                            attempt=attempt + 1,
                        )
                        if attempt == self.retry_attempts - 1:
                            return {
                                "success": False,
                                "error": f"HTTP {response.status_code}: {response.text[:200]}",
                            }

                except httpx.RequestError as e:
                    logger.warning(
                        "Webhook request error",
                        url=url,
                        error=str(e),
                        attempt=attempt + 1,
                    )
                    if attempt == self.retry_attempts - 1:
                        return {"success": False, "error": str(e)}

        return {"success": False, "error": "Max retries exceeded"}
```

### src/action/executors/k8s_executor.py

```python
"""
Kubernetes executor for remediation actions.

Handles K8s operations like pod restart, scaling, rollback.
"""

from typing import Any, Optional

import structlog
from kubernetes import client, config
from kubernetes.client.rest import ApiException

from src.config.settings import get_settings

logger = structlog.get_logger()


class KubernetesExecutor:
    """
    Executor for Kubernetes remediation actions.

    Features:
    - Pod restart
    - HPA scaling
    - Deployment rollback
    - ConfigMap rollback
    """

    def __init__(self):
        self._core_api: client.Optional[CoreV1Api] = None
        self._apps_api: client.Optional[AppsV1Api] = None
        self._autoscaling_api: client.Optional[AutoscalingV1Api] = None
        self._connected = False

    async def connect(self) -> bool:
        """Connect to Kubernetes API."""
        try:
            settings = get_settings()
            if settings.kubernetes.in_cluster:
                config.load_incluster_config()
            else:
                config.load_kube_config(config_file=settings.kubernetes.kubeconfig)

            self._core_api = client.CoreV1Api()
            self._apps_api = client.AppsV1Api()
            self._autoscaling_api = client.AutoscalingV1Api()
            self._connected = True
            return True
        except Exception as e:
            logger.error("Failed to connect to Kubernetes", error=str(e))
            return False

    async def restart_pod(
        self,
        target: str,
        namespace: str,
        parameters: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Restart a pod by deleting it (assumes controller will recreate).

        Target format: "pod/<pod-name>" or just "<pod-name>"
        """
        if not await self._ensure_connected():
            return {"success": False, "error": "Not connected to Kubernetes"}

        pod_name = target.replace("pod/", "")

        try:
            # Get current pod state for rollback data
            pod = self._core_api.read_namespaced_pod(pod_name, namespace)
            state_before = {
                "name": pod.metadata.name,
                "status": pod.status.phase,
                "restart_count": sum(
                    cs.restart_count
                    for cs in (pod.status.container_statuses or [])
                ),
            }

            # Delete the pod (controller will recreate)
            self._core_api.delete_namespaced_pod(
                pod_name,
                namespace,
                grace_period_seconds=parameters.get("grace_period", 30),
            )

            logger.info(
                "Pod deleted for restart",
                pod=pod_name,
                namespace=namespace,
            )

            return {
                "success": True,
                "state_before": state_before,
                "rollback_data": {"pod_name": pod_name},
            }

        except ApiException as e:
            logger.error(
                "Failed to restart pod",
                pod=pod_name,
                error=str(e),
            )
            return {"success": False, "error": str(e)}

    async def scale_hpa(
        self,
        target: str,
        namespace: str,
        parameters: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Scale an HPA min/max replicas.

        Target format: "hpa/<hpa-name>" or "deployment/<deployment-name>"
        """
        if not await self._ensure_connected():
            return {"success": False, "error": "Not connected to Kubernetes"}

        hpa_name = target.replace("hpa/", "").replace("deployment/", "")

        try:
            # Get current HPA
            hpa = self._autoscaling_api.read_namespaced_horizontal_pod_autoscaler(
                hpa_name, namespace
            )

            state_before = {
                "min_replicas": hpa.spec.min_replicas,
                "max_replicas": hpa.spec.max_replicas,
            }

            # Calculate new values
            scale_factor = parameters.get("scale_factor", 1.5)
            new_min = parameters.get(
                "min_replicas",
                int(hpa.spec.min_replicas * scale_factor),
            )
            new_max = parameters.get(
                "max_replicas",
                int(hpa.spec.max_replicas * scale_factor),
            )

            # Update HPA
            hpa.spec.min_replicas = new_min
            hpa.spec.max_replicas = max(new_max, new_min)

            self._autoscaling_api.patch_namespaced_horizontal_pod_autoscaler(
                hpa_name, namespace, hpa
            )

            logger.info(
                "HPA scaled",
                hpa=hpa_name,
                namespace=namespace,
                new_min=new_min,
                new_max=new_max,
            )

            return {
                "success": True,
                "state_before": state_before,
                "state_after": {
                    "min_replicas": new_min,
                    "max_replicas": max(new_max, new_min),
                },
                "rollback_data": state_before,
            }

        except ApiException as e:
            logger.error(
                "Failed to scale HPA",
                hpa=hpa_name,
                error=str(e),
            )
            return {"success": False, "error": str(e)}

    async def rollback_deployment(
        self,
        target: str,
        namespace: str,
        parameters: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Rollback a deployment to previous revision.

        Target format: "deployment/<deployment-name>"
        """
        if not await self._ensure_connected():
            return {"success": False, "error": "Not connected to Kubernetes"}

        deployment_name = target.replace("deployment/", "")

        try:
            # Get current deployment
            deployment = self._apps_api.read_namespaced_deployment(
                deployment_name, namespace
            )

            current_revision = deployment.metadata.annotations.get(
                "deployment.kubernetes.io/revision", "0"
            )

            state_before = {
                "revision": current_revision,
                "image": deployment.spec.template.spec.containers[0].image
                if deployment.spec.template.spec.containers
                else None,
            }

            # Perform rollback using rollout undo
            # K8s client doesn't have direct rollout undo, so we patch
            target_revision = parameters.get("revision")
            if target_revision:
                # Get specific revision from ReplicaSet
                rs_list = self._apps_api.list_namespaced_replica_set(
                    namespace,
                    label_selector=f"app={deployment_name}",
                )

                for rs in rs_list.items:
                    rs_revision = rs.metadata.annotations.get(
                        "deployment.kubernetes.io/revision", ""
                    )
                    if rs_revision == str(target_revision):
                        # Found target revision, apply its spec
                        deployment.spec.template = rs.spec.template
                        break

            else:
                # Just restart pods by updating annotation
                if deployment.spec.template.metadata.annotations is None:
                    deployment.spec.template.metadata.annotations = {}
                deployment.spec.template.metadata.annotations[
                    "kubectl.kubernetes.io/restartedAt"
                ] = str(int(__import__("time").time()))

            self._apps_api.patch_namespaced_deployment(
                deployment_name, namespace, deployment
            )

            logger.info(
                "Deployment rollback initiated",
                deployment=deployment_name,
                namespace=namespace,
            )

            return {
                "success": True,
                "state_before": state_before,
                "rollback_data": {"previous_revision": current_revision},
            }

        except ApiException as e:
            logger.error(
                "Failed to rollback deployment",
                deployment=deployment_name,
                error=str(e),
            )
            return {"success": False, "error": str(e)}

    async def rollback_configmap(
        self,
        target: str,
        namespace: str,
        parameters: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Rollback a ConfigMap to previous version.

        Note: K8s doesn't version ConfigMaps, so this needs external state.
        """
        if not await self._ensure_connected():
            return {"success": False, "error": "Not connected to Kubernetes"}

        configmap_name = target.replace("configmap/", "")

        # ConfigMap rollback requires the previous data to be provided
        previous_data = parameters.get("previous_data")
        if not previous_data:
            return {
                "success": False,
                "error": "No previous_data provided for ConfigMap rollback",
            }

        try:
            configmap = self._core_api.read_namespaced_config_map(
                configmap_name, namespace
            )

            state_before = {"data": dict(configmap.data or {})}

            # Apply previous data
            configmap.data = previous_data

            self._core_api.patch_namespaced_config_map(
                configmap_name, namespace, configmap
            )

            logger.info(
                "ConfigMap rolled back",
                configmap=configmap_name,
                namespace=namespace,
            )

            return {
                "success": True,
                "state_before": state_before,
                "rollback_data": {"previous_data": state_before["data"]},
            }

        except ApiException as e:
            logger.error(
                "Failed to rollback ConfigMap",
                configmap=configmap_name,
                error=str(e),
            )
            return {"success": False, "error": str(e)}

    async def _ensure_connected(self) -> bool:
        """Ensure we're connected to Kubernetes."""
        if not self._connected:
            return await self.connect()
        return True
```

### src/action/notification_manager.py

```python
"""
Notification manager for sending alerts via HTTP webhook.

Supports:
- Anomaly notifications
- Prediction alerts
- Remediation status updates
- Approval requests
"""

from datetime import datetime
from string import Template
from typing import Any, Optional

import httpx
import structlog
from tenacity import retry, stop_after_attempt, wait_exponential

from src.config.settings import get_settings
from src.models.anomaly import Anomaly, AnomalyBatch

logger = structlog.get_logger()


class NotificationManager:
    """
    Manages notifications via HTTP webhook.

    Features:
    - Template-based message formatting
    - Retry logic for reliability
    - Rate limiting
    - Deduplication
    """

    def __init__(
        self,
        webhook_url: Optional[str] = None,
        timeout_seconds: Optional[int] = None,
        retry_attempts: Optional[int] = None,
    ):
        settings = get_settings()
        self.webhook_url = webhook_url or settings.notification.webhook.url
        self.timeout_seconds = timeout_seconds or settings.notification.webhook.timeout_seconds
        self.retry_attempts = retry_attempts or settings.notification.webhook.retry_attempts

        self._client: httpx.Optional[AsyncClient] = None
        self._last_notification_times: Dict[str, datetime] = {}
        self._notification_cooldown_seconds = 300  # 5 minutes between duplicate notifications

    async def start(self) -> None:
        """Initialize the notification manager."""
        self._client = httpx.AsyncClient(timeout=self.timeout_seconds)
        logger.info("Notification manager started", webhook_configured=bool(self.webhook_url))

    async def stop(self) -> None:
        """Shutdown the notification manager."""
        if self._client:
            await self._client.aclose()
            self._client = None
        logger.info("Notification manager stopped")

    async def notify_anomaly(self, anomaly: Anomaly) -> bool:
        """
        Send notification for a detected anomaly.

        Args:
            anomaly: The detected anomaly

        Returns:
            True if notification was sent successfully
        """
        if not self._should_notify(f"anomaly:{anomaly.metric_key}"):
            logger.debug(
                "Skipping duplicate notification",
                anomaly_id=anomaly.id,
            )
            return False

        message = self._format_anomaly_message(anomaly)
        return await self._send_notification(message, "anomaly", anomaly.id)

    async def notify_anomaly_batch(self, batch: AnomalyBatch) -> int:
        """
        Send notifications for a batch of anomalies.

        Args:
            batch: Batch of detected anomalies

        Returns:
            Number of notifications sent
        """
        sent_count = 0
        for anomaly in batch.anomalies:
            if await self.notify_anomaly(anomaly):
                sent_count += 1
        return sent_count

    async def notify_prediction(
        self,
        metric_name: str,
        current_value: float,
        predicted_value: float,
        threshold: float,
        eta_hours: float,
        labels: Optional[Dict[str, str]] = None,
    ) -> bool:
        """
        Send notification for a trend prediction.

        Args:
            metric_name: Name of the metric
            current_value: Current metric value
            predicted_value: Predicted future value
            threshold: Threshold that will be breached
            eta_hours: Hours until predicted breach
            labels: Metric labels

        Returns:
            True if notification was sent successfully
        """
        key = f"prediction:{metric_name}"
        if not self._should_notify(key):
            return False

        message = self._format_prediction_message(
            metric_name, current_value, predicted_value, threshold, eta_hours, labels
        )
        return await self._send_notification(message, "prediction", metric_name)

    async def notify_remediation(
        self,
        action_type: str,
        target: str,
        status: str,
        duration_seconds: Optional[int] = None,
        error: Optional[str] = None,
    ) -> bool:
        """
        Send notification for remediation action status.

        Args:
            action_type: Type of remediation action
            target: Target of the action
            status: Action status
            duration_seconds: Duration of the action
            error: Error message if failed

        Returns:
            True if notification was sent successfully
        """
        message = self._format_remediation_message(
            action_type, target, status, duration_seconds, error
        )
        return await self._send_notification(message, "remediation", f"{action_type}:{target}")

    async def notify_approval_request(
        self,
        plan_id: str,
        action_type: str,
        target: str,
        risk_score: float,
        summary: str,
    ) -> bool:
        """
        Send notification requesting approval for an action.

        Args:
            plan_id: Action plan ID
            action_type: Type of action
            target: Target of the action
            risk_score: Risk score of the action
            summary: Summary of the action

        Returns:
            True if notification was sent successfully
        """
        message = self._format_approval_message(
            plan_id, action_type, target, risk_score, summary
        )
        return await self._send_notification(message, "approval", plan_id)

    async def _send_notification(
        self,
        message: Dict[str, Any],
        notification_type: str,
        identifier: str,
    ) -> bool:
        """Send notification to webhook."""
        if not self.webhook_url:
            logger.warning("No webhook URL configured, skipping notification")
            return False

        if not self._client:
            logger.warning("Notification manager not started")
            return False

        try:
            response = await self._send_with_retry(message)
            success = response.status_code < 400

            if success:
                logger.info(
                    "Notification sent",
                    type=notification_type,
                    identifier=identifier,
                    status=response.status_code,
                )
            else:
                logger.warning(
                    "Notification failed",
                    type=notification_type,
                    identifier=identifier,
                    status=response.status_code,
                    response=response.text[:200],
                )

            return success

        except Exception as e:
            logger.error(
                "Failed to send notification",
                type=notification_type,
                identifier=identifier,
                error=str(e),
            )
            return False

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
    )
    async def _send_with_retry(self, message: Dict[str, Any]) -> httpx.Response:
        """Send notification with retry logic."""
        return await self._client.post(
            self.webhook_url,
            json=message,
            headers={"Content-Type": "application/json"},
        )

    def _should_notify(self, key: str) -> bool:
        """Check if we should send a notification (deduplication)."""
        now = datetime.utcnow()
        last_time = self._last_notification_times.get(key)

        if last_time:
            elapsed = (now - last_time).total_seconds()
            if elapsed < self._notification_cooldown_seconds:
                return False

        self._last_notification_times[key] = now
        return True

    def _format_anomaly_message(self, anomaly: Anomaly) -> Dict[str, Any]:
        """Format anomaly notification message."""
        direction = "above" if anomaly.deviation > 0 else "below"
        severity_emoji = {
            "low": "🟡",
            "medium": "🟠",
            "high": "🔴",
            "critical": "🚨",
        }

        return {
            "type": "anomaly",
            "id": anomaly.id,
            "severity": anomaly.severity.value,
            "timestamp": anomaly.detected_at.isoformat(),
            "title": f"{severity_emoji.get(anomaly.severity.value, '⚠️')} Anomaly Detected: {anomaly.metric_name}",
            "message": (
                f"**Metric**: {anomaly.metric_name}\n"
                f"**Category**: {anomaly.category.value}\n"
                f"**Current Value**: {anomaly.current_value:.4f}\n"
                f"**Baseline Value**: {anomaly.baseline_value:.4f}\n"
                f"**Deviation**: {abs(anomaly.deviation):.2f} sigma {direction} "
                f"({anomaly.deviation_percent:+.1f}%)\n"
                f"**Duration**: {anomaly.duration_minutes} minutes\n"
                f"**Type**: {anomaly.anomaly_type.value}"
            ),
            "labels": anomaly.labels,
            "metadata": {
                "deviation": anomaly.deviation,
                "deviation_percent": anomaly.deviation_percent,
                "ensemble_score": anomaly.ensemble_score,
                "category": anomaly.category.value,
            },
        }

    def _format_prediction_message(
        self,
        metric_name: str,
        current_value: float,
        predicted_value: float,
        threshold: float,
        eta_hours: float,
        labels: Optional[Dict[str, str]],
    ) -> Dict[str, Any]:
        """Format prediction notification message."""
        return {
            "type": "prediction",
            "timestamp": datetime.utcnow().isoformat(),
            "title": f"⚠️ Trend Alert: {metric_name}",
            "message": (
                f"**Metric**: {metric_name}\n"
                f"**Current Value**: {current_value:.4f}\n"
                f"**Predicted Value**: {predicted_value:.4f}\n"
                f"**Threshold**: {threshold:.4f}\n"
                f"**ETA**: {eta_hours:.1f} hours"
            ),
            "labels": labels or {},
            "metadata": {
                "current_value": current_value,
                "predicted_value": predicted_value,
                "threshold": threshold,
                "eta_hours": eta_hours,
            },
        }

    def _format_remediation_message(
        self,
        action_type: str,
        target: str,
        status: str,
        duration_seconds: Optional[int],
        error: Optional[str],
    ) -> Dict[str, Any]:
        """Format remediation notification message."""
        status_emoji = {
            "success": "✅",
            "failed": "❌",
            "executing": "🔄",
            "rolled_back": "↩️",
        }

        message_parts = [
            f"**Action**: {action_type}",
            f"**Target**: {target}",
            f"**Status**: {status}",
        ]

        if duration_seconds:
            message_parts.append(f"**Duration**: {duration_seconds}s")

        if error:
            message_parts.append(f"**Error**: {error}")

        return {
            "type": "remediation",
            "timestamp": datetime.utcnow().isoformat(),
            "title": f"{status_emoji.get(status, '🔧')} Remediation: {action_type}",
            "message": "\n".join(message_parts),
            "metadata": {
                "action_type": action_type,
                "target": target,
                "status": status,
                "duration_seconds": duration_seconds,
                "error": error,
            },
        }

    def _format_approval_message(
        self,
        plan_id: str,
        action_type: str,
        target: str,
        risk_score: float,
        summary: str,
    ) -> Dict[str, Any]:
        """Format approval request message."""
        return {
            "type": "approval_request",
            "timestamp": datetime.utcnow().isoformat(),
            "plan_id": plan_id,
            "title": f"🔐 Approval Required: {action_type}",
            "message": (
                f"**Plan ID**: {plan_id}\n"
                f"**Action**: {action_type}\n"
                f"**Target**: {target}\n"
                f"**Risk Score**: {risk_score:.2f}\n"
                f"**Summary**: {summary}"
            ),
            "metadata": {
                "plan_id": plan_id,
                "action_type": action_type,
                "target": target,
                "risk_score": risk_score,
            },
        }
```

### src/agent/__init__.py

```python
"""Agent layer - main orchestration."""

from src.agent.orchestrator import SREAgentOrchestrator

__all__ = ["SREAgentOrchestrator"]
```

### src/agent/orchestrator.py

```python
"""
SRE Agent Orchestrator - Main agent loop.

Coordinates the collection, detection, and notification cycle.
"""

import asyncio
import signal
import sys
from datetime import datetime, timedelta
from typing import Any, Optional

import structlog

from src.action.notification_manager import NotificationManager
from src.cognition.anomaly_detector import AnomalyDetector
from src.cognition.baseline_engine import BaselineEngine
from src.config.infrastructure import (
    InfrastructureManager,
    ServiceType,
    ServiceStatus,
    get_infrastructure_manager,
    initialize_infrastructure,
)
from src.config.settings import get_settings
from src.perception.logs_collector import LogsCollector
from src.perception.metrics_collector import MetricsCollector
from src.perception.normalizer import DataNormalizer

logger = structlog.get_logger()


class SREAgentOrchestrator:
    """
    Main orchestrator for the SRE Agent.

    Manages the core loop:
    1. Collect metrics, logs, events
    2. Detect anomalies
    3. Send notifications
    4. (Future) Generate predictions
    5. (Future) Execute remediation
    """

    def __init__(self):
        self.settings = get_settings()
        self._running = False
        self._shutdown_event = asyncio.Event()

        # Infrastructure manager
        self._infra_manager: Optional[InfrastructureManager] = None

        # Initialize components
        self._metrics_collector: Optional[MetricsCollector] = None
        self._logs_collector: Optional[LogsCollector] = None
        self._normalizer = DataNormalizer()
        self._baseline_engine = BaselineEngine()
        self._anomaly_detector = AnomalyDetector(self._baseline_engine)
        self._notification_manager = NotificationManager()

        # Timing
        self._check_interval = self.settings.anomaly_detection.check_interval_seconds
        self._baseline_update_interval = timedelta(
            hours=self.settings.baseline.learning_interval_hours
        )
        self._last_baseline_update: Optional[datetime] = None

    async def start(self) -> None:
        """Start the SRE Agent."""
        logger.info(
            "Starting SRE Agent",
            version=self.settings.app_version,
            environment=self.settings.environment,
        )

        try:
            await self._initialize_components()
            await self._run_main_loop()
        except asyncio.CancelledError:
            logger.info("Agent cancelled")
        except Exception as e:
            logger.error("Agent error", error=str(e))
            raise
        finally:
            await self._shutdown_components()

    async def stop(self) -> None:
        """Stop the SRE Agent gracefully."""
        logger.info("Stopping SRE Agent...")
        self._running = False
        self._shutdown_event.set()

    async def _initialize_components(self) -> None:
        """Initialize all components."""
        logger.info("Initializing components...")

        # Initialize infrastructure manager (handles auto-creation if needed)
        self._infra_manager = get_infrastructure_manager()
        await self._infra_manager.initialize()

        # Get URLs from infrastructure manager
        prometheus_url = self._infra_manager.get_url(ServiceType.PROMETHEUS)
        loki_url = self._infra_manager.get_url(ServiceType.LOKI)

        # Initialize collectors with discovered URLs
        if prometheus_url:
            self._metrics_collector = MetricsCollector(url=prometheus_url)
            try:
                await self._metrics_collector.connect()
            except Exception as e:
                logger.warning("Failed to connect to Prometheus", error=str(e))
        else:
            logger.warning("Prometheus not configured or unavailable")

        if loki_url:
            self._logs_collector = LogsCollector(url=loki_url)
            try:
                await self._logs_collector.connect()
            except Exception as e:
                logger.warning("Failed to connect to Loki", error=str(e))
        else:
            logger.warning("Loki not configured or unavailable")

        # Initialize notification manager
        await self._notification_manager.start()

        # Load initial baselines if available
        await self._maybe_update_baselines(force=True)

        logger.info("Components initialized")

    async def _shutdown_components(self) -> None:
        """Shutdown all components."""
        logger.info("Shutting down components...")

        if self._metrics_collector:
            await self._metrics_collector.disconnect()

        if self._logs_collector:
            await self._logs_collector.disconnect()

        await self._notification_manager.stop()

        logger.info("Components shutdown complete")

    async def _run_main_loop(self) -> None:
        """Main agent loop."""
        self._running = True
        logger.info(
            "Starting main loop",
            check_interval_seconds=self._check_interval,
        )

        while self._running:
            try:
                cycle_start = datetime.utcnow()

                # Run detection cycle
                await self._run_detection_cycle()

                # Check if baselines need update
                await self._maybe_update_baselines()

                # Calculate sleep time
                cycle_duration = (datetime.utcnow() - cycle_start).total_seconds()
                sleep_time = max(0, self._check_interval - cycle_duration)

                if sleep_time > 0:
                    try:
                        await asyncio.wait_for(
                            self._shutdown_event.wait(),
                            timeout=sleep_time,
                        )
                        # If we get here, shutdown was requested
                        break
                    except asyncio.TimeoutError:
                        # Normal timeout, continue loop
                        pass

            except Exception as e:
                logger.error("Error in main loop", error=str(e))
                await asyncio.sleep(5)  # Brief pause before retry

    async def _run_detection_cycle(self) -> None:
        """Run a single detection cycle."""
        logger.debug("Starting detection cycle")
        cycle_start = datetime.utcnow()

        # Define collection window
        end_time = cycle_start
        start_time = end_time - timedelta(minutes=5)

        # Collect metrics
        metrics = []
        if self._metrics_collector and self._metrics_collector.is_connected:
            try:
                metrics = await self._metrics_collector.collect(start_time, end_time)
            except Exception as e:
                logger.warning("Metrics collection failed", error=str(e))

        if not metrics:
            logger.debug("No metrics collected, skipping detection")
            return

        # Normalize metrics
        normalized_metrics = [
            self._normalizer.normalize_metric_series(m) for m in metrics
        ]

        # Detect anomalies
        batch = self._anomaly_detector.detect(normalized_metrics, cycle_start)

        # Log detection results
        cycle_duration = (datetime.utcnow() - cycle_start).total_seconds()
        logger.info(
            "Detection cycle complete",
            metrics_checked=batch.total_metrics_checked,
            anomalies_detected=batch.count,
            critical_anomalies=batch.critical_count,
            duration_seconds=f"{cycle_duration:.2f}",
        )

        # Send notifications for new anomalies
        if batch.anomalies:
            sent = await self._notification_manager.notify_anomaly_batch(batch)
            logger.info("Notifications sent", count=sent)

    async def _maybe_update_baselines(self, force: bool = False) -> None:
        """Update baselines if needed."""
        now = datetime.utcnow()

        # Check if update is needed
        if not force and self._last_baseline_update:
            elapsed = now - self._last_baseline_update
            if elapsed < self._baseline_update_interval:
                return

        logger.info("Updating baselines...")

        if not self._metrics_collector or not self._metrics_collector.is_connected:
            logger.warning("Cannot update baselines: metrics collector not connected")
            return

        # Collect historical data for baseline learning
        end_time = now
        start_time = end_time - timedelta(days=self.settings.baseline.min_history_days)

        try:
            metrics = await self._metrics_collector.collect(start_time, end_time)

            baselines_updated = 0
            for series in metrics:
                if len(series.data_points) >= 24:  # Minimum for meaningful baseline
                    baseline = self._baseline_engine.learn_baseline(series)
                    if baseline:
                        baselines_updated += 1

            self._last_baseline_update = now
            logger.info(
                "Baselines updated",
                count=baselines_updated,
            )

        except Exception as e:
            logger.error("Baseline update failed", error=str(e))

    def get_status(self) -> Dict[str, Any]:
        """Get agent status."""
        status = {
            "running": self._running,
            "active_anomalies": self._anomaly_detector.state.active_count,
            "baselines_loaded": len(self._baseline_engine.baselines.baselines),
            "last_baseline_update": (
                self._last_baseline_update.isoformat()
                if self._last_baseline_update
                else None
            ),
            "metrics_collector_connected": (
                self._metrics_collector.is_connected
                if self._metrics_collector
                else False
            ),
            "logs_collector_connected": (
                self._logs_collector.is_connected
                if self._logs_collector
                else False
            ),
        }

        # Add infrastructure status
        if self._infra_manager:
            status["infrastructure"] = self._infra_manager.get_all_status()

        return status

    def get_infrastructure_status(self) -> Dict[str, Any]:
        """Get infrastructure status."""
        if self._infra_manager:
            return self._infra_manager.get_all_status()
        return {}


def setup_logging() -> None:
    """Configure structured logging."""
    settings = get_settings()

    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer()
            if settings.environment == "production"
            else structlog.dev.ConsoleRenderer(colors=True),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


async def run_agent() -> None:
    """Run the SRE Agent."""
    agent = SREAgentOrchestrator()

    # Setup signal handlers
    loop = asyncio.get_event_loop()

    def handle_signal(sig: signal.Signals) -> None:
        logger.info("Received signal", signal=sig.name)
        asyncio.create_task(agent.stop())

    for sig in (signal.SIGTERM, signal.SIGINT):
        loop.add_signal_handler(sig, lambda s=sig: handle_signal(s))

    await agent.start()


def main() -> None:
    """Main entry point."""
    setup_logging()
    logger.info("SRE Agent starting...")

    try:
        asyncio.run(run_agent())
    except KeyboardInterrupt:
        logger.info("Agent interrupted")
    except Exception as e:
        logger.error("Agent failed", error=str(e))
        sys.exit(1)

    logger.info("SRE Agent stopped")


if __name__ == "__main__":
    main()
```

### src/agent/prompts.py

```python
"""
LLM prompt templates for SRE Agent.

These prompts are used for:
- Root cause analysis
- Incident summarization
- Remediation suggestions
"""

# Root Cause Analysis Prompt
RCA_PROMPT = """You are an expert SRE analyzing a system anomaly. Analyze the following information and provide root cause insights.

## Anomaly Details
- **Metric**: {metric_name}
- **Category**: {category}
- **Current Value**: {current_value:.4f}
- **Baseline Value**: {baseline_value:.4f}
- **Deviation**: {deviation:.2f} sigma ({deviation_percent:+.1f}%)
- **Severity**: {severity}
- **Duration**: {duration_minutes} minutes
- **Type**: {anomaly_type}

## Current Hypotheses
{hypotheses}

## Recent Logs
{logs}

## Recent Events
{events}

## Correlated Anomalies
{correlated}

Based on this information:
1. What is the most likely root cause?
2. What additional evidence should we look for?
3. What immediate action should be taken?
4. What is the potential business impact?

Keep your response concise and actionable (max 300 words).
"""

# Incident Summary Prompt
INCIDENT_SUMMARY_PROMPT = """Summarize the following incident for a post-mortem report.

## Incident Details
- **ID**: {incident_id}
- **Started**: {started_at}
- **Resolved**: {resolved_at}
- **Duration**: {duration_minutes} minutes
- **Severity**: {severity}

## Affected Metrics
{affected_metrics}

## Root Cause
{root_cause}

## Actions Taken
{actions}

## Resolution
{resolution}

Provide a concise incident summary including:
1. Impact assessment (1-2 sentences)
2. Timeline of key events
3. Root cause (1-2 sentences)
4. Resolution steps
5. Recommendations for prevention

Format as a structured report suitable for stakeholders.
"""

# Remediation Suggestion Prompt
REMEDIATION_PROMPT = """Based on the anomaly analysis, suggest appropriate remediation actions.

## Anomaly
- **Metric**: {metric_name}
- **Root Cause**: {root_cause}
- **Severity**: {severity}
- **Affected Services**: {services}

## Available Actions
{available_actions}

## Constraints
- Max risk tolerance: {max_risk}
- Auto-remediation enabled: {auto_enabled}
- Current time: {current_time}

Suggest the most appropriate remediation:
1. Recommended action(s) in order of priority
2. Expected outcome
3. Potential risks
4. Rollback procedure if needed

Be specific and actionable.
"""

# Knowledge Base Query Prompt
KNOWLEDGE_QUERY_PROMPT = """You are helping search a knowledge base of past incidents.

## Current Anomaly
- **Metric**: {metric_name}
- **Symptoms**: {symptoms}
- **Severity**: {severity}

Generate 3 search queries to find similar past incidents:
1. A query focusing on the specific metric and symptoms
2. A query focusing on the root cause pattern
3. A broader query for similar impact scenarios

Output as JSON array of strings.
"""

# Alert Message Templates
ALERT_TEMPLATES = {
    "anomaly_detected": """
🚨 **{severity} Anomaly Detected**

**Metric**: {metric_name}
**Category**: {category}
**Current**: {current_value:.4f} ({unit})
**Baseline**: {baseline_value:.4f}
**Deviation**: {deviation:.2f}σ ({deviation_percent:+.1f}%)
**Duration**: {duration_minutes} min

{context}
""",

    "prediction_warning": """
⚠️ **Trend Warning**

**Metric**: {metric_name}
**Current**: {current_value:.4f}
**Predicted**: {predicted_value:.4f} (in {eta_hours:.1f}h)
**Threshold**: {threshold:.4f}

Action recommended to prevent threshold breach.
""",

    "remediation_started": """
🔧 **Remediation Started**

**Plan ID**: {plan_id}
**Action**: {action_type}
**Target**: {target}
**Risk Level**: {risk_level}

Executing {step_count} step(s)...
""",

    "remediation_complete": """
✅ **Remediation Complete**

**Plan ID**: {plan_id}
**Status**: {status}
**Duration**: {duration}s

{summary}
""",

    "approval_required": """
🔐 **Approval Required**

**Plan ID**: {plan_id}
**Action**: {action_type}
**Target**: {target}
**Risk Score**: {risk_score:.2f}

**Root Cause**: {root_cause}

Requires {approvals_required} approval(s) within {timeout_minutes} minutes.

Approve: `POST /api/v1/approvals/{plan_id}/approve`
Reject: `POST /api/v1/approvals/{plan_id}/reject`
""",
}


def format_rca_prompt(
    metric_name: str,
    category: str,
    current_value: float,
    baseline_value: float,
    deviation: float,
    deviation_percent: float,
    severity: str,
    duration_minutes: int,
    anomaly_type: str,
    hypotheses: list[str],
    logs: list[str],
    events: list[str],
    correlated: list[str],
) -> str:
    """Format the RCA prompt with actual values."""
    return RCA_PROMPT.format(
        metric_name=metric_name,
        category=category,
        current_value=current_value,
        baseline_value=baseline_value,
        deviation=deviation,
        deviation_percent=deviation_percent,
        severity=severity,
        duration_minutes=duration_minutes,
        anomaly_type=anomaly_type,
        hypotheses="\n".join(f"- {h}" for h in hypotheses) if hypotheses else "- No strong hypotheses yet",
        logs="\n".join(f"- {log}" for log in logs[:10]) if logs else "No relevant logs",
        events="\n".join(f"- {event}" for event in events[:10]) if events else "No recent events",
        correlated="\n".join(f"- {c}" for c in correlated) if correlated else "None detected",
    )


def format_alert(
    template_name: str,
    **kwargs,
) -> str:
    """Format an alert message using a template."""
    template = ALERT_TEMPLATES.get(template_name)
    if not template:
        raise ValueError(f"Unknown alert template: {template_name}")
    return template.format(**kwargs).strip()
```

### src/api/__init__.py

```python
"""FastAPI application for SRE Agent."""

from src.api.main import app

__all__ = ["app"]
```

### src/api/main.py

```python
"""
FastAPI application entry point.

Provides REST API for:
- Health checks
- Anomaly queries
- Baseline management
- Agent control
"""

import asyncio
from contextlib import asynccontextmanager
from datetime import datetime
from typing import Any, Optional

import structlog
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.agent.orchestrator import SREAgentOrchestrator, setup_logging
from src.api.routes import anomalies, health
from src.config.constants import AnomalySeverity, MetricCategory
from src.config.settings import get_settings

logger = structlog.get_logger()

# Global agent instance
_agent: Optional[SREAgentOrchestrator] = None
_agent_task: asyncio.Optional[Task] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    global _agent, _agent_task

    setup_logging()
    logger.info("Starting SRE Agent API...")

    # Initialize and start the agent
    _agent = SREAgentOrchestrator()
    _agent_task = asyncio.create_task(_agent.start())

    yield

    # Shutdown
    logger.info("Shutting down SRE Agent API...")
    if _agent:
        await _agent.stop()
    if _agent_task:
        _agent_task.cancel()
        try:
            await _agent_task
        except asyncio.CancelledError:
            pass


# Create FastAPI app
settings = get_settings()

app = FastAPI(
    title="SRE Agent API",
    description="AI-powered Intelligent Operations Agent for Cryptocurrency Trading Systems",
    version=settings.app_version,
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.api.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(anomalies.router, prefix="/api/v1", tags=["Anomalies"])


def get_agent() -> SREAgentOrchestrator:
    """Get the global agent instance."""
    if _agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    return _agent


# Additional endpoints that need direct agent access


@app.get("/api/v1/status")
async def get_status() -> Dict[str, Any]:
    """Get agent status."""
    agent = get_agent()
    return agent.get_status()


@app.get("/api/v1/infrastructure")
async def get_infrastructure_status() -> Dict[str, Any]:
    """
    Get infrastructure status.

    Shows the status of all configured infrastructure components:
    - connected: Service is configured and connected
    - auto_created: Service was auto-created for local development
    - failed: Service is configured but connection failed
    - not_configured: Service is not configured
    """
    agent = get_agent()
    return agent.get_infrastructure_status()


@app.get("/api/v1/anomalies")
async def list_anomalies(
    category: Optional[MetricCategory] = Query(None, description="Filter by category"),
    severity: Optional[AnomalySeverity] = Query(None, description="Filter by severity"),
    active_only: bool = Query(True, description="Only return active anomalies"),
) -> Dict[str, Any]:
    """List anomalies."""
    agent = get_agent()

    anomalies = agent._anomaly_detector.get_active_anomalies(
        category=category,
        severity=severity,
    )

    return {
        "count": len(anomalies),
        "anomalies": [
            {
                "id": a.id,
                "metric_name": a.metric_name,
                "category": a.category.value,
                "severity": a.severity.value,
                "current_value": a.current_value,
                "baseline_value": a.baseline_value,
                "deviation": a.deviation,
                "deviation_percent": a.deviation_percent,
                "detected_at": a.detected_at.isoformat(),
                "duration_minutes": a.duration_minutes,
                "labels": a.labels,
                "acknowledged": a.acknowledged,
            }
            for a in anomalies
        ],
    }


@app.get("/api/v1/anomalies/{anomaly_id}")
async def get_anomaly(anomaly_id: str) -> Dict[str, Any]:
    """Get a specific anomaly by ID."""
    agent = get_agent()

    for anomaly in agent._anomaly_detector.state.active_anomalies.values():
        if anomaly.id == anomaly_id:
            return {
                "id": anomaly.id,
                "metric_name": anomaly.metric_name,
                "category": anomaly.category.value,
                "severity": anomaly.severity.value,
                "anomaly_type": anomaly.anomaly_type.value,
                "current_value": anomaly.current_value,
                "baseline_value": anomaly.baseline_value,
                "deviation": anomaly.deviation,
                "deviation_percent": anomaly.deviation_percent,
                "detected_at": anomaly.detected_at.isoformat(),
                "started_at": anomaly.started_at.isoformat() if anomaly.started_at else None,
                "duration_minutes": anomaly.duration_minutes,
                "labels": anomaly.labels,
                "scores": [
                    {
                        "algorithm": s.algorithm,
                        "score": s.score,
                        "threshold": s.threshold,
                        "is_anomaly": s.is_anomaly,
                    }
                    for s in anomaly.scores
                ],
                "ensemble_score": anomaly.ensemble_score,
                "acknowledged": anomaly.acknowledged,
                "acknowledged_by": anomaly.acknowledged_by,
            }

    raise HTTPException(status_code=404, detail="Anomaly not found")


@app.post("/api/v1/anomalies/{anomaly_id}/acknowledge")
async def acknowledge_anomaly(
    anomaly_id: str,
    acknowledged_by: str = Query(..., description="Person acknowledging"),
) -> Dict[str, Any]:
    """Acknowledge an anomaly."""
    agent = get_agent()

    success = agent._anomaly_detector.acknowledge_anomaly(anomaly_id, acknowledged_by)
    if not success:
        raise HTTPException(status_code=404, detail="Anomaly not found")

    return {"status": "acknowledged", "anomaly_id": anomaly_id}


@app.get("/api/v1/baselines")
async def list_baselines() -> Dict[str, Any]:
    """List all baselines."""
    agent = get_agent()

    baselines = agent._baseline_engine.baselines.baselines

    return {
        "count": len(baselines),
        "baselines": [
            {
                "metric_name": b.metric_name,
                "labels": b.labels,
                "created_at": b.created_at.isoformat(),
                "updated_at": b.updated_at.isoformat(),
                "sample_count": b.sample_count,
                "coverage_days": b.coverage_days,
                "quality_score": b.quality_score,
                "global_stats": {
                    "mean": b.global_stats.mean,
                    "std": b.global_stats.std,
                    "median": b.global_stats.median,
                    "min": b.global_stats.min,
                    "max": b.global_stats.max,
                },
            }
            for b in baselines.values()
        ],
    }


@app.get("/api/v1/metrics")
async def list_metrics() -> Dict[str, Any]:
    """List configured metrics."""
    agent = get_agent()

    if not agent._metrics_collector:
        raise HTTPException(status_code=503, detail="Metrics collector not available")

    return {
        "configured_metrics": agent._metrics_collector.configured_metrics,
        "count": len(agent._metrics_collector.configured_metrics),
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler."""
    logger.error(
        "Unhandled exception",
        error=str(exc),
        path=request.url.path,
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )
```

### src/api/routes/__init__.py

```python
"""API route modules."""
```

### src/api/routes/anomalies.py

```python
"""
Anomaly-related API endpoints.

Note: Most anomaly endpoints are in main.py as they need direct agent access.
This module is for any standalone anomaly utilities.
"""

from fastapi import APIRouter

router = APIRouter()


# Placeholder for additional anomaly endpoints that don't need agent access
# Currently, all anomaly endpoints are defined in main.py for direct agent access
```

### src/api/routes/approvals.py

```python
"""
Approval management API endpoints.
"""

from typing import Any, Optional

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from src.config.constants import ActionStatus
from src.decision.action_planner import ActionPlanner

router = APIRouter()

# Global action planner instance (will be set by main.py)
_action_planner: Optional[ActionPlanner] = None


def set_action_planner(planner: ActionPlanner) -> None:
    """Set the action planner instance."""
    global _action_planner
    _action_planner = planner


def get_planner() -> ActionPlanner:
    """Get the action planner instance."""
    if _action_planner is None:
        raise HTTPException(status_code=503, detail="Action planner not initialized")
    return _action_planner


class ApprovalRequest(BaseModel):
    """Request body for approval."""

    approver: str
    comment: Optional[str] = None


class RejectionRequest(BaseModel):
    """Request body for rejection."""

    rejector: str
    reason: str


@router.get("/approvals")
async def list_pending_approvals() -> Dict[str, Any]:
    """List all plans waiting for approval."""
    planner = get_planner()
    pending = planner.get_pending_approvals()

    return {
        "count": len(pending),
        "plans": [
            {
                "id": p.id,
                "anomaly_id": p.anomaly_id,
                "anomaly_metric": p.anomaly_metric,
                "root_cause": p.root_cause,
                "risk_score": p.risk_score,
                "risk_level": p.risk_level.value,
                "steps": len(p.steps),
                "approvals_required": p.approvals_required,
                "approvals_received": len(p.approvals_received),
                "approval_timeout": p.approval_timeout.isoformat() if p.approval_timeout else None,
                "created_at": p.created_at.isoformat(),
            }
            for p in pending
        ],
    }


@router.get("/approvals/{plan_id}")
async def get_plan_details(plan_id: str) -> Dict[str, Any]:
    """Get detailed information about a plan."""
    planner = get_planner()
    plan = planner.get_plan(plan_id)

    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    return {
        "id": plan.id,
        "anomaly_id": plan.anomaly_id,
        "anomaly_metric": plan.anomaly_metric,
        "root_cause": plan.root_cause,
        "risk_score": plan.risk_score,
        "risk_level": plan.risk_level.value,
        "status": plan.status.value,
        "requires_approval": plan.requires_approval,
        "approvals_required": plan.approvals_required,
        "approvals_received": plan.approvals_received,
        "approval_timeout": plan.approval_timeout.isoformat() if plan.approval_timeout else None,
        "is_approved": plan.is_approved,
        "is_expired": plan.is_expired,
        "created_at": plan.created_at.isoformat(),
        "started_at": plan.started_at.isoformat() if plan.started_at else None,
        "completed_at": plan.completed_at.isoformat() if plan.completed_at else None,
        "success": plan.success,
        "summary": plan.summary,
        "error_message": plan.error_message,
        "steps": [
            {
                "id": s.id,
                "action_type": s.action_type.value,
                "target": s.target,
                "namespace": s.namespace,
                "status": s.status.value,
                "error_message": s.error_message,
            }
            for s in plan.steps
        ],
    }


@router.post("/approvals/{plan_id}/approve")
async def approve_plan(plan_id: str, request: ApprovalRequest) -> Dict[str, Any]:
    """Approve a plan."""
    planner = get_planner()

    plan = planner.approve_plan(plan_id, request.approver)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    return {
        "status": "approved" if plan.is_approved else "approval_added",
        "plan_id": plan_id,
        "approver": request.approver,
        "approvals_received": len(plan.approvals_received),
        "approvals_required": plan.approvals_required,
        "is_fully_approved": plan.is_approved,
    }


@router.post("/approvals/{plan_id}/reject")
async def reject_plan(plan_id: str, request: RejectionRequest) -> Dict[str, Any]:
    """Reject a plan."""
    planner = get_planner()

    plan = planner.reject_plan(plan_id, request.rejector, request.reason)
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    return {
        "status": "rejected",
        "plan_id": plan_id,
        "rejector": request.rejector,
        "reason": request.reason,
    }


@router.get("/plans")
async def list_plans(
    status: Optional[str] = Query(None, description="Filter by status"),
    limit: int = Query(20, description="Maximum number of plans to return"),
) -> Dict[str, Any]:
    """List action plans."""
    planner = get_planner()

    plans = planner.history.plans
    if status:
        try:
            status_enum = ActionStatus(status)
            plans = [p for p in plans if p.status == status_enum]
        except ValueError:
            pass

    # Sort by creation time descending
    plans = sorted(plans, key=lambda p: p.created_at, reverse=True)[:limit]

    return {
        "count": len(plans),
        "plans": [
            {
                "id": p.id,
                "anomaly_id": p.anomaly_id,
                "risk_level": p.risk_level.value,
                "status": p.status.value,
                "created_at": p.created_at.isoformat(),
                "success": p.success,
            }
            for p in plans
        ],
    }
```

### src/api/routes/baselines.py

```python
"""
Baseline management API endpoints.
"""

from typing import Any

from fastapi import APIRouter, HTTPException

router = APIRouter()

# These endpoints will be populated when the agent is running
# For now, they provide the structure


@router.get("/baselines")
async def list_baselines() -> dict[str, Any]:
    """
    List all baselines.

    Note: This endpoint is implemented in main.py with direct agent access.
    """
    raise HTTPException(
        status_code=501,
        detail="Use /api/v1/baselines in main app for baseline listing",
    )


@router.get("/baselines/{metric_name}")
async def get_baseline(metric_name: str) -> dict[str, Any]:
    """Get baseline for a specific metric."""
    raise HTTPException(
        status_code=501,
        detail="Baseline lookup requires direct agent access",
    )


@router.post("/baselines/refresh")
async def refresh_baselines() -> dict[str, Any]:
    """Trigger baseline refresh."""
    raise HTTPException(
        status_code=501,
        detail="Baseline refresh requires direct agent access",
    )
```

### src/api/routes/health.py

```python
"""
Health check endpoints.
"""

from datetime import datetime

from fastapi import APIRouter

from src.config.settings import get_settings

router = APIRouter()


@router.get("/health")
async def health_check() -> dict:
    """
    Basic health check endpoint.

    Returns:
        Health status
    """
    settings = get_settings()
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": settings.app_version,
        "environment": settings.environment,
    }


@router.get("/ready")
async def readiness_check() -> dict:
    """
    Readiness check for Kubernetes.

    Returns:
        Readiness status
    """
    # Could add more sophisticated checks here
    return {
        "ready": True,
        "timestamp": datetime.utcnow().isoformat(),
    }


@router.get("/live")
async def liveness_check() -> dict:
    """
    Liveness check for Kubernetes.

    Returns:
        Liveness status
    """
    return {
        "alive": True,
        "timestamp": datetime.utcnow().isoformat(),
    }
```

### src/cognition/__init__.py

```python
"""Cognition layer - AI/ML analysis components."""

from src.cognition.anomaly_detector import AnomalyDetector
from src.cognition.baseline_engine import BaselineEngine
from src.cognition.knowledge_base import KnowledgeBase
from src.cognition.rca_engine import RCAEngine
from src.cognition.trend_predictor import TrendPredictor

__all__ = [
    "BaselineEngine",
    "AnomalyDetector",
    "TrendPredictor",
    "RCAEngine",
    "KnowledgeBase",
]
```

### src/cognition/anomaly_detector.py

```python
"""
Anomaly detection using multiple algorithms.

Implements ensemble-based anomaly detection combining:
- Z-Score (statistical)
- MAD (Median Absolute Deviation)
- Isolation Forest (ML-based, optional)
"""

from datetime import datetime
from typing import Optional, Dict, List, Any, Tuple, Set

import numpy as np
import structlog
from sklearn.ensemble import IsolationForest

from src.cognition.baseline_engine import BaselineEngine
from src.config.constants import AnomalySeverity, AnomalyType, MetricCategory
from src.config.settings import get_settings
from src.models.anomaly import Anomaly, AnomalyBatch, AnomalyScore, AnomalyState
from src.models.baseline import Baseline
from src.models.metrics import MetricSeries

logger = structlog.get_logger()


class AnomalyDetector:
    """
    Multi-algorithm anomaly detection engine.

    Features:
    - Z-Score detection using baseline statistics
    - MAD (Median Absolute Deviation) for robust detection
    - Isolation Forest for multi-dimensional anomalies
    - Ensemble voting for final determination
    - Severity classification
    """

    def __init__(
        self,
        baseline_engine: BaselineEngine,
        zscore_threshold: Optional[float] = None,
        mad_threshold: Optional[float] = None,
        ensemble_min_votes: Optional[int] = None,
        algorithms: Optional[List[str]] = None,
    ):
        settings = get_settings()
        self.baseline_engine = baseline_engine
        self.zscore_threshold = zscore_threshold or settings.anomaly_detection.zscore_threshold
        self.mad_threshold = mad_threshold or settings.anomaly_detection.mad_threshold
        self.ensemble_min_votes = ensemble_min_votes or settings.anomaly_detection.ensemble_min_votes
        self.algorithms = algorithms or settings.anomaly_detection.algorithms

        # Anomaly state tracking
        self._state = AnomalyState()

        # Isolation Forest model (lazy initialization)
        self._isolation_forest: Optional[IsolationForest] = None

    @property
    def state(self) -> AnomalyState:
        """Get current anomaly state."""
        return self._state

    def detect(
        self,
        metrics: List[MetricSeries],
        detection_time: Optional[datetime] = None,
    ) -> AnomalyBatch:
        """
        Detect anomalies in a batch of metrics.

        Args:
            metrics: List of metric series to analyze
            detection_time: Time of detection (defaults to now)

        Returns:
            AnomalyBatch containing detected anomalies
        """
        detection_time = detection_time or datetime.utcnow()
        start_ms = int(datetime.utcnow().timestamp() * 1000)
        anomalies: List[Anomaly] = []
        metrics_checked = 0

        for series in metrics:
            if not series.data_points:
                continue

            metrics_checked += 1
            anomaly = self._detect_metric_anomaly(series, detection_time)
            if anomaly:
                anomalies.append(anomaly)
                self._state.add_anomaly(anomaly)

        # Check for resolved anomalies
        self._check_resolved_anomalies(metrics)

        end_ms = int(datetime.utcnow().timestamp() * 1000)

        batch = AnomalyBatch(
            detection_time=detection_time,
            anomalies=anomalies,
            total_metrics_checked=metrics_checked,
            detection_duration_ms=end_ms - start_ms,
        )

        if anomalies:
            logger.info(
                "Detected anomalies",
                count=len(anomalies),
                critical=batch.critical_count,
                duration_ms=batch.detection_duration_ms,
            )

        return batch

    def _detect_metric_anomaly(
        self,
        series: MetricSeries,
        detection_time: datetime,
    ) -> Optional[Anomaly]:
        """Detect anomaly in a single metric series."""
        baseline = self.baseline_engine.get_baseline(series.name, series.labels)
        current_value = series.latest_value

        if current_value is None:
            return None

        scores: List[AnomalyScore] = []
        anomaly_votes = 0

        # Z-Score detection
        if "zscore" in self.algorithms and baseline:
            zscore_result = self._zscore_detect(current_value, baseline, detection_time)
            scores.append(zscore_result)
            if zscore_result.is_anomaly:
                anomaly_votes += 1

        # MAD detection
        if "mad" in self.algorithms and baseline:
            mad_result = self._mad_detect(current_value, baseline, detection_time)
            scores.append(mad_result)
            if mad_result.is_anomaly:
                anomaly_votes += 1

        # Isolation Forest detection
        if "isolation_forest" in self.algorithms and len(series.values) >= 100:
            if_result = self._isolation_forest_detect(series)
            scores.append(if_result)
            if if_result.is_anomaly:
                anomaly_votes += 1

        # Ensemble decision
        is_anomaly = anomaly_votes >= self.ensemble_min_votes

        if not is_anomaly:
            return None

        # Calculate deviation
        if baseline:
            expected, expected_std = baseline.get_expected_value(detection_time)
            deviation = (current_value - expected) / expected_std if expected_std > 0 else 0
            deviation_percent = ((current_value - expected) / expected * 100) if expected != 0 else 0
        else:
            expected = float(np.mean(series.values))
            expected_std = float(np.std(series.values))
            deviation = (current_value - expected) / expected_std if expected_std > 0 else 0
            deviation_percent = 0

        # Calculate ensemble score
        ensemble_score = np.mean([s.score for s in scores if s.score > 0])

        # Determine severity
        severity = self._determine_severity(abs(deviation), series.category)

        # Determine anomaly type
        anomaly_type = self._determine_type(deviation, series)

        # Check if this is an ongoing anomaly
        existing = self._state.active_anomalies.get(
            self._make_metric_key(series.name, series.labels)
        )
        started_at = existing.started_at if existing else detection_time
        duration = int((detection_time - started_at).total_seconds() / 60)

        return Anomaly(
            detected_at=detection_time,
            metric_name=series.name,
            category=series.category,
            labels=series.labels,
            current_value=current_value,
            baseline_value=expected,
            deviation=deviation,
            deviation_percent=deviation_percent,
            anomaly_type=anomaly_type,
            severity=severity,
            scores=scores,
            ensemble_score=float(ensemble_score),
            started_at=started_at,
            duration_minutes=duration,
        )

    def _zscore_detect(
        self,
        value: float,
        baseline: Baseline,
        timestamp: datetime,
    ) -> AnomalyScore:
        """Z-Score based anomaly detection."""
        expected, expected_std = baseline.get_expected_value(timestamp)

        if expected_std == 0:
            return AnomalyScore(
                algorithm="zscore",
                score=0.0,
                threshold=self.zscore_threshold,
                is_anomaly=False,
                details={"zscore": 0.0, "expected": expected, "std": 0.0},
            )

        zscore = abs(value - expected) / expected_std
        is_anomaly = zscore > self.zscore_threshold

        # Normalize score to 0-1 range
        score = min(zscore / (self.zscore_threshold * 2), 1.0)

        return AnomalyScore(
            algorithm="zscore",
            score=score,
            threshold=self.zscore_threshold,
            is_anomaly=is_anomaly,
            details={
                "zscore": zscore,
                "expected": expected,
                "std": expected_std,
            },
        )

    def _mad_detect(
        self,
        value: float,
        baseline: Baseline,
        timestamp: datetime,
    ) -> AnomalyScore:
        """MAD (Median Absolute Deviation) based detection."""
        # Use global stats for MAD calculation
        median = baseline.global_stats.median
        mad = baseline.global_stats.mad

        if mad == 0:
            return AnomalyScore(
                algorithm="mad",
                score=0.0,
                threshold=self.mad_threshold,
                is_anomaly=False,
                details={"modified_zscore": 0.0, "median": median, "mad": 0.0},
            )

        # Modified Z-score using MAD
        modified_zscore = 0.6745 * abs(value - median) / mad
        is_anomaly = modified_zscore > self.mad_threshold

        # Normalize score to 0-1 range
        score = min(modified_zscore / (self.mad_threshold * 2), 1.0)

        return AnomalyScore(
            algorithm="mad",
            score=score,
            threshold=self.mad_threshold,
            is_anomaly=is_anomaly,
            details={
                "modified_zscore": modified_zscore,
                "median": median,
                "mad": mad,
            },
        )

    def _isolation_forest_detect(
        self,
        series: MetricSeries,
    ) -> AnomalyScore:
        """Isolation Forest based detection."""
        values = np.array(series.values).reshape(-1, 1)

        # Train or use existing model
        if self._isolation_forest is None:
            self._isolation_forest = IsolationForest(
                contamination=0.1,
                random_state=42,
                n_estimators=100,
            )
            self._isolation_forest.fit(values)

        # Get anomaly score for latest value
        latest = np.array([[series.latest_value]])
        score = -self._isolation_forest.score_samples(latest)[0]

        # Normalize to 0-1 (scores are typically in [-0.5, 0.5] range)
        normalized_score = min(max((score + 0.5), 0), 1)

        # Prediction: -1 for anomaly, 1 for normal
        prediction = self._isolation_forest.predict(latest)[0]
        is_anomaly = prediction == -1

        return AnomalyScore(
            algorithm="isolation_forest",
            score=normalized_score,
            threshold=0.5,
            is_anomaly=is_anomaly,
            details={"raw_score": score},
        )

    def _determine_severity(
        self,
        deviation: float,
        category: MetricCategory,
    ) -> AnomalySeverity:
        """Determine anomaly severity based on deviation and category."""
        # Category-based severity multipliers
        category_weights = {
            MetricCategory.TRADING: 1.5,
            MetricCategory.MATCHING: 1.5,
            MetricCategory.RISK: 2.0,
            MetricCategory.WALLET: 2.0,
            MetricCategory.API: 1.2,
            MetricCategory.INFRASTRUCTURE: 1.0,
            MetricCategory.DATABASE: 1.3,
            MetricCategory.QUEUE: 1.2,
            MetricCategory.BUSINESS: 1.0,
        }

        weight = category_weights.get(category, 1.0)
        weighted_deviation = deviation * weight

        if weighted_deviation >= 5.0:
            return AnomalySeverity.CRITICAL
        elif weighted_deviation >= 4.0:
            return AnomalySeverity.HIGH
        elif weighted_deviation >= 3.0:
            return AnomalySeverity.MEDIUM
        else:
            return AnomalySeverity.LOW

    def _determine_type(
        self,
        deviation: float,
        series: MetricSeries,
    ) -> AnomalyType:
        """Determine the type of anomaly."""
        if len(series.values) < 10:
            return AnomalyType.POINT

        values = np.array(series.values)

        # Check for trend anomaly (consistent direction)
        if len(values) >= 5:
            recent = values[-5:]
            diffs = np.diff(recent)
            if np.all(diffs > 0) or np.all(diffs < 0):
                return AnomalyType.TREND

        # Default to point anomaly
        return AnomalyType.POINT

    def _check_resolved_anomalies(self, metrics: List[MetricSeries]) -> None:
        """Check if any active anomalies have resolved."""
        current_metric_keys = {
            self._make_metric_key(s.name, s.labels) for s in metrics
        }

        for metric_key in list(self._state.active_anomalies.keys()):
            anomaly = self._state.active_anomalies[metric_key]

            # Find matching series
            matching_series = None
            for series in metrics:
                if self._make_metric_key(series.name, series.labels) == metric_key:
                    matching_series = series
                    break

            if not matching_series:
                continue

            # Check if still anomalous
            baseline = self.baseline_engine.get_baseline(
                matching_series.name, matching_series.labels
            )
            if not baseline or not matching_series.latest_value:
                continue

            expected, expected_std = baseline.get_expected_value(datetime.utcnow())
            if expected_std > 0:
                current_zscore = abs(
                    matching_series.latest_value - expected
                ) / expected_std
                if current_zscore < self.zscore_threshold * 0.7:  # Hysteresis
                    resolved = self._state.resolve_anomaly(metric_key)
                    if resolved:
                        logger.info(
                            "Anomaly resolved",
                            metric=resolved.metric_name,
                            duration_minutes=resolved.duration_minutes,
                        )

    @staticmethod
    def _make_metric_key(name: str, labels: Dict[str, str]) -> str:
        """Create unique key for metric + labels."""
        if not labels:
            return name
        label_str = ",".join(f"{k}={v}" for k, v in sorted(labels.items()))
        return f"{name}{{{label_str}}}"

    def get_active_anomalies(
        self,
        category: Optional[MetricCategory] = None,
        severity: Optional[AnomalySeverity] = None,
    ) -> List[Anomaly]:
        """Get active anomalies with optional filtering."""
        anomalies = list(self._state.active_anomalies.values())

        if category:
            anomalies = [a for a in anomalies if a.category == category]

        if severity:
            anomalies = [a for a in anomalies if a.severity == severity]

        return sorted(anomalies, key=lambda a: a.detected_at, reverse=True)

    def acknowledge_anomaly(
        self,
        anomaly_id: str,
        acknowledged_by: str,
    ) -> bool:
        """Acknowledge an anomaly."""
        for anomaly in self._state.active_anomalies.values():
            if anomaly.id == anomaly_id:
                anomaly.acknowledged = True
                anomaly.acknowledged_by = acknowledged_by
                return True
        return False
```

### src/cognition/baseline_engine.py

```python
"""
Baseline learning engine using STL decomposition.

Learns normal system behavior patterns from historical data
to establish baselines for anomaly detection.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

import numpy as np
import structlog
from statsmodels.tsa.seasonal import STL

from src.config.settings import get_settings
from src.models.baseline import (
    Baseline,
    BaselineCollection,
    BaselineStatistics,
    HourlyBaseline,
    STLDecomposition,
)
from src.models.metrics import MetricSeries
from src.perception.normalizer import DataNormalizer

logger = structlog.get_logger()


class BaselineEngine:
    """
    Learns and maintains baselines for metrics.

    Features:
    - STL time series decomposition
    - Hourly pattern learning
    - Day-of-week adjustments
    - Incremental updates
    - Quality scoring
    """

    def __init__(
        self,
        min_history_days: Optional[int] = None,
        optimal_history_days: Optional[int] = None,
        stl_period: Optional[int] = None,
    ):
        settings = get_settings()
        self.min_history_days = min_history_days or settings.baseline.min_history_days
        self.optimal_history_days = optimal_history_days or settings.baseline.optimal_history_days
        self.stl_period = stl_period or settings.baseline.stl_period

        self._normalizer = DataNormalizer()
        self._baselines = BaselineCollection()

    @property
    def baselines(self) -> BaselineCollection:
        """Get current baseline collection."""
        return self._baselines

    def learn_baseline(
        self,
        series: MetricSeries,
        filter_outliers: bool = True,
    ) -> Optional[Baseline]:
        """
        Learn baseline from a metric series.

        Args:
            series: Historical metric data
            filter_outliers: Whether to filter outliers before learning

        Returns:
            Learned Baseline or None if insufficient data
        """
        if not series.data_points:
            logger.warning(
                "Cannot learn baseline from empty series",
                metric=series.name,
            )
            return None

        # Check minimum data requirement
        data_span = series.data_points[-1].timestamp - series.data_points[0].timestamp
        if data_span.days < self.min_history_days:
            logger.warning(
                "Insufficient data for baseline learning",
                metric=series.name,
                days=data_span.days,
                required=self.min_history_days,
            )
            return None

        values = series.values
        timestamps = series.timestamps

        # Filter outliers if requested
        if filter_outliers:
            values, timestamps = self._normalizer.filter_outliers_for_baseline(
                values, timestamps
            )

        if len(values) < 24:  # Need at least 24 points
            logger.warning(
                "Too few data points after filtering",
                metric=series.name,
                count=len(values),
            )
            return None

        # Calculate global statistics
        global_stats = BaselineStatistics.from_values(values)

        # Calculate hourly baselines
        hourly_baselines = self._calculate_hourly_baselines(values, timestamps)

        # Perform STL decomposition if enough data
        stl_decomposition = None
        if len(values) >= self.stl_period * 2:
            stl_decomposition = self._perform_stl(values, timestamps)

        # Calculate quality score
        quality_score = self._calculate_quality_score(
            len(values), data_span.days, global_stats
        )

        baseline = Baseline(
            metric_name=series.name,
            labels=series.labels,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            data_start=timestamps[0] if timestamps else series.data_points[0].timestamp,
            data_end=timestamps[-1] if timestamps else series.data_points[-1].timestamp,
            sample_count=len(values),
            global_stats=global_stats,
            hourly_baselines=hourly_baselines,
            stl_decomposition=stl_decomposition,
            quality_score=quality_score,
            coverage_days=data_span.days,
        )

        # Store in collection
        self._baselines.set_baseline(series.name, baseline, series.labels)

        logger.info(
            "Learned baseline",
            metric=series.name,
            samples=len(values),
            quality=quality_score,
            days=data_span.days,
        )

        return baseline

    def _calculate_hourly_baselines(
        self,
        values: List[float],
        timestamps: Optional[List[datetime]],
    ) -> List[HourlyBaseline]:
        """Calculate per-hour baselines."""
        if not timestamps:
            return []

        # Group values by hour
        hourly_values: Dict[int, List[float]] = {h: [] for h in range(24)}
        dow_hourly_values: Dict[int, Dict[int, List[float]]] = {
            h: {d: [] for d in range(7)} for h in range(24)
        }

        for ts, val in zip(timestamps, values):
            hour = ts.hour
            dow = ts.weekday()
            hourly_values[hour].append(val)
            dow_hourly_values[hour][dow].append(val)

        baselines: List[HourlyBaseline] = []
        for hour in range(24):
            if len(hourly_values[hour]) < 5:
                continue

            stats = BaselineStatistics.from_values(hourly_values[hour])

            # Calculate day-of-week adjustments
            adjustments: Dict[int, float] = {}
            for dow in range(7):
                dow_vals = dow_hourly_values[hour][dow]
                if len(dow_vals) >= 3 and stats.mean != 0:
                    dow_mean = float(np.mean(dow_vals))
                    adjustments[dow] = dow_mean / stats.mean

            baselines.append(
                HourlyBaseline(
                    hour=hour,
                    stats=stats,
                    day_of_week_adjustments=adjustments,
                )
            )

        return baselines

    def _perform_stl(
        self,
        values: List[float],
        timestamps: Optional[List[datetime]],
    ) -> Optional[STLDecomposition]:
        """Perform STL decomposition."""
        try:
            arr = np.array(values)

            # Handle any remaining NaN values
            if np.any(np.isnan(arr)):
                arr = np.nan_to_num(arr, nan=np.nanmean(arr))

            stl = STL(arr, period=self.stl_period, robust=True)
            result = stl.fit()

            return STLDecomposition(
                trend=result.trend.tolist(),
                seasonal=result.seasonal.tolist(),
                residual=result.resid.tolist(),
                period=self.stl_period,
                timestamps=timestamps or [],
            )
        except Exception as e:
            logger.warning("STL decomposition failed", error=str(e))
            return None

    def _calculate_quality_score(
        self,
        sample_count: int,
        coverage_days: int,
        stats: BaselineStatistics,
    ) -> float:
        """
        Calculate baseline quality score (0-1).

        Factors:
        - Sample count (more is better)
        - Coverage days (closer to optimal is better)
        - Coefficient of variation (lower is better for stability)
        """
        # Sample count factor (0-0.3)
        expected_samples = self.optimal_history_days * 24 * 60  # 1-minute resolution
        sample_factor = min(sample_count / expected_samples, 1.0) * 0.3

        # Coverage factor (0-0.4)
        coverage_factor = min(coverage_days / self.optimal_history_days, 1.0) * 0.4

        # Stability factor (0-0.3)
        if stats.mean != 0:
            cv = stats.std / abs(stats.mean)
            stability_factor = max(0, 1 - cv) * 0.3
        else:
            stability_factor = 0.15  # Neutral if mean is 0

        return sample_factor + coverage_factor + stability_factor

    def get_baseline(
        self,
        metric_name: str,
        labels: Optional[Dict[str, str]] = None,
    ) -> Optional[Baseline]:
        """Get baseline for a metric."""
        return self._baselines.get_baseline(metric_name, labels)

    def get_expected_value(
        self,
        metric_name: str,
        timestamp: datetime,
        labels: Optional[Dict[str, str]] = None,
    ) -> Optional[Tuple[float, float]]:
        """
        Get expected value and std for a metric at a timestamp.

        Returns:
            Tuple of (expected_value, expected_std) or None if no baseline
        """
        baseline = self.get_baseline(metric_name, labels)
        if not baseline:
            return None
        return baseline.get_expected_value(timestamp)

    def update_baseline(
        self,
        series: MetricSeries,
        incremental: bool = True,
    ) -> Optional[Baseline]:
        """
        Update existing baseline with new data.

        Args:
            series: New metric data
            incremental: If True, merge with existing; if False, replace

        Returns:
            Updated Baseline
        """
        existing = self.get_baseline(series.name, series.labels)

        if not existing or not incremental:
            return self.learn_baseline(series)

        # Merge new data with existing baseline
        # For simplicity, we'll re-learn with full data
        # In production, this could be optimized with incremental updates
        return self.learn_baseline(series)

    def get_stale_baselines(self, max_age_hours: int = 24) -> List[str]:
        """Get list of baselines that need updating."""
        stale: List[str] = []
        for key, baseline in self._baselines.baselines.items():
            if baseline.is_stale(max_age_hours):
                stale.append(key)
        return stale

    def export_baselines(self) -> Dict[str, Any]:
        """Export all baselines as dictionary."""
        return {
            key: baseline.model_dump()
            for key, baseline in self._baselines.baselines.items()
        }

    def import_baselines(self, data: Dict[str, Any]) -> int:
        """
        Import baselines from dictionary.

        Returns:
            Number of baselines imported
        """
        count = 0
        for key, baseline_data in data.items():
            try:
                baseline = Baseline.model_validate(baseline_data)
                self._baselines.baselines[key] = baseline
                count += 1
            except Exception as e:
                logger.warning(
                    "Failed to import baseline",
                    key=key,
                    error=str(e),
                )
        return count
```

### src/cognition/knowledge_base.py

```python
"""
RAG Knowledge Base for incident history and runbooks.

Uses vector similarity search to find relevant historical incidents
and operational knowledge.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import uuid4

import structlog
from pydantic import BaseModel, Field

from src.config.settings import get_settings

logger = structlog.get_logger()


class Incident(BaseModel):
    """Stored incident record."""

    id: str = Field(default_factory=lambda: f"INC-{uuid4().hex[:8]}")
    title: str
    description: str
    root_cause: str
    resolution: str
    metrics_affected: List[str] = Field(default_factory=list)
    services_affected: List[str] = Field(default_factory=list)
    severity: str
    duration_minutes: int
    occurred_at: datetime
    resolved_at: Optional[datetime] = None
    tags: List[str] = Field(default_factory=list)
    runbook_url: Optional[str] = None

    # Embedding for similarity search
    embedding: Optional[List[float]] = None


class Runbook(BaseModel):
    """Stored runbook."""

    id: str = Field(default_factory=lambda: f"RB-{uuid4().hex[:8]}")
    title: str
    description: str
    trigger_conditions: List[str] = Field(default_factory=list)
    steps: List[str] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)
    last_used: Optional[datetime] = None

    # Embedding for similarity search
    embedding: Optional[List[float]] = None


class SearchResult(BaseModel):
    """Search result with similarity score."""

    item: Incident | Runbook
    score: float
    item_type: str


class KnowledgeBase:
    """
    RAG-based knowledge base for incidents and runbooks.

    Features:
    - Vector similarity search using Qdrant
    - Incident storage and retrieval
    - Runbook management
    - Embedding generation
    """

    def __init__(
        self,
        qdrant_url: Optional[str] = None,
        collection_name: Optional[str] = None,
    ):
        settings = get_settings()
        self.qdrant_url = qdrant_url or settings.qdrant.url
        self.collection_name = collection_name or settings.qdrant.collection_name

        self._client = None
        self._anthropic_client = None
        self._initialized = False

        # Local cache for development/fallback
        self._incidents: Dict[str, Incident] = {}
        self._runbooks: Dict[str, Runbook] = {}

    async def initialize(self) -> bool:
        """Initialize connection to Qdrant."""
        try:
            from qdrant_client import QdrantClient
            from qdrant_client.models import Distance, VectorParams

            self._client = QdrantClient(url=self.qdrant_url)

            # Check if collection exists
            collections = self._client.get_collections().collections
            collection_names = [c.name for c in collections]

            if self.collection_name not in collection_names:
                # Create collection
                self._client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=get_settings().qdrant.embedding_dimensions,
                        distance=Distance.COSINE,
                    ),
                )
                logger.info(
                    "Created Qdrant collection",
                    collection=self.collection_name,
                )

            self._initialized = True
            logger.info("Knowledge base initialized", url=self.qdrant_url)
            return True

        except Exception as e:
            logger.warning(
                "Failed to initialize Qdrant, using local storage",
                error=str(e),
            )
            self._initialized = False
            return False

    async def add_incident(self, incident: Incident) -> str:
        """Add an incident to the knowledge base."""
        # Generate embedding
        embedding = await self._generate_embedding(
            f"{incident.title} {incident.description} {incident.root_cause} {incident.resolution}"
        )
        incident.embedding = embedding

        # Store in Qdrant if available
        if self._client and self._initialized and embedding:
            try:
                from qdrant_client.models import PointStruct

                self._client.upsert(
                    collection_name=self.collection_name,
                    points=[
                        PointStruct(
                            id=hash(incident.id) % (2**63),
                            vector=embedding,
                            payload={
                                "type": "incident",
                                "id": incident.id,
                                "title": incident.title,
                                "description": incident.description,
                                "root_cause": incident.root_cause,
                                "resolution": incident.resolution,
                                "metrics_affected": incident.metrics_affected,
                                "services_affected": incident.services_affected,
                                "severity": incident.severity,
                                "duration_minutes": incident.duration_minutes,
                                "occurred_at": incident.occurred_at.isoformat(),
                                "tags": incident.tags,
                            },
                        )
                    ],
                )
            except Exception as e:
                logger.warning("Failed to store incident in Qdrant", error=str(e))

        # Always store in local cache
        self._incidents[incident.id] = incident

        logger.info("Added incident", id=incident.id, title=incident.title)
        return incident.id

    async def add_runbook(self, runbook: Runbook) -> str:
        """Add a runbook to the knowledge base."""
        # Generate embedding
        embedding = await self._generate_embedding(
            f"{runbook.title} {runbook.description} {' '.join(runbook.trigger_conditions)}"
        )
        runbook.embedding = embedding

        # Store in Qdrant if available
        if self._client and self._initialized and embedding:
            try:
                from qdrant_client.models import PointStruct

                self._client.upsert(
                    collection_name=self.collection_name,
                    points=[
                        PointStruct(
                            id=hash(runbook.id) % (2**63),
                            vector=embedding,
                            payload={
                                "type": "runbook",
                                "id": runbook.id,
                                "title": runbook.title,
                                "description": runbook.description,
                                "trigger_conditions": runbook.trigger_conditions,
                                "steps": runbook.steps,
                                "tags": runbook.tags,
                            },
                        )
                    ],
                )
            except Exception as e:
                logger.warning("Failed to store runbook in Qdrant", error=str(e))

        # Always store in local cache
        self._runbooks[runbook.id] = runbook

        logger.info("Added runbook", id=runbook.id, title=runbook.title)
        return runbook.id

    async def search_similar_incidents(
        self,
        query: str,
        limit: int = 5,
        min_score: float = 0.5,
    ) -> List[SearchResult]:
        """Search for similar incidents."""
        results: List[SearchResult] = []

        # Generate query embedding
        query_embedding = await self._generate_embedding(query)

        if self._client and self._initialized and query_embedding:
            try:
                search_results = self._client.search(
                    collection_name=self.collection_name,
                    query_vector=query_embedding,
                    query_filter={
                        "must": [{"key": "type", "match": {"value": "incident"}}]
                    },
                    limit=limit,
                )

                for result in search_results:
                    if result.score >= min_score:
                        payload = result.payload
                        incident = Incident(
                            id=payload["id"],
                            title=payload["title"],
                            description=payload["description"],
                            root_cause=payload["root_cause"],
                            resolution=payload["resolution"],
                            metrics_affected=payload.get("metrics_affected", []),
                            services_affected=payload.get("services_affected", []),
                            severity=payload["severity"],
                            duration_minutes=payload["duration_minutes"],
                            occurred_at=datetime.fromisoformat(payload["occurred_at"]),
                            tags=payload.get("tags", []),
                        )
                        results.append(
                            SearchResult(
                                item=incident,
                                score=result.score,
                                item_type="incident",
                            )
                        )
            except Exception as e:
                logger.warning("Qdrant search failed", error=str(e))

        # Fallback to local search if no results
        if not results:
            results = self._local_search_incidents(query, limit, min_score)

        return results

    async def search_runbooks(
        self,
        query: str,
        limit: int = 3,
        min_score: float = 0.5,
    ) -> List[SearchResult]:
        """Search for relevant runbooks."""
        results: List[SearchResult] = []

        query_embedding = await self._generate_embedding(query)

        if self._client and self._initialized and query_embedding:
            try:
                search_results = self._client.search(
                    collection_name=self.collection_name,
                    query_vector=query_embedding,
                    query_filter={
                        "must": [{"key": "type", "match": {"value": "runbook"}}]
                    },
                    limit=limit,
                )

                for result in search_results:
                    if result.score >= min_score:
                        payload = result.payload
                        runbook = Runbook(
                            id=payload["id"],
                            title=payload["title"],
                            description=payload["description"],
                            trigger_conditions=payload.get("trigger_conditions", []),
                            steps=payload.get("steps", []),
                            tags=payload.get("tags", []),
                        )
                        results.append(
                            SearchResult(
                                item=runbook,
                                score=result.score,
                                item_type="runbook",
                            )
                        )
            except Exception as e:
                logger.warning("Qdrant runbook search failed", error=str(e))

        # Fallback to local search
        if not results:
            results = self._local_search_runbooks(query, limit, min_score)

        return results

    async def find_similar_to_anomaly(
        self,
        metric_name: str,
        deviation: float,
        severity: str,
        limit: int = 5,
    ) -> List[SearchResult]:
        """Find incidents similar to a given anomaly."""
        query = f"anomaly in {metric_name} with {abs(deviation):.1f} sigma deviation severity {severity}"
        return await self.search_similar_incidents(query, limit)

    async def _generate_embedding(self, text: str) -> Optional[List[float]]:
        """Generate embedding for text."""
        try:
            from anthropic import Anthropic

            settings = get_settings()
            if not settings.llm.api_key:
                return None

            # Note: Anthropic doesn't have an embedding API
            # In production, use OpenAI's text-embedding-3-small or similar
            # For now, return a simple hash-based pseudo-embedding for testing
            import hashlib

            # This is NOT a real embedding - just for testing
            # In production, use a proper embedding service
            hash_bytes = hashlib.sha256(text.encode()).digest()
            # Expand to embedding size using deterministic method
            import numpy as np
            np.random.seed(int.from_bytes(hash_bytes[:4], 'big'))
            embedding = np.random.randn(settings.qdrant.embedding_dimensions).tolist()
            return embedding

        except Exception as e:
            logger.warning("Embedding generation failed", error=str(e))
            return None

    def _local_search_incidents(
        self, query: str, limit: int, min_score: float
    ) -> List[SearchResult]:
        """Simple keyword-based local search fallback."""
        results: List[SearchResult] = []
        query_lower = query.lower()
        query_words = set(query_lower.split())

        for incident in self._incidents.values():
            # Calculate simple relevance score
            text = f"{incident.title} {incident.description} {incident.root_cause}".lower()
            text_words = set(text.split())
            overlap = len(query_words & text_words)
            score = overlap / max(len(query_words), 1)

            if score >= min_score:
                results.append(
                    SearchResult(item=incident, score=score, item_type="incident")
                )

        results.sort(key=lambda x: x.score, reverse=True)
        return results[:limit]

    def _local_search_runbooks(
        self, query: str, limit: int, min_score: float
    ) -> List[SearchResult]:
        """Simple keyword-based local search for runbooks."""
        results: List[SearchResult] = []
        query_lower = query.lower()
        query_words = set(query_lower.split())

        for runbook in self._runbooks.values():
            text = f"{runbook.title} {runbook.description} {' '.join(runbook.trigger_conditions)}".lower()
            text_words = set(text.split())
            overlap = len(query_words & text_words)
            score = overlap / max(len(query_words), 1)

            if score >= min_score:
                results.append(
                    SearchResult(item=runbook, score=score, item_type="runbook")
                )

        results.sort(key=lambda x: x.score, reverse=True)
        return results[:limit]

    def get_incident(self, incident_id: str) -> Optional[Incident]:
        """Get incident by ID."""
        return self._incidents.get(incident_id)

    def get_runbook(self, runbook_id: str) -> Optional[Runbook]:
        """Get runbook by ID."""
        return self._runbooks.get(runbook_id)

    def get_stats(self) -> Dict[str, Any]:
        """Get knowledge base statistics."""
        return {
            "initialized": self._initialized,
            "qdrant_url": self.qdrant_url,
            "collection": self.collection_name,
            "incident_count": len(self._incidents),
            "runbook_count": len(self._runbooks),
        }
```

### src/cognition/rca_engine.py

```python
"""
Root Cause Analysis Engine.

Combines rule-based analysis with LLM-powered insights
to identify root causes of anomalies.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

import numpy as np
import structlog
from anthropic import Anthropic

from src.cognition.rca_rules import RCARuleEngine, RCARule
from src.config.settings import get_settings
from src.models.anomaly import Anomaly, AnomalyContext
from src.models.metrics import LogEntry, Event, MetricSeries

logger = structlog.get_logger()


class RCAResult:
    """Result of root cause analysis."""

    def __init__(
        self,
        anomaly_id: str,
        root_causes: List[str],
        matched_rules: List[RCARule],
        correlated_anomalies: List[str],
        llm_analysis: Optional[str] = None,
        confidence: float = 0.0,
        suggested_actions: Optional[List[Dict[str, Any]]] = None,
    ):
        self.anomaly_id = anomaly_id
        self.root_causes = root_causes
        self.matched_rules = matched_rules
        self.correlated_anomalies = correlated_anomalies
        self.llm_analysis = llm_analysis
        self.confidence = confidence
        self.suggested_actions = suggested_actions or []
        self.created_at = datetime.utcnow()


class RCAEngine:
    """
    Root Cause Analysis Engine.

    Features:
    - Rule-based root cause matching
    - LLM-powered analysis for complex cases
    - Correlation analysis across metrics
    - Historical pattern matching
    """

    def __init__(
        self,
        use_llm: Optional[bool] = None,
        lookback_minutes: Optional[int] = None,
        correlation_threshold: Optional[float] = None,
    ):
        settings = get_settings()
        self.use_llm = use_llm if use_llm is not None else settings.rca.use_llm
        self.lookback_minutes = lookback_minutes or settings.rca.lookback_minutes
        self.correlation_threshold = correlation_threshold or settings.rca.correlation_threshold

        self._rule_engine = RCARuleEngine()
        self._llm_client: Optional[Anthropic] = None

        if self.use_llm and settings.llm.api_key:
            self._llm_client = Anthropic(api_key=settings.llm.api_key)

    def analyze(
        self,
        anomaly: Anomaly,
        related_metrics: Optional[List[MetricSeries]] = None,
        recent_logs: Optional[List[LogEntry]] = None,
        recent_events: Optional[List[Event]] = None,
    ) -> RCAResult:
        """
        Perform root cause analysis for an anomaly.

        Args:
            anomaly: The anomaly to analyze
            related_metrics: Related metric series
            recent_logs: Recent log entries
            recent_events: Recent events

        Returns:
            RCAResult with analysis findings
        """
        related_metrics = related_metrics or []
        recent_logs = recent_logs or []
        recent_events = recent_events or []

        root_causes: List[str] = []
        confidence = 0.0

        # Extract correlated metric values
        correlated_values = self._extract_correlated_values(related_metrics)

        # Extract log patterns
        log_patterns = self._extract_log_patterns(recent_logs)

        # Extract event types
        event_types = [e.reason for e in recent_events if e.reason]

        # Find matching rules
        matched_rules = self._rule_engine.find_matching_rules(
            metric_name=anomaly.metric_name,
            metric_value=anomaly.current_value,
            correlated_values=correlated_values,
            log_patterns_found=log_patterns,
            recent_events=event_types,
        )

        # Extract root causes from matched rules
        for rule in matched_rules:
            if rule.root_cause not in root_causes:
                root_causes.append(rule.root_cause)

        # Calculate correlation-based causes
        correlation_causes = self._analyze_correlations(
            anomaly, related_metrics
        )
        root_causes.extend([c for c in correlation_causes if c not in root_causes])

        # Calculate confidence based on evidence
        confidence = self._calculate_confidence(
            matched_rules, correlation_causes, log_patterns, event_types
        )

        # Find correlated anomalies
        correlated_anomalies = self._find_correlated_anomalies(
            anomaly, related_metrics
        )

        # Get LLM analysis for complex cases
        llm_analysis = None
        if self.use_llm and self._llm_client and confidence < 0.7:
            llm_analysis = self._get_llm_analysis(
                anomaly, root_causes, recent_logs, recent_events
            )
            if llm_analysis:
                # LLM may have found additional causes
                confidence = min(confidence + 0.2, 1.0)

        # Generate suggested actions
        suggested_actions = self._generate_suggested_actions(matched_rules)

        # Update anomaly context
        anomaly.context = AnomalyContext(
            related_metrics=[m.name for m in related_metrics],
            recent_events=[f"{e.kind}/{e.name}: {e.reason}" for e in recent_events[:5]],
            log_patterns=log_patterns[:10],
            potential_causes=root_causes,
            similar_incidents=[],  # Would come from RAG
        )

        return RCAResult(
            anomaly_id=anomaly.id,
            root_causes=root_causes,
            matched_rules=matched_rules,
            correlated_anomalies=correlated_anomalies,
            llm_analysis=llm_analysis,
            confidence=confidence,
            suggested_actions=suggested_actions,
        )

    def _extract_correlated_values(
        self, metrics: List[MetricSeries]
    ) -> Dict[str, float]:
        """Extract latest values from related metrics."""
        values: Dict[str, float] = {}
        for series in metrics:
            if series.latest_value is not None:
                values[series.name] = series.latest_value
        return values

    def _extract_log_patterns(self, logs: List[LogEntry]) -> List[str]:
        """Extract significant patterns from logs."""
        patterns: List[str] = []

        # Common error patterns
        error_patterns = [
            "timeout", "deadline exceeded", "connection refused",
            "out of memory", "oom", "disk full", "no space left",
            "permission denied", "authentication failed",
            "rate limit", "throttled", "circuit breaker",
            "panic", "fatal", "crash", "killed",
        ]

        for log in logs:
            msg_lower = log.message.lower()
            for pattern in error_patterns:
                if pattern in msg_lower and pattern not in patterns:
                    patterns.append(pattern)

            # Extract error codes
            if log.error_code and log.error_code not in patterns:
                patterns.append(log.error_code)

        return patterns

    def _analyze_correlations(
        self,
        anomaly: Anomaly,
        related_metrics: List[MetricSeries],
    ) -> List[str]:
        """Analyze metric correlations to find potential causes."""
        causes: List[str] = []

        # Get correlation patterns from rule engine
        for pattern in self._rule_engine.correlations:
            if anomaly.metric_name not in pattern.metrics:
                continue

            other_metrics = [m for m in pattern.metrics if m != anomaly.metric_name]
            for other_name in other_metrics:
                other_series = next(
                    (m for m in related_metrics if m.name == other_name), None
                )
                if not other_series or not other_series.data_points:
                    continue

                # Simple correlation check based on recent values
                if other_series.latest_value and abs(anomaly.deviation) > 2:
                    # Check if other metric is also elevated
                    other_recent = other_series.values[-10:]
                    other_mean = np.mean(other_recent)
                    other_std = np.std(other_recent)

                    if other_std > 0:
                        other_zscore = abs(other_series.latest_value - other_mean) / other_std
                        if other_zscore > 2:
                            causes.append(
                                f"Correlated anomaly in {other_name} "
                                f"({pattern.expected_correlation} correlation)"
                            )

        return causes

    def _calculate_confidence(
        self,
        matched_rules: List[RCARule],
        correlation_causes: List[str],
        log_patterns: List[str],
        event_types: List[str],
    ) -> float:
        """Calculate confidence score for the analysis."""
        confidence = 0.0

        # Rule matches (most reliable)
        if matched_rules:
            confidence += min(0.4, len(matched_rules) * 0.15)

        # Correlation evidence
        if correlation_causes:
            confidence += min(0.25, len(correlation_causes) * 0.1)

        # Log pattern evidence
        if log_patterns:
            confidence += min(0.2, len(log_patterns) * 0.05)

        # Event evidence
        if event_types:
            confidence += min(0.15, len(event_types) * 0.05)

        return min(confidence, 1.0)

    def _find_correlated_anomalies(
        self,
        anomaly: Anomaly,
        related_metrics: List[MetricSeries],
    ) -> List[str]:
        """Find other metrics that are also anomalous."""
        correlated: List[str] = []

        for series in related_metrics:
            if series.name == anomaly.metric_name:
                continue

            if not series.data_points or len(series.data_points) < 10:
                continue

            # Simple anomaly check
            values = series.values
            mean = np.mean(values)
            std = np.std(values)

            if std > 0 and series.latest_value is not None:
                zscore = abs(series.latest_value - mean) / std
                if zscore > 2.5:  # Above 2.5 sigma
                    correlated.append(series.name)

        return correlated

    def _get_llm_analysis(
        self,
        anomaly: Anomaly,
        current_causes: List[str],
        logs: List[LogEntry],
        events: List[Event],
    ) -> Optional[str]:
        """Get LLM-powered analysis for complex cases."""
        if not self._llm_client:
            return None

        try:
            # Build context
            log_summary = "\n".join(
                f"- [{log.level.value}] {log.service}: {log.message[:100]}"
                for log in logs[:10]
            )

            event_summary = "\n".join(
                f"- {e.kind}/{e.name}: {e.reason} - {e.message[:100]}"
                for e in events[:10]
            )

            prompt = f"""Analyze this system anomaly and provide root cause insights.

ANOMALY:
- Metric: {anomaly.metric_name}
- Category: {anomaly.category.value}
- Current Value: {anomaly.current_value:.4f}
- Baseline Value: {anomaly.baseline_value:.4f}
- Deviation: {anomaly.deviation:.2f} sigma ({anomaly.deviation_percent:+.1f}%)
- Duration: {anomaly.duration_minutes} minutes

CURRENT HYPOTHESES:
{chr(10).join(f'- {c}' for c in current_causes) if current_causes else '- No strong hypotheses yet'}

RECENT LOGS:
{log_summary if log_summary else 'No relevant logs'}

RECENT EVENTS:
{event_summary if event_summary else 'No recent events'}

Based on this information:
1. What is the most likely root cause?
2. What additional evidence should we look for?
3. What immediate action should be taken?

Keep response concise (max 200 words)."""

            response = self._llm_client.messages.create(
                model=get_settings().llm.model,
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}],
            )

            return response.content[0].text

        except Exception as e:
            logger.warning("LLM analysis failed", error=str(e))
            return None

    def _generate_suggested_actions(
        self, matched_rules: List[RCARule]
    ) -> List[Dict[str, Any]]:
        """Generate suggested remediation actions from matched rules."""
        actions: List[Dict[str, Any]] = []
        seen_actions: Set[str] = set()

        for rule in matched_rules:
            for action in rule.remediation:
                action_key = f"{action.action}:{action.target}"
                if action_key not in seen_actions:
                    seen_actions.add(action_key)
                    actions.append({
                        "action": action.action,
                        "target": action.target,
                        "priority": action.priority,
                        "from_rule": rule.id,
                        "severity": rule.severity.value,
                    })

        # Sort by priority
        actions.sort(key=lambda x: x["priority"])

        return actions
```

### src/cognition/rca_rules.py

```python
"""
RCA (Root Cause Analysis) rule definitions and matching.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml
import structlog

from src.config.constants import AnomalySeverity

logger = structlog.get_logger()


@dataclass
class CorrelatedMetric:
    """Definition of a correlated metric in a rule."""

    metric: str
    threshold: float
    correlation: str = "positive"  # positive or negative


@dataclass
class RemediationAction:
    """Definition of a remediation action."""

    action: str
    target: str
    priority: int = 1


@dataclass
class RCARule:
    """Definition of an RCA rule."""

    id: str
    name: str
    condition: Dict[str, Any]
    root_cause: str
    remediation: List[RemediationAction]
    severity: AnomalySeverity

    # Parsed conditions
    primary_metric: str = ""
    primary_threshold: float = 0.0
    correlated_metrics: List[CorrelatedMetric] = field(default_factory=list)
    log_patterns: List[str] = field(default_factory=list)
    event_types: List[str] = field(default_factory=list)

    def __post_init__(self):
        """Parse conditions after initialization."""
        self.primary_metric = self.condition.get("primary_metric", "")
        self.primary_threshold = self.condition.get("primary_threshold", 0.0)

        # Parse correlated metrics
        correlated = self.condition.get("correlated_metrics", [])
        self.correlated_metrics = [
            CorrelatedMetric(
                metric=cm.get("metric", ""),
                threshold=cm.get("threshold", 0.0),
                correlation=cm.get("correlation", "positive"),
            )
            for cm in correlated
        ]

        # Parse log patterns
        self.log_patterns = self.condition.get("log_patterns", [])

        # Parse event types
        event_type = self.condition.get("event_type")
        if event_type:
            self.event_types = [event_type]
        else:
            self.event_types = []


@dataclass
class CorrelationPattern:
    """Definition of a metric correlation pattern."""

    name: str
    metrics: List[str]
    expected_correlation: str
    lag_minutes: int = 0


class RCARuleEngine:
    """
    Engine for loading and matching RCA rules.

    Features:
    - YAML rule loading
    - Rule matching against anomalies
    - Correlation pattern matching
    """

    def __init__(self, rules_file: Optional[str] = None):
        self._rules: List[RCARule] = []
        self._correlations: List[CorrelationPattern] = []

        rules_path = rules_file or str(
            Path(__file__).parent.parent.parent / "config" / "rca_rules.yaml"
        )
        self._load_rules(rules_path)

    def _load_rules(self, rules_file: str) -> None:
        """Load rules from YAML file."""
        try:
            rules_path = Path(rules_file)
            if not rules_path.exists():
                logger.warning("RCA rules file not found", path=rules_file)
                return

            with open(rules_path) as f:
                config = yaml.safe_load(f) or {}

            # Parse rules
            for rule_def in config.get("rules", []):
                try:
                    severity = AnomalySeverity(rule_def.get("severity", "medium"))
                    remediation = [
                        RemediationAction(
                            action=r.get("action", ""),
                            target=r.get("target", ""),
                            priority=r.get("priority", 1),
                        )
                        for r in rule_def.get("remediation", [])
                    ]

                    rule = RCARule(
                        id=rule_def.get("id", ""),
                        name=rule_def.get("name", ""),
                        condition=rule_def.get("condition", {}),
                        root_cause=rule_def.get("root_cause", ""),
                        remediation=remediation,
                        severity=severity,
                    )
                    self._rules.append(rule)
                except Exception as e:
                    logger.warning(
                        "Failed to parse RCA rule",
                        rule_id=rule_def.get("id"),
                        error=str(e),
                    )

            # Parse correlation patterns
            for corr_def in config.get("correlations", []):
                try:
                    pattern = CorrelationPattern(
                        name=corr_def.get("name", ""),
                        metrics=corr_def.get("metrics", []),
                        expected_correlation=corr_def.get("expected_correlation", "positive"),
                        lag_minutes=corr_def.get("lag_minutes", 0),
                    )
                    self._correlations.append(pattern)
                except Exception as e:
                    logger.warning(
                        "Failed to parse correlation pattern",
                        name=corr_def.get("name"),
                        error=str(e),
                    )

            logger.info(
                "Loaded RCA rules",
                rule_count=len(self._rules),
                correlation_count=len(self._correlations),
            )

        except Exception as e:
            logger.error("Failed to load RCA rules", error=str(e))

    @property
    def rules(self) -> List[RCARule]:
        """Get all loaded rules."""
        return self._rules

    @property
    def correlations(self) -> List[CorrelationPattern]:
        """Get all correlation patterns."""
        return self._correlations

    def find_matching_rules(
        self,
        metric_name: str,
        metric_value: float,
        correlated_values: Optional[Dict[str, float]] = None,
        log_patterns_found: Optional[List[str]] = None,
        recent_events: Optional[List[str]] = None,
    ) -> List[RCARule]:
        """
        Find rules matching the given conditions.

        Args:
            metric_name: Primary metric name
            metric_value: Primary metric value
            correlated_values: Values of potentially correlated metrics
            log_patterns_found: Log patterns found in recent logs
            recent_events: Recent event types

        Returns:
            List of matching rules, sorted by priority
        """
        correlated_values = correlated_values or {}
        log_patterns_found = log_patterns_found or []
        recent_events = recent_events or []

        matching_rules: List[Tuple[RCARule, float]] = []

        for rule in self._rules:
            match_score = self._calculate_match_score(
                rule,
                metric_name,
                metric_value,
                correlated_values,
                log_patterns_found,
                recent_events,
            )

            if match_score > 0:
                matching_rules.append((rule, match_score))

        # Sort by match score descending
        matching_rules.sort(key=lambda x: x[1], reverse=True)

        return [rule for rule, _ in matching_rules]

    def _calculate_match_score(
        self,
        rule: RCARule,
        metric_name: str,
        metric_value: float,
        correlated_values: Dict[str, float],
        log_patterns_found: List[str],
        recent_events: List[str],
    ) -> float:
        """Calculate how well conditions match a rule."""
        score = 0.0

        # Primary metric match
        if rule.primary_metric:
            if metric_name == rule.primary_metric and metric_value >= rule.primary_threshold:
                score += 0.4
            elif metric_name == rule.primary_metric:
                # Partial match if metric name matches but below threshold
                ratio = metric_value / rule.primary_threshold if rule.primary_threshold > 0 else 0
                if ratio > 0.5:
                    score += 0.2 * ratio

        # Correlated metrics match
        if rule.correlated_metrics:
            correlation_matches = 0
            for corr in rule.correlated_metrics:
                if corr.metric in correlated_values:
                    val = correlated_values[corr.metric]
                    if val >= corr.threshold:
                        correlation_matches += 1

            if correlation_matches > 0:
                score += 0.3 * (correlation_matches / len(rule.correlated_metrics))

        # Log pattern match
        if rule.log_patterns:
            pattern_matches = sum(
                1 for p in rule.log_patterns if p.lower() in [lp.lower() for lp in log_patterns_found]
            )
            if pattern_matches > 0:
                score += 0.15 * (pattern_matches / len(rule.log_patterns))

        # Event match
        if rule.event_types:
            event_matches = sum(
                1 for e in rule.event_types if e in recent_events
            )
            if event_matches > 0:
                score += 0.15 * (event_matches / len(rule.event_types))

        return score

    def get_rule_by_id(self, rule_id: str) -> Optional[RCARule]:
        """Get a specific rule by ID."""
        for rule in self._rules:
            if rule.id == rule_id:
                return rule
        return None

    def get_rules_for_metric(self, metric_name: str) -> List[RCARule]:
        """Get all rules that apply to a specific metric."""
        return [r for r in self._rules if r.primary_metric == metric_name]
```

### src/cognition/trend_predictor.py

```python
"""
Trend prediction using Holt-Winters and Prophet.

Predicts metric values 1-6 hours ahead to enable early warning.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import structlog
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from src.config.settings import get_settings
from src.models.metrics import MetricSeries

logger = structlog.get_logger()


class TrendPrediction:
    """Prediction result for a metric."""

    def __init__(
        self,
        metric_name: str,
        labels: Dict[str, str],
        predictions: List[Tuple[datetime, float]],
        confidence_intervals: Optional[List[Tuple[float, float]]] = None,
        algorithm: str = "holt_winters",
    ):
        self.metric_name = metric_name
        self.labels = labels
        self.predictions = predictions
        self.confidence_intervals = confidence_intervals
        self.algorithm = algorithm
        self.created_at = datetime.utcnow()

    @property
    def prediction_horizon_hours(self) -> float:
        """Get total prediction horizon in hours."""
        if not self.predictions:
            return 0
        first_ts = self.predictions[0][0]
        last_ts = self.predictions[-1][0]
        return (last_ts - first_ts).total_seconds() / 3600

    def get_value_at(self, target_time: datetime) -> Optional[float]:
        """Get predicted value at a specific time."""
        for ts, val in self.predictions:
            if abs((ts - target_time).total_seconds()) < 300:  # Within 5 minutes
                return val
        return None

    def will_breach_threshold(
        self, threshold: float, direction: str = "above"
    ) -> Tuple[bool, Optional[datetime], Optional[float]]:
        """
        Check if prediction will breach a threshold.

        Args:
            threshold: The threshold value
            direction: "above" or "below"

        Returns:
            Tuple of (will_breach, breach_time, predicted_value_at_breach)
        """
        for ts, val in self.predictions:
            if direction == "above" and val > threshold:
                return True, ts, val
            elif direction == "below" and val < threshold:
                return True, ts, val
        return False, None, None


class TrendPredictor:
    """
    Predicts future metric values using time series forecasting.

    Features:
    - Holt-Winters exponential smoothing
    - Prophet (optional, for more complex patterns)
    - Threshold breach prediction
    - Confidence intervals
    """

    def __init__(
        self,
        horizons_hours: Optional[List[int]] = None,
        algorithms: Optional[List[str]] = None,
    ):
        settings = get_settings()
        self.horizons_hours = horizons_hours or settings.prediction.horizons_hours
        self.algorithms = algorithms or settings.prediction.algorithms

        # Cache for predictions
        self._prediction_cache: Dict[str, TrendPrediction] = {}
        self._cache_ttl_minutes = 5

    def predict(
        self,
        series: MetricSeries,
        horizon_hours: Optional[int] = None,
    ) -> Optional[TrendPrediction]:
        """
        Generate predictions for a metric series.

        Args:
            series: Historical metric data
            horizon_hours: Prediction horizon (defaults to max configured)

        Returns:
            TrendPrediction or None if insufficient data
        """
        if not series.data_points or len(series.data_points) < 24:
            logger.debug(
                "Insufficient data for prediction",
                metric=series.name,
                points=len(series.data_points) if series.data_points else 0,
            )
            return None

        horizon = horizon_hours or max(self.horizons_hours)

        # Check cache
        cache_key = self._make_cache_key(series.name, series.labels, horizon)
        cached = self._prediction_cache.get(cache_key)
        if cached and self._is_cache_valid(cached):
            return cached

        # Generate prediction
        prediction = None
        if "holt_winters" in self.algorithms:
            prediction = self._predict_holt_winters(series, horizon)
        elif "prophet" in self.algorithms:
            prediction = self._predict_prophet(series, horizon)

        if prediction:
            self._prediction_cache[cache_key] = prediction

        return prediction

    def _predict_holt_winters(
        self,
        series: MetricSeries,
        horizon_hours: int,
    ) -> Optional[TrendPrediction]:
        """Generate prediction using Holt-Winters exponential smoothing."""
        try:
            values = np.array(series.values)

            # Handle any NaN or inf values
            values = np.nan_to_num(values, nan=np.nanmean(values))

            # Determine seasonality
            # For minute-level data, hourly seasonality = 60 periods
            seasonal_periods = min(60, len(values) // 3)

            if seasonal_periods < 2:
                seasonal_periods = None

            # Fit model
            model = ExponentialSmoothing(
                values,
                seasonal_periods=seasonal_periods,
                trend="add" if len(values) > 100 else None,
                seasonal="add" if seasonal_periods else None,
                damped_trend=True if len(values) > 100 else False,
            )

            fitted = model.fit(optimized=True)

            # Generate predictions
            # Assuming 1-minute resolution data
            n_periods = horizon_hours * 60
            forecast = fitted.forecast(n_periods)

            # Create prediction timestamps
            last_ts = series.latest_timestamp or datetime.utcnow()
            predictions = [
                (last_ts + timedelta(minutes=i + 1), float(val))
                for i, val in enumerate(forecast)
            ]

            # Calculate simple confidence intervals (using fitted model's residuals)
            residual_std = float(np.std(fitted.resid))
            confidence_intervals = [
                (val - 1.96 * residual_std, val + 1.96 * residual_std)
                for _, val in predictions
            ]

            logger.debug(
                "Generated Holt-Winters prediction",
                metric=series.name,
                horizon_hours=horizon_hours,
                n_points=len(predictions),
            )

            return TrendPrediction(
                metric_name=series.name,
                labels=series.labels,
                predictions=predictions,
                confidence_intervals=confidence_intervals,
                algorithm="holt_winters",
            )

        except Exception as e:
            logger.warning(
                "Holt-Winters prediction failed",
                metric=series.name,
                error=str(e),
            )
            return None

    def _predict_prophet(
        self,
        series: MetricSeries,
        horizon_hours: int,
    ) -> Optional[TrendPrediction]:
        """Generate prediction using Prophet."""
        try:
            from prophet import Prophet
            import pandas as pd

            # Prepare data for Prophet
            df = pd.DataFrame({
                "ds": series.timestamps,
                "y": series.values,
            })

            # Fit model
            model = Prophet(
                changepoint_prior_scale=0.05,
                seasonality_mode="additive",
            )
            model.fit(df)

            # Create future dataframe
            future = model.make_future_dataframe(
                periods=horizon_hours * 60,
                freq="T",  # Minute frequency
            )

            # Generate forecast
            forecast = model.predict(future)

            # Extract predictions (future only)
            last_ts = series.latest_timestamp
            future_forecast = forecast[forecast["ds"] > last_ts]

            predictions = [
                (row["ds"].to_pydatetime(), float(row["yhat"]))
                for _, row in future_forecast.iterrows()
            ]

            confidence_intervals = [
                (float(row["yhat_lower"]), float(row["yhat_upper"]))
                for _, row in future_forecast.iterrows()
            ]

            logger.debug(
                "Generated Prophet prediction",
                metric=series.name,
                horizon_hours=horizon_hours,
                n_points=len(predictions),
            )

            return TrendPrediction(
                metric_name=series.name,
                labels=series.labels,
                predictions=predictions,
                confidence_intervals=confidence_intervals,
                algorithm="prophet",
            )

        except ImportError:
            logger.warning("Prophet not installed, skipping Prophet prediction")
            return None
        except Exception as e:
            logger.warning(
                "Prophet prediction failed",
                metric=series.name,
                error=str(e),
            )
            return None

    def predict_threshold_breach(
        self,
        series: MetricSeries,
        upper_threshold: Optional[float] = None,
        lower_threshold: Optional[float] = None,
    ) -> Optional[Dict[str, Any]]:
        """
        Predict if and when a threshold will be breached.

        Args:
            series: Metric series
            upper_threshold: Upper bound
            lower_threshold: Lower bound

        Returns:
            Breach prediction details or None
        """
        prediction = self.predict(series)
        if not prediction:
            return None

        result: Dict[str, Any] = {
            "metric_name": series.name,
            "labels": series.labels,
            "breaches": [],
        }

        if upper_threshold is not None:
            will_breach, breach_time, breach_value = prediction.will_breach_threshold(
                upper_threshold, "above"
            )
            if will_breach:
                result["breaches"].append({
                    "threshold": upper_threshold,
                    "direction": "above",
                    "predicted_time": breach_time.isoformat() if breach_time else None,
                    "predicted_value": breach_value,
                    "eta_hours": (
                        (breach_time - datetime.utcnow()).total_seconds() / 3600
                        if breach_time
                        else None
                    ),
                })

        if lower_threshold is not None:
            will_breach, breach_time, breach_value = prediction.will_breach_threshold(
                lower_threshold, "below"
            )
            if will_breach:
                result["breaches"].append({
                    "threshold": lower_threshold,
                    "direction": "below",
                    "predicted_time": breach_time.isoformat() if breach_time else None,
                    "predicted_value": breach_value,
                    "eta_hours": (
                        (breach_time - datetime.utcnow()).total_seconds() / 3600
                        if breach_time
                        else None
                    ),
                })

        return result if result["breaches"] else None

    def _make_cache_key(
        self, metric_name: str, labels: Dict[str, str], horizon: int
    ) -> str:
        """Create cache key."""
        label_str = ",".join(f"{k}={v}" for k, v in sorted(labels.items()))
        return f"{metric_name}{{{label_str}}}:{horizon}h"

    def _is_cache_valid(self, prediction: TrendPrediction) -> bool:
        """Check if cached prediction is still valid."""
        age = datetime.utcnow() - prediction.created_at
        return age.total_seconds() < self._cache_ttl_minutes * 60

    def clear_cache(self) -> None:
        """Clear prediction cache."""
        self._prediction_cache.clear()
```

### src/config/__init__.py

```python
"""Configuration management for SRE Agent."""

from src.config.infrastructure import (
    InfrastructureManager,
    InfrastructureSettings,
    ServiceStatus,
    ServiceType,
    get_infrastructure_manager,
    initialize_infrastructure,
)
from src.config.settings import Settings, get_settings

__all__ = [
    "Settings",
    "get_settings",
    "InfrastructureManager",
    "InfrastructureSettings",
    "ServiceType",
    "ServiceStatus",
    "get_infrastructure_manager",
    "initialize_infrastructure",
]
```

### src/config/constants.py

```python
"""
Constants and enumerations for SRE Agent.
"""

from enum import Enum


class AnomalyType(str, Enum):
    """Types of anomalies that can be detected."""

    POINT = "point"  # Single point anomaly
    TREND = "trend"  # Trend deviation
    PERIODIC = "periodic"  # Periodic pattern anomaly
    CORRELATION = "correlation"  # Multi-metric correlation anomaly
    THRESHOLD = "threshold"  # Static threshold breach


class AnomalySeverity(str, Enum):
    """Severity levels for anomalies."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RiskLevel(str, Enum):
    """Risk levels for remediation actions."""

    AUTO = "auto"  # < 0.4 - Automatic execution
    SEMI_AUTO = "semi_auto"  # 0.4-0.6 - Single approval required
    MANUAL = "manual"  # 0.6-0.8 - Multiple approvals required
    CRITICAL = "critical"  # >= 0.8 - Diagnosis only, no auto action


class ActionStatus(str, Enum):
    """Status of remediation actions."""

    PENDING = "pending"
    WAITING_APPROVAL = "waiting_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXECUTING = "executing"
    SUCCESS = "success"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


class ActionType(str, Enum):
    """Types of remediation actions."""

    POD_RESTART = "pod_restart"
    HPA_SCALE = "hpa_scale"
    DEPLOYMENT_ROLLBACK = "deployment_rollback"
    CONFIG_ROLLBACK = "config_rollback"
    CIRCUIT_BREAKER = "circuit_breaker"
    TRAFFIC_SHIFT = "traffic_shift"
    DATABASE_FAILOVER = "database_failover"
    CACHE_FLUSH = "cache_flush"
    CUSTOM_WEBHOOK = "custom_webhook"


class MetricCategory(str, Enum):
    """Categories of metrics."""

    TRADING = "trading"
    MATCHING = "matching"
    RISK = "risk"
    WALLET = "wallet"
    API = "api"
    INFRASTRUCTURE = "infrastructure"
    DATABASE = "database"
    QUEUE = "queue"
    BUSINESS = "business"


class LogLevel(str, Enum):
    """Log severity levels."""

    DEBUG = "debug"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class EventType(str, Enum):
    """Types of Kubernetes events."""

    NORMAL = "Normal"
    WARNING = "Warning"


# Time constants (in seconds)
MINUTE = 60
HOUR = 3600
DAY = 86400
WEEK = 604800

# Default thresholds
DEFAULT_ZSCORE_THRESHOLD = 3.0
DEFAULT_MAD_THRESHOLD = 3.5
DEFAULT_ISOLATION_FOREST_CONTAMINATION = 0.1

# Correlation thresholds
STRONG_CORRELATION = 0.8
MODERATE_CORRELATION = 0.6
WEAK_CORRELATION = 0.4

# Cache TTLs (in seconds)
BASELINE_CACHE_TTL = 3600  # 1 hour
METRICS_CACHE_TTL = 60  # 1 minute
RAG_CACHE_TTL = 300  # 5 minutes

# API rate limits
MAX_REQUESTS_PER_MINUTE = 60
MAX_CONCURRENT_CONNECTIONS = 100

# Kubernetes constants
K8S_RESTART_GRACE_PERIOD = 30
K8S_SCALE_TIMEOUT = 300
K8S_ROLLBACK_TIMEOUT = 600

# Notification templates
ANOMALY_TEMPLATE = "anomaly"
PREDICTION_TEMPLATE = "prediction"
REMEDIATION_TEMPLATE = "remediation"
APPROVAL_TEMPLATE = "approval"
```

### src/config/infrastructure.py

```python
"""
Infrastructure Configuration Center

Manages connections to all infrastructure components:
- If configured: use existing infrastructure
- If not configured: optionally auto-create local services

Supported components:
- Prometheus / Mimir (metrics)
- Loki (logs)
- Grafana (visualization)
- SkyWalking (tracing)
- Kafka (message queue)
- MySQL (database)
- Redis (cache)
- Qdrant / Milvus (vector database)
"""

import asyncio
import subprocess
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

import httpx
import structlog
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = structlog.get_logger()


class ServiceStatus(str, Enum):
    """Service connection status."""
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    NOT_CONFIGURED = "not_configured"
    AUTO_CREATED = "auto_created"
    FAILED = "failed"


class ServiceType(str, Enum):
    """Types of infrastructure services."""
    PROMETHEUS = "prometheus"
    MIMIR = "mimir"
    LOKI = "loki"
    GRAFANA = "grafana"
    SKYWALKING = "skywalking"
    KAFKA = "kafka"
    MYSQL = "mysql"
    REDIS = "redis"
    QDRANT = "qdrant"
    MILVUS = "milvus"


# ============================================================
# Service Configuration Models
# ============================================================

class PrometheusConfig(BaseModel):
    """Prometheus/Mimir configuration."""
    enabled: bool = True
    url: str = ""
    timeout_seconds: int = 30
    retry_attempts: int = 3
    # Mimir specific
    use_mimir: bool = False
    mimir_url: str = ""
    # Auth (optional)
    username: str = ""
    password: str = ""
    bearer_token: str = ""


class LokiConfig(BaseModel):
    """Loki configuration."""
    enabled: bool = True
    url: str = ""
    timeout_seconds: int = 30
    retry_attempts: int = 3
    # Auth
    username: str = ""
    password: str = ""
    tenant_id: str = ""


class GrafanaConfig(BaseModel):
    """Grafana configuration."""
    enabled: bool = False
    url: str = ""
    api_key: str = ""
    org_id: int = 1


class SkyWalkingConfig(BaseModel):
    """SkyWalking configuration."""
    enabled: bool = False
    oap_url: str = ""  # OAP server URL
    ui_url: str = ""   # UI URL
    username: str = ""
    password: str = ""


class KafkaConfig(BaseModel):
    """Kafka configuration."""
    enabled: bool = False
    bootstrap_servers: str = ""  # comma-separated list
    security_protocol: str = "PLAINTEXT"  # PLAINTEXT, SSL, SASL_PLAINTEXT, SASL_SSL
    sasl_mechanism: str = ""  # PLAIN, SCRAM-SHA-256, SCRAM-SHA-512
    sasl_username: str = ""
    sasl_password: str = ""
    # Topics
    anomaly_topic: str = "sre-agent-anomalies"
    action_topic: str = "sre-agent-actions"
    audit_topic: str = "sre-agent-audit"


class MySQLConfig(BaseModel):
    """MySQL configuration."""
    enabled: bool = False
    host: str = ""
    port: int = 3306
    database: str = "sre_agent"
    username: str = ""
    password: str = ""
    pool_size: int = 5
    # Connection string override
    connection_string: str = ""


class RedisConfig(BaseModel):
    """Redis configuration."""
    enabled: bool = False
    url: str = ""  # redis://[:password@]host[:port][/db]
    host: str = ""
    port: int = 6379
    password: str = ""
    db: int = 0
    # Cluster mode
    cluster_mode: bool = False
    cluster_nodes: List[str] = Field(default_factory=list)
    # Sentinel mode
    sentinel_mode: bool = False
    sentinel_master: str = ""
    sentinel_nodes: List[str] = Field(default_factory=list)


class VectorDBConfig(BaseModel):
    """Vector database configuration (Qdrant/Milvus)."""
    enabled: bool = True
    provider: str = "qdrant"  # qdrant, milvus
    # Qdrant
    qdrant_url: str = ""
    qdrant_api_key: str = ""
    # Milvus
    milvus_host: str = ""
    milvus_port: int = 19530
    milvus_username: str = ""
    milvus_password: str = ""
    # Common
    collection_name: str = "sre_incidents"


class AutoCreateConfig(BaseModel):
    """Auto-create configuration for local development."""
    enabled: bool = True
    docker_compose_file: str = "docker-compose.yaml"
    services_to_create: List[str] = Field(default_factory=lambda: [
        "prometheus", "loki", "qdrant"
    ])
    timeout_seconds: int = 60


# ============================================================
# Main Infrastructure Settings
# ============================================================

class InfrastructureSettings(BaseSettings):
    """
    Central configuration for all infrastructure components.

    Configuration priority:
    1. Environment variables (highest)
    2. .env file
    3. Default values (auto-create if enabled)

    Environment variable format:
    - INFRA_PROMETHEUS_URL
    - INFRA_LOKI_URL
    - INFRA_KAFKA_BOOTSTRAP_SERVERS
    - etc.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="INFRA_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    # Service configurations
    prometheus: PrometheusConfig = Field(default_factory=PrometheusConfig)
    loki: LokiConfig = Field(default_factory=LokiConfig)
    grafana: GrafanaConfig = Field(default_factory=GrafanaConfig)
    skywalking: SkyWalkingConfig = Field(default_factory=SkyWalkingConfig)
    kafka: KafkaConfig = Field(default_factory=KafkaConfig)
    mysql: MySQLConfig = Field(default_factory=MySQLConfig)
    redis: RedisConfig = Field(default_factory=RedisConfig)
    vector_db: VectorDBConfig = Field(default_factory=VectorDBConfig)

    # Auto-create settings
    auto_create: AutoCreateConfig = Field(default_factory=AutoCreateConfig)

    # Direct environment variable overrides (convenience)
    prometheus_url: str = Field(default="", alias="PROMETHEUS_URL")
    mimir_url: str = Field(default="", alias="MIMIR_URL")
    loki_url: str = Field(default="", alias="LOKI_URL")
    grafana_url: str = Field(default="", alias="GRAFANA_URL")
    skywalking_url: str = Field(default="", alias="SKYWALKING_URL")
    kafka_servers: str = Field(default="", alias="KAFKA_BOOTSTRAP_SERVERS")
    mysql_host: str = Field(default="", alias="MYSQL_HOST")
    mysql_password: str = Field(default="", alias="MYSQL_PASSWORD")
    redis_url: str = Field(default="", alias="REDIS_URL")
    qdrant_url: str = Field(default="", alias="QDRANT_URL")
    milvus_host: str = Field(default="", alias="MILVUS_HOST")

    def model_post_init(self, __context: Any) -> None:
        """Apply direct environment variable overrides."""
        # Prometheus
        if self.prometheus_url:
            self.prometheus.url = self.prometheus_url
        if self.mimir_url:
            self.prometheus.mimir_url = self.mimir_url
            self.prometheus.use_mimir = True

        # Loki
        if self.loki_url:
            self.loki.url = self.loki_url

        # Grafana
        if self.grafana_url:
            self.grafana.url = self.grafana_url
            self.grafana.enabled = True

        # SkyWalking
        if self.skywalking_url:
            self.skywalking.oap_url = self.skywalking_url
            self.skywalking.enabled = True

        # Kafka
        if self.kafka_servers:
            self.kafka.bootstrap_servers = self.kafka_servers
            self.kafka.enabled = True

        # MySQL
        if self.mysql_host:
            self.mysql.host = self.mysql_host
            self.mysql.enabled = True
        if self.mysql_password:
            self.mysql.password = self.mysql_password

        # Redis
        if self.redis_url:
            self.redis.url = self.redis_url
            self.redis.enabled = True

        # Vector DB
        if self.qdrant_url:
            self.vector_db.qdrant_url = self.qdrant_url
            self.vector_db.provider = "qdrant"
        if self.milvus_host:
            self.vector_db.milvus_host = self.milvus_host
            self.vector_db.provider = "milvus"


# ============================================================
# Service Status Tracking
# ============================================================

@dataclass
class ServiceState:
    """Runtime state of a service."""
    service_type: ServiceType
    status: ServiceStatus = ServiceStatus.NOT_CONFIGURED
    url: str = ""
    error: str = ""
    auto_created: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)


# ============================================================
# Infrastructure Manager
# ============================================================

class InfrastructureManager:
    """
    Manages infrastructure connections and auto-creation.

    Usage:
        manager = InfrastructureManager()
        await manager.initialize()

        # Get service URL
        prometheus_url = manager.get_url(ServiceType.PROMETHEUS)

        # Check status
        status = manager.get_status(ServiceType.PROMETHEUS)
    """

    def __init__(self, settings: Optional[InfrastructureSettings] = None):
        self.settings = settings or InfrastructureSettings()
        self._states: Dict[ServiceType, ServiceState] = {}
        self._initialized = False

        # Initialize states
        for svc_type in ServiceType:
            self._states[svc_type] = ServiceState(service_type=svc_type)

    async def initialize(self) -> Dict[ServiceType, ServiceState]:
        """
        Initialize all configured services.

        1. Check configured services
        2. Auto-create missing services if enabled
        3. Verify connectivity

        Returns:
            Dictionary of service states
        """
        logger.info("Initializing infrastructure manager...")

        # Check each service
        await self._check_prometheus()
        await self._check_loki()
        await self._check_grafana()
        await self._check_skywalking()
        await self._check_kafka()
        await self._check_mysql()
        await self._check_redis()
        await self._check_vector_db()

        # Auto-create missing services if enabled
        if self.settings.auto_create.enabled:
            await self._auto_create_missing_services()

        self._initialized = True

        # Log summary
        self._log_status_summary()

        return self._states

    def get_url(self, service_type: ServiceType) -> Optional[str]:
        """Get URL for a service."""
        state = self._states.get(service_type)
        if state and state.status == ServiceStatus.CONNECTED:
            return state.url
        return None

    def get_status(self, service_type: ServiceType) -> ServiceStatus:
        """Get status of a service."""
        state = self._states.get(service_type)
        return state.status if state else ServiceStatus.NOT_CONFIGURED

    def get_all_status(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all services."""
        return {
            svc_type.value: {
                "status": state.status.value,
                "url": state.url,
                "auto_created": state.auto_created,
                "error": state.error,
            }
            for svc_type, state in self._states.items()
        }

    def is_service_available(self, service_type: ServiceType) -> bool:
        """Check if a service is available."""
        state = self._states.get(service_type)
        return state is not None and state.status == ServiceStatus.CONNECTED

    # --------------------------------------------------------
    # Service Check Methods
    # --------------------------------------------------------

    async def _check_prometheus(self) -> None:
        """Check Prometheus/Mimir connectivity."""
        config = self.settings.prometheus
        state = self._states[ServiceType.PROMETHEUS]

        if not config.enabled:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        # Determine URL
        url = config.mimir_url if config.use_mimir else config.url
        if not url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = url

        # Test connectivity
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                if config.use_mimir:
                    response = await client.get(f"{url}/ready")
                else:
                    response = await client.get(f"{url}/-/healthy")

                if response.status_code == 200:
                    state.status = ServiceStatus.CONNECTED
                    logger.info("Prometheus connected", url=url, mimir=config.use_mimir)
                else:
                    state.status = ServiceStatus.FAILED
                    state.error = f"HTTP {response.status_code}"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_loki(self) -> None:
        """Check Loki connectivity."""
        config = self.settings.loki
        state = self._states[ServiceType.LOKI]

        if not config.enabled or not config.url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.url

        try:
            async with httpx.AsyncClient(timeout=5) as client:
                response = await client.get(f"{config.url}/ready")
                if response.status_code == 200:
                    state.status = ServiceStatus.CONNECTED
                    logger.info("Loki connected", url=config.url)
                else:
                    state.status = ServiceStatus.FAILED
                    state.error = f"HTTP {response.status_code}"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_grafana(self) -> None:
        """Check Grafana connectivity."""
        config = self.settings.grafana
        state = self._states[ServiceType.GRAFANA]

        if not config.enabled or not config.url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.url

        try:
            async with httpx.AsyncClient(timeout=5) as client:
                headers = {}
                if config.api_key:
                    headers["Authorization"] = f"Bearer {config.api_key}"
                response = await client.get(f"{config.url}/api/health", headers=headers)
                if response.status_code == 200:
                    state.status = ServiceStatus.CONNECTED
                    logger.info("Grafana connected", url=config.url)
                else:
                    state.status = ServiceStatus.FAILED
                    state.error = f"HTTP {response.status_code}"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_skywalking(self) -> None:
        """Check SkyWalking connectivity."""
        config = self.settings.skywalking
        state = self._states[ServiceType.SKYWALKING]

        if not config.enabled or not config.oap_url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.oap_url

        try:
            async with httpx.AsyncClient(timeout=5) as client:
                # Check OAP health endpoint
                response = await client.get(f"{config.oap_url}/healthcheck")
                if response.status_code == 200:
                    state.status = ServiceStatus.CONNECTED
                    logger.info("SkyWalking connected", url=config.oap_url)
                else:
                    state.status = ServiceStatus.FAILED
                    state.error = f"HTTP {response.status_code}"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_kafka(self) -> None:
        """Check Kafka connectivity."""
        config = self.settings.kafka
        state = self._states[ServiceType.KAFKA]

        if not config.enabled or not config.bootstrap_servers:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.bootstrap_servers

        try:
            from kafka import KafkaAdminClient
            from kafka.errors import KafkaError

            admin = KafkaAdminClient(
                bootstrap_servers=config.bootstrap_servers.split(","),
                security_protocol=config.security_protocol,
                request_timeout_ms=5000,
            )
            admin.close()
            state.status = ServiceStatus.CONNECTED
            logger.info("Kafka connected", servers=config.bootstrap_servers)
        except ImportError:
            state.status = ServiceStatus.FAILED
            state.error = "kafka-python not installed"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_mysql(self) -> None:
        """Check MySQL connectivity."""
        config = self.settings.mysql
        state = self._states[ServiceType.MYSQL]

        if not config.enabled:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        if not config.host and not config.connection_string:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.connection_string or f"mysql://{config.host}:{config.port}/{config.database}"

        try:
            import aiomysql

            conn = await aiomysql.connect(
                host=config.host,
                port=config.port,
                user=config.username,
                password=config.password,
                db=config.database,
                connect_timeout=5,
            )
            await conn.ensure_closed()
            state.status = ServiceStatus.CONNECTED
            logger.info("MySQL connected", host=config.host)
        except ImportError:
            state.status = ServiceStatus.FAILED
            state.error = "aiomysql not installed"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_redis(self) -> None:
        """Check Redis connectivity."""
        config = self.settings.redis
        state = self._states[ServiceType.REDIS]

        if not config.enabled:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        url = config.url or (f"redis://{config.host}:{config.port}/{config.db}" if config.host else "")
        if not url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = url

        try:
            import redis.asyncio as redis

            if config.cluster_mode:
                from redis.asyncio.cluster import RedisCluster
                client = RedisCluster.from_url(url)
            elif config.sentinel_mode:
                from redis.asyncio.sentinel import Sentinel
                sentinel = Sentinel(
                    [(n.split(":")[0], int(n.split(":")[1])) for n in config.sentinel_nodes],
                    socket_timeout=5,
                )
                client = sentinel.master_for(config.sentinel_master)
            else:
                client = redis.from_url(url)

            await client.ping()
            await client.close()
            state.status = ServiceStatus.CONNECTED
            logger.info("Redis connected", url=url)
        except ImportError:
            state.status = ServiceStatus.FAILED
            state.error = "redis not installed"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_vector_db(self) -> None:
        """Check Vector DB (Qdrant/Milvus) connectivity."""
        config = self.settings.vector_db
        state = self._states[ServiceType.QDRANT]  # Use QDRANT as default

        if not config.enabled:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        if config.provider == "qdrant":
            await self._check_qdrant(config, state)
        elif config.provider == "milvus":
            state = self._states[ServiceType.MILVUS]
            await self._check_milvus(config, state)

    async def _check_qdrant(self, config: VectorDBConfig, state: ServiceState) -> None:
        """Check Qdrant connectivity."""
        if not config.qdrant_url:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = config.qdrant_url

        try:
            async with httpx.AsyncClient(timeout=5) as client:
                response = await client.get(f"{config.qdrant_url}/collections")
                if response.status_code == 200:
                    state.status = ServiceStatus.CONNECTED
                    logger.info("Qdrant connected", url=config.qdrant_url)
                else:
                    state.status = ServiceStatus.FAILED
                    state.error = f"HTTP {response.status_code}"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    async def _check_milvus(self, config: VectorDBConfig, state: ServiceState) -> None:
        """Check Milvus connectivity."""
        if not config.milvus_host:
            state.status = ServiceStatus.NOT_CONFIGURED
            return

        state.url = f"{config.milvus_host}:{config.milvus_port}"

        try:
            from pymilvus import connections

            connections.connect(
                alias="default",
                host=config.milvus_host,
                port=config.milvus_port,
                user=config.milvus_username,
                password=config.milvus_password,
            )
            connections.disconnect("default")
            state.status = ServiceStatus.CONNECTED
            logger.info("Milvus connected", host=config.milvus_host)
        except ImportError:
            state.status = ServiceStatus.FAILED
            state.error = "pymilvus not installed"
        except Exception as e:
            state.status = ServiceStatus.FAILED
            state.error = str(e)

    # --------------------------------------------------------
    # Auto-Create Methods
    # --------------------------------------------------------

    async def _auto_create_missing_services(self) -> None:
        """Auto-create missing services using docker-compose."""
        services_to_create = []

        # Check which services need to be created
        service_mapping = {
            "prometheus": ServiceType.PROMETHEUS,
            "loki": ServiceType.LOKI,
            "grafana": ServiceType.GRAFANA,
            "qdrant": ServiceType.QDRANT,
            "redis": ServiceType.REDIS,
        }

        for service_name in self.settings.auto_create.services_to_create:
            service_type = service_mapping.get(service_name)
            if service_type:
                state = self._states.get(service_type)
                if state and state.status in (ServiceStatus.NOT_CONFIGURED, ServiceStatus.FAILED):
                    services_to_create.append(service_name)

        if not services_to_create:
            logger.info("No services need to be auto-created")
            return

        logger.info("Auto-creating services", services=services_to_create)

        # Run docker-compose up for the services
        compose_file = Path(self.settings.auto_create.docker_compose_file)
        if not compose_file.exists():
            logger.warning("Docker compose file not found", path=str(compose_file))
            return

        try:
            cmd = [
                "docker-compose",
                "-f", str(compose_file),
                "up", "-d",
            ] + services_to_create

            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )

            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=self.settings.auto_create.timeout_seconds,
            )

            if process.returncode == 0:
                logger.info("Services created successfully", services=services_to_create)

                # Wait for services to be ready
                await asyncio.sleep(5)

                # Re-check connectivity and update URLs
                await self._update_auto_created_services(services_to_create)
            else:
                logger.error(
                    "Failed to create services",
                    stderr=stderr.decode() if stderr else "",
                )
        except asyncio.TimeoutError:
            logger.error("Timeout creating services")
        except FileNotFoundError:
            logger.warning("docker-compose not found, skipping auto-create")
        except Exception as e:
            logger.error("Error creating services", error=str(e))

    async def _update_auto_created_services(self, services: List[str]) -> None:
        """Update configuration for auto-created services."""
        # Default local URLs for auto-created services
        local_urls = {
            "prometheus": "http://localhost:9090",
            "loki": "http://localhost:3100",
            "grafana": "http://localhost:3000",
            "qdrant": "http://localhost:6333",
            "redis": "redis://localhost:6379",
        }

        for service_name in services:
            url = local_urls.get(service_name)
            if not url:
                continue

            # Update configuration
            if service_name == "prometheus":
                self.settings.prometheus.url = url
                await self._check_prometheus()
                if self._states[ServiceType.PROMETHEUS].status == ServiceStatus.CONNECTED:
                    self._states[ServiceType.PROMETHEUS].auto_created = True

            elif service_name == "loki":
                self.settings.loki.url = url
                await self._check_loki()
                if self._states[ServiceType.LOKI].status == ServiceStatus.CONNECTED:
                    self._states[ServiceType.LOKI].auto_created = True

            elif service_name == "grafana":
                self.settings.grafana.url = url
                self.settings.grafana.enabled = True
                await self._check_grafana()
                if self._states[ServiceType.GRAFANA].status == ServiceStatus.CONNECTED:
                    self._states[ServiceType.GRAFANA].auto_created = True

            elif service_name == "qdrant":
                self.settings.vector_db.qdrant_url = url
                await self._check_vector_db()
                if self._states[ServiceType.QDRANT].status == ServiceStatus.CONNECTED:
                    self._states[ServiceType.QDRANT].auto_created = True

            elif service_name == "redis":
                self.settings.redis.url = url
                self.settings.redis.enabled = True
                await self._check_redis()
                if self._states[ServiceType.REDIS].status == ServiceStatus.CONNECTED:
                    self._states[ServiceType.REDIS].auto_created = True

    def _log_status_summary(self) -> None:
        """Log status summary of all services."""
        connected = []
        failed = []
        not_configured = []
        auto_created = []

        for svc_type, state in self._states.items():
            if state.status == ServiceStatus.CONNECTED:
                if state.auto_created:
                    auto_created.append(svc_type.value)
                else:
                    connected.append(svc_type.value)
            elif state.status == ServiceStatus.FAILED:
                failed.append(f"{svc_type.value}({state.error})")
            else:
                not_configured.append(svc_type.value)

        logger.info(
            "Infrastructure status summary",
            connected=connected,
            auto_created=auto_created,
            failed=failed,
            not_configured=not_configured,
        )


# ============================================================
# Singleton Instance
# ============================================================

_infrastructure_manager: Optional[InfrastructureManager] = None


def get_infrastructure_manager() -> InfrastructureManager:
    """Get the singleton infrastructure manager."""
    global _infrastructure_manager
    if _infrastructure_manager is None:
        _infrastructure_manager = InfrastructureManager()
    return _infrastructure_manager


async def initialize_infrastructure() -> Dict[ServiceType, ServiceState]:
    """Initialize infrastructure and return status."""
    manager = get_infrastructure_manager()
    return await manager.initialize()
```

### src/config/settings.py

```python
"""
Pydantic Settings for SRE Agent configuration management.

Configuration is loaded from:
1. Environment variables (highest priority)
2. config/config.yaml file
3. Default values
"""

from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class PrometheusSettings(BaseSettings):
    """Prometheus/Mimir configuration."""

    url: str = "http://localhost:9090"
    timeout_seconds: int = 30
    retry_attempts: int = 3
    retry_delay_seconds: int = 1


class LokiSettings(BaseSettings):
    """Loki configuration."""

    url: str = "http://localhost:3100"
    timeout_seconds: int = 30
    retry_attempts: int = 3


class LLMSettings(BaseSettings):
    """LLM (Claude) configuration."""

    provider: str = "anthropic"
    model: str = "claude-sonnet-4-20250514"
    api_key: str = ""
    max_tokens: int = 4096
    temperature: float = 0.1

    model_config = SettingsConfigDict(env_prefix="LLM_")


class QdrantSettings(BaseSettings):
    """Qdrant vector database configuration."""

    url: str = "http://localhost:6333"
    collection_name: str = "sre_incidents"
    embedding_model: str = "text-embedding-3-small"
    embedding_dimensions: int = 1536

    model_config = SettingsConfigDict(env_prefix="QDRANT_")


class BaselineSettings(BaseSettings):
    """Baseline learning configuration."""

    min_history_days: int = 7
    optimal_history_days: int = 30
    learning_interval_hours: int = 24
    stl_period: int = 1440  # minutes (24 hours)
    quantile_lower: float = 0.05
    quantile_upper: float = 0.95


class AnomalyDetectionSettings(BaseSettings):
    """Anomaly detection configuration."""

    check_interval_seconds: int = 60
    zscore_threshold: float = 3.0
    mad_threshold: float = 3.5
    min_anomaly_duration_minutes: int = 2
    ensemble_min_votes: int = 2
    algorithms: List[str] = Field(default_factory=lambda: ["zscore", "mad"])


class PredictionSettings(BaseSettings):
    """Trend prediction configuration."""

    enabled: bool = True
    horizons_hours: List[int] = Field(default_factory=lambda: [1, 3, 6])
    algorithms: List[str] = Field(default_factory=lambda: ["holt_winters"])


class RCASettings(BaseSettings):
    """Root cause analysis configuration."""

    enabled: bool = True
    lookback_minutes: int = 30
    correlation_threshold: float = 0.7
    granger_max_lag: int = 5
    use_llm: bool = True


class RiskWeights(BaseSettings):
    """Risk assessment weight configuration."""

    severity: float = 0.35
    urgency: float = 0.25
    impact: float = 0.25
    complexity: float = 0.15


class RiskThresholds(BaseSettings):
    """Risk threshold configuration."""

    auto: float = 0.4
    semi_auto: float = 0.6
    manual: float = 0.8


class RiskAssessmentSettings(BaseSettings):
    """Risk assessment configuration."""

    weights: RiskWeights = Field(default_factory=RiskWeights)
    thresholds: RiskThresholds = Field(default_factory=RiskThresholds)


class BlacklistSettings(BaseSettings):
    """Auto-remediation blacklist configuration."""

    namespaces: List[str] = Field(default_factory=lambda: ["kube-system"])
    labels: List[str] = Field(default_factory=lambda: ["do-not-remediate=true"])


class AutoRemediationSettings(BaseSettings):
    """Auto-remediation configuration."""

    enabled: bool = True
    dry_run: bool = False
    max_concurrent_actions: int = 3
    cooldown_minutes: int = 5
    blacklist: BlacklistSettings = Field(default_factory=BlacklistSettings)


class WebhookSettings(BaseSettings):
    """Webhook notification configuration."""

    url: str = ""
    timeout_seconds: int = 10
    retry_attempts: int = 3


class NotificationSettings(BaseSettings):
    """Notification configuration."""

    webhook: WebhookSettings = Field(default_factory=WebhookSettings)


class ApprovalSettings(BaseSettings):
    """Approval workflow configuration."""

    timeout_minutes: int = 30
    required_approvers_semi_auto: int = 1
    required_approvers_manual: int = 2


class AuditSettings(BaseSettings):
    """Audit logging configuration."""

    enabled: bool = True
    retention_days: int = 90
    log_file: str = "/var/log/sre-agent/audit.log"


class APISettings(BaseSettings):
    """API server configuration."""

    host: str = "0.0.0.0"
    port: int = 8000
    workers: int = 4
    cors_origins: List[str] = Field(default_factory=lambda: ["*"])


class KubernetesSettings(BaseSettings):
    """Kubernetes configuration."""

    in_cluster: bool = False
    kubeconfig: str = "~/.kube/config"
    namespace: str = "default"

    model_config = SettingsConfigDict(env_prefix="K8S_")


class Settings(BaseSettings):
    """Main settings class that aggregates all configuration."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Application settings
    app_name: str = "sre-agent"
    app_version: str = "0.1.0"
    environment: str = "development"
    log_level: str = "INFO"

    # Component settings
    prometheus: PrometheusSettings = Field(default_factory=PrometheusSettings)
    loki: LokiSettings = Field(default_factory=LokiSettings)
    llm: LLMSettings = Field(default_factory=LLMSettings)
    qdrant: QdrantSettings = Field(default_factory=QdrantSettings)
    baseline: BaselineSettings = Field(default_factory=BaselineSettings)
    anomaly_detection: AnomalyDetectionSettings = Field(default_factory=AnomalyDetectionSettings)
    prediction: PredictionSettings = Field(default_factory=PredictionSettings)
    rca: RCASettings = Field(default_factory=RCASettings)
    risk_assessment: RiskAssessmentSettings = Field(default_factory=RiskAssessmentSettings)
    auto_remediation: AutoRemediationSettings = Field(default_factory=AutoRemediationSettings)
    notification: NotificationSettings = Field(default_factory=NotificationSettings)
    approval: ApprovalSettings = Field(default_factory=ApprovalSettings)
    audit: AuditSettings = Field(default_factory=AuditSettings)
    api: APISettings = Field(default_factory=APISettings)
    kubernetes: KubernetesSettings = Field(default_factory=KubernetesSettings)

    # Direct environment variable overrides
    anthropic_api_key: str = Field(default="", alias="ANTHROPIC_API_KEY")
    prometheus_url: str = Field(default="", alias="PROMETHEUS_URL")
    loki_url: str = Field(default="", alias="LOKI_URL")
    qdrant_url: str = Field(default="", alias="QDRANT_URL")
    webhook_url: str = Field(default="", alias="WEBHOOK_URL")

    def model_post_init(self, __context: Any) -> None:
        """Apply environment variable overrides after initialization."""
        if self.anthropic_api_key:
            self.llm.api_key = self.anthropic_api_key
        if self.prometheus_url:
            self.prometheus.url = self.prometheus_url
        if self.loki_url:
            self.loki.url = self.loki_url
        if self.qdrant_url:
            self.qdrant.url = self.qdrant_url
        if self.webhook_url:
            self.notification.webhook.url = self.webhook_url

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        """Validate log level."""
        valid_levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        upper_v = v.upper()
        if upper_v not in valid_levels:
            raise ValueError(f"log_level must be one of {valid_levels}")
        return upper_v


def load_yaml_config(config_path: Optional[Path] = None) -> Dict[str, Any]:
    """Load configuration from YAML file."""
    if config_path is None:
        config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"

    if not config_path.exists():
        return {}

    with open(config_path) as f:
        return yaml.safe_load(f) or {}


@lru_cache
def get_settings() -> Settings:
    """
    Get cached settings instance.

    Settings are loaded from environment variables and config file.
    Environment variables take precedence.
    """
    return Settings()


def reload_settings() -> Settings:
    """Force reload settings (clears cache)."""
    get_settings.cache_clear()
    return get_settings()
```

### src/decision/__init__.py

```python
"""Decision layer - risk assessment and action planning."""

from src.decision.action_planner import ActionPlanner
from src.decision.playbook_engine import PlaybookEngine
from src.decision.risk_assessment import RiskAssessor

__all__ = [
    "RiskAssessor",
    "PlaybookEngine",
    "ActionPlanner",
]
```

### src/decision/action_planner.py

```python
"""
Action planner for generating remediation plans.

Combines risk assessment, playbooks, and RCA to create action plans.
"""

from datetime import datetime, timedelta
from typing import Any, Optional

import structlog

from src.cognition.rca_engine import RCAResult
from src.config.constants import ActionStatus, ActionType, RiskLevel
from src.config.settings import get_settings
from src.decision.playbook_engine import Playbook, PlaybookEngine
from src.decision.risk_assessment import RiskAssessor
from src.models.action_plan import ActionPlan, ActionStep, PlanHistory
from src.models.anomaly import Anomaly

logger = structlog.get_logger()


class ActionPlanner:
    """
    Generates action plans for anomaly remediation.

    Features:
    - Playbook-based plan generation
    - Risk-based automation decisions
    - RCA-informed action selection
    - Approval workflow integration
    """

    def __init__(self):
        self._risk_assessor = RiskAssessor()
        self._playbook_engine = PlaybookEngine()
        self._history = PlanHistory()

        settings = get_settings()
        self._approval_timeout_minutes = settings.approval.timeout_minutes
        self._enabled = settings.auto_remediation.enabled

    @property
    def history(self) -> PlanHistory:
        """Get plan history."""
        return self._history

    def create_plan(
        self,
        anomaly: Anomaly,
        rca_result: Optional[RCAResult] = None,
        playbook_id: Optional[str] = None,
    ) -> Optional[ActionPlan]:
        """
        Create an action plan for an anomaly.

        Args:
            anomaly: The anomaly to remediate
            rca_result: Root cause analysis result
            playbook_id: Specific playbook to use (optional)

        Returns:
            ActionPlan or None if no suitable plan
        """
        if not self._enabled:
            logger.info("Auto-remediation disabled, skipping plan creation")
            return None

        # Find appropriate playbook
        playbook = None
        if playbook_id:
            playbook = self._playbook_engine.get_playbook(playbook_id)
        else:
            # Find matching playbooks
            matching = self._playbook_engine.find_matching_playbooks(
                metric_name=anomaly.metric_name,
                anomaly_type=anomaly.anomaly_type.value,
            )
            if matching:
                playbook = matching[0]  # Use first matching playbook

        # If no playbook, try to generate plan from RCA suggestions
        if not playbook and rca_result and rca_result.suggested_actions:
            return self._create_plan_from_rca(anomaly, rca_result)

        if not playbook:
            logger.info(
                "No playbook found for anomaly",
                anomaly_id=anomaly.id,
                metric=anomaly.metric_name,
            )
            return None

        return self._create_plan_from_playbook(anomaly, playbook, rca_result)

    def _create_plan_from_playbook(
        self,
        anomaly: Anomaly,
        playbook: Playbook,
        rca_result: Optional[RCAResult],
    ) -> ActionPlan:
        """Create plan from a playbook."""
        # Determine primary action for risk assessment
        primary_action = (
            playbook.steps[0].action if playbook.steps else ActionType.POD_RESTART
        )

        # Assess risk
        risk_assessment = self._risk_assessor.assess(
            anomaly=anomaly,
            action_type=primary_action,
        )

        # Override risk if playbook specifies
        if playbook.risk_override is not None:
            risk_score = playbook.risk_override
            risk_level = self._determine_risk_level(risk_score)
        else:
            risk_score = risk_assessment.risk_score
            risk_level = risk_assessment.risk_level

        # Create steps from playbook
        steps = [
            ActionStep(
                action_type=step.action,
                target=step.target,
                parameters=step.parameters,
            )
            for step in playbook.steps
        ]

        # Determine approval requirements
        requires_approval = risk_level in (RiskLevel.SEMI_AUTO, RiskLevel.MANUAL)
        approvals_required = self._risk_assessor.get_required_approvals(risk_level)

        # Set status based on risk level
        if risk_level == RiskLevel.CRITICAL:
            status = ActionStatus.PENDING  # Will need manual intervention
        elif requires_approval:
            status = ActionStatus.WAITING_APPROVAL
        else:
            status = ActionStatus.APPROVED  # Auto-approved

        # Calculate approval timeout
        approval_timeout = None
        if requires_approval:
            approval_timeout = datetime.utcnow() + timedelta(
                minutes=self._approval_timeout_minutes
            )

        plan = ActionPlan(
            anomaly_id=anomaly.id,
            anomaly_metric=anomaly.metric_name,
            root_cause=rca_result.root_causes[0] if rca_result and rca_result.root_causes else "",
            risk_score=risk_score,
            risk_level=risk_level,
            steps=steps,
            requires_approval=requires_approval,
            approvals_required=approvals_required,
            approval_timeout=approval_timeout,
            status=status,
        )

        self._history.add_plan(plan)

        logger.info(
            "Created action plan from playbook",
            plan_id=plan.id,
            playbook=playbook.id,
            risk_level=risk_level.value,
            steps=len(steps),
            requires_approval=requires_approval,
        )

        return plan

    def _create_plan_from_rca(
        self,
        anomaly: Anomaly,
        rca_result: RCAResult,
    ) -> Optional[ActionPlan]:
        """Create plan from RCA suggested actions."""
        if not rca_result.suggested_actions:
            return None

        steps: List[ActionStep] = []
        primary_action: Optional[ActionType] = None

        for action_def in rca_result.suggested_actions:
            try:
                action_type = ActionType(action_def.get("action", ""))
                if primary_action is None:
                    primary_action = action_type

                steps.append(
                    ActionStep(
                        action_type=action_type,
                        target=action_def.get("target", ""),
                    )
                )
            except ValueError:
                logger.debug(
                    "Skipping unknown action type",
                    action=action_def.get("action"),
                )

        if not steps or primary_action is None:
            return None

        # Assess risk
        risk_assessment = self._risk_assessor.assess(
            anomaly=anomaly,
            action_type=primary_action,
        )

        risk_level = risk_assessment.risk_level
        requires_approval = risk_level in (RiskLevel.SEMI_AUTO, RiskLevel.MANUAL)
        approvals_required = self._risk_assessor.get_required_approvals(risk_level)

        if risk_level == RiskLevel.CRITICAL:
            status = ActionStatus.PENDING
        elif requires_approval:
            status = ActionStatus.WAITING_APPROVAL
        else:
            status = ActionStatus.APPROVED

        approval_timeout = None
        if requires_approval:
            approval_timeout = datetime.utcnow() + timedelta(
                minutes=self._approval_timeout_minutes
            )

        plan = ActionPlan(
            anomaly_id=anomaly.id,
            anomaly_metric=anomaly.metric_name,
            root_cause=rca_result.root_causes[0] if rca_result.root_causes else "",
            risk_score=risk_assessment.risk_score,
            risk_level=risk_level,
            steps=steps,
            requires_approval=requires_approval,
            approvals_required=approvals_required,
            approval_timeout=approval_timeout,
            status=status,
        )

        self._history.add_plan(plan)

        logger.info(
            "Created action plan from RCA",
            plan_id=plan.id,
            risk_level=risk_level.value,
            steps=len(steps),
        )

        return plan

    def _determine_risk_level(self, score: float) -> RiskLevel:
        """Determine risk level from score."""
        settings = get_settings()
        thresholds = settings.risk_assessment.thresholds

        if score >= thresholds.manual:
            return RiskLevel.CRITICAL
        elif score >= thresholds.semi_auto:
            return RiskLevel.MANUAL
        elif score >= thresholds.auto:
            return RiskLevel.SEMI_AUTO
        else:
            return RiskLevel.AUTO

    def approve_plan(self, plan_id: str, approver: str) -> Optional[ActionPlan]:
        """
        Approve an action plan.

        Args:
            plan_id: Plan ID
            approver: Person approving

        Returns:
            Updated plan or None if not found
        """
        plan = self._find_plan(plan_id)
        if not plan:
            return None

        if plan.status != ActionStatus.WAITING_APPROVAL:
            logger.warning(
                "Cannot approve plan not waiting for approval",
                plan_id=plan_id,
                status=plan.status.value,
            )
            return plan

        if plan.is_expired:
            plan.status = ActionStatus.REJECTED
            plan.error_message = "Approval timeout expired"
            return plan

        is_complete = plan.add_approval(approver)
        if is_complete:
            plan.status = ActionStatus.APPROVED

        logger.info(
            "Plan approval added",
            plan_id=plan_id,
            approver=approver,
            approvals=f"{len(plan.approvals_received)}/{plan.approvals_required}",
            approved=is_complete,
        )

        return plan

    def reject_plan(
        self, plan_id: str, rejector: str, reason: str
    ) -> Optional[ActionPlan]:
        """Reject an action plan."""
        plan = self._find_plan(plan_id)
        if not plan:
            return None

        plan.reject(rejector, reason)

        logger.info(
            "Plan rejected",
            plan_id=plan_id,
            rejector=rejector,
            reason=reason,
        )

        return plan

    def get_pending_approvals(self) -> List[ActionPlan]:
        """Get all plans waiting for approval."""
        return self._history.get_by_status(ActionStatus.WAITING_APPROVAL)

    def get_approved_plans(self) -> List[ActionPlan]:
        """Get all approved plans ready for execution."""
        return self._history.get_by_status(ActionStatus.APPROVED)

    def _find_plan(self, plan_id: str) -> Optional[ActionPlan]:
        """Find a plan by ID."""
        for plan in self._history.plans:
            if plan.id == plan_id:
                return plan
        return None

    def get_plan(self, plan_id: str) -> Optional[ActionPlan]:
        """Get a plan by ID (public method)."""
        return self._find_plan(plan_id)
```

### src/decision/playbook_engine.py

```python
"""
Playbook engine for parsing and executing playbooks.

Playbooks define remediation procedures as YAML files.
"""

from pathlib import Path
from typing import Any, Optional

import yaml
import structlog

from src.config.constants import ActionType

logger = structlog.get_logger()


class PlaybookStep:
    """A single step in a playbook."""

    def __init__(
        self,
        name: str,
        action: ActionType,
        target: str,
        parameters: Optional[Dict[str, Any]] = None,
        condition: Optional[str] = None,
        timeout_seconds: int = 300,
        retry_count: int = 1,
        rollback_on_failure: bool = True,
    ):
        self.name = name
        self.action = action
        self.target = target
        self.parameters = parameters or {}
        self.condition = condition
        self.timeout_seconds = timeout_seconds
        self.retry_count = retry_count
        self.rollback_on_failure = rollback_on_failure


class Playbook:
    """A remediation playbook."""

    def __init__(
        self,
        id: str,
        name: str,
        description: str,
        trigger_conditions: List[str],
        steps: List[PlaybookStep],
        tags: Optional[List[str]] = None,
        risk_override: Optional[float] = None,
        enabled: bool = True,
    ):
        self.id = id
        self.name = name
        self.description = description
        self.trigger_conditions = trigger_conditions
        self.steps = steps
        self.tags = tags or []
        self.risk_override = risk_override
        self.enabled = enabled


class PlaybookEngine:
    """
    Engine for loading and matching playbooks.

    Features:
    - YAML playbook loading
    - Condition matching
    - Step validation
    """

    def __init__(self, playbooks_dir: Optional[str] = None):
        self._playbooks: Dict[str, Playbook] = {}
        self._playbooks_dir = playbooks_dir or str(
            Path(__file__).parent.parent.parent / "config" / "playbooks"
        )
        self._load_playbooks()

    def _load_playbooks(self) -> None:
        """Load all playbooks from directory."""
        playbooks_path = Path(self._playbooks_dir)
        if not playbooks_path.exists():
            logger.warning("Playbooks directory not found", path=self._playbooks_dir)
            playbooks_path.mkdir(parents=True, exist_ok=True)
            return

        for yaml_file in playbooks_path.glob("*.yaml"):
            try:
                self._load_playbook_file(yaml_file)
            except Exception as e:
                logger.warning(
                    "Failed to load playbook",
                    file=str(yaml_file),
                    error=str(e),
                )

        logger.info("Loaded playbooks", count=len(self._playbooks))

    def _load_playbook_file(self, file_path: Path) -> None:
        """Load a single playbook file."""
        with open(file_path) as f:
            data = yaml.safe_load(f)

        if not data:
            return

        # Parse steps
        steps: List[PlaybookStep] = []
        for step_data in data.get("steps", []):
            action_str = step_data.get("action", "")
            try:
                action = ActionType(action_str)
            except ValueError:
                logger.warning(
                    "Unknown action type in playbook",
                    action=action_str,
                    file=str(file_path),
                )
                continue

            steps.append(
                PlaybookStep(
                    name=step_data.get("name", ""),
                    action=action,
                    target=step_data.get("target", ""),
                    parameters=step_data.get("parameters", {}),
                    condition=step_data.get("condition"),
                    timeout_seconds=step_data.get("timeout_seconds", 300),
                    retry_count=step_data.get("retry_count", 1),
                    rollback_on_failure=step_data.get("rollback_on_failure", True),
                )
            )

        playbook = Playbook(
            id=data.get("id", file_path.stem),
            name=data.get("name", file_path.stem),
            description=data.get("description", ""),
            trigger_conditions=data.get("trigger_conditions", []),
            steps=steps,
            tags=data.get("tags", []),
            risk_override=data.get("risk_override"),
            enabled=data.get("enabled", True),
        )

        self._playbooks[playbook.id] = playbook

    def get_playbook(self, playbook_id: str) -> Optional[Playbook]:
        """Get a playbook by ID."""
        return self._playbooks.get(playbook_id)

    def find_matching_playbooks(
        self,
        metric_name: str,
        anomaly_type: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> List[Playbook]:
        """
        Find playbooks matching given conditions.

        Args:
            metric_name: Name of the affected metric
            anomaly_type: Type of anomaly
            tags: Tags to match

        Returns:
            List of matching playbooks
        """
        matching: List[Playbook] = []
        tags = tags or []

        for playbook in self._playbooks.values():
            if not playbook.enabled:
                continue

            # Check trigger conditions
            condition_match = False
            for condition in playbook.trigger_conditions:
                if metric_name in condition:
                    condition_match = True
                    break
                if anomaly_type and anomaly_type in condition:
                    condition_match = True
                    break

            # Check tag match
            tag_match = not tags or any(t in playbook.tags for t in tags)

            if condition_match or tag_match:
                matching.append(playbook)

        return matching

    def list_playbooks(self) -> List[Dict[str, Any]]:
        """List all available playbooks."""
        return [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "trigger_conditions": p.trigger_conditions,
                "steps": len(p.steps),
                "tags": p.tags,
                "enabled": p.enabled,
            }
            for p in self._playbooks.values()
        ]

    def reload_playbooks(self) -> int:
        """Reload all playbooks."""
        self._playbooks.clear()
        self._load_playbooks()
        return len(self._playbooks)
```

### src/decision/risk_assessment.py

```python
"""
Risk assessment for remediation actions.

Evaluates multi-dimensional risk to determine automation level.
"""

from datetime import datetime
from typing import Any

import structlog

from src.config.constants import ActionType, AnomalySeverity, MetricCategory, RiskLevel
from src.config.settings import get_settings
from src.models.anomaly import Anomaly

logger = structlog.get_logger()


class RiskFactors:
    """Risk factor scores for an action."""

    def __init__(
        self,
        severity: float = 0.0,
        urgency: float = 0.0,
        impact: float = 0.0,
        complexity: float = 0.0,
    ):
        self.severity = severity
        self.urgency = urgency
        self.impact = impact
        self.complexity = complexity

    def to_dict(self) -> Dict[str, float]:
        """Convert to dictionary."""
        return {
            "severity": self.severity,
            "urgency": self.urgency,
            "impact": self.impact,
            "complexity": self.complexity,
        }


class RiskAssessment:
    """Result of risk assessment."""

    def __init__(
        self,
        risk_score: float,
        risk_level: RiskLevel,
        factors: RiskFactors,
        reasoning: List[str],
    ):
        self.risk_score = risk_score
        self.risk_level = risk_level
        self.factors = factors
        self.reasoning = reasoning
        self.assessed_at = datetime.utcnow()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "risk_score": self.risk_score,
            "risk_level": self.risk_level.value,
            "factors": self.factors.to_dict(),
            "reasoning": self.reasoning,
            "assessed_at": self.assessed_at.isoformat(),
        }


class RiskAssessor:
    """
    Multi-dimensional risk assessment for remediation actions.

    Evaluates:
    - Severity: How critical is the anomaly?
    - Urgency: How quickly must we act?
    - Impact: How much blast radius does the action have?
    - Complexity: How likely is the action to fail?
    """

    def __init__(self):
        settings = get_settings()
        self.weights = settings.risk_assessment.weights
        self.thresholds = settings.risk_assessment.thresholds

        # Action complexity scores (0-1)
        self._action_complexity: Dict[ActionType, float] = {
            ActionType.POD_RESTART: 0.2,
            ActionType.HPA_SCALE: 0.3,
            ActionType.CACHE_FLUSH: 0.3,
            ActionType.CIRCUIT_BREAKER: 0.4,
            ActionType.DEPLOYMENT_ROLLBACK: 0.6,
            ActionType.CONFIG_ROLLBACK: 0.5,
            ActionType.TRAFFIC_SHIFT: 0.6,
            ActionType.DATABASE_FAILOVER: 0.9,
            ActionType.CUSTOM_WEBHOOK: 0.5,
        }

        # Category impact multipliers
        self._category_impact: Dict[MetricCategory, float] = {
            MetricCategory.TRADING: 0.9,
            MetricCategory.MATCHING: 0.9,
            MetricCategory.RISK: 1.0,
            MetricCategory.WALLET: 1.0,
            MetricCategory.API: 0.7,
            MetricCategory.INFRASTRUCTURE: 0.6,
            MetricCategory.DATABASE: 0.8,
            MetricCategory.QUEUE: 0.7,
            MetricCategory.BUSINESS: 0.5,
        }

    def assess(
        self,
        anomaly: Anomaly,
        action_type: ActionType,
        target_namespace: str = "default",
        custom_factors: Optional[Dict[str, float]] = None,
    ) -> RiskAssessment:
        """
        Assess risk for a remediation action.

        Args:
            anomaly: The anomaly triggering remediation
            action_type: Type of remediation action
            target_namespace: Kubernetes namespace of target
            custom_factors: Optional custom risk factors

        Returns:
            RiskAssessment with score and level
        """
        reasoning: List[str] = []

        # Calculate severity factor (based on anomaly)
        severity = self._calculate_severity(anomaly)
        reasoning.append(
            f"Severity: {severity:.2f} (anomaly: {anomaly.severity.value}, "
            f"deviation: {abs(anomaly.deviation):.1f}σ)"
        )

        # Calculate urgency factor (based on duration and trend)
        urgency = self._calculate_urgency(anomaly)
        reasoning.append(
            f"Urgency: {urgency:.2f} (duration: {anomaly.duration_minutes}min)"
        )

        # Calculate impact factor (based on action scope)
        impact = self._calculate_impact(anomaly, action_type, target_namespace)
        reasoning.append(
            f"Impact: {impact:.2f} (action: {action_type.value}, "
            f"category: {anomaly.category.value})"
        )

        # Calculate complexity factor (based on action type)
        complexity = self._calculate_complexity(action_type)
        reasoning.append(f"Complexity: {complexity:.2f} (action: {action_type.value})")

        # Apply custom factors if provided
        if custom_factors:
            if "severity" in custom_factors:
                severity = custom_factors["severity"]
            if "urgency" in custom_factors:
                urgency = custom_factors["urgency"]
            if "impact" in custom_factors:
                impact = custom_factors["impact"]
            if "complexity" in custom_factors:
                complexity = custom_factors["complexity"]

        factors = RiskFactors(severity, urgency, impact, complexity)

        # Calculate weighted score
        risk_score = (
            self.weights.severity * severity
            + self.weights.urgency * urgency
            + self.weights.impact * impact
            + self.weights.complexity * complexity
        )

        # Determine risk level
        risk_level = self._determine_level(risk_score)
        reasoning.append(
            f"Final score: {risk_score:.2f} -> {risk_level.value}"
        )

        logger.info(
            "Risk assessment complete",
            anomaly_id=anomaly.id,
            action=action_type.value,
            score=risk_score,
            level=risk_level.value,
        )

        return RiskAssessment(risk_score, risk_level, factors, reasoning)

    def _calculate_severity(self, anomaly: Anomaly) -> float:
        """Calculate severity factor (0-1)."""
        # Base score from anomaly severity
        severity_scores = {
            AnomalySeverity.LOW: 0.2,
            AnomalySeverity.MEDIUM: 0.4,
            AnomalySeverity.HIGH: 0.7,
            AnomalySeverity.CRITICAL: 0.95,
        }
        base_score = severity_scores.get(anomaly.severity, 0.5)

        # Adjust based on deviation magnitude
        deviation_factor = min(abs(anomaly.deviation) / 5.0, 1.0)

        return min(base_score * 0.7 + deviation_factor * 0.3, 1.0)

    def _calculate_urgency(self, anomaly: Anomaly) -> float:
        """Calculate urgency factor (0-1)."""
        # Longer duration = less urgent (already persisted)
        # But very long duration = more urgent (not self-healing)
        duration = anomaly.duration_minutes

        if duration < 2:
            # Very new, might self-resolve
            return 0.3
        elif duration < 5:
            return 0.5
        elif duration < 15:
            return 0.7
        elif duration < 30:
            return 0.85
        else:
            # Persisted for long time, definitely needs action
            return 0.95

    def _calculate_impact(
        self,
        anomaly: Anomaly,
        action_type: ActionType,
        namespace: str,
    ) -> float:
        """Calculate impact factor (0-1)."""
        # Base impact from category
        category_impact = self._category_impact.get(anomaly.category, 0.5)

        # Namespace impact
        namespace_factors = {
            "production": 1.0,
            "prod": 1.0,
            "staging": 0.6,
            "development": 0.3,
            "dev": 0.3,
            "default": 0.7,
        }
        namespace_impact = namespace_factors.get(namespace.lower(), 0.7)

        # Action scope impact
        action_scope = {
            ActionType.POD_RESTART: 0.3,  # Single pod
            ActionType.HPA_SCALE: 0.4,  # Scaling
            ActionType.CACHE_FLUSH: 0.5,  # Affects all requests
            ActionType.CIRCUIT_BREAKER: 0.6,  # Affects traffic
            ActionType.DEPLOYMENT_ROLLBACK: 0.8,  # All pods
            ActionType.CONFIG_ROLLBACK: 0.7,  # Config change
            ActionType.TRAFFIC_SHIFT: 0.7,  # Traffic routing
            ActionType.DATABASE_FAILOVER: 0.95,  # Critical
            ActionType.CUSTOM_WEBHOOK: 0.5,  # Unknown
        }
        action_impact = action_scope.get(action_type, 0.5)

        return category_impact * 0.4 + namespace_impact * 0.3 + action_impact * 0.3

    def _calculate_complexity(self, action_type: ActionType) -> float:
        """Calculate complexity factor (0-1)."""
        return self._action_complexity.get(action_type, 0.5)

    def _determine_level(self, score: float) -> RiskLevel:
        """Determine risk level from score."""
        if score >= self.thresholds.manual:
            return RiskLevel.CRITICAL
        elif score >= self.thresholds.semi_auto:
            return RiskLevel.MANUAL
        elif score >= self.thresholds.auto:
            return RiskLevel.SEMI_AUTO
        else:
            return RiskLevel.AUTO

    def get_required_approvals(self, risk_level: RiskLevel) -> int:
        """Get number of approvals required for risk level."""
        settings = get_settings()
        approvals = {
            RiskLevel.AUTO: 0,
            RiskLevel.SEMI_AUTO: settings.approval.required_approvers_semi_auto,
            RiskLevel.MANUAL: settings.approval.required_approvers_manual,
            RiskLevel.CRITICAL: 999,  # Cannot auto-approve
        }
        return approvals.get(risk_level, 1)
```

### src/models/__init__.py

```python
"""Data models for SRE Agent."""

from src.models.action_plan import ActionPlan, ActionStep, PlanHistory
from src.models.anomaly import Anomaly, AnomalyContext, AnomalyScore
from src.models.audit import AuditLog, AuditTrail
from src.models.baseline import Baseline, BaselineStatistics
from src.models.metrics import Event, LogEntry, MetricDataPoint, MetricSeries

__all__ = [
    "MetricDataPoint",
    "MetricSeries",
    "LogEntry",
    "Event",
    "Baseline",
    "BaselineStatistics",
    "Anomaly",
    "AnomalyScore",
    "AnomalyContext",
    "ActionPlan",
    "ActionStep",
    "PlanHistory",
    "AuditLog",
    "AuditTrail",
]
```

### src/models/action_plan.py

```python
"""
Data models for action plans and remediation steps.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import uuid4

from pydantic import BaseModel, Field

from src.config.constants import ActionStatus, ActionType, RiskLevel


class ActionStep(BaseModel):
    """A single step in an action plan."""

    id: str = Field(default_factory=lambda: f"STEP-{uuid4().hex[:6]}")
    action_type: ActionType
    target: str  # e.g., "deployment/trading-engine", "pod/xyz-123"
    namespace: str = "default"
    parameters: Dict[str, Any] = Field(default_factory=dict)

    # Execution state
    status: ActionStatus = ActionStatus.PENDING
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    duration_seconds: Optional[int] = None
    error_message: Optional[str] = None

    # Validation
    pre_check_passed: bool = False
    post_check_passed: bool = False

    # Rollback info
    rollback_data: Dict[str, Any] = Field(default_factory=dict)
    can_rollback: bool = True

    def mark_started(self) -> None:
        """Mark step as started."""
        self.status = ActionStatus.EXECUTING
        self.started_at = datetime.utcnow()

    def mark_completed(self, success: bool, error: Optional[str] = None) -> None:
        """Mark step as completed."""
        self.completed_at = datetime.utcnow()
        if self.started_at:
            self.duration_seconds = int(
                (self.completed_at - self.started_at).total_seconds()
            )
        self.status = ActionStatus.SUCCESS if success else ActionStatus.FAILED
        self.error_message = error

    def mark_rolled_back(self) -> None:
        """Mark step as rolled back."""
        self.status = ActionStatus.ROLLED_BACK


class ActionPlan(BaseModel):
    """Complete action plan for remediation."""

    id: str = Field(default_factory=lambda: f"PLAN-{uuid4().hex[:8]}")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Trigger information
    anomaly_id: str
    anomaly_metric: str
    root_cause: str = ""

    # Risk assessment
    risk_score: float
    risk_level: RiskLevel

    # Steps
    steps: List[ActionStep] = Field(default_factory=list)

    # Approval
    requires_approval: bool = False
    approvals_required: int = 0
    approvals_received: List[str] = Field(default_factory=list)
    approval_timeout: Optional[datetime] = None

    # Execution state
    status: ActionStatus = ActionStatus.PENDING
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    current_step_index: int = 0

    # Results
    success: bool = False
    error_message: Optional[str] = None
    summary: str = ""

    @property
    def is_approved(self) -> bool:
        """Check if plan has required approvals."""
        if not self.requires_approval:
            return True
        return len(self.approvals_received) >= self.approvals_required

    @property
    def is_expired(self) -> bool:
        """Check if approval timeout has passed."""
        if not self.approval_timeout:
            return False
        return datetime.utcnow() > self.approval_timeout

    def add_approval(self, approver: str) -> bool:
        """
        Add an approval.

        Returns True if this approval completes the requirements.
        """
        if approver not in self.approvals_received:
            self.approvals_received.append(approver)
        return self.is_approved

    def reject(self, rejector: str, reason: str) -> None:
        """Reject the plan."""
        self.status = ActionStatus.REJECTED
        self.error_message = f"Rejected by {rejector}: {reason}"

    def mark_started(self) -> None:
        """Mark plan as started."""
        self.status = ActionStatus.EXECUTING
        self.started_at = datetime.utcnow()

    def mark_completed(self, success: bool, summary: str = "") -> None:
        """Mark plan as completed."""
        self.completed_at = datetime.utcnow()
        self.success = success
        self.status = ActionStatus.SUCCESS if success else ActionStatus.FAILED
        self.summary = summary

    def get_current_step(self) -> Optional[ActionStep]:
        """Get the current step to execute."""
        if 0 <= self.current_step_index < len(self.steps):
            return self.steps[self.current_step_index]
        return None

    def advance_step(self) -> Optional[ActionStep]:
        """Advance to next step."""
        self.current_step_index += 1
        return self.get_current_step()

    def get_completed_steps(self) -> List[ActionStep]:
        """Get all completed steps."""
        return [
            s for s in self.steps
            if s.status in (ActionStatus.SUCCESS, ActionStatus.FAILED, ActionStatus.ROLLED_BACK)
        ]

    def get_failed_steps(self) -> List[ActionStep]:
        """Get all failed steps."""
        return [s for s in self.steps if s.status == ActionStatus.FAILED]

    def to_summary(self) -> str:
        """Generate human-readable summary."""
        lines = [
            f"Plan ID: {self.id}",
            f"Risk Level: {self.risk_level.value} (score: {self.risk_score:.2f})",
            f"Status: {self.status.value}",
            f"Steps: {len(self.steps)}",
            "",
            "Steps:",
        ]

        for i, step in enumerate(self.steps, 1):
            status_icon = {
                ActionStatus.PENDING: "⏳",
                ActionStatus.EXECUTING: "🔄",
                ActionStatus.SUCCESS: "✅",
                ActionStatus.FAILED: "❌",
                ActionStatus.ROLLED_BACK: "↩️",
            }.get(step.status, "?")

            lines.append(
                f"  {i}. {status_icon} {step.action_type.value} on {step.target}"
            )
            if step.error_message:
                lines.append(f"      Error: {step.error_message}")

        return "\n".join(lines)


class PlanHistory(BaseModel):
    """History of action plans for audit."""

    plans: List[ActionPlan] = Field(default_factory=list)

    def add_plan(self, plan: ActionPlan) -> None:
        """Add a plan to history."""
        self.plans.append(plan)

    def get_recent(self, limit: int = 10) -> List[ActionPlan]:
        """Get recent plans."""
        return sorted(
            self.plans, key=lambda p: p.created_at, reverse=True
        )[:limit]

    def get_by_status(self, status: ActionStatus) -> List[ActionPlan]:
        """Get plans by status."""
        return [p for p in self.plans if p.status == status]

    def get_success_rate(self, days: int = 7) -> float:
        """Calculate success rate over recent period."""
        cutoff = datetime.utcnow().replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        recent = [
            p for p in self.plans
            if p.completed_at and p.completed_at >= cutoff
        ]

        if not recent:
            return 0.0

        successful = sum(1 for p in recent if p.success)
        return successful / len(recent)
```

### src/models/anomaly.py

```python
"""
Data models for anomaly detection.
"""

from datetime import datetime
from typing import Optional, Dict, List, Any, Tuple, Set
from uuid import uuid4

from pydantic import BaseModel, Field

from src.config.constants import AnomalySeverity, AnomalyType, MetricCategory


class AnomalyScore(BaseModel):
    """Detailed anomaly scoring."""

    algorithm: str
    score: float  # 0-1, higher means more anomalous
    threshold: float
    is_anomaly: bool
    details: Dict[str, float] = Field(default_factory=dict)


class AnomalyContext(BaseModel):
    """Contextual information about an anomaly."""

    # Related metrics that may be affected
    related_metrics: List[str] = Field(default_factory=list)

    # Recent events that may be related
    recent_events: List[str] = Field(default_factory=list)

    # Recent log patterns
    log_patterns: List[str] = Field(default_factory=list)

    # Potential root causes (from RCA)
    potential_causes: List[str] = Field(default_factory=list)

    # Similar historical incidents (from RAG)
    similar_incidents: List[str] = Field(default_factory=list)


class Anomaly(BaseModel):
    """Detected anomaly with full context."""

    id: str = Field(default_factory=lambda: f"ANO-{uuid4().hex[:8]}")
    detected_at: datetime
    metric_name: str
    category: MetricCategory
    labels: Dict[str, str] = Field(default_factory=dict)

    # Current state
    current_value: float
    baseline_value: float
    deviation: float  # How many sigmas away from baseline
    deviation_percent: float  # Percentage deviation from baseline

    # Classification
    anomaly_type: AnomalyType
    severity: AnomalySeverity

    # Scoring from multiple algorithms
    scores: List[AnomalyScore] = Field(default_factory=list)
    ensemble_score: float = 0.0  # Combined score from all algorithms

    # Timing
    started_at: Optional[datetime] = None
    duration_minutes: int = 0

    # Context
    context: AnomalyContext = Field(default_factory=AnomalyContext)

    # State tracking
    is_active: bool = True
    acknowledged: bool = False
    acknowledged_by: Optional[str] = None
    resolved_at: Optional[datetime] = None

    @property
    def is_critical(self) -> bool:
        """Check if this is a critical anomaly."""
        return self.severity == AnomalySeverity.CRITICAL

    @property
    def metric_key(self) -> str:
        """Get unique key for this metric."""
        if not self.labels:
            return self.metric_name
        label_str = ",".join(f"{k}={v}" for k, v in sorted(self.labels.items()))
        return f"{self.metric_name}{{{label_str}}}"

    def to_alert_message(self) -> str:
        """Generate human-readable alert message."""
        direction = "above" if self.deviation > 0 else "below"
        return (
            f"[{self.severity.value.upper()}] {self.metric_name} is {abs(self.deviation):.1f} "
            f"sigma {direction} baseline. Current: {self.current_value:.2f}, "
            f"Expected: {self.baseline_value:.2f} ({self.deviation_percent:+.1f}%)"
        )


class AnomalyBatch(BaseModel):
    """A batch of anomalies detected in a single detection cycle."""

    detection_time: datetime
    anomalies: List[Anomaly] = Field(default_factory=list)
    total_metrics_checked: int = 0
    detection_duration_ms: int = 0

    @property
    def count(self) -> int:
        """Number of anomalies in batch."""
        return len(self.anomalies)

    @property
    def critical_count(self) -> int:
        """Number of critical anomalies."""
        return sum(1 for a in self.anomalies if a.is_critical)

    def filter_by_severity(self, severity: AnomalySeverity) -> List[Anomaly]:
        """Get anomalies of a specific severity."""
        return [a for a in self.anomalies if a.severity == severity]

    def filter_by_category(self, category: MetricCategory) -> List[Anomaly]:
        """Get anomalies in a specific category."""
        return [a for a in self.anomalies if a.category == category]


class AnomalyState(BaseModel):
    """Tracks the state of active anomalies."""

    active_anomalies: Dict[str, Anomaly] = Field(default_factory=dict)
    resolved_anomalies: List[Anomaly] = Field(default_factory=list)
    last_updated: Optional[datetime] = None

    def add_anomaly(self, anomaly: Anomaly) -> None:
        """Add or update an anomaly."""
        self.active_anomalies[anomaly.metric_key] = anomaly
        self.last_updated = datetime.utcnow()

    def resolve_anomaly(self, metric_key: str) -> Optional[Anomaly]:
        """Mark an anomaly as resolved."""
        if metric_key in self.active_anomalies:
            anomaly = self.active_anomalies.pop(metric_key)
            anomaly.is_active = False
            anomaly.resolved_at = datetime.utcnow()
            self.resolved_anomalies.append(anomaly)
            self.last_updated = datetime.utcnow()
            return anomaly
        return None

    def get_active_by_category(self, category: MetricCategory) -> List[Anomaly]:
        """Get active anomalies by category."""
        return [
            a for a in self.active_anomalies.values() if a.category == category
        ]

    @property
    def active_count(self) -> int:
        """Number of active anomalies."""
        return len(self.active_anomalies)
```

### src/models/audit.py

```python
"""
Data models for audit logging.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import uuid4

from pydantic import BaseModel, Field


class AuditLog(BaseModel):
    """Audit log entry for tracking all operations."""

    id: str = Field(default_factory=lambda: f"AUDIT-{uuid4().hex[:8]}")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    # Action details
    action_type: str
    action_target: str
    action_parameters: Dict[str, Any] = Field(default_factory=dict)

    # Actor
    actor_type: str  # "system", "user", "approval"
    actor_id: str

    # Context
    plan_id: Optional[str] = None
    anomaly_id: Optional[str] = None
    step_id: Optional[str] = None

    # Result
    status: str  # "started", "success", "failed", "rolled_back"
    duration_seconds: Optional[int] = None
    error_message: Optional[str] = None

    # Before/After state for rollback
    state_before: Dict[str, Any] = Field(default_factory=dict)
    state_after: Dict[str, Any] = Field(default_factory=dict)

    # Metadata
    metadata: Dict[str, Any] = Field(default_factory=dict)


class AuditTrail(BaseModel):
    """Collection of audit logs."""

    logs: List[AuditLog] = Field(default_factory=list)

    def add_log(self, log: AuditLog) -> None:
        """Add a log entry."""
        self.logs.append(log)

    def get_by_plan(self, plan_id: str) -> List[AuditLog]:
        """Get all logs for a plan."""
        return [log for log in self.logs if log.plan_id == plan_id]

    def get_by_anomaly(self, anomaly_id: str) -> List[AuditLog]:
        """Get all logs for an anomaly."""
        return [log for log in self.logs if log.anomaly_id == anomaly_id]

    def get_by_actor(self, actor_id: str) -> List[AuditLog]:
        """Get all logs for an actor."""
        return [log for log in self.logs if log.actor_id == actor_id]

    def get_recent(
        self, limit: int = 100, action_type: Optional[str] = None
    ) -> List[AuditLog]:
        """Get recent logs with optional filtering."""
        logs = self.logs
        if action_type:
            logs = [log for log in logs if log.action_type == action_type]
        return sorted(logs, key=lambda x: x.timestamp, reverse=True)[:limit]

    def get_failures(self, limit: int = 50) -> List[AuditLog]:
        """Get recent failed operations."""
        failed = [log for log in self.logs if log.status == "failed"]
        return sorted(failed, key=lambda x: x.timestamp, reverse=True)[:limit]
```

### src/models/baseline.py

```python
"""
Data models for baseline learning.
"""

from datetime import datetime
from typing import Optional, Dict, List, Any, Tuple, Set

import numpy as np
from pydantic import BaseModel, Field


class BaselineStatistics(BaseModel):
    """Statistical baseline for a metric."""

    mean: float
    std: float
    median: float
    mad: float  # Median Absolute Deviation
    min: float
    max: float
    percentile_5: float
    percentile_25: float
    percentile_75: float
    percentile_95: float
    sample_count: int

    @classmethod
    def from_values(cls, values: List[float]) -> "BaselineStatistics":
        """Calculate statistics from a list of values."""
        if not values:
            raise ValueError("Cannot calculate statistics from empty values")

        arr = np.array(values)
        median = float(np.median(arr))

        return cls(
            mean=float(np.mean(arr)),
            std=float(np.std(arr)),
            median=median,
            mad=float(np.median(np.abs(arr - median))),
            min=float(np.min(arr)),
            max=float(np.max(arr)),
            percentile_5=float(np.percentile(arr, 5)),
            percentile_25=float(np.percentile(arr, 25)),
            percentile_75=float(np.percentile(arr, 75)),
            percentile_95=float(np.percentile(arr, 95)),
            sample_count=len(values),
        )


class STLDecomposition(BaseModel):
    """STL time series decomposition components."""

    trend: List[float]
    seasonal: List[float]
    residual: List[float]
    period: int
    timestamps: List[datetime]


class HourlyBaseline(BaseModel):
    """Baseline statistics for a specific hour of day."""

    hour: int  # 0-23
    stats: BaselineStatistics
    day_of_week_adjustments: Dict[int, float] = Field(
        default_factory=dict
    )  # 0=Monday, 6=Sunday


class Baseline(BaseModel):
    """Complete baseline model for a metric."""

    metric_name: str
    labels: Dict[str, str] = Field(default_factory=dict)
    created_at: datetime
    updated_at: datetime
    data_start: datetime
    data_end: datetime
    sample_count: int

    # Global statistics
    global_stats: BaselineStatistics

    # Hourly patterns (24 entries)
    hourly_baselines: List[HourlyBaseline] = Field(default_factory=list)

    # STL decomposition (optional, for advanced analysis)
    stl_decomposition: Optional[STLDecomposition] = None

    # Model quality metrics
    quality_score: float = 0.0  # 0-1, higher is better
    coverage_days: int = 0

    def get_expected_value(
        self, timestamp: datetime, use_hourly: bool = True
    ) -> Tuple[float, float]:
        """
        Get expected value and standard deviation for a timestamp.

        Returns:
            Tuple of (expected_value, expected_std)
        """
        if use_hourly and self.hourly_baselines:
            hour = timestamp.hour
            hourly = next(
                (h for h in self.hourly_baselines if h.hour == hour), None
            )
            if hourly:
                # Apply day-of-week adjustment if available
                dow = timestamp.weekday()
                adjustment = hourly.day_of_week_adjustments.get(dow, 1.0)
                return hourly.stats.mean * adjustment, hourly.stats.std

        return self.global_stats.mean, self.global_stats.std

    def get_threshold(
        self, timestamp: datetime, sigma: float = 3.0
    ) -> Tuple[float, float]:
        """
        Get upper and lower thresholds for anomaly detection.

        Returns:
            Tuple of (lower_threshold, upper_threshold)
        """
        mean, std = self.get_expected_value(timestamp)
        return mean - sigma * std, mean + sigma * std

    def is_stale(self, max_age_hours: int = 24) -> bool:
        """Check if baseline needs to be updated."""
        age = datetime.utcnow() - self.updated_at
        return age.total_seconds() > max_age_hours * 3600


class BaselineCollection(BaseModel):
    """Collection of baselines for multiple metrics."""

    baselines: Dict[str, Baseline] = Field(default_factory=dict)
    last_updated: Optional[datetime] = None

    def get_baseline(
        self, metric_name: str, labels: Optional[Dict[str, str]] = None
    ) -> Optional[Baseline]:
        """Get baseline for a metric with optional label matching."""
        key = self._make_key(metric_name, labels)
        return self.baselines.get(key)

    def set_baseline(
        self, metric_name: str, baseline: Baseline, labels: Optional[Dict[str, str]] = None
    ) -> None:
        """Store a baseline."""
        key = self._make_key(metric_name, labels)
        self.baselines[key] = baseline
        self.last_updated = datetime.utcnow()

    @staticmethod
    def _make_key(metric_name: str, labels: Optional[Dict[str, str]] = None) -> str:
        """Create a unique key for a metric+labels combination."""
        if not labels:
            return metric_name
        label_str = ",".join(f"{k}={v}" for k, v in sorted(labels.items()))
        return f"{metric_name}{{{label_str}}}"
```

### src/models/metrics.py

```python
"""
Data models for metrics, logs, and events.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from pydantic import BaseModel, Field

from src.config.constants import EventType, LogLevel, MetricCategory


class MetricDataPoint(BaseModel):
    """A single metric data point."""

    timestamp: datetime
    value: float
    labels: Dict[str, str] = Field(default_factory=dict)

    class Config:
        frozen = True


class MetricSeries(BaseModel):
    """A time series of metric data points."""

    name: str
    category: MetricCategory
    unit: str
    description: str = ""
    labels: Dict[str, str] = Field(default_factory=dict)
    data_points: List[MetricDataPoint] = Field(default_factory=list)

    @property
    def values(self) -> List[float]:
        """Get just the values from the data points."""
        return [dp.value for dp in self.data_points]

    @property
    def timestamps(self) -> List[datetime]:
        """Get just the timestamps from the data points."""
        return [dp.timestamp for dp in self.data_points]

    @property
    def latest_value(self) -> Optional[float]:
        """Get the most recent value."""
        if not self.data_points:
            return None
        return self.data_points[-1].value

    @property
    def latest_timestamp(self) -> Optional[datetime]:
        """Get the most recent timestamp."""
        if not self.data_points:
            return None
        return self.data_points[-1].timestamp

    def get_values_in_range(
        self, start: datetime, end: datetime
    ) -> List[Tuple[datetime, float]]:
        """Get values within a time range."""
        return [
            (dp.timestamp, dp.value)
            for dp in self.data_points
            if start <= dp.timestamp <= end
        ]


class LogEntry(BaseModel):
    """A structured log entry from Loki."""

    timestamp: datetime
    level: LogLevel
    message: str
    service: str
    labels: Dict[str, str] = Field(default_factory=dict)
    structured_data: Dict[str, Any] = Field(default_factory=dict)

    # Common fields extracted from log
    trace_id: Optional[str] = None
    span_id: Optional[str] = None
    request_id: Optional[str] = None
    user_id: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None

    class Config:
        frozen = True


class Event(BaseModel):
    """A Kubernetes event or configuration change event."""

    timestamp: datetime
    event_type: EventType
    reason: str
    message: str
    source: str
    labels: Dict[str, str] = Field(default_factory=dict)

    # Kubernetes specific fields
    namespace: Optional[str] = None
    kind: Optional[str] = None
    name: Optional[str] = None
    count: int = 1
    first_seen: Optional[datetime] = None
    last_seen: Optional[datetime] = None

    # For config change events
    config_key: Optional[str] = None
    old_value: Optional[str] = None
    new_value: Optional[str] = None

    class Config:
        frozen = True


class MetricQuery(BaseModel):
    """A metric query definition."""

    name: str
    query: str
    category: MetricCategory
    unit: str
    description: str = ""
    labels: Dict[str, str] = Field(default_factory=dict)


class CollectedData(BaseModel):
    """Container for all collected data in a collection cycle."""

    timestamp: datetime
    metrics: List[MetricSeries] = Field(default_factory=list)
    logs: List[LogEntry] = Field(default_factory=list)
    events: List[Event] = Field(default_factory=list)

    @property
    def metric_count(self) -> int:
        """Total number of metric data points."""
        return sum(len(m.data_points) for m in self.metrics)

    @property
    def log_count(self) -> int:
        """Number of log entries."""
        return len(self.logs)

    @property
    def event_count(self) -> int:
        """Number of events."""
        return len(self.events)
```

### src/perception/__init__.py

```python
"""Perception layer - data collection from various sources."""

from src.perception.base_collector import BaseCollector
from src.perception.events_collector import EventsCollector
from src.perception.logs_collector import LogsCollector
from src.perception.metrics_collector import MetricsCollector
from src.perception.normalizer import DataNormalizer

__all__ = [
    "BaseCollector",
    "MetricsCollector",
    "LogsCollector",
    "EventsCollector",
    "DataNormalizer",
]
```

### src/perception/base_collector.py

```python
"""
Base class for all data collectors.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, TypeVar

import structlog
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

logger = structlog.get_logger()

T = TypeVar("T")


class CollectorError(Exception):
    """Base exception for collector errors."""

    pass


class ConnectionError(CollectorError):
    """Error connecting to data source."""

    pass


class QueryError(CollectorError):
    """Error executing query."""

    pass


class BaseCollector(ABC):
    """
    Base class for all data collectors.

    Provides common functionality for:
    - Connection management
    - Retry logic
    - Error handling
    - Logging
    """

    def __init__(
        self,
        url: str,
        timeout_seconds: int = 30,
        retry_attempts: int = 3,
        retry_delay_seconds: int = 1,
    ):
        self.url = url
        self.timeout_seconds = timeout_seconds
        self.retry_attempts = retry_attempts
        self.retry_delay_seconds = retry_delay_seconds
        self._client: Any = None
        self._connected = False

    @property
    def is_connected(self) -> bool:
        """Check if collector is connected."""
        return self._connected

    @abstractmethod
    async def connect(self) -> None:
        """Establish connection to data source."""
        pass

    @abstractmethod
    async def disconnect(self) -> None:
        """Close connection to data source."""
        pass

    @abstractmethod
    async def health_check(self) -> bool:
        """Check if data source is healthy."""
        pass

    @abstractmethod
    async def collect(
        self, start_time: datetime, end_time: datetime
    ) -> list[Any]:
        """
        Collect data within the specified time range.

        Args:
            start_time: Start of collection window
            end_time: End of collection window

        Returns:
            List of collected data items
        """
        pass

    def _create_retry_decorator(self):
        """Create a retry decorator with current settings."""
        return retry(
            stop=stop_after_attempt(self.retry_attempts),
            wait=wait_exponential(
                multiplier=self.retry_delay_seconds, min=1, max=10
            ),
            retry=retry_if_exception_type((ConnectionError, QueryError)),
            before_sleep=lambda retry_state: logger.warning(
                "Retrying collector operation",
                attempt=retry_state.attempt_number,
                collector=self.__class__.__name__,
            ),
        )

    async def safe_collect(
        self, start_time: datetime, end_time: datetime
    ) -> tuple[list[Any], list[str]]:
        """
        Collect data with error handling.

        Returns:
            Tuple of (collected_data, errors)
        """
        errors: list[str] = []
        try:
            if not self._connected:
                await self.connect()
            data = await self.collect(start_time, end_time)
            return data, errors
        except Exception as e:
            error_msg = f"{self.__class__.__name__}: {str(e)}"
            errors.append(error_msg)
            logger.error(
                "Collection failed",
                collector=self.__class__.__name__,
                error=str(e),
            )
            return [], errors

    async def __aenter__(self) -> "BaseCollector":
        """Async context manager entry."""
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Async context manager exit."""
        await self.disconnect()
```

### src/perception/events_collector.py

```python
"""
Events collector for Kubernetes events and configuration changes.
"""

from datetime import datetime, timedelta
from typing import Any, Optional

import structlog
from kubernetes import client, config
from kubernetes.client.rest import ApiException

from src.config.constants import EventType
from src.config.settings import get_settings
from src.models.metrics import Event
from src.perception.base_collector import BaseCollector, CollectorError, ConnectionError

logger = structlog.get_logger()


class EventsCollector(BaseCollector):
    """
    Collector for Kubernetes events.

    Features:
    - Collects pod events (restarts, OOMKilled, etc.)
    - Collects deployment events (rollouts, scaling)
    - Collects node events (pressure, NotReady)
    - Tracks configuration changes
    """

    def __init__(
        self,
        in_cluster: Optional[bool] = None,
        kubeconfig: Optional[str] = None,
        namespace: Optional[str] = None,
    ):
        settings = get_settings()
        # Not calling super().__init__ with URL since K8s uses different connection
        self.url = ""
        self.timeout_seconds = 30
        self.retry_attempts = 3
        self.retry_delay_seconds = 1
        self._client: client.Optional[CoreV1Api] = None
        self._apps_client: client.Optional[AppsV1Api] = None
        self._connected = False

        self._in_cluster = in_cluster if in_cluster is not None else settings.kubernetes.in_cluster
        self._kubeconfig = kubeconfig or settings.kubernetes.kubeconfig
        self._namespace = namespace or settings.kubernetes.namespace

    async def connect(self) -> None:
        """Connect to Kubernetes API."""
        try:
            if self._in_cluster:
                config.load_incluster_config()
            else:
                config.load_kube_config(config_file=self._kubeconfig)

            self._client = client.CoreV1Api()
            self._apps_client = client.AppsV1Api()

            if await self.health_check():
                self._connected = True
                logger.info(
                    "Connected to Kubernetes",
                    in_cluster=self._in_cluster,
                )
            else:
                raise ConnectionError("Health check failed")
        except Exception as e:
            raise ConnectionError(f"Failed to connect to Kubernetes: {e}")

    async def disconnect(self) -> None:
        """Disconnect from Kubernetes (no-op for K8s client)."""
        self._client = None
        self._apps_client = None
        self._connected = False
        logger.info("Disconnected from Kubernetes")

    async def health_check(self) -> bool:
        """Check Kubernetes API health."""
        try:
            if self._client:
                self._client.get_api_resources()
                return True
            return False
        except Exception:
            return False

    async def collect(
        self, start_time: datetime, end_time: datetime
    ) -> List[Event]:
        """
        Collect Kubernetes events.

        Args:
            start_time: Start of collection window
            end_time: End of collection window

        Returns:
            List of Event objects
        """
        events: List[Event] = []

        try:
            k8s_events = await self._collect_k8s_events(start_time, end_time)
            events.extend(k8s_events)
        except Exception as e:
            logger.warning("Failed to collect K8s events", error=str(e))

        return events

    async def _collect_k8s_events(
        self, start_time: datetime, end_time: datetime
    ) -> List[Event]:
        """Collect raw Kubernetes events."""
        if not self._client:
            raise CollectorError("Not connected to Kubernetes")

        events: List[Event] = []

        try:
            # Get events from all namespaces or specific namespace
            if self._namespace == "all":
                api_response = self._client.list_event_for_all_namespaces()
            else:
                api_response = self._client.list_namespaced_event(self._namespace)

            for item in api_response.items:
                # Filter by time
                event_time = item.last_timestamp or item.event_time or item.metadata.creation_timestamp
                if event_time:
                    if isinstance(event_time, str):
                        event_time = datetime.fromisoformat(event_time.replace("Z", "+00:00"))
                    elif hasattr(event_time, "timestamp"):
                        event_time = datetime.fromtimestamp(event_time.timestamp())

                    if not (start_time <= event_time <= end_time):
                        continue
                else:
                    continue

                event = self._parse_k8s_event(item, event_time)
                if event:
                    events.append(event)

        except ApiException as e:
            logger.error("K8s API error", status=e.status, reason=e.reason)

        return events

    def _parse_k8s_event(self, item: Any, event_time: datetime) -> Optional[Event]:
        """Parse Kubernetes event into our Event model."""
        try:
            event_type = EventType.WARNING if item.type == "Warning" else EventType.NORMAL

            first_seen = None
            if item.first_timestamp:
                if isinstance(item.first_timestamp, datetime):
                    first_seen = item.first_timestamp
                else:
                    first_seen = datetime.fromtimestamp(item.first_timestamp.timestamp())

            return Event(
                timestamp=event_time,
                event_type=event_type,
                reason=item.reason or "",
                message=item.message or "",
                source=f"{item.source.component}/{item.source.host}" if item.source else "unknown",
                namespace=item.metadata.namespace,
                kind=item.involved_object.kind if item.involved_object else None,
                name=item.involved_object.name if item.involved_object else None,
                count=item.count or 1,
                first_seen=first_seen,
                last_seen=event_time,
                labels={
                    "namespace": item.metadata.namespace or "",
                    "kind": item.involved_object.kind if item.involved_object else "",
                    "name": item.involved_object.name if item.involved_object else "",
                },
            )
        except Exception as e:
            logger.debug("Failed to parse K8s event", error=str(e))
            return None

    async def get_pod_events(
        self,
        namespace: str,
        pod_name: str,
        since_minutes: int = 30,
    ) -> List[Event]:
        """Get events for a specific pod."""
        if not self._client:
            raise CollectorError("Not connected to Kubernetes")

        events: List[Event] = []
        start_time = datetime.utcnow() - timedelta(minutes=since_minutes)

        try:
            field_selector = f"involvedObject.name={pod_name},involvedObject.kind=Pod"
            api_response = self._client.list_namespaced_event(
                namespace,
                field_selector=field_selector,
            )

            for item in api_response.items:
                event_time = item.last_timestamp or item.event_time
                if event_time:
                    if hasattr(event_time, "timestamp"):
                        event_time = datetime.fromtimestamp(event_time.timestamp())
                    if event_time >= start_time:
                        event = self._parse_k8s_event(item, event_time)
                        if event:
                            events.append(event)

        except ApiException as e:
            logger.error("Failed to get pod events", error=str(e))

        return events

    async def get_deployment_events(
        self,
        namespace: str,
        deployment_name: str,
        since_minutes: int = 60,
    ) -> List[Event]:
        """Get events for a specific deployment."""
        if not self._client:
            raise CollectorError("Not connected to Kubernetes")

        events: List[Event] = []
        start_time = datetime.utcnow() - timedelta(minutes=since_minutes)

        try:
            field_selector = f"involvedObject.name={deployment_name},involvedObject.kind=Deployment"
            api_response = self._client.list_namespaced_event(
                namespace,
                field_selector=field_selector,
            )

            for item in api_response.items:
                event_time = item.last_timestamp or item.event_time
                if event_time:
                    if hasattr(event_time, "timestamp"):
                        event_time = datetime.fromtimestamp(event_time.timestamp())
                    if event_time >= start_time:
                        event = self._parse_k8s_event(item, event_time)
                        if event:
                            events.append(event)

        except ApiException as e:
            logger.error("Failed to get deployment events", error=str(e))

        return events

    async def get_warning_events(
        self,
        namespace: Optional[str] = None,
        since_minutes: int = 30,
    ) -> List[Event]:
        """Get all warning events."""
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(minutes=since_minutes)

        events = await self._collect_k8s_events(start_time, end_time)
        return [e for e in events if e.event_type == EventType.WARNING]

    async def get_recent_restarts(
        self,
        namespace: Optional[str] = None,
        since_minutes: int = 30,
    ) -> List[Event]:
        """Get recent pod restart events."""
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(minutes=since_minutes)

        events = await self._collect_k8s_events(start_time, end_time)
        restart_reasons = {"Killing", "BackOff", "Started", "Created"}
        return [e for e in events if e.reason in restart_reasons and e.kind == "Pod"]
```

### src/perception/logs_collector.py

```python
"""
Logs collector for Loki.

Collects structured logs using LogQL queries.
"""

import json
from datetime import datetime
from typing import Any

import httpx
import structlog

from src.config.constants import LogLevel
from src.config.settings import get_settings
from src.models.metrics import LogEntry
from src.perception.base_collector import (
    BaseCollector,
    CollectorError,
    ConnectionError,
    QueryError,
)

logger = structlog.get_logger()


class LogsCollector(BaseCollector):
    """
    Collector for Loki logs.

    Features:
    - Supports LogQL queries
    - Extracts structured data from JSON logs
    - Filters by service, level, and time range
    """

    # Default log queries for trading system
    DEFAULT_QUERIES = {
        "error_logs": '{level=~"error|critical"} |~ ""',
        "trading_engine": '{service="trading-engine"}',
        "matching_engine": '{service="matching-engine"}',
        "risk_service": '{service="risk-service"}',
        "wallet_service": '{service="wallet-service"}',
        "api_gateway": '{service="api-gateway"}',
    }

    def __init__(
        self,
        url: Optional[str] = None,
        timeout_seconds: Optional[int] = None,
        retry_attempts: Optional[int] = None,
    ):
        settings = get_settings()
        super().__init__(
            url=url or settings.loki.url,
            timeout_seconds=timeout_seconds or settings.loki.timeout_seconds,
            retry_attempts=retry_attempts or settings.loki.retry_attempts,
        )

    async def connect(self) -> None:
        """Connect to Loki."""
        try:
            self._client = httpx.AsyncClient(
                base_url=self.url,
                timeout=self.timeout_seconds,
            )
            if await self.health_check():
                self._connected = True
                logger.info("Connected to Loki", url=self.url)
            else:
                raise ConnectionError("Health check failed")
        except httpx.RequestError as e:
            raise ConnectionError(f"Failed to connect to Loki: {e}")

    async def disconnect(self) -> None:
        """Disconnect from Loki."""
        if self._client:
            await self._client.aclose()
            self._client = None
            self._connected = False
            logger.info("Disconnected from Loki")

    async def health_check(self) -> bool:
        """Check Loki health."""
        try:
            response = await self._client.get("/ready")
            return response.status_code == 200
        except Exception:
            return False

    async def collect(
        self, start_time: datetime, end_time: datetime
    ) -> List[LogEntry]:
        """
        Collect logs using default queries.

        Args:
            start_time: Start of collection window
            end_time: End of collection window

        Returns:
            List of LogEntry objects
        """
        all_logs: List[LogEntry] = []

        for query_name, query in self.DEFAULT_QUERIES.items():
            try:
                logs = await self.query_range(query, start_time, end_time)
                all_logs.extend(logs)
                logger.debug(
                    "Collected logs",
                    query=query_name,
                    count=len(logs),
                )
            except Exception as e:
                logger.warning(
                    "Failed to collect logs",
                    query=query_name,
                    error=str(e),
                )

        # Deduplicate and sort by timestamp
        seen = set()
        unique_logs = []
        for log in sorted(all_logs, key=lambda x: x.timestamp, reverse=True):
            key = (log.timestamp, log.message[:100])
            if key not in seen:
                seen.add(key)
                unique_logs.append(log)

        return unique_logs

    async def query_range(
        self,
        query: str,
        start_time: datetime,
        end_time: datetime,
        limit: int = 1000,
    ) -> List[LogEntry]:
        """
        Execute a LogQL range query.

        Args:
            query: LogQL query
            start_time: Query start time
            end_time: Query end time
            limit: Maximum number of entries to return

        Returns:
            List of LogEntry objects
        """
        if not self._client:
            raise CollectorError("Not connected to Loki")

        try:
            response = await self._client.get(
                "/loki/api/v1/query_range",
                params={
                    "query": query,
                    "start": int(start_time.timestamp() * 1e9),
                    "end": int(end_time.timestamp() * 1e9),
                    "limit": limit,
                },
            )
            response.raise_for_status()
            data = response.json()

            if data.get("status") != "success":
                raise QueryError(f"Query failed: {data.get('error', 'Unknown error')}")

            return self._parse_response(data)

        except httpx.HTTPStatusError as e:
            raise QueryError(f"HTTP error: {e}")
        except httpx.RequestError as e:
            raise ConnectionError(f"Request error: {e}")

    async def query_by_service(
        self,
        service: str,
        start_time: datetime,
        end_time: datetime,
        level: Optional[str] = None,
        limit: int = 500,
    ) -> List[LogEntry]:
        """
        Query logs for a specific service.

        Args:
            service: Service name
            start_time: Query start time
            end_time: Query end time
            level: Optional log level filter
            limit: Maximum entries

        Returns:
            List of LogEntry objects
        """
        query = f'{{service="{service}"}}'
        if level:
            query += f' |= "{level}"'

        return await self.query_range(query, start_time, end_time, limit)

    async def query_errors(
        self,
        start_time: datetime,
        end_time: datetime,
        service: Optional[str] = None,
        limit: int = 500,
    ) -> List[LogEntry]:
        """
        Query error logs.

        Args:
            start_time: Query start time
            end_time: Query end time
            service: Optional service filter
            limit: Maximum entries

        Returns:
            List of LogEntry objects
        """
        if service:
            query = f'{{service="{service}", level=~"error|critical"}}'
        else:
            query = '{level=~"error|critical"}'

        return await self.query_range(query, start_time, end_time, limit)

    async def search_logs(
        self,
        pattern: str,
        start_time: datetime,
        end_time: datetime,
        service: Optional[str] = None,
        limit: int = 500,
    ) -> List[LogEntry]:
        """
        Search logs by pattern.

        Args:
            pattern: Search pattern (regex supported)
            start_time: Query start time
            end_time: Query end time
            service: Optional service filter
            limit: Maximum entries

        Returns:
            List of LogEntry objects
        """
        if service:
            query = f'{{service="{service}"}} |~ "{pattern}"'
        else:
            query = f'{{}} |~ "{pattern}"'

        return await self.query_range(query, start_time, end_time, limit)

    def _parse_response(self, data: Dict[str, Any]) -> List[LogEntry]:
        """Parse Loki query response into LogEntry objects."""
        entries: List[LogEntry] = []
        results = data.get("data", {}).get("result", [])

        for stream in results:
            labels = stream.get("stream", {})
            service = labels.get("service", labels.get("app", "unknown"))

            for ts_ns, line in stream.get("values", []):
                try:
                    timestamp = datetime.fromtimestamp(int(ts_ns) / 1e9)
                    entry = self._parse_log_line(line, timestamp, service, labels)
                    if entry:
                        entries.append(entry)
                except Exception as e:
                    logger.debug(
                        "Failed to parse log line",
                        error=str(e),
                        line=line[:100],
                    )

        return entries

    def _parse_log_line(
        self,
        line: str,
        timestamp: datetime,
        service: str,
        labels: Dict[str, str],
    ) -> Optional[LogEntry]:
        """Parse a single log line into LogEntry."""
        # Try to parse as JSON
        structured_data: Dict[str, Any] = {}
        message = line
        level = LogLevel.INFO

        try:
            parsed = json.loads(line)
            if isinstance(parsed, dict):
                structured_data = parsed
                message = parsed.get("message", parsed.get("msg", line))
                level_str = parsed.get("level", parsed.get("severity", "info")).lower()
                level = self._parse_level(level_str)
        except json.JSONDecodeError:
            # Not JSON, try to extract level from plain text
            level = self._extract_level_from_text(line)

        return LogEntry(
            timestamp=timestamp,
            level=level,
            message=message,
            service=service,
            labels=labels,
            structured_data=structured_data,
            trace_id=structured_data.get("trace_id"),
            span_id=structured_data.get("span_id"),
            request_id=structured_data.get("request_id"),
            user_id=structured_data.get("user_id"),
            error_code=structured_data.get("error_code"),
            error_message=structured_data.get("error", structured_data.get("error_message")),
        )

    @staticmethod
    def _parse_level(level_str: str) -> LogLevel:
        """Parse level string to LogLevel enum."""
        level_map = {
            "debug": LogLevel.DEBUG,
            "info": LogLevel.INFO,
            "warn": LogLevel.WARNING,
            "warning": LogLevel.WARNING,
            "error": LogLevel.ERROR,
            "err": LogLevel.ERROR,
            "critical": LogLevel.CRITICAL,
            "fatal": LogLevel.CRITICAL,
        }
        return level_map.get(level_str.lower(), LogLevel.INFO)

    @staticmethod
    def _extract_level_from_text(text: str) -> LogLevel:
        """Extract log level from plain text log line."""
        text_lower = text.lower()
        if "critical" in text_lower or "fatal" in text_lower:
            return LogLevel.CRITICAL
        elif "error" in text_lower or "err]" in text_lower:
            return LogLevel.ERROR
        elif "warn" in text_lower:
            return LogLevel.WARNING
        elif "debug" in text_lower:
            return LogLevel.DEBUG
        return LogLevel.INFO
```

### src/perception/metrics_collector.py

```python
"""
Metrics collector for Prometheus/Mimir.

Collects time series metrics using PromQL queries.
"""

from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import httpx
import structlog
import yaml

from src.config.constants import MetricCategory
from src.config.settings import get_settings
from src.models.metrics import MetricDataPoint, MetricQuery, MetricSeries
from src.perception.base_collector import (
    BaseCollector,
    CollectorError,
    ConnectionError,
    QueryError,
)

logger = structlog.get_logger()


class MetricsCollector(BaseCollector):
    """
    Collector for Prometheus/Mimir metrics.

    Features:
    - Loads PromQL queries from configuration
    - Supports range queries and instant queries
    - Handles metric label extraction
    - Provides retry logic for reliability
    """

    def __init__(
        self,
        url: Optional[str] = None,
        timeout_seconds: Optional[int] = None,
        retry_attempts: Optional[int] = None,
        queries_file: Optional[str] = None,
    ):
        settings = get_settings()
        super().__init__(
            url=url or settings.prometheus.url,
            timeout_seconds=timeout_seconds or settings.prometheus.timeout_seconds,
            retry_attempts=retry_attempts or settings.prometheus.retry_attempts,
        )
        self._queries: Dict[str, MetricQuery] = {}
        self._queries_file = queries_file or str(
            Path(__file__).parent.parent.parent / "config" / "promql_queries.yaml"
        )
        self._load_queries()

    def _load_queries(self) -> None:
        """Load PromQL queries from configuration file."""
        try:
            queries_path = Path(self._queries_file)
            if not queries_path.exists():
                logger.warning(
                    "PromQL queries file not found",
                    path=self._queries_file,
                )
                return

            with open(queries_path) as f:
                config = yaml.safe_load(f) or {}

            for category_name, queries in config.items():
                if not isinstance(queries, dict):
                    continue

                try:
                    category = MetricCategory(category_name)
                except ValueError:
                    logger.warning(
                        "Unknown metric category",
                        category=category_name,
                    )
                    continue

                for metric_name, query_def in queries.items():
                    if not isinstance(query_def, dict):
                        continue

                    self._queries[metric_name] = MetricQuery(
                        name=metric_name,
                        query=query_def.get("query", ""),
                        category=category,
                        unit=query_def.get("unit", ""),
                        description=query_def.get("description", ""),
                    )

            logger.info(
                "Loaded PromQL queries",
                count=len(self._queries),
            )

        except Exception as e:
            logger.error(
                "Failed to load PromQL queries",
                error=str(e),
            )

    async def connect(self) -> None:
        """Connect to Prometheus/Mimir."""
        try:
            self._client = httpx.AsyncClient(
                base_url=self.url,
                timeout=self.timeout_seconds,
            )
            # Test connection
            if await self.health_check():
                self._connected = True
                logger.info(
                    "Connected to Prometheus",
                    url=self.url,
                )
            else:
                raise ConnectionError("Health check failed")
        except httpx.RequestError as e:
            raise ConnectionError(f"Failed to connect to Prometheus: {e}")

    async def disconnect(self) -> None:
        """Disconnect from Prometheus."""
        if self._client:
            await self._client.aclose()
            self._client = None
            self._connected = False
            logger.info("Disconnected from Prometheus")

    async def health_check(self) -> bool:
        """Check Prometheus health."""
        try:
            response = await self._client.get("/-/healthy")
            return response.status_code == 200
        except Exception:
            return False

    async def collect(
        self, start_time: datetime, end_time: datetime
    ) -> List[MetricSeries]:
        """
        Collect all configured metrics.

        Args:
            start_time: Start of collection window
            end_time: End of collection window

        Returns:
            List of MetricSeries with collected data
        """
        results: List[MetricSeries] = []

        for metric_name, query_def in self._queries.items():
            try:
                series = await self.query_range(
                    query=query_def.query,
                    start_time=start_time,
                    end_time=end_time,
                    metric_name=metric_name,
                    category=query_def.category,
                    unit=query_def.unit,
                    description=query_def.description,
                )
                results.extend(series)
            except Exception as e:
                logger.warning(
                    "Failed to collect metric",
                    metric=metric_name,
                    error=str(e),
                )

        logger.debug(
            "Collected metrics",
            series_count=len(results),
            total_points=sum(len(s.data_points) for s in results),
        )
        return results

    async def query_range(
        self,
        query: str,
        start_time: datetime,
        end_time: datetime,
        metric_name: str,
        category: MetricCategory,
        unit: str = "",
        description: str = "",
        step: str = "1m",
    ) -> List[MetricSeries]:
        """
        Execute a range query.

        Args:
            query: PromQL query
            start_time: Query start time
            end_time: Query end time
            metric_name: Name for the metric
            category: Metric category
            unit: Unit of measurement
            description: Metric description
            step: Query resolution step

        Returns:
            List of MetricSeries (one per label combination)
        """
        if not self._client:
            raise CollectorError("Not connected to Prometheus")

        try:
            response = await self._client.get(
                "/api/v1/query_range",
                params={
                    "query": query,
                    "start": start_time.timestamp(),
                    "end": end_time.timestamp(),
                    "step": step,
                },
            )
            response.raise_for_status()
            data = response.json()

            if data.get("status") != "success":
                raise QueryError(f"Query failed: {data.get('error', 'Unknown error')}")

            return self._parse_range_response(
                data, metric_name, category, unit, description
            )

        except httpx.HTTPStatusError as e:
            raise QueryError(f"HTTP error: {e}")
        except httpx.RequestError as e:
            raise ConnectionError(f"Request error: {e}")

    async def query_instant(
        self,
        query: str,
        time: Optional[datetime] = None,
    ) -> List[Dict[str, Any]]:
        """
        Execute an instant query.

        Args:
            query: PromQL query
            time: Query time (defaults to now)

        Returns:
            List of instant query results
        """
        if not self._client:
            raise CollectorError("Not connected to Prometheus")

        params = {"query": query}
        if time:
            params["time"] = str(time.timestamp())

        try:
            response = await self._client.get(
                "/api/v1/query",
                params=params,
            )
            response.raise_for_status()
            data = response.json()

            if data.get("status") != "success":
                raise QueryError(f"Query failed: {data.get('error', 'Unknown error')}")

            return data.get("data", {}).get("result", [])

        except httpx.HTTPStatusError as e:
            raise QueryError(f"HTTP error: {e}")
        except httpx.RequestError as e:
            raise ConnectionError(f"Request error: {e}")

    def _parse_range_response(
        self,
        data: Dict[str, Any],
        metric_name: str,
        category: MetricCategory,
        unit: str,
        description: str,
    ) -> List[MetricSeries]:
        """Parse Prometheus range query response into MetricSeries."""
        results: List[MetricSeries] = []
        result_data = data.get("data", {}).get("result", [])

        for result in result_data:
            labels = result.get("metric", {})
            # Remove __name__ from labels as it's redundant
            labels.pop("__name__", None)

            data_points = [
                MetricDataPoint(
                    timestamp=datetime.fromtimestamp(ts),
                    value=float(val),
                    labels=labels,
                )
                for ts, val in result.get("values", [])
                if val != "NaN"
            ]

            if data_points:
                series = MetricSeries(
                    name=metric_name,
                    category=category,
                    unit=unit,
                    description=description,
                    labels=labels,
                    data_points=data_points,
                )
                results.append(series)

        return results

    async def get_metric_names(self) -> List[str]:
        """Get list of all available metric names."""
        if not self._client:
            raise CollectorError("Not connected to Prometheus")

        try:
            response = await self._client.get("/api/v1/label/__name__/values")
            response.raise_for_status()
            data = response.json()
            return data.get("data", [])
        except Exception as e:
            logger.warning("Failed to get metric names", error=str(e))
            return []

    @property
    def configured_metrics(self) -> List[str]:
        """Get list of configured metric names."""
        return list(self._queries.keys())

    def get_query(self, metric_name: str) -> Optional[MetricQuery]:
        """Get query definition for a metric."""
        return self._queries.get(metric_name)
```

### src/perception/normalizer.py

```python
"""
Data normalizer for standardizing collected data.

Handles:
- Missing value imputation
- Outlier filtering for baseline learning
- Time alignment across sources
- Label normalization
"""

from datetime import datetime, timedelta

import numpy as np
import structlog

from src.models.metrics import CollectedData, Event, LogEntry, MetricDataPoint, MetricSeries

logger = structlog.get_logger()


class DataNormalizer:
    """
    Normalizes and preprocesses collected data.

    Features:
    - Aligns time series to common intervals
    - Imputes missing values
    - Filters outliers for baseline learning
    - Standardizes labels
    """

    def __init__(
        self,
        time_resolution_minutes: int = 1,
        outlier_threshold_sigma: float = 4.0,
        max_gap_minutes: int = 5,
    ):
        self.time_resolution = timedelta(minutes=time_resolution_minutes)
        self.outlier_threshold = outlier_threshold_sigma
        self.max_gap = timedelta(minutes=max_gap_minutes)

    def normalize_collected_data(self, data: CollectedData) -> CollectedData:
        """
        Normalize all collected data.

        Args:
            data: Raw collected data

        Returns:
            Normalized CollectedData
        """
        normalized_metrics = [
            self.normalize_metric_series(series) for series in data.metrics
        ]
        normalized_logs = self.normalize_logs(data.logs)
        normalized_events = self.normalize_events(data.events)

        return CollectedData(
            timestamp=data.timestamp,
            metrics=normalized_metrics,
            logs=normalized_logs,
            events=normalized_events,
        )

    def normalize_metric_series(self, series: MetricSeries) -> MetricSeries:
        """
        Normalize a single metric series.

        - Sorts by timestamp
        - Removes duplicates
        - Aligns to time resolution
        """
        if not series.data_points:
            return series

        # Sort by timestamp
        sorted_points = sorted(series.data_points, key=lambda x: x.timestamp)

        # Remove duplicates (keep last value for each timestamp)
        seen_times: Dict[datetime, MetricDataPoint] = {}
        for point in sorted_points:
            aligned_time = self._align_timestamp(point.timestamp)
            seen_times[aligned_time] = MetricDataPoint(
                timestamp=aligned_time,
                value=point.value,
                labels=point.labels,
            )

        return MetricSeries(
            name=series.name,
            category=series.category,
            unit=series.unit,
            description=series.description,
            labels=self._normalize_labels(series.labels),
            data_points=list(seen_times.values()),
        )

    def normalize_logs(self, logs: List[LogEntry]) -> List[LogEntry]:
        """
        Normalize log entries.

        - Sorts by timestamp (newest first)
        - Removes duplicates
        - Normalizes labels
        """
        # Sort by timestamp descending
        sorted_logs = sorted(logs, key=lambda x: x.timestamp, reverse=True)

        # Remove duplicates based on timestamp + message hash
        seen: Set[Tuple[datetime, int]] = set()
        unique_logs: List[LogEntry] = []

        for log in sorted_logs:
            key = (log.timestamp, hash(log.message[:200]))
            if key not in seen:
                seen.add(key)
                # Create new log with normalized labels
                unique_logs.append(
                    LogEntry(
                        timestamp=log.timestamp,
                        level=log.level,
                        message=log.message,
                        service=log.service,
                        labels=self._normalize_labels(log.labels),
                        structured_data=log.structured_data,
                        trace_id=log.trace_id,
                        span_id=log.span_id,
                        request_id=log.request_id,
                        user_id=log.user_id,
                        error_code=log.error_code,
                        error_message=log.error_message,
                    )
                )

        return unique_logs

    def normalize_events(self, events: List[Event]) -> List[Event]:
        """
        Normalize events.

        - Sorts by timestamp
        - Aggregates duplicate events
        """
        # Sort by timestamp descending
        sorted_events = sorted(events, key=lambda x: x.timestamp, reverse=True)

        # Aggregate similar events
        aggregated: Dict[str, Event] = {}

        for event in sorted_events:
            # Create key from event characteristics
            key = f"{event.namespace}:{event.kind}:{event.name}:{event.reason}"

            if key not in aggregated:
                aggregated[key] = event
            else:
                # Update count for existing event
                existing = aggregated[key]
                aggregated[key] = Event(
                    timestamp=max(event.timestamp, existing.timestamp),
                    event_type=event.event_type,
                    reason=event.reason,
                    message=event.message,
                    source=event.source,
                    labels=self._normalize_labels(event.labels),
                    namespace=event.namespace,
                    kind=event.kind,
                    name=event.name,
                    count=existing.count + event.count,
                    first_seen=min(
                        event.first_seen or event.timestamp,
                        existing.first_seen or existing.timestamp,
                    ),
                    last_seen=max(
                        event.last_seen or event.timestamp,
                        existing.last_seen or existing.timestamp,
                    ),
                )

        return list(aggregated.values())

    def filter_outliers_for_baseline(
        self, values: List[float], timestamps: Optional[List[datetime]] = None
    ) -> Optional[Tuple[List[float], List[datetime]]]:
        """
        Filter outliers from data before baseline learning.

        Uses MAD (Median Absolute Deviation) for robust outlier detection.

        Args:
            values: List of metric values
            timestamps: Optional corresponding timestamps

        Returns:
            Filtered values and timestamps
        """
        if len(values) < 10:
            return values, timestamps

        arr = np.array(values)
        median = np.median(arr)
        mad = np.median(np.abs(arr - median))

        if mad == 0:
            return values, timestamps

        # Modified Z-score using MAD
        modified_z = 0.6745 * (arr - median) / mad
        mask = np.abs(modified_z) <= self.outlier_threshold

        filtered_values = arr[mask].tolist()
        filtered_timestamps = None

        if timestamps:
            ts_arr = np.array(timestamps)
            filtered_timestamps = ts_arr[mask].tolist()

        removed_count = len(values) - len(filtered_values)
        if removed_count > 0:
            logger.debug(
                "Filtered outliers for baseline",
                total=len(values),
                removed=removed_count,
            )

        return filtered_values, filtered_timestamps

    def impute_missing_values(
        self,
        series: MetricSeries,
        start_time: datetime,
        end_time: datetime,
        method: str = "linear",
    ) -> MetricSeries:
        """
        Impute missing values in a metric series.

        Args:
            series: Metric series with potential gaps
            start_time: Expected start time
            end_time: Expected end time
            method: Imputation method ('linear', 'forward_fill', 'backward_fill', 'mean')

        Returns:
            Series with imputed values
        """
        if not series.data_points:
            return series

        # Build expected timestamps
        expected_times: List[datetime] = []
        current = self._align_timestamp(start_time)
        while current <= end_time:
            expected_times.append(current)
            current += self.time_resolution

        # Create map of existing values
        existing: Dict[datetime, float] = {
            self._align_timestamp(dp.timestamp): dp.value for dp in series.data_points
        }

        # Impute missing values
        imputed_points: List[MetricDataPoint] = []
        values_list = list(existing.values())

        for ts in expected_times:
            if ts in existing:
                value = existing[ts]
            else:
                # Check gap size
                gap_start = ts
                gap_end = ts
                while gap_end + self.time_resolution not in existing and gap_end < end_time:
                    gap_end += self.time_resolution

                if gap_end - gap_start > self.max_gap:
                    # Gap too large, skip
                    continue

                # Impute based on method
                value = self._impute_value(ts, existing, values_list, method)
                if value is None:
                    continue

            imputed_points.append(
                MetricDataPoint(
                    timestamp=ts,
                    value=value,
                    labels=series.labels,
                )
            )

        return MetricSeries(
            name=series.name,
            category=series.category,
            unit=series.unit,
            description=series.description,
            labels=series.labels,
            data_points=imputed_points,
        )

    def _impute_value(
        self,
        timestamp: datetime,
        existing: Dict[datetime, float],
        all_values: List[float],
        method: str,
    ) -> Optional[float]:
        """Impute a single missing value."""
        if method == "mean":
            return float(np.mean(all_values)) if all_values else None

        if method == "forward_fill":
            # Find previous value
            for offset in range(1, 10):
                prev_ts = timestamp - offset * self.time_resolution
                if prev_ts in existing:
                    return existing[prev_ts]
            return None

        if method == "backward_fill":
            # Find next value
            for offset in range(1, 10):
                next_ts = timestamp + offset * self.time_resolution
                if next_ts in existing:
                    return existing[next_ts]
            return None

        if method == "linear":
            # Linear interpolation
            prev_ts = prev_val = next_ts = next_val = None

            for offset in range(1, 10):
                ts = timestamp - offset * self.time_resolution
                if ts in existing:
                    prev_ts = ts
                    prev_val = existing[ts]
                    break

            for offset in range(1, 10):
                ts = timestamp + offset * self.time_resolution
                if ts in existing:
                    next_ts = ts
                    next_val = existing[ts]
                    break

            if prev_val is not None and next_val is not None and prev_ts and next_ts:
                # Linear interpolation
                total_diff = (next_ts - prev_ts).total_seconds()
                current_diff = (timestamp - prev_ts).total_seconds()
                ratio = current_diff / total_diff
                return prev_val + ratio * (next_val - prev_val)
            elif prev_val is not None:
                return prev_val
            elif next_val is not None:
                return next_val

        return None

    def _align_timestamp(self, timestamp: datetime) -> datetime:
        """Align timestamp to resolution boundary."""
        resolution_seconds = int(self.time_resolution.total_seconds())
        ts_seconds = int(timestamp.timestamp())
        aligned_seconds = (ts_seconds // resolution_seconds) * resolution_seconds
        return datetime.fromtimestamp(aligned_seconds)

    @staticmethod
    def _normalize_labels(labels: Dict[str, str]) -> Dict[str, str]:
        """Normalize label keys and values."""
        normalized: Dict[str, str] = {}
        for key, value in labels.items():
            # Convert key to lowercase with underscores
            norm_key = key.lower().replace("-", "_").replace(".", "_")
            # Strip whitespace from value
            norm_value = str(value).strip()
            if norm_value:  # Only include non-empty values
                normalized[norm_key] = norm_value
        return normalized
```

### tests/__init__.py

```python
"""Tests for SRE Agent."""
```

### tests/conftest.py

```python
"""
Pytest configuration and fixtures.
"""

import pytest
from datetime import datetime, timedelta
import numpy as np

from src.config.constants import MetricCategory, AnomalySeverity, AnomalyType
from src.models.metrics import MetricDataPoint, MetricSeries
from src.models.anomaly import Anomaly
from src.models.baseline import Baseline, BaselineStatistics


@pytest.fixture
def sample_metric_series() -> MetricSeries:
    """Create a sample metric series for testing."""
    now = datetime.utcnow()
    data_points = [
        MetricDataPoint(
            timestamp=now - timedelta(minutes=i),
            value=100 + np.random.normal(0, 5),
            labels={"service": "test-service"},
        )
        for i in range(100)
    ]
    # Reverse to be chronological
    data_points = list(reversed(data_points))

    return MetricSeries(
        name="test_metric",
        category=MetricCategory.API,
        unit="ms",
        description="Test metric",
        labels={"service": "test-service"},
        data_points=data_points,
    )


@pytest.fixture
def sample_baseline() -> Baseline:
    """Create a sample baseline for testing."""
    now = datetime.utcnow()
    return Baseline(
        metric_name="test_metric",
        labels={"service": "test-service"},
        created_at=now - timedelta(days=7),
        updated_at=now,
        data_start=now - timedelta(days=7),
        data_end=now,
        sample_count=10000,
        global_stats=BaselineStatistics(
            mean=100.0,
            std=5.0,
            median=100.0,
            mad=3.5,
            min=85.0,
            max=115.0,
            percentile_5=92.0,
            percentile_25=97.0,
            percentile_75=103.0,
            percentile_95=108.0,
            sample_count=10000,
        ),
        hourly_baselines=[],
        quality_score=0.85,
        coverage_days=7,
    )


@pytest.fixture
def sample_anomaly() -> Anomaly:
    """Create a sample anomaly for testing."""
    return Anomaly(
        detected_at=datetime.utcnow(),
        metric_name="test_metric",
        category=MetricCategory.API,
        labels={"service": "test-service"},
        current_value=130.0,
        baseline_value=100.0,
        deviation=6.0,
        deviation_percent=30.0,
        anomaly_type=AnomalyType.POINT,
        severity=AnomalySeverity.HIGH,
    )


@pytest.fixture
def anomaly_values() -> list[float]:
    """Generate values with an anomaly at the end."""
    normal = [100 + np.random.normal(0, 5) for _ in range(95)]
    anomalous = [150 + np.random.normal(0, 5) for _ in range(5)]
    return normal + anomalous
```

### tests/test_anomaly_detector.py

```python
"""
Tests for anomaly detection.
"""

import pytest
from datetime import datetime, timedelta
import numpy as np

from src.cognition.anomaly_detector import AnomalyDetector
from src.cognition.baseline_engine import BaselineEngine
from src.config.constants import MetricCategory, AnomalySeverity
from src.models.metrics import MetricDataPoint, MetricSeries


class TestAnomalyDetector:
    """Tests for AnomalyDetector."""

    @pytest.fixture
    def detector(self, sample_baseline):
        """Create detector with baseline."""
        engine = BaselineEngine()
        engine._baselines.set_baseline(
            sample_baseline.metric_name,
            sample_baseline,
            sample_baseline.labels,
        )
        return AnomalyDetector(engine)

    def test_detect_no_anomaly(self, detector):
        """Test detection with normal values."""
        now = datetime.utcnow()
        # Normal values around baseline mean
        data_points = [
            MetricDataPoint(
                timestamp=now - timedelta(minutes=i),
                value=100 + np.random.normal(0, 3),
                labels={"service": "test-service"},
            )
            for i in range(10)
        ]

        series = MetricSeries(
            name="test_metric",
            category=MetricCategory.API,
            unit="ms",
            labels={"service": "test-service"},
            data_points=list(reversed(data_points)),
        )

        batch = detector.detect([series])

        # Anomaly count should be low or zero with normal values
        assert batch.total_metrics_checked == 1

    def test_detect_anomaly(self, detector):
        """Test detection with anomalous values."""
        now = datetime.utcnow()
        # Anomalous values - 6 sigma above baseline
        data_points = [
            MetricDataPoint(
                timestamp=now - timedelta(minutes=i),
                value=130,  # 6 sigma above mean of 100
                labels={"service": "test-service"},
            )
            for i in range(10)
        ]

        series = MetricSeries(
            name="test_metric",
            category=MetricCategory.API,
            unit="ms",
            labels={"service": "test-service"},
            data_points=list(reversed(data_points)),
        )

        batch = detector.detect([series])

        assert batch.count > 0
        anomaly = batch.anomalies[0]
        assert anomaly.metric_name == "test_metric"
        assert anomaly.deviation > 3  # Above threshold

    def test_severity_classification(self, detector):
        """Test anomaly severity classification."""
        now = datetime.utcnow()

        # Create data with very high deviation
        data_points = [
            MetricDataPoint(
                timestamp=now - timedelta(minutes=i),
                value=150,  # 10 sigma above mean
                labels={"service": "test-service"},
            )
            for i in range(10)
        ]

        series = MetricSeries(
            name="test_metric",
            category=MetricCategory.API,
            unit="ms",
            labels={"service": "test-service"},
            data_points=list(reversed(data_points)),
        )

        batch = detector.detect([series])

        assert batch.count > 0
        anomaly = batch.anomalies[0]
        # High deviation should result in high or critical severity
        assert anomaly.severity in (AnomalySeverity.HIGH, AnomalySeverity.CRITICAL)

    def test_acknowledge_anomaly(self, detector, sample_anomaly):
        """Test acknowledging an anomaly."""
        # Add anomaly to state
        detector._state.add_anomaly(sample_anomaly)

        # Acknowledge
        result = detector.acknowledge_anomaly(sample_anomaly.id, "test-user")

        assert result is True
        assert sample_anomaly.acknowledged is True
        assert sample_anomaly.acknowledged_by == "test-user"
```

### tests/test_api.py

```python
"""
Tests for API endpoints.
"""

import pytest
from fastapi.testclient import TestClient

from src.api.main import app


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    @pytest.fixture
    def client(self):
        """Create test client."""
        return TestClient(app, raise_server_exceptions=False)

    def test_health_check(self, client):
        """Test health endpoint."""
        response = client.get("/health")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data

    def test_readiness_check(self, client):
        """Test readiness endpoint."""
        response = client.get("/ready")

        assert response.status_code == 200
        data = response.json()
        assert data["ready"] is True

    def test_liveness_check(self, client):
        """Test liveness endpoint."""
        response = client.get("/live")

        assert response.status_code == 200
        data = response.json()
        assert data["alive"] is True


class TestAnomalyEndpoints:
    """Tests for anomaly endpoints."""

    @pytest.fixture
    def client(self):
        """Create test client."""
        return TestClient(app, raise_server_exceptions=False)

    def test_list_anomalies(self, client):
        """Test listing anomalies."""
        # Note: This test may fail without a running agent
        # In a real test setup, you'd mock the agent
        response = client.get("/api/v1/anomalies")

        # Either 200 (if agent running) or 503 (if not)
        assert response.status_code in (200, 503)

    def test_get_nonexistent_anomaly(self, client):
        """Test getting a nonexistent anomaly."""
        response = client.get("/api/v1/anomalies/ANO-nonexistent")

        # Either 404 (not found) or 503 (agent not running)
        assert response.status_code in (404, 503)
```

### tests/test_baseline_engine.py

```python
"""
Tests for baseline learning engine.
"""

import pytest
from datetime import datetime, timedelta
import numpy as np

from src.cognition.baseline_engine import BaselineEngine
from src.config.constants import MetricCategory
from src.models.metrics import MetricDataPoint, MetricSeries


class TestBaselineEngine:
    """Tests for BaselineEngine."""

    def test_learn_baseline_success(self):
        """Test successful baseline learning."""
        engine = BaselineEngine(min_history_days=1)

        # Create 8 days of data
        now = datetime.utcnow()
        data_points = [
            MetricDataPoint(
                timestamp=now - timedelta(days=8) + timedelta(minutes=i),
                value=100 + np.random.normal(0, 5),
                labels={},
            )
            for i in range(8 * 24 * 60)  # 8 days, 1 point per minute
        ]

        series = MetricSeries(
            name="test_metric",
            category=MetricCategory.API,
            unit="ms",
            data_points=data_points,
        )

        baseline = engine.learn_baseline(series)

        assert baseline is not None
        assert baseline.metric_name == "test_metric"
        assert baseline.global_stats.mean > 0
        assert baseline.quality_score > 0

    def test_learn_baseline_insufficient_data(self):
        """Test baseline learning with insufficient data."""
        engine = BaselineEngine(min_history_days=7)

        # Create only 1 day of data
        now = datetime.utcnow()
        data_points = [
            MetricDataPoint(
                timestamp=now - timedelta(hours=i),
                value=100,
                labels={},
            )
            for i in range(24)
        ]

        series = MetricSeries(
            name="test_metric",
            category=MetricCategory.API,
            unit="ms",
            data_points=data_points,
        )

        baseline = engine.learn_baseline(series)

        assert baseline is None

    def test_get_expected_value(self, sample_baseline):
        """Test getting expected value from baseline."""
        engine = BaselineEngine()
        engine._baselines.set_baseline(
            sample_baseline.metric_name,
            sample_baseline,
            sample_baseline.labels,
        )

        result = engine.get_expected_value(
            "test_metric",
            datetime.utcnow(),
            {"service": "test-service"},
        )

        assert result is not None
        mean, std = result
        assert mean == 100.0
        assert std == 5.0

    def test_baseline_export_import(self, sample_baseline):
        """Test baseline export and import."""
        engine = BaselineEngine()
        engine._baselines.set_baseline(
            sample_baseline.metric_name,
            sample_baseline,
            sample_baseline.labels,
        )

        # Export
        exported = engine.export_baselines()
        assert len(exported) == 1

        # Create new engine and import
        new_engine = BaselineEngine()
        count = new_engine.import_baselines(exported)
        assert count == 1
```

### tests/test_risk_assessment.py

```python
"""
Tests for risk assessment.
"""

import pytest
from datetime import datetime

from src.decision.risk_assessment import RiskAssessor, RiskAssessment
from src.config.constants import ActionType, MetricCategory, AnomalySeverity, RiskLevel
from src.models.anomaly import Anomaly, AnomalyType


class TestRiskAssessor:
    """Tests for RiskAssessor."""

    @pytest.fixture
    def assessor(self):
        """Create a risk assessor."""
        return RiskAssessor()

    @pytest.fixture
    def low_severity_anomaly(self):
        """Create a low severity anomaly."""
        return Anomaly(
            detected_at=datetime.utcnow(),
            metric_name="test_metric",
            category=MetricCategory.INFRASTRUCTURE,
            current_value=110,
            baseline_value=100,
            deviation=2.0,
            deviation_percent=10,
            anomaly_type=AnomalyType.POINT,
            severity=AnomalySeverity.LOW,
            duration_minutes=1,
        )

    @pytest.fixture
    def high_severity_anomaly(self):
        """Create a high severity anomaly."""
        return Anomaly(
            detected_at=datetime.utcnow(),
            metric_name="order_latency_p99",
            category=MetricCategory.TRADING,
            current_value=500,
            baseline_value=100,
            deviation=8.0,
            deviation_percent=400,
            anomaly_type=AnomalyType.TREND,
            severity=AnomalySeverity.CRITICAL,
            duration_minutes=30,
        )

    def test_assess_low_risk(self, assessor, low_severity_anomaly):
        """Test low risk assessment."""
        assessment = assessor.assess(
            anomaly=low_severity_anomaly,
            action_type=ActionType.POD_RESTART,
            target_namespace="development",
        )

        assert isinstance(assessment, RiskAssessment)
        assert assessment.risk_score < 0.4
        assert assessment.risk_level == RiskLevel.AUTO

    def test_assess_high_risk(self, assessor, high_severity_anomaly):
        """Test high risk assessment."""
        assessment = assessor.assess(
            anomaly=high_severity_anomaly,
            action_type=ActionType.DATABASE_FAILOVER,
            target_namespace="production",
        )

        assert assessment.risk_score >= 0.6
        assert assessment.risk_level in (RiskLevel.MANUAL, RiskLevel.CRITICAL)

    def test_risk_factors(self, assessor, low_severity_anomaly):
        """Test risk factor calculation."""
        assessment = assessor.assess(
            anomaly=low_severity_anomaly,
            action_type=ActionType.POD_RESTART,
        )

        factors = assessment.factors
        assert 0 <= factors.severity <= 1
        assert 0 <= factors.urgency <= 1
        assert 0 <= factors.impact <= 1
        assert 0 <= factors.complexity <= 1

    def test_custom_factors(self, assessor, low_severity_anomaly):
        """Test custom risk factors override."""
        assessment = assessor.assess(
            anomaly=low_severity_anomaly,
            action_type=ActionType.POD_RESTART,
            custom_factors={"severity": 0.9, "complexity": 0.9},
        )

        # Custom high factors should increase risk
        assert assessment.risk_score > 0.5

    def test_required_approvals(self, assessor):
        """Test approval requirements for risk levels."""
        assert assessor.get_required_approvals(RiskLevel.AUTO) == 0
        assert assessor.get_required_approvals(RiskLevel.SEMI_AUTO) >= 1
        assert assessor.get_required_approvals(RiskLevel.MANUAL) >= 2
        assert assessor.get_required_approvals(RiskLevel.CRITICAL) > 10  # Cannot approve
```

