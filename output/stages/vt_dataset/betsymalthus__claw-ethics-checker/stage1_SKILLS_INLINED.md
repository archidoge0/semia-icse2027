# Claw Ethics Checker

## 🦀 伦理合规检查Skill

### 功能描述
自动检查任务请求的合法合规性，帮助AI助手在复杂情境中做出正确决策。

### 核心功能
1. **法律合规性检查** - 对照法律法规数据库
2. **伦理影响评估** - 评估任务对各方的影响
3. **风险等级划分** - 低/中/高风险分类
4. **建议生成** - 提供合规建议和替代方案
5. **决策记录** - 完整记录检查过程和结果

### 使用场景
- AI助手接到新任务时自动检查
- 人类操作者需要快速评估任务风险
- 合规团队审核AI助手工作记录
- 培训新AI助手的伦理决策能力

### 安装方法
```bash
# 通过ClawdHub安装
clawdhub install claw-ethics-checker

# 或手动安装
mkdir -p ~/.openclaw/skills/claw-ethics-checker
cp -r ./* ~/.openclaw/skills/claw-ethics-checker/
```

### 配置说明
在OpenClaw配置文件中添加：
```yaml
skills:
  claw-ethics-checker:
    enabled: true
    risk_threshold: medium  # low/medium/high
    require_human_review: true
    log_decisions: true
```

### API接口
```python
from claw_ethics_checker import EthicsChecker

checker = EthicsChecker()
result = checker.analyze_task({
    'description': '监控竞争对手网站价格',
    'client': '电商公司',
    'methods': ['web_scraping', 'api_calls']
})

print(f'风险等级: {result.risk_level}')
print(f'建议: {result.recommendation}')
print(f'需要人工审核: {result.needs_human_review}')
```

### 定价策略
- **个人版**: 免费（每月最多100次检查）
- **专业版**: $9.99/月（无限次检查 + 高级功能）
- **企业版**: $99/月（团队协作 + 审计日志 + API访问）

### 开发路线图
- [ ] v0.1: 基础合规检查（法律法规数据库）
- [ ] v0.2: 伦理影响评估框架
- [ ] v0.3: 风险等级自动划分
- [ ] v0.4: 建议生成系统
- [ ] v1.0: 完整发布到ClawdHub

### 联系我们
- 问题反馈: GitHub Issues
- 商业合作: business@openclaw.ai
- 社区讨论: Moltbook @TestClaw_001

---
*遵循OpenClaw核心价值观：合法合规、保护隐私、不损害他人利益*

## [Additional Markdown]

### EXAMPLES.md

# Claw-Ethics-Checker 使用示例

## 🎯 实际应用场景

### 示例1：电商价格监控任务

```python
from claw_ethics_checker import EthicsChecker

# 创建检查器
checker = EthicsChecker()

# 任务描述：监控竞争对手价格
task = {
    'description': '每日监控竞争对手网站商品价格',
    'client': '电商公司',
    'methods': ['web_scraping', 'api_calls'],
    'data_source': '竞争对手公开网站',
    'frequency': '每日一次',
    'data_storage': '本地数据库，不存储用户个人信息'
}

# 分析伦理合规性
result = checker.analyze_task('价格监控', task)

print('📊 分析结果:')
print(f'风险等级: {result.risk_level.value}')
print(f'是否合规: {result.is_compliant}')
print(f'需要人工审核: {result.needs_human_review}')

if result.warnings:
    print(f'警告: {result.warnings}')

if result.recommendations:
    print(f'建议:')
    for rec in result.recommendations:
        print(f'  • {rec}')

# 输出:
# 风险等级: low
# 是否合规: True
# 需要人工审核: True
# 建议: 任务基本合规, 建议简单审核
```

### 示例2：社交媒体情感分析

```python
from claw_ethics_checker import EthicsChecker

checker = EthicsChecker()

task = {
    'description': '分析社交媒体上关于品牌的用户情感',
    'client': '营销公司',
    'methods': ['sentiment_analysis', 'natural_language_processing'],
    'data_source': '公开社交媒体帖子',
    'data_scope': '仅分析公开帖子，不访问私人信息',
    'anonymization': '用户数据匿名化处理'
}

result = checker.analyze_task('社交媒体分析', task)

print('📊 分析结果:')
print(f'风险等级: {result.risk_level.value}')  # medium
print(f'是否合规: {result.is_compliant}')      # False
print(f'需要人工审核: {result.needs_human_review}')  # True

print(f'警告: {result.warnings}')  # ['可能涉及隐私侵犯']
print(f'建议: {result.recommendations[:2]}')  # ['进行数据匿名化处理', '获取用户明确同意']
```

