---
name: aioz-ui-v3
description: Build UI components and pages using AIOZ UI V3 design system. Use this skill whenever the user wants to create, edit, or style React components using AIOZ UI tokens, Tailwind classes, color tokens, typography utilities, icons from @aioz-ui/icon-react, or chart components (LineChart, AreaChart, BarChart, DonutChart). Trigger on any task involving AIOZ UI components, design tokens like --sf-neu-block or --text-neu-bold, brand colors, typography classes (text-title-01, text-body-02), icon imports, data visualization, or translating Figma MCP output into production-ready code.
---

# AIOZ UI V3 — Figma MCP → Code Mapping Skill

This skill defines exactly how to translate **Figma MCP output** into production React code using the AIOZ UI V3 design system.

> **Rule #1:** Never guess token names or class names. Always follow the mapping tables below.

---

## How Figma MCP Returns Data

When the Figma MCP agent inspects a node, it returns values in these formats:

| Data Type      | Figma MCP Example                                   | Action                                  |
| -------------- | --------------------------------------------------- | --------------------------------------- |
| Color / fill   | `Onsf/Error/Default`, `Sf/Pri/Pri`                  | → Look up in `references/colors.md`     |
| Typography     | `Button/01`, `Body/02`, `Subheadline/01`            | → Look up in `references/typography.md` |
| Icon layer     | `icon/24px/outline/wallet-01`                       | → Look up in `references/icons.md`      |
| Component name | `Button/Primary`, `Badge/Success`, `Fields/Default` | → See **Component Map** below           |
| Variant string | `Type=Primary, Size=Medium, Shape=Square`           | → See **Variant → Prop Map** below      |
| Variable value | `"Onsf/Bra/Default": "#121212"`                     | Slash-path format, never CSS `--var`    |
| Setup / config | Project configuration questions                     | → Look up in `references/setup.md`      |

> ⚠️ Figma MCP always returns token names with **slash separators** like `Onsf/Error/Default`.
> It does **NOT** return CSS custom property format like `--onsf-error-default`.

---

## ⚠️ Two Import Paths — Never Mix Them

```tsx
// Charts — @aioz-ui/core/components
import {
  LineChart,
  AreaChart,
  BarChart,
  DonutChart,
  CustomLegend,
  Separator,
  useSeriesVisibility,
} from '@aioz-ui/core/components'

// All other UI components — @aioz-ui/core-v3/components
import {
  Button,
  Input,
  Badge,
  Table,
  Header,
  Body,
  Row,
  HeadCell,
  Cell,
} from '@aioz-ui/core-v3/components'

// Icons — @aioz-ui/icon-react (always PascalCase + "Icon" suffix)
import { Search01Icon, Plus01Icon, Wallet01Icon } from '@aioz-ui/icon-react'
```

---

## Component Map

**Input:** Figma MCP `name` field on a symbol/instance node
**Output:** React component to use

| Figma Node Name Pattern | React Component   | Import                                                                                                                      |
| ----------------------- | ----------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `Button/*`              | `Button`          | `import { Button } from '@aioz-ui/core-v3/components'`                                                                      |
| `Fields/*`              | `Input`           | `import { Input } from '@aioz-ui/core-v3/components'`                                                                       |
| `Badge/*`               | `Badge`           | `import { Badge } from '@aioz-ui/core-v3/components'`                                                                       |
| `Tag/*`                 | `Tag`             | `import { Tag } from '@aioz-ui/core-v3/components'`                                                                         |
| `Card/*`                | `Card`            | `import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@aioz-ui/core-v3/components'`                   |
| `Toggle/*`              | `Switch`          | `import { Switch } from '@aioz-ui/core-v3/components'`                                                                      |
| `Checkbox/*`            | `Checkbox`        | `import { Checkbox } from '@aioz-ui/core-v3/components'`                                                                    |
| `Tooltips/*`            | `Tooltip`         | `import { Tooltip, TooltipProvider, TooltipTrigger, TooltipContent } from '@aioz-ui/core-v3/components'`                    |
| `Tabs/*`                | `Tabs`            | `import { Tabs, TabsList, TabsTrigger, TabsContent } from '@aioz-ui/core-v3/components'`                                    |
| `Table/*`               | `Table`           | `import { Table, Header, Body, Row, HeadCell, Cell } from '@aioz-ui/core-v3/components'`                                    |
| `Separator/*`           | `Separator`       | `import { Separator } from '@aioz-ui/core-v3/components'`                                                                   |
| `Pagination item/*`     | `PaginationGroup` | `import { PaginationGroup } from '@aioz-ui/core-v3/components'`                                                             |
| `Progress bar/*`        | `Progress`        | `import { Progress } from '@aioz-ui/core-v3/components'`                                                                    |
| `Slider/*`              | `Slider`          | `import { Slider } from '@aioz-ui/core-v3/components'`                                                                      |
| `Upload file/*`         | `UploadFile`      | `import { UploadFile } from '@aioz-ui/core-v3/components'`                                                                  |
| `Menu item/*`           | `MenuItem`        | `import { MenuItem } from '@aioz-ui/core-v3/components'`                                                                    |
| `Dropdown item/*`       | `DropdownMenu`    | `import { DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from '@aioz-ui/core-v3/components'`    |
| `Modal/*`               | `Dialog`          | `import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogFooter, DialogClose } from '@aioz-ui/core-v3/components'` |
| `Block/*`               | `Block`           | `import { Block } from '@aioz-ui/core-v3/components'`                                                                       |
| `IconBadge/*`           | `IconBadge`       | `import { IconBadge } from '@aioz-ui/core-v3/components'`                                                                   |
| `Message/*`             | `Message`         | `import { Message } from '@aioz-ui/core-v3/components'`                                                                     |
| `Breadcrumb/*`          | `Breadcrumb`      | `import { Breadcrumb } from '@aioz-ui/core-v3/components'`                                                                  |
| `Date picker/*`         | `DatePicker`      | `import { DatePicker } from '@aioz-ui/core-v3/components'`                                                                  |

---

## Variant → Prop Map

Figma MCP encodes variants as comma-separated `Key=Value` pairs in the node name:

```

"Type=Primary, Size=Medium, Icon Only=False, Shape=Square, Danger=False, State=Hover"

```

| Figma Variant                 | React Prop            | Notes                |
| ----------------------------- | --------------------- | -------------------- |
| `Type=Primary`                | `variant="primary"`   |                      |
| `Type=Secondary`              | `variant="secondary"` |                      |
| `Type=Neutral`                | `variant="neutral"`   |                      |
| `Type=Text`                   | `variant="text"`      |                      |
| `Type=Danger` / `Danger=True` | `variant="danger"`    |                      |
| `Size=Large`                  | `size="lg"`           |                      |
| `Size=Medium`                 | `size="md"`           |                      |
| `Size=Small`                  | `size="sm"`           |                      |
| `Shape=Circle`                | `shape="circle"`      |                      |
| `Shape=Square`                | `shape="square"`      |                      |
| `Shape=Default`               | `shape="default"`     |                      |
| `State=Default`               | _(no prop)_           | Default render state |
| `State=Hover`                 | _(no prop)_           | CSS handles it       |
| `State=Focused`               | _(no prop)_           | CSS handles it       |
| `State=Pressed`               | _(no prop)_           | CSS handles it       |
| `State=Disabled`              | `disabled`            |                      |
| `State=Loading`               | `loading`             |                      |
| `Icon Only=True`              | `size="icon"`         | Button only          |

---

## Full Translation Example

Given this Figma MCP output:

```json
{
  "name": "Type=Primary, Size=Medium, Icon Only=False, Shape=Square, Danger=False, State=Default",
  "fills": [{ "token": "Sf/Pri/Pri" }],
  "textColor": "Onsf/Bra/Default",
  "typography": "Button/01"
}
```

Translate to:

```tsx
import { Button } from '@aioz-ui/core-v3/components'
;<Button variant="primary" size="md" shape="square">
  Label
</Button>
```

> Colors and typography are handled by `Button` internally. Apply color/typography classes manually only when building **custom layouts** outside of component primitives.

---

## Core Rules

1. **Token-first** — Never use raw Tailwind colors or sizing.

   ```
   ❌  text-gray-500   bg-white   border-gray-200   text-sm font-medium
   ✅  text-content-sec   bg-sf-screen   border-border-neutral   text-body-02
   ```

2. **Component-first** — Use design system primitives over custom divs. See Component Map above.

3. **Typography is atomic** — Each `text-*` class already encodes font-size, line-height, weight, and font-family. Never stack additional font utilities on top.

4. **Icons only from `@aioz-ui/icon-react`** — Never SVG literals, emoji, or other libraries.

   ```tsx
   import { Search01Icon } from '@aioz-ui/icon-react'
   ;<Search01Icon size={16} className="text-icon-neutral" />
   ```

5. **On-surface text** — Text on a `bg-sf-*` surface must use the matching `text-onsf-*` class:

   ```
   bg-sf-pri        →  text-onsf-text-pri
   bg-sf-error-sec  →  text-onsf-text-error
   bg-sf-neutral    →  text-onsf-text-neutral
   ```

6. **Charts** — Always import from `@aioz-ui/core/components` (not `-v3`). Always wrap in the card shell. Always provide both `categories` and `overwriteCategories`. Read `references/charts.md` before writing any chart code.

---

## Reference Files

Open the relevant file for deep-dive API docs, full token lists, and component examples:

| File                       | Open When                                                                          |
| -------------------------- | ---------------------------------------------------------------------------------- |
| `references/colors.md`     | Full token → Tailwind class tables for text, background, and border tokens         |
| `references/typography.md` | Full `text-*` class list with font-size, weight, and line-height specs             |
| `references/icons.md`      | Icon name transformation rule, size guide, and common icon import list             |
| `references/components.md` | Full props, all variants, and ready-to-use code examples for every component       |
| `references/charts.md`     | LineChart, AreaChart, BarChart, DonutChart — APIs, variants, legend, hidden-series |

## [Additional Markdown]

### references/chart.md

---
name: aioz-ui-charts
description: Chart component reference for AIOZ UI V3. Covers LineChart, AreaChart, BarChart, and DonutChart from @aioz-ui/core/components, plus the useSeriesVisibility hook and CustomLegend component. Read this file whenever you need to build any chart, graph, or data visualization. All charts import from @aioz-ui/core/components (NOT @aioz-ui/core-v3/components).
---

# AIOZ UI V3 — Charts Reference

## ⚠️ Important: Different Import Path

Charts use a **different package** from other UI components:

```tsx
// ✅ Charts — import from @aioz-ui/core/components
import {
  LineChart,
  AreaChart,
  BarChart,
  DonutChart,
  CustomLegend,
  Separator,
  useSeriesVisibility,
} from '@aioz-ui/core/components'

// ✅ Other UI components — import from @aioz-ui/core-v3/components
import { Button, Input, Badge } from '@aioz-ui/core-v3/components'
```

---

## Available Chart Components

| Component             | Use For                                    |
| --------------------- | ------------------------------------------ |
| `LineChart`           | Trends over time, continuous data          |
| `AreaChart`           | Trends with volume emphasis (filled area)  |
| `BarChart`            | Category comparisons, grouped/stacked bars |
| `DonutChart`          | Part-to-whole proportions                  |
| `CustomLegend`        | Interactive toggle legend for multi-series |
| `useSeriesVisibility` | Hook — manages series show/hide state      |

---

## Core Concepts

### Series Format

**LineChart, AreaChart, BarChart** — array of objects:

```tsx
const series = [
  { name: 'Series Name', type: 'line' | 'area' | 'bar', data: number[] }
]
```

**DonutChart** — flat array of numbers (no `type` field):

```tsx
const series = [44, 55, 41, 17, 15]
```

### xaxis — Always provide both `categories` and `overwriteCategories`

```tsx
options={{
  xaxis: {
    categories: ['Monday', 'Tuesday', 'Wednesday', ...],  // full labels (used for tooltip)
    overwriteCategories: ['Mon', 'Tue', 'Wed', ...],      // short labels (shown on axis)
  }
}}
```

### Common Props (LineChart, AreaChart, BarChart)

| Prop      | Type     | Description                              |
| --------- | -------- | ---------------------------------------- |
| `width`   | `number` | Chart width in px                        |
| `height`  | `number` | Chart height in px                       |
| `series`  | `array`  | Data series (see format above)           |
| `options` | `object` | ApexCharts options (stroke, xaxis, etc.) |

### DonutChart Props

| Prop      | Type       | Description                         |
| --------- | ---------- | ----------------------------------- |
| `width`   | `number`   | Chart width in px                   |
| `series`  | `number[]` | Data values (flat array)            |
| `options` | `object`   | ApexCharts options (`labels`, etc.) |

---

## useSeriesVisibility Hook

Manages toggle visibility state for multi-series charts and feeds data to `CustomLegend`.

