---
name: PowerPoint PPTX
slug: powerpoint-pptx
version: 1.0.0
homepage: https://clawic.com/skills/powerpoint-pptx
description: Create, edit, and automate PowerPoint presentations with python-pptx for slides, layouts, charts, and batch processing.
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":["python3"]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to create or modify PowerPoint (.pptx) files programmatically. Agent handles slide creation, content population, chart generation, and template automation.

## Quick Reference

| Topic | File |
|-------|------|
| Slide patterns | `slides.md` |
| Charts and tables | `charts.md` |
| Design guidelines | `design.md` |

## Core Rules

### 1. Use python-pptx Library
```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RgbColor
```

Install: `pip install python-pptx`

### 2. Presentation Structure
```python
# Create new presentation
prs = Presentation()

# Or load existing template
prs = Presentation('template.pptx')

# Add slide with layout
slide_layout = prs.slide_layouts[1]  # Title and Content
slide = prs.slides.add_slide(slide_layout)

# Save
prs.save('output.pptx')
```

### 3. Slide Layouts (Built-in)
| Index | Layout Name | Use Case |
|-------|-------------|----------|
| 0 | Title Slide | Opening slide |
| 1 | Title and Content | Standard content |
| 2 | Section Header | Chapter dividers |
| 3 | Two Content | Side-by-side |
| 4 | Comparison | Before/after |
| 5 | Title Only | Custom content |
| 6 | Blank | Full control |

### 4. Text Handling
```python
# Access title
title = slide.shapes.title
title.text = "Slide Title"

# Access body placeholder
body = slide.placeholders[1]
tf = body.text_frame
tf.text = "First paragraph"

# Add more paragraphs
p = tf.add_paragraph()
p.text = "Second paragraph"
p.level = 1  # Indent level
```

### 5. Always Verify Output
After creating presentation:
1. Check slide count matches expectation
2. Verify text populated correctly
3. Test charts render properly
4. Save to user-specified path

## Common Traps

- **Layout index assumption**: Layout indices vary by template. Always check `prs.slide_layouts` first.
- **Missing placeholders**: Not all layouts have body placeholders. Use `slide.shapes` iteration to find shapes.
- **Font not embedding**: python-pptx uses system fonts. Stick to common fonts (Arial, Calibri) for portability.
- **Image sizing**: Always specify dimensions with `Inches()` or `Pt()`. Default sizing can be unpredictable.
- **Chart data mismatch**: Category count must match data series length exactly.

## Scope

This skill ONLY:
- Creates and modifies local .pptx files
- Uses python-pptx library for manipulation
- Reads templates from local filesystem

This skill NEVER:
- Uploads presentations to cloud services
- Makes network requests
- Accesses files outside the working directory without user permission

## Security & Privacy

**Data that stays local:**
- All presentations created/modified on local filesystem
- No telemetry or external calls

**This skill does NOT:**
- Send presentation content externally
- Access cloud storage APIs
- Store user data persistently

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `excel-xlsx` — spreadsheet automation
- `word-docx` — document generation
- `report` — structured report creation
- `documents` — document management

## Feedback

- If useful: `clawhub star powerpoint-pptx`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### charts.md

# Charts and Tables — PowerPoint PPTX

> **Reference patterns only.** Code examples are templates for developers to adapt.

## Bar Chart

```python
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches

# Prepare data
chart_data = CategoryChartData()
chart_data.categories = ['Q1', 'Q2', 'Q3', 'Q4']
chart_data.add_series('Sales', (19.2, 21.4, 16.7, 28.0))
chart_data.add_series('Costs', (12.1, 14.3, 11.2, 18.5))

# Add chart to slide
x, y, cx, cy = Inches(1), Inches(2), Inches(8), Inches(4.5)
chart = slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, cx, cy, chart_data
).chart

# Optional: add title
chart.has_title = True
chart.chart_title.text_frame.text = "Quarterly Performance"
```

## Line Chart

```python
chart_data = CategoryChartData()
chart_data.categories = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
chart_data.add_series('Trend', (4.3, 2.5, 3.5, 4.5, 5.2))

chart = slide.shapes.add_chart(
    XL_CHART_TYPE.LINE, Inches(1), Inches(2), Inches(8), Inches(4), chart_data
).chart
```

## Pie Chart

```python
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

chart_data = CategoryChartData()
chart_data.categories = ['Product A', 'Product B', 'Product C']
chart_data.add_series('Market Share', (35, 45, 20))

chart = slide.shapes.add_chart(
    XL_CHART_TYPE.PIE, Inches(2), Inches(2), Inches(6), Inches(4), chart_data
).chart

# Show percentages
plot = chart.plots[0]
plot.has_data_labels = True
data_labels = plot.data_labels
data_labels.show_percentage = True
data_labels.show_value = False
```

