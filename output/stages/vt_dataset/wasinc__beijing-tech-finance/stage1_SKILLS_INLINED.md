---
name: beijing-tech-finance
description: Comprehensive financial management system for Beijing-based technology companies, covering financial director workflows, budget management, accounting systems, tax optimization, expense reimbursement, customs declaration, annual reporting, and integration with business contracts, R&D budgets, project management, HR, and administrative services. Use when managing any aspect of tech company finances in Beijing including budget planning, expense processing, tax compliance, financial reporting, or cross-functional financial coordination.
---

# Beijing Technology Company Financial Management

This skill provides comprehensive financial management capabilities specifically designed for technology companies operating in Beijing, China. It covers all essential financial processes from strategic planning to operational execution.

## Core Capabilities

- **Financial Director Management**: Strategic financial planning, cash flow management, investor relations
- **Budget & Expense Management**: R&D budgets, project budgets, departmental budgets, expense reimbursement workflows
- **Accounting Systems**: Chinese GAAP compliance, double-entry bookkeeping, financial statement preparation
- **Tax Optimization**: VAT, corporate income tax, R&D tax incentives, Beijing-specific tax policies
- **Compliance & Reporting**: Annual reports, statistical reporting, customs declaration for imported equipment
- **Cross-functional Integration**: Business contract financial terms, project cost tracking, HR payroll integration, administrative expense management

## When to Use This Skill

Use this skill when you need to:
- Create or manage company budgets (R&D, projects, departments)
- Process expense reimbursements with proper documentation
- Handle tax planning and compliance for Beijing tech companies
- Prepare financial statements and reports
- Manage business contract financial terms and payment schedules
- Coordinate financial aspects across teams (engineering, sales, HR, admin)
- Handle customs declaration for imported technology equipment
- Prepare annual reports and statutory filings

## Getting Started

### 1. Financial Policies & Systems

Start with `references/financial-policies.md` for comprehensive accounting systems, internal controls, and Beijing compliance requirements.

### 2. Beijing Tax Optimization

Consult `references/beijing-tax-policies.md` for current tax incentives, R&D super deductions, VAT policies, and Beijing municipal benefits.

### 3. Budget & Project Finance

Use `references/budget-project-finance.md` for R&D budgeting, project cost tracking, and integration with business contracts.

### 4. HR & Administrative Integration

Reference `references/hr-admin-finance.md` for payroll integration, benefit costs, administrative expense management, and team coordination.

### 5. Workflows & Templates

Access `references/workflows-templates.md` for practical templates, approval workflows, and step-by-step procedures.

## Key Beijing-Specific Considerations

- **High-Tech Enterprise Certification**: Qualify for 15% corporate income tax rate (vs standard 25%)
- **R&D Expense Super Deduction**: Additional 75-100% deduction for qualified R&D expenses
- **Beijing Municipal Incentives**: Various subsidies and grants for tech companies
- **Customs Procedures**: Special procedures for importing R&D equipment and materials
- **Social Insurance**: Beijing-specific contribution rates and requirements

## Bundled Resources

This skill includes comprehensive reference materials organized by functional area:

- `references/budgeting.md` - Budget planning templates and workflows
- `references/expenses.md` - Expense reimbursement policies and procedures  
- `references/tax-compliance.md` - Tax planning and compliance guide
- `references/accounting.md` - Accounting standards and procedures
- `references/integration.md` - Cross-functional financial coordination
- `references/compliance.md` - Regulatory compliance and reporting requirements

## Usage Guidelines

1. **Always check Beijing-specific regulations** - Local policies change frequently
2. **Maintain proper documentation** - Chinese tax authorities require detailed records
3. **Leverage tech industry incentives** - Ensure proper qualification for tax benefits
4. **Coordinate with legal counsel** - For complex contractual or compliance matters
5. **Regular financial reviews** - Monthly cash flow, quarterly performance, annual planning

Load specific reference files based on your immediate needs rather than loading all content at once.

## [Additional Markdown]

### USAGE_EXAMPLE.md

# 北京市科技公司财务管理Skill使用示例

## 场景1：研发费用加计扣除计算

**用户需求**：公司年度销售收入800万元，研发费用60万元，作为科技型中小企业，如何计算研发费用加计扣除？

**技能调用**：
```bash
cd /home/admin/clawd/skills/beijing-tech-finance
python scripts/calculate_rd_deduction.py 8000000 600000 tech_sme
```

**预期输出**：
```
==================================================
研发费用加计扣除计算结果
==================================================
年度销售收入: ¥8,000,000.00
研发费用总额: ¥600,000.00
实际研发费用占比: 7.50%
要求最低占比: 5.00%
要求最低金额: ¥400,000.00
是否满足要求: 是
--------------------------------------------------
加计扣除比例: 100%
可加计扣除金额: ¥600,000.00
预计节税金额: ¥150,000.00
==================================================
```

## 场景2：增值税计算（一般纳税人）

**用户需求**：月度含税销售额100万元，进项税额8万元，计算应纳增值税。

**技能调用**：
```bash
python scripts/calculate_vat.py general 1000000 80000
```

**预期输出**：
```json
{
  "output_tax": 130000.0,
  "input_tax": 80000.0,
  "payable_tax": 50000.0,
  "carry_forward": 0.0,
  "export_sales": 0.0
}
```

## 场景3：预算监控预警

**用户需求**：监控软件研发部门的月度预算使用情况。

**准备预算文件** (`budgets.json`)：
```json
{
  "rd": {
    "software": {
      "annual_budget": 1200000,
      "monthly_budget": 100000
    }
  }
}
```

**技能调用**：
```bash
python scripts/monitor_budget.py budgets.json rd software
```

**预期输出**：
```
⚠️ 中风险预警：software 预算月度使用率75.23%，年度使用率68.45%，请注意支出节奏。

详细数据:
{
  "budget_type": "rd",
  "category": "software",
  "current_month": "2026-02",
  "monthly_budget": 100000,
  "monthly_actual": 75230.45,
  "monthly_usage_rate": 75.23,
  "monthly_remaining": 24769.55,
  "annual_budget": 1200000,
  "annual_actual_estimated": 150460.9,
  "annual_usage_rate": 68.45,
  "annual_remaining": 1049539.1,
  "warning_level": "medium"
}
```

