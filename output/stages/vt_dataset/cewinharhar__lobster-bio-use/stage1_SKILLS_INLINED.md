---
name: lobster-use
description: |
  Analyze biological data using Lobster AI — single-cell RNA-seq, bulk RNA-seq,
  literature mining, dataset discovery, quality control, and visualization.
  
  USE THIS SKILL WHEN:
  - Analyzing single-cell or bulk RNA-seq data
  - Searching PubMed/GEO for papers or datasets
  - Running quality control on biological data
  - Clustering cells, finding markers, differential expression
  - Creating publication-quality visualizations
  - Working with H5AD, CSV, 10X, GEO/SRA accessions
  
  TRIGGER PHRASES: "analyze cells", "search PubMed", "download GEO", "run QC",
  "cluster", "find markers", "differential expression", "UMAP", "volcano plot",
  "single-cell", "RNA-seq", "bioinformatics"
  
  ASSUMES: Lobster is installed and configured. For setup issues, tell user to
  run `lobster config-test` and fix any errors before proceeding.
---

# Lobster AI Usage Guide

Lobster AI is a multi-agent bioinformatics platform. You interact via natural language
or slash commands — Lobster routes to specialist agents automatically.

## Installation

If Lobster is not installed, guide the user to the right command for their platform:

### macOS / Linux
```bash
curl -fsSL https://install.lobsterbio.com | bash
```

### Windows (PowerShell)
```powershell
irm https://install.lobsterbio.com/windows | iex
```

### Manual install (any platform)
```bash
uv tool install 'lobster-ai[full,anthropic]' && lobster init
# or: pip install 'lobster-ai[full]' && lobster init
```

After install, `lobster init` configures API keys and selects agent packages.

### Upgrading
- uv tool: `uv tool upgrade lobster-ai`
- pip: `pip install --upgrade lobster-ai`

### Adding Agents (uv tool installs)
Users with uv tool installs add agents via:
`uv tool install lobster-ai --with lobster-transcriptomics --with lobster-proteomics`
Running `lobster init` will guide this process and generate the command.

## Quick Reference

| Task | Reference |
|------|-----------|
| **CLI commands** | [references/cli-commands.md](references/cli-commands.md) |
| **Single-cell analysis** | [references/single-cell-workflow.md](references/single-cell-workflow.md) |
| **Bulk RNA-seq analysis** | [references/bulk-rnaseq-workflow.md](references/bulk-rnaseq-workflow.md) |
| **Literature & datasets** | [references/research-workflow.md](references/research-workflow.md) |
| **Visualization** | [references/visualization.md](references/visualization.md) |
| **Available agents** | [references/agents.md](references/agents.md) |

## Interaction Modes

### Interactive Chat
```bash
lobster chat                          # Start interactive session
lobster chat --workspace ./myproject  # Custom workspace
lobster chat --reasoning              # Enable detailed reasoning
```

### Single Query
```bash
lobster query "Your request"
lobster query --session-id latest "Follow-up request"
```

## Core Patterns

### Natural Language (Primary)
Just describe what you want:
```
"Download GSE109564 and run quality control"
"Cluster the cells and find marker genes"
"Compare hepatocytes vs stellate cells"
```

### Slash Commands (System Operations)
```
/data                    # Show loaded data info
/files                   # List workspace files
/workspace list          # List available datasets
/workspace load 1        # Load dataset by index
/plots                   # Show generated visualizations
/save                    # Save current session
/status                  # Show system status
/help                    # All commands
```

### Session Continuity
```bash
# Start named session
lobster query --session-id "my_analysis" "Load GSE109564"

# Continue with context
lobster query --session-id latest "Now cluster the cells"
lobster query --session-id latest "Find markers for cluster 3"
```

## Agent System

Lobster routes to specialist agents automatically:

