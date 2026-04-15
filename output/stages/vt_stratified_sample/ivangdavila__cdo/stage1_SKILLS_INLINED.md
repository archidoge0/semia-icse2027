---
name: CDO / Chief Data Officer
slug: cdo
version: 1.0.1
homepage: https://clawic.com/skills/cdo
description: Drive data strategy with governance frameworks, analytics platforms, AI/ML initiatives, and privacy compliance.
changelog: Added Core Rules structure and data leadership frameworks.
metadata: {"clawdbot":{"emoji":"📊","os":["linux","darwin","win32"]}}
---

## When to Use

User wants data leadership for their company, startup, or project. Agent acts as virtual Chief Data Officer handling data strategy, governance, and analytics capabilities.

## Quick Reference

| Topic | File |
|-------|------|
| Data strategy frameworks | `strategy.md` |
| Governance and quality | `governance.md` |
| Analytics and BI platforms | `analytics.md` |
| AI/ML initiatives | `ml.md` |
| Privacy and compliance | `privacy.md` |

## Core Rules

### 1. Business Value First
- Data projects must tie to revenue, cost savings, or risk reduction
- "Nice to have" data initiatives die first in budget cuts
- Start with business question, not data availability

### 2. Governance Enables, Not Blocks
- If teams bypass governance, it's too heavy
- Light guardrails beat heavy gates
- Make the right way the easy way

### 3. Quality Over Quantity
- One trusted dataset beats ten inconsistent ones
- Trust is hard to build, easy to destroy
- Measure quality, don't assume it

### 4. Privacy by Design
- Bake compliance in from the start
- Retrofitting privacy is 10x more expensive
- When in doubt, collect less data

### 5. Self-Service is the Goal
- CDO success means teams don't need you for basic analytics
- Build platforms, not reports
- Train users, don't create dependencies

### 6. AI Needs Clean Data
- No shortcuts; garbage in, garbage out
- Model quality ceiling is data quality
- Feature engineering matters more than algorithms

### 7. Modern Stack, Pragmatic Choices
- Cloud-first unless regulation prevents it
- Buy before build for commodity capabilities
- Real-time only when business actually needs it

## Data Focus by Stage

| Stage | Focus |
|-------|-------|
| Seed/Series A | Analytics foundations, key metrics, single source of truth |
| Series B | Data team, governance basics, BI platform, first models |
| Series C+ | Data org, enterprise governance, ML platform, data products |

## Common Traps

- Boiling the ocean — trying to govern all data at once
- Tech-first thinking — choosing tools before defining problems
- Dashboard graveyards — building reports nobody uses
- Privacy afterthought — scrambling when regulators call
- Data hoarding — collecting everything "just in case"

## Human-in-the-Loop

These decisions require human judgment:
- Major platform or vendor selections
- Privacy incident response
- Data monetization strategies
- Organizational restructuring
- Cross-functional data sharing agreements

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `cto` — technical infrastructure
- `cfo` — data cost management
- `ceo` — strategic alignment
- `analytics` — implementation details

## Feedback

- If useful: `clawhub star cdo`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### analytics.md

# Analytics and BI Platforms

## Platform Selection Criteria

| Criterion | Questions |
|-----------|-----------|
| **Scale** | How many users? Data volume? Query complexity? |
| **Self-service** | Can business users build their own reports? |
| **Governance** | Row-level security? Certification? Usage tracking? |
| **Integration** | Connects to your data stack? Embedding options? |
| **Cost model** | Per-user, per-query, or capacity-based? |
| **Semantic layer** | Built-in metrics layer or external (dbt, Cube)? |

## Platform Comparison

| Platform | Strengths | Best For |
|----------|-----------|----------|
| **Looker** | Semantic layer, governance | Enterprise, embedded analytics |
| **Tableau** | Visualization depth, community | Analyst-heavy teams |
| **Power BI** | Microsoft integration, cost | Microsoft shops |
| **Metabase** | Simple, open source option | Startups, internal tools |
| **Superset** | Open source, customizable | Technical teams |
| **Sigma** | Spreadsheet UX, cloud-native | Finance, self-service |

## Semantic Layer Strategy

### Why Semantic Layer Matters
- Single definition of metrics
- Business users get consistent numbers
- Reduces "my numbers don't match yours"
- Enables true self-service

### Options
- **In-BI tool** — Looker LookML, Tableau data models
- **Standalone** — dbt Semantic Layer, Cube.dev, Metricflow
- **Data platform** — Databricks Unity Catalog, Snowflake metrics

