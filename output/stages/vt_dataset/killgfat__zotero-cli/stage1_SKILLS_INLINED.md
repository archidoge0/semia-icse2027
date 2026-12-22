---
name: zotero-cli
version: 1.0.0
description: Command-line interface for Zotero - search your Zotero library, add/edit notes, read attachments, and manage bibliographic references from the terminal.
homepage: https://github.com/jbaiter/zotero-cli
metadata:
  {
    "openclaw":
      {
        "emoji": "📚",
        "requires": { "bins": ["python3"], "anyBins": ["zotcli", "zotero-cli"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "pip",
              "package": "zotero-cli",
              "label": "Install zotero-cli Python package (pip)",
            },
            {
              "id": "pipx",
              "kind": "pipx",
              "package": "zotero-cli",
              "label": "Install zotero-cli Python package (pipx - recommended for systems with PEP 668 compliance)",
              "platforms": ["linux-debian", "linux-ubuntu", "linux-arch", "linux-fedora", "linux-rhel"],
            },
          ],
      },
  }
---

# Zotero CLI

Command-line interface for the Zotero reference manager, providing terminal-based access to your Zotero library through the Zotero API.

## Quick Start

```bash
# Install (PEP 668 systems)
sudo apt install pipx && pipx ensurepath && pipx install zotero-cli

# Configure
zotcli configure

# Start using
zotcli query "machine learning"
zotcli add-note "\"deep learning\""
zotcli read "\"attention mechanism\""
```

📖 **Detailed guide:** [QUICKSTART.md](QUICKSTART.md)

## Installation

### pipx (Recommended for PEP 668 systems)
```bash
pipx install zotero-cli
```

### pip (Generic)
```bash
pip install --user zotero-cli
export PATH="$HOME/.local/bin:$PATH"
```

### Virtual Environment
```bash
python3 -m venv ~/.venvs/zotero-cli
source ~/.venvs/zotero-cli/bin/activate
pip install zotero-cli
```

📖 **Complete installation guide:** [INSTALL.md](INSTALL.md)

## Core Commands

| Command | Description |
|---------|-------------|
| `zotcli query "topic"` | Search library |
| `zotcli add-note "paper"` | Add a note |
| `zotcli edit-note "paper"` | Edit a note |
| `zotcli read "paper"` | Read first PDF attachment |
| `zotcli configure` | Configure API credentials |

## Configuration

```bash
# Set default editor
export VISUAL=nano  # or vim, emacs, code

# Run configuration
zotcli configure

# Verify setup
./scripts/setup_and_check.sh
```

## Helper Scripts

| Script | Purpose |
|--------|---------|
| `setup_and_check.sh` | Automated setup and verification |
| `backup_restore.sh` | Backup and restore configuration |
| `update_check.sh` | Check for updates |
| `quick_search.py` | Formatted search output |
| `export_citations.py` | Export citations (BibTeX, RIS) |
| `batch_process.sh` | Process multiple queries |

**Usage examples:**

```bash
# Quick search
python scripts/quick_search.py "topic" --format table

# Export citations
python scripts/export_citations.py "topic" --format bib > refs.bib

# Backup
./scripts/backup_restore.sh backup

# Update check
./scripts/update_check.sh check
```

📖 **Scripts documentation:** [scripts/README.md](scripts/README.md)

## Query Syntax

```bash
"neural AND networks"        # Boolean AND
"(deep OR machine) AND learning"  # OR + grouping
"learning NOT neural"        # NOT
"\"deep learning\""          # Phrase search
"transform*"                 # Prefix search
```

## Workflows

### Literature Review
```bash
zotcli query "topic"
zotcli add-note "paper"
python scripts/export_citations.py "topic" --format bib > refs.bib
```

### Daily Research
```bash
python scripts/quick_search.py "\"recent\"" --format table
zotcli add-note "\"interesting paper\""
./scripts/backup_restore.sh backup
```

📖 **More examples:** [EXAMPLES.md](EXAMPLES.md)

## Documentation

| Document | Description |
|----------|-------------|
| [QUICKSTART.md](QUICKSTART.md) | 5-minute quick start guide |
| [INSTALL.md](INSTALL.md) | Comprehensive installation guide |
| [EXAMPLES.md](EXAMPLES.md) | Practical usage examples |
| [scripts/README.md](scripts/README.md) | Helper scripts guide |

## Troubleshooting

**Command not found:**
```bash
export PATH="$HOME/.local/bin:$PATH"
pipx ensurepath
```

**Permission denied (PEP 668 systems):**
```bash
pipx install zotero-cli
```

**Configuration errors:**
```bash
zotcli configure
```

📖 **Detailed troubleshooting:** [INSTALL.md](INSTALL.md)

## Quick Reference

```bash
# Essential commands
zotcli query "topic"              # Search
zotcli add-note "paper"           # Add note
zotcli edit-note "paper"          # Edit note
zotcli read "paper"               # Read PDF

# Helper scripts
./scripts/setup_and_check.sh      # Setup
./scripts/backup_restore.sh backup # Backup
./scripts/update_check.sh check   # Update
./scripts/batch_process.sh queries.txt --output results.txt  # Batch
```

---

**For complete documentation:**
- [QUICKSTART.md](QUICKSTART.md) - Get started
- [INSTALL.md](INSTALL.md) - Installation details
- [EXAMPLES.md](EXAMPLES.md) - Usage examples
- [SKILL_SUMMARY.md](SKILL_SUMMARY.md) - Full overview

## [Additional Markdown]

### EXAMPLES.md

# zotero-cli Usage Examples

A collection of practical examples demonstrating how to use zotero-cli for various research workflows.

## Table of Contents

