---
name: python-dataviz
description: Professional data visualization using Python (matplotlib, seaborn, plotly). Create publication-quality static charts, statistical visualizations, and interactive plots. Use when generating charts/graphs/plots from data, creating infographics with data components, or producing scientific/statistical visualizations. Supports PNG/SVG (static) and HTML (interactive) export.
---

# Python Data Visualization

Create professional charts, graphs, and statistical visualizations using Python's leading libraries.

## Libraries & Use Cases

**matplotlib** - Static plots, publication-quality, full control
- Bar, line, scatter, pie, histogram, heatmap
- Multi-panel figures, subplots
- Custom styling, annotations
- Export: PNG, SVG, PDF

**seaborn** - Statistical visualizations, beautiful defaults
- Distribution plots (violin, box, kde, histogram)
- Categorical plots (bar, count, swarm, box)
- Relationship plots (scatter, line, regression)
- Matrix plots (heatmap, clustermap)
- Built on matplotlib, integrates seamlessly

**plotly** - Interactive charts, web-friendly
- Hover tooltips, zoom, pan
- 3D plots, animations
- Dashboards via Dash framework
- Export: HTML, PNG (requires kaleido)

## Quick Start

### Setup Environment

```bash
cd skills/python-dataviz
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

### Create a Chart

```python
import matplotlib.pyplot as plt
import numpy as np

# Data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Plot
plt.figure(figsize=(10, 6))
plt.plot(x, y, linewidth=2, color='#667eea')
plt.title('Sine Wave', fontsize=16, fontweight='bold')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.grid(alpha=0.3)
plt.tight_layout()

# Export
plt.savefig('output.png', dpi=300, bbox_inches='tight')
plt.savefig('output.svg', bbox_inches='tight')
```

## Chart Selection Guide

**Distribution/Statistical:**
- Histogram → `plt.hist()` or `sns.histplot()`
- Box plot → `sns.boxplot()`
- Violin plot → `sns.violinplot()`
- KDE → `sns.kdeplot()`

**Comparison:**
- Bar chart → `plt.bar()` or `sns.barplot()`
- Grouped bar → `sns.barplot(hue=...)`
- Horizontal bar → `plt.barh()` or `sns.barplot(orient='h')`

**Relationship:**
- Scatter → `plt.scatter()` or `sns.scatterplot()`
- Line → `plt.plot()` or `sns.lineplot()`
- Regression → `sns.regplot()` or `sns.lmplot()`

**Heatmaps:**
- Correlation matrix → `sns.heatmap(df.corr())`
- 2D data → `plt.imshow()` or `sns.heatmap()`

**Interactive:**
- Any plotly chart → `plotly.express` or `plotly.graph_objects`
- See references/plotly-examples.md

## Best Practices

### 1. Figure Size & DPI
```python
plt.figure(figsize=(10, 6))  # Width x Height in inches
plt.savefig('output.png', dpi=300)  # Publication: 300 dpi, Web: 72-150 dpi
```

### 2. Color Palettes
```python
# Seaborn palettes (works with matplotlib too)
import seaborn as sns
sns.set_palette("husl")  # Colorful
sns.set_palette("muted")  # Soft
sns.set_palette("deep")  # Bold

# Custom colors
colors = ['#667eea', '#764ba2', '#f6ad55', '#4299e1']
```

### 3. Styling
```python
# Use seaborn styles even for matplotlib
import seaborn as sns
sns.set_theme()  # Better defaults
sns.set_style("whitegrid")  # Options: whitegrid, darkgrid, white, dark, ticks

# Or matplotlib styles
plt.style.use('ggplot')  # Options: ggplot, seaborn, bmh, fivethirtyeight
```

### 4. Multiple Subplots
```python
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes[0, 0].plot(x, y1)
axes[0, 1].plot(x, y2)
# etc.
plt.tight_layout()  # Prevent label overlap
```

### 5. Export Formats
```python
# PNG for sharing/embedding (raster)
plt.savefig('chart.png', dpi=300, bbox_inches='tight', transparent=False)

# SVG for editing/scaling (vector)
plt.savefig('chart.svg', bbox_inches='tight')

# For plotly (interactive)
import plotly.express as px
fig = px.scatter(df, x='col1', y='col2')
fig.write_html('chart.html')
```

## Advanced Topics

See references/ for detailed guides:

- **Color theory & palettes**: references/colors.md
- **Statistical plots**: references/statistical.md
- **Plotly interactive charts**: references/plotly-examples.md
- **Multi-panel layouts**: references/layouts.md

## Example Scripts

See scripts/ for ready-to-use examples:

- `scripts/bar_chart.py` - Bar and grouped bar charts
- `scripts/line_chart.py` - Line plots with multiple series
- `scripts/scatter_plot.py` - Scatter plots with regression
- `scripts/heatmap.py` - Correlation heatmaps
- `scripts/distribution.py` - Histograms, KDE, violin plots
- `scripts/interactive.py` - Plotly interactive charts

## Common Patterns

### Data from CSV
```python
import pandas as pd
df = pd.read_csv('data.csv')

# Plot with pandas (uses matplotlib)
df.plot(x='date', y='value', kind='line', figsize=(10, 6))
plt.savefig('output.png', dpi=300)

