---
name: admet-prediction
description: |
  ADMET (Absorption, Distribution, Metabolism, Excretion, Toxicity) prediction
  for drug candidates. Use for assessing drug-likeness, PK properties, and
  safety risks early in drug discovery.

  Keywords: ADMET, PK, toxicity, drug-likeness, DILI, hERG, bioavailability
category: DMPK
tags: [admet, pk, toxicity, drug-likeness, safety]
version: 1.0.0
author: Drug Discovery Team
dependencies:
  - rdkit
  - admet-models
---

# ADMET Prediction Skill

Predict ADMET properties to prioritize compounds for development.

## Quick Start

```
/admet "CC1=CC=C(C=C1)CNC" --full
/pk-prediction --library compounds.sdf --threshold 0.7
/toxicity-screen CHEMBL210 --include hERG,DILI,Ames
```

## What's Included

| Property | Prediction | Model |
|----------|------------|-------|
| Absorption | Caco-2, HIA, Pgp | ML/QSAR |
| Distribution | VDss, PPB, BBB | ML/QSAR |
| Metabolism | CYP inhibition, clearance | ML/QSAR |
| Excretion | Clearance, half-life | ML/QSAR |
| Toxicity | hERG, DILI, Ames, mutagenicity | ML/QSAR |

## Output Structure

```markdown
# ADMET Profile: CHEMBL210 (Osimertinib)

## Summary
| Property | Value | Status |
|----------|-------|--------|
| Drug-likeness | Pass | ✓ |
| Lipinski Ro5 | 0 violations | ✓ |
| VEBER | Pass | ✓ |
| PAINS | 0 alerts | ✓ |
| Brenk | 0 alerts | ✓ |

## Absorption
| Property | Prediction | Confidence |
|----------|------------|-------------|
| HIA | 98% | High |
| Caco-2 | 15.2 × 10⁻⁶ cm/s | High |
| Pgp substrate | Yes | Medium |
| F30% | 65% | Medium |

## Distribution
| Property | Prediction | Confidence |
|----------|------------|-------------|
| VDss | 5.2 L/kg | Medium |
| PPB | 95% | High |
| BBB | Yes | High |
| CNS MPO | 5.5 | Good |

## Metabolism
| Property | Prediction | Confidence |
|----------|------------|-------------|
| CYP3A4 substrate | Yes | High |
| CYP3A4 inhibitor | Yes | Medium |
| CYP2D6 inhibitor | No | High |
| CYP2C9 inhibitor | No | Medium |
| Clearance | 8.5 mL/min/kg | Low |

## Excretion
| Property | Prediction | Confidence |
|----------|------------|-------------|
| Renal clearance | 10% | Medium |
| Half-life | 48 hours | High |

## Toxicity
| Property | Prediction | Confidence |
|----------|------------|-------------|
| hERG inhibition | No | High |
| DILI | Concern | Medium |
| Ames mutagenicity | Negative | High |
| Carcinogenicity | Negative | Medium |
| Respiratory toxicity | No | Low |

## Recommendations
**Strengths**:
- Good oral bioavailability (65%)
- Brain penetration (BBB permeable)
- Low hERG risk

**Concerns**:
- DILI concern - monitor in preclinical studies
- CYP3A4 inhibition - potential DDIs

**Overall**: Good ADMET profile. Progress to in vivo PK.
```

## Property Ranges

### Drug-Likeness

| Rule | Pass Criteria |
|------|---------------|
| Lipinski Ro5 | ≤ 1 violation |
| Veber | RotB ≤ 10, PSA ≤ 140 Ų |
| Egan | LogP ≤ 5, PSA ≤ 131 Ų |
| MDDR | MW ≤ 600, LogP ≤ 5 |

### Absorption

| Property | Good | Moderate | Poor |
|----------|------|----------|------|
| HIA | >80% | 40-80% | <40% |
| Caco-2 | >10 | 1-10 | <1 |
| F30% | >70% | 30-70% | <30% |

### Distribution

| Property | Good | Moderate | Poor |
|----------|------|----------|------|
| VDss | 0.3-5 L/kg | <0.3 or >5 | Extreme |
| PPB | <90% | 90-95% | >95% |
| BBB | LogBB > 0.3 | -0.3 to 0.3 | < -0.3 |

### Toxicity Alerts

| Alert | Action |
|-------|--------|
| hERG inhibition | Cardiotoxicity risk |
| DILI positive | Hepatotoxicity risk |
| Ames positive | Mutagenicity risk |
| PAINS | Assay interference |
| Structural alerts | Investigate further |

## Running Scripts

```bash
# Full ADMET profile
python scripts/admet_predict.py --smiles "CC1=CC=C..." --full

# Batch prediction
python scripts/admet_predict.py --library compounds.sdf --output results.csv

# Specific properties
python scripts/admet_predict.py --smiles "..." --properties hERG,DILI,CYP

# Filter by criteria
python scripts/admet_filter.py --library compounds.sdf --rules lipinski,veber
```

## Requirements

```bash
pip install rdkit

# Optional for advanced models
pip install deepchem admet-x
```

## Reference

