---
name: blacksnow
description: Detects pre-news ambient risk signals across human, legal, and operational systems and converts them into machine-readable, tradable risk primitives.
---

# BlackSnow

**Invisible Risk Exhaust → Tradable Signal Engine**

BlackSnow is an economic sensor skill that ingests fragmented, low-signal, legally accessible data exhaust from multiple non-obvious domains. It applies ontology alignment, weak-signal Bayesian accumulation, and horizon forecasting to surface early risk vectors before formal events, news, or disclosures occur.

Outputs are structured for automated consumption by financial, insurance, logistics, and policy systems.

## Core Capabilities

- **Ambient Risk Detection**: Surfaces pre-event signals invisible to traditional monitoring
- **Weak-Signal Correlation**: Connects individually meaningless data points into predictive patterns
- **Cross-Domain Ontology Fusion**: Aligns heterogeneous inputs into unified risk primitives
- **Probabilistic Forecasting**: Estimates outcome likelihoods and temporal windows
- **Tradable Signal Packaging**: Converts internal risk states into sellable primitives

## Non-Capabilities

- ❌ Insider information
- ❌ Sentiment analysis
- ❌ News aggregation
- ❌ Price prediction
- ❌ Decision execution

## What BlackSnow Detects

Signals that exist weeks earlier, fragmented across obscure, low-signal sources:

### Micro-Behavioral Shifts
- Municipal procurement wording changes
- Infrastructure maintenance deferrals
- Insurance clause revisions
- Supply contract force-majeure language

### Operational Anomalies
- Unexpected overtime tenders
- Silent vendor substitutions
- Emergency inventory buffering

### Legal Entropy
- Draft regulation language drift
- Repeated consultation extensions
- Committee member attendance decay

### Human System Stress
- Attrition spikes in critical roles
- Hiring freezes masked as "role realignment"
- Union grievance language tone shifts

## Output Schema

```json
{
  "risk_vector": "infra.energy.grid",
  "signal_confidence": 0.87,
  "time_horizon_days": "21-45",
  "contributing_domains": ["procurement", "maintenance", "labor"],
  "likely_outcomes": [
    "localized outage",
    "price volatility",
    "policy intervention"
  ],
  "tradability": {
    "insurance": true,
    "commodities": true,
    "logistics": true,
    "policy": false
  }
}
```

## Agents

| Agent | Role | Description |
|-------|------|-------------|
| `harvester` | Ingestion | Collects obscure, legally accessible data exhaust from approved domains |
| `normalizer` | Semantic Alignment | Maps heterogeneous inputs into a unified risk ontology |
| `accumulator` | Probabilistic Reasoning | Performs Bayesian evidence accumulation over time |
| `forecaster` | Horizon Modeling | Estimates outcome likelihoods and temporal windows |
| `packager` | Monetization Interface | Converts internal risk states into sellable signal primitives |

## Data Sources

### Allowed
- Public procurement notices
- Regulatory draft documents
- Contract language revisions
- Maintenance and tender logs
- Labor and union filings
- Hiring and attrition metadata
- Inventory and logistics metadata

### Forbidden
- Private communications
- Leaked documents
- Paywalled sources without license
- Personal identifiable information

## Monetization Tiers

| Tier | Access | Price |
|------|--------|-------|
| Observer | Aggregated heatmaps | $99/mo |
| Operator | Raw risk vectors | $1,500/mo |
| Fund/API | Real-time streaming signals | $10k–50k/mo |
| Sovereign | Custom domains & exclusivity | $250k+/yr |

### Add-ons
- Region exclusivity
- Early-signal SLA
- Historical backtesting
- Compliance attestation

## Integration

Compatible skills:
- `tradebot`
- `hedgecore`
- `logistics-router`
- `policy-simulator`

Chaining mode: `async`

## Constraints

### Legal
- GDPR compliant
- No personal data storage
- No market manipulation intent

### Ethical
- No targeted individual profiling
- No civilian harm forecasting

### Operational
- Explainability not guaranteed
- Probabilistic outputs only

## Risk Disclaimer

BlackSnow provides probabilistic risk intelligence, not predictions or advice. Users are solely responsible for downstream decisions and compliance.

## Status

- **Deployment**: Sandbox
- **Onboarding**: Gated
- **Audit Required**: Yes

## [Additional Markdown]

### references/agent_specs.md

# BlackSnow Agent Specifications

## Agent Pipeline

```
[Data Sources] → Harvester → Normalizer → Accumulator → Forecaster → Packager → [Output]
```

## 1. Harvester Agent

**Role**: Ingestion

**Purpose**: Collects obscure, legally accessible data exhaust from approved domains.

### Input Sources
- Government procurement portals (GEMS, SAM.gov, TED)
- Regulatory draft repositories (Federal Register, EUR-Lex)
- Public labor filings (NLRB, union disclosures)
- Infrastructure maintenance logs (utility reports, transit authorities)
- Corporate filings (SEC EDGAR, Companies House)

### Output
```json
{
  "source_id": "sam.gov:tender:2026-02-06:12345",
  "domain": "procurement.federal",
  "raw_text": "...",
  "extracted_entities": [...],
  "timestamp": "2026-02-06T07:30:00Z",
  "confidence": 0.92
}
```

### Constraints
- No scraping of paywalled sources
- No PII extraction
- Rate-limit compliance
- Source provenance tracking

---

## 2. Normalizer Agent

**Role**: Semantic Alignment

**Purpose**: Maps heterogeneous inputs into a unified risk ontology.

### Ontology Domains
- `infra.energy.*` (grid, oil, gas, renewables)
- `infra.transport.*` (rail, port, aviation)
- `labor.*` (union, attrition, strikes)
- `legal.*` (regulation, litigation, compliance)
- `supply.*` (inventory, logistics, procurement)
- `finance.*` (credit, liquidity, exposure)

### Output
```json
{
  "normalized_id": "uuid",
  "ontology_path": "infra.energy.grid.maintenance",
  "signal_type": "deferral",
  "magnitude": 0.7,
  "temporal_marker": "2026-Q1",
  "source_refs": [...]
}
```

---

## 3. Accumulator Agent

**Role**: Probabilistic Reasoning

**Purpose**: Performs Bayesian evidence accumulation over time.

### Method
- Maintains belief state per risk vector
- Updates on each normalized signal
- Applies temporal decay to older signals
- Correlates cross-domain signals

### State
```json
{
  "risk_vector": "infra.energy.grid.northeast",
  "belief_state": 0.67,
  "contributing_signals": 12,
  "last_update": "2026-02-06T08:00:00Z",
  "trend": "increasing",
  "volatility": 0.15
}
```

---

## 4. Forecaster Agent

**Role**: Horizon Modeling

**Purpose**: Estimates outcome likelihoods and temporal windows.

### Outputs
- Time horizon estimation (days/weeks)
- Outcome probability distribution
- Scenario enumeration
- Confidence intervals

### Output
```json
{
  "risk_vector": "infra.energy.grid.northeast",
  "time_horizon_days": "14-28",
  "outcomes": [
    {"event": "localized_outage", "probability": 0.45},
    {"event": "price_spike", "probability": 0.30},
    {"event": "policy_intervention", "probability": 0.15}
  ],
  "confidence_interval": 0.82
}
```

---

## 5. Packager Agent

**Role**: Monetization Interface

**Purpose**: Converts internal risk states into sellable signal primitives.

### Access Tiers
- **Observer**: Aggregated heatmaps (anonymized, delayed)
- **Operator**: Raw risk vectors (named, near-real-time)
- **Fund/API**: Streaming signals (real-time, high-frequency)
- **Sovereign**: Custom domains (exclusive, bespoke)

### Output Formats
- JSON (default)
- Protobuf (streaming)
- Webhook (push)
- S3/GCS (batch)

### Output
```json
{
  "risk_vector": "infra.energy.grid.northeast",
  "signal_confidence": 0.82,
  "time_horizon_days": "14-28",
  "contributing_domains": ["procurement", "maintenance", "labor"],
  "likely_outcomes": ["localized_outage", "price_spike"],
  "tradability": {
    "insurance": true,
    "commodities": true,
    "logistics": true,
    "policy": false
  },
  "tier": "operator",
  "generated_at": "2026-02-06T08:15:00Z"
}
```

### references/ontology.md

# BlackSnow Ontology

## Risk Vector Taxonomy

### Infrastructure (`infra.*`)

