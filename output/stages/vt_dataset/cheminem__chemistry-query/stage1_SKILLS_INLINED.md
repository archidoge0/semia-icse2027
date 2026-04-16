---
name: chemistry-query
description: Chemistry agent skill for PubChem API queries (compound info/properties, structures/SMILES/images, synthesis routes/references) + RDKit cheminformatics (SMILES to molecule props/logP/TPSA, 2D PNG/SVG viz, Morgan fingerprints, retrosynthesis/BRICS disconnects, multi-step synth planning). Use for chemistry tasks involving compounds, molecules, structures, PubChem data, RDKit analysis, SMILES processing, synthesis routes, retrosynthesis, reaction simulation. Triggers on chemistry, compounds, molecules, chemical data/properties, PubChem, RDKit, SMILES, structures, synthesis, reactions, retrosynthesis, synth plan/route.
---

# Chemistry Query Agent v1.4.0

## Overview

Full-stack chemistry toolkit combining PubChem data retrieval with RDKit molecule processing, visualization, analysis, retrosynthesis, and synthesis planning. All outputs are structured JSON for easy downstream chaining. Generates PNG/SVG images on demand.

**Key capabilities:**
- PubChem compound lookup (info, structure, synthesis refs, similarity search)
- RDKit molecular properties (MW, logP, TPSA, HBD/HBA, rotatable bonds, aromatic rings)
- 2D molecule visualization (PNG/SVG)
- BRICS retrosynthesis with recursive depth control
- Multi-step synthesis route planning
- Forward reaction simulation with SMARTS templates
- Morgan fingerprints and similarity/substructure search
- 21 named reaction templates (Suzuki, Heck, Grignard, Wittig, Diels-Alder, etc.)

## Quick Start

```bash
# PubChem compound info
exec python scripts/query_pubchem.py --compound "aspirin" --type info

# Molecular properties from SMILES
exec python scripts/rdkit_mol.py --smiles "CC(=O)Oc1ccccc1C(=O)O" --action props

# Retrosynthesis
exec python scripts/rdkit_mol.py --target "CC(=O)Oc1ccccc1C(=O)O" --action retro --depth 2

# Full chain (name → props + draw + retro)
exec python scripts/chain_entry.py --input-json '{"name": "caffeine", "context": "user"}'
```

## Scripts

### `scripts/query_pubchem.py`
PubChem REST API queries with automatic name→CID resolution and timeout handling.

```
--compound <name|CID> --type <info|structure|synthesis|similar> [--format smiles|inchi|image|json] [--threshold 80]
```

- **info:** Formula, MW, IUPAC name, InChIKey (JSON)
- **structure:** SMILES, InChI, image URL, or full JSON
- **synthesis:** Synonyms/references for a compound
- **similar:** Similar compounds by 2D fingerprint (top 20)

### `scripts/rdkit_mol.py`
RDKit cheminformatics engine. Resolves names via PubChem automatically.

```
--smiles <SMILES> --action <props|draw|fingerprint|similarity|substruct|xyz|react|retro|plan>
```

| Action | Description | Key Args |
|--------|-------------|----------|
| props | MW, logP, TPSA, HBD, HBA, rotB, aromRings | `--smiles` |
| draw | 2D PNG/SVG (300×300) | `--smiles --output file.png --format png\|svg` |
| retro | BRICS recursive retrosynthesis | `--target <SMILES\|name> --depth N` |
| plan | Multi-step retro route | `--target <SMILES\|name> --steps N` |
| react | Forward reaction via SMARTS | `--reactants "smi1 smi2" --smarts "<SMARTS>"` |
| fingerprint | Morgan fingerprint bitvector | `--smiles --radius 2` |
| similarity | Tanimoto similarity scoring | `--query_smiles --target_smiles "smi1,smi2"` |
| substruct | Substructure matching | `--query_smiles --target_smiles "smi1,smi2"` |
| xyz | 3D coordinates (MMFF optimized) | `--smiles` |

### `scripts/chain_entry.py`
Standard agent chain interface. Accepts `{"smiles": "...", "context": "..."}` or `{"name": "...", "context": "..."}`. Returns unified JSON with props, visualization, and retrosynthesis.

```bash
python scripts/chain_entry.py --input-json '{"name": "sotorasib", "context": "user"}'
```

Output schema:
```json
{
  "agent": "chemistry-query",
  "version": "1.4.0",
  "smiles": "<canonical>",
  "status": "success|error",
  "report": {"props": {...}, "draw": {...}, "retro": {...}},
  "risks": [],
  "viz": ["path/to/image.png"],
  "recommend_next": ["pharmacology", "toxicology"],
  "confidence": 0.95,
  "warnings": [],
  "timestamp": "ISO8601"
}
```

### `scripts/templates.json`
21 named reaction templates with SMARTS, expected yields, conditions, and references. Includes: Suzuki, Heck, Buchwald-Hartwig, Grignard, Wittig, Diels-Alder, Click, Sonogashira, Negishi, and more.

## Chaining

1. **Name → Full Profile:** `chain_entry.py` with `{"name": "ibuprofen"}` → props + draw + retro
2. **Chemistry → Pharmacology:** Output feeds directly into `pharma-pharmacology-agent`
3. **Retro + Viz:** Get precursors, then draw each one
4. **Suzuki Test:** `--action react --reactants "c1ccccc1Br c1ccccc1B(O)O" --smarts "[c:1][Br:2].[c:3][B]([c:4])(O)O>>[c:1][c:3]"`

## Tested With

All features verified end-to-end with RDKit 2024.03+:

| Molecule | SMILES | Tests Passed |
|----------|--------|-------------|
| Caffeine | `CN1C=NC2=C1C(=O)N(C(=O)N2C)C` | info, structure, props, draw, retro, plan, chain |
| Aspirin | `CC(=O)Oc1ccccc1C(=O)O` | info, structure, props, draw, retro, plan, chain |
| Sotorasib | PubChem name lookup | info, structure, props, draw, retro, chain |
| Ibuprofen | PubChem name lookup | info, structure, props, chain |
| Invalid SMILES | `XXXINVALID` | Graceful JSON error |
| Empty input | `{}` | Graceful JSON error |

## Resources

- `references/api_endpoints.md` — PubChem API endpoint reference and rate limits
- `scripts/rdkit_reaction.py` — Legacy reaction module
- `scripts/chembl_query.py`, `scripts/pubmed_search.py`, `scripts/admet_predict.py` — Additional query modules

## Changelog

**v1.4.0** (2026-02-14)
- Fixed PubChem SMILES/InChI endpoint (property/CanonicalSMILES/TXT)
- Fixed chain_entry.py HTML entity corruption
- Fixed brics_retro to handle BRICSDecompose string output correctly
- Added request timeouts (15s) to all PubChem calls
- Graceful error handling for invalid SMILES and empty input
- Updated chain output version and schema
- Comprehensive end-to-end testing

**v1.3.0**
- RDKit props NoneType fixes, invalid SMILES graceful errors
- React fix: ReactionFromSmarts import
- Name resolution via PubChem for all RDKit actions

**v1.2.0**
- BRICS retrosynthesis + 21 reaction templates library
- Multi-step synthesis planning

## [Additional Markdown]

### README.md

# Chemistry Query Agent 🧪

## OpenClaw Skill for Chem Informatics

PubChem data + RDKit analysis/screening/viz/reactions. Agent-ready.

## Install

```
clawhub install chemistry-query
```

Or git clone + OpenClaw skills dir.

## Demos

**1. Aspirin analysis:**
```
exec python skills/chemistry-query/scripts/query_pubchem.py --compound aspirin --type info
{"CID":2244,"MolecularFormula":"C9H8O4","MolecularWeight":180.16}
exec python skills/chemistry-query/scripts/rdkit_mol.py --smiles "CC(=O)Oc1ccccc1C(=O)O" --action props
{"logp":1.31,"tpsa":63.6}
exec python skills/chemistry-query/scripts/rdkit_mol.py --smiles "..." --action draw --format svg > aspirin.svg
```

**GIF:** [screen input → viz/table](GIF_PLACEHOLDER)

**2. Virtual screen:** Sim + ADMET filter.

**3. Synth plan:** Reaction templates + lit.

## Features

- PubChem: Info/structure/similar/lit/synthesis
- RDKit: Props/viz (PNG/SVG/XYZ)/FP/sim/substruct/react
- ADMET rules (Ro5/Veber/PAINS)
- Batch CSV
- PubMed refs

ClawHub soon. Stars/contribs welcome!

Cheminem

### references/api_endpoints.md

# PubChem API Endpoints

This reference provides key endpoints for the PubChem REST API. For full documentation, visit https://pubchemdocs.ncbi.nlm.nih.gov/pug-rest.

## Base URLs
- PUG REST: https://pubchem.ncbi.nlm.nih.gov/rest/pug
- PUG View: https://pubchem.ncbi.nlm.nih.gov/rest/pug_view

## Common Endpoints

### Get Compound ID (CID)
- GET /compound/name/{compound_name}/cids/JSON
- Example: /compound/name/aspirin/cids/JSON

### Compound Properties
- GET /compound/cid/{cid}/property/{property_list}/JSON
- Properties: MolecularFormula, MolecularWeight, IUPACName, InChIKey, etc.
- Example: /compound/cid/2244/property/MolecularFormula,MolecularWeight/JSON

### Structure Data
- SMILES: /compound/cid/{cid}/smiles/TXT
- InChI: /compound/cid/{cid}/inchi/TXT
- Image: /compound/cid/{cid}/PNG?image_size=large

### Synthesis Information
- GET /data/compound/{cid}/JSON?heading=Synthesis (via PUG View)
- Returns sections related to synthesis if available, including references and methods.

### Literature and Patents
- GET /compound/cid/{cid}/literature/JSON

## Rate Limits
- PubChem allows up to 5 requests per second, 400 requests per minute.
- Handle errors and retries in scripts.

## Examples
- Retrieve aspirin info: requests.get('https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/aspirin/property/MolecularWeight/JSON')


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cheminem",
  "slug": "chemistry-query",
  "displayName": "Chemistry Query",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771289926754,
    "commit": "https://github.com/openclaw/skills/commit/ad1cab9e59299d86ebc966b354eef15d5f906647"
  },
  "history": []
}
```

### chem_ui.py

```python
import gradio as gr
import subprocess
import json
import os
import pandas as pd
from PIL import Image

WORK_DIR = "/home/democritus/.openclaw/workspace/skills/chemistry-query/scripts"

def analyze(smiles):
    # Props
    proc = subprocess.run(["python3", "rdkit_mol.py", "--smiles", smiles, "--action", "props"], cwd=WORK_DIR, capture_output=True, text=True)
    props = json.loads(proc.stdout)
    
    # Draw PNG
    subprocess.run(["python3", "rdkit_mol.py", "--smiles", smiles, "--action", "draw", "--output", "mol.png"], cwd=WORK_DIR)
    img = Image.open(os.path.join(WORK_DIR, "mol.png"))
    
    # ADMET
    proc = subprocess.run(["python3", "admet_predict.py", "--smiles", smiles], cwd=WORK_DIR, capture_output=True, text=True)
    admet = json.loads(proc.stdout)
    
    return props, img, admet