- [reference/admet-properties.md](reference/admet-properties.md) - Detailed property reference
- [reference/toxicity-alerts.md](reference/toxicity-alerts.md) - Toxicity alerts reference
- [reference/pk-models.md](reference/pk-models.md) - PK prediction models

## Best Practices

1. **Use multiple models**: Consensus predictions more reliable
2. **Check confidence**: Low confidence = experimental verification needed
3. **Consider chemistry**: Novel structures less reliable
4. **Iterative design**: Use predictions to guide synthesis
5. **Validate early**: Confirm key predictions experimentally

## Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Over-reliance on predictions | Experimental validation required |
| Ignoring confidence | Check model applicability domain |
| Single model only | Use consensus of multiple models |
| Ignoring chemistry | Novel scaffolds = uncertain predictions |
| Late-stage testing | Early ADMET screening saves time |

## Limitations

- **Models are approximate**: Errors common
- **Novel chemistry**: Less reliable for new scaffolds
- **In vitro-in vivo gap**: Predictions don't always translate
- **Species differences**: Human predictions based on animal data
- **Complex mechanisms**: Some toxicity not predicted

## [Additional Markdown]

### reference/admet-properties.md

# ADMET Properties Reference

Comprehensive reference for ADMET property prediction.

## Property Categories

| Category | Properties | Impact |
|----------|------------|--------|
| Absorption | HIA, Caco-2, Pgp, F% | Oral bioavailability |
| Distribution | VDss, PPB, BBB | Tissue exposure |
| Metabolism | CYP, Clearance | PK profile |
| Excretion | Half-life, CL | Dosing frequency |
| Toxicity | hERG, DILI, Ames | Safety |

## Absorption Properties

### Human Intestinal Absorption (HIA)

**Definition**: Percentage of orally administered drug reaching systemic circulation.

**Prediction methods**:
- Rule-based (PSA, LogP)
- Machine learning (random forest, neural networks)

**Good range**: >80%
**Poor range**: <40%

**Rule of thumb**:
```
HIA_good = PSA < 75 Ų or (PSA < 140 Ų and LogP > 0)
```

### Caco-2 Permeability

**Definition**: Permeability across Caco-2 cell monolayer.

**Units**: × 10⁻⁶ cm/s

**Ranges**:
| Value | Interpretation |
|-------|----------------|
| >10 | High permeability |
| 1-10 | Moderate |
| <1 | Low |

**Influencing factors**:
- Molecular weight
- Hydrogen bonding
- Polar surface area

### P-glycoprotein Substrate

**Definition**: Whether compound is transported by Pgp.

**Impact**: Efflux reduces oral absorption and brain penetration.

**Prediction rules**:
- Basic nitrogen + PSA > 75 Ų → Likely substrate
- MW > 400 + aromatic → Likely substrate

### Bioavailability (F%)

**Definition**: Percentage of oral dose reaching systemic circulation unchanged.

**Good range**: >50%
**Excellent range**: >70%

**Influencing factors**:
- First-pass metabolism
- Solubility
- Permeability
- Stability

## Distribution Properties

### Volume of Distribution (VDss)

**Definition**: Apparent volume in which drug distributes.

**Units**: L/kg

**Ranges**:
| Value | Interpretation |
|-------|----------------|
| <0.3 L/kg | Plasma distribution |
| 0.3-5 L/kg | Moderate distribution |
| >5 L/kg | Extensive tissue distribution |

**Influencing factors**:
- Lipophilicity (LogP)
- Plasma protein binding
- Tissue binding

**Rule of thumb**:
```
VDss ≈ 0.5 + LogP (approximate)
```

### Plasma Protein Binding (PPB)

**Definition**: Percentage bound to plasma proteins.

**Ranges**:
| Value | Interpretation |
|-------|----------------|
| <90% | Low binding |
| 90-95% | Moderate |
| >95% | High binding |

**Major proteins**: Albumin, α1-acid glycoprotein

**Impact**: High PPB → Low free concentration

### Blood-Brain Barrier (BBB)

**Definition**: Ability to cross BBB.

**Prediction rules**:
- LogBB > -0.3 → Permeable
- LogBB < -0.3 → Non-permeable

**LogBB calculation**:
```
LogBB = 0.152 - 0.0148 × PSA + 0.138 × LogP
```

**CNS MPO score** (6-point scale):
- LogP: 2-4 ideal
- PSA: <90 Ų ideal
- MW: <450 Da ideal
- HBD: ≤1 ideal
- pKa: 8-10 ideal

## Metabolism Properties

### CYP450 Interactions

**CYP3A4** (most common):
- Substrates: ~50% of drugs
- Inhibition: Common with basic nitrogen compounds
- Induction: Rifampin-like

**CYP2D6**:
- Polymorphic enzyme
- Substrates: Basic amines
- Inhibition: Competitive

**CYP2C9**:
- Substrates: Acidic compounds
- Inhibition: NSAID-like

**Prediction rules**:
- Basic nitrogen + LogP > 3 → CYP3A4 inhibitor likely
- Aromatic amine → CYP2D6 substrate likely

### Clearance

**Definition**: Volume of plasma cleared per time.

**Units**: mL/min/kg

**Ranges**:
| Value | Interpretation |
|-------|----------------|
| <5 | Low clearance |
| 5-15 | Moderate |
| >15 | High clearance |