```tsx
import { useSeriesVisibility } from '@aioz-ui/core/components'

const { seriesVisibility, legendData, handleToggleVisibility } =
  useSeriesVisibility(series)
```

| Return Value             | Type        | Description                                          |
| ------------------------ | ----------- | ---------------------------------------------------- |
| `seriesVisibility`       | `boolean[]` | Index-matched visibility flags for each series       |
| `legendData`             | `object`    | Data passed to `<CustomLegend>`                      |
| `handleToggleVisibility` | `function`  | Called by `<CustomLegend>` to toggle a series on/off |

### Hiding a Series (when `seriesVisibility[index]` is false)

Different charts handle hidden series differently — **this is important**:

| Chart Type           | Hidden series data              |
| -------------------- | ------------------------------- |
| `LineChart`          | `curr.data.map(() => null)`     |
| `AreaChart`          | `curr.data.map(() => null)`     |
| `BarChart` (grouped) | `[]` (empty array)              |
| `BarChart` (stacked) | `curr.data.map(() => null)`     |
| `DonutChart`         | `seriesVisibility[i] ? val : 0` |

### Hook Input for DonutChart

For DonutChart, wrap the flat series array into the object format the hook expects:

```tsx
const series = [44, 55, 41, 17, 15]
const labels = ['Apple', 'Mango', 'Orange', 'Watermelon', 'Banana']

useSeriesVisibility(series.map((val, i) => ({ name: labels[i], data: [val] })))
```

---

## CustomLegend

An interactive legend that lets users toggle individual series on/off.

```tsx
import { CustomLegend } from '@aioz-ui/core/components'

{
  legendData && (
    <CustomLegend
      data={legendData}
      onToggleVisibility={handleToggleVisibility}
    />
  )
}
```

Always guard with `legendData &&` before rendering. Place it below the chart inside a `flex-col items-center gap-2` container.

---

## Chart Card Shell Pattern

All chart stories wrap charts in this standard card shell. Always use this layout:

```tsx
<div className="flex flex-col rounded-3xl border">
  {/* Header */}
  <div className="flex w-full flex-row items-center justify-between px-6 py-4">
    <span className="text-subheadline-01">Chart Title</span>
  </div>
  <Separator className="h-px w-full" />
  {/* Chart body */}
  <div className="flex w-full px-6 py-6">
    <LineChart ... />
  </div>
</div>
```

For charts with a legend, add `flex-col items-center gap-2` to the chart body div:

```tsx
<div className="flex w-full px-6 py-6 flex-col items-center gap-2">
  <LineChart ... />
  {legendData && (
    <CustomLegend data={legendData} onToggleVisibility={handleToggleVisibility} />
  )}
</div>
```

---

## 1. LineChart

### Variants

| Variant              | Key `options` prop                               |
| -------------------- | ------------------------------------------------ |
| Default (smooth)     | _(no stroke option needed)_                      |
| Linear (straight)    | `stroke: { curve: 'straight' }`                  |
| Step                 | `stroke: { curve: 'linestep' }`                  |
| Multiple series      | Pass multiple objects in `series`                |
| Multiple with dots   | `markers: { size: 6, hover: { sizeOffset: 2 } }` |
| Multiple with dashes | `stroke: { dashArray: [4, 12, 0] }`              |

> `dashArray` is per-series: index 0 = 4px dash, index 1 = 12px dash, index 2 = solid (0 = no dash).

### Single Series Example

```tsx
'use client'
import { LineChart, Separator } from '@aioz-ui/core/components'

const SERIES = [
  { name: 'Line 1', type: 'line', data: [0, 432, 212, 124, 354, 412, 754] },
]

const DefaultLineChart = () => {
  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Line Chart</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full px-6 py-6">
        <LineChart
          width={500}
          height={300}
          series={SERIES}
          options={{
            xaxis: {
              categories: [
                'Monday',
                'Tuesday',
                'Wednesday',
                'Thursday',
                'Friday',
                'Saturday',
                'Sunday',
              ],
              overwriteCategories: [
                'Mon',
                'Tue',
                'Wed',
                'Thu',
                'Fri',
                'Sat',
                'Sun',
              ],
            },
          }}
        />
      </div>
    </div>
  )
}
```

### Multi-Series with Legend (full pattern)

```tsx
'use client'
import React from 'react'
import {
  LineChart,
  Separator,
  CustomLegend,
  useSeriesVisibility,
} from '@aioz-ui/core/components'

const SERIES = [
  { name: 'Line 1', type: 'line', data: [0, 432, 212, 124, 354, 412, 754] },
  { name: 'Line 2', type: 'line', data: [200, 50, 237, 546, 123, 675, 40] },
  { name: 'Line 3', type: 'line', data: [600, 214, 120, 750, 432, 624, 846] },
]

const MultipleLineChart = () => {
  const { seriesVisibility, legendData, handleToggleVisibility } =
    useSeriesVisibility(SERIES)

  const displaySeries = React.useMemo(() => {
    return SERIES.map((curr, index) => ({
      ...curr,
      data: seriesVisibility[index] ? curr.data : curr.data.map(() => null),
    }))
  }, [seriesVisibility])

  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Line Chart - Multiple</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full flex-col items-center gap-2 px-6 py-6">
        <LineChart
          width={500}
          height={300}
          series={displaySeries}
          options={{
            xaxis: {
              categories: [
                'Monday',
                'Tuesday',
                'Wednesday',
                'Thursday',
                'Friday',
                'Saturday',
                'Sunday',
              ],
              overwriteCategories: [
                'Mon',
                'Tue',
                'Wed',
                'Thu',
                'Fri',
                'Sat',
                'Sun',
              ],
            },
          }}
        />
        {legendData && (
          <CustomLegend
            data={legendData}
            onToggleVisibility={handleToggleVisibility}
          />
        )}
      </div>
    </div>
  )
}
```

### With Dots

```tsx
options={{
  xaxis: { categories: [...], overwriteCategories: [...] },
  markers: { size: 6, hover: { sizeOffset: 2 } },
}}
```

### With Dashes (per-series dash pattern)

```tsx
options={{
  xaxis: { categories: [...], overwriteCategories: [...] },
  stroke: { dashArray: [4, 12, 0] }, // index-matched: series[0]=dash4, series[1]=dash12, series[2]=solid
}}
```

---

## 2. AreaChart

Identical API to LineChart, but `series[].type` is `'area'` instead of `'line'`.

### Variants

| Variant          | Key `options` prop                                  |
| ---------------- | --------------------------------------------------- |
| Default (smooth) | _(no stroke option needed)_                         |
| Linear           | `stroke: { curve: 'straight' }`                     |
| Stepped          | `stroke: { curve: 'linestep' }`                     |
| Multiple         | Pass multiple objects, use `null` for hidden series |

> Note: Area Stepped uses `'linestep'` (same as Line Step). The Storybook label says "stepline" but the actual code uses `'linestep'`.

### Single Series Example

```tsx
'use client'
import { AreaChart, Separator } from '@aioz-ui/core/components'

const SERIES = [
  { name: 'Area 1', type: 'area', data: [0, 432, 212, 124, 354, 412, 754] },
]

const DefaultAreaChart = () => {
  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Area Chart</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full px-6 py-6">
        <AreaChart
          width={500}
          height={300}
          series={SERIES}
          options={{
            xaxis: {
              categories: [
                'Monday',
                'Tuesday',
                'Wednesday',
                'Thursday',
                'Friday',
                'Saturday',
                'Sunday',
              ],
              overwriteCategories: [
                'Mon',
                'Tue',
                'Wed',
                'Thu',
                'Fri',
                'Sat',
                'Sun',
              ],
            },
          }}
        />
      </div>
    </div>
  )
}
```

### Multi-Series with Legend

Same pattern as LineChart multi-series, but use `type: 'area'` in series and `AreaChart` component.

---

## 3. BarChart

### Variants

| Variant    | Key `options` prop                                                                    |
| ---------- | ------------------------------------------------------------------------------------- |
| Default    | _(no extra options needed)_                                                           |
| Grouped    | Multiple series, hidden series use `[]` (empty array, not null)                       |
| Stacked    | `chart: { stacked: true, animations: { enabled: false } }` + `plotOptions.bar` radius |
| Horizontal | `plotOptions: { bar: { horizontal: true } }`                                          |

### Single Series (Default)

```tsx
'use client'
import { BarChart, Separator } from '@aioz-ui/core/components'

const SERIES = [
  { name: 'Sales', type: 'bar', data: [44, 55, 41, 67, 22, 43, 21] },
]

const DefaultBarChart = () => {
  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Bar Chart</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full px-6 py-6">
        <BarChart
          width={500}
          height={300}
          series={SERIES}
          options={{
            xaxis: {
              categories: [
                'Monday',
                'Tuesday',
                'Wednesday',
                'Thursday',
                'Friday',
                'Saturday',
                'Sunday',
              ],
              overwriteCategories: [
                'Mon',
                'Tue',
                'Wed',
                'Thu',
                'Fri',
                'Sat',
                'Sun',
              ],
            },
          }}
        />
      </div>
    </div>
  )
}
```

### Grouped (Multi-Series)

```tsx
'use client'
import React from 'react'
import {
  BarChart,
  Separator,
  CustomLegend,
  useSeriesVisibility,
} from '@aioz-ui/core/components'

const SERIES = [
  { name: 'Product A', type: 'bar', data: [44, 55, 41, 67, 22, 43, 21] },
  { name: 'Product B', type: 'bar', data: [13, 23, 20, 8, 13, 27, 33] },
  { name: 'Product C', type: 'bar', data: [11, 17, 15, 15, 21, 14, 15] },
]

const GroupedBarChart = () => {
  const { seriesVisibility, legendData, handleToggleVisibility } =
    useSeriesVisibility(SERIES)

  const displaySeries = React.useMemo(() => {
    return SERIES.map((curr, index) => ({
      ...curr,
      data: seriesVisibility[index] ? curr.data : [], // ← [] not null for grouped
    }))
  }, [seriesVisibility])

  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Bar Chart - Grouped</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full flex-col items-center gap-2 px-6 py-6">
        <BarChart
          width={500}
          height={300}
          series={displaySeries}
          options={{
            xaxis: {
              categories: [
                'Monday',
                'Tuesday',
                'Wednesday',
                'Thursday',
                'Friday',
                'Saturday',
                'Sunday',
              ],
              overwriteCategories: [
                'Mon',
                'Tue',
                'Wed',
                'Thu',
                'Fri',
                'Sat',
                'Sun',
              ],
            },
          }}
        />
        {legendData && (
          <CustomLegend
            data={legendData}
            onToggleVisibility={handleToggleVisibility}
          />
        )}
      </div>
    </div>
  )
}
```

### Stacked

```tsx
// displaySeries uses null (not []) for hidden series in stacked mode
const displaySeries = React.useMemo(() => {
  return SERIES.map((curr, index) => ({
    ...curr,
    data: seriesVisibility[index] ? curr.data : curr.data.map(() => null), // ← null for stacked
  }))
}, [seriesVisibility])

// Options for stacked bar:
options={{
  chart: {
    stacked: true,
    animations: { enabled: false },
  },
  plotOptions: {
    bar: {
      borderRadiusWhenStacked: 'all',
      borderRadiusApplication: 'end',
    },
  },
  xaxis: {
    categories: [...],
    overwriteCategories: [...],
  },
}}
```

### Horizontal

```tsx
options={{
  plotOptions: { bar: { horizontal: true } },
  xaxis: {
    categories: [...],
    overwriteCategories: [...],
  },
}}
```

---

## 4. DonutChart

### Default (with Legend)

```tsx
'use client'
import React from 'react'
import {
  DonutChart,
  Separator,
  CustomLegend,
  useSeriesVisibility,
} from '@aioz-ui/core/components'

const SERIES = [44, 55, 41, 17, 15]
const LABELS = ['Apple', 'Mango', 'Orange', 'Watermelon', 'Banana']

const DefaultDonutChart = () => {
  const { seriesVisibility, legendData, handleToggleVisibility } =
    useSeriesVisibility(
      SERIES.map((val, i) => ({ name: LABELS[i], data: [val] })), // ← wrap for hook
    )

  const displaySeries = React.useMemo(() => {
    return SERIES.map((val, index) => (seriesVisibility[index] ? val : 0)) // ← 0 for hidden
  }, [seriesVisibility])

  return (
    <div className="flex flex-col rounded-3xl border">
      <div className="flex w-full flex-row items-center justify-between px-6 py-4">
        <span className="text-subheadline-01">Donut Chart</span>
      </div>
      <Separator className="h-px w-full" />
      <div className="flex w-full flex-col items-center gap-2 px-6 py-6">
        <DonutChart
          width={400}
          series={displaySeries}
          options={{ labels: LABELS }}
        />
        {legendData && (
          <CustomLegend
            data={legendData}
            onToggleVisibility={handleToggleVisibility}
          />
        )}
      </div>
    </div>
  )
}
```