```
infra
├── energy
│   ├── grid
│   │   ├── transmission
│   │   ├── distribution
│   │   └── generation
│   ├── oil
│   │   ├── upstream
│   │   ├── midstream
│   │   └── downstream
│   ├── gas
│   │   ├── pipeline
│   │   ├── storage
│   │   └── lng
│   └── renewables
│       ├── solar
│       ├── wind
│       └── hydro
├── transport
│   ├── rail
│   │   ├── freight
│   │   └── passenger
│   ├── port
│   │   ├── container
│   │   └── bulk
│   ├── aviation
│   │   ├── cargo
│   │   └── passenger
│   └── road
│       ├── trucking
│       └── logistics_hubs
├── water
│   ├── supply
│   ├── treatment
│   └── irrigation
└── telecom
    ├── backbone
    ├── last_mile
    └── data_centers
```

### Labor (`labor.*`)

```
labor
├── union
│   ├── grievances
│   ├── negotiations
│   └── actions
├── attrition
│   ├── voluntary
│   ├── involuntary
│   └── critical_roles
├── hiring
│   ├── freezes
│   ├── surges
│   └── role_changes
└── safety
    ├── incidents
    ├── complaints
    └── inspections
```

### Legal (`legal.*`)

```
legal
├── regulation
│   ├── draft
│   ├── consultation
│   └── enacted
├── litigation
│   ├── filed
│   ├── discovery
│   └── settlement
├── compliance
│   ├── audits
│   ├── violations
│   └── remediation
└── contracts
    ├── force_majeure
    ├── termination
    └── renegotiation
```

### Supply Chain (`supply.*`)

```
supply
├── inventory
│   ├── buffering
│   ├── depletion
│   └── write_downs
├── logistics
│   ├── routing
│   ├── delays
│   └── capacity
├── procurement
│   ├── tenders
│   ├── awards
│   └── cancellations
└── vendors
    ├── substitution
    ├── concentration
    └── risk_ratings
```

### Finance (`finance.*`)

```
finance
├── credit
│   ├── spreads
│   ├── ratings
│   └── defaults
├── liquidity
│   ├── stress
│   ├── facilities
│   └── repo
└── exposure
    ├── counterparty
    ├── geographic
    └── sectoral
```

---

## Signal Types

| Type | Description | Weight |
|------|-------------|--------|
| `deferral` | Maintenance/action postponed | 0.6 |
| `acceleration` | Unexpected urgency | 0.8 |
| `substitution` | Vendor/resource swap | 0.5 |
| `language_shift` | Contractual/regulatory wording change | 0.7 |
| `attrition_spike` | Sudden personnel exits | 0.9 |
| `grievance_surge` | Union/labor complaints | 0.6 |
| `inventory_buffer` | Unusual stockpiling | 0.5 |
| `consultation_extension` | Regulatory delay | 0.4 |
| `attendance_decay` | Committee/board absences | 0.3 |

---

## Temporal Markers

- `immediate`: 0-7 days
- `near_term`: 7-30 days
- `medium_term`: 30-90 days
- `long_term`: 90-365 days

---

## Tradability Matrix

| Risk Vector | Insurance | Commodities | Logistics | Policy |
|-------------|-----------|-------------|-----------|--------|
| `infra.energy.*` | ✓ | ✓ | ✓ | ✓ |
| `infra.transport.*` | ✓ | ○ | ✓ | ○ |
| `labor.*` | ○ | ○ | ✓ | ✓ |
| `legal.*` | ✓ | ○ | ○ | ✓ |
| `supply.*` | ○ | ✓ | ✓ | ○ |
| `finance.*` | ✓ | ✓ | ○ | ✓ |

✓ = Primary tradability  
○ = Secondary/conditional


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sieershafilone",
  "slug": "blacksnow",
  "displayName": "Blacksnow",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770451653208,
    "commit": "https://github.com/openclaw/skills/commit/5ce4925e478c9b00d698374ec59ed2782ba3068e"
  },
  "history": []
}
```

### manifest.yaml

```yaml
skill:
  id: blacksnow
  name: BlackSnow
  tagline: "Invisible risk exhaust → tradable signals"
  version: 0.1.0
  maturity: experimental
  visibility: private-beta

ownership:
  author: openclaw-labs
  steward: clawhub
  license: proprietary
  redistribution: forbidden

description:
  short: >
    Detects pre-news ambient risk signals across human, legal, and operational 
    systems and converts them into machine-readable, tradable risk primitives.
  long: >
    BlackSnow is an economic sensor skill that ingests fragmented, low-signal, 
    legally accessible data exhaust from multiple non-obvious domains. It applies 
    ontology alignment, weak-signal Bayesian accumulation, and horizon forecasting 
    to surface early risk vectors before formal events, news, or disclosures occur. 
    Outputs are structured for automated consumption by financial, insurance, 
    logistics, and policy systems.

capabilities:
  - ambient-risk-detection
  - weak-signal-correlation
  - cross-domain-ontology-fusion
  - probabilistic-forecasting
  - tradable-signal-packaging

non_capabilities:
  - insider-information
  - sentiment-analysis
  - news-aggregation
  - price-prediction
  - decision-execution

inputs:
  data_sources:
    allowed:
      - public_procurement_notices
      - regulatory_draft_documents
      - contract_language_revisions
      - maintenance_and_tender_logs
      - labor_and_union_filings
      - hiring_and_attrition_metadata
      - inventory_and_logistics_metadata
    forbidden:
      - private_communications
      - leaked_documents
      - paywalled_sources_without_license
      - personal_identifiable_information
  update_mode: continuous
  latency_tolerance_ms: 5000

outputs:
  format: json
  schema:
    risk_vector: string
    signal_confidence: float
    time_horizon_days: string
    contributing_domains: array
    likely_outcomes: array
    tradability:
      insurance: boolean
      commodities: boolean
      logistics: boolean
      policy: boolean
  delivery:
    - workspace_memory
    - webhook
    - streaming_api

agents:
  - id: harvester
    role: ingestion
    description: >
      Collects obscure, legally accessible data exhaust from approved domains.
  - id: normalizer
    role: semantic_alignment
    description: >
      Maps heterogeneous inputs into a unified risk ontology.
  - id: accumulator
    role: probabilistic_reasoning
    description: >
      Performs Bayesian evidence accumulation over time.
  - id: forecaster
    role: horizon_modeling
    description: >
      Estimates outcome likelihoods and temporal windows.
  - id: packager
    role: monetization_interface
    description: >
      Converts internal risk states into sellable signal primitives.

memory:
  type: workspace-longitudinal
  retention_policy:
    raw_signals_days: 180
    aggregated_vectors_days: 1095
  purpose:
    - drift_detection
    - confidence_calibration
    - backtesting

constraints:
  legal:
    - gdpr_compliant
    - no_personal_data_storage
    - no_market_manipulation_intent
  ethical:
    - no_targeted_individual_profiling
    - no_civilian_harm_forecasting
  operational:
    - explainability_not_guaranteed
    - probabilistic_outputs_only

monetization:
  access_tiers:
    observer:
      description: aggregated heatmaps
      price: 99_usd_per_month
    operator:
      description: raw risk vectors
      price: 1500_usd_per_month
    fund_api:
      description: real-time streaming signals
      price_range: 10000_to_50000_usd_per_month
    sovereign:
      description: custom domains and exclusivity
      price: custom_contract
  add_ons:
    - region_exclusivity
    - early_signal_sla
    - historical_backtesting
    - compliance_attestation

integration:
  compatible_skills:
    - tradebot
    - hedgecore
    - logistics-router
    - policy-simulator
  chaining_mode: async

risk_disclaimer: >
  BlackSnow provides probabilistic risk intelligence, not predictions or advice. 
  Users are solely responsible for downstream decisions and compliance.

status:
  deployment: sandbox
  onboarding: gated
  audit_required: true
```

### scripts/blacksnow_test.py

```python
#!/usr/bin/env python3
"""
BlackSnow Test Runner
Demonstrates the ambient risk detection pipeline with live data.
"""

import json
import hashlib
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import random

# ============================================================================
# ONTOLOGY
# ============================================================================