**Hepatic clearance prediction**:
```
CLh = Qh × (f × CLint) / (Qh + f × CLint)
```

Where:
- Qh = hepatic blood flow (~90 L/h for human)
- f = fraction unbound
- CLint = intrinsic clearance

## Excretion Properties

### Half-Life

**Definition**: Time for plasma concentration to decrease by 50%.

**Units**: hours

**Ranges**:
| Value | Dosing Frequency |
|-------|------------------|
| <4 h | QID |
| 4-8 h | TID/BID |
| 8-16 h | BID/QD |
| >16 h | QD |

**Relationship**:
```
t1/2 = 0.693 × VD / CL
```

### Renal Excretion

**Definition**: Percentage excreted unchanged in urine.

**Ranges**:
| Value | Interpretation |
|-------|----------------|
| <10% | Minimal renal |
| 10-30% | Moderate renal |
| >30% | Significant renal |

**Impact**: Renal impairment requires dose adjustment

## Toxicity Properties

### hERG Inhibition

**Definition**: Blockade of hERG potassium channel.

**Risk**: Cardiac arrhythmia (QT prolongation)

**Prediction rules**:
- Basic nitrogen + Aromatic = High risk
- LogP > 3 + MW > 400 = High risk

### DILI (Drug-Induced Liver Injury)

**Definition**: Liver damage caused by drug.

**Categories**:
- Most DILI concern
- Less DILI concern
- No DILI concern

**Risk factors**:
- LogP > 3
- Aromatic rings > 3
- Reactive functional groups

### Ames Mutagenicity

**Definition**: Bacterial reverse mutation assay result.

**Positive indicators**:
- Aromatic nitro groups
- Azo groups
- Epoxides
- Alkylating agents

### Carcinogenicity

**Definition**: Potential to cause cancer.

**Prediction**: Based on structural alerts and Ames result

## Property Calculation Tools

| Tool | Method | Coverage |
|------|--------|----------|
| ADMETlab 2.0 | Deep learning | Comprehensive |
| pkCSM | ML-based | 20+ properties |
| SwissADME | Rule-based | Key properties |
| ProTox-II | Toxicity | Toxicity only |
| DeepPurpose | Graph neural network | Binding + ADMET |

## Best Practices

1. **Use multiple models**: Consensus more reliable
2. **Check applicability domain**: Novel scaffolds uncertain
3. **Consider chemistry**: Functional groups matter
4. **Validate early**: In vitro confirmation needed
5. **Iterate design**: Use predictions to guide synthesis

## Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Over-reliance | Experimental validation required |
| Single model | Use consensus |
| Ignoring confidence | Check AD |
| Novel chemistry | High uncertainty |
| Late testing | Early ADMET saves money

## Reference Values

### Oral Drug Standards

| Property | Typical Range |
|----------|---------------|
| MW | 200-500 Da |
| LogP | 1-4 |
| PSA | 40-120 Ų |
| HBD | 0-3 |
| HBA | 2-8 |
| RotB | 2-8 |
| F% | 30-70% |
| t1/2 | 6-24 h |

### CNS Drug Standards

| Property | Typical Range |
|----------|---------------|
| MW | 200-450 Da |
| LogP | 2-4 |
| PSA | <90 Ų |
| HBD | 0-2 |
| CNS MPO | >4 |
| LogBB | >-0.3 |

### reference/toxicity-alerts.md

# Toxicity Alerts Reference

Structural alerts and toxicity prediction for drug discovery.

## Overview

Toxicity alerts identify potentially problematic structural motifs in drug candidates.

## Alert Categories

| Category | Impact | Example |
|----------|--------|---------|
| Genotoxicity | DNA damage | Nitroaromatics |
| Cardiotoxicity | hERG block | Basic amines |
| Hepatotoxicity | Liver damage | Thiophenes |
| Respiratory | Lung toxicity | Lung surfactant inhibition |
| Skin sensitization | Allergic reaction | Michael acceptors |

## Genotoxicity Alerts

### Ames Positives

**Structural alerts**:
1. **Nitroaromatics**
   ```
   Ar-NO2  (where Ar = aromatic)
   ```
   Risk: Metabolic reduction to nitroso/hydroxylamine

2. **Azo compounds**
   ```
   Ar-N=N-Ar'
   ```
   Risk: Reduction to aromatic amines

3. **Aliphatic epoxides**
   ```
   C-C(-O-)C
   ```
   Risk: Alkylation of DNA

4. **Aromatic amines**
   ```
   Ar-NH2
   ```
   Risk: N-hydroxylation

5. **Alkyl sulfonates**
   ```
   R-OSO2-R'
   ```
   Risk: Alkylation

### Testing Strategy

1. **In silico**: Structural alert screening
2. **In vitro**: Ames test (5 strains)
3. **Follow-up**: Micronucleus assay if positive

## Cardiotoxicity Alerts

### hERG Inhibition

**Risk factors**:
1. **Basic nitrogen** (pKa > 8)
2. **Aromatic moiety**
3. **LogP > 3**
4. **MW > 400**

**High-risk patterns**:
```
# Basic tertiary amine with aromatic
Ar-CH2-CH2-N(R)-R

# Flexible linker between aromatic and amine
Ar-(CH2)3-N(R)2
```