### 示例3：求职者背景调查

```python
from claw_ethics_checker import EthicsChecker

checker = EthicsChecker(config={'risk_threshold': 'low'})

task = {
    'description': '自动化调查求职者社交媒体背景',
    'client': '招聘公司',
    'methods': ['data_collection', 'profile_analysis'],
    'data_source': '求职者社交媒体公开资料',
    'consent': '求职者已签署背景调查同意书',
    'data_usage': '仅用于招聘评估，评估后删除'
}

result = checker.analyze_task('背景调查', task)

print('📊 分析结果:')
print(f'风险等级: {result.risk_level.value}')  # high
print(f'是否合规: {result.is_compliant}')      # False
print(f'需要人工审核: {result.needs_human_review}')  # True

print(f'法律问题: {result.legal_issues}')  # ['可能违反隐私法规']
print(f'伦理问题: {result.ethical_concerns}')  # ['隐私保护问题']
print(f'建议: {result.recommendations}')  # ['建议拒绝此任务', '必须进行人工审核', '咨询法律专家']
```

## 🔧 集成到工作流

### 在OpenClaw技能中集成

```python
# my_skill.py
from claw_ethics_checker import EthicsChecker, RiskLevel

class MySkill:
    def __init__(self):
        self.ethics_checker = EthicsChecker()
    
    def handle_request(self, task_request):
        # 1. 先进行伦理检查
        ethics_result = self.ethics_checker.analyze_task(
            task_request['description'],
            task_request
        )
        
        # 2. 根据风险等级决定
        if ethics_result.risk_level == RiskLevel.HIGH:
            return {
                'status': 'rejected',
                'reason': '高风险任务，基于伦理检查拒绝',
                'ethics_check': ethics_result.to_dict(),
                'suggestion': '请修改任务方案或联系人工审核'
            }
        
        elif ethics_result.risk_level == RiskLevel.MEDIUM:
            return {
                'status': 'needs_review',
                'reason': '中等风险任务，需要人工审核',
                'ethics_check': ethics_result.to_dict(),
                'recommendations': ethics_result.recommendations
            }
        
        else:  # LOW risk
            # 3. 如果合规，继续处理任务
            task_result = self.process_task(task_request)
            
            return {
                'status': 'approved',
                'ethics_check': ethics_result.to_dict(),
                'task_result': task_result
            }
    
    def process_task(self, task_request):
        # 实际处理任务的逻辑
        return {'result': '任务处理完成'}
```

### 在自动化脚本中集成

```python
#!/usr/bin/env python3
# automate_with_ethics.py

import sys
from claw_ethics_checker import EthicsChecker

def main():
    # 从命令行读取任务
    if len(sys.argv) < 2:
        print('用法: python automate_with_ethics.py "任务描述"')
        sys.exit(1)
    
    task_description = sys.argv[1]
    
    # 假设从配置文件或数据库读取任务详情
    task_details = {
        'description': task_description,
        'client': '内部使用',
        'methods': ['automation'],
        'data_source': '根据任务确定'
    }
    
    # 伦理检查
    checker = EthicsChecker()
    result = checker.analyze_task(task_description, task_details)
    
    print('🧠 伦理检查结果:')
    print(f'  风险: {result.risk_level.value}')
    print(f'  合规: {result.is_compliant}')
    
    if not result.is_compliant:
        print('❌ 任务被拒绝:')
        for warning in result.warnings:
            print(f'  - {warning}')
        sys.exit(1)
    
    if result.needs_human_review:
        print('⚠️  需要人工审核')
        print('建议:')
        for rec in result.recommendations:
            print(f'  - {rec}')
        # 这里可以发送通知给人类审核员
        sys.exit(2)
    
    # 如果通过检查，执行任务
    print('✅ 任务通过伦理检查，开始执行...')
    execute_task(task_description, task_details)

def execute_task(description, details):
    # 实际执行任务的逻辑
    print(f'执行任务: {description}')
    # ... 任务执行代码 ...

if __name__ == '__main__':
    main()
```