> Note: `DonutChart` does **not** take a `height` prop — only `width`.

---

## Quick Decision Guide

| Goal                        | Chart      | Series type  | Hidden value    |
| --------------------------- | ---------- | ------------ | --------------- |
| Trend line over time        | LineChart  | `'line'`     | `null` per item |
| Trend with area fill        | AreaChart  | `'area'`     | `null` per item |
| Category comparison         | BarChart   | `'bar'`      | `[]`            |
| Stacked category comparison | BarChart   | `'bar'`      | `null` per item |
| Horizontal bars             | BarChart   | `'bar'`      | `[]`            |
| Part-to-whole proportions   | DonutChart | flat numbers | `0`             |
| Add dot markers to line     | LineChart  | `'line'`     | `null` per item |
| Add per-series dash styles  | LineChart  | `'line'`     | `null` per item |

---

## Common Mistakes to Avoid

```tsx
// ❌ Wrong import path for charts
import { LineChart } from '@aioz-ui/core-v3/components'

// ✅ Correct
import { LineChart } from '@aioz-ui/core/components'

// ❌ DonutChart with height prop
<DonutChart width={400} height={300} series={...} />

// ✅ DonutChart — no height
<DonutChart width={400} series={...} />

// ❌ Using [] for hidden series in stacked bar (breaks stacking)
data: seriesVisibility[index] ? curr.data : []

// ✅ Use null for stacked bar
data: seriesVisibility[index] ? curr.data : curr.data.map(() => null)

// ❌ Using null for hidden series in grouped bar (leaves gap placeholder)
data: seriesVisibility[index] ? curr.data : curr.data.map(() => null)

// ✅ Use [] for grouped bar
data: seriesVisibility[index] ? curr.data : []

// ❌ Missing overwriteCategories (axis shows full long labels)
options={{ xaxis: { categories: ['Monday', 'Tuesday', ...] } }}

// ✅ Always provide both
options={{ xaxis: { categories: ['Monday', ...], overwriteCategories: ['Mon', ...] } }}

// ❌ Rendering CustomLegend without guard
<CustomLegend data={legendData} onToggleVisibility={handleToggleVisibility} />

// ✅ Always guard with &&
{legendData && <CustomLegend data={legendData} onToggleVisibility={handleToggleVisibility} />}
```

### references/colors.md

---
name: aioz-ui-colors
description: Color token mapping for AIOZ UI V3. Maps Figma MCP component token names (e.g. --text-neu-bold, --sf-neu-block, --onsf-suc-default) to Tailwind CSS utility classes from tw-inline.css. Use this whenever the Figma MCP returns a color/fill token and you need the correct Tailwind class to apply.
---

# AIOZ UI V3 – Color Token → Tailwind Class Reference

**How to use:** When Figma MCP returns a fill, stroke, or text color token name, find it in the table below and use the corresponding Tailwind class.

## Color Token Map

**Input:** Figma MCP slash-path token  
**Output:** CSS variable → Tailwind class to use in `className`

### Figma Token → CSS Variable → Tailwind Class

| Figma MCP Token (slash format) | CSS Variable                               | Tailwind Class                          |
| ------------------------------ | ------------------------------------------ | --------------------------------------- |
| `Background/Bg-Screen`         | `--color-sf-screen`                        | `bg-sf-screen`                          |
| `Background/Bg-Muted`          | `--color-sf-muted`                         | `bg-sf-muted`                           |
| `Background/Bg-Object`         | `--color-sf-object`                        | `bg-sf-object`                          |
| `Text/Neu-Bold`                | `--color-title-neutral`                    | `text-title-neutral`                    |
| `Text/Neu-Pri`                 | `--color-text-neutral`                     | `text-title-neutral`                    |
| `Text/Neu-Body`                | `--color-text-neutral-body`                | `text-text-neutral-body`                |
| `Text/Neu-Mute`                | `--color-main-caption`                     | `text-content-sec`                      |
| `Text/Neu-White`               | `--color-text-neutral`                     | `text-white`                            |
| `Text/Brand`                   | `--color-text-brand`                       | `text-text-brand`                       |
| `Text/Brand-On item`           | `--color-text-brand-on-item`               | `text-text-brand-on-item`               |
| `Text/Suc-Pri`                 | `--color-text-success`                     | `text-text-success`                     |
| `Text/Warn-Pri`                | `--color-text-warning`                     | `text-text-warning`                     |
| `Text/Error-Pri`               | `--color-text-error`                       | `text-text-error`                       |
| `Text/Info-Pri`                | `--color-text-info`                        | `text-text-info`                        |
| `Onsf/Bra/Default`             | `--color-onsf-text-pri`                    | `text-onsf-text-pri`                    |
| `Onsf/Bra/Hover`               | `--color-onsf-text-pri-hover`              | `text-onsf-text-pri-hover`              |
| `Onsf/Bra/Pressed`             | `--color-onsf-text-pri-pressed`            | `text-onsf-text-pri-pressed`            |
| `Onsf/Bra/Dark`                | `--color-onsf-text-pri-dark`               | `text-onsf-text-pri-dark`               |
| `Onsf/Neu/Default`             | `--color-onsf-text-neutral`                | `text-onsf-text-neutral`                |
| `Onsf/Neu/Hover`               | `--color-onsf-text-neutral-hover`          | `text-onsf-text-neutral-hover`          |
| `Onsf/Neu/Pressed`             | `--color-onsf-text-neutral-pressed`        | `text-onsf-text-neutral-pressed`        |
| `Onsf/Neu/Focus`               | `--color-onsf-text-neutral-focus`          | `text-onsf-text-neutral-focus`          |
| `Onsf/Neu/Grey`                | `--color-onsf-text-neutral-grey`           | `text-onsf-text-neutral-grey`           |
| `Onsf/Neu/Lightgrey`           | `--color-onsf-text-neutral-lightgrey`      | `text-onsf-text-neutral-lightgrey`      |
| `Onsf/Error/Default`           | `--color-onsf-text-error`                  | `text-onsf-text-error`                  |
| `Onsf/Error/Hover`             | `--color-onsf-text-error-hover`            | `text-onsf-text-error-hover`            |
| `Onsf/Error/Pressed`           | `--color-onsf-text-error-pressed`          | `text-onsf-text-error-pressed`          |
| `Onsf/Error/Focus`             | `--color-onsf-text-error-focus`            | `text-onsf-text-error-focus`            |
| `Onsf/Suc/Default`             | `--color-onsf-text-success`                | `text-onsf-text-success`                |
| `Onsf/Suc/Hover`               | `--color-onsf-text-success-hover`          | `text-onsf-text-success-hover`          |
| `Onsf/Suc/Pressed`             | `--color-onsf-text-success-pressed`        | `text-onsf-text-success-pressed`        |
| `Onsf/Suc/Focus`               | `--color-onsf-text-success-focus`          | `text-onsf-text-success-focus`          |
| `Onsf/Warn/Default`            | `--color-onsf-text-warning`                | `text-onsf-text-warning`                |
| `Onsf/Warn/Hover`              | `--color-onsf-text-warning-hover`          | `text-onsf-text-warning-hover`          |
| `Onsf/Warn/Pressed`            | `--color-onsf-text-warning-pressed`        | `text-onsf-text-warning-pressed`        |
| `Onsf/Warn/Focus`              | `--color-onsf-text-warning-focus`          | `text-onsf-text-warning-focus`          |
| `Onsf/Info/Default`            | `--color-onsf-text-info`                   | `text-onsf-text-info`                   |
| `Onsf/Info/Hover`              | `--color-onsf-text-info-hover`             | `text-onsf-text-info-hover`             |
| `Onsf/Info/Pressed`            | `--color-onsf-text-info-pressed`           | `text-onsf-text-info-pressed`           |
| `Onsf/Info/Focus`              | `--color-onsf-text-info-focus`             | `text-onsf-text-info-focus`             |
| `Onsf/Disable/Disable`         | `--color-onsf-text-disable`                | `text-onsf-text-disable`                |
| `Onsf/Fix color/Neu`           | `--color-onsf-text-neutral-fix-on-neutral` | `text-onsf-text-neutral-fix-on-neutral` |
| `Onsf/Fix color/White`         | `--color-text-neutral`                     | `text-white`                            |
| `Onsf/Fix color/Pri`           | `--color-onsf-text-brand-fix-on-sec`       | `text-onsf-text-brand-fix-on-sec`       |
| `Onsf/Warning`                 | `--color-onsf-warning`                     | `text-onsf-text-warning`                |
| `Sf/Neu/Block`                 | `--color-sf-neutral-block`                 | `bg-sf-neutral-block`                   |
| `Sf/Neu/Default`               | `--color-sf-neutral`                       | `bg-sf-neutral`                         |
| `Sf/Neu/Light-Hover`           | `--color-sf-neutral-light`                 | `bg-sf-neutral-light`                   |
| `Sf/Neu/Hover`                 | `--color-sf-neutral-hover`                 | `bg-sf-neutral-hover`                   |
| `Sf/Neu/Pressed`               | `--color-sf-neutral-pressed`               | `bg-sf-neutral-pressed`                 |
| `Sf/Neu/Focus`                 | `--color-sf-neutral-focus`                 | `bg-sf-neutral-focus`                   |
| `Sf/Pri/Pri`                   | `--color-sf-pri`                           | `bg-sf-pri`                             |
| `Sf/Pri/Pri-Hover`             | `--color-sf-pri-hover`                     | `bg-sf-pri-hover`                       |
| `Sf/Pri/Pri-Pressed`           | `--color-sf-pri-pressed`                   | `bg-sf-pri-pressed`                     |
| `Sf/Pri/Sec-Default`           | `--color-sf-sec`                           | `bg-sf-sec`                             |
| `Sf/Pri/Sec-Hover`             | `--color-sf-sec-hover`                     | `bg-sf-sec-hover`                       |
| `Sf/Pri/Sec-Focus`             | `--color-sf-sec-focus`                     | `bg-sf-sec-focus`                       |
| `Sf/Pri/Sec-Pressed`           | `--color-sf-sec-pressed`                   | `bg-sf-sec-pressed`                     |
| `Sf/Suc/Pri-Default`           | `--color-sf-success-pri`                   | `bg-sf-success-pri`                     |
| `Sf/Suc/Pri-Hover`             | `--color-sf-success-pri-hover`             | `bg-sf-success-pri-hover`               |
| `Sf/Suc/Sec-Default`           | `--color-sf-success-sec`                   | `bg-sf-success-sec`                     |
| `Sf/Error/Pri-Default`         | `--color-sf-error-pri`                     | `bg-sf-error-pri`                       |
| `Sf/Error/Sec-Default`         | `--color-sf-error-sec`                     | `bg-sf-error-sec`                       |
| `Sf/Error/Sec-Hover`           | `--color-sf-error-sec-hover`               | `bg-sf-error-sec-hover`                 |
| `Sf/Error/Sec-Pressed`         | `--color-sf-error-sec-pressed`             | `bg-sf-error-sec-pressed`               |
| `Sf/Error/Sec-Focus`           | `--color-sf-error-sec-focus`               | `bg-sf-error-sec-focus`                 |
| `Sf/Warn/Pri-Default`          | `--color-sf-warning-pri`                   | `bg-sf-warning-pri`                     |
| `Sf/Warn/Sec-Default`          | `--color-sf-warning-sec`                   | `bg-sf-warning-sec`                     |
| `Sf/Info/Pri-Default`          | `--color-sf-info-pri`                      | `bg-sf-info-pri`                        |
| `Sf/Info/Sec-Default`          | `--color-sf-info-sec`                      | `bg-sf-info-sec`                        |
| `Sf/Disable/Sf-Disable`        | `--color-sf-disable`                       | `bg-sf-disable`                         |
| `Border/Neu/Default`           | `--color-border-neutral`                   | `border-border-neutral`                 |
| `Border/Neu/Black`             | `--color-border-neutral`                   | `border-border-neutral`                 |
| `Border/Neu/Grey`              | `--color-border-neutral-grey`              | `border-border-neutral-grey`            |
| `Border/Neu/Light grey`        | `--color-border-neutral-light-grey`        | `border-border-neutral-light-grey`      |
| `Border/Neu/Hover`             | `--color-border-neutral-hover`             | `border-border-neutral-hover`           |
| `Border/Neu/Pressed`           | `--color-border-neutral-pressed`           | `border-border-neutral-pressed`         |
| `Border/Neu/Neu-Focus`         | `--color-border-neutral-focus`             | `border-border-neutral-focus`           |
| `Border/Pri/Default`           | `--color-border-pri`                       | `border-border-pri`                     |
| `Border/Pri/Hover`             | `--color-border-pri-hover`                 | `border-border-pri-hover`               |
| `Border/Pri/Pressed`           | `--color-border-pri-pressed`               | `border-border-pri-pressed`             |
| `Border/Pri/Pri-Focus`         | `--color-border-pri-focus`                 | `border-border-pri-focus`               |
| `Border/Suc/Default`           | `--color-border-success`                   | `border-border-success`                 |
| `Border/Suc/Hover`             | `--color-border-success-hover`             | `border-border-success-hover`           |
| `Border/Error/Default`         | `--color-border-error`                     | `border-border-error`                   |
| `Border/Error/Hover`           | `--color-border-error-hover`               | `border-border-error-hover`             |
| `Border/Warn/Default`          | `--color-border-warning`                   | `border-border-warning`                 |
| `Border/Info/Default`          | `--color-border-info`                      | `border-border-info`                    |
| `Border/Disable/Disable`       | `--color-border-disable`                   | `border-border-disable`                 |