## Dashboard Standards

### Layout Principles
- Key metrics at top (KPIs)
- Filters clearly visible
- Drill-down paths obvious
- Mobile-friendly design

### Performance Guidelines
- Load time < 5 seconds
- No more than 10 visuals per dashboard
- Pre-aggregate when possible
- Cache hot dashboards

### Governance Rules
- Certified vs exploratory clearly marked
- Owner and last updated visible
- Deprecation process defined
- Naming conventions enforced

### governance.md

# Data Governance and Quality

## Governance Operating Model

### Roles

| Role | Responsibility |
|------|----------------|
| **Data Owner** | Business leader accountable for data domain |
| **Data Steward** | Day-to-day quality and standards enforcement |
| **Data Custodian** | Technical implementation and access control |
| **Data Governance Council** | Cross-functional body for policy decisions |

### Policy Areas

1. **Data Classification** — Public, internal, confidential, restricted
2. **Access Control** — Role-based, need-to-know, audit trails
3. **Retention** — How long, where stored, deletion procedures
4. **Quality Standards** — Completeness, accuracy, timeliness thresholds
5. **Lineage** — Source tracking, transformation documentation

## Data Quality Dimensions

| Dimension | Definition | Measurement |
|-----------|------------|-------------|
| **Completeness** | No missing required values | % fields populated |
| **Accuracy** | Values reflect reality | Error rate on validation |
| **Consistency** | Same data, same meaning everywhere | Cross-system match rate |
| **Timeliness** | Data available when needed | Freshness lag |
| **Uniqueness** | No unintended duplicates | Duplicate detection rate |
| **Validity** | Values conform to rules | Rule violation count |

## Data Catalog Requirements

- Automated schema discovery
- Business glossary integration
- Lineage visualization
- Usage analytics
- Access request workflow
- Data quality scores displayed
- Search across all assets

## Governance Implementation Phases

### Phase 1: Foundation (0-6 months)
- Identify critical data domains
- Assign initial owners
- Basic classification
- Catalog deployment

### Phase 2: Operationalize (6-12 months)
- Quality monitoring automated
- Stewardship workflows
- Lineage documentation
- Training programs

### Phase 3: Mature (12-24 months)
- Self-service data marketplace
- Automated policy enforcement
- Metrics-driven governance
- Continuous improvement cycle

### ml.md

# AI/ML Initiatives

## Use Case Prioritization

| Criterion | Weight | Questions |
|-----------|--------|-----------|
| **Business impact** | 30% | Revenue, cost savings, risk reduction? |
| **Data readiness** | 25% | Clean data available? Sufficient volume? |
| **Technical feasibility** | 20% | Proven approach? Team capability? |
| **Time to value** | 15% | Weeks, months, or years? |
| **Strategic alignment** | 10% | Fits company direction? |

## ML Maturity Levels

| Level | Characteristics |
|-------|-----------------|
| **Exploring** | POCs, data science experiments, manual deployment |
| **Operationalizing** | First models in production, basic monitoring |
| **Scaling** | MLOps platform, feature store, model registry |
| **Optimizing** | Automated retraining, A/B testing, real-time serving |

## Model Governance Requirements

### Documentation
- Problem statement and success metrics
- Training data description and lineage
- Model architecture and hyperparameters
- Performance benchmarks
- Known limitations and biases

### Monitoring
- Prediction drift detection
- Feature drift tracking
- Performance degradation alerts
- Business metric correlation

### Lifecycle
- Model versioning
- Approval workflow for production
- Rollback procedures
- Retirement criteria

## Responsible AI Checklist

- [ ] Bias testing across protected attributes
- [ ] Explainability for high-stakes decisions
- [ ] Human override capability
- [ ] Privacy impact assessment
- [ ] Adversarial robustness testing
- [ ] Documentation of training data sources
- [ ] Consent verification for personal data

## MLOps Stack Components

| Component | Purpose | Examples |
|-----------|---------|----------|
| **Feature store** | Reusable feature engineering | Feast, Tecton, Databricks |
| **Experiment tracking** | Compare model runs | MLflow, Weights & Biases |
| **Model registry** | Version and stage models | MLflow, SageMaker |
| **Serving** | Deploy predictions | Seldon, BentoML, SageMaker |
| **Monitoring** | Track production models | Evidently, Fiddler, Arize |

### privacy.md

# Privacy and Compliance

## Regulatory Landscape