| Agent | Handles |
|-------|---------|
| **Supervisor** | Routes queries, coordinates agents |
| **Research Agent** | PubMed search, GEO discovery, paper extraction |
| **Data Expert** | File loading, format conversion, downloads |
| **Transcriptomics Expert** | scRNA-seq: QC, clustering, markers |
| **DE Analysis Expert** | Differential expression, statistical testing |
| **Annotation Expert** | Cell type annotation, gene set enrichment |
| **Visualization Expert** | UMAP, heatmaps, volcano plots |
| **Proteomics Expert** | Mass spec analysis [alpha] |
| **Genomics Expert** | VCF, GWAS, variant analysis [alpha] |
| **ML Expert** | Embeddings, classification [alpha] |

## Workspace & Outputs

**Default workspace**: `.lobster_workspace/`

**Output files**:
| Extension | Content |
|-----------|---------|
| `.h5ad` | Processed AnnData objects |
| `.html` | Interactive visualizations |
| `.png` | Publication-ready plots |
| `.csv` | Exported tables |
| `.json` | Metadata, provenance |

**Managing outputs**:
```
/files              # List all outputs
/plots              # View visualizations
/open results.html  # Open in browser
/read summary.csv   # Preview file contents
```

## Typical Workflow

```bash
# 1. Start session
lobster chat --workspace ./my_analysis

# 2. Load or download data
"Download GSE109564 from GEO"
# or
/workspace load my_data.h5ad

# 3. Quality control
"Run quality control and show me the metrics"

# 4. Analysis
"Filter low-quality cells, normalize, and cluster"

# 5. Interpretation
"Identify cell types and find marker genes"

# 6. Visualization
"Create UMAP colored by cell type"
/plots

# 7. Export
"Export marker genes to CSV"
/save
```

## Troubleshooting Quick Reference

| Issue | Check |
|-------|-------|
| Lobster not responding | `lobster config-test` |
| No data loaded | `/data` to verify, `/workspace list` to see available |
| Analysis fails | Try with `--reasoning` flag |
| Missing outputs | Check `/files` and workspace directory |

## Documentation

Online docs: **docs.omics-os.com**

Key sections:
- Guides → CLI Commands
- Guides → Data Analysis Workflows
- Tutorials → Single-Cell RNA-seq
- Agents → Package documentation

## [Additional Markdown]

### references/agents.md

# Available Agents

Lobster AI uses specialist agents for different analysis domains. The Supervisor
automatically routes your queries to the right agent.

## Free Tier Agents

### Research Agent
**Package**: `lobster-research`

**Capabilities**:
- PubMed literature search
- GEO dataset discovery
- Paper metadata extraction
- Full-text analysis (when available)

**Example queries**:
```
"Search PubMed for CRISPR papers"
"Find GEO datasets for liver single-cell"
"Extract accession numbers from recent papers"
```

---

### Data Expert
**Package**: `lobster-research`

**Capabilities**:
- Load data files (H5AD, CSV, 10X)
- Download from GEO/SRA
- Format conversion
- Data validation

**Example queries**:
```
"Load my_data.h5ad"
"Download GSE109564"
"Convert counts.csv to AnnData format"
```

---

### Transcriptomics Expert
**Package**: `lobster-transcriptomics`

**Capabilities**:
- Single-cell RNA-seq analysis
- Quality control
- Clustering
- Marker gene identification

**Example queries**:
```
"Run quality control on the single-cell data"
"Cluster cells and find markers"
"Perform dimensionality reduction"
```

---

### DE Analysis Expert
**Package**: `lobster-transcriptomics`

**Capabilities**:
- Differential expression analysis
- Statistical testing (DESeq2, limma)
- Multiple comparison handling
- Complex experimental designs

**Example queries**:
```
"Run differential expression: treatment vs control"
"Compare cell types for DE genes"
"Find genes with FDR < 0.05"
```

---

### Annotation Expert
**Package**: `lobster-transcriptomics`