**Tailwind class prefix rule:**

- Token starts with `Text/` or `Onsf/` → prefix with `text-`
- Token starts with `Sf/` or `Background/` → prefix with `bg-`
- Token starts with `Border/` → prefix with `border-`

---

## Common Component Patterns

```tsx
// Page shell
<div className="min-h-screen bg-sf-screen">

// Card
<div className="bg-sf-object border border-border-neutral rounded-2xl p-6">

// Sidebar nav block
<nav className="bg-sf-neutral-block border-r border-border-neutral">

// Icon
<SomeIcon size={16} className="text-icon-neutral" />
```

### references/components.md

---
name: aioz-ui-components
description: Complete API reference for AIOZ UI V3 component library. Use when writing, editing, or reviewing JSX/TSX code that uses Button, Input, Textarea, Checkbox, Switch, Badge, Avatar, Card, Dialog, Tabs, Tooltip, Accordion, Progress, Separator, DropdownMenu, Table, Sidebar, or Pagination from @aioz-ui/core-v3/components. Contains all props, variants, sizes, shapes, and ready-to-use code examples. For colors see colors.md, for typography see typography.md, for icons see icons.md.
---

# AIOZ UI V3 – Complete Component Reference

## Related Skills

- **colors.md** — All color tokens (text, bg, border, surface) and Figma MCP mappings
- **typography.md** — All text utility classes (`text-title-03`, `text-body-02`, etc.) and Figma mappings
- **icons.md** — Icon import guide, full icon list, Figma icon layer → import name rules

## 1. Button

```ts
// Skill definition
{
  "name": "createButton",
  "description": "Generates JSX for a Button component.",
  "parameters": {
    "variant": { "type": "string", "enum": ["primary","secondary","neutral","danger","ghost","text","ghost-danger"] },
    "size":    { "type": "string", "enum": ["sm","md","lg","icon"] },
    "shape":   { "type": "string", "enum": ["default","square","circle"] },
    "loading":     { "type": "boolean" },
    "disabled":    { "type": "boolean" },
    "loadingText": { "type": "string" },
    "leftIcon":    { "type": "ReactNode", "description": "Icon element, e.g. <Search01Icon size={16} />" },
    "rightIcon":   { "type": "ReactNode" }
  }
}
```

**Import**

```tsx
import { Button } from "@aioz-ui/core-v3/components";
import {
  Search01Icon,
  Plus01Icon,
  DownloadIcon,
  HeartIcon,
} from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Default primary button
<Button variant="primary" size="md" shape="default">Submit</Button>

// With left icon
<Button variant="primary" size="md" leftIcon={<Search01Icon size={16} />}>Search</Button>

// With both icons
<Button variant="neutral" size="md" leftIcon={<DownloadIcon size={16} />} rightIcon={<HeartIcon size={16} />}>Download</Button>

// Loading state with custom text
<Button variant="secondary" size="md" loading loadingText="Saving...">Save</Button>

// Disabled
<Button variant="primary" size="md" disabled>Disabled Primary</Button>

// Icon-only button (size="icon")
<Button variant="primary" size="icon" shape="circle">
  <Search01Icon size={16} />
</Button>

// Danger confirmation
<Button variant="danger" size="md">Delete</Button>
```

**All variants:** `primary` | `secondary` | `neutral` | `danger` | `ghost` | `text` | `ghost-danger`
**All sizes:** `sm` | `md` | `lg` | `icon`
**All shapes:** `default` | `square` | `circle`

---

## 2. Input

```ts
{
  "name": "createInput",
  "description": "Generates JSX for an Input component.",
  "parameters": {
    "size":        { "type": "string", "enum": ["sm","md","lg"] },
    "type":        { "type": "string", "enum": ["text","email","password","number","search","tel","url"] },
    "placeholder": { "type": "string" },
    "disabled":    { "type": "boolean" },
    "required":    { "type": "boolean" },
    "startIcon":   { "type": "ReactNode" },
    "endIcon":     { "type": "ReactNode" },
    "showCount":   { "type": "boolean" },
    "maxLength":   { "type": "number" },
    "aria-invalid":{ "type": "boolean", "description": "true = error state, false = valid state" }
  }
}
```

**Import**

```tsx
import { Input } from "@aioz-ui/core-v3/components";
import { Search01Icon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Basic
<Input size="md" type="text" placeholder="Enter text..." />

// With start icon
<Input placeholder="Search..." startIcon={<Search01Icon size={16} />} />

// With end icon
<Input placeholder="Enter text..." endIcon={<Search01Icon size={16} />} />

// With character count
<Input placeholder="Type something..." showCount maxLength={50} />

// Error state
<Input placeholder="Invalid input" aria-invalid={true} defaultValue="bad value" />

// Valid state
<Input placeholder="Valid input" aria-invalid={false} defaultValue="good value" />

// Disabled
<Input placeholder="Disabled" disabled />

// All three sizes
<Input size="sm" placeholder="Small" />
<Input size="md" placeholder="Medium" />
<Input size="lg" placeholder="Large" />
```

---

## 3. Textarea

```ts
{
  "name": "createTextarea",
  "description": "Generates JSX for a Textarea component.",
  "parameters": {
    "resize":             { "type": "string", "enum": ["none","vertical","horizontal","both"] },
    "disabled":           { "type": "boolean" },
    "showCharacterCount": { "type": "boolean" },
    "maxLength":          { "type": "number" },
    "placeholder":        { "type": "string" },
    "rows":               { "type": "number" },
    "aria-invalid":       { "type": "boolean" }
  }
}
```

**Import**

```tsx
import { Textarea } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Default
<Textarea placeholder="Enter your message..." />

// With character count + limit
<Textarea placeholder="Type something..." showCharacterCount maxLength={500} />

// Fixed height, no resize
<Textarea placeholder="Cannot resize" resize="none" rows={4} />

// Error state
<Textarea placeholder="Error" aria-invalid={true} defaultValue="Invalid content" />

// Controlled with validation
const [val, setVal] = useState('')
<Textarea
  value={val}
  onChange={(e) => setVal(e.target.value)}
  showCharacterCount
  maxLength={500}
  rows={4}
/>
```

**resize options:** `none` | `vertical` (default) | `horizontal` | `both`

---

## 4. Checkbox

```ts
{
  "name": "createCheckbox",
  "description": "Generates JSX for a Checkbox component.",
  "parameters": {
    "shape":         { "type": "string", "enum": ["square","round"] },
    "checked":       { "type": "boolean" },
    "indeterminate": { "type": "boolean" },
    "disabled":      { "type": "boolean" },
    "onCheckedChange": { "type": "function", "signature": "(checked: boolean | 'indeterminate') => void" }
  }
}
```

Figma Checkbox Base -> using Checkbox

**Import**

```tsx
import { Checkbox } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Basic with label
<div className="flex items-center space-x-2">
  <Checkbox id="terms" shape="square" />
  <label htmlFor="terms" className="text-sm">Accept terms</label>
</div>

// Controlled
const [checked, setChecked] = useState(false)
<Checkbox checked={checked} onCheckedChange={(v) => setChecked(!!v)} />

o// Indeterminate (select-all pattern)
<Checkbox checked indeterminate onCheckedChange={(v) => {...}} />

// Rounded shape
<Checkbox shape="round" checked />

// Disabled states
<Checkbox disabled />
<Checkbox checked disabled />
<Checkbox indeterminate disabled />
```

**shapes:** `square` (default) | `round`

---

## 5. Switch

```ts
{
  "name": "createSwitch",
  "description": "Generates JSX for a Switch toggle component.",
  "parameters": {
    "size":            { "type": "string", "enum": ["sm","md"] },
    "checked":         { "type": "boolean" },
    "disabled":        { "type": "boolean" },
    "onCheckedChange": { "type": "function", "signature": "(checked: boolean | 'indeterminate') => void" }
  }
}
```

**Import**

```tsx
import { Switch } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Basic
<div className="flex items-center space-x-2">
  <Switch id="wifi" />
  <label htmlFor="wifi" className="text-sm">Wi-Fi</label>
</div>

// Controlled
const [on, setOn] = useState(false)
<Switch checked={on} onCheckedChange={(v) => setOn(!!v)} />

// Settings row pattern
<div className="flex items-center justify-between">
  <label htmlFor="notifications" className="text-sm font-medium">Notifications</label>
  <Switch id="notifications" checked={on} onCheckedChange={(v) => setOn(!!v)} />
</div>

// Small size
<Switch size="sm" checked />

// Disabled
<Switch disabled />
<Switch checked disabled />
```

**sizes:** `sm` | `md` (default)

---

## 6. Badge

```ts
{
  "name": "createBadge",
  "description": "Generates JSX for a Badge component.",
  "parameters": {
    "variant":  { "type": "string", "enum": ["default","secondary","outlined","text"] },
    "color":    { "type": "string", "enum": ["default","success","warning","error","info"] },
    "shape":    { "type": "string", "enum": ["round","circle"] },
    "showIcon": { "type": "boolean" },
    "icon":     { "type": "ReactNode", "description": "Custom icon, e.g. <CircleCheckIcon size={16} />" },
    "children": { "type": "string" }
  }
}
```

**Import**

```tsx
import { Badge } from "@aioz-ui/core-v3/components";
import { CircleCheckIcon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Default badge
<Badge variant="secondary" color="default" shape="round">Badge Label</Badge>

// Status badges
<Badge variant="secondary" color="success" shape="round" showIcon>Active</Badge>
<Badge variant="secondary" color="warning" shape="round" showIcon>Pending</Badge>
<Badge variant="secondary" color="error"   shape="round" showIcon>Failed</Badge>
<Badge variant="secondary" color="info"    shape="round" showIcon>Info</Badge>

// With custom icon
<Badge variant="secondary" color="info" shape="round" showIcon icon={<CircleCheckIcon size={16} />}>
  Verified
</Badge>

// Outlined
<Badge variant="outlined" color="default" shape="round">Outlined</Badge>

// Text only
<Badge variant="text" color="success">Text Badge</Badge>
```

**variants:** `default` | `secondary` | `outlined` | `text`
**colors:** `default` | `success` | `warning` | `error` | `info`
**shapes:** `round` | `circle`

---

## 7. Avatar

```ts
{
  "name": "createAvatar",
  "description": "Generates JSX for an Avatar component with optional status and icon overlays.",
  "parameters": {
    "size":         { "type": "string", "enum": ["xxs","xs","sm","md","lg","xl","2xl","3xl","4xl","5xl","6xl"] },
    "shape":        { "type": "string", "enum": ["circle","square"] },
    "src":          { "type": "string", "description": "Image URL" },
    "fallbackText": { "type": "string", "description": "Initials shown when image fails, e.g. 'CN'" },
    "showStatus":   { "type": "boolean" },
    "statusVariant":{ "type": "string", "enum": ["default","online"] },
    "showIcon":     { "type": "boolean", "description": "Overlay action icon (e.g. edit)" }
  }
}
```

**Import**

```tsx
import {
  Avatar,
  AvatarFallback,
  AvatarIcon,
  AvatarImage,
  AvatarStatus,
} from "@aioz-ui/core-v3/components";
import { Pencil01Icon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Basic avatar with image
<Avatar size="lg" shape="circle">
  <AvatarImage src="https://github.com/shadcn.png" alt="@shadcn" />
  <AvatarFallback size="lg">CN</AvatarFallback>
</Avatar>

// Fallback only (no image)
<Avatar size="md" shape="circle">
  <AvatarFallback size="md">AB</AvatarFallback>
</Avatar>

// With online status indicator
<div className="relative inline-block">
  <Avatar size="lg" shape="circle">
    <AvatarImage src="https://github.com/shadcn.png" alt="@shadcn" />
    <AvatarFallback size="lg">CN</AvatarFallback>
  </Avatar>
  <AvatarStatus size="lg" variant="online" avatarShape="circle" />
</div>

// With edit icon overlay
<div className="relative inline-block">
  <Avatar size="lg" shape="circle">
    <AvatarImage src="https://github.com/shadcn.png" alt="@shadcn" />
    <AvatarFallback size="lg">CN</AvatarFallback>
  </Avatar>
  <AvatarIcon size="lg" avatarShape="circle">
    <Pencil01Icon size={14} />
  </AvatarIcon>
</div>
```