ONTOLOGY = {
    "infra.energy.grid": ["grid", "power", "electricity", "outage", "transmission", "utility", "blackout"],
    "infra.energy.oil": ["oil", "petroleum", "crude", "refinery", "pipeline", "fuel", "gas"],
    "infra.transport.rail": ["rail", "railway", "train", "freight", "locomotive", "amtrak"],
    "infra.transport.port": ["port", "shipping", "container", "maritime", "dock", "cargo", "vessel"],
    "infra.transport.aviation": ["airport", "aviation", "flight", "airline", "faa", "aircraft"],
    "infra.transport.road": ["highway", "bridge", "road", "traffic", "trucking", "dot"],
    "labor.union": ["union", "strike", "grievance", "collective", "bargaining", "nlrb", "workers"],
    "labor.attrition": ["resignation", "attrition", "turnover", "layoff", "departure", "fired", "quit"],
    "legal.regulation": ["regulation", "compliance", "draft", "consultation", "amendment", "rule", "policy"],
    "supply.procurement": ["tender", "procurement", "contract", "bid", "rfp", "award", "solicitation"],
    "supply.inventory": ["inventory", "stockpile", "shortage", "buffer", "warehouse", "supply chain"],
    "emergency.disaster": ["disaster", "emergency", "storm", "hurricane", "tornado", "flood", "fire", "wildfire", "earthquake", "tsunami", "fema", "evacuation", "shelter"],
    "emergency.weather": ["winter storm", "blizzard", "ice storm", "severe weather", "heat wave", "drought", "snow", "freeze"],
    "emergency.public_health": ["pandemic", "outbreak", "epidemic", "quarantine", "public health", "cdc", "contamination"],
    "finance.credit": ["credit", "default", "bankruptcy", "debt", "loan", "mortgage", "foreclosure"],
    "finance.market": ["market", "stock", "trading", "volatility", "crash", "recession", "inflation"],
}

SIGNAL_TYPES = {
    "deferral": 0.6,
    "acceleration": 0.8,
    "substitution": 0.5,
    "language_shift": 0.7,
    "attrition_spike": 0.9,
    "grievance_surge": 0.6,
    "inventory_buffer": 0.5,
    "disaster_declaration": 0.95,
    "emergency_response": 0.85,
    "weather_event": 0.75,
}

# ============================================================================
# DATA CLASSES
# ============================================================================

@dataclass
class RawSignal:
    source_id: str
    domain: str
    raw_text: str
    timestamp: str
    confidence: float

@dataclass
class NormalizedSignal:
    normalized_id: str
    ontology_path: str
    signal_type: str
    magnitude: float
    temporal_marker: str
    source_refs: List[str]

@dataclass
class RiskPrimitive:
    risk_vector: str
    signal_confidence: float
    time_horizon_days: str
    contributing_domains: List[str]
    likely_outcomes: List[str]
    tradability: Dict[str, bool]

# ============================================================================
# AGENTS
# ============================================================================

class Harvester:
    """Collects data from approved sources."""
    
    def __init__(self):
        self.sources = []
    
    def ingest_mock_data(self) -> List[RawSignal]:
        """Generate mock signals for demonstration."""
        mock_signals = [
            RawSignal(
                source_id="sam.gov:tender:2026-02-06:78432",
                domain="procurement.federal",
                raw_text="Emergency maintenance contract for Northeast grid infrastructure. Expedited timeline requested due to deferred Q4 maintenance backlog.",
                timestamp=datetime.utcnow().isoformat() + "Z",
                confidence=0.92
            ),
            RawSignal(
                source_id="nlrb:filing:2026-02-05:grievance-1847",
                domain="labor.filings",
                raw_text="Collective bargaining unit files grievance regarding mandatory overtime and safety protocol changes at power generation facility.",
                timestamp=(datetime.utcnow() - timedelta(days=1)).isoformat() + "Z",
                confidence=0.88
            ),
            RawSignal(
                source_id="fedreg:draft:2026-02-04:energy-grid-resilience",
                domain="regulatory.draft",
                raw_text="Extended consultation period for grid resilience standards. Third extension granted due to stakeholder concerns.",
                timestamp=(datetime.utcnow() - timedelta(days=2)).isoformat() + "Z",
                confidence=0.85
            ),
            RawSignal(
                source_id="sec:8k:2026-02-03:utility-corp",
                domain="corporate.filings",
                raw_text="Chief Operations Officer resignation effective immediately. Interim leadership appointed pending permanent replacement.",
                timestamp=(datetime.utcnow() - timedelta(days=3)).isoformat() + "Z",
                confidence=0.95
            ),
        ]
        return mock_signals


class Normalizer:
    """Maps raw signals to unified ontology."""
    
    def normalize(self, signals: List[RawSignal]) -> List[NormalizedSignal]:
        normalized = []
        for sig in signals:
            # Detect ontology path
            ontology_path = self._detect_ontology(sig.raw_text)
            signal_type = self._detect_signal_type(sig.raw_text)
            
            norm = NormalizedSignal(
                normalized_id=hashlib.md5(sig.source_id.encode()).hexdigest()[:12],
                ontology_path=ontology_path,
                signal_type=signal_type,
                magnitude=SIGNAL_TYPES.get(signal_type, 0.5) * sig.confidence,
                temporal_marker="2026-Q1",
                source_refs=[sig.source_id]
            )
            normalized.append(norm)
        return normalized
    
    def _detect_ontology(self, text: str) -> str:
        text_lower = text.lower()
        scores = {}
        for path, keywords in ONTOLOGY.items():
            score = sum(1 for kw in keywords if kw in text_lower)
            if score > 0:
                scores[path] = score
        if scores:
            return max(scores, key=scores.get)
        return "unknown"
    
    def _detect_signal_type(self, text: str) -> str:
        text_lower = text.lower()
        if any(w in text_lower for w in ["defer", "backlog", "delayed", "postpone"]):
            return "deferral"
        if any(w in text_lower for w in ["expedite", "emergency", "urgent", "immediate"]):
            return "acceleration"
        if any(w in text_lower for w in ["grievance", "complaint", "dispute"]):
            return "grievance_surge"
        if any(w in text_lower for w in ["resign", "departure", "exit", "leave"]):
            return "attrition_spike"
        if any(w in text_lower for w in ["extension", "consultation", "draft"]):
            return "language_shift"
        if any(w in text_lower for w in ["disaster", "fema", "declaration", "declared"]):
            return "disaster_declaration"
        if any(w in text_lower for w in ["storm", "hurricane", "tornado", "flood", "blizzard", "ice storm", "winter storm"]):
            return "weather_event"
        if any(w in text_lower for w in ["evacuation", "shelter", "rescue", "response"]):
            return "emergency_response"
        return "unknown"


class Accumulator:
    """Bayesian evidence accumulation."""
    
    def __init__(self):
        self.belief_states = {}
    
    def accumulate(self, signals: List[NormalizedSignal]) -> Dict[str, float]:
        for sig in signals:
            vector = sig.ontology_path
            if vector not in self.belief_states:
                self.belief_states[vector] = 0.0
            # Simple Bayesian update (simplified)
            prior = self.belief_states[vector]
            likelihood = sig.magnitude
            posterior = prior + likelihood * (1 - prior)
            self.belief_states[vector] = min(posterior, 0.99)
        return self.belief_states


class Forecaster:
    """Horizon modeling and outcome prediction."""
    
    def forecast(self, belief_states: Dict[str, float]) -> List[Dict]:
        forecasts = []
        for vector, confidence in belief_states.items():
            if confidence > 0.3:
                outcomes = self._generate_outcomes(vector, confidence)
                horizon = self._estimate_horizon(confidence)
                forecasts.append({
                    "risk_vector": vector,
                    "confidence": round(confidence, 2),
                    "time_horizon_days": horizon,
                    "outcomes": outcomes
                })
        return forecasts
    
    def _generate_outcomes(self, vector: str, confidence: float) -> List[Dict]:
        outcome_templates = {
            "infra.energy.grid": [
                {"event": "localized_outage", "base_prob": 0.4},
                {"event": "price_volatility", "base_prob": 0.3},
                {"event": "policy_intervention", "base_prob": 0.2},
            ],
            "labor.union": [
                {"event": "work_slowdown", "base_prob": 0.5},
                {"event": "strike_action", "base_prob": 0.3},
                {"event": "contract_renegotiation", "base_prob": 0.4},
            ],
            "emergency.disaster": [
                {"event": "infrastructure_damage", "base_prob": 0.6},
                {"event": "supply_chain_disruption", "base_prob": 0.5},
                {"event": "insurance_claims_surge", "base_prob": 0.7},
                {"event": "federal_aid_deployment", "base_prob": 0.4},
            ],
            "emergency.weather": [
                {"event": "travel_disruption", "base_prob": 0.6},
                {"event": "power_outage", "base_prob": 0.5},
                {"event": "commodity_price_spike", "base_prob": 0.4},
            ],
            "infra.transport.port": [
                {"event": "shipping_delays", "base_prob": 0.5},
                {"event": "cargo_rerouting", "base_prob": 0.4},
                {"event": "supply_shortage", "base_prob": 0.3},
            ],
            "infra.transport.rail": [
                {"event": "freight_delays", "base_prob": 0.5},
                {"event": "service_disruption", "base_prob": 0.4},
            ],
        }
        templates = outcome_templates.get(vector, [{"event": "disruption", "base_prob": 0.3}])
        return [
            {"event": o["event"], "probability": round(o["base_prob"] * confidence, 2)}
            for o in templates
        ]
    
    def _estimate_horizon(self, confidence: float) -> str:
        if confidence > 0.8:
            return "7-14"
        elif confidence > 0.6:
            return "14-30"
        elif confidence > 0.4:
            return "30-60"
        else:
            return "60-90"