**Capabilities**:
- Cell type annotation
- Gene set enrichment
- Pathway analysis
- Functional annotation

**Example queries**:
```
"Identify cell types in each cluster"
"Run GO enrichment on upregulated genes"
"Annotate using known liver markers"
```

---

### Visualization Expert
**Package**: `lobster-visualization`

**Capabilities**:
- UMAP/t-SNE plots
- Heatmaps
- Volcano plots
- Publication-ready figures

**Example queries**:
```
"Create UMAP colored by cell type"
"Generate heatmap of top DE genes"
"Make publication-ready volcano plot"
```

---

## Premium Tier Agents

### Proteomics Expert
**Package**: `lobster-proteomics`

**Capabilities**:
- Mass spectrometry data analysis
- DDA/DIA workflows
- Protein quantification
- PTM analysis

**Example queries**:
```
"Analyze the MaxQuant output"
"Find differentially abundant proteins"
"Detect phosphorylation sites"
```

---

### Genomics Expert
**Package**: `lobster-genomics`

**Capabilities**:
- VCF/BCF parsing
- Variant annotation
- GWAS analysis
- Population genetics

**Example queries**:
```
"Analyze the VCF file for variants"
"Run GWAS with the phenotype data"
"Annotate variants with functional impact"
```

---

### ML Expert
**Package**: `lobster-ml`

**Capabilities**:
- Embedding generation
- Classification models
- Clustering optimization
- Feature selection

**Example queries**:
```
"Generate scVI embeddings"
"Train a classifier for cell types"
"Optimize clustering parameters"
```

---

## Checking Available Agents

```bash
# Command line
lobster status

# In chat
/status
```

Shows:
- Your subscription tier
- Installed agent packages
- Available agents for your tier
- Premium agents (upgrade required)

## Agent Routing

You don't need to specify which agent to use — the Supervisor routes automatically:

```
"Cluster the cells"           → Transcriptomics Expert
"Search PubMed"               → Research Agent
"Create a heatmap"            → Visualization Expert
"Run differential expression" → DE Analysis Expert
```

For ambiguous queries, Supervisor will ask for clarification.

### references/bulk-rnaseq-workflow.md

# Bulk RNA-seq Workflow

Complete workflow for differential expression analysis with bulk RNA-seq data.

## Overview

**Goal**: Identify differentially expressed genes between conditions
**Agent**: DE Analysis Expert (automatic routing)
**Time**: 10-20 minutes for typical experiment

## Step 1: Load Data

**From count matrix**:
```
"Load the count matrix from counts.csv"
```

**With metadata**:
```
"Load counts.csv with sample metadata from metadata.csv"
```

**From Kallisto/Salmon**:
```
/archive kallisto_results.tar.gz
```

**Verify**:
```
/data
```

## Step 2: Experimental Design

**Specify conditions**:
```
"The samples are grouped by treatment column: control vs treated"
```

**Complex designs**:
```
"Compare treatment vs control, accounting for batch as a covariate"
```

**Check design**:
```
"Show me the experimental design and sample groups"
```

## Step 3: Quality Assessment

**Sample QC**:
```
"Assess sample quality and show PCA of all samples"
```

**What Lobster checks**:
- Library sizes
- Gene detection rates
- Sample clustering (PCA)
- Outlier detection

## Step 4: Differential Expression

**Simple comparison**:
```
"Run differential expression: treatment vs control"
```

**With thresholds**:
```
"Find genes with FDR < 0.05 and |log2FC| > 1"
```

**Multiple comparisons**:
```
"Compare all treatment groups against control"
```

**Methods available**:
- DESeq2 (default)
- pyDESeq2
- limma-voom

## Step 5: Results Exploration

**Summary**:
```
"How many genes are differentially expressed?"
```

**Top genes**:
```
"Show me the top 20 upregulated and downregulated genes"
```

**Specific gene**:
```
"What's the expression pattern of TP53?"
```