## Table Creation

```python
from pptx.util import Inches, Pt

rows, cols = 4, 3
left, top = Inches(1), Inches(2)
width, height = Inches(8), Inches(2)

table = slide.shapes.add_table(rows, cols, left, top, width, height).table

# Set column widths
table.columns[0].width = Inches(2)
table.columns[1].width = Inches(3)
table.columns[2].width = Inches(3)

# Header row
headers = ['Name', 'Department', 'Revenue']
for i, header in enumerate(headers):
    cell = table.cell(0, i)
    cell.text = header
    cell.text_frame.paragraphs[0].font.bold = True

# Data rows
data = [
    ['Alice', 'Sales', '125000'],
    ['Bob', 'Marketing', '98000'],
    ['Carol', 'Engineering', '156000'],
]

for row_idx, row_data in enumerate(data, start=1):
    for col_idx, value in enumerate(row_data):
        table.cell(row_idx, col_idx).text = value
```

## Table Styling

```python
from pptx.dml.color import RgbColor
from pptx.enum.text import PP_ALIGN

# Style header row
for cell in table.rows[0].cells:
    cell.fill.solid()
    cell.fill.fore_color.rgb = RgbColor(0x1F, 0x77, 0xB4)
    para = cell.text_frame.paragraphs[0]
    para.font.color.rgb = RgbColor(0xFF, 0xFF, 0xFF)
    para.alignment = PP_ALIGN.CENTER

# Alternate row colors
for i, row in enumerate(table.rows[1:], start=1):
    for cell in row.cells:
        if i % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RgbColor(0xF0, 0xF0, 0xF0)
```

## Chart Types Reference

| Type | Constant | Use Case |
|------|----------|----------|
| Column | `XL_CHART_TYPE.COLUMN_CLUSTERED` | Compare categories |
| Bar | `XL_CHART_TYPE.BAR_CLUSTERED` | Horizontal comparison |
| Line | `XL_CHART_TYPE.LINE` | Trends over time |
| Pie | `XL_CHART_TYPE.PIE` | Part of whole |
| Area | `XL_CHART_TYPE.AREA` | Volume over time |
| Scatter | `XL_CHART_TYPE.XY_SCATTER` | Correlation |
| Doughnut | `XL_CHART_TYPE.DOUGHNUT` | Pie with center hole |

### design.md

# Design Guidelines — PowerPoint PPTX

> **Reference patterns only.** Guidelines for creating professional presentations.

## Slide Dimensions

```python
from pptx.util import Inches

# Standard 16:9 (default)
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Standard 4:3
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)
```

## Font Sizing Guidelines

| Element | Size Range | Recommended |
|---------|------------|-------------|
| Title | 36-44 pt | 40 pt |
| Subtitle | 24-32 pt | 28 pt |
| Body text | 18-24 pt | 20 pt |
| Bullets | 16-20 pt | 18 pt |
| Captions | 12-14 pt | 12 pt |

```python
from pptx.util import Pt

paragraph.font.size = Pt(20)
```

## Color Palettes

### Professional Blue
```python
primary = RgbColor(0x1F, 0x77, 0xB4)    # Main blue
secondary = RgbColor(0xAE, 0xC7, 0xE8)  # Light blue
accent = RgbColor(0xFF, 0x7F, 0x0E)     # Orange accent
text = RgbColor(0x33, 0x33, 0x33)       # Dark gray
```

### Corporate Gray
```python
primary = RgbColor(0x4A, 0x4A, 0x4A)    # Charcoal
secondary = RgbColor(0x9B, 0x9B, 0x9B)  # Medium gray
accent = RgbColor(0x00, 0x7A, 0xCC)     # Blue accent
background = RgbColor(0xF5, 0xF5, 0xF5) # Light gray
```

## Margin and Spacing

```python
# Safe margins from slide edges
MARGIN_LEFT = Inches(0.5)
MARGIN_TOP = Inches(0.5)
MARGIN_RIGHT = Inches(0.5)
MARGIN_BOTTOM = Inches(0.5)

# Content area
content_width = prs.slide_width - Inches(1)
content_height = prs.slide_height - Inches(1.5)  # Account for title
```

## Text Frame Settings

