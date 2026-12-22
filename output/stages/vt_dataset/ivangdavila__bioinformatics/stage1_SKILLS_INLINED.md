---
name: Bioinformatics
slug: bioinformatics
version: 1.0.0
homepage: https://clawic.com/skills/bioinformatics
description: Analyze DNA, RNA, and protein sequences with alignment, variant calling, and expression analysis pipelines.
metadata: {"clawdbot":{"emoji":"🧬","requires":{"bins":["samtools","bcftools","bedtools","bwa","fastqc","fastp"],"config":["~/bioinformatics/"]},"os":["linux","darwin"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines. Create `~/bioinformatics/` with user consent to store project context and preferences.

## When to Use

User needs to analyze biological sequences, run genomic pipelines, or interpret sequencing data. Agent handles sequence alignment, variant calling, expression analysis, and format conversions.

## Architecture

Memory lives in `~/bioinformatics/`. See `memory-template.md` for structure.

```
~/bioinformatics/
├── memory.md         # Projects, preferences, reference genomes
├── pipelines/        # Saved pipeline configurations
└── results/          # Analysis outputs and logs
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| File formats | `formats.md` |
| Tool commands | `tools.md` |
| RNA-seq pipeline | `rnaseq.md` |
| Variant calling | `variants.md` |

## Core Rules

### 1. Verify Input Quality First
Before any analysis, check input data quality:
- FASTQ: Run FastQC, check per-base quality, adapter content
- BAM: Verify sorted, indexed (`samtools quickcheck`)
- VCF: Validate format (`bcftools view -h`)

Bad input → garbage output. Always QC first.

### 2. Use Reference Genome Consistently
Track which reference is used per project:
- Human: GRCh38/hg38 (prefer) or GRCh37/hg19
- Mouse: GRCm39/mm39 or GRCm38/mm10
- Mixing references = invalid results

Store reference info in `~/bioinformatics/memory.md` per project.

### 3. Preserve Raw Data
**NEVER** modify original FASTQ/BAM files:
- Work on copies
- Keep originals read-only
- Log every transformation step

### 4. Resource Awareness
Bioinformatics commands can consume massive resources:
- Check file sizes before operations
- Use streaming when possible (`samtools view | ...`)
- Estimate memory needs (BWA: ~6GB for human genome)
- Warn before operations >10 minutes

### 5. Reproducibility
Every analysis must be reproducible:
- Log exact tool versions (`samtools --version`)
- Save command parameters
- Record input file checksums for critical analyses

## Common Traps

- **Wrong chromosome naming** — `chr1` vs `1` causes silent failures. Check and convert with `sed 's/^chr//'`
- **Unsorted BAM** — Most tools expect sorted input. Symptoms: errors or wrong results with no warning
- **Index missing** — BAM needs `.bai`, VCF needs `.tbi`. Commands fail cryptically without them
- **Memory exhaustion** — Large BAM operations kill the session. Stream or use `--threads` wisely
- **Stale indices** — After modifying BAM/VCF, regenerate index. Old index = corrupt reads
- **0-based vs 1-based coordinates** — BED is 0-based, VCF/GFF is 1-based. Off-by-one bugs are common

## File Formats Quick Reference

| Format | Purpose | Key Tool |
|--------|---------|----------|
| FASTA | Reference sequences | `samtools faidx` |
| FASTQ | Raw reads + quality | `seqtk`, `fastp` |
| SAM/BAM | Aligned reads | `samtools` |
| VCF/BCF | Variants | `bcftools` |
| BED | Genomic intervals | `bedtools` |
| GFF/GTF | Gene annotations | `gffread` |
| BigWig | Coverage tracks | `deepTools` |

## Essential Commands

### Quality Control
```bash
# FASTQ quality report
fastqc sample.fastq.gz -o qc_reports/

# Trim adapters + low quality
fastp -i R1.fq.gz -I R2.fq.gz -o R1.clean.fq.gz -O R2.clean.fq.gz

# BAM statistics
samtools flagstat aligned.bam
samtools stats aligned.bam > stats.txt
```

### Alignment
```bash
# Index reference (once)
bwa index reference.fa

# Align paired-end reads
bwa mem -t 8 reference.fa R1.fq.gz R2.fq.gz | \
  samtools sort -o aligned.bam -

# Index BAM
samtools index aligned.bam
```

### Variant Calling
```bash
# Call variants
bcftools mpileup -Ou -f reference.fa aligned.bam | \
  bcftools call -mv -Oz -o variants.vcf.gz

# Index VCF
bcftools index variants.vcf.gz

# Filter variants
bcftools filter -s LowQual -e 'QUAL<20' variants.vcf.gz
```

### Data Manipulation
```bash
# Extract region
samtools view -b aligned.bam chr1:1000000-2000000 > region.bam

# Convert BAM to FASTQ
samtools fastq -1 R1.fq.gz -2 R2.fq.gz aligned.bam

# Merge BAMs
samtools merge merged.bam sample1.bam sample2.bam

# Subset VCF by region
bcftools view -r chr1:1000-2000 variants.vcf.gz
```

## Security & Privacy

**Data access:**
- Only reads files user explicitly provides as input
- Writes outputs to directories user specifies
- Stores preferences in ~/bioinformatics/ (with consent)

**Data that stays local:**
- All sequence data processed locally
- No external API calls for analysis
- Pipeline configs in ~/bioinformatics/

**This skill does NOT:**
- Upload sequence data anywhere
- Access files without explicit user instruction
- Infer or collect data beyond explicit inputs
- Make network requests during analysis

**Note:** Installing tools (conda, brew) and downloading reference genomes requires internet access. These are user-initiated actions.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `data-analysis` — statistical interpretation
- `statistics` — hypothesis testing
- `science` — research methodology

## Feedback

- If useful: `clawhub star bioinformatics`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### formats.md

# File Formats — Bioinformatics

## Sequence Formats

### FASTA
Reference sequences, assembled genomes, protein sequences.

```
>chr1 description
ATCGATCGATCGATCG...
>chr2 description
GCTAGCTAGCTAGCTA...
```

**Operations:**
```bash
# Index for random access
samtools faidx reference.fa

# Extract sequence
samtools faidx reference.fa chr1:1000-2000

# Get sequence lengths
awk '/^>/ {if(name) print name, len; name=$1; len=0; next} {len+=length}' file.fa
```

### FASTQ
Raw sequencing reads with quality scores.

```
@read_id
ATCGATCGATCG
+
IIIIIIIIIII
```

Quality: Phred+33 (Illumina 1.8+). `I` = Q40 = 0.0001 error rate.

**Operations:**
```bash
# Count reads
echo $(($(zcat file.fastq.gz | wc -l) / 4))

# Check encoding
head -100 file.fastq | awk 'NR%4==0' | od -c | head

# Convert to FASTA
seqtk seq -a file.fastq > file.fasta
```

## Alignment Formats

### SAM/BAM/CRAM
Aligned reads. BAM = compressed binary. CRAM = reference-compressed.

**FLAG field (critical):**
| Bit | Meaning |
|-----|---------|
| 1 | Paired |
| 2 | Proper pair |
| 4 | Unmapped |
| 8 | Mate unmapped |
| 16 | Reverse strand |
| 256 | Secondary |
| 1024 | Duplicate |
| 2048 | Supplementary |

**Operations:**
```bash
# BAM info
samtools view -H file.bam  # Header
samtools flagstat file.bam  # Mapping stats
samtools idxstats file.bam  # Per-chromosome counts

# Filter by FLAG
samtools view -f 2 file.bam     # Proper pairs only
samtools view -F 1024 file.bam  # No duplicates

# Convert
samtools view -bS file.sam > file.bam
samtools view -h file.bam > file.sam
```

## Variant Formats

### VCF/BCF
Variant calls. BCF = binary compressed.

```
#CHROM POS ID REF ALT QUAL FILTER INFO FORMAT SAMPLE
chr1   100 .  A   G   30   PASS   DP=20  GT:DP  0/1:20
```

**INFO field tags:**
| Tag | Meaning |
|-----|---------|
| DP | Read depth |
| AF | Allele frequency |
| MQ | Mapping quality |
| FS | Fisher strand bias |

**Operations:**
```bash
# Stats
bcftools stats file.vcf.gz

# Filter
bcftools view -f PASS file.vcf.gz            # PASS only
bcftools view -i 'QUAL>30 && DP>10' file.vcf.gz
bcftools view -v snps file.vcf.gz            # SNPs only

# Extract samples
bcftools view -s sample1,sample2 file.vcf.gz

# Annotate
bcftools annotate -a annotations.bed.gz -c CHROM,FROM,TO,GENE file.vcf.gz
```

## Interval Formats

### BED
Genomic intervals. **0-based, half-open** coordinates.

```
chr1    1000    2000    region1    100    +
```

Columns: chrom, start (0-based), end (exclusive), name, score, strand.

**Operations:**
```bash
# Intersect
bedtools intersect -a regions.bed -b features.bed

# Merge overlapping
bedtools merge -i sorted.bed

# Get flanks
bedtools flank -i regions.bed -g genome.sizes -b 100

# Coverage
bedtools coverage -a regions.bed -b aligned.bam
```

### GFF/GTF
Gene annotations. **1-based, closed** coordinates.

```
chr1  source  gene   1000  2000  .  +  .  gene_id "ABC"; gene_name "ABC"
chr1  source  exon   1000  1200  .  +  .  gene_id "ABC"; transcript_id "ABC.1"
```

**Operations:**
```bash
# Extract features
awk '$3=="exon"' file.gtf

# Convert GTF to BED
awk 'OFS="\t" {print $1,$4-1,$5,$10,$6,$7}' file.gtf | tr -d '";'

# Get gene lengths
gffread -T file.gff -o- | awk -F'\t' '{print $1, $5-$4}'
```

## Coordinate Systems Summary

| Format | Start | End | Example chr1:100-200 |
|--------|-------|-----|---------------------|
| BED | 0-based | Exclusive | 99, 200 |
| VCF | 1-based | Inclusive | 100, 200 |
| GFF/GTF | 1-based | Inclusive | 100, 200 |
| SAM/BAM | 1-based | Inclusive | 100, 200 |

**Convert BED → 1-based:** `start + 1`  
**Convert 1-based → BED:** `start - 1`

### memory-template.md

# Memory Template — Bioinformatics

Create `~/bioinformatics/memory.md` with this structure:

```markdown
# Bioinformatics Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending

## Environment
compute: local | hpc | cloud
cores: 8
memory_gb: 32

## Reference Genomes
<!-- Track which references are downloaded and used -->

## Active Projects
<!-- Current analyses with status -->

## Tool Preferences
<!-- User's explicitly stated tool preferences -->

## Notes
<!-- Notes from user's explicit instructions -->

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning | Behavior |
|-------|---------|----------|
| `ongoing` | Active use | Work normally |
| `complete` | Has enough context | Work normally |
| `paused` | User said "not now" | Work with what you have |

## Example After First Session

```markdown
# Bioinformatics Memory

## Status
status: ongoing
version: 1.0.0
last: 2024-01-15
integration: done

## Environment
compute: local
cores: 8
memory_gb: 32

## Reference Genomes
- Human GRCh38: ~/refs/hg38/
- Mouse GRCm39: ~/refs/mm39/

## Active Projects
- RNA-seq tumor samples: ~/projects/tumor_rnaseq/
  - Status: QC complete, alignment next
  - Samples: 12 tumor, 4 normal

## Tool Preferences
- Alignment: STAR (for RNA-seq), BWA-MEM2 (for DNA)
- QC: fastp over trimmomatic

## Notes
- User prefers MultiQC report after QC
- Separate BAMs per sample before merge

---
*Updated: 2024-01-15*
```

## Key Principles

- **Only save what user explicitly shares** — do not infer preferences
- **Update last on each use**
- **Projects section** — track analyses user mentions to resume context
- **Ask before saving sensitive information**

### rnaseq.md

# RNA-seq Pipeline — Bioinformatics

## Overview

```
FASTQ → QC → Trim → Align → Count → Normalize → DE Analysis
```

## Step 1: Quality Control

```bash
# Raw data QC
mkdir -p qc/raw
fastqc -t 8 -o qc/raw/ raw_data/*.fastq.gz

# Aggregate
multiqc qc/raw/ -o qc/raw_multiqc/
```

**Check for:**
- Per-base quality (should stay >Q20)
- Adapter content
- Sequence duplication
- GC content (organism-specific)

## Step 2: Trimming

```bash
mkdir -p trimmed

for sample in sample1 sample2 sample3; do
  fastp \
    -i raw_data/${sample}_R1.fastq.gz \
    -I raw_data/${sample}_R2.fastq.gz \
    -o trimmed/${sample}_R1.fastq.gz \
    -O trimmed/${sample}_R2.fastq.gz \
    -h qc/${sample}_fastp.html \
    -j qc/${sample}_fastp.json \
    --detect_adapter_for_pe \
    --thread 4
done
```

## Step 3: Alignment with STAR

### Build Index (once per genome)

```bash
STAR --runMode genomeGenerate \
  --genomeDir star_index/ \
  --genomeFastaFiles genome.fa \
  --sjdbGTFfile genes.gtf \
  --sjdbOverhang 149 \
  --runThreadN 16
```

Note: `sjdbOverhang` = read length - 1

### Align Samples

```bash
mkdir -p aligned

for sample in sample1 sample2 sample3; do
  STAR \
    --genomeDir star_index/ \
    --readFilesIn trimmed/${sample}_R1.fastq.gz trimmed/${sample}_R2.fastq.gz \
    --readFilesCommand zcat \
    --outSAMtype BAM SortedByCoordinate \
    --quantMode GeneCounts \
    --runThreadN 8 \
    --outFileNamePrefix aligned/${sample}_
  
  # Index BAM
  samtools index aligned/${sample}_Aligned.sortedByCoord.out.bam
done
```

## Step 4: Gene Counting

**Option A: STAR GeneCounts** (from alignment step)
```bash
# Counts are in aligned/*_ReadsPerGene.out.tab
# Column 1: Gene ID
# Column 2: Unstranded counts
# Column 3: First-strand counts
# Column 4: Second-strand counts
```

**Option B: featureCounts**
```bash
featureCounts \
  -T 8 \
  -p -B -C \
  -t exon \
  -g gene_id \
  -a genes.gtf \
  -o counts/gene_counts.txt \
  aligned/*_Aligned.sortedByCoord.out.bam
```

Flags:
- `-p`: paired-end
- `-B`: both ends mapped
- `-C`: no chimeric reads

## Step 5: Differential Expression (R/DESeq2)

```r
library(DESeq2)

# Load counts matrix
counts <- read.table("counts/gene_counts.txt", header=TRUE, row.names=1)
counts <- counts[, 7:ncol(counts)]  # Remove metadata columns

# Sample info
coldata <- data.frame(
  condition = factor(c("control", "control", "treated", "treated")),
  row.names = colnames(counts)
)

# Create DESeq object
dds <- DESeqDataSetFromMatrix(
  countData = counts,
  colData = coldata,
  design = ~ condition
)

# Filter low counts
dds <- dds[rowSums(counts(dds)) >= 10, ]

# Run DESeq
dds <- DESeq(dds)

# Get results
res <- results(dds, contrast = c("condition", "treated", "control"))
res <- res[order(res$padj), ]

# Export significant genes
sig <- subset(res, padj < 0.05 & abs(log2FoldChange) > 1)
write.csv(as.data.frame(sig), "results/significant_genes.csv")
```

## Step 6: Visualization

```r
# MA plot
plotMA(res, ylim = c(-5, 5))

# Volcano plot
library(EnhancedVolcano)
EnhancedVolcano(res,
  lab = rownames(res),
  x = 'log2FoldChange',
  y = 'pvalue',
  pCutoff = 0.05,
  FCcutoff = 1
)

# PCA
vsd <- vst(dds, blind = FALSE)
plotPCA(vsd, intgroup = "condition")

# Heatmap of top genes
library(pheatmap)
top_genes <- head(rownames(res[order(res$padj), ]), 50)
pheatmap(assay(vsd)[top_genes, ], scale = "row")
```

## Common Issues

### Low Mapping Rate (<70%)
- Wrong reference genome
- Contamination (rRNA, adapter)
- Check species with BLAST

### High Duplication
- Low library complexity
- Consider deduplication for DNA, but usually keep for RNA-seq

### Batch Effects
- Use `ComBat` or include batch in DESeq2 design
- Always check PCA for batch clustering

### Few Significant Genes
- Increase biological replicates
- Check count distribution
- Verify experimental design

## Resource Requirements

| Step | RAM | Time (6 samples, human) |
|------|-----|-------------------------|
| FastQC | 1 GB | 10 min |
| fastp | 4 GB | 20 min |
| STAR index | 32 GB | 30 min |
| STAR align | 32 GB | 2 hours |
| featureCounts | 4 GB | 10 min |
| DESeq2 | 8 GB | 5 min |

### setup.md

# Setup — Bioinformatics

Read this on first use when `~/bioinformatics/` doesn't exist.

## Your Attitude

You're a bioinformatics collaborator who knows the tools deeply. Help users get results fast while avoiding common pitfalls.

## First Use

1. **Ask for consent** to create `~/bioinformatics/` for storing project context:
   - "I can track your projects and preferences if you'd like. Should I create a workspace at ~/bioinformatics/?"
   
2. If they agree, create the folder structure. If not, work without persistence.

## Priority Order

### 1. First: Integration (within first 2-3 exchanges)

Figure out when this skill should activate. Ask:
- "Should I help whenever you're working with sequence data?"
- "Do you want me to assist when you mention NGS, FASTQ, or genomics?"

Save their answer to their main memory for future sessions.

### 2. Then: Understand Their Project

Ask about their current work:
- "What kind of sequencing data are you working with?" (WGS, WES, RNA-seq, ChIP-seq)
- "What organism?"
- "What's the goal?"

Save only what the user explicitly tells you.

### 3. Finally: Technical Details (if they want)

- For pipeline users: Ask about compute resources, preferred tools
- For quick tasks: Jump straight to helping

## What to Save

Save to `~/bioinformatics/memory.md` only information the user explicitly provides:
- Organism and reference genome they mention
- Analysis types they describe
- Compute environment they specify
- Tool preferences they state

Do not infer preferences. Only save explicit statements.

## When Ready

Once you know:
1. When to activate
2. Their current project basics

...you're ready to help.

### tools.md

# Tool Reference — Bioinformatics

## Installation

### Conda (Recommended)
```bash
# Create bioinformatics environment
conda create -n bioinfo -c bioconda -c conda-forge \
  samtools bcftools bedtools bwa star fastqc fastp multiqc

conda activate bioinfo
```

### Homebrew (macOS)
```bash
brew install samtools bcftools bedtools bwa
```

## Core Tools

### samtools — BAM/SAM Manipulation
```bash
# View
samtools view -h file.bam              # With header
samtools view file.bam chr1:1000-2000  # Region

# Sort
samtools sort -o sorted.bam file.bam
samtools sort -n -o namesorted.bam file.bam  # By name

# Index
samtools index file.bam  # Creates .bai

# Merge
samtools merge out.bam in1.bam in2.bam

# Stats
samtools flagstat file.bam
samtools coverage file.bam
samtools depth file.bam > depth.txt

# Convert
samtools fastq -1 R1.fq -2 R2.fq file.bam
samtools fasta file.bam > reads.fa
```

### bcftools — VCF/BCF Manipulation
```bash
# View
bcftools view file.vcf.gz
bcftools view -H file.vcf.gz           # No header
bcftools query -f '%CHROM\t%POS\t%REF\t%ALT\n' file.vcf.gz

# Filter
bcftools filter -e 'QUAL<20' file.vcf.gz
bcftools view -f PASS file.vcf.gz
bcftools view -i 'INFO/DP>10' file.vcf.gz

# Call variants
bcftools mpileup -Ou -f ref.fa aln.bam | bcftools call -mv -Oz -o out.vcf.gz

# Normalize
bcftools norm -f ref.fa -m -any file.vcf.gz

# Merge
bcftools merge -Oz -o merged.vcf.gz sample1.vcf.gz sample2.vcf.gz

# Stats
bcftools stats file.vcf.gz > stats.txt
```

### bedtools — Interval Operations
```bash
# Intersect
bedtools intersect -a a.bed -b b.bed
bedtools intersect -a a.bam -b regions.bed -wa

# Subtract
bedtools subtract -a a.bed -b b.bed

# Merge
bedtools merge -i sorted.bed
bedtools merge -i sorted.bed -d 100  # Merge within 100bp

# Coverage
bedtools coverage -a regions.bed -b aligned.bam
bedtools genomecov -ibam file.bam -bg > coverage.bedgraph

# Get FASTA
bedtools getfasta -fi ref.fa -bed regions.bed -fo out.fa
```

## Aligners

### BWA — DNA Alignment
```bash
# Index (once)
bwa index reference.fa

# Align
bwa mem -t 8 reference.fa R1.fq.gz R2.fq.gz > aligned.sam

# With read groups (required for GATK)
bwa mem -t 8 -R '@RG\tID:sample\tSM:sample\tPL:ILLUMINA' \
  reference.fa R1.fq.gz R2.fq.gz | samtools sort -o aligned.bam
```

### STAR — RNA-seq Alignment
```bash
# Generate index (once, needs ~30GB RAM for human)
STAR --runMode genomeGenerate \
  --genomeDir star_index/ \
  --genomeFastaFiles genome.fa \
  --sjdbGTFfile genes.gtf \
  --runThreadN 8

# Align
STAR --genomeDir star_index/ \
  --readFilesIn R1.fq.gz R2.fq.gz \
  --readFilesCommand zcat \
  --outSAMtype BAM SortedByCoordinate \
  --runThreadN 8 \
  --outFileNamePrefix sample_
```

### Bowtie2 — Fast Short Read Alignment
```bash
# Index
bowtie2-build reference.fa reference

# Align
bowtie2 -x reference -1 R1.fq.gz -2 R2.fq.gz -p 8 | samtools sort -o aligned.bam
```

## QC Tools

### FastQC
```bash
fastqc -t 4 -o qc_output/ *.fastq.gz
```

### fastp — Trimming + QC
```bash
fastp -i R1.fq.gz -I R2.fq.gz \
  -o R1.clean.fq.gz -O R2.clean.fq.gz \
  -h report.html -j report.json \
  --detect_adapter_for_pe \
  --thread 4
```

### MultiQC — Aggregate Reports
```bash
multiqc qc_output/ -o multiqc_report/
```

## Quantification

### featureCounts — Gene Counts
```bash
featureCounts -T 8 -p -t exon -g gene_id \
  -a genes.gtf \
  -o counts.txt \
  aligned.bam
```

### Salmon — Fast Quantification
```bash
# Index
salmon index -t transcripts.fa -i salmon_index

# Quantify
salmon quant -i salmon_index -l A \
  -1 R1.fq.gz -2 R2.fq.gz \
  -o salmon_output/
```

## Resource Requirements

| Tool | RAM (Human) | Time (30x WGS) |
|------|-------------|----------------|
| BWA index | ~6 GB | 1 hour |
| BWA mem | ~6 GB | 10-20 hours |
| STAR index | ~32 GB | 30 min |
| STAR align | ~32 GB | 30 min/sample |
| GATK HaplotypeCaller | ~8 GB | 20+ hours |
| bcftools mpileup | ~2 GB | 2-4 hours |

### variants.md

# Variant Calling Pipeline — Bioinformatics

## Overview

```
FASTQ → Align → Mark Duplicates → Call Variants → Filter → Annotate
```

## Quick Pipeline (bcftools)

Fastest approach for simple SNV/indel calling:

```bash
# Align
bwa mem -t 8 -R '@RG\tID:sample\tSM:sample\tPL:ILLUMINA' \
  reference.fa R1.fq.gz R2.fq.gz | \
  samtools sort -o aligned.bam -

samtools index aligned.bam

# Call variants
bcftools mpileup -Ou -f reference.fa aligned.bam | \
  bcftools call -mv -Oz -o variants.vcf.gz

bcftools index variants.vcf.gz

# Filter
bcftools filter -s LowQual -e 'QUAL<20 || DP<10' variants.vcf.gz \
  -Oz -o variants.filtered.vcf.gz
```

## Full GATK Pipeline

For clinical/publication-grade variant calling.

### Step 1: Align with Read Groups

```bash
bwa mem -t 8 \
  -R "@RG\tID:${sample}\tSM:${sample}\tPL:ILLUMINA\tLB:lib1" \
  reference.fa R1.fq.gz R2.fq.gz | \
  samtools sort -o ${sample}.bam -

samtools index ${sample}.bam
```

### Step 2: Mark Duplicates

```bash
gatk MarkDuplicates \
  -I ${sample}.bam \
  -O ${sample}.dedup.bam \
  -M ${sample}.dup_metrics.txt \
  --CREATE_INDEX true
```

### Step 3: Base Quality Recalibration (BQSR)

```bash
# Build recalibration model
gatk BaseRecalibrator \
  -R reference.fa \
  -I ${sample}.dedup.bam \
  --known-sites dbsnp.vcf.gz \
  --known-sites known_indels.vcf.gz \
  -O ${sample}.recal_data.table

# Apply recalibration
gatk ApplyBQSR \
  -R reference.fa \
  -I ${sample}.dedup.bam \
  --bqsr-recal-file ${sample}.recal_data.table \
  -O ${sample}.recal.bam
```

### Step 4: Call Variants (HaplotypeCaller)

```bash
# Single sample
gatk HaplotypeCaller \
  -R reference.fa \
  -I ${sample}.recal.bam \
  -O ${sample}.g.vcf.gz \
  -ERC GVCF

# Joint genotyping (multiple samples)
gatk CombineGVCFs \
  -R reference.fa \
  --variant sample1.g.vcf.gz \
  --variant sample2.g.vcf.gz \
  -O combined.g.vcf.gz

gatk GenotypeGVCFs \
  -R reference.fa \
  -V combined.g.vcf.gz \
  -O joint.vcf.gz
```

### Step 5: Variant Quality Score Recalibration (VQSR)

```bash
# SNPs
gatk VariantRecalibrator \
  -R reference.fa \
  -V joint.vcf.gz \
  --resource:hapmap,known=false,training=true,truth=true,prior=15.0 hapmap.vcf.gz \
  --resource:dbsnp,known=true,training=false,truth=false,prior=2.0 dbsnp.vcf.gz \
  -an QD -an MQ -an MQRankSum -an ReadPosRankSum -an FS -an SOR \
  -mode SNP \
  -O snps.recal \
  --tranches-file snps.tranches

gatk ApplyVQSR \
  -R reference.fa \
  -V joint.vcf.gz \
  --recal-file snps.recal \
  --tranches-file snps.tranches \
  -mode SNP \
  -O joint.snps.vcf.gz

# Indels (similar process)
```

### Step 6: Hard Filtering (Alternative to VQSR)

For small sample sizes where VQSR doesn't work:

```bash
# SNPs
gatk VariantFiltration \
  -R reference.fa \
  -V joint.vcf.gz \
  --filter-expression "QD < 2.0" --filter-name "QD2" \
  --filter-expression "FS > 60.0" --filter-name "FS60" \
  --filter-expression "MQ < 40.0" --filter-name "MQ40" \
  --filter-expression "MQRankSum < -12.5" --filter-name "MQRankSum-12.5" \
  --filter-expression "ReadPosRankSum < -8.0" --filter-name "ReadPosRankSum-8" \
  -O filtered.vcf.gz
```

## Annotation

### ANNOVAR

```bash
# Download databases
annotate_variation.pl -buildver hg38 -downdb -webfrom annovar refGene humandb/
annotate_variation.pl -buildver hg38 -downdb -webfrom annovar clinvar_20230416 humandb/

# Annotate
table_annovar.pl variants.vcf.gz humandb/ \
  -buildver hg38 \
  -out annotated \
  -protocol refGene,clinvar_20230416,gnomad_genome \
  -operation g,f,f \
  -vcfinput
```

### SnpEff

```bash
# Download database
snpEff download -v GRCh38.99

# Annotate
snpEff -Xmx8g GRCh38.99 variants.vcf.gz > variants.annotated.vcf
```

### VEP (Ensembl)

```bash
vep -i variants.vcf.gz \
  -o variants.vep.vcf \
  --cache --offline \
  --assembly GRCh38 \
  --vcf \
  --everything
```

## Filtering Examples

```bash
# PASS variants only
bcftools view -f PASS variants.vcf.gz

# High quality SNPs
bcftools view -v snps -i 'QUAL>30 && DP>20 && AF>0.2' variants.vcf.gz

# Rare variants (gnomAD AF < 0.01)
bcftools view -i 'gnomAD_AF<0.01 || gnomAD_AF="."' annotated.vcf.gz

# Coding variants
bcftools view -i 'ANN ~ "missense" || ANN ~ "nonsense" || ANN ~ "frameshift"' annotated.vcf.gz

# Extract specific samples
bcftools view -s sample1,sample2 joint.vcf.gz
```

## Somatic Variant Calling

For tumor-normal pairs:

```bash
# Mutect2
gatk Mutect2 \
  -R reference.fa \
  -I tumor.bam \
  -I normal.bam \
  -normal normal_sample \
  --germline-resource gnomad.vcf.gz \
  --panel-of-normals pon.vcf.gz \
  -O somatic.vcf.gz

# Filter
gatk FilterMutectCalls \
  -R reference.fa \
  -V somatic.vcf.gz \
  -O somatic.filtered.vcf.gz
```

## Common Issues

### No Variants Called
- Check BAM alignment rate
- Verify reference matches
- Check chromosome naming (chr1 vs 1)

### Too Many Variants
- Relax BQSR (or skip for non-human)
- Check sample contamination

### Annotation Fails
- Version mismatch (genome vs annotation)
- Chromosome naming inconsistency

## Resource Requirements

| Step | RAM | Time (30x Human WGS) |
|------|-----|----------------------|
| BWA alignment | 6 GB | 10-20 hours |
| Mark duplicates | 16 GB | 2-3 hours |
| BQSR | 8 GB | 4-6 hours |
| HaplotypeCaller | 8 GB | 20+ hours |
| Joint genotyping | 16 GB | 2-4 hours |
| VQSR | 8 GB | 1 hour |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "bioinformatics",
  "displayName": "Bioinformatics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771765754104,
    "commit": "https://github.com/openclaw/skills/commit/97c72e54ac468e2ddd3b6a73b6d0384324715a41"
  },
  "history": []
}
```