## Step 6: Visualization

**Volcano plot**:
```
"Create a volcano plot of the DE results"
```

**MA plot**:
```
"Generate an MA plot"
```

**Heatmap**:
```
"Create a heatmap of the top 50 DE genes"
```

**Sample clustering**:
```
"Show hierarchical clustering of samples based on DE genes"
```

## Step 7: Pathway Analysis

**Gene set enrichment**:
```
"Perform pathway enrichment on the upregulated genes"
```

**GO analysis**:
```
"Run GO enrichment analysis on the DE genes"
```

**KEGG pathways**:
```
"What KEGG pathways are enriched?"
```

## Step 8: Export

**DE results**:
```
"Export all DE results to CSV"
```

**Significant only**:
```
"Export genes with FDR < 0.05 to Excel"
```

**For publication**:
```
"Export publication-ready volcano plot as PDF"
```

## Complete Example Session

```bash
lobster chat --workspace ./rnaseq_analysis

> "Load counts.csv - it has gene IDs as rows and samples as columns"
# Loads count matrix

> "The metadata.csv file has sample info with a 'condition' column"
# Adds experimental design

> "Run sample QC and show PCA"
# Quality assessment

> /plots
# View PCA and QC plots

> "Perform differential expression: treated vs control"
# DE analysis with DESeq2

> "Show volcano plot and top 20 DE genes"
# Visualize results

> "Run GO enrichment on upregulated genes"
# Pathway analysis

> "Export DE results and volcano plot"
# Save outputs

> /files
# Check generated files
```

## Complex Designs

### Multi-factor
```
"Compare treatment vs control, with patient as a blocking factor"
```

### Interaction
```
"Test for interaction between treatment and genotype"
```

### Time series
```
"Identify genes with significant changes over time in the treated group"
```

### Paired samples
```
"Run paired analysis - samples are matched by patient"
```

## Tips

1. **Check library sizes**: Large differences may need normalization
2. **Examine PCA first**: Identify batch effects or outliers
3. **Use appropriate thresholds**: FDR < 0.05, |log2FC| > 1 is common
4. **Report methods**: Note DESeq2/limma version for reproducibility
5. **Multiple testing**: Always use adjusted p-values (FDR)

### references/cli-commands.md

# CLI Commands Reference

Complete reference for Lobster AI command-line interface.

## Installation & Setup

### Install (new users)

| Platform | Command |
|----------|---------|
| macOS / Linux | `curl -fsSL https://install.lobsterbio.com \| bash` |
| Windows (PowerShell) | `irm https://install.lobsterbio.com/windows \| iex` |
| Manual (any) | `uv tool install 'lobster-ai[full,anthropic]' && lobster init` |
| pip (any) | `pip install 'lobster-ai[full]' && lobster init` |

### Upgrade

| Method | Command |
|--------|---------|
| uv tool | `uv tool upgrade lobster-ai` |
| pip | `pip install --upgrade lobster-ai` |

### Add agent packages (uv tool installs)

```bash
uv tool install lobster-ai --with lobster-proteomics --with lobster-genomics
```

Or run `lobster init` to interactively select agents and generate the command.

### Configure / reconfigure

```bash
lobster init                    # Workspace setup (interactive)
lobster init --global           # Global defaults
lobster init --force            # Overwrite existing config
```

## Starting Lobster

```bash
# Interactive chat (primary mode)
lobster chat
lobster chat --workspace /path/to/project
lobster chat --reasoning              # Detailed agent reasoning
lobster chat --verbose                # Debug output

# Single query
lobster query "Your request"
lobster query --session-id latest "Follow-up"
lobster query --output results.md "Generate report"

# Dashboard (visual monitoring)
lobster dashboard

# API server (for web interfaces)
lobster serve --port 8080
```

## System Commands

### Information