# Or with seaborn for better styling
sns.lineplot(data=df, x='date', y='value')
plt.savefig('output.png', dpi=300)
```

### Dictionary Data
```python
data = {'Category A': 25, 'Category B': 40, 'Category C': 15}

# Matplotlib
plt.bar(data.keys(), data.values())
plt.savefig('output.png', dpi=300)

# Seaborn (convert to DataFrame)
import pandas as pd
df = pd.DataFrame(list(data.items()), columns=['Category', 'Value'])
sns.barplot(data=df, x='Category', y='Value')
plt.savefig('output.png', dpi=300)
```

### NumPy Arrays
```python
import numpy as np

x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y)
plt.savefig('output.png', dpi=300)
```

## Troubleshooting

**"No module named matplotlib"**
```bash
cd skills/python-dataviz
source .venv/bin/activate
pip install -r requirements.txt
```

**Blank output / "Figure is empty"**
- Check that `plt.savefig()` comes AFTER plotting commands
- Use `plt.show()` for interactive viewing during development

**Labels cut off**
```python
plt.tight_layout()  # Add before plt.savefig()
# Or
plt.savefig('output.png', bbox_inches='tight')
```

**Low resolution output**
```python
plt.savefig('output.png', dpi=300)  # Not 72 or 100
```

## Environment

The skill includes a venv with all dependencies. Always activate before use:

```bash
cd /home/matt/.openclaw/workspace/skills/python-dataviz
source .venv/bin/activate
```

Dependencies: matplotlib, seaborn, plotly, pandas, numpy, kaleido (for plotly static export)

## [Additional Markdown]

### README.md

# Python Data Visualization Skill for OpenClaw

Professional data visualization using Python's leading visualization libraries (matplotlib, seaborn, plotly).

## Overview

Create publication-quality static charts, statistical visualizations, and interactive plots for OpenClaw agents. This skill provides comprehensive examples and best practices for data-driven graphics.

## Features

### Static Visualizations (matplotlib + seaborn)
- Bar charts (simple, grouped, horizontal, stacked)
- Line plots (single/multiple series, time series, confidence intervals)
- Scatter plots (simple, regression, categorical, bubble)
- Heatmaps (simple, correlation matrices, labeled, diverging)
- Distribution plots (histogram, KDE, box, violin)
- Publication-quality export (PNG, SVG, PDF at 300 DPI)

### Interactive Visualizations (plotly)
- Hover tooltips, zoom, pan
- 3D plots and animations
- Export to HTML or PNG

### Included Resources
- **6 example scripts** - Ready-to-run demonstrations
- **2 reference guides** - Color theory and statistical visualization best practices
- **SKILL.md** - Comprehensive OpenClaw skill guide

## Installation

### For OpenClaw Users

```bash
# Via ClawHub
clawhub install python-dataviz

# Or manually
cd ~/.openclaw/workspace/skills
unzip python-dataviz.skill
```

### Setup Environment

**With pip:**
```bash
cd ~/.openclaw/workspace/skills/python-dataviz
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

**With uv (faster):**
```bash
cd ~/.openclaw/workspace/skills/python-dataviz
uv venv
source .venv/bin/activate
uv pip install .
```

## Quick Start

### Run Example Scripts

```bash
cd ~/.openclaw/workspace/skills/python-dataviz
source .venv/bin/activate

# Generate all bar chart variations
python scripts/bar_chart.py

# Generate interactive HTML charts
python scripts/interactive.py

# Generate distribution plots
python scripts/distribution.py
```

### Create Your Own

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Set professional style
sns.set_theme(style="whitegrid")

# Your data
data = {'Category A': 45, 'Category B': 62, 'Category C': 38}

# Create chart
plt.figure(figsize=(10, 6))
plt.bar(data.keys(), data.values(), color='#667eea', alpha=0.8)
plt.title('My Chart', fontsize=16, fontweight='bold')
plt.ylabel('Values', fontsize=12)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()

# Export
plt.savefig('output.png', dpi=300, bbox_inches='tight')
```

## Use Cases

### When to Use This Skill
- ✅ Data-driven charts from CSV, Excel, databases
- ✅ Statistical analysis and visualizations
- ✅ Complex datasets with multiple series
- ✅ Publication-quality graphics (papers, reports)
- ✅ Interactive web-ready charts

### When to Use SVG Instead
- ✅ Simple infographics
- ✅ Design-heavy graphics
- ✅ Full control over every visual element
- ✅ No data processing needed

## Example Output

The skill can generate professional charts like:
- Sales analysis dashboards
- Statistical distribution comparisons
- Correlation heatmaps
- Time series with confidence intervals
- Interactive 3D visualizations

See `scripts/` directory for complete examples.

## Documentation

- **SKILL.md** - OpenClaw skill guide (library comparison, chart selection, troubleshooting)
- **references/colors.md** - Color palettes, accessibility, best practices
- **references/statistical.md** - Statistical visualization patterns and anti-patterns

## Dependencies

- matplotlib >= 3.8.0
- seaborn >= 0.13.0
- plotly >= 5.18.0
- pandas >= 2.1.0
- numpy >= 1.26.0
- kaleido >= 0.2.1

## Contributing

This is an OpenClaw skill designed for AI agents. For issues or improvements:

1. Open an issue on GitHub
2. Publish improvements via ClawHub
3. Submit a pull request

## License

MIT License - See LICENSE file for details

## Author

Created for the OpenClaw ecosystem. Published on [ClawHub](https://clawhub.com).

## Links

- [OpenClaw Documentation](https://docs.openclaw.ai)
- [ClawHub](https://clawhub.com)
- [OpenClaw Discord](https://discord.com/invite/clawd)

### references/colors.md

# Color Theory & Palettes

## Built-in Color Palettes

### Seaborn Palettes
```python
import seaborn as sns