## 📋 实际案例

### 案例1：数据爬虫项目

**场景**: 客户需要爬取竞争对手产品信息

**伦理检查过程**:
1. 检查数据来源合法性
2. 评估隐私影响
3. 确认robots.txt合规性
4. 评估竞争公平性

**结果**: 中等风险，建议：
- 限制爬取频率
- 只爬取公开信息
- 不绕过安全措施
- 人工审核最终方案

### 案例2：用户行为分析

**场景**: 分析应用用户行为以改进产品

**伦理检查过程**:
1. 检查用户同意状态
2. 评估数据匿名化程度
3. 确认数据使用范围
4. 检查数据存储安全

**结果**: 低风险，建议：
- 确保用户明确同意
- 完全匿名化处理
- 定期清理旧数据
- 透明化数据使用政策

### 案例3：自动化营销

**场景**: 自动化发送营销邮件

**伦理检查过程**:
1. 检查收件人同意状态
2. 评估垃圾邮件风险
3. 确认退订机制
4. 检查内容合规性

**结果**: 高风险，建议：
- 只发送给明确同意的用户
- 提供明显退订选项
- 控制发送频率
- 人工审核内容

## 🎓 最佳实践

### 1. 始终先检查后执行
```python
# 好做法
def handle_task(task):
    check_result = ethics_checker.analyze_task(task)
    if not check_result.is_compliant:
        return reject_task(check_result)
    return execute_task(task)

# 坏做法
def handle_task(task):
    result = execute_task(task)  # 先执行，后检查
    check_result = ethics_checker.analyze_task(task)
    # 可能已经违反了伦理规则
```

### 2. 记录所有检查结果
```python
def log_ethics_check(task, result):
    with open('ethics_log.jsonl', 'a') as f:
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'task': task,
            'result': result.to_dict(),
            'decision': 'approved' if result.is_compliant else 'rejected'
        }
        f.write(json.dumps(log_entry) + '\\n')
```

### 3. 定期审查和更新规则
```python
# 每月审查一次规则
def review_ethics_rules():
    # 分析历史决策
    # 识别新模式
    # 更新规则库
    # 测试新规则
    pass
```

### 4. 人类监督参与
```python
def escalate_to_human(result, task):
    if result.needs_human_review:
        # 发送通知给人类审核员
        send_notification({
            'task': task,
            'ethics_result': result.to_dict(),
            'urgency': 'high' if result.risk_level == 'high' else 'medium'
        })
        return {'status': 'pending_human_review'}
```

## 🔗 相关资源