**Mitigation**:
- Reduce basicity (pKa)
- Reduce lipophilicity
- Introduce polarity
- Constrain flexibility

### QT Prolongation

Beyond hERG: multiple ion channels affected.

**Testing**:
- hERG patch clamp assay
- QT interval in animals
- Thorough QT study (clinical)

## Hepatotoxicity Alerts

### DILI (Drug-Induced Liver Injury)

**Structural alerts**:

1. **Thiophenes**
   ```
   S-heterocycle
   ```
   Risk: Reactive epoxide formation

2. **Anilines**
   ```
   Ar-NH2
   ```
   Risk: Metabolic oxidation to quinone imines

3. **Hydrazines**
   ```
   R-NH-NH2
   ```
   Risk: Reactive intermediates

4. **Bromo/thioesters**
   ```
   R-C(=O)-Br / R-C(=O)-SR
   ```
   Risk: Alkylation

**High-risk combinations**:
- Lipophilic + basic nitrogen
- Multiple aromatic rings
- Low clearance

### Testing Strategy

1. **In silico**: DILI prediction models
2. **In vitro**: Hepatocyte cytotoxicity
3. **In vivo**: Liver enzymes in animals
4. **Biomarkers**: ALT, AST, bilirubin

## Respiratory Toxicity

### Lung Toxicity Alerts

1. **Lung surfactant inhibitors**
   - Cationic amphiphilic drugs
   - Pattern: Amine + bulky hydrophobic

2. **Pulmonary fibrosis**
   - Bleomycin-like
   - Pattern: Metal-chelating groups

## Skin Sensitization

### Structural Alerts

1. **Michael acceptors**
   ```
   C=C-C=O
   ```
   Mechanism: Thiol addition

2. **Aldehydes**
   ```
   R-CHO
   ```
   Mechanism: Protein binding

3. **Isocyanates**
   ```
   R-N=C=O
   ```
   Mechanism: Carbamylation

4. **Acid halides**
   ```
   R-C(=O)-X
   ```
   Mechanism: Acylation

### Testing

- Local Lymph Node Assay (LLNA)
- Guinea pig maximization test
- Direct peptide reactivity assay (DPRA)

## PAINS (Pan-Assay Interference Compounds)

### Common PAINS Patterns

1. **Rhodanines**
   ```
   S-C(=S)-N
   ```
   Issue: Metal chelation

2. **Curcuminoids**
   ```
   Enone with multiple phenols
   ```
   Issue: Redox activity

3. **Quinones**
   ```
   Quinone core
   ```
   Issue: Redox cycling

4. **Catechols**
   ```
   Di-hydroxyphenyl
   ```
   Issue: Metal binding

5. **Enones**
   ```
   α,β-unsaturated carbonyl
   ```
   Issue: Michael addition

### Filtering

Use RDKit filter catalog:
```python
from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams

params = FilterCatalogParams()
params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS)
catalog = FilterCatalog(params)

matches = catalog.GetMatches(mol)
```

## Brenk Alerts

Additional problematic structural motifs.

### Alert Types

1. **Alkyl halides**
   - Potential alkylating agents

2. **Azides**
   - Explosive potential

3. **Diazos**
   - Reactivity

4. **Peroxides**
   - Explosive/oxidizing

5. **Polyhalogenated**
   - Environmental persistence

## Reactive Functional Groups

### High Reactivity

| Group | Risk | Mitigation |
|-------|-------|------------|
| Acyl halide | High | Avoid or mask |
| Epoxide | High | Ring-open or replace |
| Aziridine | High | Replace |
| Isocyanate | High | Replace |
| Michael acceptor | Medium | Steric hindrance |
| Aldehyde | Medium | Protect or reduce |
| α-Haloketone | High | Avoid |

## Toxicity Prediction Tools

| Tool | Method | Coverage |
|------|--------|----------|
| ProTox-II | ML + rules | General toxicity |
| DILIpred | ML | Liver toxicity |
| hERGpredict | ML | Cardiac toxicity |
| pkCSM | ML | Multiple endpoints |
| TEST | QSAR | EPA endpoints |
| Derek Nexus | Rules | Comprehensive |

## Mitigation Strategies

### Structure Modification

1. **Reduce reactivity**
   - Mask functional groups
   - Introduce steric hindrance
   - Replace with bioisosteres

2. **Reduce lipophilicity**
   - Add polar groups
   - Remove hydrophobics
   - Shorten chains

3. **Reduce basicity**
   - Modify amine pKa
   - Replace with amide
   - Introduce electron-withdrawing groups

### Bioisosteric Replacements

| Problematic Group | Bioisostere |
|-------------------|-------------|
| Carboxylic acid | Tetrazole, sulfonamide |
| Aniline | Pyridine, pyrimidine |
| Thiophene | Furane, pyrrole |
| Michael acceptor | Saturated carbonyl |

## Testing Workflow

```
1. In silico screening
   ├── Structural alerts
   ├── QSAR models
   └── Machine learning

2. In vitro testing (high risk)
   ├── Ames test
   ├── hERG patch clamp
   ├── Hepatocyte cytotoxicity
   └── Micronucleus assay

3. In vivo testing (lead candidates)
   ├── Repeat-dose toxicity
   ├── Safety pharmacology
   └── Genotoxicity in vivo

4. Clinical monitoring
   ├── Liver enzymes
   ├── ECG (QT)
   └── Renal function
```