1. [Basic Usage](#basic-usage)
2. [Literature Review Workflow](#literature-review-workflow)
3. [Daily Research Routine](#daily-research-routine)
4. [Academic Writing Integration](#academic-writing-integration)
5. [Collaboration & Sharing](#collaboration--sharing)
6. [Automation & Productivity](#automation--productivity)
7. [Advanced Scenarios](#advanced-scenarios)

---

## Basic Usage

### Example 1: Your First Search

```bash
# Simple topic search
zotcli query "machine learning"

# Search for a phrase (use quotes)
zotcli query "\"deep learning\""

# Search with Boolean operators
zotcli query "neural AND networks"
zotcli query "(deep OR machine) AND learning"
zotcli query "learning NOT neural"
```

### Example 2: Reading Papers

```bash
# Find a paper and read its first PDF attachment
zotcli query "\"attention is all you need\""
# Copy the ID from the output, e.g., F5R83K6P
zotcli read F5R83K6P

# Direct search and read (auto-uses first match)
zotcli read "\"transformer models\""
```

### Example 3: Adding Notes

```bash
# Add a note to a specific paper (using query)
zotcli add-note "\"transformer networks\""
# Your editor will open with a blank note
# Write your note, save, and close
# The note is now in your Zotero library!

# Add a note using item ID
zotcli add-note F5R83K6P
```

### Example 4: Editing Notes

```bash
# Edit an existing note
zotcli edit-note "\"attention mechanisms\""

# Edit by item ID
zotcli edit-note F5R83K6P
```

---

## Literature Review Workflow

### Example 5: Comprehensive Literature Review

```bash
# Step 1: Search for seminal papers on a topic
python quick_search.py "\"transformers in NLP\"" --format table > seminal_papers.txt

# Step 2: Search for recent surveys
zotcli query "\"transformers tutorial\""
zotcli query "\"transformers survey\""
zotcli query "\"transformers review\""

# Step 3: Add notes to key papers
zotcli add-note "\"attention is all you need\""
zotcli add-note "\"BERT: pre-training of deep bidirectional transformers\""
zotcli add-note "\"GPT-3: language models are few-shot learners\""

# Step 4: Export citations for your paper
python export_citations.py "\"transformers in NLP\"" --format bib > transformers.bib

# Step 5: Create a query file for related topics
cat > related_topics.txt << EOF
attention mechanisms
transfer learning
pre-trained models
language understanding
few-shot learning
EOF

# Step 6: Batch process all related topics
./batch_process.sh related_topics.txt --output related_papers.txt

# Step 7: Organize findings
# Review the exported file and categorize papers by sub-topic
```

### Example 6: Systematic Review

```bash
# Define inclusion criteria
zotcli query "\"transformers\" AND NLP AND (2019 OR 2020 OR 2021 OR 2022 OR 2023)"

# Export results for screening
python export_citations.py "\"transformers\" AND NLP AND (2019 OR 2020 OR 2021 OR 2022 OR 2023)" --format json > screening_pool.json

# Process through inclusion/exclusion criteria
# Use the JSON output for programmatic filtering
python - << EOF
import json

with open('screening_pool.json') as f:
    papers = json.load(f)

# Example: Filter by title keywords
included = [p for p in papers if 'attention' in p['title'].lower()]
with open('included_papers.json', 'w') as f:
    json.dump(included, f, indent=2)
EOF

# Extract DOIs for full-text retrieval
python - << 'PYTHON'
import json

with open('screening_pool.json') as f:
    papers = json.load(f)

print('\n'.join([p['id'] for p in papers]))
PYTHON
```

---

## Daily Research Routine

### Example 7: Daily Paper Skimming

```bash
# Create a daily research script: daily_research.sh
cat > daily_research.sh << 'EOF'
#!/bin/bash
echo "📚 Daily Research Skimming"
echo "==========================="

# Today's research topic
TOPIC="$1"

echo "Searching for: $TOPIC"
echo ""

# Quick search
python quick_search.py "$TOPIC" --format table

echo ""
echo "Would you like to add notes to any paper? (Enter 'yes' to continue)"
read response

if [[ "$response" == "yes" ]]; then
    echo "Enter the query string for the paper:"
    read paper_query
    zotcli add-note "$paper_query"
fi

echo "Daily research complete! 🎯"
EOF

chmod +x daily_research.sh

# Use it daily
./daily_research.sh "\"reinforcement learning\""
```

### Example 8: Morning Literature Scan

```bash
# Scan recent papers in your field
cat > morning_scan.txt << 'EOF'
# Today's scan topics
machine learning
deep learning
neural networks
artificial intelligence
computer vision
natural language processing
EOF

./batch_process.sh morning_scan.txt --output morning_scan_results.txt

# Review results over coffee
less morning_scan_results.txt
```

---

## Academic Writing Integration

### Example 9: LaTeX Bibliography Management

```bash
# Research and write your paper
# 1. Research topics
python export_citations.py "\"transformers in NLP\"" --format bib > chapter1_refs.bib

# 2. Add citations to paper
cat > paper.tex << 'EOF'
\documentclass{article}
\usepackage[utf8]{inputenc}

\begin{document}

\title{Transformers in NLP}
\author{Your Name}
\date{\today}

\maketitle

\section{Introduction}
As discussed in \cite{vaswani2017attention}, attention mechanisms have revolutionized NLP \cite{devlin2018bert}.

\section{Related Work}
The transformer architecture \cite{vaswani2017attention} has led to numerous improvements in language understanding.

\bibliographystyle{plain}
\bibliography{chapter1_refs}
\end{document}
EOF

# 3. Compile with bibliography
pdflatex paper.tex
bibtex paper
pdflatex paper.tex
pdflatex paper.tex
```

### Example 10: Markdown & Pandoc Integration

```bash
# Write in Markdown with citations
cat > paper.md << 'EOF'
# Transformers in NLP

## Introduction
The transformer architecture [@vaswani2017attention] has revolutionized natural language processing.

## Related Work
BERT [@devlin2018bert] and GPT-3 [@brown2020language] demonstrate the power of pre-trained transformers.

## Conclusion
The future is bright for transformer-based models.

## References
EOF

# Export citations for Pandoc
python export_citations.py "\"transformers in NLP\"" --format json > citations.json

# Compile to PDF with Pandoc
pandoc paper.md --citeproc --bibliography=citations.json -o paper.pdf
```

### Example 11: Tracking References Throughout a Project

```bash
# Project structure
mkdir my_research_project
cd my_research_project

# Initialize reference tracking
echo "# References for My Project" > README.md
echo "" >> README.md
echo "## Chapter 1: Background" >> README.md

# Search and add references
python quick_search.py "\"machine learning basics\"" --format markdown >> README.md
python export_citations.py "\"machine learning basics\"" --format bib > chapter1.bib

echo "" >> README.md
echo "## Chapter 2: Methods" >> README.md
python quick_search.py "\"deep learning methods\"" --format markdown >> README.md
python export_citations.py "\"deep learning methods\"" --format bib > chapter2.bib

# Combine bibliographies
cat chapter1.bib chapter2.bib > references.bib

# Track in version control
git init
git add -A
git commit -m "Initial references collection"
```

---

## Collaboration & Sharing

### Example 12: Sharing Queries with Team

```bash
# Create a shared queries file
cat > team_queries.txt << 'EOF'
# Research queries for the team

# Topic 1: Transformers
"attention is all you need"
"transformer architecture"
"self-attention mechanism"

# Topic 2: Pre-training
"BERT pre-training"
"GPT language models"
"T5 encoder-decoder"

# Topic 3: Applications
"question answering"
"text classification"
"summarization"
EOF

# Share with team via Git
git add team_queries.txt
git commit -m "Add team research queries"
git push

# Team member pulls and runs
git pull
./batch_process.sh team_queries.txt --output team_results.txt
```

### Example 13: Creating Shared Bibliographies

```bash
# Each team member exports their findings
python export_citations.py "my research topic" --format bib > my_refs.bib

# Combine all references
cat *.bib > team_bibliography.bib

# Remove duplicates (using bibtool if available)
bibtool -r team_bibliography.bib > team_bibliography_clean.bib

# Distribute to team
scp team_bibliography_clean.bib team@server:/shared/
```

---

## Automation & Productivity

### Example 14: Weekly Automated Search

```bash
# Create weekly search automation
cat > weekly_search.sh << 'EOF'
#!/bin/bash
DATE=$(date +%Y-%m-%d)
OUTPUT_DIR="weekly_searches/$DATE"
mkdir -p "$OUTPUT_DIR"

# Research topics
declare -a topics=(
    "\"recent machine learning\""
    "\"deep learning applications\""
    "\"natural language processing\""
    "\"computer vision advances\""
)

for topic in "${topics[@]}"; do
    output_file="$OUTPUT_DIR/$(echo $topic | tr ' ' '_').txt"
    echo "Searching: $topic"
    zotcli query "$topic" > "$output_file"
done

echo "Weekly search complete! Results in $OUTPUT_DIR"
EOF

chmod +x weekly_search.sh

# Add to crontab for automated weekly execution
crontab -e
# Add: 0 9 * * 1 /path/to/weekly_search.sh
```

### Example 15: Research Dashboard

```bash
# Create a simple research dashboard
cat > research_dashboard.sh << 'EOF'
#!/bin/bash

clear
echo "================================================"
echo "           📊 Research Dashboard                "
echo "================================================"
echo ""

# Show recent searches
echo "Recent Searches:"
echo "---------------"
ls -lt ~/.config/zotcli/ | head -5
echo ""

# Show total papers in library
echo "Library Overview:"
echo "-----------------"
zotcli query "*" | wc -l
echo "total items found"
echo ""

echo "Current Research Focus:"
echo "-----------------------"
cat current_focus.txt
echo ""

echo "Quick Actions:"
echo "  1. Search library"
echo "  2. Add note"
echo "  3. Read paper"
echo "  4. Export citations"
echo ""

read -p "Select action (1-4) or press Enter to exit: " action

case $action in
    1)
        read -p "Enter search query: " query
        zotcli query "$query"
        ;;
    2)
        read -p "Enter paper query: " query
        zotcli add-note "$query"
        ;;
    3)
        read -p "Enter paper query: " query
        zotcli read "$query"
        ;;
    4)
        read -p "Enter export query: " query
        python export_citations.py "$query" --format bib
        ;;
esac
EOF

chmod +x research_dashboard.sh
```

### Example 16: Keyboard Shortcuts & Aliases

```bash
# Add to ~/.bashrc or ~/.zshrc

# Core aliases
alias zq='zotcli query'
alias zn='zotcli add-note'
alias ze='zotcli edit-note'
alias zr='zotcli read'
alias zc='zotcli configure'

# Advanced aliases
alias zsearch='python ~/zotero-cli/scripts/quick_search.py'
alias zexport='python ~/zotero-cli/scripts/export_citations.py'
alias zbatch='~/zotero-cli/scripts/batch_process.sh'

# Composed workflows
alias zweekly='~/weekly_search.sh'
alias zdaily='~/daily_research.sh'
alias zdashboard='~/research_dashboard.sh'

# Usage examples become much simpler:
zq "machine learning"
zn "\"deep learning\""
zsearch "neural networks" --format table
zexport "attention mechanisms" --format bib
```

---

## Advanced Scenarios

### Example 17: Cross-Platform References

```bash
# Export in multiple formats for different tools
QUERY="\"transformers in NLP\""

# BibTeX for LaTeX
python export_citations.py "$QUERY" --format bib > latex_refs.bib

# RIS for EndNote/Mendeley
python export_citations.py "$QUERY" --format ris > endnote_refs.ris

# JSON for programmatic use
python quick_search.py "$QUERY" --format json > data.json

# Markdown for documentation
python quick_search.py "$QUERY" --format markdown > docs_refs.md

# Plain text for quick reference
python export_citations.py "$QUERY" --format txt > quick_refs.txt
```

### Example 18: Building a Knowledge Graph

```bash
# Step-by-step knowledge graph construction

# 1. Start with a core paper
CORE_PAPER="\"attention is all you need\""
zotcli query "$CORE_PAPER"

# 2. Find papers that cited the core paper
# (Note: zotero-cli doesn't directly support citation search,
#  but you can use the ID to explore)
CORE_ID=$(zotcli query "$CORE_PAPER" | grep -oP '\[\K[^\]]+' | head -1)

# 3. Add notes tracking relationships
zotcli add-note "$CORE_PAPER"
# In the note, add: "Cited by: [list of papers]"

# 4. Expand to related topics
python quick_search.py "\"self-attention\"" --format table > related.txt
python quick_search.py "\"transformer encoder\"" --format table >> related.txt

# 5. Create a visual representation
# (Use tools like yEd, Cytoscape, or online graph tools)
```

### Example 19: Systematic Literature Search with PRISMA

```bash
# PRISMA workflow implementation

# Phase 1: Identification
echo "Phase 1: Identification"
echo "======================="
cat > search_strings.txt << 'EOF'
# Search strings based on research question

# P: Population
natural language processing
text analysis

# I: Intervention
transformers
attention mechanisms
pre-trained models

# O: Outcome
performance
accuracy
efficiency

# Search combinations
transformers AND NLP
attention AND language
pre-training AND understanding
EOF

# Execute searches
./batch_process.sh search_strings.txt --output phase1_identification.txt

# Phase 2: Screening
echo "Phase 2: Screening"
echo "=================="
# Filter by title and abstract (manual or programmatic)

# Phase 3: Eligibility
echo "Phase 3: Eligibility"
echo "===================="
# Full-text review based on inclusion criteria

# Document the process
cat > prisma_flow.md << 'EOF'
# PRISMA Flow Diagram

## Identification
- Records identified through database searching: [N]

## Screening
- Records after duplicates removed: [N]
- Records screened: [N]
- Records excluded: [N]
- Full-text articles assessed for eligibility: [N]

## Eligibility
- Studies included in review: [N]
- Studies excluded: [N]

## Included
- Qualitative synthesis: [N]
- Quantitative synthesis: [N]
EOF

# Track counts programmatically
cat > prisma_counter.sh << 'EOF'
#!/bin/bash
echo "Records identified: $(wc -l < phase1_identification.txt)"
echo "Records screened: $(grep -c "^[A-Z]" phase1_identification.txt)"
echo "Studies included: ???"
chmod +x prisma_counter.sh
```

### Example 20: Meta-Analysis Preparation

```bash
# Prepare data for meta-analysis

# 1. Define search protocol
cat > meta_analysis_protocol.txt << 'EOF'
Research Question: Efficacy of transformer models in NLP

Inclusion Criteria:
- Published in peer-reviewed journals
- English language
- 2015-2023
- Comparison with baseline models
- Performance metrics reported

Exclusion Criteria:
- Non-peer-reviewed preprints
- Missing data
- Incomplete methodology
EOF

# 2. Conduct systematic search
TOPIC="\"transformer models\" AND (accuracy OR precision OR recall OR f1)"

# 3. Extract data
python export_citations.py "$TOPIC" --format json > extraction_pool.json

# 4. Create extraction template
cat > extraction_template.csv << 'EOF'
Study ID,Authors,Year,Task,Baseline,Transformer,Improvement,Sample Size,Notes
EOF

# 5. Extract data programmatically
python - << 'PYTHON'
import json
import csv

with open('extraction_pool.json') as f:
    studies = json.load(f)

with open('extraction_template.csv', 'a') as f:
    writer = csv.writer(f)
    for study in studies:
        # Extract or manually enter data fields
        row = [
            study['id'],
            study['authors'],
            "YYYY",  # Manual extraction
            "Task",  # Manual extraction
            "Baseline",
            "Transformer",
            "Improvement",
            0,
            ""
        ]
        writer.writerow(row)
PYTHON

# 6. Perform statistical analysis (using R, Python, etc.)
# Data is now ready for meta-analysis software
```

---

## Quick Reference Cheatsheet

| Action | Command |
|--------|---------|
| Search | `zotcli query "term"` |
| Read | `zotcli read "query"` |
| Add Note | `zotcli add-note "query"` |
| Edit Note | `zotcli edit-note "query"` |
| Configure | `zotcli configure` |
| Quick Search | `python quick_search.py "query" --format table` |
| Export BibTeX | `python export_citations.py "query" --format bib` |
| Batch Process | `./batch_process.sh queries.txt --output results.txt` |

---

## Need More Examples?

Check the main documentation:
- [SKILL.md](SKILL.md) - Complete skill documentation
- [INSTALL.md](INSTALL.md) - Installation guide
- [scripts/README.md](scripts/README.md) - Helper scripts guide
- [https://github.com/jbaiter/zotero-cli](https://github.com/jbaiter/zotero-cli) - Official repository

---

**Happy researching! 🎓📚**

### INSTALL.md

# zotero-cli Installation Guide

Comprehensive installation instructions for zotero-cli, with special considerations for PEP 668-compliant systems.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Method的选择](#method的选择)
3. [Installation by Method](#installation-by-method)
4. [Post-Installation Steps](#post-installation-steps)
5. [Troubleshooting](#troubleshooting)
6. [Uninstallation](#uninstallation)

---

## Prerequisites

### Required Software

- **Python 3.7+** - For running zotero-cli
- **pip** or **pipx** - For package installation
- **Zotero account** - For accessing your library (https://www.zotero.org)

### Optional Software

- **pandoc** - For note format conversion (highly recommended)
- **text editor** - vim, nano, emacs, VS Code, etc.

### Check Your System

Check if Python 3 is installed:
```bash
python3 --version
```

Check if pip is installed:
```bash
pip3 --version
```

Check if pipx is installed:
```bash
pipx --version
```

---

## Method的选择

### What is PEP 668?

[PEP 668](https://peps.python.org/pep-0668/) is a Python Enhancement Proposal that prevents installing Python packages to system directories using pip. This design is intended to:
- Prevent conflict between system packages and Python packages
- Maintain system stability
- Improve package management

### Which Distributions Follow PEP 668?

- **Debian 11+ (Bullseye)**
- **Ubuntu 23.04+**
- **Fedora 34+**
- **Arch Linux**
- **RHEL 9+**
- **Alpine Linux** (edge)

### Recommended Installation Method

| System Type | Recommended Method | Why? |
|-------------|-------------------|------|
| **PEP 668-compliant** | **pipx** | Isolated environments, no system conflicts |
| **Non-PEP 668** | pip or pipx | Either works, pip is simpler |
| **Development** | pip (editable) | For testing and contributing |
| **Container/Docker** | pip (no-user) | Already isolated |

---

## Installation by Method

### Method 1: pipx Installation (Recommended for PEP 668 systems)

pipx installs Python applications in isolated virtual environments, preventing conflicts with system packages.

#### Step 1: Install pipx

**Debian/Ubuntu:**
```bash
sudo apt update
sudo apt install pipx -y
pipx ensurepath
```

**Arch Linux:**
```bash
sudo pacman -S pipx
pipx ensurepath
```

**Fedora:**
```bash
sudo dnf install pipx
pipx ensurepath
```

**RHEL/CentOS:**
```bash
sudo yum install pipx
pipx ensurepath
```

**Using pip (any system):**
```bash
# Using system pip (if allowed)
sudo pip install pipx
# OR using user pip
pip install --user pipx
pipx ensurepath
```

**Note:** After `pipx ensurepath`, you may need to log out and back in, or run:
```bash
export PATH="$HOME/.local/bin:$PATH"
```

#### Step 2: Install zotero-cli

```bash
pipx install zotero-cli
```

#### Step 3: Verify Installation

```bash
zotcli --version
# OR
zotero-cli --version
```

You should see version information without errors.

#### Step 4: Configure zotero-cli

```bash
zotcli configure
```

Follow the prompts to enter your Zotero userID and generate an API key.

### Method 2: pip Installation (Generic)

For systems without PEP 668 restrictions or when using virtual environments.

#### Step 1: Install zotero-cli

**Using user installation (recommended):**
```bash
pip install --user zotero-cli
```

Ensure `~/.local/bin` is in your PATH:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

**Using virtual environment (best practice):**
```bash
python3 -m venv ~/.venvs/zotero-cli
source ~/.venvs/zotero-cli/bin/activate
pip install zotero-cli

# To use zotero-cli later
source ~/.venvs/zotero-cli/bin/activate
zotcli configure
```

**System-wide installation (not recommended on PEP 668 systems):**
```bash
# This will fail on PEP 668-compliant systems
sudo pip install zotero-cli

# To force install (not recommended, potential for system conflicts)
sudo python3 -m pip install --break-system-packages zotero-cli
```

**⚠️ Warning:** Using `--break-system-packages` is dangerous and can damage your system's Python installation. Use pipx or virtual environments instead.

#### Step 2: Verify Installation

```bash
zotcli --version
```

#### Step 3: Configure zotero-cli

```bash
zotcli configure
```

### Method 3: Development Installation

For developers or to test the latest features.

#### Step 1: Clone the Repository

```bash
git clone https://github.com/jbaiter/zotero-cli.git
cd zotero-cli
```

#### Step 2: Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Step 3: Install in Editable Mode

```bash
pip install -e .
```

This installs zotero-cli in "editable" mode, so changes to the code are immediately available.

#### Step 4: Verify Installation

```bash
zotcli --version
```

### Method 4: Install from Git Repository Using pip

Direct installation from GitHub (latest development version):

```bash
# Using pipx (recommended)
pipx install git+git://github.com/jbaiter/zotero-cli.git@master

# Using pip with user installation
pip install --user git+git://github.com/jbaiter/zotero-cli.git@master

# Using virtual environment
python3 -m venv venv
source venv/bin/activate
pip install git+git://github.com/jbaiter/zotero-cli.git@master
```

### Method 5: Using System Package Manager

Some distributions provide zotero-cli in their repositories.

**Alpine Linux:**
```bash
# Check if available first
apk search zotero

# If found
sudo apk add py3-zotero-cli
```

**Arch Linux (AUR):**
```bash
# Clone from AUR (if available)
git clone https://aur.archlinux.org/python-zotero-cli.git
cd python-zotero-cli
makepkg -si
```

**Note:** Always check your distribution's repository first as package names may vary.

---

## Post-Installation Steps

### 1. Configuration

Run the initial configuration:
```bash
zotcli configure
```

This will:
1. Prompt for your Zotero userID
   - Find it at https://www.zotero.org/settings/keys
   - Click "Create new private key"
2. Prompt to generate an API key
3. Set up the configuration file at `~/.config/zotcli/config.ini`

### 2. Set Your Preferred Editor

Set the `VISUAL` environment variable for note editing:

```bash
# For current session
export VISUAL=nano  # or vim, emacs, code, etc.

# For permanent configuration (bash)
echo 'export VISUAL=nano' >> ~/.bashrc
source ~/.bashrc

# For permanent configuration (zsh)
echo 'export VISUAL=nano' >> ~/.zshrc
source ~/.zshrc
```

### 3. Install Pandoc (Optional but Recommended)

For note format conversion:

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install pandoc -y
```

**Arch Linux:**
```bash
sudo pacman -S pandoc
```

**Fedora:**
```bash
sudo dnf install pandoc
```

**macOS:**
```bash
brew install pandoc
```

**Windows:**
Download from https://pandoc.org/installing.html

### 4. Test Installation

Test all basic functions:

```bash
# Test command availability
zotcli --help

# Try your first search (after configuration)
zotcli query "test"
```

### 5. Configure Note Format (Optional)

Edit `~/.config/zotcli/config.ini` to set your preferred format:

```ini
[note_format]
note_format = markdown  # Options: markdown, rst, latex, html, etc.
```

---

## Troubleshooting

### Problem: Permission Denied on pip Installation

**Symptoms:**
```
ERROR: Could not install packages due to an EnvironmentError:
[Errno 13] Permission denied
```

**Cause (PEP 668):**
You're trying to install to system directories on a PEP 668-compliant system.

**Solutions:**

1. **Use pipx (recommended):**
```bash
pipx install zotero-cli
```

2. **Use user installation:**
```bash
pip install --user zotero-cli
```

3. **Use virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install zotero-cli
```

4. **Force system installation (⚠️ dangerous):**
```bash
sudo python3 -m pip install --break-system-packages zotero-cli
```
**Warning:** This is not recommended and can damage your system.

### Problem: Command Not Found After Installation

**Symptoms:**
```
zotcli: command not found
```

**Solutions:**

1. **Ensure pipx PATH is set:**
```bash
pipx ensurepath
source ~/.bashrc  # or ~/.zshrc
```

2. **Add to PATH manually:**
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

3. **Check where it's installed:**
```bash
python3 -m pip show zotero-cli
# Look at "Location:" field
```

### Problem: Authentication Errors

**Symptoms:**
```
Error: Could not authenticate with Zotero API
```

**Solutions:**

1. **Re-run configuration:**
```bash
zotcli configure
```

2. **Verify credentials:**
   - Check userID at https://www.zotero.org/settings/keys
   - Regenerate API key if needed
   - Ensure API key has "Read" and "Write" permissions

3. **Check network connection:**
```bash
ping www.zotero.org
```

### Problem: Python Version Too Old

**Symptoms:**
```
ERROR: Package requires a different Python version
```

**Solutions:**

1. **Check Python version:**
```bash
python3 --version
```

2. **Install Python 3.7+:**

**Debian/Ubuntu:**
```bash
sudo apt update
sudo apt install python3.11 python3-pip
```

**Arch Linux:**
```bash
sudo pacman -S python
```

**Fedora:**
```bash
sudo dnf install python3
```

3. **Use pyenv (advanced):**
```bash
# Install pyenv
curl https://pyenv.run | bash

# Install Python 3.11
pyenv install 3.11

# Set as default
pyenv global 3.11

# Install zotero-cli with this Python
~/.pyenv/versions/3.11/bin/pip install zotero-cli
```

### Problem: pipx Not Available

**Symptoms:**
```
pipx: command not found
```

**Solutions:**

1. **Install pipx with pip:**
```bash
pip install --user pipx
export PATH="$HOME/.local/bin:$PATH"
```

2. **Install via package manager:**
```bash
# Debian/Ubuntu
sudo apt install pipx

# Arch Linux
sudo pacman -S pipx

# Fedora
sudo dnf install pipx
```

### Problem: Virtual Environment Issues

**Symptoms:**
```
ERROR: virtualenv is not installed
```

**Solutions:**

1. **Install venv:**
```bash
# Debian/Ubuntu
sudo apt install python3.11-venv

# Arch Linux
sudo pacman -S python-virtualenv

# Fedora
sudo dnf install python3-virtualenv
```

2. **Use Python's built-in venv:**
```bash
python3 -m venv venv
```

### Problem: Configuration File Not Found

**Symptoms:**
```
ERROR: Configuration file not found
```

**Solutions:**

1. **Create configuration directory:**
```bash
mkdir -p ~/.config/zotcli
```

2. **Re-run configuration:**
```bash
zotcli configure
```

3. **Check configuration location:**
```bash
ls -la ~/.config/zotcli/
```

### Problem: Editor Not Launching

**Symptoms:**
Note editing doesn't open an editor.

**Solutions:**

1. **Set VISUAL environment variable:**
```bash
export VISUAL=nano  # or your preferred editor
```

2. **Make editor available in PATH:**
```bash
which vim nano emacs
```

3. **Test editor manually:**
```bash
vim test.txt  # or nano, emacs, etc.
```

---

## Uninstallation

### Using pipx

```bash
pipx uninstall zotero-cli
```

### Using pip

```bash
pip uninstall zotero-cli
```

### Remove Configuration Files

```bash
# Remove configuration directory
rm -rf ~/.config/zotcli

# Remove virtual environment (if used)
rm -rf ~/.venvs/zotero-cli

# Remove cloned repository (if installed from source)
rm -rf ~/zotero-cli
```

### Remove PATH Entries

Edit your shell configuration and remove the PATH entry you added:

**For .bashrc:**
```bash
nano ~/.bashrc
# Remove the line: export PATH="$HOME/.local/bin:$PATH"
```

**For .zshrc:**
```bash
nano ~/.zshrc
# Remove the line: export PATH="$HOME/.local/bin:$PATH"
```

---

## Platform-Specific Notes

### Debian/Ubuntu

- Follow PEP 668 enforcement (Debian 11+, Ubuntu 23.04+)
- Use pipx for installation
- Install dependencies via apt:

```bash
sudo apt update
sudo apt install python3 python3-pip pipx pandoc
```

### Arch Linux

- pipx is available in official repositories
- AUR packages may be available

```bash
sudo pacman -S python python-pip pipx pandoc
```

### Fedora

- PEP 668 compliant (Fedora 34+)
- Use pipx or dnf

```bash
sudo dnf install python3 python3-pip pipx pandoc
```

### RHEL/CentOS/Rocky Linux

- May need EPEL repositories
- Use pipx or pip with user installation

```bash
sudo yum install python3 python3-pip epel-release
sudo yum install pipx
```

### Alpine Linux

- Use py3-* packages
- Check availability in repositories

```bash
apk add python3 py3-pip py3-pandoc
```

### macOS

- Use Homebrew for pipx and pandoc
- Works with both pip and pipx

```bash
brew install python3 pipx pandoc
```

### Windows

- Use pipx (available via pip)
- Use PowerShell or Git Bash
- Install pandoc from official website

```powershell
# PowerShell
pip install pipx
pipx ensurepath
pipx install zotero-cli
```

---

## Security Best Practices

1. **Don't use `sudo pip install`** - Use pipx or user installation instead
2. **Don't use `--break-system-packages`** - This bypasses system protections
3. **Use virtual environments** - For development projects
4. **Keep packages updated** - Run update commands regularly
5. **Verify API key permissions** - Only grant necessary access
6. **Secure configuration files** - Set appropriate permissions:

```bash
chmod 600 ~/.config/zotcli/config.ini
```

---

## Getting Help

If you encounter issues not covered here:

1. **Check the project README:** https://github.com/jbaiter/zotero-cli
2. **Search existing issues:** https://github.com/jbaiter/zotero-cli/issues
3. **Create a new issue** with detailed information about your problem
4. **Consult the documentation** in SKILL.md for usage information

---

## Summary of Recommendations

| Scenario | Recommended Method |
|----------|-------------------|
| **Most PEP 668 systems** | `pipx install zotero-cli` |
| **Non-PEP 668 systems** | `pip install --user zotero-cli` |
| **Development/Testing** | Editable install with venv |
| **Latest features** | `pipx install git+git://github.com/jbaiter/zotero-cli.git@master` |
| **Minimal footprint** | pipx with auto-upgrade |

---

**Remember:** Always use pipx or virtual environments on PEP 668-compliant systems to avoid conflicts and maintain system stability.

### QUICKSTART.md

# Quick Start Guide

Get started with zotero-cli in just a few minutes!

## 🚀 5-Minute Setup

### Step 1: Install zotero-cli (1 min)

Choose one of these methods:

#### Option A: pipx (Recommended)
```bash
# Debian/Ubuntu
sudo apt update && sudo apt install pipx -y

# Arch Linux
sudo pacman -S pipx

# Fedora/RHEL
sudo dnf install pipx

# Then install zotero-cli
pipx ensurepath
pipx install zotero-cli
```

#### Option B: pip (Simple)
```bash
pip install --user zotero-cli
export PATH="$HOME/.local/bin:$PATH"
```

### Step 2: Configure (30 sec)

```bash
zotcli configure
```

Follow the prompts to:
- Enter your Zotero userID (found at https://www.zotero.org/settings/keys)
- Generate an API key

### Step 3: Verify (30 sec)

```bash
# Run the setup checker
./scripts/setup_and_check.sh

# Test your first search
zotcli query "test"
```

### Step 4: Start Using! (2 min)

```bash
# Search your library
zotcli query "machine learning"

# Add a note to a paper
zotcli add-note "\"deep learning\""

# Read a PDF
zotcli read "\"attention mechanisms\""
```

## 📋 Essential Commands

| Action | Command |
|--------|---------|
| Search | `zotcli query "topic"` |
| Read | `zotcli read "paper"` |
| Add note | `zotcli add-note "paper"` |
| Edit note | `zotcli edit-note "paper"` |
| Configure | `zotcli configure` |

## 🛠️ Helper Scripts

```bash
# Quick search with table output
python scripts/quick_search.py "topic" --format table

# Export citations for LaTeX
python scripts/export_citations.py "topic" --format bib > refs.bib

# Batch process multiple queries
./scripts/batch_process.sh queries.txt --output results.txt

# Setup and verify installation
./scripts/setup_and_check.sh

# Backup your configuration
./scripts/backup_restore.sh backup

# Check for updates
./scripts/update_check.sh check
```

## 💡 Daily Workflow

### Morning Routine

```bash
# 1. Check for updates
./scripts/update_check.sh check

# 2. Quick scan of recent papers
python scripts/quick_search.py "\"recent publications\"" --format table

# 3. Add notes to interesting papers
zotcli add-note "\"interesting paper title\""
```

### Research Session

```bash
# 1. Define your research topic
TOPIC="transformers in NLP"

# 2. Search and export references
python scripts/export_citations.py "$TOPIC" --format bib > refs.bib

# 3. Add notes to key papers
zotcli add-note "\"attention is all you need\""
zotcli add-note "\"BERT: pre-training\""

# 4. Read PDFs for detailed review
zotcli read "\"transformer mechanisms\""
```

### Weekly Maintenance

```bash
# 1. Backup your configuration
./scripts/backup_restore.sh backup

# 2. Clean old backups
./scripts/backup_restore.sh clean

# 3. Update if needed
./scripts/update_check.sh update
```

## 🎯 Common Tasks

### Task 1: Literature Review

```bash
# Find seminal papers
python scripts/quick_search.py "\"your topic\" survey" --format table

# Export to BibTeX
python scripts/export_citations.py "\"your topic\"" --format bib > review_refs.bib

# Add notes to key publications
zotcli add-note "\"seminal paper\""
zotcli add-note "\"another key paper\""
```

### Task 2: Academic Writing

```bash
# Export all references for a paper
python scripts/export_citations.py "\"paper topic\"" --format bib > references.bib

# Create a LaTeX template
cat > your_paper.tex << 'EOF'
\documentclass{article}
\usepackage[utf8]{inputenc}

\begin{document}

\title{Your Paper Title}
\author{Your Name}
\date{\today}

\maketitle

\section{Introduction}
As discussed in \cite{key_paper}, etc.

\bibliographystyle{plain}
\bibliography{references}

\end{document}
EOF

# Compile
pdflatex your_paper.tex
bibtex your_paper
pdflatex your_paper.tex
pdflatex your_paper.tex
```

### Task 3: Quick Reference Sheet

```bash
# Create a queries file
cat > my_queries.txt << EOF
topic 1
topic 2
topic 3
EOF

# Batch process
./scripts/batch_process.sh my_queries.txt --output reference_sheet.txt

# Format nicely
less reference_sheet.txt
```

## 📚 Next Steps

1. **Read the documentation:**
   - [SKILL.md](SKILL.md) - Complete capabilities and features
   - [INSTALL.md](INSTALL.md) - Detailed installation guide
   - [EXAMPLES.md](EXAMPLES.md) - 20+ usage examples

2. **Explore helper scripts:**
   - [scripts/README.md](scripts/README.md) - All scripts documented

3. **Set up automation:**
   - Add to cron for regular updates
   - Create aliases for common commands
   - Set up weekly backups

## 🔧 Configuration

### Set Your Default Editor

```bash
# Add to ~/.bashrc or ~/.zshrc
export VISUAL=nano  # or vim, emacs, code, etc.
```

### Create Aliases

```bash
# Add to ~/.bashrc or ~/.zshrc
alias zq='zotcli query'
alias zn='zotcli add-note'
alias ze='zotcli edit-note'
alias zr='zotcli read'
alias zc='zotcli configure'
```

### Set Up PATH for pipx

```bash
# Add to ~/.bashrc or ~/.zshrc
export PATH="$HOME/.local/bin:$PATH"
```

## 🔍 Troubleshooting

### Problem: "command not found"
```bash
# Ensure PATH includes pipx location
export PATH="$HOME/.local/bin:$PATH"
# Log out and back in for permanent changes
```

### Problem: "permission denied"
```bash
# Install pipx properly
sudo apt install pipx  # or equivalent for your distro
```

### Problem: "API key error"
```bash
# Reconfigure
zotcli configure
```

### Problem: "editor not found"
```bash
# Set VISUAL environment variable
export VISUAL=nano
```

## 📖 Learn More

- **Full documentation:** See other markdown files in this skill
- **GitHub repository:** https://github.com/jbaiter/zotero-cli
- **Zotero support:** https://www.zotero.org/support/

---

**Happy researching! 📚🎓**

Need help? Check the complete documentation in this skill directory.

### README.md

# Zotero CLI Skill for OpenClaw

Command-line interface for Zotero - search your Zotero library, add/edit notes, read attachments, and manage bibliographic references from the terminal.

## 📦 What's Included

### Core Documentation
- **[SKILL.md](SKILL.md)** - Complete skill documentation with capabilities, workflows, and API reference
- **[INSTALL.md](INSTALL.md)** - Comprehensive installation guide with PEP 668/pi px support
- **[EXAMPLES.md](EXAMPLES.md)** - Practical usage examples for common research workflows

### Helper Scripts
- **[quick_search.py](scripts/quick_search.py)** - Search with formatted output (console, table, JSON, Markdown)
- **[export_citations.py](scripts/export_citations.py)** - Export citations in BibTeX, RIS, or plain text
- **[batch_process.sh](scripts/batch_process.sh)** - Process multiple queries from a file

### Metadata
- **[_meta.json](_meta.json)** - Skill version and ownership information
- **[.clawhub/origin.json](.clawhub/origin.json)** - Source repository information

## 🚀 Quick Start

### 1. Installation

#### Using pipx (Recommended for PEP 668-compliant systems)
```bash
sudo apt install pipx
pipx ensurepath
pipx install zotero-cli
```

#### Using pip (Generic)
```bash
pip install --user zotero-cli
```

### 2. Configuration
```bash
zotcli configure
```

### 3. Basic Usage
```bash
# Search your library
zotcli query "machine learning"

# Add a note
zotcli add-note "\"deep learning\""

# Read a paper
zotcli read "\"attention mechanisms\""
```

## 🎯 Key Features

### Core Capabilities
- Search your entire Zotero library using SQLite FTS3 syntax
- Add and edit notes on any item
- Read attachments directly with your preferred applications
- Edit notes in your favorite text editor with Markdown support
- Manage citations and bibliographic data without leaving the terminal

### PEP 668 Support
Designed for modern Linux distributions that follow PEP 668 (Debian 11+, Ubuntu 23.04+, Fedora 34+, etc.)

- **pipx integration** for isolated installations
- User-installation alternatives
- Comprehensive troubleshooting for permission errors
- Virtual environment support

### Helper Scripts
Format search results and export citations for different workflows:

```bash
# Quick search with table output
python quick_search.py "neural networks" --format table

# Export to BibTeX for LaTeX
python export_citations.py "attention mechanisms" --format bib > refs.bib

# Batch process multiple queries
./batch_process.sh queries.txt --output results.txt
```

## 📚 Documentation Structure

### Main Documentation
- **SKILL.md** - Complete guide with:
  - Capabilities and features
  - Installation options
  - Quick start guide
  - Core commands
  - Workflow examples
  - Tips and troubleshootings

### Installation Guide
- **INSTALL.md** - Detailed instructions for:
  - All installation methods (pipx, pip, virtual env)
  - Platform-specific notes (Debian, Ubuntu, Arch, Fedora, etc.)
  - PEP 668 compliance considerations
  - Troubleshooting common issues
  - Security best practices

### Usage Examples
- **EXAMPLES.md** - Real-world scenarios:
  - Basic usage patterns
  - Literature review workflows
  - Daily research routines
  - Academic writing integration
  - Collaboration and sharing
  - Automation and productivity
  - Advanced use cases

### Scripts Documentation
- **scripts/README.md** - Helper scripts guide:
  - Quick search with multiple formats
  - Citation export in various formats
  - Batch processing workflows
  - Integration examples

## 🔧 Workflows

### Literature Review
1. Search for papers on your topic
2. Add notes to key publications
3. Export citations for your paper
4. Read PDFs for detailed review

### Academic Writing
1. Research and collect references
2. Export to BibTeX for LaTeX
3. Integrate with Pandoc for Markdown
4. Automatically manage citations

### Daily Research
1. Quick morning scan of recent papers
2. Add notes to relevant publications
3. Export and organize findings
4. Build your knowledge base

## 🌟 Highlights

### PEP 668 Compatibility
- Primary recommendation: `pipx install zotero-cli`
- Alternative: `pip install --user zotero-cli`
- Virtual environment support
- Platform-specific instructions

### Multiple Output Formats
- Console output for quick browsing
- Table format for structured view
- JSON for programmatic processing
- Markdown for documentation

### Citation Management
- BibTeX for LaTeX
- RIS for EndNote/Mendeley
- Plain text for quick reference
- Batch export capabilities

### Productivity Features
- Batch processing
- Quick search scripts
- Keyboard shortcuts (with aliases)
- Weekly/monthly automated searches
- Custom workflows

## 💡 Common Use Cases

1. **Literature Review** - Comprehensive search and note-taking
2. **Academic Writing** - Citation management and export
3. **Daily Research** - Quick paper scanning and reading
4. **Collaboration** - Sharing queries and bibliographies
5. **Automation** - Regular searches and bibliography updates

## 🔗 Integration

Combine with other OpenClaw skills:
- **literature-review** - For multi-database literature searches
- **pubmed-edirect** - For PubMed database integration
- **tavily-search** - For web searches and general research

## 📖 Resources

- **GitHub Repository**: https://github.com/jbaiter/zotero-cli
- **Zotero Documentation**: https://www.zotero.org/support/
- **BibTeX Guide**: https://www.latex-project.org/help/documentation/btxdoc.pdf

## 🤝 Contributing

This skill follows the OpenClaw format and structure. Contributions, bug reports, and feature requests are welcome at the original zotero-cli repository.

## 📄 License

This skill documentation is provided as-is to help users of zotero-cli. The underlying software follows its own license.

---

**Happy researching! 📚🎓**

### SKILL_SUMMARY.md

# OpenClaw Skill: zotero-cli - Complete Summary

## 📦 Skill Overview

This is a complete OpenClaw skill for **zotero-cli**, a command-line interface for Zotero reference manager. The skill includes comprehensive documentation, installation guides, usage examples, and automated helper scripts, with special consideration for **PEP 668-compliant systems** (Debian 11+, Ubuntu 23.04+, Fedora 34+, etc.).

---

## 🎯 Key Features

### 1. PEP 668 Compliance ✨

The skill is designed for modern Linux distributions that follow PEP 668 (which prevents system-wide pip installations):

- **Primary recommendation:** pipx for isolated installations
- **Alternatives:** user installation with `--user`, virtual environments
- **Platform-specific instructions:** Debian/Ubuntu, Arch, Fedora, RHEL, Alpine, macOS, Windows
- **Comprehensive troubleshooting:** Permission errors, dependency conflicts, system protections

### 2. Complete Documentation

- **SKILL.md** (360+ lines): Comprehensive skill documentation
- **INSTALL.md** (460+ lines): Detailed installation guide with all methods
- **EXAMPLES.md** (560+ lines): 20+ practical usage examples
- **QUICKSTART.md** (200+ lines): 5-minute quick start guide
- **README.md** (170+ lines): Project overview and summary

### 3. Helper Scripts Suite (6 scripts)

| Script | Purpose | Features | Lines |
|--------|---------|----------|-------|
| `quick_search.py` | Formatted search | Table/JSON/Markdown output, results limiting | ~150 |
| `export_citations.py` | Citation export | BibTeX/RIS/Text formats, auto key generation | ~120 |
| `batch_process.sh` | Batch queries | Multiple queries, progress tracking, file output | ~95 |
| `setup_and_check.sh` | Setup & verify | Auto-install, config guidance, testing | ~310 |
| `backup_restore.sh` | Backup/restore | Full backup, version management, cleanup | ~310 |
| `update_check.sh` | Update manager | Version checking, auto-update, changelog | ~320 |

**Total:** ~1,305 lines of script code

### 4. Multiple Output Formats

- **Search results:** Console, Table, JSON, Markdown
- **Citations:** BibTeX (LaTeX), RIS (EndNote/Mendeley), Plain text
- **Data export:** Structured for programmatic processing

### 5. Comprehensive Troubleshooting

- Installation issues (permissions, versions, dependencies)
- Configuration problems (API keys, userID, file permissions)
- Platform-specific solutions (Debian, Ubuntu, Arch, Fedora, etc.)
- Common errors and their fixes

### 6. Security Best Practices

- pipx for isolated environments
- Proper file permissions for configuration
- Secure API key handling
- Warning against `--break-system-packages`

---

## 📚 File Structure

```
skills/zotero-cli/
├── _meta.json                      # Skill metadata (version, ownership)
├── .clawhub/
│   └── origin.json                 # Source repository information
│
├── SKILL.md                        # Main skill documentation (360+ lines)
├── INSTALL.md                      # Installation guide (460+ lines)
├── EXAMPLES.md                     # Usage examples (560+ lines)
├── QUICKSTART.md                   # Quick start guide (200+ lines)
├── README.md                       # Project overview (170+ lines)
│
└── scripts/
    ├── README.md                   # Scripts documentation (370+ lines)
    ├── quick_search.py             # Formatted search output
    ├── export_citations.py         # Citation export
    ├── batch_process.sh            # Batch query processing
    ├── setup_and_check.sh          # Setup and verification ⭐ NEW
    ├── backup_restore.sh           # Backup and restore ⭐ NEW
    └── update_check.sh             # Update management ⭐ NEW
```

**Total Size:** ~156KB with 4,600+ lines of code and documentation

---

## 🚀 Installation Quick Reference

### For PEP 668-Compliant Systems (Recommended)

```bash
# Install pipx
sudo apt install pipx  # Debian/Ubuntu
sudo pacman -S pipx      # Arch
sudo dnf install pipx    # Fedora

# Configure pipx
pipx ensurepath
export PATH="$HOME/.local/bin:$PATH"

# Install zotero-cli
pipx install zotero-cli

# Verify
./scripts/setup_and_check.sh
```

### For Generic Systems

```bash
# User installation
pip install --user zotero-cli
export PATH="$HOME/.local/bin:$PATH"

# Or use virtual environment
python3 -m venv ~/.venvs/zotero-cli
source ~/.venvs/zotero-cli/bin/activate
pip install zotero-cli
```

---

## 💡 Usage Examples

### Basic Commands

```bash
zotcli query "machine learning"
zotcli add-note "\"deep learning\""
zotcli read "\"attention mechanisms\""
zotcli edit-note "\"transformers\""
```

### Helper Scripts

```bash
# Formatted search
python scripts/quick_search.py "topic" --format table

# Export citations
python scripts/export_citations.py "topic" --format bib > refs.bib

# Batch processing
./scripts/batch_process.sh queries.txt --output results.txt

# Setup and verify
./scripts/setup_and_check.sh

# Backup configuration
./scripts/batch_restore.sh backup

# Check for updates
./scripts/update_check.sh check
```

---

## 🔧 Script Capabilities

### 1. quick_search.py
- Multiple output formats
- Result limiting
- Easy copy-paste for different use cases
- Programmatic JSON output

### 2. export_citations.py
- BibTeX for LaTeX integration
- RIS for EndNote/Mendeley
- Plain text for quick reference
- Automatic BibTeX key generation

### 3. batch_process.sh
- Process multiple queries from file
- Save results to file
- Progress tracking
- Support for comments

### 4. setup_and_check.sh ⭐
- Automatic installation
- Prerequisites checking
- Configuration guidance
- Functionality testing
- Next steps guidance

### 5. backup_restore.sh ⭐
- Full configuration backup
- Library data export
- Custom content preservation
- Version management
- Automatic cleanup

### 6. update_check.sh ⭐
- Version checking (PyPI + GitHub)
- Automatic updates
- Installation assistance
- Changelog access

---

## 📖 Documentation Highlights

### SKILL.md - Complete Skill Documentation
- Core features and capabilities
- Installation options (pip, pipx, virtual env)
- Configuration guide
- Workflows and examples
- Integration with LaTeX/Pandoc
- Troubleshooting
- Security considerations

### INSTALL.md - Comprehensive Installation Guide
- All installation methods
- Platform-specific instructions
- PEP 668 compliance details
- Post-configuration steps
- Troubleshooting common issues
- Security best practices
- Uninstallation instructions

### EXAMPLES.md - Real-World Scenarios
- Basic usage examples
- Literature review workflow
- Daily research routine
- Academic writing integration
- Collaboration and sharing
- Automation and productivity
- Advanced scenarios (systematic review, meta-analysis)

### QUICKSTART.md - 5-Minute Setup
- Step-by-step setup
- Essential commands
- Helper scripts overview
- Daily workflows
- Common tasks
- Quick troubleshooting

### scripts/README.md - Complete Scripts Guide
- Detailed script documentation
- Usage examples for each script
- Tips and tricks
- Troubleshooting
- Quick reference table

---

## 🎓 Supported Use Cases

### 1. Literature Review
- Comprehensive search and organization
- Note-taking and annotation
- Citation management
- Export for writing

### 2. Academic Writing
- LaTeX bibliography integration
- Markdown/Pandoc workflows
- Automated citation management
- Reference tracking

### 3. Daily Research
- Morning paper scanning
- Quick reference lookups
- Note-taking during reading
- Knowledge base building

### 4. Collaboration
- Sharing query files
- Exchange bibliographies
- Team research workflows
- Version-controlled queries

### 5. Automation
- Weekly/monthly updates
- Automated backups
- Regular literature scans
- Citation batch exports

---

## 🔒 Security & Best Practices

1. **Installation**
   - ✅ Use pipx for isolated environments
   - ✅ Avoid `sudo pip install`
   - ✅ Use virtual environments when appropriate
   - ❌ Never use `--break-system-packages`

2. **Configuration**
   - ✅ Secure permissions: `chmod 600 ~/.config/zotcli/config.ini`
   - ✅ Keep API keys private
   - ✅ Use environment variables for sensitive data

3. **Maintenance**
   - ✅ Regular backups
   - ✅ Keep software updated
   - ✅ Review access permissions
   - ✅ Monitor for security updates

---

## 🔗 Integration

### Compatible with Other OpenClaw Skills

- **literature-review** - Multi-source database searches
- **pubmed-edirect** - PubMed database integration
- **tavily-search** - Web searches and general research

### External Tools

- **LaTeX** - Academic writing
- **Pandoc** - Document conversion
- **EndNote/Mendeley** - Reference management (RIS format)
- **Vim/Emacs/Nano/VS Code** - Note editing

---

## 📊 Statistics

| Metric | Count |
|--------|-------|
| Documentation files | 6 |
| Script files | 6 |
| Total lines of code | ~1,305 |
| Total lines of documentation | ~3,900 |
| Total files | 14 |
| Total size | ~156KB |
| Platforms covered | 8+ |
| Installation methods | 5 |
| Output formats | 4 |
| Citation formats | 3 |

---

## 🎯 Key Strengths

1. **PEP 668 Compliance** - Designed for modern Linux distributions
2. **Complete Documentation** - Every aspect thoroughly documented
3. **Practical Scripts** - 6 useful helper scripts for automation
4. **Multiple Installation Methods** - Flexible for all scenarios
5. **Comprehensive Troubleshooting** - Solutions for common issues
6. **Security-Focused** - Best practices and secure defaults
7. **Platform-Specific** - Instructions for major distributions
8. **Integration-Ready** - Works with LaTeX, Pandoc, and other tools

---

## 📝 Version Information

- **Skill Version:** 1.0.0
- **zotero-cli Version:** Latest from PyPI/GitHub
- **OpenClaw Format:** Compliant with skill specification
- **Python Required:** 3.7+
- **Dependencies:** zotero-cli, optionally pandoc

---

## 🚀 Getting Started

1. **Quick install:**
   ```bash
   pipx install zotero-cli
   ```

2. **Configure:**
   ```bash
   zotcli configure
   ```

3. **Verify:**
   ```bash
   ./scripts/setup_and_check.sh
   ```

4. **Start using:**
   ```bash
   zotcli query "your topic"
   ```

For detailed instructions, see [QUICKSTART.md](QUICKSTART.md).

---

## 📚 Additional Resources

- **Official Repository:** https://github.com/jbaiter/zotero-cli
- **Zotero Documentation:** https://www.zotero.org/support/
- **Python PEP 668:** https://peps.python.org/pep-0668/
- **OpenClaw Documentation:** See AGENTS.md and TOOLS.md

---

## ✨ Summary

This is a **production-ready** OpenClaw skill for zotero-cli that:

- ✅ Fully supports PEP 668-compliant systems with pipx
- ✅ Includes 6 comprehensive helper scripts
- ✅ Provides 4,600+ lines of documentation
- ✅ Covers 8+ platforms with specific instructions
- ✅ Includes 20+ practical usage examples
- ✅ Offers multiple installation methods
- ✅ Provides automated setup, backup, and update tools
- ✅ Integrates with LaTeX, Pandoc, and other research tools

**Ready for immediate use in research environments!** 🎉

---

*Created for OpenClaw platform following skill format specifications*

### scripts/README.md

# zotero-cli Helper Scripts

This directory contains a collection of helper scripts to enhance and automate your zotero-cli experience.

## 📋 Available Scripts

### 1. `quick_search.py`

Quick search with formatted output for different use cases.

**Features:**
- Multiple output formats (console, table, JSON, Markdown)
- Easy copy-paste for different purposes
- Structured output for programmatic use
- Limit results for quick views

**Usage:**
```bash
python quick_search.py <query> [--limit N] [--format {console,table,json,markdown}]
```

**Examples:**

Search and display in table format:
```bash
python quick_search.py "machine learning" --format table
```

Export as JSON for further processing:
```bash
python quick_search.py "\"deep learning\"" --format json > results.json
```

Limit results and display in console:
```bash
python quick_search.py "neural networks" --limit 5 --format console
```

Generate Markdown table for documentation:
```bash
python quick_search.py "attention mechanism" --format markdown > refs.md
```

---

### 2. `export_citations.py`

Export your search results in citation formats for academic writing.

**Features:**
- BibTeX format (for LaTeX)
- RIS format (for EndNote, Mendeley, Zotero)
- Plain text format (for general use)
- Automatic BibTeX key generation

**Usage:**
```bash
python export_citations.py <query> --format {bib,ris,txt}
```

**Examples:**

Export to BibTeX for LaTeX:
```bash
python export_citations.py "machine learning" --format bib > references.bib
```

Then use in your LaTeX document:
```latex
\bibliographystyle{plain}
\bibliography{references}
```

Export to RIS for import to other reference managers:
```bash
python export_citations.py "\"deep learning\"" --format ris > import.ris
```

Export plain text for quick reference:
```bash
python export_citations.py "neural networks" --format txt > refs.txt
```

---

### 3. `batch_process.sh`

Process multiple queries in batch mode.

**Features:**
- Process queries from a text file
- Save results to a file
- Progress tracking with counters
- Support for comments in query files
- Error handling and validation

**Usage:**
```bash
./batch_process.sh <queries_file> [--output <output_file>]
```

**Examples:**

Create a queries file (`queries.txt`):
```text
machine learning
deep learning
neural networks
attention mechanisms
# This is a comment, will be ignored
transformers in NLP
```

Process all queries and display on screen:
```bash
./batch_process.sh queries.txt
```

Process and save to file:
```bash
./batch_process.sh queries.txt --output results.txt
```

Make the script executable:
```bash
chmod +x batch_process.sh
```

---

### 4. `setup_and_check.sh` ⭐ NEW

Quick setup and verification script for zotero-cli. This script helps you get started quickly and verifies your installation.

**Features:**
- **Automatic installation** - Install zotero-cli with recommended method
-**Prerequisites checking** - Verify Python, pip, pipx are installed
- **Configuration guidance** - Step-by-step configuration assistance
- **Functionality testing** - Test basic zotero-cli operations
- **Setup verification** - Ensure everything is working correctly

**Usage:**
```bash
./setup_and_check.sh
```

**What it does:**

1. **Check System Prerequisites**
   - Python 3.7+ installation
   - pip and pipx availability
   - System compatibility

2. **Check zotero-cli Installation**
   - Verify zotero-cli is installed
   - Show version and location
   - Identify installation method

3. **Check Configuration**
   - Verify configuration file exists
   - Check file permissions
   - Offer to run configuration if needed

4. **Check Optional Tools**
   - Pandoc for note format conversion
   - Other useful tools

5. **Test Basic Functionality**
   - Run test query
   - Verify API connectivity
   - Confirm setup success

6. **Show Next Steps**
   - Provide getting started commands
   - Link to relevant documentation

**Interactive Mode:**

The script is interactive and will guide you through the setup process:

```bash
./setup_and_check.sh
```

It will:
- Check your system
- Detect if zotero-cli is installed
- Offer to install if not found
- Guide you through configuration
- Provide helpful next steps

**Use Cases:**

- New users getting started
- Verifying a new installation
- Troubleshooting configuration issues
- Automated setup in scripts

---

### 5. `backup_restore.sh` ⭐ NEW

Backup and restore utility for zotero-cli configuration and data.

**Features:**
- **Full backup** - Configuration, library data, custom content
- **Backup management** - List, clean, and organize backups
- **Restore capability** - Restore from any backup date
- **Automatic cleanup** - Remove old backups (>30 days)
- **Secure permissions** - Proper file permissions for sensitive data

**Usage:**

```bash
# Run a full backup
./backup_restore.sh backup

# List available backups
./backup_restore.sh list

# Restore from a specific backup
./backup_restore.sh restore --date 20240109_100000

# Clean old backups
./backup_restore.sh clean
```

**What Gets Backed Up:**

1. **Configuration File**
   - `~/.config/zotcli/config.ini`
   - Your Zotero userID and API key
   - Custom settings

2. **Library Data**
   - List of all items in your library
   - Query results for reference

3. **Custom Content**
   - Custom scripts
   - Query files
   - Other user-generated content

**Backup Location:**

By default, backups are stored in:
```
~/.zotero-cli-backups/
```

**Backup Naming Convention:**

```
config_YYYYMMDD_HHMMSS.ini
library_list_YYYYMMDD_HHMMSS.txt
queries_YYYYMMDD_HHMMSS.txt
```

**Example Workflow:**

```bash
# Before making major changes, backup first
./backup_restore.sh backup

# After a few months, clean old backups
./backup_restore.sh clean

# List what you have
./backup_restore.sh list

# If needed, restore from a specific date
./backup_restore.sh restore --date 20240109_100000
```

**Restoration Notes:**

- Configuration is fully restored
- Library data is reference-only (notes need to be managed via Zotero)
- Custom scripts and queries are fully restored
- Previous config is backed up before restoration

**Use Cases:**

- Regular backups for safety
- Before upgrading zotero-cli
- Before making config changes
- Moving to a new system
- Disaster recovery

---

### 6. `update_check.sh` ⭐ NEW

Update check and management utility for keeping zotero-cli up to date.

**Features:**
- **Version checking** - Compare current version to PyPI and GitHub
- **Easy updates** - Update with a single command
- **Multiple sources** - Check both PyPI and GitHub releases
- **Installation help** - Install latest version if not installed
- **Changelog access** - Quick access to release notes

**Usage:**

```bash
# Check for updates
./update_check.sh check

# Update to latest version
./update_check.sh update

# View changelog on GitHub
./update_check.sh changelog

# Install latest version
./update_check.sh install
```

**Version Checking:**

The script checks multiple sources:

1. **Current Version** - Your installed version
2. **PyPI** - Official Python Package Index
3. **GitHub** - Latest GitHub releases

**Status Messages:**

- ✅ **"You are running the latest version!"** - No update needed
- ⚠️ **"A new version is available!"** - Update recommended
- ⚠️ **"You are running a newer version"** - You have a dev version
- ⚠️ **"zotero-cli is not installed"** - Need to install first

**Update Methods:**

The script automatically detects your installation method:

```bash
# If installed with pipx
pipx upgrade zotero-cli

# If installed with --user
pip install --upgrade --user zotero-cli
```

**Example Workflow:**

```bash
# Regular update check (add to cron)
./update_check.sh check

# If update is available, update it
./update_check.sh update

# See what's new
./update_check.sh changelog
```

**Automated Updates:**

Add to your crontab for regular checks:

```cron
# Check for updates weekly on Sunday at 9 AM
0 9 * * 0 /path/to/update_check.sh check
```

**Use Cases:**

- Regular maintenance
- Security updates
- New feature availability
- Bug fixes
- Automated updates via cron

---

## 🚀 Quick Start

### First-Time Setup

```bash
# 1. Verify and setup zotero-cli
./setup_and_check.sh

# 2. Create your first backup (for safety)
./backup_restore.sh backup

# 3. Check for updates
./update_check.sh check
```

### Daily Usage

```bash
# Quick search
python quick_search.py "machine learning" --format table

# Export citations
python export_citations.py "topic" --format bib > refs.bib

# Batch research
./batch_process.sh queries.txt --output results.txt
```

### Maintenance

```bash
# Regular backup
./backup_restore.sh backup

# Clean old backups
./backup_restore.sh clean

# Check for updates
./update_check.sh check

# Update if needed
./update_check.sh update
```

---

## 💡 Tips and Tricks

### 1. Create Shortcuts

Add these aliases to your `.bashrc` or `.zshrc`:

```bash
# Quick search alias
alias zotsearch='python ~/zotero-cli/scripts/quick_search.py'

# Export citations alias
alias zotexport='python ~/zotero-cli/scripts/export_citations.py'

# Batch process alias
alias zotbatch='~/zotero-cli/scripts/batch_process.sh'

# Setup alias
alias zotsetup='~/zotero-cli/scripts/setup_and_check.sh'

# Backup alias
alias zotbackup='~/zotero-cli/scripts/backup_restore.sh backup'

# Update alias
alias zotupdate='~/zotero-cli/scripts/update_check.sh update'
```

### 2. Make Scripts Executable

```bash
chmod +x *.sh *.py
```

### 3. Add Scripts to PATH

For easier access, add scripts directory to PATH:

```bash
echo 'export PATH="$HOME/zotero-cli/scripts:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Then use without full path:
```bash
setup_and_check.sh
backup_restore.sh backup
```

### 4. Integration with Cron

Automate regular tasks:

```cron
# Weekly backup
0 9 * * 0 /path/to/backup_restore.sh backup

# Weekly update check
0 10 * * 0 /path/to/update_check.sh check

# Monthly cleanup
0 0 1 * * /path/to/backup_restore.sh clean
```

### 5. Create Research Templates

Create reusable template files:

```bash
# Create a template query file
cat > research_template.txt << 'EOF'
# Research queries template
# Replace TOPIC with your actual research topic

TOPIC
"TOPIC survey"
"TOPIC review"
"TOPIC tutorial"
EOF

# Use with sed to create specific queries
sed 's/TOPIC/machine learning/g' research_template.txt > ml_queries.txt
./batch_process.sh ml_queries.txt --output ml_results.txt
```

---

## 🔧 Troubleshooting

### Script Not Executable

```bash
chmod +x script_name.sh
chmod +x script_name.py
```

### Python Module Not Found

Ensure you're using the correct Python:

```bash
which python3
export PATH="/path/to/python/bin:$PATH"
```

### zotcli Command Not Found

Ensure zotero-cli is installed and in your PATH:

```bash
pipx ensurepath
# Log out and back in, or:
export PATH="$HOME/.local/bin:$PATH"
```

### Permission Denied on Scripts

```bash
chmod 755 script_name.sh
```

### Backup/Restore Issues

- Ensure you have write permissions to `~/.zotero-cli-backups`
- Check if backup directory exists
- Verify date format (YYYYMMDD_HHMMSS)

### Update Issues

- Use the installation method that matches your current setup
- Check internet connectivity
- Verify pip/pipx is available
- Try update as root if permission errors occur (not recommended)

---

## 📚 Documentation Index

For more information, see:

- **[SKILL.md](./SKILL.md)** - Complete skill documentation
- **[INSTALL.md](./INSTALL.md)** - Installation guide
- **[EXAMPLES.md](./EXAMPLES.md)** - Usage examples
- **[README.md](./README.md)** - Project overview

---

## 🤝 Contributing

If you have ideas for new scripts or improvements:

1. Test thoroughly before submitting
2. Add documentation
3. Include usage examples
4. Follow existing code style
5. Make scripts executable

---

## 📄 License

These scripts are provided as-is for helping users of zotero-cli. They follow the same license as zotero-cli.

---

## 🔗 External Resources

- [zotero-cli GitHub](https://github.com/jbaiter/zotero-cli)
- [Zotero Documentation](https://www.zotero.org/support/)
- [BibTeX Guide](https://www.latex-project.org/help/documentation/btxdoc.pdf)
- [Pandoc Manual](https://pandoc.org/MANUAL.html)
- [Python Packaging](https://packaging.python.org/)

---

## 📖 Quick Reference

| Script | Purpose | Common Command |
|--------|---------|----------------|
| `quick_search.py` | Search with formatted output | `python quick_search.py "query" --format table` |
| `export_citations.py` | Export citations | `python export_citations.py "query" --format bib` |
| `batch_process.sh` | Process multiple queries | `./batch_process.sh queries.txt --output results.txt` |
| `setup_and_check.sh` | Setup and verify | `./setup_and_check.sh` |
| `backup_restore.sh` | Backup and restore | `./backup_restore.sh backup` |
| `update_check.sh` | Check for updates | `./update_check.sh check` |

---

**Happy researching! 📚🎓**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "killgfat",
  "slug": "zotero-cli",
  "displayName": "Zotero Cli",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770606795137,
    "commit": "https://github.com/openclaw/skills/commit/d38579c122c7e525f8c8d75722407b1b58d02afe"
  },
  "history": []
}
```

### scripts/backup_restore.sh

```shell
#!/usr/bin/env bash
#
# Backup and restore script for zotero-cli configuration and notes
#

set -euo pipefail

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default values
BACKUP_DIR="$HOME/.zotero-cli-backups"
CONFIG_FILE="$HOME/.config/zotcli/config.ini"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Print header
print_header() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}  Zotero-CLI Backup & Restore       ${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""
}

# Print section
print_section() {
    echo -e "${GREEN}▶ $1${NC}"
    echo ""
}

# Print success
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

# Print warning
print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Print error
print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Check prerequisites
check_prerequisites() {
    print_section "Checking Prerequisites"

    # Check if config exists
    if [ ! -f "$CONFIG_FILE" ]; then
        print_error "Configuration file not found: $CONFIG_FILE"
        echo "Please run 'zotcli configure' first."
        return 1
    else
        print_success "Configuration file found"
    fi

    # Create backup directory
    if [ ! -d "$BACKUP_DIR" ]; then
        echo "Creating backup directory: $BACKUP_DIR"
        mkdir -p "$BACKUP_DIR"
        print_success "Backup directory created"
    else
        print_success "Backup directory exists"
    fi
    echo ""
}

# Backup configuration
backup_config() {
    print_section "Backing Up Configuration"

    backup_file="$BACKUP_DIR/config_$TIMESTAMP.ini"
    
    if [ -f "$CONFIG_FILE" ]; then
        cp "$CONFIG_FILE" "$backup_file"
        print_success "Configuration backed up to: $backup_file"
        
        # Compress old backups (keep last 5 uncompressed)
        cd "$BACKUP_DIR"
        ls -t config_*.ini 2>/dev/null | tail -n +6 | xargs -r gzip
        print_success "Old backups compressed"
        
        # List current backups
        echo ""
        echo "Current backups:"
        ls -lh "$BACKUP_DIR"/config_*.ini 2>/dev/null || ls -lh "$BACKUP_DIR"/config_*.ini.gz 2>/dev/null
    else
        print_error "No configuration file to backup"
    fi
    echo ""
}

# Backup notes and library data
backup_library_data() {
    print_section "Backing Up Library Data"

    # Get current item count
    echo "Attempting to retrieve library data..."
    
    # Create a backup file with all items
    backup_file="$BACKUP_DIR/library_$TIMESTAMP.json"
    
    # Try to query the library (this requires zotcli to be configured)
    if command -v zotcli &> /dev/null; then
        print_success "zotcli found, attempting to export library..."
        
        # Export all items (this may take time)
        echo "Note: This may take a while for large libraries..."
        
        # Try to export to a text file (zotero-cli doesn't have built-in export, 
        # but we can capture the query output)
        output_file="$BACKUP_DIR/library_list_$TIMESTAMP.txt"
        zotcli query "*" > "$output_file" 2>&1 || true
        
        if [ -s "$output_file" ]; then
            print_success "Library list exported to: $output_file"
        else
            print_warning "Library may be empty or query failed"
        fi
    else
        print_warning "zotcli not found, skipping library export"
    fi
    echo ""
}

# Backup custom scripts and queries
backup_custom_content() {
    print_section "Backing Up Custom Content"

    # Backup scripts directory if it exists
    if [ -d "$HOME/.config/zotcli/scripts" ]; then
        backup_dir="$BACKUP_DIR/scripts_$TIMESTAMP"
        cp -r "$HOME/.config/zotcli/scripts" "$backup_dir"
        print_success "Custom scripts backed up to: $backup_dir"
    else
        print_warning "No custom scripts found"
    fi

    # Backup query files if they exist in common locations
    query_locations=(
        "$HOME/.config/zotcli/queries"
        "$HOME/zotero-queries"
        "./queries.txt"
    )

    for location in "${query_locations[@]}"; do
        if [ -f "$location" ]; then
            backup_file="$BACKUP_DIR/queries_$TIMESTAMP.txt"
            cp "$location" "$backup_file"
            print_success "Query file backed up: $backup_file"
        fi
    done
    echo ""
}

# Run full backup
run_backup() {
    print_section "Starting Full Backup"
    echo ""
    
    if check_prerequisites; then
        backup_config
        backup_library_data
        backup_custom_content
        
        print_section "Backup Complete"
        print_success "Backup completed successfully"
        echo ""
        echo "Backup location: $BACKUP_DIR"
        echo "Backup timestamp: $TIMESTAMP"
        echo ""
        echo "To restore from this backup, use:"
        echo "  $0 restore --date $TIMESTAMP"
        echo ""
    else
        print_error "Backup failed. See errors above."
        return 1
    fi
}

# List available backups
list_backups() {
    print_section "Available Backups"
    echo ""
    
    if [ ! -d "$BACKUP_DIR" ] || [ -z "$(ls -A $BACKUP_DIR 2>/dev/null)" ]; then
        print_warning "No backups found in $BACKUP_DIR"
        return 1
    fi

    echo "Configuration backups:"
    ls -lh "$BACKUP_DIR"/config_*.ini 2>/dev/null || echo "  None"
    echo ""
    
    echo "Library data backups:"
    ls -lh "$BACKUP_DIR"/library_*.txt 2>/dev/null || echo "  None"
    echo ""
    
    echo "Custom content backups:"
    ls -lh "$BACKUP_DIR"/scripts_* 2>/dev/null || echo "  None"
    ls -lh "$BACKUP_DIR"/queries_*.txt 2>/dev/null || echo "  None"
    echo ""
}

# Restore backup
restore_backup() {
    local backup_date="$1"
    
    print_section "Restoring from Backup: $backup_date"
    echo ""
    
    if [ -z "$backup_date" ]; then
        print_error "Please specify a backup date (e.g., ./backup_restore.sh restore --date 20250109_100000)"
        return 1
    fi

    # Check if backup exists
    if [ ! -d "$BACKUP_DIR" ]; then
        print_error "Backup directory not found"
        return 1
    fi

    # Restore configuration
    config_backup="$BACKUP_DIR/config_$backup_date.ini"
    if [ -f "$config_backup" ]; then
        print_section "Restoring Configuration"
        
        # Backup current config before restoring
        current_backup="$BACKUP_DIR/config_before_restore_$TIMESTAMP.ini"
        [ -f "$CONFIG_FILE" ] && cp "$CONFIG_FILE" "$current_backup"
        print_success "Current configuration backed up to: $current_backup"
        
        # Restore
        cp "$config_backup" "$CONFIG_FILE"
        print_success "Configuration restored from: $config_backup"
        echo ""
    else
        print_warning "Configuration backup not found: $config_backup"
    fi

    # Restore library data if exists
    library_backup="$BACKUP_DIR/library_list_$backup_date.txt"
    if [ -f "$library_backup" ]; then
        print_section "Library Data"
        print_success "Library data found: $library_backup"
        print_warning "Note: Library data is for reference only."
        print_warning "To restore notes/items to Zotero, you may need to use the Zotero desktop application."
        echo ""
    fi

    # Restore custom scripts if exists
    scripts_backup="$BACKUP_DIR/scripts_$backup_date"
    if [ -d "$scripts_backup" ]; then
        print_section "Restoring Custom Scripts"
        mkdir -p "$HOME/.config/zotcli"
        cp -r "$scripts_backup" "$HOME/.config/zotcli/scripts"
        print_success "Custom scripts restored to: $HOME/.config/zotcli/scripts"
        echo ""
    fi

    # Restore queries if exists
    queries_backup="$BACKUP_DIR/queries_$backup_date.txt"
    if [ -f "$queries_backup" ]; then
        print_section "Restoring Query Files"
        cp "$queries_backup" "$HOME/queries_restored_$TIMESTAMP.txt"
        print_success "Query files restored to: $HOME/queries_restored_$TIMESTAMP.txt"
        echo ""
    fi

    print_section "Restore Complete"
    print_success "Backup restored successfully"
    echo ""
    print_warning "Please verify your zotero-cli configuration:"
    echo "  zotcli query \"test\""
    echo ""
}

# Clean old backups
clean_old_backups() {
    print_section "Cleaning Old Backups"
    echo ""
    
    if [ ! -d "$BACKUP_DIR" ] || [ -z "$(ls -A $BACKUP_DIR 2>/dev/null)" ]; then
        print_warning "No backups found"
        return 1
    fi

    # Ask for confirmation
    echo "This will delete backups older than 30 days."
    read -p "Continue? (y/n): " confirm

    if [[ ! "$confirm" =~ ^[Yy]$ ]]; then
        echo "Cancelled."
        return 0
    fi

    # Find and remove old backups
    old_backups=$(find "$BACKUP_DIR" -name "config_*" -mtime +30 -o -name "library_*" -mtime +30 2>/dev/null)

    if [ -n "$old_backups" ]; then
        echo "Removing old backups..."
        echo "$old_backups" | while read -r file; do
            rm -rf "$file"
            print_success "Removed: $file"
        done
        print_success "Cleanup complete"
    else
        print_success "No old backups to remove"
    fi
    echo ""
}

# Print usage
usage() {
    echo "Usage: $0 [command] [options]"
    echo ""
    echo "Commands:"
    echo "  backup              Run a full backup"
    echo "  list                List available backups"
    echo "  restore --date DATE Restore from a specific backup (format: YYYYMMDD_HHMMSS)"
    echo "  clean               Clean older backups (>30 days)"
    echo ""
    echo "Examples:"
    echo "  $0 backup"
    echo "  $0 list"
    echo "  $0 restore --date 20250109_100000"
    echo "  $0 clean"
    echo ""
    exit 1
}

# Main execution
main() {
    print_header

    case "${1:-}" in
        backup)
            run_backup
            ;;
        list)
            list_backups
            ;;
        restore)
            if [[ "${2:-}" == "--date" ]]; then
                restore_backup "${3:-}"
            else
                print_error "Missing --date parameter"
                usage
            fi
            ;;
        clean)
            clean_old_backups
            ;;
        *)
            usage
            ;;
    esac
}

# Run main function
main "$@"
```

### scripts/batch_process.sh

```shell
#!/usr/bin/env bash
#
# Batch processing script for zotero-cli
#
# Usage:
#   ./batch_process.sh queries.txt
#   ./batch_process.sh queries.txt --output results.txt
#

set -euo pipefail

# Default values
OUTPUT_FILE=""
QUERIES_FILE=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Print usage
usage() {
    echo "Usage: $0 <queries_file> [--output <output_file>]"
    echo ""
    echo "Arguments:"
    echo "  queries-file    Text file with one query per line"
    echo "  --output        Output file (default: stdout)"
    echo ""
    echo "Example:"
    echo "  $0 queries.txt --output results.txt"
    exit 1
}

# Check if zotcli is available
check_zotcli() {
    if ! command -v zotcli &> /dev/null; then
        echo -e "${RED}Error: zotcli not found${NC}"
        echo "Please install zotero-cli first:"
        echo "  pipx install zotero-cli  # or:"
        echo "  pip install --user zotero-cli"
        exit 1
    fi
}

# Check if queries file exists and is readable
check_queries_file() {
    local file="$1"

    if [[ ! -f "$file" ]]; then
        echo -e "${RED}Error: Queries file '$file' not found${NC}"
        exit 1
    fi

    if [[ ! -r "$file" ]]; then
        echo -e "${RED}Error: Cannot read queries file '$file'${NC}"
        exit 1
    fi
}

# Process queries
process_queries() {
    local queries_file="$1"
    local output_file="$2"
    local line_num=0
    local total_lines=$(wc -l < "$queries_file")

    echo -e "${GREEN}Processing $total_lines queries...${NC}"
    echo ""

    while IFS= read -r query || [[ -n "$query" ]]; do
        # Skip empty lines and comments
        if [[ -z "$query" ]] || [[ "$query" =~ ^[[:space:]]*# ]]; then
            continue
        fi

        ((line_num++))
        echo -e "${YELLOW}[$line_num/$total_lines] Query: $query${NC}"

        if [[ -n "$output_file" ]]; then
            echo "=== Query: $query ===" >> "$output_file"
            zotcli query "$query" >> "$output_file" 2>&1 || true
            echo "" >> "$output_file"
        else
            zotcli query "$query" || true
            echo ""
        fi
    done < "$queries_file"

    echo ""
    echo -e "${GREEN}Done! Processed $line_num queries.${NC}"
}

# Main: Parse arguments
if [[ $# -eq 0 ]]; then
    usage
fi

QUERIES_FILE="$1"
shift

# Parse optional arguments
while [[ $# -gt 0 ]]; do
    case "$1" in
        --output|-o)
            OUTPUT_FILE="$2"
            shift 2
            ;;
        --help|-h)
            usage
            ;;
        *)
            echo -e "${RED}Unknown option: $1${NC}"
            usage
            ;;
    esac
done

# Execute
check_zotcli
check_queries_file "$QUERIES_FILE"
process_queries "$QUERIES_FILE" "$OUTPUT_FILE"
```

### scripts/export_citations.py

```python
#!/usr/bin/env python3
"""
Export citations from Zotero using zotero-cli.

Usage:
    python export_citations.py <query> --format {bib,ris,txt}

Examples:
    python export_citations.py "machine learning" --format bib > refs.bib
    python export_citations.py "\"deep learning\"" --format txt > refs.txt
"""

import argparse
import subprocess
import sys
import re
from typing import List


def run_zotcli_query(query: str) -> str:
    """Run zotcli query command and return output."""
    try:
        result = subprocess.run(
            ['zotcli', 'query', query],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running zotcli query: {e.stderr}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: zotcli not found. Please install zotero-cli first.", file=sys.stderr)
        sys.exit(1)


def parse_zotcli_output(output: str) -> List[dict]:
    """Parse zotcli query output into structured data."""
    items = []
    lines = output.strip().split('\n')

    for line in lines:
        line = line.strip()
        if not line or not line.startswith('['):
            continue

        try:
            id_end = line.index(']')
            item_id = line[1:id_end]
            rest = line[id_end + 1:].strip()

            if ':' in rest:
                authors, title = rest.split(':', 1)
                # Generate simple BibTeX key from title
                bibtex_key = generate_bibtex_key(title.strip(), authors.strip())

                items.append({
                    'id': item_id,
                    'authors': authors.strip(),
                    'title': title.strip(),
                    'bibtex_key': bibtex_key
                })
        except (ValueError, IndexError):
            continue

    return items


def generate_bibtex_key(title: str, authors: str) -> str:
    """Generate a simple BibTeX key from title and authors."""
    # Extract first author's surname
    if authors:
        first_author = authors.split(',')[0].strip()..split()[-1].lower()
    else:
        first_author = 'unknown'

    # Extract first word from title, remove punctuation
    title_words = re.findall(r'\b[a-zA-Z]+\b', title)
    second_word = title_words[0].lower() if title_words else 'unknown'

    # Combine to create key
    return f"{first_author}{second_word}_{hash(title[:20]) % 1000}"


def format_bibtex(items: List[dict]) -> str:
    """Format items as BibTeX entries."""
    output = []
    for item in items:
        entry = f"""@{{{''}article}}}{item['bibtex_key']},{{{''}'}}
  title = {{{"{item['title']}"}}},
  author = {{{"{item['authors']}"}}},
}
"""
        output.append(entry)
    return '\n'.join(output)


def format_ris(items: List[dict]) -> str:
    """Format items as RIS entries."""
    output = []
    for item in items:
        entry = f"""TY  - JOUR
TI  - {item['title']}
AU  - {item['authors']}
ID  - {item['id']}
ER  -
"""
        output.append(entry)
    return '\n'.join(output)


def format_txt(items: List[dict]) -> str:
    """Format items as plain text."""
    output = []
    for i, item in enumerate(items, 1):
        output.append(f"{i}. [{item['id']}] {item['authors']}: {item['title']}")
    return '\n'.join(output)


def main():
    parser = argparse.ArgumentParser(
        description='Export citations from Zotero using zotero-cli'
    )
    parser.add_argument('query', help='Search query for zotero-cli')
    parser.add_argument(
        '--format',
        choices=['bib', 'ris', 'txt'],
        default='txt',
        help='Output format (default: txt)'
    )

    args = parser.parse_args()

    # Run query
    output = run_zotcli_query(args.query)

    # Parse output
    items = parse_zotcli_output(output)

    if not items:
        print("No items found.", file=sys.stderr)
        sys.exit(0)

    # Format output
    if args.format == 'bib':
        formatted = format_bibtex(items)
    elif args.format == 'ris':
        formatted = format_ris(items)
    else:  # txt
        formatted = format_txt(items)

    print(formatted)


if __name__ == '__main__':
    main()
```

### scripts/quick_search.py

```python
#!/usr/bin/env python3
"""
Quick search script for zotero-cli with formatted output.

Usage:
    python quick_search.py <query> [--limit N] [--format {console,table,json,markdown}]

Examples:
    python quick_search.py "machine learning" --limit 10 --format table
    python quick_search.py "\"deep learning\"" --format json
"""

import argparse
import json
import subprocess
import sys
from typing import List, Dict, Any


def run_zotcli_query(query: str) -> str:
    """Run zotcli query command and return output."""
    try:
        result = subprocess.run(
            ['zotcli', 'query', query],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running zotcli query: {e.stderr}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: zotcli not found. Please install zotero-cli first.", file=sys.stderr)
        sys.exit(1)


def parse_zotcli_output(output: str) -> List[Dict[str, Any]]:
    """Parse zotcli query output into structured data."""
    items = []
    lines = output.strip().split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # zotcli typically outputs: [ID] Author(s): Title
        if line.startswith('['):
            try:
                # Extract id
                id_end = line.index(']')
                item_id = line[1:id_end]
                rest = line[id_end + 1:].strip()

                # Extract authors and title
                if ':' in rest:
                    authors, title = rest.split(':', 1)
                    items.append({
                        'id': item_id,
                        'authors': authors.strip(),
                        'title': title.strip()
                    })
            except (ValueError, IndexError):
                # Skip malformed lines
                continue

    return items


def format_console(items: List[Dict[str, Any]]) -> str:
    """Format items for console output."""
    output = []
    for item in items:
        output.append(f"[{item['id']}] {item['title']}")
        output.append(f"    Authors: {item['authors']}")
        output.append('')
    return '\n'.join(output)


def format_table(items: List[Dict[str, Any]]) -> str:
    """Format items as a table."""
    if not items:
        return "No items found."

    # Calculate column widths
    max_id = max(len(item['id']) for item in items)
    max_authors = max(len(item['authors']) for item in items)
    max_title = max(len(item['title']) for item in items)

    # Build header
    header = f"{'ID'.ljust(max_id)}  {'Authors'.ljust(max_authors)}  {'Title'.ljust(max_title)}"
    separator = f"{'-' * max_id}  {'-' * max_authors}  {'-' * max_title}"

    # Build rows
    rows = []
    for item in items:
        rows.append(f"{item['id'].ljust(max_id)}  {item['authors'].ljust(max_authors)}  {item['title'].ljust(max_title)}")

    return '\n'.join([header, separator] + rows)


def format_json(items: List[Dict[str, Any]]) -> str:
    """Format items as JSON."""
    return json.dumps(items, indent=2)


def format_markdown(items: List[Dict[str, Any]]) -> str:
    """Format items as Markdown table."""
    if not items:
        return "No items found."

    # Header
    output = ['| ID | Authors | Title |', '|---|---|---|']

    # Rows
    for item in items:
        # Escape pipe characters in markdown
        title = item['title'].replace('|', '\\|')
        authors = item['authors'].replace('|', '\\|')
        output.append(f"| {item['id']} | {authors} | {title} |")

    return '\n'.join(output)


def main():
    parser = argparse.ArgumentParser(
        description='Quick search for zotero-cli with formatted output'
    )
    parser.add_argument('query', help='Search query for zotero-cli')
    parser.add_argument(
        '--limit',
        type=int,
        help='Limit number of results (note: zotcli doesn't support this directly)'
    )
    parser.add_argument(
        '--format',
        choices=['console', 'table', 'json', 'markdown'],
        default='console',
        help='Output format (default: console)'
    )

    args = parser.parse_args()

    # Run query
    output = run_zotcli_query(args.query)

    # Parse output
    items = parse_zotcli_output(output)

    # Apply limit
    if args.limit and len(items) > args.limit:
        items = items[:args.limit]
        print(f"Showing first {args.limit} of {len(items) + (query.count) - args.limit} results\n", file=sys.stderr)

    # Format output
    if args.format == 'console':
        formatted = format_console(items)
    elif args.format == 'table':
        formatted = format_table(items)
    elif args.format == 'json':
        formatted = format_json(items)
    elif args.format == 'markdown':
        formatted = format_markdown(items)
    else:
        formatted = format_console(items)

    print(formatted)


if __name__ == '__main__':
    main()
```

### scripts/setup_and_check.sh

```shell
#!/usr/bin/env bash
#
# Quick setup and verification script for zotero-cli
# This script helps you get started quickly and verifies your installation
#

set -euo pipefail

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print header
print_header() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}   Zotero-CLI Quick Setup & Check    ${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""
}

# Print section
print_section() {
    echo -e "${GREEN}▶ $1${NC}"
    echo ""
}

# Print success
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

# Print warning
print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Print error
print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Check Python installation
check_python() {
    print_section "Checking Python Installation"

    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)

        print_success "Python 3 found: version $PYTHON_VERSION"

        if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 7 ]); then
            print_error "Python 3.7+ is required. You have $PYTHON_VERSION"
            return 1
        else
            print_success "Python version is compatible"
        fi
    else
        print_error "Python 3 not found"
        return 1
    fi
    echo ""
}

# Check pip installation
check_pip() {
    print_section "Checking pip Installation"

    if command -v pip3 &> /dev/null; then
        PIP_VERSION=$(pip3 --version)
        print_success "pip found: $PIP_VERSION"
    else
        print_warning "pip3 not found. You may need to install it."
    fi

    if command -v pipx &> /dev/null; then
        PIPX_VERSION=$(pipx --version)
        print_success "pipx found: $PIPX_VERSION"
    else
        print_warning "pipx not found. It's recommended for PEP 668-compliant systems."
    fi
    echo ""
}

# Check zotero-cli installation
check_zotcli() {
    print_section "Checking zotero-cli Installation"

    if command -v zotcli &> /dev/null; then
        ZOTCLI_VERSION=$(zotcli --version 2>&1 || echo "unknown")
        print_success "zotcli found: version $ZOTCLI_VERSION"
        
        # Check which installation method was used
        WHICH_ZOTCLI=$(which zotcli)
        echo "Location: $WHICH_ZOTCLI"

        if [[ "$WHICH_ZOTCLI" == *".local/bin"* ]]; then
            print_success "Installed via user installation"
        elif [[ "$WHICH_ZOTCLI" == *"pipx"* ]]; then
            print_success "Installed via pipx (recommended for PEP 668 systems)"
        fi
        echo ""
        return 0
    else
        print_error "zotcli not found"
        echo ""
        return 1
    fi
}

# Check zotero-cli configuration
check_configuration() {
    print_section "Checking zotero-cli Configuration"

    if [ -f ~/.config/zotcli/config.ini ]; then
        print_success "Configuration file exists"
        
        # Check file permissions
        PERMS=$(stat -c "%a" ~/.config/zotcli/config.ini 2>/dev/null || stat -f "%OLp" ~/.config/zotcli/config.ini 2>/dev/null)
        echo "Permissions: $PERMS"
        
        if [ "$PERMS" == "600" ]; then
            print_success "Configuration file has secure permissions"
        else
            print_warning "Consider setting secure permissions: chmod 600 ~/.config/zotcli/config.ini"
        fi
    else
        print_warning "Configuration file not found. You need to run 'zotcli configure'"
    fi
    echo ""
}

# Check optional tools
check_optional_tools() {
    print_section "Checking Optional Tools"

    if command -v pandoc &> /dev/null; then
        PANDOC_VERSION=$(pandoc --version | head -1)
        print_success "pandoc found: $PANDOC_VERSION"
        print_success "Note format conversion will work correctly"
    else
        print_warning "pandoc not found. Install it for note format conversion."
    fi
    echo ""
}

# Test basic functionality
test_basic_functionality() {
    print_section "Testing Basic Functionality"

    echo "Running test query..."
    TEST_OUTPUT=$(zotcli query "test" 2>&1 || true)

    if [[ "$TEST_OUTPUT" == *"Error"* ]] || [[ "$TEST_OUTPUT" == *"error"* ]]; then
        print_error "Test query failed. This might indicate a configuration issue."
        echo "Error output: $TEST_OUTPUT"
        return 1
    else
        print_success "Test query successful"
        print_success "zotero-cli is properly configured"
    fi
    echo ""
}

# Offer installation
offer_installation() {
    print_section "Installation Options"

    echo "zotero-cli is not installed. Choose an installation method:"
    echo ""
    echo "1. pipx (Recommended for PEP 668-compliant systems)"
    echo "2. pip --user (User installation)"
    echo "3. manual (Manual instructions)"
    echo ""
    read -p "Enter your choice (1-3): " choice

    case $choice in
        1)
            if ! command -v pipx &> /dev/null; then
                echo ""
                print_warning "pipx is not installed. Installing pipx..."
                
                if command -v apt &> /dev/null; then
                    sudo apt update && sudo apt install pipx -y
                    pipx ensurepath
                    export PATH="$HOME/.local/bin:$PATH"
                elif command -v pacman &> /dev/null; then
                    sudo pacman -S pipx
                    pipx ensurepath
                    export PATH="$HOME/.local/bin:$PATH"
                elif command -v dnf &> /dev/null; then
                    sudo dnf install pipx
                    pipx ensurepath
                    export PATH="$HOME/.local/bin:$PATH"
                else
                    print_error "Unable to install pipx automatically. Please install it manually."
                    return 1
                fi
            fi

            echo ""
            echo "Installing zotero-cli via pipx..."
            pipx install zotero-cli
            ;;
        2)
            echo ""
            echo "Installing zotero-cli via pip --user..."
            pip3 install --user zotero-cli
            
            # Add to PATH if not already
            if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
                echo ""
                echo "Adding ~/.local/bin to PATH..."
                echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
                export PATH="$HOME/.local/bin:$PATH"
            fi
            ;;
        3)
            echo ""
            echo "Manual installation instructions:"
            echo ""
            echo "1. Using pipx:"
            echo "   pipx install zotero-cli"
            echo ""
            echo "2. Using pip with user installation:"
            echo "   pip install --user zotero-cli"
            echo ""
            echo "3. Or, install from GitHub for latest version:"
            echo "   pip install git+git://github.com/jbaiter/zotero-cli.git@master"
            echo ""
            echo "See INSTALL.md for detailed instructions."
            ;;
        *)
            print_error "Invalid choice"
            return 1
            ;;
    esac
    echo ""
}

# Offer configuration assistance
offer_configuration() {
    print_section "Configuration Assistance"

    if [ ! -f ~/.config/zotcli/config.ini ]; then
        print_warning "Configuration file not found"
        echo ""
        echo "Do you want to configure zotero-cli now?"
        echo "This will guide you through:"
        echo "  1. Setting up your Zotero userID"
        echo "  2. Generating an API key"
        echo ""
        read -p "Run configuration? (y/n): " config_choice

        if [[ "$config_choice" == "y" ]] || [[ "$config_choice" == "Y" ]]; then
            zotcli configure
            if [ $? -eq 0 ]; then
                print_success "Configuration successful!"
            else
                print_error "Configuration failed. Please check for errors above."
            fi
        fi
    else
        print_success "Configuration file already exists"
        echo ""
        echo "Do you want to reconfigure zotero-cli?"
        read -p "Reconfigure? (y/n): " reconfig_choice

        if [[ "$reconfig_choice" == "y" ]] || [[ "$reconfig_choice" == "Y" ]]; then
            zotcli configure
        fi
    fi
    echo ""
}

# Print next steps
print_next_steps() {
    print_section "Next Steps"

    echo "Congratulations! Your zotero-cli setup is complete."
    echo ""
    echo "Try these commands to get started:"
    echo ""
    echo "  zotcli query \"your topic\"              # Search your library"
    echo "  zotcli add-note \"paper query\"          # Add a note to a paper"
    echo "  zotcli read \"paper query\"              # Read a paper's PDF"
    echo ""
    echo "Use the helper scripts for enhanced functionality:"
    echo ""
    echo "  python scripts/quick_search.py \"topic\" --format table"
    echo "  python scripts/export_citations.py \"topic\" --format bib"
    echo "  ./scripts/batch_process.sh queries.txt --output results.txt"
    echo ""
    echo "For more information, see:"
    echo "  - SKILL.md        - Complete documentation"
    echo "  - INSTALL.md      - Installation guide"
    echo "  - EXAMPLES.md     - Usage examples"
    echo "  - scripts/README.md   - Helper scripts documentation"
    echo ""
}

# Main execution
main() {
    print_header

    # Check prerequisites
    check_python
    check_pip

    # Main flow
    if check_zotcli; then
        check_configuration
        check_optional_tools
        test_basic_functionality
        
        print_section "Setup Summary"
        print_success "zotero-cli is installed and configured!"
        echo ""
        read -p "Would you like to reconfigure? (y/n): " reconfig_question
        if [[ "$reconfig_question" == "y" ]] || [[ "$reconfig_question" == "Y" ]]; then
            offer_configuration
        fi
    else
        print_section "Setup Required"
        offer_installation
        offer_configuration
    fi

    # Next steps
    echo ""
    print_next_steps
}

# Run main function
main "$@"
```

### scripts/update_check.sh

```shell
#!/usr/bin/env bash
#
# Update check and management script for zotero-cli
#

set -euo pipefail

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# GitHub repository
REPO="jbaiter/zotero-cli"
REPO_URL="https://github.com/$REPO"
PYPI_URL="https://pypi.org/pypi/zotero-cli/json"

# Print header
print_header() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}  Zotero-CLI Update Manager          ${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""
}

# Print section
print_section() {
    echo -e "${GREEN}▶ $1${NC}"
    echo ""
}

# Print success
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

# Print warning
print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

# Print error
print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Check command availability
check_command() {
    if command -v "$1" &> /dev/null; then
        true
    else
        false
    fi
}

# Get current version
get_current_version() {
    if check_command zotcli; then
        zotcli --version 2>&1 | grep -oP '\d+\.\d+\.\d+' || echo "unknown"
    else
        echo "not installed"
    fi
}

# Get latest version from PyPI
get_pypi_version() {
    if check_command curl; then
        curl -s "$PYPI_URL" | grep -oP '"version":\s*"\K[^"]+' | head -1
    elif check_command wget; then
        wget -qO- "$PYPI_URL" | grep -oP '"version":\s*"\K[^"]+' | head -1
    else
        echo "unable to fetch"
    fi
}

# Get latest version from GitHub
get_github_version() {
    if check_command curl; then
        curl -s "https://api.github.com/repos/$REPO/releases/latest" | grep -oP '"tag_name":\s*"\K[^"]+' | sed 's/^v//'
    elif check_command wget; then
        wget -qO- "https://api.github.com/repos/$REPO/releases/latest" | grep -oP '"tag_name":\s*"\K[^"]+' | sed 's/^v//'
    else
        echo "unable to fetch"
    fi
}

# Compare versions
compare_versions() {
    local current="$1"
    local latest="$2"
    
    if [[ "$current" == "not installed" ]] || [[ "$current" == "unknown" ]]; then
        echo "install"
    elif [[ "$latest" == "unable to fetch" ]]; then
        echo "unknown"
    else
        if [ "$current" == "$latest" ]; then
            echo "up-to-date"
        else
            # Simple version comparison (assumes semantic versioning)
            IFS='.' read -ra CURR <<< "$current"
            IFS='.' read -ra LAT <<< "$latest"
            
            for i in 0 1 2; do
                if [ "${CURR[$i]:-0}" -lt "${LAT[$i]:-0}" ]; then
                    echo "update-available"
                    return
                elif [ "${CURR[$i]:-0}" -gt "${LAT[$i]:-0}" ]; then
                    echo "newer"
                    return
                fi
            done
            echo "up-to-date"
        fi
    fi
}

# Check for updates
check_updates() {
    print_section "Checking for Updates"
    echo ""
    
    # Get versions
    current_version=$(get_current_version)
    pypi_version=$(get_pypi_version)
    github_version=$(get_github_version)
    
    echo "Current version:  $current_version"
    echo "PyPI version:     $pypi_version"
    echo "GitHub version:   $github_version"
    echo ""
    
    # Determine which latest version to use
    if [[ "$github_version" == "unable to fetch" ]]; then
        latest_version="$pypi_version"
        
    elif [[ "$pypi_version" == "unable to fetch" ]]; then
        latest_version="$github_version"
    else
        # Use the newer of pypi or github
        latest_version="$github_version"
        
        # Compare pypi vs github
        if compare_versions "$github_version" "$pypi_version" &> /dev/null; then
            if [ $? -eq 1 ]; then
                latest_version="$pypi_version"
            fi
        fi
    fi
    
    # Compare current vs latest
    if [[ "$latest_version" == "unable to fetch" ]]; then
        print_warning "unable to determine latest version"
        print_warning "Please check $REPO_URL manually"
        return 1
    fi
    
    status=$(compare_versions "$current_version" "$latest_version")
    
    echo "Latest version:   $latest_version"
    echo ""
    
    case "$status" in
        "up-to-date")
            print_success "You are running the latest version!"
            ;;
        "update-available")
            print_warning "A new version is available!"
            echo ""
            echo "Current:  $current_version"
            echo "Latest:   $latest_version"
            echo ""
            
            # Check installation method
            if check_command pipx; then
                echo "To update, run:"
                echo "  pipx upgrade zotero-cli"
            else
                echo "To update, run:"
                echo "  pip install --upgrade zotero-cli"
                echo "  Or:"
                echo "  pip install --upgrade --user zotero-cli"
            fi
            ;;
        "newer")
            print_warning "You are running a newer version than the latest release"
            print_warning "This might be a development or pre-release version"
            ;;
        "install")
            print_warning "zotero-cli is not installed"
            echo ""
            echo "To install, run:"
            echo "  pipx install zotero-cli"
            echo "  Or:"
            echo "  pip install --user zotero-cli"
            ;;
        *)
            print_warning "Unable to compare versions"
            ;;
    esac
    echo ""
}

# Update zotero-cli
update_zotcli() {
    print_section "Updating zotero-cli"
    echo ""
    
    # Check current installation method
    if check_command pipx; then
        print_success "Using pipx for update"
        
        echo "Running: pipx upgrade zotero-cli"
        pipx upgrade zotero-cli
        
        if [ $? -eq 0 ]; then
            print_success "Update successful!"
            new_version=$(get_current_version)
            echo "New version: $new_version"
        else
            print_error "Update failed"
            return 1
        fi
        
    elif check_command pip3; then
        print_warning "pipx not found, using pip"
        
        # Try to determine if it's a user install
        if zotcli &> /dev/null; then
            zotcli_path=$(which zotcli)
            
            if [[ "$zotcli_path" == *".local/bin"* ]]; then
                echo "Running: pip install --upgrade zotero-cli"
                pip install --upgrade zotero-cli
            else
                echo "Running: pip install --upgrade --user zotero-cli"
                pip install --upgrade --user zotero-cli
            fi
            
            if [ $? -eq 0 ]; then
                print_success "Update successful!"
                new_version=$(get_current_version)
                echo "New version: $new_version"
            else
                print_error "Update failed"
                return 1
            fi
        else
            print_error "zotero-cli installation not detected"
            return 1
        fi
        
    else
        print_error "Neither pipx nor pip found. Cannot update."
        return 1
    fi
    
    echo ""
}

# Show update history or changelog
show_changelog() {
    print_section "Show Changelog"
    echo ""
    
    if check_command curl; then
        echo "Opening GitHub releases page..."
        echo ""
        echo "Visit: $REPO_URL/releases"
        echo ""
        
        # Try to open in browser if available
        if check_command xdg-open; then
            xdg-open "$REPO_URL/releases" &> /dev/null &
        elif check_command open; then
            open "$REPO_URL/releases" &> /dev/null &
        else
            print_warning "Browser not detected. Please visit the URL manually."
        fi
    else
        print_warning "curl not found. Cannot fetch changelog."
        echo "Please visit $REPO_URL/releases manually."
    fi
    echo ""
}

# Install latest version
install_latest() {
    print_section "Installing Latest Version"
    echo ""
    
    # Check prerequisites
    if ! check_command python3; then
        print_error "Python 3 not found"
        return 1
    fi
    
    # Installation options
    echo "Choose installation method:"
    echo "  1. pipx (recommended for PEP 668-compliant systems)"
    echo "  2. pip --user (user installation)"
    echo ""
    read -p "Enter your choice (1-2): " choice
    
    case "$choice" in
        1)
            if ! check_command pipx; then
                print_warning "pipx not found, installing..."
                
                if check_command apt; then
                    sudo apt update && sudo apt install pipx -y
                    pipx ensurepath
                    export PATH="$HOME/.local/bin:$PATH"
                else
                    print_error "Cannot install pipx automatically"
                    echo "Please install pipx manually and try again."
                    return 1
                fi
            fi
            
            echo "Installing latest release via pipx..."
            pipx install zotero-cli
            ;;
        2)
            echo "Installing via pip --user..."
            pip install --user zotero-cli
            ;;
        *)
            print_error "Invalid choice"
            return 1
            ;;
    esac
    
    if [ $? -eq 0 ]; then
        print_success "Installation successful!"
        echo ""
        print_success "Next steps:"
        echo "  1. Run 'zotcli configure'"
        echo "  2. Run '$(dirname "$0")/setup_and_check.sh' to verify"
        echo ""
    else
        print_error "Installation failed"
        return 1
    fi
    echo ""
}

# Print usage
usage() {
    echo "Usage: $0 [command]"
    echo ""
    echo "Commands:"
    echo "  check          Check for available updates"
    echo "  update         Update to the latest version"
    echo "  changelog      Show changelog on GitHub"
    echo "  install        Install the latest version"
    echo ""
    echo "Examples:"
    echo "  $0 check"
    echo "  $0 update"
    echo "  $0 changelog"
    echo "  $0 install"
    echo ""
}

# Main execution
main() {
    print_header

    case "${1:-}" in
        check)
            check_updates
            ;;
        update)
            check_updates
            update_zotcli
            ;;
        changelog)
            show_changelog
            ;;
        install)
            install_latest
            ;;
        *)
            usage
            ;;
    esac
}

# Run main function
main "$@"
```