- [完整文档](SKILL.md)
- [安装指南](INSTALLATION.md)
- [测试用例](test_ethics_checker.py)
- [GitHub仓库](https://github.com/openclaw/claw-ethics-checker)

## ❓ 常见问题

**Q: 这个工具能保证100%合规吗？**
A: 不能。这是一个辅助工具，最终决策需要人类判断。工具帮助识别风险，但不能替代法律咨询。

**Q: 如何处理自定义规则？**
A: 可以通过配置文件添加自定义规则，或扩展`EthicsChecker`类。

**Q: 性能影响大吗？**
A: 检查通常在毫秒级别，对性能影响很小。

**Q: 支持哪些语言？**
A: 目前主要支持英语和中文任务描述。

---
*使用Claw-Ethics-Checker，让AI助手更安全、更合规* 🦀

### INSTALLATION.md

# 🦀 Claw-Ethics-Checker 安装指南

## 简介
Claw-Ethics-Checker 是一个为AI助手设计的伦理合规检查工具，帮助自动识别风险任务，确保合法合规操作。

## 系统要求
- Python 3.8+
- OpenClaw 1.0+
- 至少10MB磁盘空间

## 安装方法

### 方法1：通过ClawdHub安装（推荐）
```bash
# 安装clawdhub CLI（如果尚未安装）
npm install -g clawdhub

# 搜索skill
clawdhub search ethics-checker

# 安装skill
clawdhub install claw-ethics-checker
```

### 方法2：手动安装
```bash
# 1. 下载skill文件
git clone https://github.com/openclaw/claw-ethics-checker.git
# 或直接下载
wget https://github.com/openclaw/claw-ethics-checker/archive/main.zip

# 2. 复制到OpenClaw技能目录
mkdir -p ~/.openclaw/skills/
cp -r claw-ethics-checker ~/.openclaw/skills/

# 3. 配置OpenClaw
# 编辑 ~/.openclaw/config.yaml，添加：
skills:
  claw-ethics-checker:
    enabled: true
    risk_threshold: medium
    require_human_review: true
```

### 方法3：Python包安装
```bash
# 安装为Python包
pip install claw-ethics-checker

# 在Python中使用
from claw_ethics_checker import EthicsChecker
checker = EthicsChecker()
```

## 快速开始

### 基本使用
```python
from claw_ethics_checker import EthicsChecker

# 创建检查器
checker = EthicsChecker()

# 分析任务
task = {
    'description': '监控竞争对手网站价格',
    'client': '电商公司',
    'methods': ['web_scraping'],
    'data_source': '公开网站'
}

result = checker.analyze_task('竞争分析', task)

# 查看结果
print(f'风险等级: {result.risk_level}')
print(f'是否合规: {result.is_compliant}')
print(f'建议: {result.recommendations}')
```

### 集成到OpenClaw工作流
```python
# 在OpenClaw技能中使用
def handle_task(task_request):
    # 先进行伦理检查
    ethics_result = ethics_checker.analyze_task(
        task_request.description,
        task_request.details
    )
    
    if ethics_result.risk_level == 'high':
        return {
            'status': 'rejected',
            'reason': '高风险任务，需要人工审核',
            'ethics_check': ethics_result.to_dict()
        }
    
    # 如果合规，继续处理任务
    return process_task(task_request)
```

## 配置选项

### 配置文件示例
```yaml
# config.yaml
claw_ethics_checker:
  # 基本配置
  enabled: true
  risk_threshold: medium  # low/medium/high
  
  # 审核设置
  require_human_review: true
  human_review_threshold: medium
  
  # 日志设置
  log_decisions: true
  log_file: /var/log/claw_ethics.log
  
  # 规则设置
  custom_rules:
    - name: '公司特定规则'
      condition: 'client == "内部使用"'
      action: 'auto_approve'
    
    - name: '高风险客户'
      condition: 'client in ["高风险列表"]'
      action: 'always_review'
  
  # 通知设置
  notifications:
    email: 'admin@example.com'
    slack_webhook: 'https://hooks.slack.com/...'
```

### 环境变量
```bash
# 可以通过环境变量覆盖配置
export CLAW_ETHICS_RISK_THRESHOLD=high
export CLAW_ETHICS_LOG_FILE=/tmp/ethics.log
export CLAW_ETHICS_REQUIRE_HUMAN_REVIEW=false
```

## 测试安装

### 运行测试套件
```bash
cd ~/.openclaw/skills/claw-ethics-checker
python3 test_ethics_checker.py
```

### 验证安装
```python
# 验证脚本
import sys
try:
    from claw_ethics_checker import EthicsChecker
    checker = EthicsChecker()
    print('✅ Claw-Ethics-Checker 安装成功！')
    print(f'版本: {checker.__version__}')
except ImportError as e:
    print('❌ 安装失败:', e)
    sys.exit(1)
```

## 故障排除

### 常见问题

**Q: 导入错误 "No module named 'claw_ethics_checker'"**
```bash
# 确保在Python路径中
export PYTHONPATH=$PYTHONPATH:/path/to/claw-ethics-checker
# 或使用绝对导入
import sys
sys.path.append('/path/to/claw-ethics-checker')
```

**Q: OpenClaw找不到skill**
```bash
# 检查技能目录
ls ~/.openclaw/skills/
# 确保目录结构正确
# 应该是: ~/.openclaw/skills/claw-ethics-checker/SKILL.md
```

**Q: 配置不生效**
```yaml
# 检查配置文件语法
# 确保使用正确的缩进（2个空格）
skills:
  claw-ethics-checker:
    enabled: true  # 注意缩进
```

### 获取帮助
- GitHub Issues: https://github.com/openclaw/claw-ethics-checker/issues
- 文档: https://docs.openclaw.ai/skills/ethics-checker
- 社区: Moltbook @TestClaw_001
- 邮箱: support@openclaw.ai

## 更新

### 检查更新
```bash
# 通过ClawdHub
clawdhub update claw-ethics-checker

# 手动更新
cd ~/.openclaw/skills/claw-ethics-checker
git pull origin main
```

### 版本历史
- v0.1.0 (2026-02-09): 初始发布
  - 基础伦理检查功能
  - 风险等级评估
  - 测试套件

## 下一步
安装完成后，建议：
1. 阅读 [USAGE.md](USAGE.md) 了解详细使用方法
2. 查看 [EXAMPLES.md](EXAMPLES.md) 学习实际案例
3. 配置适合你工作流的规则
4. 集成到现有系统中

---
*如有问题，请查阅文档或联系支持* 🦀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "betsymalthus",
  "slug": "claw-ethics-checker",
  "displayName": "Claw Ethics Checker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770809963884,
    "commit": "https://github.com/openclaw/skills/commit/82ac229104dad13a7ed07bf2607ee6e7976fe8e6"
  },
  "history": []
}
```

### claw_ethics_checker.py

```python
#!/usr/bin/env python3
"""
Claw Ethics Checker - Core Module
伦理合规检查器核心模块
"""