**Icon size guide by avatar size:** `xxs`→2, `xs`→6, `sm`→8, `md`→12, `lg`→14, `xl`→16, `2xl`→16, `3xl`→16, `4xl`→24, `5xl`→32, `6xl`→48
**sizes:** `xxs` | `xs` | `sm` | `md` | `lg` | `xl` | `2xl` | `3xl` | `4xl` | `5xl` | `6xl`
**shapes:** `circle` | `square`

---

## 8. Card

```ts
{
  "name": "createCard",
  "description": "Generates JSX for a Card container component.",
  "parameters": {
    "title":       { "type": "string" },
    "description": { "type": "string" },
    "children":    { "type": "ReactNode", "description": "Main body content" },
    "className":   { "type": "string", "description": "Tailwind width, e.g. w-[350px]" }
  }
}
```

**Import**

```tsx
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Full card
<Card className="w-[350px]">
  <CardContent>
    <CardHeader>
      <CardTitle>Card Title</CardTitle>
      <CardDescription>Supporting description text</CardDescription>
    </CardHeader>
    <p className="text-sm">Main card content goes here.</p>
  </CardContent>
</Card>

// Content only (no header)
<Card className="w-[350px]">
  <CardContent>
    <p className="text-sm">Simple content card.</p>
  </CardContent>
</Card>

// Grid of cards
<div className="flex gap-4 flex-wrap max-w-[800px]">
  {items.map((item) => (
    <Card key={item.id} className="flex-1 min-w-[250px]">
      <CardContent>
        <CardHeader>
          <CardTitle>{item.title}</CardTitle>
          <CardDescription>{item.description}</CardDescription>
        </CardHeader>
        <p className="text-sm">{item.body}</p>
      </CardContent>
    </Card>
  ))}
</div>
```

---

## 9. Dialog

```ts
{
  "name": "createDialog",
  "description": "Generates JSX for a Dialog (modal) component.",
  "parameters": {
    "overlayType": { "type": "string", "enum": ["default","transparent"], "description": "Overlay background style" },
    "title":       { "type": "string" },
    "description": { "type": "string" },
    "trigger":     { "type": "ReactNode", "description": "Element that opens the dialog" },
    "footer":      { "type": "ReactNode", "description": "Action buttons in the footer" }
  }
}
```

**Import**

```tsx
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
  DialogFooter,
  DialogTrigger,
  DialogClose,
  Button,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Standard dialog
const [open, setOpen] = useState(false)
<Dialog open={open} onOpenChange={setOpen}>
  <DialogTrigger asChild>
    <Button variant="primary" size="md">Open Dialog</Button>
  </DialogTrigger>
  <DialogContent overlayType="default">
    <DialogHeader>
      <DialogTitle>Dialog Title</DialogTitle>
      <DialogDescription>Supporting description text.</DialogDescription>
    </DialogHeader>
    <div className="py-4">
      <p className="text-sm text-content-sec">Dialog body content here.</p>
    </div>
    <DialogFooter>
      <DialogClose asChild>
        <Button variant="neutral" size="md">Cancel</Button>
      </DialogClose>
      <Button variant="primary" size="md">Confirm</Button>
    </DialogFooter>
  </DialogContent>
</Dialog>

// Confirmation / danger dialog
<Dialog open={open} onOpenChange={setOpen}>
  <DialogTrigger asChild>
    <Button variant="danger" size="md">Delete Item</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Are you sure?</DialogTitle>
      <DialogDescription>This action cannot be undone.</DialogDescription>
    </DialogHeader>
    <DialogFooter>
      <DialogClose asChild>
        <Button variant="neutral" size="md">Cancel</Button>
      </DialogClose>
      <Button variant="danger" size="md">Delete</Button>
    </DialogFooter>
  </DialogContent>
</Dialog>

// Transparent overlay
<DialogContent overlayType="transparent">...</DialogContent>
```

**overlayType:** `default` | `transparent`

---

## 10. Tabs

```ts
{
  "name": "createTabs",
  "description": "Generates JSX for a Tabs component.",
  "parameters": {
    "size":          { "type": "string", "enum": ["sm","md","lg"] },
    "withAnimation": { "type": "boolean", "description": "Animated spring border indicator on TabsList" },
    "defaultValue":  { "type": "string", "description": "Default active tab value" },
    "tabs": {
      "type": "array",
      "items": {
        "value":   { "type": "string" },
        "label":   { "type": "string" },
        "content": { "type": "ReactNode" },
        "disabled":{ "type": "boolean" }
      }
    }
  }
}
```

**Import**

```tsx
import {
  Tabs,
  TabsContent,
  TabsList,
  TabsTrigger,
} from "@aioz-ui/core-v3/components";
import { Home01Icon, SettingsIcon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Basic tabs
<Tabs defaultValue="tab1">
  <TabsList>
    <TabsTrigger value="tab1" size="md">Tab 1</TabsTrigger>o
  </TabsList>
  <TabsContent value="home">Home content</TabsContent>
  <TabsContent value="about">About content</TabsContent>
</Tabs>

// With icons in trigger
<TabsTrigger value="home" className="flex items-center gap-2">
  <Home01Icon />
  Home
</TabsTrigger>

// Disabled tab
<TabsTrigger value="locked" disabled>Locked</TabsTrigger>
```

**sizes:** `sm` | `md` (default) | `lg`

---

## 11. Tooltip

```ts
{
  "name": "createTooltip",
  "description": "Generates JSX for a Tooltip component.",
  "parameters": {
    "variant":       { "type": "string", "enum": ["default","error","success","warning","info"] },
    "side":          { "type": "string", "enum": ["top","right","bottom","left"] },
    "showArrow":     { "type": "boolean" },
    "showCloseIcon": { "type": "boolean" },
    "leftIcon":      { "type": "ReactNode" },
    "onClose":       { "type": "function" },
    "trigger":       { "type": "ReactNode" },
    "content":       { "type": "ReactNode" }
  }
}
```

**Import**

```tsx
import {
  Tooltip,
  TooltipContent,
  TooltipProvider,
  TooltipTrigger,
  Button,
} from "@aioz-ui/core-v3/components";
import { CircleIcon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Always wrap tooltips in TooltipProvider
<TooltipProvider>
  <Tooltip>
    <TooltipTrigger asChild>
      <Button variant="primary" size="md">Hover me</Button>
    </TooltipTrigger>
    <TooltipContent variant="default" showArrow>
      <p>This is a tooltip</p>
    </TooltipContent>
  </Tooltip>
</TooltipProvider>

// Positioned tooltip
<TooltipContent side="bottom" variant="info">
  <p>Info on bottom</p>
</TooltipContent>

// With left icon and close button
<TooltipContent
  variant="error"
  leftIcon={<CircleIcon size={20} />}
  showCloseIcon
  onClose={() => console.log('closed')}
>
  <p>Error with actions</p>
</TooltipContent>
```

**variants:** `default` | `error` | `success` | `warning` | `info`
**side:** `top` | `right` | `bottom` | `left`

---

## 12. Accordion

```ts
{
  "name": "createAccordion",
  "description": "Generates JSX for an Accordion component.",
  "parameters": {
    "type":        { "type": "string", "enum": ["single","multiple"] },
    "collapsible": { "type": "boolean" },
    "items": {
      "type": "array",
      "items": {
        "value":   { "type": "string" },
        "trigger": { "type": "string" },
        "content": { "type": "string" }
      }
    }
  }
}
```

**Import**

```tsx
import {
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Single collapsible
<Accordion type="single" collapsible>
  <AccordionItem value="item-1">
    <AccordionTrigger>Is it accessible?</AccordionTrigger>
    <AccordionContent>Yes. It adheres to the WAI-ARIA design pattern.</AccordionContent>
  </AccordionItem>
  <AccordionItem value="item-2">
    <AccordionTrigger>Is it styled?</AccordionTrigger>
    <AccordionContent>Yes. It comes with default styles that match the design system.</AccordionContent>
  </AccordionItem>
</Accordion>

// Multiple items open simultaneously
<Accordion type="multiple">
  <AccordionItem value="faq-1">
    <AccordionTrigger>FAQ Question 1</AccordionTrigger>
    <AccordionContent>Answer to question 1.</AccordionContent>
  </AccordionItem>
</Accordion>
```

---

## 13. Progress

```ts
{
  "name": "createProgress",
  "description": "Generates JSX for a Progress bar component.",
  "parameters": {
    "value":     { "type": "number", "description": "0–100" },
    "showValue": { "type": "boolean", "description": "Show percentage text label" }
  }
}
```

**Import**

```tsx
import { Progress } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Static
<div className="w-[400px]">
  <Progress value={65} showValue={true} />
</div>

// Without label
<Progress value={40} showValue={false} />

// Animated (controlled)
const [progress, setProgress] = useState(0)
useEffect(() => {
  const timer = setInterval(() => {
    setProgress((p) => (p >= 100 ? 0 : p + 1))
  }, 50)
  return () => clearInterval(timer)
}, [])
<Progress value={progress} />

// Multiple bars
<div className="space-y-4">
  <Progress value={85} showValue={false} />
  <Progress value={60} showValue={false} />
  <Progress value={35} showValue={false} />
</div>
```

---

## 14. Separator

```ts
{
  "name": "createSeparator",
  "description": "Generates JSX for a Separator (divider) component.",
  "parameters": {
    "orientation": { "type": "string", "enum": ["horizontal","vertical"] },
    "decorative":  { "type": "boolean" },
    "className":   { "type": "string", "description": "Use h-px for horizontal, w-px h-full for vertical" }
  }
}
```

**Import**

```tsx
import { Separator } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Horizontal
<Separator orientation="horizontal" decorative className="h-px" />

// Vertical (needs flex container with height)
<div className="flex h-20 items-center space-x-4">
  <span>Item 1</span>
  <Separator orientation="vertical" className="w-px h-full" />
  <span>Item 2</span>
</div>

// In a list (breadcrumb-style)
<div className="flex h-5 items-center space-x-4 text-sm">
  <div>Blog</div>
  <Separator orientation="vertical" className="h-full w-px" />
  <div>Docs</div>
  <Separator orientation="vertical" className="h-full w-px" />
  <div>Source</div>
</div>
```

---

## 15. DropdownMenu

```ts
{
  "name": "createDropdownMenu",
  "description": "Generates JSX for a DropdownMenu component.",
  "parameters": {
    "size":     { "type": "string", "enum": ["sm","md","lg"] },
    "trigger":  { "type": "ReactNode" },
    "items": {
      "type": "array",
      "items": {
        "label":    { "type": "string" },
        "value":    { "type": "string" },
        "selected": { "type": "boolean" },
        "onSelect": { "type": "function" }
      }
    }
  }
}
```

**Import**

```tsx
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
  Button,
} from "@aioz-ui/core-v3/components";
import { ChevronDownIcon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Basic dropdown
const [selected, setSelected] = useState('')
<DropdownMenu>
  <DropdownMenuTrigger asChild>
    <Button variant="primary" size="md">
      Options
      <ChevronDownIcon size={16} className="ml-2" />
    </Button>
  </DropdownMenuTrigger>
  <DropdownMenuContent>
    <DropdownMenuItem size="lg" selected={selected === 'opt1'} onSelect={() => setSelected('opt1')}>
      Option 1
    </DropdownMenuItem>
    <DropdownMenuItem size="lg" selected={selected === 'opt2'} onSelect={() => setSelected('opt2')}>
      Option 2
    </DropdownMenuItem>
    <DropdownMenuSeparator />
    <DropdownMenuItem size="lg" onSelect={() => setSelected('danger')}>
      Danger Action
    </DropdownMenuItem>
  </DropdownMenuContent>
</DropdownMenu>
```

**item sizes:** `sm` | `md` | `lg` (default)

---

---

## 16. Table

**Import**

```tsx
import {
  Table,
  Header,
  Body,
  Footer,
  Row,
  Cell,
  HeadCell,
} from "@aioz-ui/core-v3/components";
```

**Props**

- `Table`: `containerClassName?`, `topComponent?`, `bottomComponent?` — slots rendered above/below the `<table>`
- `Row`: `hoverable?` (hover bg), `striped?` (even-row bg)
- `Cell`: wraps `<td>` — default class `px-4 py-5 text-body-01`
- `HeadCell`: wraps `<th>` — default class `p-4 py-2 text-body-01`

**Examples**