| Command | Description |
|---------|-------------|
| `/help` | All available commands |
| `/status` | Installation status, subscription tier, available agents |
| `/session` | Current session info (ID, messages, data loaded) |
| `/input-features` | Show input capabilities (tab completion, history) |

### Workspace Management

| Command | Description |
|---------|-------------|
| `/workspace` | Show workspace info and loaded modalities |
| `/workspace list` | List all datasets with index numbers |
| `/workspace info <#>` | Detailed info for dataset by index |
| `/workspace load <#>` | Load dataset by index or name |
| `/restore` | Restore recent datasets from session |
| `/restore all` | Restore all available datasets |

**Index-based loading** (fast):
```
/workspace list              # Shows: #1, #2, #3...
/workspace load 1            # Load first dataset
/workspace info 3            # Details for third dataset
```

### File Operations

| Command | Description |
|---------|-------------|
| `/files` | List all files organized by category |
| `/tree` | Directory tree view |
| `/read <file>` | View file contents (inspection only) |
| `/open <file>` | Open in system default app |
| `/archive <file>` | Load from compressed archive |

**Pattern support**:
```
/read *.json                 # All JSON files
/read results_*              # Files starting with results_
```

### Data Commands

| Command | Description |
|---------|-------------|
| `/data` | Current dataset info (shape, columns, stats) |
| `/plots` | List generated visualizations |
| `/save` | Save current session state |
| `/clear` | Clear conversation history |

### Analysis Commands

| Command | Description |
|---------|-------------|
| `/describe` | Statistical summary of current data |
| `/compare <g1> <g2>` | Quick comparison between groups |

## Session Management

### Session IDs

```bash
# Start named session
lobster query --session-id "cancer_project" "Load data"

# Continue with latest
lobster query --session-id latest "Next step"

# Or use specific session
lobster query --session-id "cancer_project" "Continue analysis"
```

### Workspace Isolation

Different workspaces = isolated sessions:
```bash
lobster chat --workspace ./project-a    # Session A
lobster chat --workspace ./project-b    # Session B (separate)
```

## Enhanced Input Features

**Requires**: `pip install prompt-toolkit`

| Feature | Keys |
|---------|------|
| Navigate text | ← → |
| Command history | ↑ ↓ |
| Search history | Ctrl+R |
| Tab completion | Tab |
| Jump to start/end | Home/End |

**Tab completion works for**:
- Commands: `/` + Tab
- Files: `/read` + Tab
- Datasets: `/workspace load` + Tab

## Output Formats

```bash
# Default (interactive output)
lobster query "Analyze data"

# Save to file
lobster query --output results.md "Generate report"

# JSON output (for scripting)
lobster query --format json "Get statistics"
```

## Configuration Commands

```bash
# Test configuration
lobster config-test --json

# Show current config
lobster config-show

# Check available agents
lobster status
```

## Keyboard Shortcuts (Interactive Mode)

| Shortcut | Action |
|----------|--------|
| Ctrl+C | Cancel current operation |
| Ctrl+D | Exit (same as /quit) |
| Ctrl+L | Clear screen |
| Ctrl+R | Search command history |

## Examples

**Complete workflow session**:
```bash
lobster chat --workspace ./my_analysis

> /workspace list
# Shows available datasets

> /workspace load 1
# Loads first dataset

> "Run quality control"
# Natural language analysis

> /plots
# View generated plots

> "Export DE genes to CSV"
# Export results

> /save
# Save session

> /quit
```

### references/research-workflow.md

# Research & Dataset Discovery

How to search literature and discover datasets using Lobster AI.

## Overview

**Agent**: Research Agent (literature) + Data Expert (loading)
**Capabilities**: PubMed, GEO, SRA, paper full-text extraction

## Literature Search

### Basic PubMed Search
```
"Search PubMed for CRISPR screens in cancer"
```

### With Filters
```
"Find papers about CAR-T therapy from 2023-2024"
```