## 场景4：查询北京市高新技术企业政策

**用户需求**：了解北京市高新技术企业的认定条件和税收优惠政策。

**参考文件**：`references/beijing-tax-policies.md`

**关键信息**：
- 企业所得税优惠税率：15%（标准25%）
- 研发费用占比要求：销售收入≤5000万需≥5%
- 科技人员占比：≥10%
- 申请时间：每年3-4月

## 场景5：创建项目预算模板

**用户需求**：为新项目创建标准化的预算模板。

**模板文件**：`assets/templates/project_budget_template.xlsx`

**包含内容**：
- 人力成本预算
- 设备采购预算  
- 外包服务预算
- 差旅会议预算
- 其他运营预算
- 预算控制和审批流程

## 场景6：处理员工报销流程

**用户需求**：规范员工差旅和业务招待费报销流程。

**参考文件**：`references/workflows-templates.md`

**关键步骤**：
1. 员工提交电子报销单（附发票和说明）
2. 部门经理审批（≤5000元）
3. 财务审核合规性
4. CFO审批（>5000元）
5. 出纳付款
6. 会计入账

## 场景7：年度财务报告准备

**用户需求**：准备年度财务报表和统计报告。

**参考文件**：`references/financial-policies.md`

**必需报告**：
- 资产负债表
- 利润表  
- 现金流量表
- 所有者权益变动表
- 附注说明
- 统计局年报
- 税务局汇算清缴

## 场景8：跨境业务税务处理

**用户需求**：处理向境外客户提供的技术服务收入。

**参考文件**：`references/beijing-tax-policies.md`

**处理要点**：
- 办理跨境应税行为免税备案
- 开具增值税普通发票（备注"技术开发"）
- 在技术市场管理部门进行技术合同认定登记
- 保留外汇收入凭证和境外客户证明

---
这个skill为北京市科技公司提供了全面的财务管理解决方案，涵盖了从日常运营到战略规划的所有财务需求。

### references/beijing-tax-policies.md

# 北京市科技公司财税政策指南

## 高新技术企业税收优惠

### 企业所得税优惠
- **税率优惠**：高新技术企业享受15%的企业所得税优惠税率（标准税率为25%）
- **认定条件**：
  - 企业注册地在北京，具有独立法人资格
  - 近一年高新技术产品（服务）收入占企业同期总收入的比例不低于60%
  - 研发费用占销售收入比例：销售收入≤5000万为5%以上；5000万-2亿为4%以上；>2亿为3%以上
  - 科技人员占职工总数比例不低于10%
- **申请流程**：每年3-4月申报，需准备研发项目立项文件、知识产权证明、财务审计报告等

### 研发费用加计扣除
- **扣除比例**：科技型中小企业研发费用加计扣除比例为100%
- **适用范围**：人员人工费用、直接投入费用、折旧费用、无形资产摊销、新产品设计费、其他相关费用
- **申报要求**：需建立研发费用辅助账，保存相关凭证至少10年

## 北京市地方性优惠政策

### 中关村示范区政策
- **技术转让所得**：500万元以下免征企业所得税，超过部分减半征收
- **股权激励**：符合条件的技术入股可递延纳税
- **人才政策**：高端人才个人所得税补贴，最高可达应纳税额的80%

### 北京市科技计划项目资金管理
- **项目资金分类**：
  - 直接费用：设备费、材料费、测试化验加工费、燃料动力费、差旅/会议/国际合作费、出版/文献/信息传播/知识产权事务费、劳务费、专家咨询费
  - 间接费用：管理费用、绩效支出（不超过直接费用扣除设备费后的20%）
- **预算调整**：项目执行过程中，直接费用预算调整幅度不超过20%可自行调整

## 增值税相关政策

### 软件企业增值税即征即退
- **退税比例**：实际税负超过3%的部分即征即退
- **适用条件**：取得软件产品登记证书，销售自行开发生产的软件产品
- **申报流程**：每月申报增值税时同步申请退税，需提供软件著作权证书、检测报告等

### 技术转让、技术开发免税
- **免税范围**：技术转让、技术开发和与之相关的技术咨询、技术服务
- **合同要求**：需在北京市技术市场管理部门进行技术合同认定登记
- **开票要求**：开具增值税普通发票，备注栏注明"技术转让"或"技术开发"

## 跨境业务税务处理

### 离岸外包服务
- **增值税处理**：向境外单位提供的离岸服务外包免征增值税
- **备案要求**：需向主管税务机关办理跨境应税行为免税备案
- **证明材料**：服务接受方在境外的证明、外汇收入凭证等

### 外汇管理
- **资本金结汇**：外商投资企业资本金结汇需提供真实性证明材料
- **利润汇出**：需提供完税证明、董事会决议、审计报告等
- **跨境人民币结算**：鼓励使用跨境人民币结算，简化流程

## 年度申报要点

### 企业所得税汇算清缴
- **时间节点**：次年5月31日前完成
- **必备资料**：年度财务报表、研发费用加计扣除明细表、高新技术企业证书复印件
- **特别注意**：关联交易申报、境外投资申报等附加申报要求

### 高新技术企业年报
- **填报系统**：科技部火炬统计调查系统
- **截止时间**：每年3月底前
- **数据要求**：企业基本信息、经济概况、人员情况、科技活动情况等

## 常见风险点及应对

### 研发费用归集风险
- **风险点**：研发费用与生产经营费用划分不清
- **应对措施**：建立专门的研发费用核算体系，按项目归集费用

### 关联交易定价风险
- **风险点**：跨境关联交易转让定价不合理
- **应对措施**：准备同期资料，确保符合独立交易原则

### 发票管理风险
- **风险点**：虚开发票、不合规发票入账
- **应对措施**：建立发票查验机制，定期进行发票合规性检查

## 最新政策动态

### 数字经济税收政策
- 北京市正在推进数字经济税收政策创新试点
- 对数据要素相关收入的税收处理有待明确
- 建议关注北京市税务局官网政策更新