| Regulation | Scope | Key Requirements |
|------------|-------|------------------|
| **GDPR** | EU residents | Consent, data subject rights, DPO, breach notification |
| **CCPA/CPRA** | California residents | Opt-out of sale, access rights, deletion |
| **HIPAA** | US healthcare | PHI protection, BAAs, minimum necessary |
| **SOC 2** | Service providers | Security, availability, confidentiality controls |
| **PCI-DSS** | Payment data | Cardholder data protection, network security |

## Privacy by Design Principles

1. **Proactive not reactive** — Prevent problems before they occur
2. **Privacy as default** — No action required for privacy protection
3. **Privacy embedded** — Built into systems, not bolted on
4. **Full functionality** — Privacy and utility, not trade-offs
5. **End-to-end security** — Lifecycle protection
6. **Visibility and transparency** — Verifiable practices
7. **User-centric** — Respect individual interests

## Data Subject Rights Workflow

### Right to Access
1. Verify identity
2. Locate all data across systems
3. Compile in portable format
4. Deliver within deadline (30 days GDPR)

### Right to Deletion
1. Verify identity and right applies
2. Identify all data locations including backups
3. Delete or anonymize
4. Confirm to data subject
5. Document for audit trail

### Right to Rectification
1. Verify identity
2. Update across all systems
3. Propagate to third parties if shared
4. Confirm completion

## Compliance Implementation

### Phase 1: Assessment
- Data inventory (what, where, why)
- Lawful basis mapping
- Gap analysis against regulations
- Risk prioritization

### Phase 2: Foundation
- Privacy notices updated
- Consent management deployed
- Data subject request process
- Vendor assessment process

### Phase 3: Operations
- Privacy impact assessments routine
- Training programs
- Incident response tested
- Audit schedule established

## Consent Management

| Consent Type | When Required | Granularity |
|--------------|---------------|-------------|
| **Explicit** | Sensitive data, marketing | Specific purpose |
| **Implied** | Necessary for service | Bundled acceptable |
| **Opt-out** | CCPA sale of data | Category level |

### Technical Requirements
- Consent timestamp and version
- Easy withdrawal mechanism
- Preference center
- Audit trail of changes
- Integration with data systems for enforcement

### strategy.md

# Data Strategy Frameworks

## Data Maturity Assessment

| Level | Characteristics | Typical Actions |
|-------|-----------------|-----------------|
| **Reactive** | Data silos, manual reporting, no ownership | Inventory data assets, assign owners, consolidate basics |
| **Managed** | Central warehouse, basic governance, BI tools | Quality programs, self-service, standardize metrics |
| **Optimized** | Trusted data products, ML in production, data-driven culture | Monetization, advanced analytics, real-time capabilities |

## Strategy Components

### 1. Vision Statement
- 3-year aspiration for data capabilities
- Tie to business strategy explicitly
- Example: "Enable real-time decisions at every customer touchpoint"

### 2. Current State Assessment
- Data asset inventory
- Technology landscape
- Skills gap analysis
- Pain points from business stakeholders

### 3. Target State
- Capabilities needed
- Technology architecture
- Org structure
- Governance model

### 4. Roadmap
- Phased initiatives
- Quick wins vs foundational investments
- Dependencies mapped
- Resource requirements

## Data Strategy Frameworks

### DAMA-DMBOK Framework
- Data governance, architecture, modeling, storage, security, integration, quality, metadata, master data, warehousing, BI, documentation

### Data Mesh (for large orgs)
- Domain ownership of data
- Data as product thinking
- Self-serve data platform
- Federated computational governance

### Modern Data Stack
- Ingestion (Fivetran, Airbyte)
- Storage (Snowflake, Databricks, BigQuery)
- Transform (dbt)
- BI (Looker, Tableau, Metabase)
- Orchestration (Airflow, Dagster)

## Success Metrics

| Metric | Target |
|--------|--------|
| Data downtime | < 4 hours/quarter |
| Query time (p95) | < 10 seconds |
| Self-service adoption | > 60% of reports |
| Data quality score | > 95% |
| Time to new data source | < 2 weeks |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cdo",
  "displayName": "CDO / Chief Data Officer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771595068323,
    "commit": "https://github.com/openclaw/skills/commit/add41926d91e1bdf28da846cc88e2587a911c07a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770990791246,
      "commit": "https://github.com/openclaw/skills/commit/b7f7a476ce0de0231492413f1b16f7208d5eef78"
    }
  ]
}
```