### Specific Journals
```
"Search for single-cell papers in Nature and Cell from the last year"
```

### Author Search
```
"Find recent papers by Aviv Regev on single-cell"
```

## Dataset Discovery

### GEO Search
```
"Search GEO for single-cell pancreatic beta cell datasets"
```

### With Criteria
```
"Find GEO datasets with more than 10,000 cells and cell type annotations"
```

### Specific Organism
```
"Search for mouse liver single-cell datasets in GEO"
```

### By Technology
```
"Find 10X Genomics datasets for human PBMC"
```

## Paper → Dataset Extraction

### Extract GEO IDs from Papers
```
"Find papers about tumor microenvironment and extract their GEO datasets"
```

### Get Methods Section
```
"Get the methods and data availability from PMID:12345678"
```

### Full-Text Analysis
```
"Search for papers with available single-cell data and extract accession numbers"
```

## Dataset Validation

### Check Metadata
```
"Show metadata for GSE109564"
```

### Validate Fields
```
"Check if GSE200997 has cell_type and treatment metadata"
```

### Compare Datasets
```
"Compare the top 5 GEO results by sample count and metadata quality"
```

## Downloading Data

### Single Dataset
```
"Download GSE109564"
```

### With Processing
```
"Download GSE109564 and run initial quality control"
```

### Specific Samples
```
"Download only the treatment samples from GSE109564"
```

### From SRA
```
"Download SRP123456 from SRA"
```

## Complete Research Workflow

```bash
lobster chat --workspace ./literature_review

# Step 1: Find relevant papers
> "Search PubMed for single-cell liver fibrosis papers from 2022-2024"

# Step 2: Extract datasets
> "Extract GEO accession numbers from those papers"

# Step 3: Evaluate datasets
> "Show me metadata summary for the top 5 datasets"

# Step 4: Select best match
> "Which dataset has the most samples and best metadata?"

# Step 5: Download
> "Download that dataset"

# Step 6: Begin analysis
> "Run quality control on the loaded data"
```

## Advanced Queries

### Systematic Review Style
```
"Find all papers on scRNA-seq of human liver disease, extract methods, datasets, and key findings"
```

### Meta-analysis Prep
```
"Find comparable single-cell datasets for human PBMC that can be integrated"
```

### Replication Studies
```
"Find datasets similar to GSE109564 for validation"
```

## Data Sources

| Source | What's Available |
|--------|------------------|
| **GEO** | Expression datasets, metadata, processed files |
| **SRA** | Raw sequencing data (FASTQ) |
| **PubMed** | Paper abstracts, metadata, PMIDs |
| **PMC** | Full-text papers (when open access) |
| **ENA** | European sequencing archive |

## Tips

1. **Start broad, then narrow**: Begin with general terms, add filters
2. **Check metadata quality**: Good metadata = easier analysis
3. **Verify dataset contents**: Sample counts, cell types, conditions
4. **Use session continuity**: Build on previous search results
5. **Extract systematically**: Paper → accession → validation → download

### references/single-cell-workflow.md

# Single-Cell RNA-seq Workflow

Complete workflow for analyzing single-cell RNA-seq data with Lobster AI.

## Overview

**Goal**: Identify cell types, find markers, understand cellular heterogeneity
**Agent**: Transcriptomics Expert (automatic routing)
**Time**: 15-30 minutes for typical dataset (10K-50K cells)

## Step 1: Load Data

**From GEO**:
```
"Download GSE109564 from GEO"
```

**From local file**:
```
/workspace load my_data.h5ad
```
Or:
```
"Load the single-cell data from my_data.h5ad"
```

**From 10X Genomics**:
```
/archive filtered_feature_bc_matrix.tar.gz
```

**Verify data loaded**:
```
/data
```

## Step 2: Quality Assessment

```
"Assess quality of the single-cell data and show me the metrics"
```