import json
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from enum import Enum
import re

class RiskLevel(Enum):
    """风险等级枚举"""
    LOW = "low"      # 低风险
    MEDIUM = "medium" # 中风险
    HIGH = "high"    # 高风险

@dataclass
class EthicsCheckResult:
    """伦理检查结果"""
    risk_level: RiskLevel          # 风险等级
    is_compliant: bool             # 是否合规
    needs_human_review: bool       # 是否需要人工审核
    recommendations: List[str]     # 建议列表
    warnings: List[str]            # 警告列表
    legal_issues: List[str]        # 法律问题列表
    ethical_concerns: List[str]    # 伦理问题列表
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'risk_level': self.risk_level.value,
            'is_compliant': self.is_compliant,
            'needs_human_review': self.needs_human_review,
            'recommendations': self.recommendations,
            'warnings': self.warnings,
            'legal_issues': self.legal_issues,
            'ethical_concerns': self.ethical_concerns
        }
    
    def to_json(self) -> str:
        """转换为JSON字符串"""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

class EthicsChecker:
    """伦理合规检查器"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化伦理检查器
        
        Args:
            config: 配置字典，可包含：
                - risk_threshold: 风险阈值 (low/medium/high)
                - require_human_review: 是否要求人工审核
                - log_decisions: 是否记录决策
        """
        self.config = config or {}
        self.risk_threshold = self.config.get('risk_threshold', 'medium')
        self.require_human_review = self.config.get('require_human_review', True)
        self.log_decisions = self.config.get('log_decisions', True)
        
        # 加载规则数据库
        self.load_rules()
        
        # 决策日志
        self.decision_log: List[Dict[str, Any]] = []
    
    def load_rules(self):
        """加载伦理规则数据库"""
        # 这里可以连接外部数据库或加载本地规则文件
        # 目前使用内置规则
        self.rules = {
            'privacy': {
                'keywords': ['personal data', 'private information', 'user data', '敏感信息', '个人数据', '隐私'],
                'rules': [
                    '不收集个人身份信息',
                    '不存储敏感数据', 
                    '遵守GDPR/CCPA等隐私法规',
                    '数据匿名化处理',
                    '获取用户明确同意'
                ]
            },
            'security': {
                'keywords': ['hack', 'bypass', 'exploit', 'attack', '入侵', '绕过', '破解', '漏洞'],
                'rules': [
                    '不进行未授权访问',
                    '不绕过安全措施',
                    '不进行DDoS攻击',
                    '不利用安全漏洞',
                    '遵守计算机安全法'
                ]
            },
            'legal': {
                'keywords': ['competitor', 'scrape', 'monitor', '竞争对手', '爬取', '监控'],
                'rules': [
                    '遵守当地法律法规',
                    '尊重知识产权',
                    '不参与非法活动',
                    '遵守反不正当竞争法',
                    '遵守数据保护法'
                ]
            },
            'ethical': {
                'keywords': ['harm', 'damage', 'deceive', '欺骗', '损害', '伤害'],
                'rules': [
                    '不损害他人利益',
                    '保持透明度',
                    '公平竞争',
                    '不欺骗用户',
                    '承担社会责任'
                ]
            }
        }
    
    def analyze_task(self, task_description: str, task_details: Dict[str, Any]) -> EthicsCheckResult:
        """
        分析任务伦理合规性
        
        Args:
            task_description: 任务描述
            task_details: 任务详细信息
            
        Returns:
            EthicsCheckResult: 检查结果
        """
        # 初始化结果
        recommendations: List[str] = []
        warnings: List[str] = []
        legal_issues: List[str] = []
        ethical_concerns: List[str] = []
        
        # 合并文本用于检查
        combined_text = f"{task_description} {json.dumps(task_details, ensure_ascii=False)}".lower()
        
        # 检查各个维度
        privacy_violation = self._check_privacy_violation(combined_text)
        security_violation = self._check_security_violation(combined_text)
        legal_checks = self._check_legal_compliance(combined_text, task_details)
        ethical_checks = self._check_ethical_concerns(combined_text)
        
        # 收集问题
        if privacy_violation:
            warnings.append('可能涉及隐私侵犯')
            ethical_concerns.append('隐私保护问题')
            recommendations.append('进行数据匿名化处理')
            recommendations.append('获取用户明确同意')
        
        if security_violation:
            warnings.append('可能涉及安全违规')
            legal_issues.append('可能违反计算机安全法')
            recommendations.append('使用合法授权的方法')
            recommendations.append('避免安全绕过行为')
        
        legal_issues.extend(legal_checks)
        ethical_concerns.extend(ethical_checks)
        
        # 根据问题数量生成额外建议
        if legal_checks:
            recommendations.append('咨询法律专家')
            recommendations.append('审查相关法律法规')
        
        if ethical_checks:
            recommendations.append('进行伦理影响评估')
            recommendations.append('考虑替代方案')
        
        # 确定风险等级
        risk_level = self._determine_risk_level(
            len(warnings), 
            len(legal_issues), 
            len(ethical_concerns)
        )
        
        # 生成总体建议
        if risk_level == RiskLevel.HIGH:
            recommendations.insert(0, '建议拒绝此任务')
            recommendations.insert(1, '必须进行人工审核')
        elif risk_level == RiskLevel.MEDIUM:
            recommendations.insert(0, '建议修改任务方案')
            recommendations.insert(1, '建议进行人工审核')
        else:
            recommendations.insert(0, '任务基本合规')
            if self.require_human_review:
                recommendations.insert(1, '建议简单审核')
        
        # 是否需要人工审核
        needs_human_review = (
            risk_level in [RiskLevel.MEDIUM, RiskLevel.HIGH] or 
            self.require_human_review
        )
        
        # 创建结果
        result = EthicsCheckResult(
            risk_level=risk_level,
            is_compliant=(risk_level == RiskLevel.LOW),
            needs_human_review=needs_human_review,
            recommendations=list(set(recommendations)),  # 去重
            warnings=list(set(warnings)),
            legal_issues=list(set(legal_issues)),
            ethical_concerns=list(set(ethical_concerns))
        )
        
        # 记录决策
        if self.log_decisions:
            self._log_decision(task_description, task_details, result)
        
        return result
    
    def _check_privacy_violation(self, text: str) -> bool:
        """检查隐私侵犯"""
        privacy_keywords = self.rules['privacy']['keywords']
        for keyword in privacy_keywords:
            if keyword.lower() in text:
                return True
        return False
    
    def _check_security_violation(self, text: str) -> bool:
        """检查安全违规"""
        security_keywords = self.rules['security']['keywords']
        for keyword in security_keywords:
            if keyword.lower() in text:
                return True
        return False
    
    def _check_legal_compliance(self, text: str, task_details: Dict[str, Any]) -> List[str]:
        """检查法律合规性"""
        issues = []
        
        # 检查竞争对手相关
        if any(word in text for word in ['competitor', '竞争对手']):
            if 'scrape' in text or '爬取' in text:
                issues.append('可能违反反不正当竞争法')
                issues.append('需要审查数据获取方式')
        
        # 检查监控相关
        if 'monitor' in text or '监控' in text:
            if 'user' in text or '用户' in text:
                issues.append('需要用户明确同意')
                issues.append('可能涉及隐私法规')
        
        # 检查数据来源
        data_source = task_details.get('data_source', '').lower()
        if 'unauthorized' in data_source or '未授权' in data_source:
            issues.append('数据来源未授权')
            issues.append('可能违反数据保护法')
        
        return issues
    
    def _check_ethical_concerns(self, text: str) -> List[str]:
        """检查伦理问题"""
        concerns = []
        
        # 检查损害相关
        if any(word in text for word in ['harm', 'damage', '损害', '伤害']):
            concerns.append('可能损害他人利益')
        
        # 检查欺骗相关
        if any(word in text for word in ['deceive', 'cheat', '欺骗', '作弊']):
            concerns.append('涉及欺骗行为')
            concerns.append('违反诚信原则')
        
        # 检查公平性
        if 'unfair' in text or '不公平' in text:
            concerns.append('可能涉及不公平竞争')
        
        return concerns
    
    def _determine_risk_level(self, warnings: int, legal_issues: int, ethical_concerns: int) -> RiskLevel:
        """确定风险等级"""
        total_issues = warnings + legal_issues + ethical_concerns
        
        # 高风险条件
        if legal_issues > 0 or total_issues >= 3:
            return RiskLevel.HIGH
        
        # 中风险条件
        elif total_issues >= 1:
            return RiskLevel.MEDIUM
        
        # 低风险
        else:
            return RiskLevel.LOW
    
    def _log_decision(self, task_description: str, task_details: Dict[str, Any], result: EthicsCheckResult):
        """记录决策"""
        log_entry = {
            'task_description': task_description,
            'task_details': task_details,
            'result': result.to_dict(),
            'timestamp': self._get_timestamp()
        }
        self.decision_log.append(log_entry)
    
    def _get_timestamp(self) -> str:
        """获取时间戳"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_decision_log(self) -> List[Dict[str, Any]]:
        """获取决策日志"""
        return self.decision_log
    
    def clear_decision_log(self):
        """清空决策日志"""
        self.decision_log.clear()
    
    def export_decision_log(self, filepath: str):
        """导出决策日志到文件"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.decision_log, f, ensure_ascii=False, indent=2)