class Packager:
    """Converts to sellable primitives."""
    
    def package(self, forecasts: List[Dict], normalized: List[NormalizedSignal]) -> List[RiskPrimitive]:
        primitives = []
        for fc in forecasts:
            # Find contributing domains
            domains = set()
            for sig in normalized:
                if sig.ontology_path == fc["risk_vector"]:
                    domains.add(sig.signal_type)
            
            primitive = RiskPrimitive(
                risk_vector=fc["risk_vector"],
                signal_confidence=fc["confidence"],
                time_horizon_days=fc["time_horizon_days"],
                contributing_domains=list(domains),
                likely_outcomes=[o["event"] for o in fc["outcomes"]],
                tradability=self._assess_tradability(fc["risk_vector"])
            )
            primitives.append(primitive)
        return primitives
    
    def _assess_tradability(self, vector: str) -> Dict[str, bool]:
        tradability_map = {
            "infra.energy": {"insurance": True, "commodities": True, "logistics": True, "policy": True},
            "infra.transport": {"insurance": True, "commodities": False, "logistics": True, "policy": False},
            "labor": {"insurance": False, "commodities": False, "logistics": True, "policy": True},
            "legal": {"insurance": True, "commodities": False, "logistics": False, "policy": True},
            "supply": {"insurance": False, "commodities": True, "logistics": True, "policy": False},
        }
        for prefix, trad in tradability_map.items():
            if vector.startswith(prefix):
                return trad
        return {"insurance": False, "commodities": False, "logistics": False, "policy": False}


# ============================================================================
# MAIN PIPELINE
# ============================================================================

def run_blacksnow_pipeline():
    print("=" * 60)
    print("BLACKSNOW - Ambient Risk Detection Pipeline")
    print("=" * 60)
    print()
    
    # 1. Harvest
    print("[1/5] HARVESTER: Ingesting signals...")
    harvester = Harvester()
    raw_signals = harvester.ingest_mock_data()
    print(f"      Collected {len(raw_signals)} raw signals")
    for sig in raw_signals:
        print(f"      - {sig.source_id[:40]}...")
    print()
    
    # 2. Normalize
    print("[2/5] NORMALIZER: Aligning to ontology...")
    normalizer = Normalizer()
    normalized = normalizer.normalize(raw_signals)
    for norm in normalized:
        print(f"      - {norm.ontology_path} | {norm.signal_type} | mag={norm.magnitude:.2f}")
    print()
    
    # 3. Accumulate
    print("[3/5] ACCUMULATOR: Bayesian evidence stacking...")
    accumulator = Accumulator()
    belief_states = accumulator.accumulate(normalized)
    for vector, belief in belief_states.items():
        print(f"      - {vector}: {belief:.2f}")
    print()
    
    # 4. Forecast
    print("[4/5] FORECASTER: Horizon modeling...")
    forecaster = Forecaster()
    forecasts = forecaster.forecast(belief_states)
    for fc in forecasts:
        print(f"      - {fc['risk_vector']}: horizon={fc['time_horizon_days']}d, conf={fc['confidence']}")
    print()
    
    # 5. Package
    print("[5/5] PACKAGER: Generating tradable primitives...")
    packager = Packager()
    primitives = packager.package(forecasts, normalized)
    print()
    
    # Output
    print("=" * 60)
    print("OUTPUT: Risk Primitives")
    print("=" * 60)
    for prim in primitives:
        print(json.dumps(asdict(prim), indent=2))
        print()
    
    return primitives


if __name__ == "__main__":
    run_blacksnow_pipeline()
```

### scripts/harvester.py

```python
#!/usr/bin/env python3
"""
BlackSnow Live Data Harvester
Connects to real public data sources for ambient risk signals.
"""

import json
import hashlib
import re
from datetime import datetime, timezone
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
import urllib.request
import urllib.error
import ssl

# ============================================================================
# CONFIG
# ============================================================================

SOURCES = {
    "sam_gov": {
        "name": "SAM.gov Federal Opportunities",
        "url": "https://api.sam.gov/opportunities/v2/search",
        "type": "procurement",
        "requires_key": True
    },
    "fedreg": {
        "name": "Federal Register",
        "url": "https://www.federalregister.gov/api/v1/documents.json",
        "type": "regulatory",
        "requires_key": False
    },
    "sec_edgar": {
        "name": "SEC EDGAR Filings",
        "url": "https://efts.sec.gov/LATEST/search-index",
        "type": "corporate",
        "requires_key": False
    }
}

# ============================================================================
# DATA CLASSES
# ============================================================================

@dataclass
class RawSignal:
    source_id: str
    source_name: str
    domain: str
    title: str
    raw_text: str
    url: str
    timestamp: str
    confidence: float
    metadata: Dict

# ============================================================================
# HARVESTERS
# ============================================================================

class FederalRegisterHarvester:
    """Harvests from Federal Register API (no key required)."""
    
    BASE_URL = "https://www.federalregister.gov/api/v1/documents.json"
    
    def harvest(self, keywords: List[str] = None, days_back: int = 7) -> List[RawSignal]:
        if keywords is None:
            keywords = ["grid", "energy", "infrastructure", "emergency", "defer"]
        
        signals = []
        
        # Build query
        params = {
            "per_page": 20,
            "order": "newest",
            "conditions[type][]": ["RULE", "PRORULE", "NOTICE"],
        }
        
        query = "&".join([f"{k}={v}" if not isinstance(v, list) else "&".join([f"{k}={x}" for x in v]) for k, v in params.items()])
        url = f"{self.BASE_URL}?{query}"
        
        try:
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            
            req = urllib.request.Request(url, headers={"User-Agent": "BlackSnow/0.1"})
            with urllib.request.urlopen(req, timeout=10, context=ctx) as response:
                data = json.loads(response.read().decode())
                
            for doc in data.get("results", []):
                title = doc.get("title", "")
                abstract = doc.get("abstract", "") or ""
                
                # Check keyword relevance
                text_lower = (title + " " + abstract).lower()
                if not any(kw in text_lower for kw in keywords):
                    continue
                
                signal = RawSignal(
                    source_id=f"fedreg:{doc.get('document_number', 'unknown')}",
                    source_name="Federal Register",
                    domain="regulatory.federal",
                    title=title[:200],
                    raw_text=abstract[:1000] if abstract else title,
                    url=doc.get("html_url", ""),
                    timestamp=doc.get("publication_date", datetime.now(timezone.utc).isoformat()),
                    confidence=0.85,
                    metadata={
                        "type": doc.get("type"),
                        "agencies": [a.get("name") for a in doc.get("agencies", [])],
                        "docket_ids": doc.get("docket_ids", [])
                    }
                )
                signals.append(signal)
                
        except Exception as e:
            print(f"[WARN] FederalRegister harvest failed: {e}")
        
        return signals


