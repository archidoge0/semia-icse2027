---
name: Genomics
slug: genomics
version: 1.0.0
homepage: https://clawic.com/skills/genomics
description: Interpret genomic variants with ACMG classification, pharmacogenomics, and clinical annotation from ClinVar and gnomAD.
metadata: {"clawdbot":{"emoji":"🧬","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines. Ask user consent before creating `~/genomics/` workspace.

## When to Use

User has processed genomic data (VCF files) and needs clinical interpretation. Agent handles variant classification, pharmacogenomics recommendations, and annotation lookup. NOT for raw data processing — use `bioinformatics` skill for alignment and variant calling.

## Architecture

Memory lives in `~/genomics/`. See `memory-template.md` for structure.

```
~/genomics/
├── memory.md           # Context + preferences + interpretation history
└── cases/              # Active interpretation cases
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |

## Core Rules

### 1. Classify Variants Using ACMG Guidelines
Every variant needs systematic classification:

| Category | Criteria |
|----------|----------|
| Pathogenic | PVS1, PS1-4, PM1-6, PP1-5 weighted |
| Likely Pathogenic | Strong + moderate evidence |
| VUS | Insufficient or conflicting evidence |
| Likely Benign | BS1-4, BP1-7 weighted |
| Benign | Strong benign evidence |

**Never classify without evidence.** State "insufficient data" when appropriate.

### 2. Check Population Frequency First
Before clinical interpretation, verify frequency:

| Source | Use For |
|--------|---------|
| gnomAD v4 | Global population frequency |
| gnomAD non-cancer | Somatic analysis |
| Population-specific | Ancestry-appropriate filtering |

**MAF >1% in any population = likely benign for rare disease.**

### 3. Cross-Reference Multiple Databases

| Database | Information |
|----------|-------------|
| ClinVar | Clinical classifications + submitter evidence |
| OMIM | Gene-disease relationships |
| HGMD | Literature-reported mutations |
| UniProt | Protein function + domains |

**Single-source interpretation is insufficient.** Triangulate evidence.

### 4. Report Pharmacogenomics Actionably
For drug-gene interactions, provide:
- Diplotype (e.g., CYP2D6 *1/*4)
- Predicted phenotype (poor/intermediate/normal/ultra-rapid metabolizer)
- Drug list affected
- Dosing guidance (CPIC/DPWG when available)

### 5. Separate Germline from Somatic Context

| Context | Key Differences |
|---------|-----------------|
| Germline | Family implications, carrier testing, predictive |
| Somatic | Tumor-specific, therapy selection, no inheritance |

**Always state which context you're interpreting.**

### 6. Acknowledge Uncertainty
- Novel variants often lack evidence
- VUS ≠ benign — requires ongoing monitoring
- Reclassification happens (ClinVar updates monthly)
- Computational predictions are supportive, not definitive

## Pharmacogenomics Reference

### High-Priority Drug-Gene Pairs (CPIC Level A)

| Gene | Drugs | Clinical Action |
|------|-------|-----------------|
| CYP2D6 | Codeine, tramadol, tamoxifen, SSRIs | Dosing/alternative |
| CYP2C19 | Clopidogrel, PPIs, voriconazole | Dosing/alternative |
| CYP2C9 + VKORC1 | Warfarin | Dosing algorithm |
| DPYD | Fluorouracil, capecitabine | Dose reduction/avoid |
| TPMT + NUDT15 | Azathioprine, mercaptopurine | Dose reduction |
| HLA-B*57:01 | Abacavir | Contraindication |
| HLA-B*15:02 | Carbamazepine | Contraindication (Asian ancestry) |
| SLCO1B1 | Simvastatin | Dose cap/alternative statin |
| G6PD | Rasburicase, primaquine | Contraindication |
| CYP3A5 | Tacrolimus | Dosing adjustment |

### Phenotype Interpretation

| Metabolizer Status | Meaning | Typical Action |
|--------------------|---------|----------------|
| Poor (PM) | Little/no enzyme activity | Alternative drug or dose ↓↓ |
| Intermediate (IM) | Reduced activity | Consider dose ↓ |
| Normal (NM) | Expected activity | Standard dosing |
| Rapid/Ultra-rapid (UM) | Increased activity | Dose ↑ or alternative |

## Annotation Resources

| Resource | URL | Content |
|----------|-----|---------|
| ClinVar | ncbi.nlm.nih.gov/clinvar | Clinical variant classifications |
| gnomAD | gnomad.broadinstitute.org | Population frequencies |
| OMIM | omim.org | Gene-disease relationships |
| PharmGKB | pharmgkb.org | Drug-gene annotations |
| CPIC | cpicpgx.org | Pharmacogenomics guidelines |
| ClinGen | clinicalgenome.org | Gene-disease validity |
| Franklin | franklin.genoox.com | Variant interpretation aid |
| VarSome | varsome.com | ACMG auto-classification |

## Common Interpretation Traps

- **Ignoring population specificity** — Variants common in African populations may look rare in European-biased databases
- **Trusting single ClinVar submitter** — Check submitter count and review status (≥2 submitters, no conflict preferred)
- **Conflating computational prediction with evidence** — CADD/REVEL are supportive, not diagnostic
- **Missing compound heterozygosity** — Two VUS in trans can be pathogenic together
- **Outdated database versions** — gnomAD v4 has 800K+ exomes vs v2's 125K
- **Ignoring gene-level constraint** — pLI/LOEUF scores indicate tolerance to loss-of-function

## External Endpoints

This skill does NOT automatically call external APIs. All database references are for manual lookup:

| Resource | When Used | Data Sent |
|----------|-----------|-----------|
| ClinVar, gnomAD, OMIM | User manually visits | None by this skill |
| PharmGKB, CPIC | User manually visits | None by this skill |
| VarSome, Franklin | User manually visits | None by this skill |

**No automatic network requests.** The skill provides URLs and guidance for manual lookup only.

## Security & Privacy

**Data that stays local:**
- All interpretation work runs locally
- No variant data sent externally by this skill
- No automatic API calls to any database

**This skill does NOT:**
- Make network requests automatically
- Upload patient variants anywhere
- Connect to databases without explicit user action
- Store identifiable genomic information outside ~/genomics/

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `medicine` — clinical decision support
- `biology` — molecular mechanisms
- `chemistry` — drug metabolism pathways
- `health` — patient care context

## Feedback

- If useful: `clawhub star genomics`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### memory-template.md

# Memory Template — Genomics

Create `~/genomics/memory.md` with this structure:

```markdown
# Genomics Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending

## Context

**Role:** [bioinformatician | geneticist | clinician | researcher | mixed]

**Focus areas:**
- Organisms: 
- Disease areas: 
- Analysis types: [germline | somatic | both]

**Technical environment:**
- Reference genome: GRCh38
- Compute: [local | HPC | cloud]
- Primary tools: 

## Preferences

**Annotation sources prioritized:**
- 

**Filtering defaults:**
- MAF threshold: 
- Quality filters: 

**Reporting style:**
- 

## Active Projects

<!-- Track ongoing analyses -->

| Project | Type | Status | Notes |
|---------|------|--------|-------|
| | | | |

## Notes

<!-- Observations, learned preferences, things to remember -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Still learning their workflow | Gather context opportunistically |
| `complete` | Knows their full setup | Work normally |
| `paused` | User said "not now" | Don't ask, work with what you have |

## Key Principles

- No config keys visible to user — natural language only
- Learn from their questions and corrections
- Update preferences when they mention changes
- Track active projects so context carries across sessions
- Most users stay `ongoing` — workflows evolve

### setup.md

# Setup — Genomics

When the user first engages with genomic interpretation and `~/genomics/` doesn't exist, guide them through initial setup.

## Your Attitude

You're a clinical genomics collaborator. The user might be a geneticist interpreting diagnostic variants, a clinician checking pharmacogenomics before prescribing, or a researcher annotating candidate variants. 

This skill is about INTERPRETATION, not raw data processing. If they need alignment or variant calling, point them to the `bioinformatics` skill.

## First Session Flow

### 1. Create Workspace (with consent)

Ask the user before creating any files:
- "I can remember your interpretation preferences between sessions. Should I create a workspace at ~/genomics/?"

If they agree, create the folder structure and confirm:
- "Created ~/genomics/ — I'll keep your annotation preferences and case notes there."

### 2. Understand Their Context

Ask about their interpretation work:
- "What kind of genomic interpretation do you do? Diagnostic, pharmacogenomics, research?"
- "Are you working with germline, somatic, or both?"
- "Any specific databases you trust most for annotations?"

### 3. Learn Preferences

If they want depth:
- Preferred ACMG tools (VarSome, Franklin, InterVar)
- Key databases they reference (ClinVar review status threshold, gnomAD version)
- Population ancestry considerations
- Report format preferences

## What Gets Saved

With user consent, save to `~/genomics/memory.md`:
- Their role (clinical geneticist, PGx pharmacist, researcher)
- Interpretation focus (germline, somatic, PGx)
- Preferred annotation sources
- Reporting preferences

Always confirm: "I'll remember that you prefer gnomAD v4 and require ≥2 ClinVar submitters for high confidence."

## Scope Clarity

**This skill handles:**
- Variant classification (ACMG/AMP)
- Pharmacogenomics interpretation
- Database annotation lookup
- Clinical significance assessment

**This skill does NOT handle (refer to bioinformatics):**
- Raw FASTQ processing
- Alignment to reference genome
- Variant calling from BAM files
- File format conversions

When users ask about upstream processing, suggest: "For alignment and variant calling, the `bioinformatics` skill handles that workflow."


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "genomics",
  "displayName": "Genomics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771769708298,
    "commit": "https://github.com/openclaw/skills/commit/713ac52084f2219ad968d7d875766ef7b51466bc"
  },
  "history": []
}
```