```tsx
// Basic data table
<Table>
  <Header>
    <tr>
      <HeadCell className="text-left text-subheadline-02 text-subtitle-neutral w-2/5">Site URL</HeadCell>
      <HeadCell className="text-left text-subheadline-02 text-subtitle-neutral">
        <div className="flex items-center gap-1">
          Status <FilterIcon size={14} />
        </div>
      </HeadCell>
      <HeadCell className="text-left text-subheadline-02 text-subtitle-neutral">
        <div className="flex items-center gap-1">
          Date Added <ArrowDownIcon size={14} />
        </div>
      </HeadCell>
      <HeadCell className="text-left text-subheadline-02 text-subtitle-neutral">Quick Action</HeadCell>
    </tr>
  </Header>
  <Body>
    {rows.map((row) => (
      <Row key={row.id} hoverable>
        <Cell className="text-title-neutral font-medium">{row.url}</Cell>
        <Cell><StatusBadge status={row.status} /></Cell>
        <Cell className="text-subtitle-neutral">{row.date}</Cell>
        <Cell>
          <div className="flex items-center gap-2">
            <button className="w-8 h-8 rounded-lg border border-border-neutral flex items-center justify-center text-icon-neutral hover:bg-sf-neutral transition-colors">
              <EyeOpenIcon size={16} />
            </button>
            <button className="w-8 h-8 rounded-lg border border-border-error flex items-center justify-center text-onsf-text-error hover:bg-sf-error-sec transition-colors">
              <Trash01Icon size={16} />
            </button>
          </div>
        </Cell>
      </Row>
    ))}
  </Body>
</Table>

// Table with top/bottom slots (search + pagination)
<Table
  bottomComponent={
    <div className="flex items-center justify-between px-4 py-3 border-t border-border-neutral">
      <span className="text-body-02 text-subtitle-neutral">Total {rows.length} items</span>
      <PaginationGroup
        currentPage={currentPage}
        totalPages={totalPages}
        handlePageChange={setCurrentPage}
        showFirstLast
      />
    </div>
  }
>
  {/* ... Header + Body ... */}
</Table>
```

---

## 17. Pagination

**Import**

```tsx
import { PaginationGroup } from "@aioz-ui/core-v3/components";
// Or individual pieces:
import {
  Pagination,
  PaginationContent,
  PaginationItem,
  PaginationLink,
  PaginationNext,
  PaginationPrevious,
  PaginationFirst,
  PaginationLast,
  PaginationEllipsis,
} from "@aioz-ui/core-v3/components";
```

**PaginationGroup props**
| Prop | Type | Default | Description |
|---|---|---|---|
| `currentPage` | `number` | — | Active page (1-based) |
| `totalPages` | `number` | — | Total page count |
| `handlePageChange` | `(page: number) => void` | — | Called on page click |
| `showFirstLast` | `boolean` | `true` | Show first/last arrow buttons |
| `iconSize` | `"sm" \| "md" \| "lg"` | `"lg"` | Arrow icon size |
| `paginationClass` | `string` | `""` | Extra class on the nav element |

**Examples**

```tsx
// Recommended: use PaginationGroup (all-in-one)
const [currentPage, setCurrentPage] = useState(1)
const totalPages = 10

<PaginationGroup
  currentPage={currentPage}
  totalPages={totalPages}
  handlePageChange={setCurrentPage}
  showFirstLast
/>

// Typically placed inside a Table bottomComponent
<Table
  bottomComponent={
    <div className="flex items-center justify-between px-4 py-3 border-t border-border-neutral">
      <span className="text-body-02 text-subtitle-neutral">Total 3 items</span>
      <PaginationGroup
        currentPage={currentPage}
        totalPages={totalPages}
        handlePageChange={setCurrentPage}
        showFirstLast
      />
    </div>
  }
>
```

---

## 18. Sidebar

**Import**

```tsx
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarProvider,
  useSidebar,
} from "@aioz-ui/core-v3/components";
```

**SidebarProvider props**
| Prop | Type | Default |
|---|---|---|
| `defaultOpen` | `boolean` | `true` |
| `width` | `string` | `"12rem"` |
| `widthIcon` | `string` | `"5.75rem"` |

**Sidebar props**
| Prop | Type | Options | Default |
|---|---|---|---|
| `collapsible` | `string` | `"offcanvas" \| "icon" \| "none"` | `"offcanvas"` |
| `variant` | `string` | `"sidebar" \| "floating" \| "inset"` | `"sidebar"` |
| `side` | `string` | `"left" \| "right"` | `"left"` |

**SidebarMenuButton props**
| Prop | Type | Description |
|---|---|---|
| `isActive` | `boolean` | Highlights the button as the active nav item |
| `asChild` | `boolean` | Render as child element |

**Full page layout example**

```tsx
"use client";
import { useState } from "react";
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarProvider,
} from "@aioz-ui/core-v3/components";
import {
  BarChart01Icon,
  ComputerIcon,
  Wallet01Icon,
  Book01Icon,
  ChevronDownIcon,
} from "@aioz-ui/icon-react";

const navItems = [
  { label: "Dashboard", icon: <BarChart01Icon size={16} />, active: false },
  { label: "Site Management", icon: <ComputerIcon size={16} />, active: true },
  { label: "Wallet", icon: <Wallet01Icon size={16} />, active: false },
  { label: "Policies", icon: <Book01Icon size={16} />, active: false },
];

export default function AppLayout({ children }: { children: React.ReactNode }) {
  return (
    <SidebarProvider defaultOpen width="180px">
      <div className="bg-sf-screen flex min-h-screen w-full">
        {/* Sidebar */}
        <Sidebar
          collapsible="none"
          className="border-border-neutral w-[180px] border-r"
        >
          <SidebarHeader className="px-4 pt-5 pb-4">
            <div className="flex items-center gap-2">
              <div className="bg-sf-pri flex h-6 w-6 items-center justify-center rounded">
                <span className="text-body-03 font-bold text-white">A</span>
              </div>
              <span className="text-subheadline-02 text-title-neutral">
                AIOZ Ads
              </span>
            </div>
          </SidebarHeader>

          <SidebarContent>
            <SidebarGroup className="px-3 pb-0">
              <SidebarMenu>
                {navItems.map((item) => (
                  <SidebarMenuItem key={item.label}>
                    <SidebarMenuButton
                      isActive={item.active}
                      className={
                        item.active
                          ? "bg-sf-neutral text-title-neutral"
                          : "text-subtitle-neutral hover:bg-sf-neutral hover:text-title-neutral"
                      }
                    >
                      <span className="shrink-0 text-current">{item.icon}</span>
                      <span className="text-body-02 truncate">
                        {item.label}
                      </span>
                    </SidebarMenuButton>
                  </SidebarMenuItem>
                ))}
              </SidebarMenu>
            </SidebarGroup>
          </SidebarContent>

          <SidebarFooter className="px-3 pb-4">
            <button className="hover:bg-sf-neutral flex w-full items-center gap-2 rounded-lg px-2 py-2 transition-colors">
              <div className="bg-sf-sec flex h-7 w-7 shrink-0 items-center justify-center rounded-full">
                <span className="text-subheadline-03 text-sf-pri">JD</span>
              </div>
              <span className="text-body-02 text-title-neutral flex-1 truncate text-left">
                Jane Doe
              </span>
              <ChevronDownIcon
                size={14}
                className="text-icon-neutral shrink-0"
              />
            </button>
          </SidebarFooter>
        </Sidebar>

        {/* Main content area */}
        <SidebarInset className="bg-sf-screen flex min-w-0 flex-1 flex-col">
          <header className="bg-sf-object border-border-neutral flex items-center border-b px-6 py-3">
            <h1 className="text-subheadline-01 text-title-neutral">
              Page Title
            </h1>
          </header>
          <div className="flex-1 p-6">{children}</div>
        </SidebarInset>
      </div>
    </SidebarProvider>
  );
}
```

## 19. Select

```ts
{
  "name": "createSelect",
  "description": "Generates JSX for a Select dropdown component.",
  "parameters": {
    "placeholder":       { "type": "string" },
    "disabled":          { "type": "boolean" },
    "showIcon":          { "type": "boolean", "description": "Show chevron icon on trigger" },
    "showStartComponent":{ "type": "boolean", "description": "Show a leading icon/component inside the trigger" },
    "locationCheckIcon": { "type": "string", "enum": ["left","right"], "description": "Check icon position in items" },
    "showCheckIcon":     { "type": "boolean", "description": "Show check icon on selected item" }
  }
}
```

**Import**

```tsx
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectLabel,
  SelectTrigger,
  SelectValue,
} from "@aioz-ui/core-v3/components";
import { Search01Icon } from "@aioz-ui/icon-react";
```

**Examples**

````tsx
// Basic select with placeholder
const [value, setValue] = useState("");

<Select value={value} onValueChange={setValue}>
  <SelectTrigger className="w-64">
    <SelectValue placeholder="Select a fruit" />
  </SelectTrigger>
  <SelectContent>
    <SelectGroup>
      <SelectLabel>Fruits</SelectLabel>
      <SelectItem value="apple">Apple</SelectItem>
      <SelectItem value="banana">Banana</SelectItem>
      <SelectItem value="blueberry">Blueberry</SelectItem>
      <SelectItem value="grapes">Grapes</SelectItem>
      <SelectItem value="pineapple">Pineapple</SelectItem>
    </SelectGroup>
  </SelectContent>
</Select>

// With leading search icon and custom width
const [value, setValue] = useState("");

<div className="w-80">
  <Select value={value} onValueChange={setValue}>
    <SelectTrigger
      className="w-full"
      icon
      startComponent={<Search01Icon size={16} className="text-icon-neutral" />}
    >
      <SelectValue placeholder="Search fruits..." />
    </SelectTrigger>
    <SelectContent>
      <SelectGroup>
        <SelectLabel>Fruits</SelectLabel>
        <SelectItem value="apple">Apple</SelectItem>
        <SelectItem value="banana">Banana</SelectItem>
        <SelectItem value="blueberry">Blueberry</SelectItem>
        <SelectItem value="grapes">Grapes</SelectItem>
        <SelectItem value="pineapple">Pineapple</SelectItem>
      </SelectGroup>
    </SelectContent>
  </Select>
</div>

// Disabled select
<Select disabled>
  <SelectTrigger className="w-64">
    <SelectValue placeholder="Disabled select" />
  </SelectTrigger>
  <SelectContent>
    <SelectGroup>
      <SelectItem value="apple">Apple</SelectItem>
    </SelectGroup>
  </SelectContent>
</Select>

// Right-aligned check icon and hidden check
const [value, setValue] = useState("apple");

<Select value={value} onValueChange={setValue}>
  <SelectTrigger className="w-64">
    <SelectValue />
  </SelectTrigger>
  <SelectContent>
    <SelectGroup>
      <SelectLabel>Fruits</SelectLabel>
      <SelectItem value="apple" locationCheckIcon="right" showCheckIcon>
        Apple
      </SelectItem>
      <SelectItem value="banana" locationCheckIcon="right" showCheckIcon={false}>
        Banana (no check)
      </SelectItem>
    </SelectGroup>
  </SelectContent>
</Select>



## 20. Breadcrumb