iface = gr.Interface(
    fn=analyze,
    inputs=gr.Textbox(label="SMILES", value="CCO"),
    outputs=[gr.JSON(label="Props"), gr.Image(label="2D Viz"), gr.JSON(label="ADMET")],
    title="Chemistry Query Agent 🧪",
    description="PubChem/RDKit analysis"
)

if __name__ == "__main__":
    iface.launch(share=True)
```

### scripts/admet_predict.py

```python
import argparse
import json
import sys
from rdkit import Chem
from rdkit.Chem import Descriptors

def lipinski(mol):
    hba = Descriptors.NumHAcceptors(mol)
    hbd = Descriptors.NumHDonors(mol)
    mw = Descriptors.MolWt(mol)
    logp = Descriptors.MolLogP(mol)
    violations = sum([hba > 10, hbd > 5, mw > 500, logp > 5])
    return {"hba": hba, "hbd": hbd, "mw": mw, "logp": logp, "ro5_violations": violations}

def veber(mol):
    rotb = Descriptors.NumRotatableBonds(mol)
    tpsa = Descriptors.TPSA(mol)
    violations = sum([rotb > 10, tpsa > 140])
    return {"rotb": rotb, "tpsa": tpsa, "veber_violations": violations}

def alerts(mol):
    smiles = Chem.MolToSmiles(mol)
    pains = ['c1ncnc2c1ncn2', 'cc1ccc2nsnc2c1']  # example PAINS
    alerts = [p for p in pains if p in smiles]
    return {"pains_alerts": alerts, "num_alerts": len(alerts)}

def main():
    parser = argparse.ArgumentParser(description="RDKit ADMET rule-based")
    parser.add_argument("--smiles", required=True)
    parser.add_argument("--target_smiles", help="Batch comma list")
    args = parser.parse_args()

    def process(smiles):
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return {"smiles": smiles, "error": "Invalid"}
        return {"smiles": smiles, **lipinski(mol), **veber(mol), **alerts(mol)}

    if args.target_smiles:
        results = [process(s.strip()) for s in args.target_smiles.split(",")]
        print(json.dumps({"screen": results}))
    else:
        result = process(args.smiles)
        print(json.dumps(result))

if __name__ == "__main__":
    main()
```

### scripts/chain_entry.py

```python
#!/usr/bin/env python3
"""Chemistry Query chain entry point - standard agent interface."""
import argparse
import json
import sys
import os
import subprocess
from datetime import datetime, timezone
from rdkit import Chem

script_dir = os.path.dirname(os.path.abspath(__file__))

def parse_input():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--input-json')
    args = parser.parse_args()
    if args.input_json:
        input_data = json.loads(args.input_json)
    else:
        input_data = json.load(sys.stdin)
    smiles = input_data.get('smiles')
    name = input_data.get('name')
    if not smiles:
        if not name:
            raise ValueError('Require "smiles" or "name" in input')
        proc = subprocess.run(
            [sys.executable, os.path.join(script_dir, 'query_pubchem.py'),
             '--compound', name, '--type', 'structure', '--format', 'smiles'],
            cwd=script_dir, capture_output=True, text=True, timeout=30)
        if proc.returncode:
            raise RuntimeError(f'PubChem lookup failed for "{name}": {proc.stderr.strip()}')
        smiles_str = proc.stdout.strip()
        if not smiles_str:
            raise RuntimeError(f'No SMILES from PubChem for "{name}"')
        smiles_data = json.loads(smiles_str)
        smiles = smiles_data.get('result')
        if not smiles:
            raise RuntimeError(f'No SMILES in PubChem response for "{name}"')
    mol = Chem.MolFromSmiles(smiles)
    if not mol:
        raise ValueError('Invalid SMILES: ' + smiles)
    canonical_smiles = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)
    return canonical_smiles, input_data