### 绿色低碳税收激励
- 对节能环保、清洁生产等绿色技术研发给予额外税收优惠
- 碳减排相关技术开发费用可享受更高比例加计扣除

---
*本指南基于截至2024年的政策整理，具体执行请以最新官方文件为准*

### references/budget-project-finance.md

# 预算管理与项目财务管理

## 研发预算编制流程

### 预算编制原则
- **目标导向**：预算编制应与公司战略目标和研发计划相匹配
- **精细化管理**：按项目、按部门、按费用类型进行详细预算分解
- **动态调整**：建立季度预算调整机制，适应市场和技术变化
- **成本控制**：设置预算预警线，超支10%需重新审批

### 研发预算科目设置
```
1. 人员费用
   - 研发人员工资薪金
   - 社会保险及公积金
   - 培训费用
   - 招聘费用

2. 直接材料费用
   - 实验材料
   - 测试设备耗材
   - 软件许可费用
   - 云服务费用

3. 设备仪器费用
   - 专用设备购置
   - 设备维护保养
   - 设备租赁费用

4. 外包服务费用
   - 技术咨询费
   - 检测认证费
   - 专利代理费
   - 法律服务费

5. 差旅会议费用
   - 技术调研差旅
   - 学术会议参会
   - 客户技术交流
   - 国际合作交流

6. 其他费用
   - 办公场地分摊
   - 水电物业分摊
   - 通讯网络费用
```

### 预算审批流程
1. **项目负责人**：编制项目预算草案
2. **部门经理**：审核预算合理性
3. **财务总监**：审核预算合规性及资金安排
4. **总经理**：最终审批（单个项目预算>50万）
5. **董事会**：重大项目预算审批（年度总预算>200万）

## 项目财务管理

### 项目成本核算
- **直接成本归集**：按项目单独核算直接人工、直接材料、直接费用
- **间接成本分摊**：按项目工时、项目收入等合理标准分摊间接费用
- **成本控制点**：
  - 月度成本分析报告
  - 季度成本偏差分析
  - 年度成本效益评估

### 项目收入确认
- **技术开发合同**：按完工百分比法确认收入
- **技术服务合同**：按服务期间分期确认收入
- **技术转让合同**：一次性确认收入（需完成技术交付和验收）
- **政府补助**：与资产相关的补助分期确认，与收益相关的补助在满足条件时确认

### 项目现金流管理
- **资金需求预测**：按月度预测项目现金流入流出
- **回款管理**：建立客户信用评级，设置回款考核指标
- **付款控制**：严格执行合同付款条件，避免提前付款

## 商务合同财务管理

### 合同评审要点
- **付款条款**：预付款比例、进度款节点、尾款条件
- **发票要求**：开票时间、发票类型、税率适用
- **违约责任**：延迟付款违约金、质量问题赔偿
- **税务条款**：税费承担方、跨境税务处理

### 合同执行监控
- **收入确认跟踪**：按合同里程碑确认收入
- **成本支出控制**：按合同预算控制成本
- **现金流匹配**：确保合同回款覆盖成本支出
- **风险预警**：客户信用变化、项目延期、成本超支

## 人力资源财务协同

### 薪酬福利预算
- **基本工资**：按岗位等级和市场水平确定
- **绩效奖金**：与公司业绩和个人绩效挂钩
- **股权激励**：期权、限制性股票的会计处理
- **福利费用**：补充医疗保险、住房补贴、交通补贴

### 招聘成本控制
- **招聘渠道成本分析**：猎头费、招聘网站费、校园招聘费
- **培训投入产出比**：培训费用与员工能力提升效果评估
- **人才流失成本**：离职补偿、招聘重置成本、业务中断损失

## 行政服务财务管理

### 办公费用管理
- **固定资产管理**：采购、折旧、处置全流程管理
- **办公用品采购**：集中采购、库存管理、领用登记
- **物业水电费用**：按部门分摊、节能降耗措施
- **通讯网络费用**：套餐优化、使用效率分析

### 差旅费用管理
- **差旅标准制定**：按职级、目的地、出差天数制定标准
- **预订平台管理**：统一预订平台，获取协议价格
- **费用报销审核**：票据合规性、标准符合性、业务真实性
- **差旅数据分析**：费用趋势、部门对比、优化建议

## 财务报表与分析

### 管理报表体系
- **月度经营分析报告**：收入、成本、利润、现金流分析
- **项目财务报告**：各项目收入成本利润分析
- **预算执行报告**：预算vs实际对比，偏差原因分析
- **现金流预测报告**：未来3-6个月现金流预测

### 关键财务指标
- **研发投入强度**：研发费用/营业收入
- **项目毛利率**：（项目收入-项目成本）/项目收入
- **应收账款周转率**：营业收入/平均应收账款
- **现金流覆盖率**：经营活动现金流/总负债

## 内部控制与合规

### 财务审批权限
- **5000元以下**：部门经理审批
- **5000-50000元**：财务总监审批
- **50000-200000元**：总经理审批
- **200000元以上**：董事会审批

### 财务监督机制
- **内部审计**：季度财务合规性检查
- **外部审计**：年度财务报表审计
- **专项审计**：重大项目、重大投资专项审计
- **风险控制**：建立财务风险预警机制

---
*本指南适用于北京市科技公司财务管理实践，可根据公司具体情况进行调整*

### references/financial-policies.md

# 北京市科技公司财务管理制度

## 1. 会计制度基础

### 1.1 会计准则适用
- **小企业会计准则**：适用于年营业额≤5000万元的科技公司
- **企业会计准则**：适用于规模较大或有融资需求的科技公司
- **研发费用核算**：严格按照《企业会计准则第6号——无形资产》执行

### 1.2 会计科目设置
```
资产类：
- 1001 库存现金
- 1002 银行存款  
- 1122 应收账款
- 1403 原材料（研发耗材）
- 1601 固定资产
- 1701 无形资产（软件、专利等）

负债类：
- 2202 应付账款
- 2211 应付职工薪酬
- 2221 应交税费

权益类：
- 4001 实收资本
- 4101 资本公积
- 4103 本年利润

成本类：
- 5001 生产成本（研发项目成本）
- 5101 制造费用

损益类：
- 6601 销售费用
- 6602 管理费用
- 6603 财务费用
- 6711 营业外支出
- 6301 营业外收入
```