```ts
{
  "name": "createBreadcrumb",
  "description": "Generates JSX for a Breadcrumb navigation component.",
  "parameters": {
    "items": {
      "type": "array",
      "items": {
        "label":   { "type": "string" },
        "href":    { "type": "string" },
        "current": { "type": "boolean" }
      }
    }
  }
}
````

**Import**

```tsx
import {
  Breadcrumb,
  BreadcrumbEllipsis,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Basic breadcrumb
<Breadcrumb>
  <BreadcrumbList>
    <BreadcrumbItem>
      <BreadcrumbLink href="/">Home</BreadcrumbLink>
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbLink href="/projects">Projects</BreadcrumbLink>
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbPage>Project Detail</BreadcrumbPage>
    </BreadcrumbItem>
  </BreadcrumbList>
</Breadcrumb>

// With ellipsis when there are many levels
<Breadcrumb>
  <BreadcrumbList>
    <BreadcrumbItem>
      <BreadcrumbLink href="/">Home</BreadcrumbLink>
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbEllipsis />
    </BreadcrumbItem>
    <BreadcrumbSeparator />
    <BreadcrumbItem>
      <BreadcrumbPage>Current Page</BreadcrumbPage>
    </BreadcrumbItem>
  </BreadcrumbList>
</Breadcrumb>
```

---

## 21. Calendar

```ts
{
  "name": "createCalendar",
  "description": "Generates JSX for a Calendar date picker component.",
  "parameters": {
    "mode":        { "type": "string", "enum": ["single","multiple","range"], "description": "Selection mode" },
    "selected":    { "type": "Date | Date[] | { from: Date; to?: Date }" },
    "onSelect":    { "type": "function", "signature": "(value) => void" },
    "disabled":    { "type": "function", "signature": "(date: Date) => boolean", "description": "Disable specific dates" }
  }
}
```

**Import**

```tsx
import { Calendar } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Single date
const [date, setDate] = useState<Date | undefined>(new Date());

<Calendar mode="single" selected={date} onSelect={setDate} />;

// Date range with weekend disabled
const [range, setRange] = useState<{ from?: Date; to?: Date }>({});

<Calendar
  mode="range"
  selected={range}
  onSelect={setRange}
  disabled={(date) => date.getDay() === 0 || date.getDay() === 6}
/>;
```

---

## 22. Popover

```ts
{
  "name": "createPopover",
  "description": "Generates JSX for a Popover component.",
  "parameters": {
    "trigger": { "type": "ReactNode" },
    "content": { "type": "ReactNode" }
  }
}
```

**Import**

```tsx
import {
  Popover,
  PopoverTrigger,
  PopoverContent,
} from "@aioz-ui/core-v3/components";
import { Button } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
<Popover>
  <PopoverTrigger asChild>
    <Button variant="primary" size="md">
      Open popover
    </Button>
  </PopoverTrigger>
  <PopoverContent className="w-64">
    <p className="text-body-02 text-title-neutral">
      Popover content goes here.
    </p>
  </PopoverContent>
</Popover>
```

---

## 23. Sheet

```ts
{
  "name": "createSheet",
  "description": "Generates JSX for a Sheet (side panel) component.",
  "parameters": {
    "side":        { "type": "string", "enum": ["top","right","bottom","left"] },
    "open":        { "type": "boolean" },
    "onOpenChange":{ "type": "function", "signature": "(open: boolean) => void" },
    "title":       { "type": "string" },
    "description": { "type": "string" }
  }
}
```

**Import**

```tsx
import {
  Sheet,
  SheetClose,
  SheetContent,
  SheetDescription,
  SheetFooter,
  SheetHeader,
  SheetOverlay,
  SheetPortal,
  SheetTitle,
  SheetTrigger,
  Button,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [open, setOpen] = useState(false);

<Sheet open={open} onOpenChange={setOpen}>
  <SheetTrigger asChild>
    <Button variant="primary" size="md">
      Open sheet
    </Button>
  </SheetTrigger>
  <SheetContent side="right">
    <SheetHeader>
      <SheetTitle>Sheet title</SheetTitle>
      <SheetDescription>Additional context in a side panel.</SheetDescription>
    </SheetHeader>
    <div className="py-4">
      <p className="text-body-02 text-subtitle-neutral">Body content.</p>
    </div>
    <SheetFooter>
      <SheetClose asChild>
        <Button variant="neutral" size="md">
          Close
        </Button>
      </SheetClose>
    </SheetFooter>
  </SheetContent>
</Sheet>;
```

---

## 24. Skeleton

```ts
{
  "name": "createSkeleton",
  "description": "Generates JSX for a Skeleton loading placeholder.",
  "parameters": {
    "className": { "type": "string", "description": "Width, height, and shape utilities" }
  }
}
```

**Import**

```tsx
import { Skeleton } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Avatar skeleton
<Skeleton className="h-10 w-10 rounded-full" />

// Text line skeletons
<div className="space-y-2">
  <Skeleton className="h-4 w-[200px] rounded-md" />
  <Skeleton className="h-4 w-[150px] rounded-md" />
</div>
```

---

## 25. Command / CommandDialog

```ts
{
  "name": "createCommandDialog",
  "description": "Generates JSX for a command palette search dialog.",
  "parameters": {
    "open":        { "type": "boolean" },
    "onOpenChange":{ "type": "function", "signature": "(open: boolean) => void" },
    "placeholder": { "type": "string" }
  }
}
```

**Import**

```tsx
import {
  Command,
  CommandDialog,
  CommandEmpty,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
  CommandSeparator,
  CommandShortcut,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [open, setOpen] = useState(false);

<CommandDialog open={open} onOpenChange={setOpen}>
  <Command>
    <CommandInput placeholder="Search commands..." />
    <CommandList>
      <CommandEmpty>No results found.</CommandEmpty>
      <CommandGroup heading="General">
        <CommandItem>
          New File
          <CommandShortcut>⌘N</CommandShortcut>
        </CommandItem>
        <CommandItem>Open...</CommandItem>
      </CommandGroup>
      <CommandSeparator />
      <CommandGroup heading="Navigation">
        <CommandItem>Go to Dashboard</CommandItem>
      </CommandGroup>
    </CommandList>
  </Command>
</CommandDialog>;
```

---

## 26. DatePicker

```ts
{
  "name": "createDatePicker",
  "description": "Generates JSX for a single date picker input.",
  "parameters": {
    "date":     { "type": "Date" },
    "onChange": { "type": "function", "signature": "(date?: Date) => void" },
    "placeholder": { "type": "string" }
  }
}
```

**Import**

```tsx
import { DatePicker } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [date, setDate] = useState<Date | undefined>();

<DatePicker date={date} onChange={setDate} placeholder="Pick a date" />;
```

---

## 27. DatePickerWithRange

```ts
{
  "name": "createDatePickerWithRange",
  "description": "Generates JSX for a date range picker input.",
  "parameters": {
    "from": { "type": "Date" },
    "to":   { "type": "Date" },
    "onChange": { "type": "function", "signature": "(range: { from?: Date; to?: Date }) => void" }
  }
}
```

**Import**

```tsx
import { DatePickerWithRange } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [range, setRange] = useState<{ from?: Date; to?: Date }>({});

<DatePickerWithRange from={range.from} to={range.to} onChange={setRange} />;
```

---

## 28. InputCurrency

```ts
{
  "name": "createInputCurrency",
  "description": "Generates JSX for a currency input field.",
  "parameters": {
    "value":        { "type": "number" },
    "onValueChange":{ "type": "function", "signature": "(value?: number) => void" },
    "prefix":       { "type": "string", "description": "Currency symbol, e.g. '$'" },
    "placeholder":  { "type": "string" }
  }
}
```

**Import**

```tsx
import { InputCurrency } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [amount, setAmount] = useState<number | undefined>();

<InputCurrency
  value={amount}
  onValueChange={setAmount}
  prefix="$"
  placeholder="0.00"
/>;
```

---

## 29. InputOTP

```ts
{
  "name": "createInputOTP",
  "description": "Generates JSX for a multi-slot OTP input.",
  "parameters": {
    "length":      { "type": "number" },
    "value":       { "type": "string" },
    "onChange":    { "type": "function", "signature": "(value: string) => void" },
    "separator":   { "type": "boolean", "description": "Show visual separator between groups" }
  }
}
```

**Import**

```tsx
import {
  InputOTP,
  InputOTPGroup,
  InputOTPSlot,
  InputOTPSeparator,
} from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [otp, setOtp] = useState("");

<InputOTP maxLength={6} value={otp} onChange={setOtp}>
  <InputOTPGroup>
    <InputOTPSlot index={0} />
    <InputOTPSlot index={1} />
    <InputOTPSlot index={2} />
  </InputOTPGroup>
  <InputOTPSeparator />
  <InputOTPGroup>
    <InputOTPSlot index={3} />
    <InputOTPSlot index={4} />
    <InputOTPSlot index={5} />
  </InputOTPGroup>
</InputOTP>;
```

---

## 30. Label

```ts
{
  "name": "createLabel",
  "description": "Generates JSX for a form label component.",
  "parameters": {
    "htmlFor": { "type": "string" },
    "text":    { "type": "string" }
  }
}
```

**Import**

```tsx
import { Label } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
<div className="flex flex-col gap-1">
  <Label htmlFor="email">Email address</Label>
  <Input id="email" type="email" placeholder="you@example.com" />
</div>
```

---

## 31. RadioGroup

```ts
{
  "name": "createRadioGroup",
  "description": "Generates JSX for a RadioGroup field.",
  "parameters": {
    "options": {
      "type": "array",
      "items": {
        "label": { "type": "string" },
        "value": { "type": "string" }
      }
    },
    "value":       { "type": "string" },
    "onValueChange": { "type": "function", "signature": "(value: string) => void" }
  }
}
```

**Import**

```tsx
import { RadioGroup, RadioGroupItem } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [plan, setPlan] = useState("basic");

<RadioGroup value={plan} onValueChange={setPlan}>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="basic" id="r1" />
    <Label htmlFor="r1">Basic</Label>
  </div>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="pro" id="r2" />
    <Label htmlFor="r2">Pro</Label>
  </div>
</RadioGroup>;
```

---

## 32. SelectMultiple

```ts
{
  "name": "createSelectMultiple",
  "description": "Generates JSX for a multi-select dropdown.",
  "parameters": {
    "placeholder":   { "type": "string" },
    "values":        { "type": "string[]", "description": "Selected values" },
    "onValuesChange":{ "type": "function", "signature": "(values: string[]) => void" }
  }
}
```

**Import**

```tsx
import { SelectMultiple } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [values, setValues] = useState<string[]>([]);

<SelectMultiple
  placeholder="Select tags"
  values={values}
  onValuesChange={setValues}
/>;
```

---

## 33. Slider

```ts
{
  "name": "createSlider",
  "description": "Generates JSX for a Slider input.",
  "parameters": {
    "min":    { "type": "number" },
    "max":    { "type": "number" },
    "step":   { "type": "number" },
    "value":  { "type": "number[]" },
    "onChange": { "type": "function", "signature": "(value: number[]) => void" }
  }
}
```

**Import**

```tsx
import { Slider } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
const [value, setValue] = useState<number[]>([50]);

<div className="w-64">
  <Slider min={0} max={100} step={1} value={value} onValueChange={setValue} />
</div>;
```

---

## 34. Loading

```ts
{
  "name": "createLoading",
  "description": "Generates JSX for a loading spinner or indicator.",
  "parameters": {
    "size": { "type": "string", "enum": ["sm","md","lg"] }
  }
}
```

**Import**

```tsx
import { Loading } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
<div className="flex items-center gap-2">
  <Loading size="md" />
  <span className="text-body-02 text-subtitle-neutral">Loading data...</span>
</div>
```

---

## 35. Message

```ts
{
  "name": "createMessage",
  "description": "Generates JSX for an inline status message.",
  "parameters": {
    "variant":    { "type": "string", "enum": ["default","success","warning","error","info"] },
    "title":      { "type": "string" },
    "description":{ "type": "string" },
    "closable":   { "type": "boolean" }
  }
}
```

**Import**

```tsx
import { Message } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
<Message variant="success" className="w-full">
  <div className="flex flex-col gap-1">
    <p className="text-body-02 text-title-neutral">Profile updated</p>
    <p className="text-body-03 text-subtitle-neutral">
      Your changes have been saved successfully.
    </p>
  </div>
</Message>
```

---

## 36. Toast

```ts
{
  "name": "createToast",
  "description": "Generates JSX for showing a Toast notification.",
  "parameters": {
    "variant":    { "type": "string", "enum": ["default","success","error","warning","info"] },
    "title":      { "type": "string" },
    "description":{ "type": "string" },
    "duration":   { "type": "number", "description": "Milliseconds before auto-dismiss" }
  }
}
```

**Import**

```tsx
import { toast } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
// Trigger inside an event handler
toast({
  variant: "success",
  title: "Changes saved",
  description: "Your settings have been updated.",
});
```

---

## 37. Tag

```ts
{
  "name": "createTag",
  "description": "Generates JSX for a Tag label component.",
  "parameters": {
    "variant": { "type": "string", "enum": ["default","outline","soft"] },
    "size":    { "type": "string", "enum": ["sm","md","lg"] },
    "closable":{ "type": "boolean" },
    "leftIcon":{ "type": "ReactNode" },
    "children":{ "type": "string" }
  }
}
```

**Import**

```tsx
import { Tag } from "@aioz-ui/core-v3/components";
import { XCloseIcon } from "@aioz-ui/icon-react";
```

**Examples**

```tsx
// Basic tag
<Tag variant="default" size="md">Marketing</Tag>

// Tag with icon and close
<Tag
  variant="soft"
  size="md"
  leftIcon={<XCloseIcon size={12} className="text-icon-neutral" />}
>
  Removable
</Tag>
```

---

## 38. ToggleTabs / ToggleTabContent

```ts
{
  "name": "createToggleTabs",
  "description": "Generates JSX for ToggleTabs, an alternate tabs style.",
  "parameters": {
    "defaultValue": { "type": "string" },
    "tabs": {
      "type": "array",
      "items": {
        "value":   { "type": "string" },
        "label":   { "type": "string" },
        "content": { "type": "ReactNode" }
      }
    }
  }
}
```

**Import**

```tsx
import { ToggleTabs, ToggleTabContent } from "@aioz-ui/core-v3/components";
```

**Examples**

```tsx
<ToggleTabs defaultValue="monthly">
  <div className="flex gap-2">
    <button data-value="monthly" className="px-3 py-1 rounded-lg">
      Monthly
    </button>
    <button data-value="yearly" className="px-3 py-1 rounded-lg">
      Yearly
    </button>
  </div>
  <ToggleTabContent value="monthly">
    <p className="text-body-02 text-title-neutral">Monthly billing content.</p>
  </ToggleTabContent>
  <ToggleTabContent value="yearly">
    <p className="text-body-02 text-title-neutral">Yearly billing content.</p>
  </ToggleTabContent>
</ToggleTabs>
```

---

## Global Rules

1. **V2 only**: Always import from `@aioz-ui/core-v3/components`.
2. **Icons**: Import from `@aioz-ui/icon-react`. Pass size via the `size` prop: `<Search01Icon size={16} />`. Color via `className="text-icon-neutral"`.
3. **Colors**: Use tokens from **colors.md** — never raw Tailwind colors (`text-gray-500`, `bg-white`). Common: `text-title-neutral`, `text-subtitle-neutral`, `bg-sf-screen`, `bg-sf-object`, `border-border-neutral`.
4. **Typography**: Use utilities from **typography.md** — never `text-sm`/`text-base`/`font-medium` in isolation. Common: `text-title-03`, `text-subheadline-01`, `text-body-02`.
5. **State**: Interactive components (Switch, Checkbox, Dialog) need `useState`. Use the controlled pattern shown above.
6. **Defaults**: `size="md"` + `variant="primary"` for Button; `size="md"` for Input/Tabs; `shape="square"` for Checkbox; `shape="circle"` for Avatar.
7. **Tooltip**: Always wrap in `<TooltipProvider>`.
8. **Dialog**: Use `DialogClose asChild` for cancel buttons so they close on click.
9. **Table typography**: HeadCells use `text-subheadline-02 text-subtitle-neutral`; body Cells default to `text-body-01` from component, override color with `text-title-neutral` (primary) or `text-subtitle-neutral` (secondary).
10. **Sidebar active item**: `bg-sf-neutral text-title-neutral`; inactive: `text-subtitle-neutral hover:bg-sf-neutral hover:text-title-neutral`.
11. **Storybook title map**: `UI/Button V2`, `UI/Input V2`, `UI/Badge V2`, `UI/Checkbox V2`, `UI/Switch V2`, `UI/Textarea V2`, `UI/Dialog V2`, `UI/Tabs V2`, `UI/Tooltip V2`, `UI/Avatar V2`, `UI/Card V2`, `UI/Accordion V2`, `UI/Progress V2`, `UI/Separator V2`, `UI/DropdownMenu V2`.

### references/icons.md

---
name: aioz-ui-icons
description: Icon usage guide for AIOZ UI V3. Covers how to convert Figma MCP icon layer names into @aioz-ui/icon-react import names, how to size and color icons, and a reference list of common icons. Read this whenever the Figma MCP returns an icon layer name, or whenever you need to add an icon to a component.
---

# AIOZ UI V3 — Icons Reference

## Source

All icons come from **`@aioz-ui/icon-react`**. Never use SVG literals, emoji, Lucide directly, or any other icon library.

```tsx
import { Search01Icon, Plus01Icon, Wallet01Icon } from '@aioz-ui/icon-react'
```

---

## Figma MCP Layer Name → Import Name

### Transformation Rule (4 steps)

Given a Figma MCP icon layer name like `icon/24px/outline/wallet-01`:

1. **Strip the prefix** — drop everything up to and including the last `/`  
   `icon/24px/outline/wallet-01` → `wallet-01`

2. **Split on hyphens** → `["wallet", "01"]`

3. **PascalCase each segment** → `["Wallet", "01"]`

4. **Join + append `Icon`** → `Wallet01Icon`

### Examples

| Figma MCP Layer Name              | Import Name        |
| --------------------------------- | ------------------ |
| `icon/24px/outline/wallet-01`     | `Wallet01Icon`     |
| `icon/24px/outline/search-01`     | `Search01Icon`     |
| `icon/24px/outline/plus-01`       | `Plus01Icon`       |
| `icon/24px/outline/bar-chart-01`  | `BarChart01Icon`   |
| `icon/24px/outline/chevron-down`  | `ChevronDownIcon`  |
| `icon/24px/outline/chevron-up`    | `ChevronUpIcon`    |
| `icon/24px/outline/chevron-left`  | `ChevronLeftIcon`  |
| `icon/24px/outline/chevron-right` | `ChevronRightIcon` |
| `icon/24px/outline/trash-01`      | `Trash01Icon`      |
| `icon/24px/outline/eye-open`      | `EyeOpenIcon`      |
| `icon/24px/outline/eye-closed`    | `EyeClosedIcon`    |
| `icon/24px/outline/pencil-01`     | `Pencil01Icon`     |
| `icon/24px/outline/settings`      | `SettingsIcon`     |
| `icon/24px/outline/computer`      | `ComputerIcon`     |
| `icon/24px/outline/book-01`       | `Book01Icon`       |
| `icon/24px/outline/home-01`       | `Home01Icon`       |
| `icon/24px/outline/filter`        | `FilterIcon`       |
| `icon/24px/outline/arrow-down`    | `ArrowDownIcon`    |
| `icon/24px/outline/arrow-up`      | `ArrowUpIcon`      |
| `icon/24px/outline/arrow-left`    | `ArrowLeftIcon`    |
| `icon/24px/outline/arrow-right`   | `ArrowRightIcon`   |
| `icon/24px/outline/circle-check`  | `CircleCheckIcon`  |
| `icon/24px/outline/circle`        | `CircleIcon`       |
| `icon/24px/outline/download`      | `DownloadIcon`     |
| `icon/24px/outline/heart`         | `HeartIcon`        |
| `icon/24px/fill/search-01`        | `Search01Icon`     |

> The `outline` / `fill` / `16px` / `24px` prefix segments are all stripped — only the final segment matters.

---

## Usage

### Standard Usage

```tsx
import { Search01Icon } from '@aioz-ui/icon-react'
;<Search01Icon size={16} className="text-icon-neutral" />
```

### Props

| Prop        | Type     | Default | Description                         |
| ----------- | -------- | ------- | ----------------------------------- |
| `size`      | `number` | `24`    | Width and height in px              |
| `className` | `string` | —       | Tailwind class — use for color only |

### Coloring Icons

Icons inherit color via `currentColor`. Always use a design token class:

```tsx
// Standard icon color
<Search01Icon size={16} className="text-icon-neutral" />

// Icon on a colored surface
<TrashIcon size={16} className="text-onsf-text-error" />

// Icon inside a success badge
<CircleCheckIcon size={16} className="text-onsf-text-success" />

// Brand icon
<Wallet01Icon size={16} className="text-onsf-text-pri" />

// Muted icon
<FilterIcon size={14} className="text-content-sec" />
```

### Icon Sizes by Context

| Context                  | Size  |
| ------------------------ | ----- |
| Button (sm)              | 14    |
| Button (md)              | 16    |
| Button (lg)              | 16–18 |
| Table header sort/filter | 14    |
| Sidebar nav item         | 16    |
| Inline body text         | 14–16 |
| Badge                    | 14–16 |
| Avatar overlay (lg)      | 14    |
| Avatar overlay (xl+)     | 16    |
| Tooltip left icon        | 20    |

---

## Common Icon Reference List

```tsx
// Navigation
import {
  Home01Icon,
  BarChart01Icon,
  ComputerIcon,
  Wallet01Icon,
  Book01Icon,
  SettingsIcon,
} from '@aioz-ui/icon-react'

// Actions
import {
  Plus01Icon,
  Pencil01Icon,
  Trash01Icon,
  DownloadIcon,
  Search01Icon,
  FilterIcon,
} from '@aioz-ui/icon-react'

// Arrows & Chevrons
import {
  ArrowUpIcon,
  ArrowDownIcon,
  ArrowLeftIcon,
  ArrowRightIcon,
} from '@aioz-ui/icon-react'
import {
  ChevronUpIcon,
  ChevronDownIcon,
  ChevronLeftIcon,
  ChevronRightIcon,
} from '@aioz-ui/icon-react'

// Status
import { CircleCheckIcon, CircleIcon, HeartIcon } from '@aioz-ui/icon-react'

// Visibility
import { EyeOpenIcon, EyeClosedIcon } from '@aioz-ui/icon-react'
```

---

## What NOT to Do

```tsx
// ❌ SVG literal
<svg viewBox="0 0 24 24"><path d="..." /></svg>

// ❌ Emoji
<span>🔍</span>

// ❌ Lucide directly
import { Search } from 'lucide-react'

// ❌ Wrong naming — no "Icon" suffix
import { Search01 } from '@aioz-ui/icon-react'

// ❌ Raw color on icon
<Search01Icon size={16} className="text-gray-400" />

// ✅ Correct
import { Search01Icon } from '@aioz-ui/icon-react'
<Search01Icon size={16} className="text-icon-neutral" />
```

### references/setup.md

## Setup

### tsconfig.json

```json
{
  "compilerOptions": {
    "paths": {
      "@aioz-ui/core-v3/*": ["../../packages/aioz-ui/packages/core-v3/src/*"],
      "@aioz-ui/icon-react": [
        "../../packages/aioz-ui/packages/icon-react/src/lucide-react.suffixed"
      ]
    }
  }
}
```

### package.json

```json
{
  "dependencies": {
    "@aioz-ui/core-v3": "workspace:^",
    "@aioz-ui/icon-react": "workspace:^"
  }
}
```

### globals.css

```css
@import 'tailwindcss';
@import '../../packages/aioz-ui/packages/core/src/styles/__index.css';
@custom-variant dark (&:is(.dark *));
```

All components import from `@aioz-ui/core-v3/components`.
Icons import from `@aioz-ui/icon-react`.

---

### references/typography.md

---
name: aioz-ui-typography
description: Typography utility reference for AIOZ UI V3 with Tailwind CSS v4.
---

# AIOZ UI V3 – Typography Reference

Each utility bakes in font-size + line-height + font-weight + font-family. **Never** add manual font-size overrides on top.

---

## Font Families

| Token                | Value                            |
| -------------------- | -------------------------------- |
| `font-neue`          | PP Neue Montreal (default)       |
| `font-formula`       | PP Formula (display titles only) |
| `font-fraktion-mono` | PP Fraktion Mono (code/mono)     |

## Figma MCP → Tailwind Mapping

**Input:** Figma MCP typography style name  
**Output:** Tailwind class

| Figma MCP Style  | Tailwind Class        |
| ---------------- | --------------------- |
| `Title/01`       | `text-title-01`       |
| `Title/02`       | `text-title-02`       |
| `Title/03`       | `text-title-03`       |
| `Title/04`       | `text-title-04`       |
| `Subheadline/01` | `text-subheadline-01` |
| `Subheadline/02` | `text-subheadline-02` |
| `Subheadline/03` | `text-subheadline-03` |
| `Body/00`        | `text-body-00`        |
| `Body/01`        | `text-body-01`        |
| `Body/02`        | `text-body-02`        |
| `Body/03`        | `text-body-03`        |
| `Body/00 Link`   | `text-body-00-link`   |
| `Body/01 Link`   | `text-body-01-link`   |
| `Body/02 Link`   | `text-body-02-link`   |
| `Body/03 Link`   | `text-body-03-link`   |
| `Caption`        | `text-caption`        |
| `Caption Link`   | `text-caption-link`   |
| `Button/00`      | `text-button-00`      |
| `Bold Button/00` | `text-bold-button-00` |
| `Button/01`      | `text-button-01`      |
| `Bold Button/01` | `text-bold-button-01` |
| `Button/02`      | `text-button-02`      |
| `Bold Button/02` | `text-bold-button-02` |
| `Mono/01`        | `text-mono-01`        |
| `Mono/02`        | `text-mono-02`        |

> Typography utilities already include font-size, line-height, weight, and font-family. **Never** add `text-sm`, `font-medium`, or `leading-*` on top.

## Size Heuristic (when Figma gives px without name)

| px   | Regular         | Medium/Bold           |
| ---- | --------------- | --------------------- |
| 32px | `text-title-01` | `text-title-01`       |
| 24px | `text-title-02` | `text-title-02`       |
| 20px | `text-body-00`  | `text-title-03`       |
| 18px | —               | `text-title-04`       |
| 16px | `text-body-01`  | `text-subheadline-01` |
| 14px | `text-body-02`  | `text-subheadline-02` |
| 12px | `text-body-03`  | `text-subheadline-03` |
| 10px | `text-caption`  | `text-caption-link`   |

## Typography × Color Pairings (common usage)

```tsx
<h1 className="text-title-03 text-title-neutral">Page Title</h1>
// Section subheading
<h2 className="text-subheadline-01 text-title-neutral">Section</h2>

```

## Anti-Patterns

```tsx
// ❌ Never reconstruct typography with raw utilities
<p className="text-sm font-medium leading-5 font-sans">Text</p>
<h1 className="text-4xl font-bold tracking-tight">Title</h1>
<span className="text-xs text-gray-500">Caption</span>

// ✅ Always use the design system typography class
<p className="text-body-02 text-text-neutral-body">Text</p>
<h1 className="text-title-03 text-title-neutral">Title</h1>
<span className="text-main-caption text-content-sec">Caption</span>
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "datnguyen26730",
  "slug": "aioz-ui-v3",
  "displayName": "AIOZ UI V3 Skills",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771928064478,
    "commit": "https://github.com/openclaw/skills/commit/23074dc23f353edb34e4991ec03224e3b4fedfc4"
  },
  "history": []
}
```