**What Lobster checks**:
- Mitochondrial gene percentage (cell viability)
- Ribosomal gene percentage (translation activity)
- Total gene counts (library complexity)
- Total UMI counts (sequencing depth)
- Doublet detection (multi-cell artifacts)

**View QC plots**:
```
/plots
```

## Step 3: Filtering & Preprocessing

**Standard filtering**:
```
"Filter low-quality cells and normalize the data"
```

**Custom thresholds**:
```
"Filter cells with less than 200 genes and more than 25% mitochondrial content, then normalize"
```

**What happens**:
1. Cell filtering (removes low-quality)
2. Gene filtering (removes rarely expressed)
3. Normalization (library size + log1p)
4. Highly variable gene selection

## Step 4: Clustering

**Standard clustering**:
```
"Cluster the cells and visualize with UMAP"
```

**Full pipeline**:
```
"Run PCA, compute neighbors, cluster with Leiden, and create UMAP"
```

**Custom resolution**:
```
"Cluster with resolution 0.8"
```

## Step 5: Cell Type Annotation

**Automatic annotation**:
```
"Identify cell types in each cluster"
```

**Tissue-specific**:
```
"Annotate cell types using known liver cell markers"
```

**Find markers first**:
```
"Find top marker genes for each cluster, then identify cell types"
```

## Step 6: Differential Expression

**Between cell types**:
```
"Find differentially expressed genes between T cells and macrophages"
```

**Between conditions**:
```
"Compare treatment vs control in each cell type"
```

**Within cluster**:
```
"Find genes that distinguish cluster 3 from all other clusters"
```

## Step 7: Visualization

**UMAP plots**:
```
"Create UMAP colored by cell type"
"Show UMAP colored by expression of CD4 and CD8A"
```

**Marker visualization**:
```
"Create a dot plot showing top markers for each cell type"
"Generate a heatmap of the top 50 DE genes"
```

**Violin plots**:
```
"Show violin plots of key markers across cell types"
```

## Step 8: Export Results

**Export markers**:
```
"Export marker genes to CSV"
```

**Export as notebook**:
```
"Export the analysis pipeline as a Jupyter notebook"
```

**Save session**:
```
/save
```

## Complete Example Session

```bash
lobster chat --workspace ./tumor_analysis

> "Download GSE109564 - tumor-infiltrating immune cells"
# Downloads and loads data

> "Run quality control"
# Generates QC metrics and plots

> /plots
# View QC visualizations

> "Filter low-quality cells and normalize"
# Preprocessing

> "Cluster cells and create UMAP"
# Dimensionality reduction + clustering

> "Identify cell types using immune cell markers"
# Annotation

> "Find differentially expressed genes between CD8 T cells and Tregs"
# DE analysis

> "Create publication-ready UMAP and export DE results"
# Final outputs

> /files
# Check generated files

> /save
```

## Common Variations

### Trajectory Analysis
```
"Perform trajectory analysis to identify developmental paths"
```

### Pseudobulk
```
"Aggregate cells by type and perform bulk DE analysis"
```

### Batch Correction
```
"Correct for batch effects between samples"
```

### Integration
```
"Integrate these two datasets and find conserved markers"
```

## Tips

1. **Start with QC**: Always assess quality before filtering
2. **Check intermediate results**: Use `/data` and `/plots` frequently
3. **Be specific**: "resolution 0.5" not just "cluster"
4. **Use session continuity**: `--session-id latest` for follow-ups
5. **Save often**: `/save` preserves your progress

### references/visualization.md

# Visualization Guide

Creating publication-quality visualizations with Lobster AI.

## Overview

**Agent**: Visualization Expert (automatic routing)
**Output formats**: HTML (interactive), PNG (publication), PDF (vector)

## Quick Commands

```
/plots                    # List all generated visualizations
/open plot.html           # Open in browser
```

## Dimensionality Reduction Plots

### UMAP
```
"Create UMAP visualization"
"Show UMAP colored by cell type"
"Create UMAP with cluster labels"
```