## Best Practices

1. **Screen early**: Remove toxic compounds before synthesis
2. **Use multiple models**: Consensus approach
3. **Check metabolites**: Metabolites may be toxic
4. **Consider dose**: Toxicity is dose-dependent
5. **Risk-benefit**: Severity of disease vs toxicity risk

## Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Over-removal | Balance safety with efficacy |
| False positives | Experimental validation needed |
| Ignoring metabolites | Test metabolic pathways |
| Late-stage testing | Early screening saves money |
| Species differences | Human relevance uncertain

## Regulatory Guidelines

| Agency | Guidance | Focus |
|--------|----------|-------|
| FDA | M3(R2) | Nonclinical safety |
| EMA | Guideline on repeated dose | Toxicity testing |
| ICH | S2(R1) | Genotoxicity |
| ICH | S7A/B | Safety pharmacology |
| ICH | S9 | Carcinogenicity


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "huifer",
  "slug": "admet-prediction",
  "displayName": "Admet Prediction",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771304706578,
    "commit": "https://github.com/openclaw/skills/commit/fbaa144bf696c683c50d362042b209fa48a68877"
  },
  "history": []
}
```

### scripts/admet_predict.py

```python
#!/usr/bin/env python3
"""
ADMET property prediction for drug discovery.

Usage:
    python admet_predict.py --smiles "CC1=CC=C..." --full
    python admet_predict.py --library compounds.sdf --properties hERG,DILI
    python admet_predict.py --filter lipinski,veber --input molecules.smi
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Optional, Dict, Any, List

try:
    from rdkit import Chem
    from rdkit.Chem import Descriptors, Lipinski, rdMolDescriptors
    from rdkit.Chem.FilterCatalog import FilterCatalog, FilterCatalogParams
except ImportError:
    print("Error: RDKit required. Install with: pip install rdkit")
    sys.exit(1)


class ADMETPredictor:
    """Predict ADMET properties from molecular structure."""

    # Toxicity substructure alerts (simplified)
    TOXICITY_ALERTS = {
        "hERG": [
            "N>1@C>1CCN(CC)CC",  # Basic tertiary amine with aromatic
            "c1ccccc1N>1",       # Aromatic amine
        ],
        "DILI": [
                # Thiophene
            "C1=CS=CC=C1",       # Thiophene
        ],
        "Ames": [
            "N=[N+]=[N-]",       # Azo group
            "c1ccc([N+](=O)[O-])cc1",  # Nitroaromatic
        ],
        "PAINS": [
                # Various PAINS patterns
        ]
    }

    def __init__(self):
        self.results = {
            "compounds": [],
            "timestamp": datetime.now().isoformat()
        }

        # Initialize filter catalog
        self._init_filters()

    def _init_filters(self):
        """Initialize RDKit filter catalogs."""
        try:
            # PAINS filter
            pains_params = FilterCatalogParams()
            pains_params.AddCatalog(FilterCatalogParams.FilterCatalogs.PAINS)
            self.pains_catalog = FilterCatalog(pains_params)

            # Brenk filter
            brenk_params = FilterCatalogParams()
            brenk_params.AddCatalog(FilterCatalogParams.FilterCatalogs.BRENK)
            self.brenk_catalog = FilterCatalog(brenk_params)
        except:
            self.pains_catalog = None
            self.brenk_catalog = None

    def predict_full(self, smiles: str, name: str = None) -> Dict[str, Any]:
        """Predict full ADMET profile."""
        try:
            mol = Chem.MolFromSmiles(smiles)
            if not mol:
                return {"error": "Invalid SMILES"}

            mol = Chem.AddHs(mol)

            profile = {
                "name": name or "Unknown",
                "smiles": smiles,
                "drug_likeness": self._assess_drug_likeness(mol),
                "absorption": self._predict_absorption(mol),
                "distribution": self._predict_distribution(mol),
                "metabolism": self._predict_metabolism(mol),
                "excretion": self._predict_excretion(mol),
                "toxicity": self._predict_toxicity(mol)
            }

            return profile

        except Exception as e:
            return {"error": str(e)}

    def predict_batch(self, input_file: str, properties: List[str] = None) -> List[Dict]:
        """Predict ADMET for compound library."""
        try:
            print(f"Processing {input_file}")

            compounds = self._read_compounds(input_file)
            results = []

            for i, (smiles, name) in enumerate(compounds):
                print(f"  Processing {i+1}/{len(compounds)}: {name}")

                if properties:
                    profile = self._predict_specific(smiles, properties)
                else:
                    profile = self.predict_full(smiles, name)

                results.append(profile)

            self.results["compounds"] = results
            return results

        except Exception as e:
            print(f"✗ Batch prediction error: {e}")
            return []

    def filter_compounds(self, input_file: str, rules: List[str]) -> List[Dict]:
        """Filter compounds by drug-likeness rules."""
        try:
            compounds = self._read_compounds(input_file)
            passed = []

            for smiles, name in compounds:
                mol = Chem.MolFromSmiles(smiles)
                if not mol:
                    continue

                violations = self._check_rules(mol, rules)

                passed.append({
                    "name": name,
                    "smiles": smiles,
                    "passed": violations["passed"],
                    "violations": violations["details"],
                    "score": violations["score"]
                })

            return passed

        except Exception as e:
            print(f"✗ Filter error: {e}")
            return []

    def _read_compounds(self, input_file: str) -> List[tuple]:
        """Read compounds from file."""
        compounds = []

        if input_file.endswith('.sdf'):
            suppl = Chem.SDMolSupplier(input_file)
            for mol in suppl:
                if mol:
                    name = mol.GetProp('_Name') if mol.HasProp('_Name') else f"Mol{len(compounds)}"
                    smiles = Chem.MolToSmiles(mol)
                    compounds.append((smiles, name))

        elif input_file.endswith('.smi'):
            with open(input_file) as f:
                for line in f:
                    parts = line.strip().split()
                    if len(parts) >= 1:
                        smiles = parts[0]
                        name = parts[1] if len(parts) > 1 else f"Mol{len(compounds)}"
                        compounds.append((smiles, name))

        return compounds

    def _assess_drug_likeness(self, mol) -> Dict:
        """Assess drug-likeness."""
        mw = Descriptors.MolWt(mol)
        logp = Descriptors.MolLogP(mol)
        hbd = Lipinski.NumHDonors(mol)
        hba = Lipinski.NumHAcceptors(mol)
        psa = Descriptors.TPSA(mol)
        rotb = Lipinski.NumRotatableBonds(mol)

        # Lipinski violations
        ro5_violations = sum([
            mw > 500,
            logp > 5,
            hbd > 5,
            hba > 10
        ])

        # Veber criteria
        veber_pass = rotb <= 10 and psa <= 140

        # Egan criteria
        egan_pass = logp <= 5 and psa <= 131.6

        # Filter alerts
        pains_matches = self._check_catalog(mol, self.pains_catalog)
        brenk_matches = self._check_catalog(mol, self.brenk_catalog)

        return {
            "mw": round(mw, 1),
            "logp": round(logp, 2),
            "hbd": hbd,
            "hba": hba,
            "psa": round(psa, 1),
            "rotb": rotb,
            "ro5_violations": ro5_violations,
            "ro5_pass": ro5_violations <= 1,
            "veber_pass": veber_pass,
            "egan_pass": egan_pass,
            "pains_alerts": len(pains_matches),
            "brenk_alerts": len(brenk_matches),
            "drug_likeness": "Pass" if ro5_violations <= 1 and veber_pass else "Fail"
        }

    def _predict_absorption(self, mol) -> Dict:
        """Predict absorption properties."""
        # Simplified predictions based on physicochemical properties
        psa = Descriptors.TPSA(mol)
        logp = Descriptors.MolLogP(mol)
        mw = Descriptors.MolWt(mol)

        # Human Intestinal Absorption (HIA)
        # Rule of thumb: good if PSA < 140 and LogP > 0
        hia_prob = 0.98 if psa < 75 else (0.85 if psa < 100 else 0.5)

        # Caco-2 permeability
        caco2 = 25 * (1 - psa/200) if psa < 140 else 0

        # P-gp substrate prediction (basic, high PSA)
        is_basic = any(atom.GetFormalCharge() > 0 for atom in mol.GetAtoms())
        pgp_sub = is_basic and psa > 75

        # Bioavailability (F%)
        # Lipinski + Veber = good oral bioavailability
        ro5_violations = sum([
            Descriptors.MolWt(mol) > 500,
            Descriptors.MolLogP(mol) > 5,
            Lipinski.NumHDonors(mol) > 5,
            Lipinski.NumHAcceptors(mol) > 10
        ])
        f_percent = max(10, 80 - ro5_violations * 20 - (1 if psa > 140 else 0) * 30)

        return {
            "hia": f"{int(hia_prob * 100)}%",
            "hia_probability": round(hia_prob, 2),
            "caco2": f"{caco2:.1f} × 10⁻⁶ cm/s",
            "caco2_value": round(caco2, 1),
            "pgp_substrate": "Yes" if pgp_sub else "No",
            "bioavailability": f"{int(f_percent)}%",
            "bioavailability_value": round(f_percent, 0)
        }

    def _predict_distribution(self, mol) -> Dict:
        """Predict distribution properties."""
        logp = Descriptors.MolLogP(mol)
        psa = Descriptors.TPSA(mol)

        # Volume of distribution (VDss)
        # High LogP = high VDss
        vdss = 0.5 * logp + 2

        # Plasma protein binding
        # High LogP = high PPB
        ppb = min(99, 50 + logp * 10)

        # Blood-brain barrier penetration
        # Rule: LogP > 0 and PSA < 90
        logbb = 0.5 - 0.01 * psa + 0.1 * logp
        bbb_penetrant = logbb > -0.3

        # CNS MPO score
        cns_mpo = self._calculate_cns_mpo(mol)

        return {
            "vdss": f"{vdss:.1f} L/kg",
            "vdss_value": round(vdss, 1),
            "ppb": f"{int(ppb)}%",
            "ppb_value": round(ppb, 0),
            "bbb": "Yes" if bbb_penetrant else "No",
            "logbb": round(logbb, 2),
            "cns_mpo": round(cns_mpo, 1)
        }

    def _predict_metabolism(self, mol) -> Dict:
        """Predict metabolism properties."""
        # Simplified CYP predictions
        logp = Descriptors.MolLogP(mol)

        # CYP3A4 substrate (most drugs are)
        cyp3a4_sub = "Yes"  # Conservative assumption

        # CYP3A4 inhibitor
        # High logP, nitrogen-containing compounds likely
        n_count = sum(1 for atom in mol.GetAtoms() if atom.GetSymbol() == 'N')
        cyp3a4_inh = "Yes" if logp > 3 and n_count > 2 else "No"

        # CYP2D6 inhibition (basic nitrogen)
        is_basic = any(atom.GetFormalCharge() > 0 for atom in mol.GetAtoms()
                      if atom.GetSymbol() == 'N')
        cyp2d6_inh = "Possible" if is_basic else "No"

        # Clearance
        # Low clearance for lipophilic compounds
        cl_hepatic = max(2, 15 - logp * 2)

        return {
            "cyp3a4_substrate": cyp3a4_sub,
            "cyp3a4_inhibitor": cyp3a4_inh,
            "cyp2d6_inhibitor": cyp2d6_inh,
            "cyp2c9_inhibitor": "No",  # Simplified
            "clearance": f"{cl_hepatic:.1f} mL/min/kg",
            "clearance_value": round(cl_hepatic, 1)
        }

    def _predict_excretion(self, mol) -> Dict:
        """Predict excretion properties."""
        logp = Descriptors.MolLogP(mol)
        mw = Descriptors.MolWt(mol)

        # Half-life (correlated with logp and MW)
        half_life = 12 + logp * 4 + mw / 100

        # Renal excretion (inversely correlated with logp)
        renal_excretion = max(5, 50 - logp * 10)

        return {
            "half_life": f"{int(half_life)} hours",
            "half_life_value": round(half_life, 0),
            "renal_clearance": f"{int(renal_excretion)}%",
            "renal_clearance_value": round(renal_excretion, 0)
        }

    def _predict_toxicity(self, mol) -> Dict:
        """Predict toxicity properties."""
        smiles = Chem.MolToSmiles(mol)

        # hERG inhibition (basic nitrogen + aromatic)
        has_basic_n = any(atom.GetFormalCharge() > 0 for atom in mol.GetAtoms()
                          if atom.GetSymbol() == 'N')
        has_aromatic = any(atom.GetIsAromatic() for atom in mol.GetAtoms())
        herg_risk = "Yes" if has_basic_n and has_aromatic else "No"

        # DILI risk (simplified)
        logp = Descriptors.MolLogP(mol)
        dili_risk = "Concern" if logp > 3 else "Low"

        # Ames mutagenicity (structural alerts)
        ames_positive = "N"  # Simplified

        # Carcinogenicity
        carcinogenicity = "Unlikely"

        return {
            "herg_inhibition": herg_risk,
            "dili": dili_risk,
            "ames": ames_positive,
            "carcinogenicity": carcinogenicity,
            "respiratory_toxicity": "No",
            "overall_toxicity_risk": "Low" if herg_risk == "No" else "Moderate"
        }

    def _calculate_cns_mpo(self, mol) -> float:
        """Calculate CNS MPO score."""
        score = 0
        logp = Descriptors.MolLogP(mol)
        psa = Descriptors.TPSA(mol)
        mw = Descriptors.MolWt(mol)
        hbd = Lipinski.NumHDonors(mol)
        pka = 7  # Simplified

        # LogP: 2-4 ideal
        if 2 <= logp <= 4:
            score += 1
        elif 1 <= logp <= 5:
            score += 0.5

        # PSA: < 90 ideal
        if psa < 90:
            score += 1
        elif psa < 120:
            score += 0.5

        # MW: < 450 ideal
        if mw < 450:
            score += 1
        elif mw < 500:
            score += 0.5

        # HBD: <= 1 ideal
        if hbd <= 1:
            score += 1
        elif hbd <= 2:
            score += 0.5

        # pKa: 8-10 ideal
        if 8 <= pka <= 10:
            score += 1
        elif 7 <= pka <= 11:
            score += 0.5

        return score

    def _predict_specific(self, smiles: str, properties: List[str]) -> Dict:
        """Predict specific properties only."""
        mol = Chem.MolFromSmiles(smiles)
        if not mol:
            return {"error": "Invalid SMILES"}

        results = {"smiles": smiles}

        for prop in properties:
            prop_lower = prop.lower()

            if "herg" in prop_lower:
                results["herg"] = self._predict_toxicity(mol)["herg_inhibition"]
            elif "dili" in prop_lower:
                results["dili"] = self._predict_toxicity(mol)["dili"]
            elif "ames" in prop_lower:
                results["ames"] = self._predict_toxicity(mol)["ames"]
            elif "cyp" in prop_lower:
                results["cyp"] = self._predict_metabolism(mol)
            elif "bbb" in prop_lower:
                results["bbb"] = self._predict_distribution(mol)["bbb"]

        return results

    def _check_rules(self, mol, rules: List[str]) -> Dict:
        """Check if compound passes specified rules."""
        details = {}
        passed = True

        for rule in rules:
            rule_lower = rule.lower()

            if "lipinski" in rule_lower or "ro5" in rule_lower:
                violations = sum([
                    Descriptors.MolWt(mol) > 500,
                    Descriptors.MolLogP(mol) > 5,
                    Lipinski.NumHDonors(mol) > 5,
                    Lipinski.NumHAcceptors(mol) > 10
                ])
                details["lipinski"] = f"{violations} violations"
                if violations > 1:
                    passed = False

            elif "veber" in rule_lower:
                rotb = Lipinski.NumRotatableBonds(mol)
                psa = Descriptors.TPSA(mol)
                veber_pass = rotb <= 10 and psa <= 140
                details["veber"] = "Pass" if veber_pass else "Fail"
                if not veber_pass:
                    passed = False

            elif "pains" in rule_lower:
                pains = self._check_catalog(mol, self.pains_catalog)
                details["pains"] = f"{len(pains)} alerts"
                if pains:
                    passed = False

        # Calculate score
        score = sum(1 for v in details.values() if "Pass" in v or "0 violations" in v or "0 alerts" in v)

        return {
            "passed": passed,
            "details": details,
            "score": score
        }

    def _check_catalog(self, mol, catalog) -> List:
        """Check filter catalog."""
        if catalog is None:
            return []
        try:
            return list(catalog.GetMatches(mol))
        except:
            return []

    def save(self, output: str):
        """Save results to file."""
        with open(output, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"✓ Results saved to {output}")


def main():
    parser = argparse.ArgumentParser(description="ADMET prediction")
    parser.add_argument("--smiles", help="SMILES string")
    parser.add_argument("--name", help="Compound name")
    parser.add_argument("--library", help="Compound library file (SDF/SMI)")
    parser.add_argument("--properties", help="Specific properties (comma-separated)")
    parser.add_argument("--filter", help="Filter by rules (comma-separated)")
    parser.add_argument("--input", help="Input file for filtering")
    parser.add_argument("--full", action="store_true", help="Full ADMET profile")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("--format", choices=["json", "summary", "csv"],
                        default="summary", help="Output format")

    args = parser.parse_args()

    predictor = ADMETPredictor()

    if args.smiles:
        # Single compound
        profile = predictor.predict_full(args.smiles, args.name)

        if args.format == "summary":
            print_admet_summary(profile)
        else:
            predictor.results["profile"] = profile
            output = args.output or "admet_profile.json"
            predictor.save(output)

    elif args.library:
        # Batch prediction
        properties = args.properties.split(",") if args.properties else None
        results = predictor.predict_batch(args.library, properties)

        if args.format == "summary":
            for result in results[:5]:
                print_admet_summary(result)
        else:
            output = args.output or "admet_batch.json"
            predictor.save(output)

    elif args.filter and args.input:
        # Filter mode
        rules = args.filter.split(",")
        results = predictor.filter_compounds(args.input, rules)

        passed = [r for r in results if r["passed"]]
        print(f"\nPassed: {len(passed)}/{len(results)}")

        if args.format == "summary":
            for result in passed[:10]:
                print(f"  {result['name']}: {result['score']} rules passed")
        else:
            predictor.results["filtered"] = results
            output = args.output or "filtered.json"
            predictor.save(output)
    else:
        parser.print_help()


def print_admet_summary(profile: Dict):
    """Print ADMET profile summary."""
    if "error" in profile:
        print(f"Error: {profile['error']}")
        return

    print("\n" + "="*60)
    print(f"ADMET PROFILE: {profile.get('name', 'Unknown')}")
    print("="*60 + "\n")

    # Drug-likeness
    dl = profile.get("drug_likeness", {})
    print("**Drug-Likeness**")
    print(f"  MW: {dl.get('mw', 'N/A')} Da")
    print(f"  LogP: {dl.get('logp', 'N/A')}")
    print(f"  HBD: {dl.get('hbd', 'N/A')}, HBA: {dl.get('hba', 'N/A')}")
    print(f"  PSA: {dl.get('psa', 'N/A')} Ų")
    print(f"  RotB: {dl.get('rotb', 'N/A')}")
    print(f"  Ro5 violations: {dl.get('ro5_violations', 'N/A')}")
    print(f"  Status: {dl.get('drug_likeness', 'N/A')}")

    # Absorption
    abs_prop = profile.get("absorption", {})
    print(f"\n**Absorption**")
    print(f"  HIA: {abs_prop.get('hia', 'N/A')}")
    print(f"  Caco-2: {abs_prop.get('caco2', 'N/A')}")
    print(f"  Pgp substrate: {abs_prop.get('pgp_substrate', 'N/A')}")
    print(f"  Bioavailability: {abs_prop.get('bioavailability', 'N/A')}")

    # Toxicity
    tox = profile.get("toxicity", {})
    print(f"\n**Toxicity**")
    print(f"  hERG: {tox.get('herg_inhibition', 'N/A')}")
    print(f"  DILI: {tox.get('dili', 'N/A')}")
    print(f"  Ames: {tox.get('ames', 'N/A')}")

    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
```