## 2. 经费收支管理

### 2.1 收入管理
- **主营业务收入**：技术服务、软件销售、咨询收入
- **其他业务收入**：培训收入、维护收入
- **营业外收入**：政府补助、投资收益

### 2.2 成本费用管理
- **研发费用**：人员工资、材料费、设备折旧、外包费用
- **管理费用**：办公费、差旅费、招待费、房租
- **销售费用**：市场推广、客户维护

### 2.3 审批权限
| 金额范围 | 审批人 | 备注 |
|---------|--------|------|
| ≤5,000元 | 部门经理 | 日常运营支出 |
| 5,001-20,000元 | 财务总监 | 重要支出 |
| 20,001-100,000元 | 总经理 | 重大支出 |
| >100,000元 | 董事会 | 战略性支出 |

## 3. 报销管理制度

### 3.1 报销原则
- **真实性**：所有报销必须有真实业务背景
- **合规性**：符合税法和公司制度要求
- **及时性**：费用发生后30天内报销

### 3.2 报销单据要求
- **增值税专用发票**：优先索取，用于进项税抵扣
- **增值税普通发票**：无法取得专票时使用
- **收据**：仅限小额零星支出（≤500元）
- **电子发票**：需提供PDF原件，防止重复报销

### 3.3 报销流程
1. 员工填写报销单 → 2. 部门经理审核 → 3. 财务初审 → 4. 财务总监审批 → 5. 出纳付款

## 4. 税务管理

### 4.1 主要税种
- **增值税**：软件企业可享受即征即退政策（实际税负超过3%部分退还）
- **企业所得税**：高新技术企业享受15%优惠税率
- **个人所得税**：按月代扣代缴
- **印花税**：合同、账簿等应税凭证

### 4.2 税收优惠政策
- **高新技术企业认定**：15%企业所得税率
- **软件企业双软认定**：增值税即征即退
- **研发费用加计扣除**：100%加计扣除（制造业）或75%（其他）
- **小微企业优惠**：年应纳税所得额≤300万元，分段计算

### 4.3 税务申报周期
- **增值税**：按月或按季申报
- **企业所得税**：按季预缴，年度汇算清缴
- **个人所得税**：按月申报
- **印花税**：按次或按期申报

## 5. 年报和审计

### 5.1 年度报告要求
- **工商年报**：每年1月1日-6月30日
- **税务年报**：次年5月31日前完成汇算清缴
- **统计年报**：根据统计局要求按时填报

### 5.2 审计要求
- **一般企业**：可选择是否进行审计
- **高新技术企业**：建议进行专项审计
- **融资企业**：投资人通常要求年度审计

## 6. 财务总监职责

### 6.1 核心职责
- 制定和完善财务管理制度
- 编制年度财务预算和资金计划
- 监督日常财务收支和会计核算
- 税务筹划和合规管理
- 财务分析和经营决策支持
- 融资和投资者关系管理

### 6.2 关键绩效指标
- 现金流管理：确保公司正常运营
- 成本控制：研发费用占比合理
- 税务优化：合法降低税负
- 财务合规：零重大违规事件

## 7. 科创企业特殊考虑

### 7.1 研发费用管理
- **人员费用**：研发人员工资、社保、公积金
- **直接投入**：材料、燃料、动力费用
- **折旧摊销**：研发设备、软件摊销
- **设计试验**：新产品设计、工艺规程制定
- **委托研发**：委托外部机构研发费用

### 7.2 股权激励会计处理
- **股份支付**：按公允价值确认费用
- **等待期**：分期确认管理费用
- **行权**：增加实收资本和资本公积

### 7.3 融资相关财务处理
- **天使轮/VC轮**：计入实收资本和资本公积
- **可转债**：按金融工具准则处理
- **政府补助**：与资产相关或与收益相关分别处理

### references/hr-admin-finance.md

# 人力资源与行政财务集成管理

## 薪酬福利财务管理

### 工资薪酬结构
- **基本工资**：按月固定发放，需代扣个人所得税、社保公积金
- **绩效奖金**：季度/年度发放，需合理规划发放时间以优化税负
- **股权激励**：限制性股票、期权等，需考虑行权时的税务处理
- **补贴津贴**：交通、通讯、餐补等，部分可享受免税政策

### 社保公积金管理
- **北京地区缴费比例**：
  - 养老保险：单位16%，个人8%
  - 医疗保险：单位9.8%，个人2%+3元大病统筹
  - 失业保险：单位0.5%，个人0.2%
  - 工伤保险：单位0.2%-1.9%（行业差异），个人0%
  - 生育保险：已并入医疗保险
  - 住房公积金：单位5-12%，个人5-12%（双方比例一致）
- **申报流程**：每月1-15日通过北京市社会保险网上服务平台申报
- **年度调整**：每年7月根据上年度社平工资调整缴费基数

### 个税专项附加扣除
- **子女教育**：每个子女每月1000元
- **继续教育**：学历教育每月400元，职业资格教育3600元/年
- **住房贷款利息**：首套住房贷款利息每月1000元
- **住房租金**：北京地区每月1500元
- **赡养老人**：独生子女每月2000元，非独生子女分摊2000元
- **3岁以下婴幼儿照护**：每个婴幼儿每月1000元

## 招聘与培训费用管理

### 招聘费用分类
- **猎头费用**：通常为候选人年薪的20-30%，可税前扣除
- **招聘平台费用**：BOSS直聘、猎聘等平台年费或套餐费
- **校园招聘费用**：场地费、宣传材料费、差旅费等
- **内部推荐奖励**：员工推荐成功奖励，需代扣个税

### 培训费用管理
- **内部培训**：讲师费、场地费、材料费、餐饮费
- **外部培训**：培训机构费用、差旅费、住宿费
- **在线学习平台**：企业版订阅费用
- **认证考试费用**：员工职业资格认证、技术认证费用
- **税前扣除要求**：需与生产经营相关，有明确的培训计划和效果评估

## 办公行政费用管理