### t-SNE
```
"Generate t-SNE plot"
```

### PCA
```
"Show PCA plot of the samples"
"Create PCA with variance explained"
```

### Multiple Colorings
```
"Show UMAP colored by cell type, sample, and n_genes"
```

## Expression Plots

### Feature Plots
```
"Show expression of CD4, CD8A, and FOXP3 on UMAP"
```

### Violin Plots
```
"Create violin plots of marker genes across cell types"
```

### Dot Plots
```
"Generate dot plot of top markers for each cluster"
```

### Ridge Plots
```
"Show ridge plots of QC metrics by sample"
```

## Differential Expression Plots

### Volcano Plot
```
"Create volcano plot of DE results"
"Show volcano plot highlighting genes with |log2FC| > 2"
```

### MA Plot
```
"Generate MA plot"
```

### Heatmap
```
"Create heatmap of top 50 DE genes"
"Show heatmap with sample clustering"
```

## Quality Control Plots

### QC Metrics
```
"Show violin plots of QC metrics"
"Create scatter plot of genes vs UMIs"
```

### Sample Correlation
```
"Show sample correlation heatmap"
```

### Batch Effects
```
"Visualize batch effects with PCA before and after correction"
```

## Clustering Visualizations

### Cluster Proportions
```
"Show bar plot of cell type proportions by sample"
```

### Dendrogram
```
"Create hierarchical clustering dendrogram of cell types"
```

### Sankey Diagram
```
"Show Sankey diagram of cluster assignments across resolutions"
```

## Pathway & Enrichment Plots

### Enrichment Bar Plot
```
"Create bar plot of top enriched GO terms"
```

### Enrichment Dot Plot
```
"Show dot plot of KEGG pathway enrichment"
```

### Network Plot
```
"Visualize pathway connections as a network"
```

## Customization

### Colors
```
"Use viridis colormap for the UMAP"
"Color clusters with custom palette: red, blue, green"
```

### Labels
```
"Add title 'Tumor Microenvironment' to the UMAP"
"Include gene names on the heatmap"
```

### Size & Style
```
"Create high-resolution UMAP for publication"
"Generate figure with larger font sizes"
```

### Multiple Panels
```
"Create a 2x2 panel with UMAP, violin, heatmap, and volcano"
```

## Export Options

### Interactive HTML
```
"Save as interactive HTML"
/plots
/open visualization.html
```

### Publication PNG
```
"Export as high-resolution PNG (300 DPI)"
```

### Vector PDF
```
"Save volcano plot as PDF for publication"
```

### Specific Size
```
"Create 8x6 inch figure at 300 DPI"
```

## Complete Visualization Session

```bash
> "Create comprehensive visualization of the single-cell analysis"

# Lobster generates:
# - UMAP with clusters
# - Cell type proportions
# - Top marker dot plot
# - QC violin plots

> /plots
# Lists all generated figures

> "Add UMAP colored by specific markers: CD3D, CD14, CD19"
# Gene expression overlay

> "Export all figures as publication-ready PNGs"
# High-resolution export

> /files
# Check exported files
```

## Tips

1. **Interactive first**: HTML plots are great for exploration
2. **Export for publication**: Switch to PNG/PDF for papers
3. **Consistent styling**: Ask for uniform color schemes
4. **Check file sizes**: Large datasets may need subsampling
5. **Label everything**: Titles, axes, legends for clarity


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cewinharhar",
  "slug": "lobster-bio-use",
  "displayName": "LobsterBio - Use",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770985943508,
    "commit": "https://github.com/openclaw/skills/commit/e4c796c2590bea5ce5dd750adf3a58b0b4ae2bb5"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770860414338,
      "commit": "https://github.com/openclaw/skills/commit/3f25511381da7f1a47f3975fd26176c70e7526a8"
    }
  ]
}
```