# Qualitative (categorical data)
sns.set_palette("deep")      # Bold, saturated
sns.set_palette("muted")     # Soft, less saturated
sns.set_palette("bright")    # Vibrant
sns.set_palette("pastel")    # Light, washed
sns.set_palette("dark")      # Dark, muted

# Sequential (ordered data, low to high)
sns.color_palette("Blues")
sns.color_palette("Greens")
sns.color_palette("rocket")  # Modern gradient

# Diverging (data with meaningful center)
sns.color_palette("coolwarm")  # Blue-white-red
sns.color_palette("RdBu_r")    # Red-blue reversed
sns.color_palette("vlag")      # Modern diverging
```

### Matplotlib Colormaps
```python
plt.imshow(data, cmap='viridis')  # Default, colorblind-safe
plt.imshow(data, cmap='plasma')   # Purple-orange
plt.imshow(data, cmap='magma')    # Black-white
plt.imshow(data, cmap='cividis')  # Colorblind-optimized
```

## Custom Color Schemes

### Brand Colors
```python
# Define palette
brand_colors = {
    'primary': '#667eea',
    'secondary': '#764ba2',
    'accent': '#f6ad55',
    'success': '#48bb78',
    'warning': '#ed8936',
    'danger': '#fc8181'
}

# Use in plots
plt.plot(x, y, color=brand_colors['primary'])
sns.set_palette(list(brand_colors.values()))
```

### Gradients
```python
# Linear gradient
from matplotlib.colors import LinearSegmentedColormap

colors = ['#667eea', '#764ba2', '#f093fb']
n_bins = 100
cmap = LinearSegmentedColormap.from_list('custom', colors, N=n_bins)

plt.imshow(data, cmap=cmap)
```

## Accessibility

### Colorblind-Safe Palettes
```python
# Recommended palettes
sns.set_palette("colorblind")  # Safe for most color blindness
sns.color_palette("crest")     # Sequential, accessible
sns.color_palette("icefire")   # Diverging, accessible

# Avoid: red-green combinations
# Use: blue-orange, purple-green instead
```

### High Contrast
```python
# For presentations/dashboards
high_contrast = ['#000000', '#E69F00', '#56B4E9', '#009E73', 
                '#F0E442', '#0072B2', '#D55E00', '#CC79A7']
sns.set_palette(high_contrast)
```

## Color Psychology

- **Blue** (#4299e1): Trust, stability, data (most common in dataviz)
- **Green** (#48bb78): Growth, success, positive
- **Red** (#fc8181): Warning, danger, negative
- **Orange** (#ed8936): Energy, attention
- **Purple** (#9f7aea): Creativity, luxury
- **Yellow** (#f6e05e): Optimism, caution (hard to read, use sparingly)

## Best Practices

1. **Limit colors**: 3-5 for categorical data
2. **Meaningful colors**: Red for negative, green for positive
3. **Consistency**: Same color = same category across charts
4. **Contrast**: Ensure readability against background
5. **Print-safe**: Test in grayscale if printing

## Quick Reference

```python
# Categorical (distinct items)
sns.set_palette("husl", n_colors=8)  # Evenly spaced hues

# Sequential (ordered intensity)
sns.color_palette("YlOrRd", as_cmap=True)

# Diverging (centered around zero)
sns.color_palette("RdBu_r", as_cmap=True)

# Custom hex codes
custom = ['#667eea', '#764ba2', '#f6ad55', '#4299e1']
sns.set_palette(custom)
```

### references/statistical.md

# Statistical Visualizations

## Distribution Analysis

### Histogram vs KDE
```python
# Histogram: exact counts
sns.histplot(data, bins=30, kde=False)

# KDE: smooth density estimate
sns.kdeplot(data, fill=True)

# Combined: best of both
sns.histplot(data, bins=30, kde=True)
```

### Box Plot vs Violin Plot
```python
# Box plot: quartiles + outliers (compact)
sns.boxplot(data=df, x='category', y='value')

# Violin plot: full distribution shape (more info)
sns.violinplot(data=df, x='category', y='value')

# Combine: box inside violin
sns.violinplot(data=df, x='category', y='value', inner='box')
```

## Relationship Analysis

### Scatter with Regression
```python
# Simple linear regression
sns.regplot(x='x', y='y', data=df)

# Polynomial regression (order=2 for quadratic)
sns.regplot(x='x', y='y', data=df, order=2)

# Lowess smoother (non-parametric)
sns.regplot(x='x', y='y', data=df, lowess=True)
```

### Correlation Matrices
```python
# Compute correlation
corr = df.corr()

# Visualize
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)