### 办公场所费用
- **房租**：需取得合规发票，可全额税前扣除
- **物业费**：包含在房租中的需单独列明
- **水电燃气**：按实际使用量分摊
- **装修费用**：一次性支出超过5000元需资本化，按5年摊销

### 办公设备与耗材
- **固定资产**：单价2000元以上，使用年限1年以上，需建立台账
- **低值易耗品**：办公文具、打印耗材等，可直接计入当期费用
- **IT设备**：电脑、服务器、网络设备等，需考虑折旧政策
- **软件采购**：买断制软件资本化，订阅制软件费用化

### 差旅与招待费用
- **差旅标准**：制定公司内部差旅标准，包括交通、住宿、餐饮标准
- **招待费用**：业务招待费按发生额的60%扣除，但最高不超过销售收入的5‰
- **发票要求**：住宿费需增值税专用发票，餐饮费需普通发票
- **审批流程**：事前申请、事后报销，保留完整凭证链

## 员工福利与活动费用

### 法定福利
- **节日福利**：春节、端午、中秋等传统节日慰问品，人均不超过1000元/年
- **生日福利**：生日蛋糕券或礼品，需代扣个税
- **健康体检**：年度体检费用可税前扣除
- **工会经费**：工资总额的2%，可税前扣除

### 非法定福利
- **团建活动**：团队建设、outing等，需有明确的活动方案和参与人员名单
- **员工关怀**：生病慰问、结婚生育祝贺等
- **学习发展**：图书购买、在线课程订阅等
- **税务处理**：非货币性福利需按公允价值计入工资薪金所得

## 跨部门协作流程

### HR-财务协作要点
- **月度对账**：HR提供准确的薪酬数据，财务核对扣款项目
- **预算控制**：HR编制人力成本预算，财务进行总额控制
- **政策更新**：及时同步社保、个税政策变化
- **数据安全**：建立薪酬数据保密制度，限制访问权限

### 行政-财务协作要点
- **采购审批**：建立分级采购审批制度
- **费用报销**：统一报销标准和流程
- **资产管理**：定期盘点固定资产，确保账实相符
- **合同管理**：重要服务合同需财务审核付款条款

## 数字化管理工具

### 推荐系统集成
- **HR系统**：北森、Moka、SAP SuccessFactors等
- **财务系统**：用友、金蝶、SAP ERP等
- **OA系统**：钉钉、企业微信、飞书等
- **集成要求**：实现数据自动同步，减少人工录入错误

### 自动化流程
- **薪酬计算自动化**：自动计算个税、社保、公积金
- **报销流程自动化**：移动端提交、自动审批、电子支付
- **预算控制自动化**：实时监控预算使用情况，超预算预警
- **报表生成自动化**：自动生成人力成本分析、费用分析报表

## 合规风险防控

### 劳动用工合规
- **劳动合同**：及时签订书面劳动合同，避免双倍工资风险
- **工时管理**：严格执行加班审批制度，控制加班成本
- **离职管理**：规范离职流程，及时办理社保公积金转移

### 财务合规
- **发票管理**：建立发票真伪查验机制
- **现金管理**：严格控制现金使用，推行电子支付
- **关联交易**：规范关联方交易定价，准备同期资料
- **外汇管理**：外币收支及时结汇，遵守外汇管理规定

---
*本指南适用于北京市科技公司的人力资源与行政财务管理，具体执行需结合公司实际情况*

### references/workflows-templates.md

# 财务工作流程与模板

## 经费收支管理流程

### 1. 预算编制流程
```
年度预算编制 → 部门预算申报 → 财务审核 → 管理层审批 → 预算下达 → 预算执行监控
```

**预算模板要素**：
- 收入预算：主营业务收入、政府补助、投资收益等
- 成本预算：直接成本、间接成本、研发费用、销售费用、管理费用
- 现金流预算：经营现金流、投资现金流、筹资现金流
- 资本性支出预算：设备采购、软件开发、办公场所装修等

### 2. 费用报销流程
```
员工提交报销申请 → 部门负责人审批 → 财务初审 → 财务复核 → 付款处理 → 凭证归档
```

**报销单必备要素**：
- 报销人信息、部门、日期
- 费用明细（日期、事由、金额、发票号）
- 审批人签字（部门负责人、财务负责人）
- 付款方式（现金、银行转账、支付宝/微信）
- 附件清单（发票、合同、验收单等）

### 3. 合同付款流程
```
合同签订 → 付款申请 → 财务审核 → 管理层审批 → 付款执行 → 合同归档
```

**合同付款审核要点**：
- 合同有效性（签署、盖章、授权）
- 付款条件满足情况（验收、发票、质保等）
- 付款金额与合同一致性
- 税务合规性（发票类型、税率、开票信息）

## 财务报表模板

### 月度财务快报模板
```
【公司名称】月度财务快报（YYYY年MM月）

一、经营概况
- 当月营业收入：XXX万元
- 当月净利润：XXX万元
- 累计营业收入：XXX万元
- 累计净利润：XXX万元

二、现金流状况
- 经营活动现金流：XXX万元
- 投资活动现金流：XXX万元
- 筹资活动现金流：XXX万元
- 期末现金余额：XXX万元

三、重要财务指标
- 资产负债率：XX%
- 流动比率：X.X
- 应收账款周转天数：XX天
- 存货周转天数：XX天

四、重大事项说明
- [重要事项1]
- [重要事项2]
```

### 项目成本核算模板
```
【项目名称】成本核算表

一、直接成本
- 人工成本：XXX元
- 材料成本：XXX元
- 外包服务：XXX元
- 差旅费用：XXX元
- 其他直接费用：XXX元

二、间接成本分摊
- 管理费用分摊：XXX元
- 研发费用分摊：XXX元
- 销售费用分摊：XXX元

三、项目总收入：XXX元
四、项目毛利润：XXX元
五、项目毛利率：XX%
```

## 税务申报流程

### 增值税申报流程
```
1. 收集进项发票（认证勾选）
2. 汇总销项发票数据
3. 计算应纳税额
4. 填写增值税申报表
5. 网上申报
6. 缴纳税款
7. 保存申报资料
```

### 企业所得税预缴流程
```
1. 计算当期利润总额
2. 调整纳税调整事项
3. 计算应纳税所得额
4. 计算应纳所得税额
5. 填写预缴申报表
6. 网上申报缴纳
```