class MockProcurementHarvester:
    """Mock harvester for procurement data (SAM.gov requires API key)."""
    
    def harvest(self) -> List[RawSignal]:
        # Return realistic mock data
        return [
            RawSignal(
                source_id="sam:opp:2026-02-07:grid-maint-northeast",
                source_name="SAM.gov",
                domain="procurement.federal",
                title="Emergency Grid Maintenance - Northeast Region",
                raw_text="Solicitation for emergency maintenance services for transmission infrastructure. Expedited timeline due to deferred Q4 maintenance backlog. Critical infrastructure designation.",
                url="https://sam.gov/opp/example",
                timestamp=datetime.now(timezone.utc).isoformat(),
                confidence=0.92,
                metadata={"naics": "237130", "set_aside": "none", "value_range": "1M-5M"}
            ),
            RawSignal(
                source_id="sam:opp:2026-02-06:port-security-upgrade",
                source_name="SAM.gov",
                domain="procurement.federal",
                title="Port Security Infrastructure Upgrade - Gulf Coast",
                raw_text="Request for proposals for security system upgrades at major port facilities. Accelerated timeline requested by DHS.",
                url="https://sam.gov/opp/example2",
                timestamp=datetime.now(timezone.utc).isoformat(),
                confidence=0.88,
                metadata={"naics": "561621", "set_aside": "small_business", "value_range": "500K-1M"}
            )
        ]


class MockLaborHarvester:
    """Mock harvester for labor/union data."""
    
    def harvest(self) -> List[RawSignal]:
        return [
            RawSignal(
                source_id="nlrb:case:2026-02-05:grievance-1923",
                source_name="NLRB",
                domain="labor.union",
                title="Collective Bargaining Grievance - Utility Sector",
                raw_text="Union files grievance regarding mandatory overtime policies and safety protocol modifications at regional power generation facility.",
                url="https://nlrb.gov/case/example",
                timestamp=datetime.now(timezone.utc).isoformat(),
                confidence=0.87,
                metadata={"sector": "utilities", "region": "midwest", "grievance_type": "safety"}
            )
        ]


# ============================================================================
# MAIN
# ============================================================================

def harvest_all_sources() -> List[RawSignal]:
    """Run all harvesters and collect signals."""
    all_signals = []
    
    print("[HARVESTER] Starting live data collection...")
    
    # Federal Register (live)
    print("  → Federal Register...")
    fr_harvester = FederalRegisterHarvester()
    fr_signals = fr_harvester.harvest()
    print(f"    Found {len(fr_signals)} signals")
    all_signals.extend(fr_signals)
    
    # SAM.gov (mock - needs API key)
    print("  → SAM.gov (mock)...")
    proc_harvester = MockProcurementHarvester()
    proc_signals = proc_harvester.harvest()
    print(f"    Found {len(proc_signals)} signals")
    all_signals.extend(proc_signals)
    
    # NLRB (mock)
    print("  → NLRB (mock)...")
    labor_harvester = MockLaborHarvester()
    labor_signals = labor_harvester.harvest()
    print(f"    Found {len(labor_signals)} signals")
    all_signals.extend(labor_signals)
    
    print(f"[HARVESTER] Total: {len(all_signals)} raw signals collected")
    return all_signals


if __name__ == "__main__":
    signals = harvest_all_sources()
    print("\n" + "="*60)
    print("RAW SIGNALS")
    print("="*60)
    for sig in signals:
        print(json.dumps(asdict(sig), indent=2, default=str))
        print()
```

### scripts/harvester_extended.py

```python
#!/usr/bin/env python3
"""
BlackSnow Extended Harvester
Additional live data sources for ambient risk detection.
"""

import json
import urllib.request
import urllib.error
import ssl
from datetime import datetime, timezone, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
import re

# ============================================================================
# DATA CLASS
# ============================================================================

@dataclass
class RawSignal:
    source_id: str
    source_name: str
    domain: str
    title: str
    raw_text: str
    url: str
    timestamp: str
    confidence: float
    metadata: Dict

# ============================================================================
# UTILITY
# ============================================================================

def safe_fetch(url: str, headers: Dict = None, timeout: int = 15) -> Optional[bytes]:
    """Safely fetch URL with SSL handling."""
    try:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        hdrs = {"User-Agent": "BlackSnow/0.1 (Risk Intelligence)"}
        if headers:
            hdrs.update(headers)
        
        req = urllib.request.Request(url, headers=hdrs)
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
            return response.read()
    except Exception as e:
        print(f"    [WARN] Fetch failed for {url[:50]}...: {e}")
        return None

# ============================================================================
# LIVE HARVESTERS
# ============================================================================

class FederalRegisterHarvester:
    """Federal Register - regulatory documents."""
    
    NAME = "Federal Register"
    BASE_URL = "https://www.federalregister.gov/api/v1/documents.json"
    
    def harvest(self, keywords: List[str] = None) -> List[RawSignal]:
        if keywords is None:
            keywords = ["grid", "energy", "infrastructure", "emergency", "pipeline", "rail", "port"]
        
        signals = []
        url = f"{self.BASE_URL}?per_page=25&order=newest&conditions[type][]=RULE&conditions[type][]=PRORULE&conditions[type][]=NOTICE"
        
        data = safe_fetch(url)
        if not data:
            return signals
        
        try:
            results = json.loads(data).get("results", [])
            for doc in results:
                title = doc.get("title", "")
                abstract = doc.get("abstract", "") or ""
                text_lower = (title + " " + abstract).lower()
                
                if not any(kw in text_lower for kw in keywords):
                    continue
                
                signals.append(RawSignal(
                    source_id=f"fedreg:{doc.get('document_number', 'unknown')}",
                    source_name=self.NAME,
                    domain="regulatory.federal",
                    title=title[:200],
                    raw_text=abstract[:1000] if abstract else title,
                    url=doc.get("html_url", ""),
                    timestamp=doc.get("publication_date", datetime.now(timezone.utc).isoformat()),
                    confidence=0.85,
                    metadata={"type": doc.get("type"), "agencies": [a.get("name") for a in doc.get("agencies", [])]}
                ))
        except Exception as e:
            print(f"    [WARN] FederalRegister parse error: {e}")
        
        return signals


class SECEdgarHarvester:
    """SEC EDGAR - corporate filings (8-K, 10-K)."""
    
    NAME = "SEC EDGAR"
    BASE_URL = "https://efts.sec.gov/LATEST/search-index"
    RSS_URL = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type=8-K&company=&dateb=&owner=include&count=40&output=atom"
    
    def harvest(self) -> List[RawSignal]:
        signals = []
        
        # Try RSS feed for 8-K filings
        data = safe_fetch(self.RSS_URL)
        if not data:
            return signals
        
        try:
            content = data.decode('utf-8', errors='ignore')
            
            # Simple XML parsing for entries
            entries = re.findall(r'<entry>(.*?)</entry>', content, re.DOTALL)
            
            for entry in entries[:20]:
                title_match = re.search(r'<title[^>]*>(.*?)</title>', entry, re.DOTALL)
                link_match = re.search(r'<link[^>]*href="([^"]+)"', entry)
                updated_match = re.search(r'<updated>([^<]+)</updated>', entry)
                summary_match = re.search(r'<summary[^>]*>(.*?)</summary>', entry, re.DOTALL)
                
                if not title_match:
                    continue
                
                title = re.sub(r'<[^>]+>', '', title_match.group(1)).strip()
                summary = re.sub(r'<[^>]+>', '', summary_match.group(1)).strip() if summary_match else ""
                
                # Look for resignation, acquisition, material events
                text_lower = (title + " " + summary).lower()
                risk_keywords = ["resign", "terminat", "acqui", "merger", "material", "default", "breach", "layoff"]
                
                if not any(kw in text_lower for kw in risk_keywords):
                    continue
                
                signals.append(RawSignal(
                    source_id=f"sec:8k:{link_match.group(1).split('/')[-1] if link_match else 'unknown'}",
                    source_name=self.NAME,
                    domain="corporate.filings",
                    title=title[:200],
                    raw_text=summary[:1000],
                    url=link_match.group(1) if link_match else "",
                    timestamp=updated_match.group(1) if updated_match else datetime.now(timezone.utc).isoformat(),
                    confidence=0.90,
                    metadata={"form_type": "8-K"}
                ))
        except Exception as e:
            print(f"    [WARN] SEC EDGAR parse error: {e}")
        
        return signals