# Mask upper triangle (avoid duplication)
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, cmap='coolwarm', center=0)
```

## Categorical Comparisons

### Count Plot
```python
# Bar chart of value counts
sns.countplot(data=df, x='category', order=df['category'].value_counts().index)
```

### Point Plot (Mean + CI)
```python
# Shows mean with confidence interval
sns.pointplot(data=df, x='category', y='value', ci=95)
```

### Strip Plot + Box Plot
```python
# Show individual points + distribution
sns.boxplot(data=df, x='category', y='value', color='lightgray')
sns.stripplot(data=df, x='category', y='value', color='black', alpha=0.5)
```

## Multi-Variable Analysis

### Pair Plot (Scatter Matrix)
```python
# All pairwise relationships
sns.pairplot(df, hue='category')
```

### Joint Plot (Bivariate)
```python
# Scatter + marginal distributions
sns.jointplot(data=df, x='var1', y='var2', kind='scatter')
sns.jointplot(data=df, x='var1', y='var2', kind='hex')    # Hexbin
sns.jointplot(data=df, x='var1', y='var2', kind='kde')    # 2D KDE
sns.jointplot(data=df, x='var1', y='var2', kind='reg')    # With regression
```

### Facet Grid (Small Multiples)
```python
# Multiple subplots by category
g = sns.FacetGrid(df, col='category', row='subcategory', height=4)
g.map(sns.histplot, 'value')
g.add_legend()
```

## Time Series

### Trend Lines
```python
# Rolling average
df['rolling_mean'] = df['value'].rolling(window=7).mean()
plt.plot(df['date'], df['value'], alpha=0.3, label='Raw')
plt.plot(df['date'], df['rolling_mean'], linewidth=2, label='7-day avg')
```

### Confidence Intervals
```python
# Compute stats
mean = df.groupby('date')['value'].mean()
std = df.groupby('date')['value'].std()

# Plot
plt.plot(mean.index, mean.values, linewidth=2)
plt.fill_between(mean.index, mean - std, mean + std, alpha=0.2)
```

## Statistical Annotations

### Significance Stars
```python
from scipy import stats

# T-test
t_stat, p_value = stats.ttest_ind(group1, group2)

# Annotate
if p_value < 0.001:
    sig = '***'
elif p_value < 0.01:
    sig = '**'
elif p_value < 0.05:
    sig = '*'
else:
    sig = 'ns'

plt.text(x, y, sig, fontsize=16)
```

### Summary Statistics
```python
# Add text box with stats
from matplotlib.patches import Rectangle