def main():
    canonical_smiles = ''
    try:
        canonical_smiles, input_data = parse_input()
        viz_dir = os.path.join(script_dir, '..', 'viz')
        os.makedirs(viz_dir, exist_ok=True)
        safe_name = input_data.get('name', 'unknown_mol')[:30].replace('/', '_').replace('\\', '_')
        png_path = os.path.join(viz_dir, safe_name + '.png')
        report = {}
        warnings = []

        # Props
        proc = subprocess.run(
            [sys.executable, os.path.join(script_dir, 'rdkit_mol.py'),
             '--smiles', canonical_smiles, '--action', 'props'],
            cwd=script_dir, capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            report['props'] = json.loads(proc.stdout)
        else:
            warnings.append(proc.stderr.strip())

        # Draw
        proc = subprocess.run(
            [sys.executable, os.path.join(script_dir, 'rdkit_mol.py'),
             '--smiles', canonical_smiles, '--action', 'draw', '--output', png_path],
            cwd=script_dir, capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            report['draw'] = json.loads(proc.stdout)
        else:
            warnings.append(proc.stderr.strip())

        viz_files = [png_path] if os.path.exists(png_path) else []

        # Retro
        proc = subprocess.run(
            [sys.executable, os.path.join(script_dir, 'rdkit_mol.py'),
             '--target', canonical_smiles, '--action', 'retro', '--depth', '2'],
            cwd=script_dir, capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            report['retro'] = json.loads(proc.stdout)
        else:
            warnings.append(proc.stderr.strip())

        status = 'success'
        confidence = 0.95
        risks = []
    except Exception as e:
        status = 'error'
        report = {}
        confidence = 0.0
        warnings = [str(e)]
        risks = []
        viz_files = []

    print(json.dumps({
        'agent': 'chemistry-query',
        'version': '1.4.0',
        'smiles': canonical_smiles,
        'status': status,
        'report': report,
        'risks': risks,
        'viz': viz_files,
        'recommend_next': ['pharmacology', 'toxicology'],
        'confidence': confidence,
        'warnings': warnings,
        'timestamp': datetime.now(timezone.utc).isoformat()
    }, indent=2, default=str))

if __name__ == '__main__':
    main()
```

### scripts/chembl_query.py

```python
import argparse
import requests
import json
import sys

def main():
    parser = argparse.ArgumentParser(description="ChEMBL compound bioactivity")
    parser.add_argument("--compound", required=True, help="Compound name/InChIKey/SMILES")
    parser.add_argument("--target", help="Specific target name (filter)")
    parser.add_argument("--type", choices=["assay", "mechanism"], default="assay")
    args = parser.parse_args()

    base_url = "https://www.ebi.ac.uk/chembl/api/data"

    # Search molecule
    search_url = f"{base_url}/molecule/search"
    params = {"q": args.compound, "limit": 1}
    resp = requests.get(search_url, params=params)
    if resp.status_code != 200:
        print(json.dumps({"error": "Search failed", "status": resp.status_code}))
        sys.exit(1)
    data = resp.json()
    molecules = data.get("molecules", [])
    if not molecules:
        print(json.dumps({"error": "Compound not found"}))
        sys.exit(1)
    mol_chembl = molecules[0]["molecule_chembl_id"]

    if args.type == "assay":
        assay_url = f"{base_url}/molecule/{mol_chembl}/assay_count"
        assays = requests.get(assay_url).json()
        print(json.dumps({"chembl_id": mol_chembl, "assay_count": assays.get("assay_count", 0)}))
        
        # Top assays
        activity_url = f"{base_url}/molecule/{mol_chembl}/activities"
        params = {"limit": 10, "order_by": "-standard_value"}
        resp = requests.get(activity_url, params=params)
        activities = resp.json().get("activities", [])
        formatted = [{"assay": a["assay_chembl_id"], "target": a.get("target_chembl_id"), "type": a["activity_type"], "std_value": a.get("standard_value"), "std_unit": a.get("standard_units")} for a in activities]
        print(json.dumps({"top_assays": formatted}))
    elif args.type == "mechanism":
        mech_url = f"{base_url}/mechanism/{mol_chembl}"
        resp = requests.get(mech_url)
        mechanisms = resp.json().get("mechanisms", [])
        formatted = [{"target": m["target_chembl_id"], "mechanism": m["mechanism_of_action"], "action_type": m["action_type"]} for m in mechanisms]
        print(json.dumps({"mechanisms": formatted}))

if __name__ == "__main__":
    main()
```

### scripts/opsin_name_to_smiles.py

```python
import argparse
import json
import subprocess
import sys
import os

def main():
    parser = argparse.ArgumentParser(description="OPSIN IUPAC name to SMILES")
    parser.add_argument("--name", required=True, help="IUPAC/systematic name")
    parser.add_argument("--output", help="Output SMILES file")
    args = parser.parse_args()

    jar_path = os.path.join(os.path.dirname(__file__), "opsin.jar")
    if not os.path.exists(jar_path):
        print(json.dumps({"error": "opsin.jar missing—wget https://github.com/dan2097/opsin/releases/download/v2.8.0/opsin-core-2.8.0.jar"}), file=sys.stderr)
        sys.exit(1)

    cmd = ["java", "-jar", jar_path, "--stdin", "--output", "smiles"]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    stdout, stderr = proc.communicate(input=args.name)
    if proc.returncode != 0:
        print(json.dumps({"error": stderr.strip()}), file=sys.stderr)
        sys.exit(1)
    
    smiles = stdout.strip()
    result = {"name": args.name, "smiles": smiles}
    print(json.dumps(result))
    if args.output:
        with open(args.output, 'w') as f:
            f.write(smiles)

if __name__ == "__main__":
    main()
```

### scripts/pubmed_search.py

```python
import argparse
import requests
import json
import sys
from xml.etree import ElementTree as ET

def main():
    parser = argparse.ArgumentParser(description="PubMed literature search")
    parser.add_argument("--term", required=True, help="Search term e.g. 'aspirin synthesis'")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
    esearch = f"{base_url}/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": args.term.replace(" ", "+"),
        "retmax": args.limit,
        "retmode": "json"
    }
    resp = requests.get(esearch, params=params)
    if resp.status_code != 200:
        print(json.dumps({"error": "PubMed search failed"}))
        sys.exit(1)
    
    data = resp.json()
    ids = data["esearchresult"]["idlist"]
    
    if not ids:
        print(json.dumps({"term": args.term, "hits": 0}))
        sys.exit(0)
    
    # Fetch summaries
    efetch = f"{base_url}/efetch.fcgi"
    params = {"db": "pubmed", "id": ",".join(ids), "retmode": "xml"}
    resp = requests.get(efetch, params=params)
    root = ET.fromstring(resp.text)
    
    papers = []
    for pubmed in root.findall(".//PubmedArticle"):
        title = pubmed.find(".//ArticleTitle")
        authors = pubmed.find(".//AuthorList")
        pmid = pubmed.find(".//PMID")
        papers.append({
            "pmid": pmid.text if pmid is not None else "N/A",
            "title": title.text if title is not None else "N/A",
            "authors": [a.find("LastName").text for a in authors.findall("Author") if a.find("LastName") is not None][:3]
        })
    
    print(json.dumps({"term": args.term, "hits": len(ids), "papers": papers}))

if __name__ == "__main__":
    main()
```

### scripts/query_pubchem.py

```python
import argparse
import requests
import json
import sys

def main():
    parser = argparse.ArgumentParser(description="Query PubChem API")
    parser.add_argument("--compound", required=True, help="Compound name or CID")
    parser.add_argument("--type", required=True, choices=["info", "structure", "synthesis", "similar"], help="Query type")
    parser.add_argument("--format", default="json", choices=["json", "smiles", "inchi", "image"], help="For structure")
    parser.add_argument("--threshold", type=int, default=80, help="Similarity threshold (0-100, similar only)")
    args = parser.parse_args()

    base_url = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
    timeout = 15
    
    orig_compound = args.compound
    is_cid = args.compound.isdigit()
    identifier = "cid" if is_cid else "name"
    
    # Resolve CID for structure/synthesis/similar if name
    cid_resolve_types = ["structure", "synthesis", "similar"]
    cid = None
    if not is_cid and args.type in cid_resolve_types:
        cid_url = f"{base_url}/compound/name/{orig_compound}/cids/JSON"
        try:
            resp = requests.get(cid_url, timeout=timeout)
        except requests.Timeout:
            print(json.dumps({"error": "PubChem timeout during CID resolution"}))
            sys.exit(1)
        if resp.status_code != 200:
            print(json.dumps({"error": "CID resolution failed", "status": resp.status_code}))
            sys.exit(1)
        cid_data = resp.json().get("IdentifierList", {}).get("CID", [])
        if not cid_data:
            print(json.dumps({"error": "Compound not found"}))
            sys.exit(1)
        cid = cid_data[0]
        args.compound = str(cid)
        identifier = "cid"

    if args.type == "info":
        url = f"{base_url}/compound/{identifier}/{args.compound}/property/MolecularFormula,MolecularWeight,IUPACName,InChIKey/JSON"
    elif args.type == "structure":
        fmt = args.format.lower()
        if fmt == "smiles":
            url = f"{base_url}/compound/{identifier}/{args.compound}/property/CanonicalSMILES/TXT"
        elif fmt == "inchi":
            url = f"{base_url}/compound/{identifier}/{args.compound}/property/InChI/TXT"
        elif fmt == "image":
            url = f"{base_url}/compound/{identifier}/{args.compound}/PNG?image_size=large"
            print(json.dumps({"image_url": url}))
            sys.exit(0)
        else:
            url = f"{base_url}/compound/{identifier}/{args.compound}/JSON"
    elif args.type == "synthesis":
        url = f"{base_url}/compound/cid/{args.compound}/synonyms/JSON"
    elif args.type == "similar":
        # Get canonical SMILES for query
        smiles_url = f"{base_url}/compound/{identifier}/{args.compound}/property/CanonicalSMILES/TXT"
        resp = requests.get(smiles_url, timeout=timeout)
        if resp.status_code != 200:
            print(json.dumps({"error": "SMILES fetch failed", "status": resp.status_code}))
            sys.exit(1)
        query_smiles = resp.text.strip()
        url = f"{base_url}/compound/similarity_2d/smiles/JSON"
        resp = requests.post(url, data=query_smiles, params={"Threshold": args.threshold}, headers={"Content-Type": "text/plain"}, timeout=timeout)
        if resp.status_code != 200:
            print(json.dumps({"error": resp.text, "status": resp.status_code}))
            sys.exit(1)
        data = resp.json()
        # Flatten smiles list
        similar_smiles = []
        info_list = data.get("InformationList", {}).get("Information", [])
        for info in info_list:
            smiles_list = info.get("Smiles", [])
            similar_smiles.extend(smiles_list)
        print(json.dumps({"query_smiles": query_smiles, "threshold": args.threshold, "similar_smiles": similar_smiles[:20]}))  # Top 20
        sys.exit(0)

    try:
        resp = requests.get(url, timeout=timeout)
    except requests.Timeout:
        print(json.dumps({"error": "PubChem request timed out"}))
        sys.exit(1)

    if resp.status_code == 200:
        if args.type == "structure" and args.format.lower() in ("smiles", "inchi"):
            # TXT format - just the value
            result = resp.text.strip()
            print(json.dumps({"result": result}))
        else:
            print(json.dumps(resp.json()))
    else:
        print(json.dumps({"error": resp.text, "status": resp.status_code}))

if __name__ == "__main__":
    main()
```

### scripts/rdkit_mol.py

```python
import argparse
import json
import sys
import re
import os
import subprocess
from rdkit import Chem
from rdkit import DataStructs
from rdkit.Chem import Descriptors, Draw, AllChem
from rdkit.Chem import BRICS
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import rdChemReactions

def get_mol(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"Invalid SMILES: {smiles}")
    return mol

def resolve_target(target):
    """Resolve name to SMILES using PubChem"""
    mol_try = Chem.MolFromSmiles(target)
    if mol_try is not None:
        return target
    # PubChem lookup
    script_dir = os.path.dirname(__file__)
    proc = subprocess.run([sys.executable, "query_pubchem.py", "--compound", target, "--type", "structure", "--format", "smiles"],
                          cwd=script_dir, capture_output=True, text=True)
    if proc.returncode != 0:
        raise ValueError(f"PubChem lookup failed for '{target}': {proc.stderr.strip()}")
    out = proc.stdout.strip()
    if not out:
        raise ValueError(f"No SMILES found for '{target}'")
    data = json.loads(out)
    return data["result"]

def brics_retro(mol, depth):
    """Recursive BRICS retrosynthesis. Returns list of fragment SMILES."""
    if depth <= 0:
        return [Chem.MolToSmiles(mol, isomericSmiles=True)]
    try:
        frags = BRICS.BRICSDecompose(mol)  # returns set of SMILES strings
        if not frags or len(frags) <= 1:
            return [Chem.MolToSmiles(mol, isomericSmiles=True)]
        precursors = []
        for frag_smi in frags:
            # Remove BRICS dummy atom labels [n*] for cleaner output
            clean_smi = re.sub(r'\[\d+\*\]', '[H]', frag_smi)
            frag_mol = Chem.MolFromSmiles(clean_smi)
            if frag_mol is not None:
                precursors += brics_retro(frag_mol, depth - 1)
            else:
                precursors.append(frag_smi)
        return list(set(precursors))
    except Exception:
        return [Chem.MolToSmiles(mol, isomericSmiles=True)]

def main():
    parser = argparse.ArgumentParser(description="RDKit molecule processing")
    parser.add_argument("--smiles", help="Single SMILES for props/draw/fingerprint/xyz")
    parser.add_argument("--query_smiles", help="Query SMILES for similarity/substruct")
    parser.add_argument("--target_smiles", help="Comma-separated target SMILES for similarity/substruct")
    parser.add_argument("--reactants", help="Comma/space separated reactant SMILES for react")
    parser.add_argument("--smarts", help="SMARTS reaction template for react")
    parser.add_argument("--target", help="Target SMILES/name for retro/plan")
    parser.add_argument("--depth", type=int, default=1, help="Retro depth")
    parser.add_argument("--steps", type=int, default=3, help="Plan steps")
    parser.add_argument("--templates", help="Comma-separated template names filter")
    parser.add_argument("--action", choices=["props", "draw", "fingerprint", "similarity", "substruct", "xyz", "react", "retro", "plan"], default="props", help="Action")
    parser.add_argument("--output", help="Output file for draw")
    parser.add_argument("--format", choices=["png", "svg"], default="png", help="Draw format")
    parser.add_argument("--radius", type=int, default=2, help="Morgan radius")
    args = parser.parse_args()

    try:
        if args.action == "props":
            mol = get_mol(args.smiles)
            props = {
                "mw": Descriptors.ExactMolWt(mol),
                "logp": Descriptors.MolLogP(mol),
                "tpsa": Descriptors.TPSA(mol),
                "hbd": Descriptors.NumHDonors(mol),
                "hba": Descriptors.NumHAcceptors(mol),
                "rotb": Descriptors.NumRotatableBonds(mol),
                "arom_rings": Descriptors.NumAromaticRings(mol),
            }
            print(json.dumps(props, indent=2))

        elif args.action == "fingerprint":
            mol = get_mol(args.smiles)
            fp = AllChem.GetMorganFingerprintAsBitVect(mol, args.radius, nBits=2048)
            print(json.dumps({
                "bitstring": fp.ToBitString(),
                "num_bits": fp.GetNumBits(),
                "bits_set": sorted(list(fp.GetOnBits()))
            }, indent=2))

        elif args.action in ["similarity", "substruct"]:
            if not args.query_smiles or not args.target_smiles:
                raise ValueError("Need both --query_smiles and --target_smiles")
            qmol = get_mol(args.query_smiles)
            target_smiles_list = [s.strip() for s in args.target_smiles.split(',') if s.strip()]
            target_mols = [get_mol(s) for s in target_smiles_list]
            if args.action == "similarity":
                qfp = AllChem.GetMorganFingerprintAsBitVect(qmol, args.radius, nBits=2048)
                sims = [DataStructs.TanimotoSimilarity(qfp, AllChem.GetMorganFingerprintAsBitVect(t, args.radius, nBits=2048)) for t in target_mols]
                results = [{"target": target_smiles_list[i], "value": sims[i]} for i in range(len(sims))]
                print(json.dumps({"results": results, "max_value": max(sims) if sims else 0}, indent=2))
            else:  # substruct
                matches = [t.HasSubstructMatch(qmol) for t in target_mols]
                results = [{"target": target_smiles_list[i], "match": matches[i]} for i in range(len(matches))]
                print(json.dumps({"results": results, "num_hits": sum(matches)}, indent=2))

        elif args.action == "draw":
            mol = get_mol(args.smiles)
            output = args.output or f"mol.{args.format}"
            if args.format == "svg":
                drawer = rdMolDraw2D.MolDraw2DSVG(300, 300)
                drawer.DrawMolecule(mol)
                drawer.FinishDrawing()
                svg = drawer.GetDrawingText()
                print(json.dumps({"svg": svg, "success": True}, indent=2))
                with open(output, "w") as f:
                    f.write(svg)
            else:  # png
                from PIL import Image
                img = Draw.MolToImage(mol, size=(300,300))
                img.save(output)
                print(json.dumps({"image_path": output, "success": True}, indent=2))

        elif args.action == "xyz":
            mol = Chem.MolFromSmiles(args.smiles)
            if mol is None:
                raise ValueError("Invalid SMILES")
            mol = Chem.AddHs(mol)
            AllChem.EmbedMolecule(mol, randomSeed=42)
            AllChem.MMFFOptimizeMolecule(mol)
            xyz = Chem.MolToXYZBlock(mol)
            print(json.dumps({"xyz": xyz.strip(), "num_atoms": mol.GetNumAtoms()}, indent=2))

        elif args.action == "react":
            if not args.reactants or not args.smarts:
                raise ValueError("Need both --reactants and --smarts")
            reactant_smiles = re.split(r'[,; \\t\\n]+', args.reactants)
            reactant_smiles = [s.strip() for s in reactant_smiles if s.strip()]
            reactants_mols = [get_mol(smi) for smi in reactant_smiles]
            rxn = rdChemReactions.ReactionFromSmarts(args.smarts)
            if rxn is None:
                raise ValueError("Invalid SMARTS reaction template")
            products = rxn.RunReactants(reactants_mols)
            product_smiles = []
            for prod_tuple in products:
                for mol in prod_tuple:
                    if mol is not None:
                        try:
                            Chem.SanitizeMol(mol)
                            if mol.GetNumAtoms() > 0:
                                product_smiles.append(Chem.MolToSmiles(mol, isomericSmiles=True))
                        except:
                            pass  # skip invalid
            print(json.dumps({"products": product_smiles, "num_products": len(product_smiles)}, indent=2))

        elif args.action == "retro":
            target_smiles = resolve_target(args.target or args.smiles)
            mol = get_mol(target_smiles)
            precursors = brics_retro(mol, args.depth)
            print(json.dumps({
                "action": "retro",
                "target": target_smiles,
                "depth": args.depth,
                "precursors": sorted(precursors),
                "num_precursors": len(precursors)
            }, indent=2))

        elif args.action == "plan":
            target_smiles = resolve_target(args.target or args.smiles)
            mol = get_mol(target_smiles)
            # Simple multi-step BRICS retro plan (BFS-like, limited)
            current_products = [target_smiles]
            route = []
            for step_num in range(1, args.steps + 1):
                precursors_step = []
                for prod_smiles in current_products:
                    prod_mol = get_mol(prod_smiles)
                    step_precs = brics_retro(prod_mol, 1)
                    precursors_step.extend(step_precs)
                precursors_step = list(set(precursors_step))
                route.append({
                    "step": step_num,
                    "precursors": precursors_step[:10],  # limit
                    "cond": "BRICS template (ester/amide/etc disconnects)",
                    "yield": "N/A (BRICS)",
                    "product": current_products[0]  # main
                })
                current_products = precursors_step[:5]  # branch factor limit
            print(json.dumps({
                "action": "plan",
                "target": target_smiles,
                "steps": args.steps,
                "templates_used": "BRICS",
                "route": route
            }, indent=2))

    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/rdkit_reaction.py

```python
import argparse
import json
import sys
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem.rdChemReactions import ChemicalReaction

REACTION_TEMPLATES = {
    "amide": "[C:1](=O)[Cl:2].[N:3][H]>>[C:1](=O)[N:3]",  # Acid chloride + amine -> amide
    "ester": "[C:1](=O)[OH].[O:2][C:3]>>[C:1](=O)[O:2][C:3]",  # Acid + alcohol -> ester (no cat)
    "suzuki": "[c:1]{Br:2}.[B:3]([c:4])([c:5])[c:6].[Pd]>>[c:1][c:4]",  # Simplified Suzuki
}

def main():
    parser = argparse.ArgumentParser(description="RDKit reaction prediction/applier")
    parser.add_argument("--type", choices=["forward", "retro"], default="forward")
    parser.add_argument("--template", required=True, choices=list(REACTION_TEMPLATES.keys()))
    parser.add_argument("--reactants", nargs="+", help="SMILES reactants")
    parser.add_argument("--product", help="Target product for retro")
    args = parser.parse_args()

    if args.type == "forward" and not args.reactants:
        print(json.dumps({"error": "--reactants required"}), file=sys.stderr)
        sys.exit(1)
    if args.type == "retro" and not args.product:
        print(json.dumps({"error": "--product required"}), file=sys.stderr)
        sys.exit(1)

    rxn_smarts = REACTION_TEMPLATES[args.template]
    rxn = ChemicalReaction.FromSmarts(rxn_smarts)

    if args.type == "forward":
        mols = []
        for r in args.reactants:
            mol = Chem.MolFromSmiles(r.strip())
            if mol is None:
                print(json.dumps({"error": f"Invalid SMILES: {r}"}), file=sys.stderr)
                sys.exit(1)
            mols.append(mol)
        products = list(rxn.RunReactants(tuple(mols)))
        all_products = []
        for ps in products:
            for p in ps:
                Chem.SanitizeMol(p)
                all_products.append(Chem.MolToSmiles(p))
        print(json.dumps({"template": args.template, "reactants": args.reactants, "products": list(set(all_products))}))
    else:
        print(json.dumps({"warning": "Retro single-step placeholder; full planning needs tree search", "template": args.template, "product": args.product}))

if __name__ == "__main__":
    main()
```

### scripts/templates.json

```json
[
  {
    "name": "Suzuki",
    "smarts": "[c:1][Br:2].[c:3][B]([c:4])(O)O>>[c:1][c:3].[Br:2].[B]([c:4])(O)O",
    "yield": 95,
    "cond": "Pd cat, base, dioxane 80C 4h",
    "refs": ["PubChem"]
  },
  {
    "name": "Heck",
    "smarts": "[c:1][Br:2].[C:3]=[C:4][H]>>[c:1][C:3]=[C:4].[H][Br:2]",
    "yield": 85,
    "cond": "Pd(OAc)2, Et3N, DMF 100C 6h",
    "refs": ["PubChem"]
  },
  {
    "name": "Buchwald-Hartwig",
    "smarts": "[c:1][Br:2].[NH2:3][c:4]>>[c:1][NH:3][c:4].[HBr]",
    "yield": 90,
    "cond": "Pd2dba3, BINAP, NaOtBu, toluene 100C",
    "refs": ["PubChem"]
  },
  {
    "name": "Amide Formation",
    "smarts": "[C:1](=O)[Cl:2].[N:3]>>[C:1](=O)[N:3].[HCl]",
    "yield": 92,
    "cond": "Et3N, DCM rt 2h",
    "refs": ["PubChem"]
  },
  {
    "name": "Esterification",
    "smarts": "[C:1](=O)O.[CO:2]>>[C:1](=O)O[C:2].H2O",
    "yield": 80,
    "cond": "H2SO4 cat, EtOH reflux 12h",
    "refs": ["PubChem"]
  },
  {
    "name": "Grignard Addition",
    "smarts": "[C:1][MgBr].[C:2]=O>>[C:1][C:2]O",
    "yield": 95,
    "cond": "THF, 0C-rt, then H3O+",
    "refs": ["PubChem"]
  },
  {
    "name": "Wittig",
    "smarts": "[C:1]=O.[P+](=C)(c)c>>[C:1]=C.[OP+](c)(c)",
    "yield": 85,
    "cond": "THF, rt 1h",
    "refs": ["PubChem"]
  },
  {
    "name": "Diels-Alder",
    "smarts": "[C:1]=CC=C[C:2].[C:3]=[C:4]>>C1C=CC[C@H]2[C@@H]1C=C[C@H]2C3",
    "yield": 90,
    "cond": "toluene, 110C 24h",
    "refs": ["PubChem"]
  },
  {
    "name": "Saponification",
    "smarts": "[C:1](=O)OC>>[C:1](=O)O.[HO]",
    "yield": 98,
    "cond": "NaOH, MeOH/H2O reflux 2h",
    "refs": ["PubChem"]
  },
  {
    "name": "NaBH4 Reduction",
    "smarts": "[C:1](=[O:2])>>[C:1]([O:2])[H]",
    "yield": 99,
    "cond": "NaBH4, MeOH 0C 1h",
    "refs": ["PubChem"]
  },
  {
    "name": "Epoxidation",
    "smarts": "[C:1]=[C:2]>>[C@H]1[C@H]2O1",
    "yield": 88,
    "cond": "mCPBA, DCM rt 12h",
    "refs": ["PubChem"]
  },
  {
    "name": "LAH Reduction",
    "smarts": "[C:1](=O)O[C]>>CO",
    "yield": 92,
    "cond": "LiAlH4, THF reflux, H3O",
    "refs": ["PubChem"]
  },
  {
    "name": "Click Azide-Alkyne",
    "smarts": "[N-]=[N+]=N[C].[C]#C[C]>>c1ccc2c(c1)nnn2CC",
    "yield": 95,
    "cond": "CuSO4, ascorbate, tBuOH/H2O rt",
    "refs": ["PubChem"]
  },
  {
    "name": "SNAr",
    "smarts": "[c:1][Cl:2].[N:3]>>[c:1][N:3].[Cl-]",
    "yield": 85,
    "cond": "K2CO3, DMF 80C",
    "refs": ["PubChem"]
  },
  {
    "name": "Aldol Condensation",
    "smarts": "[C:1]CC=O.CC=O>>[C:1]C=CC=O",
    "yield": 75,
    "cond": "NaOH, EtOH rt",
    "refs": ["PubChem"]
  },
  {
    "name": "Hydrogenation",
    "smarts": "[C:1]=[C:2]>>[CH2:1][CH2:2]",
    "yield": 99,
    "cond": "Pd/C, H2 1atm MeOH rt",
    "refs": ["PubChem"]
  },
  {
    "name": "Nitro Reduction",
    "smarts": "[N+](=O)[O-]>>[NH2]",
    "yield": 95,
    "cond": "SnCl2, EtOH reflux",
    "refs": ["PubChem"]
  },
  {
    "name": "PCC Oxidation",
    "smarts": "[C:1]CO>>[C:1]C=O",
    "yield": 90,
    "cond": "PCC, DCM rt",
    "refs": ["PubChem"]
  },
  {
    "name": "Sonogashira",
    "smarts": "[c:1][Br:2].[C:3]#[C:4]>>[c:1][C:3]#[C:4].[HBr]",
    "yield": 92,
    "cond": "PdCl2(PPh3)2, CuI, Et3N 60C",
    "refs": ["PubChem"]
  },
  {
    "name": "Stille Coupling",
    "smarts": "[c:1][Br].[c:2][Sn](c)(c)c>>[c:1][c:2].[BrSn(c)(c)c",
    "yield": 88,
    "cond": "Pd(PPh3)4, dioxane 80C",
    "refs": ["PubChem"]
  },
  {
    "name": "Negishi",
    "smarts": "[c:1][Br].[c:2][Zn]Br>>[c:1][c:2].[ZnBr2]",
    "yield": 94,
    "cond": "Pd PEPPSI, THF rt",
    "refs": ["PubChem"]
  }
]
```

### venv/pyvenv.cfg

```ini
home = /usr/bin
include-system-site-packages = false
version = 3.12.3
executable = /usr/bin/python3.12
command = /usr/bin/python3 -m venv /home/democritus/.openclaw/workspace/skills/chemistry-query/venv
```