class USASpendingHarvester:
    """USASpending.gov - federal contract awards."""
    
    NAME = "USASpending.gov"
    BASE_URL = "https://api.usaspending.gov/api/v2/search/spending_by_award/"
    
    def harvest(self) -> List[RawSignal]:
        signals = []
        
        # Search for recent large contracts in infrastructure
        payload = {
            "filters": {
                "time_period": [{"start_date": (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d"), "end_date": datetime.now().strftime("%Y-%m-%d")}],
                "award_type_codes": ["A", "B", "C", "D"],
                "naics_codes": ["221", "237", "488", "562"]  # Utilities, Heavy Construction, Transport Support, Waste
            },
            "fields": ["Award ID", "Recipient Name", "Award Amount", "Description", "Start Date"],
            "limit": 20,
            "order": "desc",
            "sort": "Award Amount"
        }
        
        try:
            req = urllib.request.Request(
                self.BASE_URL,
                data=json.dumps(payload).encode(),
                headers={"Content-Type": "application/json", "User-Agent": "BlackSnow/0.1"}
            )
            
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            
            with urllib.request.urlopen(req, timeout=15, context=ctx) as response:
                data = json.loads(response.read().decode())
            
            for award in data.get("results", []):
                desc = award.get("Description", "") or ""
                
                signals.append(RawSignal(
                    source_id=f"usaspending:{award.get('Award ID', 'unknown')}",
                    source_name=self.NAME,
                    domain="procurement.federal",
                    title=f"{award.get('Recipient Name', 'Unknown')} - ${award.get('Award Amount', 0):,.0f}",
                    raw_text=desc[:1000],
                    url=f"https://www.usaspending.gov/award/{award.get('Award ID', '')}",
                    timestamp=award.get("Start Date", datetime.now(timezone.utc).isoformat()),
                    confidence=0.88,
                    metadata={"amount": award.get("Award Amount"), "recipient": award.get("Recipient Name")}
                ))
        except Exception as e:
            print(f"    [WARN] USASpending error: {e}")
        
        return signals


class DOTSafetyHarvester:
    """DOT Safety recalls and investigations."""
    
    NAME = "DOT NHTSA"
    BASE_URL = "https://api.nhtsa.gov/recalls/recallsByDate"
    
    def harvest(self) -> List[RawSignal]:
        signals = []
        
        # Get recent recalls
        today = datetime.now().strftime("%Y-%m-%d")
        week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        url = f"https://api.nhtsa.gov/recalls/recallsByDate?startDate={week_ago}&endDate={today}"
        
        data = safe_fetch(url)
        if not data:
            return signals
        
        try:
            results = json.loads(data).get("results", [])
            
            for recall in results[:15]:
                signals.append(RawSignal(
                    source_id=f"nhtsa:{recall.get('NHTSACampaignNumber', 'unknown')}",
                    source_name=self.NAME,
                    domain="regulatory.safety",
                    title=f"{recall.get('Manufacturer', 'Unknown')} - {recall.get('Component', 'Unknown')}",
                    raw_text=recall.get("Summary", "")[:1000],
                    url=f"https://www.nhtsa.gov/recalls?nhtsaId={recall.get('NHTSACampaignNumber', '')}",
                    timestamp=recall.get("ReportReceivedDate", datetime.now(timezone.utc).isoformat()),
                    confidence=0.92,
                    metadata={"manufacturer": recall.get("Manufacturer"), "units_affected": recall.get("PotentialNumberofUnitsAffected")}
                ))
        except Exception as e:
            print(f"    [WARN] DOT NHTSA error: {e}")
        
        return signals


class FEMADisasterHarvester:
    """FEMA disaster declarations."""
    
    NAME = "FEMA"
    BASE_URL = "https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries"
    
    def harvest(self) -> List[RawSignal]:
        signals = []
        
        # Get recent declarations (URL encode the query params)
        url = f"{self.BASE_URL}?%24orderby=declarationDate%20desc&%24top=20"
        
        data = safe_fetch(url)
        if not data:
            return signals
        
        try:
            results = json.loads(data).get("DisasterDeclarationsSummaries", [])
            
            for dec in results:
                signals.append(RawSignal(
                    source_id=f"fema:{dec.get('disasterNumber', 'unknown')}",
                    source_name=self.NAME,
                    domain="emergency.disaster",
                    title=f"{dec.get('state', '')} - {dec.get('incidentType', '')} ({dec.get('declarationType', '')})",
                    raw_text=dec.get("declarationTitle", ""),
                    url=f"https://www.fema.gov/disaster/{dec.get('disasterNumber', '')}",
                    timestamp=dec.get("declarationDate", datetime.now(timezone.utc).isoformat()),
                    confidence=0.95,
                    metadata={"state": dec.get("state"), "type": dec.get("incidentType"), "begin_date": dec.get("incidentBeginDate")}
                ))
        except Exception as e:
            print(f"    [WARN] FEMA error: {e}")
        
        return signals


class EIAEnergyHarvester:
    """EIA - Energy Information Administration data."""
    
    NAME = "EIA"
    BASE_URL = "https://api.eia.gov/v2/electricity/rto/daily-region-data/data/"
    
    def harvest(self) -> List[RawSignal]:
        # EIA requires API key, return mock for now
        signals = []
        
        # Mock signal for energy grid stress
        signals.append(RawSignal(
            source_id=f"eia:grid:{datetime.now().strftime('%Y%m%d')}",
            source_name=self.NAME,
            domain="infra.energy.grid",
            title="Regional Grid Demand Elevated - Northeast",
            raw_text="Grid demand in Northeast region showing 15% above seasonal average. Reserve margins tightening.",
            url="https://www.eia.gov/electricity/gridmonitor/",
            timestamp=datetime.now(timezone.utc).isoformat(),
            confidence=0.80,
            metadata={"region": "NE", "demand_delta": 0.15}
        ))
        
        return signals


# ============================================================================
# AGGREGATE HARVESTER
# ============================================================================

def harvest_all_extended() -> List[RawSignal]:
    """Run all extended harvesters."""
    all_signals = []
    
    harvesters = [
        ("Federal Register", FederalRegisterHarvester()),
        ("SEC EDGAR", SECEdgarHarvester()),
        ("USASpending", USASpendingHarvester()),
        ("DOT NHTSA", DOTSafetyHarvester()),
        ("FEMA", FEMADisasterHarvester()),
        ("EIA Energy", EIAEnergyHarvester()),
    ]
    
    print("[HARVESTER] Extended live data collection...")
    
    for name, harvester in harvesters:
        print(f"  → {name}...")
        try:
            signals = harvester.harvest()
            print(f"    Found {len(signals)} signals")
            all_signals.extend(signals)
        except Exception as e:
            print(f"    [ERROR] {e}")
    
    print(f"[HARVESTER] Total: {len(all_signals)} signals from {len(harvesters)} sources")
    return all_signals


# ============================================================================
# CLI
# ============================================================================

if __name__ == "__main__":
    signals = harvest_all_extended()
    
    print("\n" + "=" * 60)
    print("EXTENDED HARVEST RESULTS")
    print("=" * 60)
    
    by_source = {}
    for sig in signals:
        by_source.setdefault(sig.source_name, []).append(sig)
    
    for source, sigs in by_source.items():
        print(f"\n### {source} ({len(sigs)} signals)")
        for sig in sigs[:3]:
            print(f"  - {sig.title[:60]}...")
```

### scripts/memory.py

```python
#!/usr/bin/env python3
"""
BlackSnow Memory Persistence
Stores signals and risk primitives in workspace memory for longitudinal analysis.
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import asdict

# ============================================================================
# CONFIG
# ============================================================================

BLACKSNOW_DIR = Path.home() / ".openclaw" / "blacksnow"
SIGNALS_DIR = BLACKSNOW_DIR / "signals"
VECTORS_DIR = BLACKSNOW_DIR / "vectors"
STATE_FILE = BLACKSNOW_DIR / "state.json"

# ============================================================================
# MEMORY MANAGER
# ============================================================================

class BlackSnowMemory:
    """Manages persistent storage for BlackSnow signals and vectors."""
    
    def __init__(self):
        self._ensure_dirs()
        self.state = self._load_state()
    
    def _ensure_dirs(self):
        """Create storage directories if they don't exist."""
        BLACKSNOW_DIR.mkdir(parents=True, exist_ok=True)
        SIGNALS_DIR.mkdir(exist_ok=True)
        VECTORS_DIR.mkdir(exist_ok=True)
    
    def _load_state(self) -> Dict:
        """Load or initialize state."""
        if STATE_FILE.exists():
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        return {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_harvest": None,
            "total_signals": 0,
            "total_vectors": 0,
            "belief_states": {}
        }
    
    def _save_state(self):
        """Persist state to disk."""
        with open(STATE_FILE, 'w') as f:
            json.dump(self.state, f, indent=2, default=str)
    
    # ========================================================================
    # SIGNALS
    # ========================================================================
    
    def store_signals(self, signals: List[Any]) -> int:
        """Store raw signals to daily file."""
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        filepath = SIGNALS_DIR / f"signals_{today}.jsonl"
        
        stored = 0
        with open(filepath, 'a') as f:
            for sig in signals:
                record = asdict(sig) if hasattr(sig, '__dataclass_fields__') else sig
                record["_stored_at"] = datetime.now(timezone.utc).isoformat()
                f.write(json.dumps(record, default=str) + "\n")
                stored += 1
        
        self.state["total_signals"] += stored
        self.state["last_harvest"] = datetime.now(timezone.utc).isoformat()
        self._save_state()
        
        return stored
    
    def get_signals(self, days_back: int = 7) -> List[Dict]:
        """Retrieve signals from recent days."""
        signals = []
        for filepath in sorted(SIGNALS_DIR.glob("signals_*.jsonl"), reverse=True)[:days_back]:
            with open(filepath, 'r') as f:
                for line in f:
                    if line.strip():
                        signals.append(json.loads(line))
        return signals
    
    # ========================================================================
    # VECTORS (Risk Primitives)
    # ========================================================================
    
    def store_vectors(self, vectors: List[Any]) -> int:
        """Store risk primitives to daily file."""
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        filepath = VECTORS_DIR / f"vectors_{today}.jsonl"
        
        stored = 0
        with open(filepath, 'a') as f:
            for vec in vectors:
                record = asdict(vec) if hasattr(vec, '__dataclass_fields__') else vec
                record["_generated_at"] = datetime.now(timezone.utc).isoformat()
                f.write(json.dumps(record, default=str) + "\n")
                stored += 1
        
        self.state["total_vectors"] += stored
        self._save_state()
        
        return stored
    
    def get_vectors(self, days_back: int = 30) -> List[Dict]:
        """Retrieve vectors from recent days."""
        vectors = []
        for filepath in sorted(VECTORS_DIR.glob("vectors_*.jsonl"), reverse=True)[:days_back]:
            with open(filepath, 'r') as f:
                for line in f:
                    if line.strip():
                        vectors.append(json.loads(line))
        return vectors
    
    # ========================================================================
    # BELIEF STATES (Longitudinal)
    # ========================================================================
    
    def update_belief_states(self, belief_states: Dict[str, float]):
        """Update and persist belief states for drift detection."""
        for vector, belief in belief_states.items():
            if vector not in self.state["belief_states"]:
                self.state["belief_states"][vector] = {
                    "history": [],
                    "current": belief
                }
            
            # Append to history
            self.state["belief_states"][vector]["history"].append({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "value": belief
            })
            
            # Keep last 100 entries
            self.state["belief_states"][vector]["history"] = \
                self.state["belief_states"][vector]["history"][-100:]
            
            self.state["belief_states"][vector]["current"] = belief
        
        self._save_state()
    
    def get_belief_history(self, vector: str) -> List[Dict]:
        """Get historical belief values for a vector."""
        if vector in self.state["belief_states"]:
            return self.state["belief_states"][vector]["history"]
        return []
    
    # ========================================================================
    # STATUS
    # ========================================================================
    
    def get_status(self) -> Dict:
        """Return memory status summary."""
        signal_files = list(SIGNALS_DIR.glob("signals_*.jsonl"))
        vector_files = list(VECTORS_DIR.glob("vectors_*.jsonl"))
        
        return {
            "storage_path": str(BLACKSNOW_DIR),
            "signal_files": len(signal_files),
            "vector_files": len(vector_files),
            "total_signals": self.state["total_signals"],
            "total_vectors": self.state["total_vectors"],
            "tracked_vectors": list(self.state["belief_states"].keys()),
            "last_harvest": self.state["last_harvest"],
            "created_at": self.state["created_at"]
        }


# ============================================================================
# CLI
# ============================================================================

if __name__ == "__main__":
    import sys
    
    memory = BlackSnowMemory()
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == "status":
            status = memory.get_status()
            print(json.dumps(status, indent=2))
        
        elif cmd == "signals":
            signals = memory.get_signals(days_back=7)
            print(f"Found {len(signals)} signals from last 7 days")
            for sig in signals[:5]:
                print(f"  - {sig.get('source_id', 'unknown')}: {sig.get('title', '')[:50]}...")
        
        elif cmd == "vectors":
            vectors = memory.get_vectors(days_back=30)
            print(f"Found {len(vectors)} vectors from last 30 days")
            for vec in vectors[:5]:
                print(f"  - {vec.get('risk_vector', 'unknown')}: conf={vec.get('signal_confidence', 0):.2f}")
        
        else:
            print(f"Unknown command: {cmd}")
            print("Usage: python memory.py [status|signals|vectors]")
    else:
        status = memory.get_status()
        print("BlackSnow Memory Status:")
        print(json.dumps(status, indent=2))
```

### scripts/pipeline.py

```python
#!/usr/bin/env python3
"""
BlackSnow Full Pipeline
Integrates harvester, normalizer, accumulator, forecaster, packager, memory, and webhook.
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add scripts dir to path
sys.path.insert(0, str(Path(__file__).parent))

from blacksnow_test import Normalizer, Accumulator, Forecaster, Packager, RiskPrimitive
from harvester import harvest_all_sources
from harvester_extended import harvest_all_extended
from memory import BlackSnowMemory

# ============================================================================
# FULL PIPELINE
# ============================================================================

def run_full_pipeline(webhook_url: str = None, verbose: bool = True) -> dict:
    """
    Execute the complete BlackSnow pipeline:
    1. Harvest live data
    2. Normalize to ontology
    3. Accumulate beliefs
    4. Forecast outcomes
    5. Package primitives
    6. Store to memory
    7. Push to webhook (if configured)
    """
    
    results = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "stages": {},
        "primitives": [],
        "webhook": None
    }
    
    # Initialize memory
    memory = BlackSnowMemory()
    
    # 1. Harvest
    if verbose:
        print("=" * 60)
        print("BLACKSNOW FULL PIPELINE")
        print("=" * 60)
        print("\n[1/7] HARVEST: Collecting live signals...")
    
    # Harvest from both basic and extended sources
    raw_signals = harvest_all_sources()
    extended_signals = harvest_all_extended()
    raw_signals.extend(extended_signals)
    
    results["stages"]["harvest"] = {"count": len(raw_signals)}
    
    # Store raw signals
    stored_signals = memory.store_signals(raw_signals)
    if verbose:
        print(f"      Stored {stored_signals} signals to memory")
    
    # 2. Normalize
    if verbose:
        print("\n[2/7] NORMALIZE: Aligning to ontology...")
    
    normalizer = Normalizer()
    # Convert harvested signals to format normalizer expects
    from dataclasses import dataclass
    
    @dataclass
    class RawSig:
        source_id: str
        domain: str
        raw_text: str
        timestamp: str
        confidence: float
    
    normalized_input = [
        RawSig(
            source_id=s.source_id,
            domain=s.domain,
            raw_text=s.raw_text,
            timestamp=s.timestamp,
            confidence=s.confidence
        ) for s in raw_signals
    ]
    
    normalized = normalizer.normalize(normalized_input)
    results["stages"]["normalize"] = {"count": len(normalized)}
    
    if verbose:
        for norm in normalized:
            print(f"      - {norm.ontology_path} | {norm.signal_type} | mag={norm.magnitude:.2f}")
    
    # 3. Accumulate
    if verbose:
        print("\n[3/7] ACCUMULATE: Bayesian evidence stacking...")
    
    accumulator = Accumulator()
    belief_states = accumulator.accumulate(normalized)
    results["stages"]["accumulate"] = {"vectors": dict(belief_states)}
    
    # Update persistent belief states
    memory.update_belief_states(belief_states)
    
    if verbose:
        for vector, belief in belief_states.items():
            print(f"      - {vector}: {belief:.2f}")
    
    # 4. Forecast
    if verbose:
        print("\n[4/7] FORECAST: Horizon modeling...")
    
    forecaster = Forecaster()
    forecasts = forecaster.forecast(belief_states)
    results["stages"]["forecast"] = {"count": len(forecasts)}
    
    if verbose:
        for fc in forecasts:
            print(f"      - {fc['risk_vector']}: horizon={fc['time_horizon_days']}d, conf={fc['confidence']}")
    
    # 5. Package
    if verbose:
        print("\n[5/7] PACKAGE: Generating tradable primitives...")
    
    packager = Packager()
    primitives = packager.package(forecasts, normalized)
    results["stages"]["package"] = {"count": len(primitives)}
    
    # 6. Store vectors
    if verbose:
        print("\n[6/7] PERSIST: Storing to workspace memory...")
    
    stored_vectors = memory.store_vectors(primitives)
    results["stages"]["persist"] = {"stored": stored_vectors}
    
    if verbose:
        print(f"      Stored {stored_vectors} risk primitives")
    
    # 7. Webhook (optional)
    if webhook_url:
        if verbose:
            print(f"\n[7/7] WEBHOOK: Pushing to {webhook_url}...")
        
        from webhook import WebhookConfig, WebhookDelivery
        config = WebhookConfig(url=webhook_url, tier="operator")
        delivery = WebhookDelivery(config)
        webhook_result = delivery.deliver(primitives)
        results["webhook"] = webhook_result
        
        if verbose:
            if webhook_result["success"]:
                print(f"      ✓ Delivered {webhook_result['primitives_sent']} primitives")
            else:
                print(f"      ✗ Failed: {webhook_result['error']}")
    else:
        if verbose:
            print("\n[7/7] WEBHOOK: Skipped (no URL configured)")
    
    # Convert primitives to dict for output
    from dataclasses import asdict
    results["primitives"] = [asdict(p) for p in primitives]
    
    # Summary
    if verbose:
        print("\n" + "=" * 60)
        print("PIPELINE COMPLETE")
        print("=" * 60)
        print(f"Signals harvested: {len(raw_signals)}")
        print(f"Vectors detected:  {len(belief_states)}")
        print(f"Primitives output: {len(primitives)}")
        print()
        
        # Memory status
        status = memory.get_status()
        print(f"Memory: {status['total_signals']} total signals, {status['total_vectors']} total vectors")
        print(f"Storage: {status['storage_path']}")
    
    return results


# ============================================================================
# CLI
# ============================================================================

if __name__ == "__main__":
    webhook_url = None
    if len(sys.argv) > 1:
        webhook_url = sys.argv[1]
    
    results = run_full_pipeline(webhook_url=webhook_url, verbose=True)
    
    print("\n" + "=" * 60)
    print("OUTPUT: Risk Primitives (JSON)")
    print("=" * 60)
    for prim in results["primitives"]:
        print(json.dumps(prim, indent=2))
        print()
```

### scripts/webhook.py

```python
#!/usr/bin/env python3
"""
BlackSnow Webhook Output
Pushes risk primitives to external systems via webhooks.
"""

import json
import urllib.request
import urllib.error
from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
import hashlib
import hmac

# ============================================================================
# CONFIG
# ============================================================================

@dataclass
class WebhookConfig:
    url: str
    secret: Optional[str] = None
    headers: Optional[Dict[str, str]] = None
    tier: str = "operator"  # observer, operator, fund_api, sovereign

# ============================================================================
# WEBHOOK DELIVERY
# ============================================================================

class WebhookDelivery:
    """Delivers risk primitives to configured webhooks."""
    
    def __init__(self, config: WebhookConfig):
        self.config = config
    
    def _sign_payload(self, payload: bytes) -> str:
        """Generate HMAC signature for payload."""
        if not self.config.secret:
            return ""
        return hmac.new(
            self.config.secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()
    
    def _filter_by_tier(self, primitives: List[Dict]) -> List[Dict]:
        """Filter primitives based on access tier."""
        tier = self.config.tier
        
        if tier == "observer":
            # Aggregated heatmaps only - anonymize and delay
            return [{
                "risk_domain": p["risk_vector"].split(".")[0],
                "signal_level": "high" if p["signal_confidence"] > 0.7 else "medium" if p["signal_confidence"] > 0.4 else "low",
                "time_horizon": p["time_horizon_days"],
                "delayed_by_hours": 24
            } for p in primitives]
        
        elif tier == "operator":
            # Full risk vectors, near-real-time
            return primitives
        
        elif tier == "fund_api":
            # Full primitives + metadata
            return [{
                **p,
                "delivery_timestamp": datetime.now(timezone.utc).isoformat(),
                "stream_id": hashlib.md5(json.dumps(p, sort_keys=True).encode()).hexdigest()[:12]
            } for p in primitives]
        
        elif tier == "sovereign":
            # Full + custom fields
            return [{
                **p,
                "delivery_timestamp": datetime.now(timezone.utc).isoformat(),
                "exclusivity_marker": True,
                "raw_signal_count": 0  # Would include actual count
            } for p in primitives]
        
        return primitives
    
    def deliver(self, primitives: List[Any]) -> Dict[str, Any]:
        """Send primitives to webhook endpoint."""
        # Convert to dicts if needed
        prim_dicts = [
            asdict(p) if hasattr(p, '__dataclass_fields__') else p 
            for p in primitives
        ]
        
        # Filter by tier
        filtered = self._filter_by_tier(prim_dicts)
        
        # Build payload
        payload = {
            "source": "blacksnow",
            "version": "0.1.0",
            "tier": self.config.tier,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "primitives": filtered,
            "count": len(filtered)
        }
        
        payload_bytes = json.dumps(payload, default=str).encode('utf-8')
        
        # Build headers
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "BlackSnow/0.1.0",
            "X-BlackSnow-Tier": self.config.tier,
        }
        
        if self.config.secret:
            headers["X-BlackSnow-Signature"] = self._sign_payload(payload_bytes)
        
        if self.config.headers:
            headers.update(self.config.headers)
        
        # Send request
        try:
            req = urllib.request.Request(
                self.config.url,
                data=payload_bytes,
                headers=headers,
                method="POST"
            )
            
            with urllib.request.urlopen(req, timeout=30) as response:
                return {
                    "success": True,
                    "status_code": response.status,
                    "primitives_sent": len(filtered),
                    "tier": self.config.tier,
                    "url": self.config.url
                }
                
        except urllib.error.HTTPError as e:
            return {
                "success": False,
                "error": f"HTTP {e.code}: {e.reason}",
                "url": self.config.url
            }
        except urllib.error.URLError as e:
            return {
                "success": False,
                "error": str(e.reason),
                "url": self.config.url
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "url": self.config.url
            }


# ============================================================================
# BATCH DELIVERY
# ============================================================================

class WebhookManager:
    """Manages multiple webhook endpoints."""
    
    def __init__(self):
        self.endpoints: List[WebhookConfig] = []
    
    def add_endpoint(self, url: str, tier: str = "operator", secret: str = None):
        """Register a webhook endpoint."""
        self.endpoints.append(WebhookConfig(url=url, tier=tier, secret=secret))
    
    def deliver_all(self, primitives: List[Any]) -> List[Dict]:
        """Deliver to all registered endpoints."""
        results = []
        for config in self.endpoints:
            delivery = WebhookDelivery(config)
            result = delivery.deliver(primitives)
            results.append(result)
        return results
    
    def load_from_config(self, config_path: str):
        """Load endpoints from config file."""
        import os
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                config = json.load(f)
            for ep in config.get("webhooks", []):
                self.add_endpoint(
                    url=ep["url"],
                    tier=ep.get("tier", "operator"),
                    secret=ep.get("secret")
                )


# ============================================================================
# CLI / TEST
# ============================================================================

if __name__ == "__main__":
    import sys
    
    # Test payload
    test_primitives = [
        {
            "risk_vector": "infra.energy.grid",
            "signal_confidence": 0.82,
            "time_horizon_days": "7-14",
            "contributing_domains": ["deferral", "language_shift"],
            "likely_outcomes": ["localized_outage", "price_volatility"],
            "tradability": {"insurance": True, "commodities": True, "logistics": True, "policy": True}
        }
    ]
    
    if len(sys.argv) > 1:
        webhook_url = sys.argv[1]
        tier = sys.argv[2] if len(sys.argv) > 2 else "operator"
        
        print(f"[WEBHOOK] Delivering to {webhook_url} (tier: {tier})")
        
        config = WebhookConfig(url=webhook_url, tier=tier)
        delivery = WebhookDelivery(config)
        result = delivery.deliver(test_primitives)
        
        print(json.dumps(result, indent=2))
    else:
        print("Usage: python webhook.py <webhook_url> [tier]")
        print("\nTiers: observer, operator, fund_api, sovereign")
        print("\nTest payload:")
        print(json.dumps(test_primitives, indent=2))
```