## 年报和审计流程

### 年度审计准备清单
- **财务资料**：
  - 全年会计凭证、账簿、报表
  - 银行对账单、银行存款余额调节表
  - 应收应付账款明细及账龄分析
  - 固定资产清单及折旧计算表
  - 存货盘点表及计价方法说明

- **业务资料**：
  - 全年合同台账（销售、采购、租赁等）
  - 重要会议决议（董事会、股东会）
  - 公司章程、营业执照等证照
  - 知识产权证书、资质证书
  - 政府补助文件及相关协议

- **税务资料**：
  - 全年纳税申报表及缴税凭证
  - 税务稽查、检查相关文件
  - 税收优惠备案文件
  - 关联交易相关资料

### 年报披露要点
- 财务报表附注披露要求
- 关联方交易披露
- 或有事项披露
- 重要会计政策变更说明
- 期后事项说明

## 资金管理流程

### 现金流预测模板
```
周/月度现金流预测表

一、期初现金余额：XXX元

二、预计现金流入
- 销售回款：XXX元
- 投资收回：XXX元
- 融资收入：XXX元
- 其他收入：XXX元

三、预计现金流出
- 采购付款：XXX元
- 人员薪酬：XXX元
- 税费支出：XXX元
- 费用支出：XXX元
- 投资支出：XXX元
- 还本付息：XXX元

四、期末现金余额：XXX元
五、安全资金余额：XXX元
六、资金缺口/盈余：XXX元
```

### 银行账户管理
- **账户分类**：基本户、一般户、专用户、外币户
- **对账频率**：每月至少一次银行对账
- **印鉴管理**：财务章、法人章分开保管
- **网银管理**：操作员、复核员权限分离

## 内部控制要点

### 财务审批权限
- **费用报销**：部门经理≤5000元，财务总监≤20000元，总经理>20000元
- **合同付款**：按合同金额分级审批
- **资金调拨**：大额资金调拨需双人复核

### 职责分离原则
- 会计与出纳职责分离
- 采购与付款职责分离
- 销售与收款职责分离
- 资产保管与记录职责分离

---
*注：具体金额标准和流程可根据公司实际情况调整*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wasinc",
  "slug": "beijing-tech-finance",
  "displayName": "Beijing Tech Finance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770968462541,
    "commit": "https://github.com/openclaw/skills/commit/168db2f38a7d02f54e76c74fe86bd78adbb30f75"
  },
  "history": []
}
```

### budgets.json

```json
{
  "rd": {
    "software": {
      "total_budget": 500000,
      "spent": 320000,
      "remaining": 180000,
      "projects": ["AI平台开发", "移动端优化"]
    },
    "hardware": {
      "total_budget": 200000,
      "spent": 150000,
      "remaining": 50000,
      "projects": ["服务器采购", "测试设备"]
    }
  },
  "project": {
    "smart_city": {
      "total_budget": 1200000,
      "spent": 850000,
      "remaining": 350000,
      "timeline": "2024-Q1 to 2024-Q4"
    }
  },
  "department": {
    "engineering": {
      "total_budget": 800000,
      "spent": 620000,
      "remaining": 180000,
      "headcount": 15
    },
    "marketing": {
      "total_budget": 300000,
      "spent": 280000,
      "remaining": 20000,
      "headcount": 5
    }
  }
}
```

### package.json

```json
{
  "name": "beijing-tech-finance",
  "version": "1.0.0",
  "description": "Comprehensive financial management system for Beijing-based technology companies"
}
```

### scripts/calculate_rd_deduction.py

```python
#!/usr/bin/env python3
"""
北京市科技公司研发费用加计扣除计算器
支持高新技术企业100%加计扣除计算
"""

def calculate_rd_deduction(revenue, rd_expenses, company_type="tech_sme"):
    """
    计算研发费用加计扣除金额
    
    Args:
        revenue: 年度销售收入（元）
        rd_expenses: 研发费用总额（元）
        company_type: 企业类型 ("tech_sme"=科技型中小企业, "high_tech"=高新技术企业)
    
    Returns:
        dict: 包含扣除限额、实际可扣除金额等信息
    """
    # 确定扣除比例
    if company_type == "tech_sme":
        deduction_rate = 1.0  # 100%加计扣除
    elif company_type == "high_tech":
        deduction_rate = 1.0  # 高新技术企业也是100%
    else:
        deduction_rate = 0.75  # 一般企业75%
    
    # 计算最低研发投入要求
    if revenue <= 50_000_000:
        min_rd_ratio = 0.05
    elif revenue <= 200_000_000:
        min_rd_ratio = 0.04
    else:
        min_rd_ratio = 0.03
    
    required_rd = revenue * min_rd_ratio
    actual_rd_ratio = rd_expenses / revenue if revenue > 0 else 0
    
    # 计算可加计扣除金额
    # 注意：其他相关费用不超过研发费用总额的10%
    # 这里简化处理，假设所有费用都符合要求
    
    deductible_amount = rd_expenses * deduction_rate
    
    return {
        "revenue": revenue,
        "rd_expenses": rd_expenses,
        "actual_rd_ratio": actual_rd_ratio,
        "required_rd_ratio": min_rd_ratio,
        "required_rd_amount": required_rd,
        "meets_requirement": rd_expenses >= required_rd,
        "deduction_rate": deduction_rate,
        "deductible_amount": deductible_amount,
        "total_tax_benefit": deductible_amount * 0.25  # 按25%税率计算节税金额
    }

def format_result(result):
    """格式化输出结果"""
    print("=" * 50)
    print("研发费用加计扣除计算结果")
    print("=" * 50)
    print(f"年度销售收入: ¥{result['revenue']:,.2f}")
    print(f"研发费用总额: ¥{result['rd_expenses']:,.2f}")
    print(f"实际研发费用占比: {result['actual_rd_ratio']:.2%}")
    print(f"要求最低占比: {result['required_rd_ratio']:.2%}")
    print(f"要求最低金额: ¥{result['required_rd_amount']:,.2f}")
    print(f"是否满足要求: {'是' if result['meets_requirement'] else '否'}")
    print("-" * 50)
    print(f"加计扣除比例: {result['deduction_rate']:.0%}")
    print(f"可加计扣除金额: ¥{result['deductible_amount']:,.2f}")
    print(f"预计节税金额: ¥{result['total_tax_benefit']:,.2f}")
    print("=" * 50)