stats_text = f"Mean: {data.mean():.2f}\nSD: {data.std():.2f}\nN: {len(data)}"
plt.text(0.95, 0.95, stats_text, transform=plt.gca().transAxes,
        verticalalignment='top', horizontalalignment='right',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
```

## Best Practices

1. **Show uncertainty**: Include confidence intervals or error bars
2. **Report sample size**: Indicate n in title or legend
3. **Test assumptions**: Check normality before parametric tests
4. **Multiple comparisons**: Adjust p-values (Bonferroni, FDR)
5. **Effect size**: Report Cohen's d, not just p-values
6. **Raw data**: Show points when n < 100

## Common Pitfalls

❌ **Bar charts for means**: Use box/violin plots instead (show distribution)
❌ **Pie charts for >5 categories**: Use bar chart
❌ **Dual y-axes**: Misleading, avoid when possible
❌ **3D charts**: Harder to read, stick to 2D
❌ **Truncated y-axis**: Can exaggerate differences (use with caution)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "matthew-a-gordon",
  "slug": "python-dataviz",
  "displayName": "Python Dataviz",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771185866743,
    "commit": "https://github.com/openclaw/skills/commit/b46ae9597d13fdcdab3c92e0ea4e83c5fcba0cbb"
  },
  "history": []
}
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "python-dataviz"
version = "1.0.0"
description = "Professional data visualization skill for OpenClaw using matplotlib, seaborn, and plotly"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.9"
authors = [
    {name = "Matthew Gordon", email = "matt@workandthrive.ai"},
]
keywords = [
    "openclaw",
    "visualization",
    "matplotlib",
    "seaborn",
    "plotly",
    "data-viz",
    "charts",
    "graphs",
]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Scientific/Engineering :: Visualization",
    "Typing :: Typed",
]

# Core dependencies
dependencies = [
    "matplotlib>=3.8.0",
    "seaborn>=0.13.0",
    "plotly>=5.18.0",
    "pandas>=2.1.0",
    "numpy>=1.26.0",
    "kaleido>=0.2.1",
]

[project.urls]
Homepage = "https://github.com/matthew-a-gordon/python-dataviz-skill"
Repository = "https://github.com/matthew-a-gordon/python-dataviz-skill"
Issues = "https://github.com/matthew-a-gordon/python-dataviz-skill/issues"
ClawHub = "https://clawhub.com"

[tool.setuptools.packages.find]
include = ["scripts*", "references*"]
```

### scripts/bar_chart.py

```python
#!/usr/bin/env python3
"""
Bar Chart Examples - matplotlib and seaborn
Usage: python bar_chart.py
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="whitegrid")

# Example 1: Simple bar chart
def simple_bar():
    data = {'Product A': 45, 'Product B': 62, 'Product C': 38, 'Product D': 71}
    
    plt.figure(figsize=(10, 6))
    plt.bar(data.keys(), data.values(), color='#667eea', alpha=0.8)
    plt.title('Sales by Product', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Product', fontsize=12)
    plt.ylabel('Sales (units)', fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('bar_simple.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: bar_simple.png")

# Example 2: Grouped bar chart
def grouped_bar():
    df = pd.DataFrame({
        'Product': ['A', 'B', 'C', 'D'] * 3,
        'Quarter': ['Q1']*4 + ['Q2']*4 + ['Q3']*4,
        'Sales': [45, 62, 38, 71, 52, 68, 42, 78, 58, 73, 47, 85]
    })
    
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df, x='Product', y='Sales', hue='Quarter', palette='husl')
    plt.title('Sales by Product & Quarter', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Product', fontsize=12)
    plt.ylabel('Sales (units)', fontsize=12)
    plt.legend(title='Quarter', frameon=True, shadow=True)
    plt.tight_layout()
    plt.savefig('bar_grouped.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: bar_grouped.png")

# Example 3: Horizontal bar chart
def horizontal_bar():
    data = {
        'Machine Learning': 85,
        'Data Analysis': 72,
        'Cloud Computing': 68,
        'DevOps': 61,
        'Cybersecurity': 58
    }
    
    plt.figure(figsize=(10, 6))
    plt.barh(list(data.keys()), list(data.values()), color='#4299e1', alpha=0.8)
    plt.title('Skills Demand Index', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Demand Score', fontsize=12)
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig('bar_horizontal.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: bar_horizontal.png")

# Example 4: Stacked bar chart
def stacked_bar():
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    product_a = [30, 35, 40, 38]
    product_b = [25, 28, 32, 30]
    product_c = [20, 22, 25, 27]
    
    plt.figure(figsize=(10, 6))
    plt.bar(categories, product_a, label='Product A', color='#667eea', alpha=0.8)
    plt.bar(categories, product_b, bottom=product_a, label='Product B', color='#f6ad55', alpha=0.8)
    plt.bar(categories, product_c, bottom=[i+j for i,j in zip(product_a, product_b)], 
            label='Product C', color='#4299e1', alpha=0.8)
    
    plt.title('Quarterly Sales by Product', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Quarter', fontsize=12)
    plt.ylabel('Sales (units)', fontsize=12)
    plt.legend(frameon=True, shadow=True)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('bar_stacked.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: bar_stacked.png")

if __name__ == '__main__':
    simple_bar()
    grouped_bar()
    horizontal_bar()
    stacked_bar()
    print("\n✓ All bar charts generated successfully!")
```

### scripts/distribution.py

```python
#!/usr/bin/env python3
"""
Distribution Plot Examples - matplotlib and seaborn
Usage: python distribution.py
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="whitegrid")

# Example 1: Histogram
def histogram():
    np.random.seed(42)
    data = np.random.randn(1000) * 15 + 100
    
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=30, color='#667eea', alpha=0.7, edgecolor='white', linewidth=1.2)
    plt.axvline(data.mean(), color='#fc8181', linestyle='--', linewidth=2, label=f'Mean: {data.mean():.1f}')
    plt.axvline(np.median(data), color='#4299e1', linestyle='--', linewidth=2, label=f'Median: {np.median(data):.1f}')
    
    plt.title('Score Distribution', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Score', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.legend(frameon=True, shadow=True)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('dist_histogram.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: dist_histogram.png")

# Example 2: KDE (Kernel Density Estimation)
def kde_plot():
    np.random.seed(42)
    data1 = np.random.randn(1000) * 15 + 100
    data2 = np.random.randn(1000) * 20 + 110
    
    plt.figure(figsize=(10, 6))
    sns.kdeplot(data=data1, fill=True, alpha=0.6, linewidth=2, label='Group A', color='#667eea')
    sns.kdeplot(data=data2, fill=True, alpha=0.6, linewidth=2, label='Group B', color='#f6ad55')
    
    plt.title('Distribution Comparison (KDE)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Value', fontsize=12)
    plt.ylabel('Density', fontsize=12)
    plt.legend(frameon=True, shadow=True)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('dist_kde.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: dist_kde.png")

# Example 3: Box plot
def box_plot():
    np.random.seed(42)
    categories = ['Group A', 'Group B', 'Group C', 'Group D']
    data = [np.random.randn(100) * 10 + (i * 5 + 50) for i in range(4)]
    
    df_data = []
    for cat, values in zip(categories, data):
        df_data.extend([{'Category': cat, 'Value': v} for v in values])
    df = pd.DataFrame(df_data)
    
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Category', y='Value', palette='Set2', 
                linewidth=2, fliersize=5)
    plt.title('Distribution by Category (Box Plot)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Value', fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('dist_boxplot.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: dist_boxplot.png")

# Example 4: Violin plot
def violin_plot():
    np.random.seed(42)
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    data = []
    
    for i, cat in enumerate(categories):
        values = np.random.randn(100) * 12 + (i * 8 + 60)
        data.extend([{'Quarter': cat, 'Sales': v} for v in values])
    
    df = pd.DataFrame(data)
    
    plt.figure(figsize=(12, 6))
    sns.violinplot(data=df, x='Quarter', y='Sales', palette='muted',
                  inner='box', linewidth=1.5)
    plt.title('Sales Distribution by Quarter (Violin Plot)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Quarter', fontsize=12)
    plt.ylabel('Sales (thousands)', fontsize=12)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('dist_violin.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: dist_violin.png")

# Example 5: Combined histogram + KDE
def hist_kde_combo():
    np.random.seed(42)
    data = np.random.randn(1000) * 15 + 100
    
    plt.figure(figsize=(10, 6))
    sns.histplot(data, bins=30, kde=True, color='#667eea', 
                alpha=0.6, edgecolor='white', linewidth=1.2,
                line_kws={'linewidth': 2.5})
    
    plt.title('Distribution with Histogram + KDE', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Value', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('dist_hist_kde.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: dist_hist_kde.png")

if __name__ == '__main__':
    histogram()
    kde_plot()
    box_plot()
    violin_plot()
    hist_kde_combo()
    print("\n✓ All distribution plots generated successfully!")
```

### scripts/heatmap.py

```python
#!/usr/bin/env python3
"""
Heatmap Examples - matplotlib and seaborn
Usage: python heatmap.py
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="white")

# Example 1: Simple heatmap
def simple_heatmap():
    data = np.random.rand(10, 12) * 100
    
    plt.figure(figsize=(12, 8))
    sns.heatmap(data, annot=True, fmt='.1f', cmap='YlOrRd', 
                linewidths=0.5, cbar_kws={'label': 'Value'})
    plt.title('Monthly Sales Heatmap', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Product', fontsize=12)
    plt.tight_layout()
    plt.savefig('heatmap_simple.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: heatmap_simple.png")

# Example 2: Correlation matrix
def correlation_heatmap():
    # Generate sample data
    np.random.seed(42)
    df = pd.DataFrame({
        'Revenue': np.random.randn(100) * 10 + 50,
        'Costs': np.random.randn(100) * 8 + 30,
        'Marketing': np.random.randn(100) * 5 + 20,
        'Employees': np.random.randn(100) * 3 + 15,
        'Satisfaction': np.random.randn(100) * 2 + 8
    })
    
    # Compute correlation matrix
    corr = df.corr()
    
    plt.figure(figsize=(10, 8))
    mask = np.triu(np.ones_like(corr, dtype=bool))  # Mask upper triangle
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', 
                cmap='coolwarm', center=0, 
                square=True, linewidths=1, 
                cbar_kws={'shrink': 0.8, 'label': 'Correlation'})
    plt.title('Correlation Matrix', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('heatmap_correlation.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: heatmap_correlation.png")

# Example 3: Custom labeled heatmap
def labeled_heatmap():
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    hours = [f'{h:02d}:00' for h in range(0, 24, 2)]
    
    # Generate sample activity data
    np.random.seed(42)
    data = np.random.rand(len(hours), len(days)) * 100
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(data, xticklabels=days, yticklabels=hours,
                cmap='Blues', cbar_kws={'label': 'Activity Level'},
                linewidths=0.5, linecolor='gray')
    plt.title('Weekly Activity Heatmap', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Day of Week', fontsize=12)
    plt.ylabel('Time of Day', fontsize=12)
    plt.tight_layout()
    plt.savefig('heatmap_labeled.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: heatmap_labeled.png")

# Example 4: Diverging heatmap
def diverging_heatmap():
    # Generate data with positive and negative values
    np.random.seed(42)
    data = np.random.randn(8, 10) * 50
    
    plt.figure(figsize=(12, 6))
    sns.heatmap(data, annot=True, fmt='.0f', 
                cmap='RdBu_r', center=0,
                linewidths=1, linecolor='white',
                cbar_kws={'label': 'Change (%)'})
    plt.title('Year-over-Year Change (%)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Region', fontsize=12)
    plt.ylabel('Quarter', fontsize=12)
    plt.tight_layout()
    plt.savefig('heatmap_diverging.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: heatmap_diverging.png")

if __name__ == '__main__':
    simple_heatmap()
    correlation_heatmap()
    labeled_heatmap()
    diverging_heatmap()
    print("\n✓ All heatmaps generated successfully!")
```

### scripts/interactive.py

```python
#!/usr/bin/env python3
"""
Interactive Plotly Examples
Usage: python interactive.py
Output: HTML files that can be opened in a browser
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Example 1: Interactive scatter plot
def interactive_scatter():
    np.random.seed(42)
    df = pd.DataFrame({
        'Hours Studied': np.random.randn(100) * 10 + 50,
        'Test Score': np.random.randn(100) * 15 + 75,
        'Student': [f'Student {i}' for i in range(1, 101)],
        'Class': np.random.choice(['A', 'B', 'C'], 100)
    })
    
    fig = px.scatter(df, x='Hours Studied', y='Test Score', 
                    color='Class', hover_data=['Student'],
                    title='Interactive Scatter: Hover for Details',
                    template='plotly_white')
    
    fig.update_traces(marker=dict(size=10, opacity=0.7, line=dict(width=1, color='white')))
    fig.write_html('interactive_scatter.html')
    print("✓ Saved: interactive_scatter.html")

# Example 2: Interactive line chart
def interactive_line():
    dates = pd.date_range('2024-01-01', periods=365, freq='D')
    np.random.seed(42)
    
    df = pd.DataFrame({
        'Date': dates,
        'Product A': np.cumsum(np.random.randn(365)) + 100,
        'Product B': np.cumsum(np.random.randn(365)) + 120,
        'Product C': np.cumsum(np.random.randn(365)) + 90
    })
    
    fig = go.Figure()
    
    for col in ['Product A', 'Product B', 'Product C']:
        fig.add_trace(go.Scatter(x=df['Date'], y=df[col], 
                                mode='lines', name=col,
                                line=dict(width=2)))
    
    fig.update_layout(
        title='Interactive Time Series (Click legend to toggle)',
        xaxis_title='Date',
        yaxis_title='Sales',
        template='plotly_white',
        hovermode='x unified'
    )
    
    fig.write_html('interactive_line.html')
    print("✓ Saved: interactive_line.html")

# Example 3: Interactive bar chart
def interactive_bar():
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    df = pd.DataFrame({
        'Quarter': categories * 3,
        'Product': ['A']*4 + ['B']*4 + ['C']*4,
        'Sales': [45, 52, 58, 61, 38, 42, 51, 49, 25, 28, 32, 35]
    })
    
    fig = px.bar(df, x='Quarter', y='Sales', color='Product',
                barmode='group', title='Interactive Grouped Bar Chart',
                template='plotly_white')
    
    fig.update_traces(marker_line_color='white', marker_line_width=1.5)
    fig.write_html('interactive_bar.html')
    print("✓ Saved: interactive_bar.html")

# Example 4: Interactive heatmap
def interactive_heatmap():
    np.random.seed(42)
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    hours = [f'{h:02d}:00' for h in range(0, 24, 2)]
    data = np.random.rand(len(hours), len(days)) * 100
    
    fig = go.Figure(data=go.Heatmap(
        z=data,
        x=days,
        y=hours,
        colorscale='Viridis',
        hoverongaps=False,
        colorbar=dict(title='Activity')
    ))
    
    fig.update_layout(
        title='Interactive Activity Heatmap (Hover for values)',
        xaxis_title='Day',
        yaxis_title='Time',
        template='plotly_white'
    )
    
    fig.write_html('interactive_heatmap.html')
    print("✓ Saved: interactive_heatmap.html")

# Example 5: 3D scatter plot
def interactive_3d():
    np.random.seed(42)
    df = pd.DataFrame({
        'X': np.random.randn(200) * 10,
        'Y': np.random.randn(200) * 10,
        'Z': np.random.randn(200) * 10,
        'Category': np.random.choice(['A', 'B', 'C'], 200)
    })
    
    fig = px.scatter_3d(df, x='X', y='Y', z='Z', color='Category',
                       title='Interactive 3D Scatter (Drag to rotate)',
                       template='plotly_white')
    
    fig.update_traces(marker=dict(size=5, opacity=0.8, line=dict(width=0.5, color='white')))
    fig.write_html('interactive_3d.html')
    print("✓ Saved: interactive_3d.html")

# Example 6: Interactive pie chart
def interactive_pie():
    data = {
        'Category': ['Product A', 'Product B', 'Product C', 'Product D'],
        'Sales': [45, 62, 38, 71]
    }
    df = pd.DataFrame(data)
    
    fig = px.pie(df, values='Sales', names='Category',
                title='Interactive Pie Chart (Click slices)',
                template='plotly_white',
                hole=0.3)  # Donut chart
    
    fig.update_traces(textposition='inside', textinfo='percent+label',
                     marker=dict(line=dict(color='white', width=2)))
    fig.write_html('interactive_pie.html')
    print("✓ Saved: interactive_pie.html")

if __name__ == '__main__':
    interactive_scatter()
    interactive_line()
    interactive_bar()
    interactive_heatmap()
    interactive_3d()
    interactive_pie()
    print("\n✓ All interactive charts generated successfully!")
    print("\nOpen the HTML files in your browser to interact with the charts.")
```

### scripts/line_chart.py

```python
#!/usr/bin/env python3
"""
Line Chart Examples - matplotlib and seaborn
Usage: python line_chart.py
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="whitegrid")

# Example 1: Simple line chart
def simple_line():
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    revenue = [45000, 52000, 48000, 61000, 58000, 67000]
    
    plt.figure(figsize=(10, 6))
    plt.plot(months, revenue, marker='o', linewidth=2.5, markersize=8, color='#667eea')
    plt.title('Monthly Revenue', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Revenue ($)', fontsize=12)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('line_simple.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: line_simple.png")

# Example 2: Multiple lines
def multiple_lines():
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    product_a = [45, 52, 48, 61, 58, 67]
    product_b = [38, 42, 51, 49, 56, 62]
    product_c = [25, 28, 32, 35, 41, 45]
    
    plt.figure(figsize=(12, 6))
    plt.plot(months, product_a, marker='o', linewidth=2.5, label='Product A', color='#667eea')
    plt.plot(months, product_b, marker='s', linewidth=2.5, label='Product B', color='#f6ad55')
    plt.plot(months, product_c, marker='^', linewidth=2.5, label='Product C', color='#4299e1')
    
    plt.title('Product Sales Comparison', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Sales (thousands)', fontsize=12)
    plt.legend(frameon=True, shadow=True, fontsize=10)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('line_multiple.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: line_multiple.png")

# Example 3: Time series with pandas
def time_series():
    dates = pd.date_range('2024-01-01', periods=180, freq='D')
    values = np.cumsum(np.random.randn(180)) + 100
    
    df = pd.DataFrame({'Date': dates, 'Value': values})
    
    plt.figure(figsize=(14, 6))
    plt.plot(df['Date'], df['Value'], linewidth=2, color='#667eea', alpha=0.7)
    plt.fill_between(df['Date'], df['Value'], alpha=0.2, color='#667eea')
    
    plt.title('Stock Price Over Time', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price ($)', fontsize=12)
    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('line_timeseries.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: line_timeseries.png")

# Example 4: Line with confidence interval
def confidence_interval():
    x = np.linspace(0, 10, 50)
    y = 2 * x + 1 + np.random.randn(50) * 2
    
    # Calculate rolling mean and std
    df = pd.DataFrame({'x': x, 'y': y})
    df = df.sort_values('x')
    df['y_smooth'] = df['y'].rolling(window=5, center=True).mean()
    df['y_std'] = df['y'].rolling(window=5, center=True).std()
    
    plt.figure(figsize=(10, 6))
    plt.plot(df['x'], df['y'], 'o', alpha=0.3, label='Data points', color='#718096')
    plt.plot(df['x'], df['y_smooth'], linewidth=2.5, label='Trend', color='#667eea')
    plt.fill_between(df['x'], 
                     df['y_smooth'] - df['y_std'], 
                     df['y_smooth'] + df['y_std'],
                     alpha=0.2, color='#667eea', label='±1 SD')
    
    plt.title('Trend with Confidence Interval', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('X', fontsize=12)
    plt.ylabel('Y', fontsize=12)
    plt.legend(frameon=True, shadow=True)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('line_confidence.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: line_confidence.png")

if __name__ == '__main__':
    simple_line()
    multiple_lines()
    time_series()
    confidence_interval()
    print("\n✓ All line charts generated successfully!")
```

### scripts/scatter_plot.py

```python
#!/usr/bin/env python3
"""
Scatter Plot Examples - matplotlib and seaborn
Usage: python scatter_plot.py
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
sns.set_theme(style="whitegrid")

# Example 1: Simple scatter plot
def simple_scatter():
    np.random.seed(42)
    x = np.random.randn(100) * 10 + 50
    y = 2 * x + np.random.randn(100) * 20 + 10
    
    plt.figure(figsize=(10, 6))
    plt.scatter(x, y, alpha=0.6, s=80, color='#667eea', edgecolors='white', linewidth=0.5)
    plt.title('Simple Scatter Plot', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('X Variable', fontsize=12)
    plt.ylabel('Y Variable', fontsize=12)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('scatter_simple.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: scatter_simple.png")

# Example 2: Scatter with regression line
def scatter_with_regression():
    np.random.seed(42)
    x = np.random.randn(100) * 10 + 50
    y = 2 * x + np.random.randn(100) * 20 + 10
    
    df = pd.DataFrame({'Hours Studied': x, 'Test Score': y})
    
    plt.figure(figsize=(10, 6))
    sns.regplot(data=df, x='Hours Studied', y='Test Score', 
                scatter_kws={'alpha': 0.6, 's': 80, 'edgecolor': 'white', 'linewidth': 0.5},
                line_kws={'color': '#fc8181', 'linewidth': 2.5},
                color='#667eea')
    plt.title('Study Hours vs Test Score', fontsize=16, fontweight='bold', pad=20)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('scatter_regression.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: scatter_regression.png")

# Example 3: Colored by category
def scatter_by_category():
    np.random.seed(42)
    categories = ['Group A', 'Group B', 'Group C']
    data = []
    
    for i, cat in enumerate(categories):
        n = 50
        x = np.random.randn(n) * 10 + (i * 20 + 20)
        y = np.random.randn(n) * 10 + (i * 15 + 30)
        data.extend([{'x': xi, 'y': yi, 'category': cat} for xi, yi in zip(x, y)])
    
    df = pd.DataFrame(data)
    
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='x', y='y', hue='category', 
                   s=100, alpha=0.7, palette='husl', 
                   edgecolor='white', linewidth=0.5)
    plt.title('Scatter Plot by Category', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('X Variable', fontsize=12)
    plt.ylabel('Y Variable', fontsize=12)
    plt.legend(title='Category', frameon=True, shadow=True)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('scatter_category.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: scatter_category.png")

# Example 4: Bubble chart (size variation)
def bubble_chart():
    np.random.seed(42)
    n = 50
    x = np.random.randn(n) * 10 + 50
    y = np.random.randn(n) * 15 + 60
    sizes = np.random.randint(100, 1000, n)
    colors = np.random.rand(n)
    
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(x, y, s=sizes, c=colors, alpha=0.6, 
                         cmap='viridis', edgecolors='white', linewidth=1)
    plt.colorbar(scatter, label='Value')
    plt.title('Bubble Chart', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('X Variable', fontsize=12)
    plt.ylabel('Y Variable', fontsize=12)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('scatter_bubble.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: scatter_bubble.png")

if __name__ == '__main__':
    simple_scatter()
    scatter_with_regression()
    scatter_by_category()
    bubble_chart()
    print("\n✓ All scatter plots generated successfully!")
```