```python
from pptx.enum.text import MSO_ANCHOR

tf = shape.text_frame

# Remove auto-fit (keeps font size consistent)
tf.auto_size = None

# Margins inside text frame
tf.margin_left = Inches(0.1)
tf.margin_right = Inches(0.1)
tf.margin_top = Inches(0.05)
tf.margin_bottom = Inches(0.05)

# Vertical alignment
tf.anchor = MSO_ANCHOR.MIDDLE
```

## Bullet Formatting

```python
from pptx.enum.text import PP_ALIGN
from pptx.util import Pt

for level in range(3):
    p = tf.add_paragraph()
    p.level = level
    p.text = f"Level {level} bullet"
    
    # Indent increases with level
    p.font.size = Pt(18 - level * 2)
```

## Image Best Practices

```python
# Maintain aspect ratio
pic = slide.shapes.add_picture(
    'image.png',
    left=Inches(1),
    top=Inches(2),
    width=Inches(4)  # Height auto-calculated
)

# Center image horizontally
slide_width = prs.slide_width
img_width = Inches(4)
left = (slide_width - img_width) / 2
```

## Consistency Patterns

### Reusable Title Function
```python
def add_titled_slide(prs, title_text, layout_idx=1):
    slide = prs.slides.add_slide(prs.slide_layouts[layout_idx])
    slide.shapes.title.text = title_text
    return slide
```

### Consistent Styling
```python
def style_title(title_shape):
    title_shape.text_frame.paragraphs[0].font.size = Pt(40)
    title_shape.text_frame.paragraphs[0].font.bold = True
    title_shape.text_frame.paragraphs[0].font.color.rgb = RgbColor(0x1F, 0x77, 0xB4)
```

## Common Presentation Structures

### Business Presentation
1. Title slide
2. Agenda/Overview
3. Problem statement
4. Solution
5. Benefits/Features (2-3 slides)
6. Implementation/Timeline
7. Call to action
8. Q&A/Contact

### Technical Presentation
1. Title slide
2. Context/Background
3. Architecture overview
4. Deep dive sections
5. Demo/Examples
6. Summary
7. Questions

### slides.md

# Slide Patterns — PowerPoint PPTX

> **Reference patterns only.** Code examples are templates for developers to adapt.

## Title Slide

```python
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
title.text = "Presentation Title"

subtitle = slide.placeholders[1]
subtitle.text = "Subtitle or Author"
```

## Content Slide with Bullets

```python
slide_layout = prs.slide_layouts[1]
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
title.text = "Key Points"

body = slide.placeholders[1]
tf = body.text_frame
tf.text = "First point"

for point in ["Second point", "Third point"]:
    p = tf.add_paragraph()
    p.text = point
    p.level = 0
```

## Slide with Image

```python
from pptx.util import Inches

slide_layout = prs.slide_layouts[5]  # Title Only
slide = prs.slides.add_slide(slide_layout)

# Position image
left = Inches(1)
top = Inches(2)
width = Inches(4)

slide.shapes.add_picture('image.png', left, top, width=width)
```

## Two-Column Layout

```python
slide_layout = prs.slide_layouts[3]  # Two Content
slide = prs.slides.add_slide(slide_layout)

title = slide.shapes.title
title.text = "Comparison"

left_content = slide.placeholders[1]
left_content.text_frame.text = "Left column content"

right_content = slide.placeholders[2]
right_content.text_frame.text = "Right column content"
```

## Custom Shape Positioning

```python
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE

# Add rectangle
shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE,
    Inches(1), Inches(1),  # left, top
    Inches(3), Inches(1)   # width, height
)

# Style the shape
shape.fill.solid()
shape.fill.fore_color.rgb = RgbColor(0x1F, 0x77, 0xB4)
shape.line.color.rgb = RgbColor(0x00, 0x00, 0x00)
```

## Text Box with Formatting

```python
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

# Add text box
txBox = slide.shapes.add_textbox(
    Inches(1), Inches(1),
    Inches(5), Inches(1)
)

tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "Formatted text"
p.font.size = Pt(24)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
```

## Batch Slide Creation

```python
data = [
    {"title": "Slide 1", "content": ["Point A", "Point B"]},
    {"title": "Slide 2", "content": ["Point C", "Point D"]},
]

for item in data:
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = item["title"]
    
    body = slide.placeholders[1].text_frame
    body.text = item["content"][0]
    for point in item["content"][1:]:
        p = body.add_paragraph()
        p.text = point
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "powerpoint-pptx",
  "displayName": "PowerPoint PPTX",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771583558519,
    "commit": "https://github.com/openclaw/skills/commit/76c15cb429c8f35d2d46a6ff91af58217d6d3a11"
  },
  "history": []
}
```