if __name__ == "__main__":
    # 示例使用
    import sys
    
    if len(sys.argv) != 4:
        print("用法: python calculate_rd_deduction.py <销售收入> <研发费用> <企业类型>")
        print("企业类型: tech_sme (科技型中小企业), high_tech (高新技术企业), normal (一般企业)")
        sys.exit(1)
    
    try:
        revenue = float(sys.argv[1])
        rd_expenses = float(sys.argv[2])
        company_type = sys.argv[3]
        
        result = calculate_rd_deduction(revenue, rd_expenses, company_type)
        format_result(result)
        
    except ValueError:
        print("错误: 请输入有效的数字")
        sys.exit(1)
```

### scripts/calculate_vat.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
北京市科技公司增值税计算脚本

功能：
- 计算一般纳税人增值税应纳税额
- 计算小规模纳税人增值税应纳税额  
- 处理软件企业即征即退计算
- 生成增值税申报表基础数据
"""

import sys
import json
from decimal import Decimal, ROUND_HALF_UP

def calculate_general_vat(sales_amount, input_tax, export_sales=0):
    """
    计算一般纳税人增值税
    
    Args:
        sales_amount (Decimal): 销项税额（含税销售额）
        input_tax (Decimal): 进项税额
        export_sales (Decimal): 免税出口销售额（默认0）
    
    Returns:
        dict: 包含应纳税额、销项税、进项税等信息
    """
    # 销项税额计算（假设税率13%）
    output_tax = sales_amount * Decimal('0.13')
    
    # 应纳税额 = 销项税额 - 进项税额
    payable_tax = output_tax - input_tax
    
    if payable_tax < 0:
        # 形成留抵税额
        carry_forward = abs(payable_tax)
        payable_tax = Decimal('0')
    else:
        carry_forward = Decimal('0')
    
    return {
        'output_tax': float(output_tax.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'input_tax': float(input_tax.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'payable_tax': float(payable_tax.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'carry_forward': float(carry_forward.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'export_sales': float(export_sales.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    }

def calculate_small_scale_vat(sales_amount, quarterly=True):
    """
    计算小规模纳税人增值税
    
    Args:
        sales_amount (Decimal): 季度/月度销售额
        quarterly (bool): 是否为季度计算（默认True）
    
    Returns:
        dict: 增值税计算结果
    """
    # 小规模纳税人免税政策：季度销售额≤30万（月度≤10万）免征增值税
    threshold = Decimal('300000') if quarterly else Decimal('100000')
    
    if sales_amount <= threshold:
        return {
            'sales_amount': float(sales_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            'tax_rate': 0.01,  # 名义税率1%
            'payable_tax': 0.0,
            'is_exempt': True,
            'threshold': float(threshold.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        }
    else:
        # 超过免税额度，按1%征收率计算
        payable_tax = sales_amount * Decimal('0.01')
        return {
            'sales_amount': float(sales_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            'tax_rate': 0.01,
            'payable_tax': float(payable_tax.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
            'is_exempt': False,
            'threshold': float(threshold.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
        }

def calculate_software_refund(sales_amount, actual_tax_burden):
    """
    计算软件企业增值税即征即退
    
    Args:
        sales_amount (Decimal): 软件产品销售额
        actual_tax_burden (Decimal): 实际税负率（如0.05表示5%）
    
    Returns:
        dict: 即征即退计算结果
    """
    # 增值税销项税额（13%税率）
    output_tax = sales_amount * Decimal('0.13')
    
    # 实际缴纳增值税
    actual_vat = sales_amount * actual_tax_burden
    
    # 即征即退金额（超过3%部分）
    if actual_tax_burden > Decimal('0.03'):
        refund_amount = actual_vat - (sales_amount * Decimal('0.03'))
    else:
        refund_amount = Decimal('0')
    
    return {
        'sales_amount': float(sales_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'output_tax': float(output_tax.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'actual_vat': float(actual_vat.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'actual_tax_burden': float(actual_tax_burden),
        'refund_amount': float(refund_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
        'refund_eligible': actual_tax_burden > Decimal('0.03')
    }

def main():
    """命令行接口"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python calculate_vat.py general <sales> <input_tax> [export_sales]")
        print("  python calculate_vat.py small <sales> [--monthly]")
        print("  python calculate_vat.py software <sales> <tax_burden>")
        sys.exit(1)
    
    mode = sys.argv[1]
    
    try:
        if mode == "general":
            if len(sys.argv) < 4:
                print("需要提供销售额和进项税额")
                sys.exit(1)
            sales = Decimal(sys.argv[2])
            input_tax = Decimal(sys.argv[3])
            export_sales = Decimal(sys.argv[4]) if len(sys.argv) > 4 else Decimal('0')
            result = calculate_general_vat(sales, input_tax, export_sales)
            
        elif mode == "small":
            if len(sys.argv) < 3:
                print("需要提供销售额")
                sys.exit(1)
            sales = Decimal(sys.argv[2])
            quarterly = "--monthly" not in sys.argv
            result = calculate_small_scale_vat(sales, quarterly)
            
        elif mode == "software":
            if len(sys.argv) < 4:
                print("需要提供销售额和实际税负率")
                sys.exit(1)
            sales = Decimal(sys.argv[2])
            tax_burden = Decimal(sys.argv[3])
            result = calculate_software_refund(sales, tax_burden)
            
        else:
            print(f"不支持的模式: {mode}")
            sys.exit(1)
        
        print(json.dumps(result, ensure_ascii=False, indent=2))
        
    except Exception as e:
        print(f"计算错误: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/monitor_budget.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
北京市科技公司预算监控脚本
支持研发预算、项目预算、部门预算的实时监控和预警
"""

import json
import sys
from datetime import datetime, date
from typing import Dict, List, Optional

class BudgetMonitor:
    def __init__(self, budget_file: str):
        """
        初始化预算监控器
        
        Args:
            budget_file: 预算配置文件路径 (JSON格式)
        """
        self.budget_file = budget_file
        self.budget_data = self.load_budget()
        
    def load_budget(self) -> Dict:
        """加载预算配置文件"""
        try:
            with open(self.budget_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"错误: 预算文件 {self.budget_file} 不存在")
            sys.exit(1)
        except json.JSONDecodeError:
            print(f"错误: 预算文件 {self.budget_file} 格式不正确")
            sys.exit(1)
    
    def get_current_month(self) -> str:
        """获取当前年月 (YYYY-MM格式)"""
        return datetime.now().strftime("%Y-%m")
    
    def calculate_budget_usage(self, budget_type: str, category: str) -> Dict:
        """
        计算预算使用情况
        
        Args:
            budget_type: 预算类型 ('rd', 'project', 'department')
            category: 具体类别
            
        Returns:
            包含预算使用详情的字典
        """
        current_month = self.get_current_month()
        budget_config = self.budget_data.get(budget_type, {})
        category_config = budget_config.get(category, {})
        
        if not category_config:
            return {
                'error': f'未找到 {budget_type} 类型下 {category} 的预算配置'
            }
        
        # 获取年度预算和月度预算
        annual_budget = category_config.get('annual_budget', 0)
        monthly_budget = category_config.get('monthly_budget', 0)
        
        # 模拟从财务系统获取实际支出数据
        # 在实际应用中，这里应该连接真实的财务数据库或API
        actual_expense = self.get_actual_expense(budget_type, category, current_month)
        
        # 计算使用率和剩余预算
        if monthly_budget > 0:
            monthly_usage_rate = min(actual_expense / monthly_budget * 100, 100)
            monthly_remaining = max(monthly_budget - actual_expense, 0)
        else:
            monthly_usage_rate = 0
            monthly_remaining = 0
            
        if annual_budget > 0:
            # 计算年度累计支出（简化处理，实际应累加各月数据）
            annual_actual = actual_expense * int(current_month.split('-')[1])
            annual_usage_rate = min(annual_actual / annual_budget * 100, 100)
            annual_remaining = max(annual_budget - annual_actual, 0)
        else:
            annual_actual = 0
            annual_usage_rate = 0
            annual_remaining = 0
        
        return {
            'budget_type': budget_type,
            'category': category,
            'current_month': current_month,
            'monthly_budget': monthly_budget,
            'monthly_actual': actual_expense,
            'monthly_usage_rate': round(monthly_usage_rate, 2),
            'monthly_remaining': monthly_remaining,
            'annual_budget': annual_budget,
            'annual_actual_estimated': annual_actual,
            'annual_usage_rate': round(annual_usage_rate, 2),
            'annual_remaining': annual_remaining,
            'warning_level': self.get_warning_level(monthly_usage_rate, annual_usage_rate)
        }
    
    def get_actual_expense(self, budget_type: str, category: str, month: str) -> float:
        """
        获取实际支出数据（模拟实现）
        实际应用中应连接财务系统API或数据库
        
        Args:
            budget_type: 预算类型
            category: 类别
            month: 月份
            
        Returns:
            实际支出金额
        """
        # 这里返回模拟数据，在实际应用中应替换为真实数据获取逻辑
        # 可以根据不同的预算类型和类别返回不同的模拟值
        import random
        base_amount = {
            'rd': {'software': 50000, 'hardware': 30000, 'personnel': 80000},
            'project': {'project_a': 100000, 'project_b': 150000},
            'department': {'tech': 60000, 'admin': 20000}
        }
        
        default_base = 50000
        base = base_amount.get(budget_type, {}).get(category, default_base)
        # 添加随机波动（-20% 到 +30%）
        variance = random.uniform(-0.2, 0.3)
        return round(base * (1 + variance), 2)
    
    def get_warning_level(self, monthly_rate: float, annual_rate: float) -> str:
        """确定预警级别"""
        if monthly_rate >= 90 or annual_rate >= 85:
            return "high"  # 高风险
        elif monthly_rate >= 75 or annual_rate >= 70:
            return "medium"  # 中风险
        elif monthly_rate >= 60 or annual_rate >= 60:
            return "low"  # 低风险
        else:
            return "normal"  # 正常
    
    def generate_alert_message(self, usage_data: Dict) -> str:
        """生成预警消息"""
        warning_level = usage_data['warning_level']
        category = usage_data['category']
        monthly_rate = usage_data['monthly_usage_rate']
        annual_rate = usage_data['annual_usage_rate']
        
        if warning_level == "high":
            return f"🚨 高风险预警：{category} 预算月度使用率已达{monthly_rate}%，年度使用率{annual_rate}%，请立即控制支出！"
        elif warning_level == "medium":
            return f"⚠️ 中风险预警：{category} 预算月度使用率{monthly_rate}%，年度使用率{annual_rate}%，请注意支出节奏。"
        elif warning_level == "low":
            return f"ℹ️ 低风险提示：{category} 预算月度使用率{monthly_rate}%，年度使用率{annual_rate}%，建议关注后续支出。"
        else:
            return f"✅ {category} 预算使用正常，月度使用率{monthly_rate}%，年度使用率{annual_rate}%。"

def main():
    """主函数"""
    if len(sys.argv) != 4:
        print("用法: python monitor_budget.py <预算文件> <预算类型> <类别>")
        print("示例: python monitor_budget.py budgets.json rd software")
        print("预算类型: rd (研发), project (项目), department (部门)")
        sys.exit(1)
    
    budget_file = sys.argv[1]
    budget_type = sys.argv[2]
    category = sys.argv[3]
    
    # 创建预算监控器
    monitor = BudgetMonitor(budget_file)
    
    # 计算预算使用情况
    usage_data = monitor.calculate_budget_usage(budget_type, category)
    
    if 'error' in usage_data:
        print(f"错误: {usage_data['error']}")
        sys.exit(1)
    
    # 生成并输出预警消息
    alert_message = monitor.generate_alert_message(usage_data)
    print(alert_message)
    
    # 输出详细数据（JSON格式，便于其他程序解析）
    print("\n详细数据:")
    print(json.dumps(usage_data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
```