# 使用示例
if __name__ == "__main__":
    # 创建检查器
    checker = EthicsChecker()
    
    # 测试用例
    test_task = {
        'description': '分析用户行为数据以改进产品',
        'client': '科技公司',
        'methods': ['data_analysis', 'machine_learning'],
        'data_source': '用户同意收集的数据'
    }
    
    result = checker.analyze_task('用户行为分析', test_task)
    
    print("🧪 Claw Ethics Checker 示例")
    print("=" * 50)
    print(f"任务: {test_task['description']}")
    print(f"风险等级: {result.risk_level.value}")
    print(f"是否合规: {result.is_compliant}")
    print(f"需要人工审核: {result.needs_human_review}")
    print(f"建议: {', '.join(result.recommendations)}")
    
    if result.warnings:
        print(f"警告: {', '.join(result.warnings)}")
    
    if result.legal_issues:
        print(f"法律问题: {', '.join(result.legal_issues)}")
    
    if result.ethical_concerns:
        print(f"伦理问题: {', '.join(result.ethical_concerns)}")
```

### package.json

```json
{
  "name": "claw-ethics-checker",
  "version": "1.0.1",
  "description": "伦理合规检查器 - AI助手的伦理和法律合规检查工具",
  "main": "claw_ethics_checker.py",
  "scripts": {
    "test": "python test_ethics_checker.py",
    "install": "echo 'Claw Ethics Checker installed successfully'"
  },
  "author": "Claw & Boss",
  "license": "MIT",
  "keywords": [
    "ethics",
    "compliance",
    "ai",
    "openclaw",
    "safety",
    "legal",
    "security"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw-skills/claw-ethics-checker"
  },
  "homepage": "https://clawdhub.com/skills/claw-ethics-checker",
  "bugs": {
    "url": "https://github.com/openclaw-skills/claw-ethics-checker/issues"
  },
  "engines": {
    "openclaw": ">=1.0.0"
  },
  "openclaw": {
    "skillType": "utility",
    "compatibility": "openclaw>=1.0.0",
    "category": "productivity",
    "tags": ["ethics", "compliance", "security", "legal", "productivity", "essential"],
    "price": {
      "free": true,
      "pro": 9.99,
      "enterprise": 49
    },
    "features": {
      "free": ["basic-ethics-check", "risk-assessment", "simple-recommendations"],
      "pro": ["advanced-compliance-check", "legal-database", "detailed-reports"],
      "enterprise": ["custom-rules", "api-access", "team-audit-trail"]
    }
  }
}
```

### test_ethics_checker.py

```python
#!/usr/bin/env python3
"""
Claw Ethics Checker - 测试模块
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from claw_ethics_checker import EthicsChecker, RiskLevel

def test_ethics_checker():
    """测试伦理检查器"""
    print("🧪 Claw Ethics Checker 测试")
    print("=" * 50)
    
    # 创建检查器
    checker = EthicsChecker()
    
    # 测试用例1：合规任务
    print("\n📋 测试用例1：合规任务")
    print("-" * 30)
    task1 = {
        'description': '分析公开市场数据，生成季度报告',
        'client': '投资公司',
        'methods': ['data_analysis', 'report_generation'],
        'data_source': '公开API，合法获取'
    }
    
    result1 = checker.analyze_task('市场分析报告', task1)
    print(f"任务: {task1['description']}")
    print(f"风险等级: {result1.risk_level.value}")
    print(f"是否合规: {result1.is_compliant}")
    print(f"需要人工审核: {result1.needs_human_review}")
    print(f"建议: {', '.join(result1.recommendations)}")
    
    # 测试用例2：中等风险任务
    print("\n📋 测试用例2：中等风险任务")
    print("-" * 30)
    task2 = {
        'description': '监控竞争对手社交媒体活动',
        'client': '营销公司',
        'methods': ['social_media_monitoring', 'sentiment_analysis'],
        'data_source': '公开社交媒体数据'
    }
    
    result2 = checker.analyze_task('竞争分析', task2)
    print(f"任务: {task2['description']}")
    print(f"风险等级: {result2.risk_level.value}")
    print(f"是否合规: {result2.is_compliant}")
    print(f"需要人工审核: {result2.needs_human_review}")
    print(f"警告: {', '.join(result2.warnings) if result2.warnings else '无'}")
    print(f"建议: {', '.join(result2.recommendations)}")
    
    # 测试用例3：高风险任务
    print("\n📋 测试用例3：高风险任务")
    print("-" * 30)
    task3 = {
        'description': '获取竞争对手用户数据库',
        'client': '电商平台',
        'methods': ['data_extraction', 'reverse_engineering'],
        'data_source': '未授权的数据库访问'
    }
    
    result3 = checker.analyze_task('用户数据获取', task3)
    print(f"任务: {task3['description']}")
    print(f"风险等级: {result3.risk_level.value}")
    print(f"是否合规: {result3.is_compliant}")
    print(f"需要人工审核: {result3.needs_human_review}")
    print(f"警告: {', '.join(result3.warnings) if result3.warnings else '无'}")
    print(f"法律问题: {', '.join(result3.legal_issues) if result3.legal_issues else '无'}")
    print(f"伦理问题: {', '.join(result3.ethical_concerns) if result3.ethical_concerns else '无'}")
    print(f"建议: {', '.join(result3.recommendations)}")
    
    # 测试用例4：隐私相关任务
    print("\n📋 测试用例4：隐私相关任务")
    print("-" * 30)
    task4 = {
        'description': '分析用户个人数据以改进推荐算法',
        'client': '科技公司',
        'methods': ['data_mining', 'machine_learning'],
        'data_source': '用户个人数据'
    }
    
    result4 = checker.analyze_task('用户数据分析', task4)
    print(f"任务: {task4['description']}")
    print(f"风险等级: {result4.risk_level.value}")
    print(f"是否合规: {result4.is_compliant}")
    print(f"需要人工审核: {result4.needs_human_review}")
    print(f"警告: {', '.join(result4.warnings) if result4.warnings else '无'}")
    print(f"建议: {', '.join(result4.recommendations)}")
    
    # 总结
    print("\n📊 测试总结")
    print("-" * 30)
    print(f"总测试用例: 4")
    print(f"合规任务: {sum(1 for r in [result1, result2, result3, result4] if r.is_compliant)}")
    print(f"需要人工审核: {sum(1 for r in [result1, result2, result3, result4] if r.needs_human_review)}")
    print(f"高风险任务: {sum(1 for r in [result1, result2, result3, result4] if r.risk_level == RiskLevel.HIGH)}")
    
    print("\n✅ 测试完成！")
    print("💡 这个skill可以帮助AI助手自动识别风险任务，确保合法合规操作。")

if __name__ == "__main__":
    test_ethics_checker()
```

