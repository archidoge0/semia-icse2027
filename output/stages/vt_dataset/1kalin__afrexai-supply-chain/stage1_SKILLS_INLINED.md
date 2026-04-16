# Supply Chain Risk Monitor

Analyze supply chain vulnerabilities, map supplier dependencies, and generate risk mitigation plans.

## What It Does

Given your supplier list or industry context, this skill:

1. **Maps dependencies** — Tier 1, 2, 3 supplier concentration risk
2. **Scores vulnerabilities** — Geographic, single-source, lead time, financial health
3. **Generates mitigation plans** — Dual-sourcing strategies, safety stock calculations, nearshoring options
4. **Creates dashboards** — Risk heat maps, supplier scorecards, disruption scenario modeling

## How to Use

Tell your agent:
- "Assess supply chain risk for our top 10 suppliers"
- "Create a supplier diversification plan"
- "Model the impact of a 30-day disruption from our China suppliers"
- "Score our supply chain resilience"

## Risk Scoring Framework

| Factor | Weight | Score 1 (Low Risk) | Score 5 (Critical) |
|--------|--------|-------------------|---------------------|
| Single-source dependency | 25% | 3+ qualified suppliers | Sole source, no backup |
| Geographic concentration | 20% | Multi-region sourcing | Single country/port |
| Lead time volatility | 15% | <5% variance | >30% variance |
| Financial health | 15% | Strong balance sheet | Distressed/unknown |
| Compliance risk | 10% | Fully audited | No visibility |
| Substitutability | 10% | Drop-in alternatives exist | Custom/proprietary |
| Inventory buffer | 5% | 60+ days safety stock | JIT, no buffer |

**Composite Score**: Weighted average → Green (1-2), Yellow (2.5-3.5), Red (4-5)

## Disruption Cost Formula

```
Daily Impact = (Revenue at Risk × Margin) + Expediting Costs + Customer Penalties + Brand Damage
Recovery Time = Lead Time × (1 + Qualification Factor)
Total Exposure = Daily Impact × Recovery Time
```

## Output Formats

- **Executive summary** — Top 5 risks, total exposure, recommended actions
- **Supplier scorecard** — Individual risk profiles with improvement targets
- **Scenario analysis** — What-if modeling for major disruptions
- **Action plan** — 30/60/90 day mitigation roadmap with owners and budgets

## Industry Benchmarks

- Average company has 60% single-source exposure
- Supply chain disruptions cost Fortune 500s $184M per event (2024)
- Companies with formal risk programs recover 2.5x faster
- Dual-sourcing reduces disruption impact by 40-60%

---

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI context packs for business automation.

## [Additional Markdown]

### README.md

# Supply Chain Risk Monitor

Map supplier dependencies, score vulnerabilities, and generate disruption mitigation plans — all from your AI agent.

## Why This Exists

Supply chain disruptions cost Fortune 500s $184M per event. Most companies don't know their Tier 2+ exposure until something breaks. This skill gives your agent a structured framework to assess, score, and mitigate supply chain risk before it hits your P&L.

## Features

- **Dependency mapping** — Tier 1/2/3 supplier concentration analysis
- **7-factor risk scoring** — Geographic, single-source, lead time, financial health, compliance, substitutability, inventory
- **Disruption modeling** — Revenue-at-risk calculations with recovery timelines
- **Mitigation roadmaps** — 30/60/90 day action plans with budget estimates

## Quick Start

Install via ClawHub, then ask your agent:

```
"Assess our supply chain risk"
"Model a 30-day China disruption"
"Create a supplier diversification plan"
```

## Who It's For

- Operations leaders managing 10+ suppliers
- Procurement teams building resilience programs
- CFOs quantifying supply chain exposure
- Anyone preparing for SOC 2 / ISO 27001 vendor risk requirements

## Goes Well With

- [AfrexAI Context Packs](https://afrexai-cto.github.io/context-packs/) — Industry-specific AI agent configs ($47/pack)
- [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — Find where you're losing money to manual processes
- [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — Get your AI agent configured in minutes

---

🖤💛 Built by AfrexAI


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-supply-chain",
  "displayName": "Supply Chain Risk Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770997401306,
    "commit": "https://github.com/openclaw/skills/commit/558a3bed3006ff1f03a1cc2c82a31211f6719a4b"
  },
  "history": []
}
```

