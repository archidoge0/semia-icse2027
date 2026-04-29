---
name: data-cleaning-annotation-workflow
description: "Complete workflow for time series datasets (Energy, Manufacturing, Climate) on Kaggle to Data Annotation platform (data.smlcrm.com). Includes downloading, cleaning with pandas, uploading RAW with metadata, configuring columns (Time/Target/Covariate/Group), setting units (kWh, kVarh, tCO2, ratio, seconds), and assigning groups by selecting all variables and applying all group tags. Use when finding Kaggle datasets, cleaning for ML, uploading with metadata, configuring types/units, assigning groups to all variables, or complete pipeline to CLEAN status."
---

# Simulacrum Data Annotation Workflow

Complete end-to-end workflow for time series dataset preparation and annotation on the Data Annotation platform (data.smlcrm.com).

## What This Skill Does

This skill captures the precise workflow for processing time series datasets (Energy, Manufacturing, Climate) from discovery to CLEAN status:

1. **Find Dataset**: Search Kaggle for Energy/Manufacturing/Climate time series data
2. **Download**: Get CSV files via browser or Kaggle CLI
3. **Clean**: Run Python/pandas script to handle missing values, duplicates, formatting
4. **Upload RAW**: Upload original CSV with metadata (name, domain, source URL, description)
5. **Configure Headers**: Set column types (Time, Target, Covariate, Group) and units
6. **Assign Groups**: Select ALL variables (target + covariates), apply ALL group tags
7. **Upload Cleaned**: Final upload → **CLEAN** status

## Supported Domains

- **Energy**: Power consumption, utilities, renewable energy, grid data
- **Manufacturing**: Industrial processes, steel production, emissions, equipment data
- **Climate**: CO2 emissions, environmental monitoring, weather correlation data

## Quick Start

For the full pipeline from Kaggle to annotated dataset:

```
1. Find dataset on Kaggle
2. Download (browser or kaggle CLI)
3. Clean with scripts/clean_dataset.py
4. Upload RAW dataset to data.smlcrm.com (with metadata)
5. Click "Clean" and upload cleaned file
6. Configure column metadata (types, units)
7. Assign groups to variables
8. Upload cleaned dataset → CLEAN status
```

## Workflow Steps

### Step 1: Find and Download Dataset

**From Kaggle (Browser Method):**
1. Navigate to kaggle.com/datasets
2. Search for relevant dataset (e.g., "steel industry energy consumption", "manufacturing emissions", "climate CO2")
3. Review data description, file list, and preview
4. Click "Download" button
5. Extract CSV file from downloaded zip

**Alternative: Kaggle CLI**
```bash
# Install if needed: pip install kaggle
# Configure: kaggle competitions list

scripts/download_kaggle.sh <dataset-name> [output-dir]
# Example: scripts/download_kaggle.sh csafrit2/steel-industry-energy-consumption
```

### Step 2: Clean the Dataset

**Always run the cleaning script before upload:**

```bash
python3 scripts/clean_dataset.py <input.csv> [-o <output.csv>]
```

**What the script does:**
- Strips whitespace from column names
- Removes duplicate rows
- Fills missing numeric values with median
- Fills missing categorical values with mode or 'Unknown'
- Converts timestamp columns to datetime format
- Outputs column summary for metadata configuration

**Output:**
- Cleaned CSV file ready for upload
- Column summary printed to console (save this for metadata config)

### Step 3: Upload Raw Dataset to Platform

1. Navigate to data.smlcrm.com/dashboard
2. Click **"Upload Dataset"** button
3. Fill in metadata for the RAW dataset:
   - **Name**: Descriptive dataset name
   - **Domain**: Category (Energy, Manufacturing, Climate, etc.)
   - **Source URL**: Kaggle or original source URL
   - **Description**: Brief summary of the dataset
4. Upload the **original/raw** CSV file (not cleaned yet)
5. Click **Upload**

**Result:** Dataset appears in list with **RAW** status

### Step 4: Upload Cleaned File & Configure Metadata

1. Find the RAW dataset in the list
2. Click **"Clean"** button
3. Upload the **cleaned** CSV file (from Step 2)
4. Configure headers for each column:

| Setting | Description |
|---------|-------------|
| **Name** | Column name (editable) |
| **Units** | Measurement units (kWh, °C, %, ratio, tCO2, etc.) |
| **Type** | Time / Target / Covariate / Group |

**Column Type Guide:**
- **Time**: Timestamp/datetime columns (usually required)
- **Target**: Variable to predict (at least one required)
- **Covariate**: Input features/independent variables
- **Group**: Categorical segment variables (WeekStatus, Day_of_week, Load_Type, etc.)

**Bulk Configuration:**
- Select multiple rows via checkboxes
- Use "Apply" dropdown to set type for selected columns
- Set units individually or in bulk

**Common Unit Patterns:**
- Energy: kWh, MWh, MW
- Power: kVarh, kW
- Emissions: tCO2, kgCO2
- Ratios: ratio, %
- Time: seconds, minutes, hours

### Step 5: Assign Groups to Variables

**Purpose:** Group variables define how data is segmented for analysis.

**Exact Workflow:**
1. **Select ALL variables** by checking their checkboxes:
   - Target variable(s)
   - ALL covariate variables
   
2. **Apply ALL group tags** to selected variables:
   - Click first group tag (e.g., WeekStatus) → all selected get this group
   - Click second group tag (e.g., Day_of_week) → all selected get this group
   - Click third group tag (e.g., Load_Type) → all selected get this group
   - Continue for all available group tags

3. **Result:** All variables have all groups assigned (e.g., "WeekStatus × Day_of_week × Load_Type")

**Important:** Assign groups to BOTH target variables AND all covariates.

### Step 6: Final Upload

1. Click **"Upload Cleaned Dataset"** button
2. Wait for processing
3. Dataset status changes from **RAW** → **CLEAN**
4. Verify data points count is correct

## Example: Steel Industry Energy Dataset

**Source:** https://www.kaggle.com/datasets/csafrit2/steel-industry-energy-consumption

**Metadata:**
- **Name:** Steel Industry Energy Consumption (South Korea)
- **Domain:** Energy
- **Data Points:** 350,400

**Column Configuration:**
| Column | Type | Units |
|--------|------|-------|
| Timestamps | Time | - |
| Usage_kWh | Target | kWh |
| Lagging_Current_Reactive.Power_kVarh | Covariate | kVarh |
| Leading_Current_Reactive_Power_kVarh | Covariate | kVarh |
| CO2(tCO2) | Covariate | tCO2 |
| Lagging_Current_Power_Factor | Covariate | ratio |
| Leading_Current_Power_Factor | Covariate | ratio |
| NSM | Covariate | seconds |
| WeekStatus | Group | - |
| Day_of_week | Group | - |
| Load_Type | Group | - |

**Group Assignment:**
1. Select: Usage_kWh, Lagging_Current_Reactive.Power_kVarh, Leading_Current_Reactive_Power_kVarh, CO2(tCO2), Lagging_Current_Power_Factor, Leading_Current_Power_Factor, NSM
2. Click: WeekStatus → all selected get WeekStatus
3. Click: Day_of_week → all selected get Day_of_week
4. Click: Load_Type → all selected get Load_Type
5. Final: All variables show "WeekStatus × Day_of_week × Load_Type"

## Reference Materials

For detailed platform configuration guidance, see [references/platform_guide.md](references/platform_guide.md).

## Troubleshooting

**"Next" button disabled:**
- Check at least one Time column is set
- Check at least one Target column is set
- Verify all columns have types assigned

**Groups not appearing:**
- Columns must be marked as "Group" type first
- Proceed to next step after setting Group types

**Upload fails:**
- Re-run cleaning script
- Check CSV format (comma-delimited)
- Verify no empty column names

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/clean_dataset.py` | Clean and prepare CSV for upload |
| `scripts/download_kaggle.sh` | Download datasets via Kaggle CLI |

## Platform URL

Data Annotation Platform: https://data.smlcrm.com

## [Additional Markdown]

### references/platform_guide.md

# Data Annotation Platform - Configuration Reference

## Overview
The Data Annotation platform (data.smlcrm.com) is used for uploading, cleaning, and configuring time series datasets for ML/AI training in Energy, Manufacturing, and Climate domains.

## Supported Domains

- **Energy**: Power consumption, utilities, renewable energy, grid data
- **Manufacturing**: Industrial processes, steel production, emissions, equipment data  
- **Climate**: CO2 emissions, environmental monitoring, weather correlation data

## Workflow Steps

### 1. Dataset Upload (Raw)
- Navigate to data.smlcrm.com/dashboard
- Click "Upload Dataset" button
- Fill in metadata:
  - **Name**: Dataset name (e.g., "Steel Industry Energy Consumption")
  - **Domain**: Category (Energy, Manufacturing, Climate)
  - **Source URL**: Original data source (e.g., Kaggle URL)
  - **Description**: Brief description of the dataset
- Upload the **original/raw** CSV file
- Dataset appears with **RAW** status

### 2. Dataset Cleaning
- Find the RAW dataset in the list
- Click "Clean" button
- Upload **cleaned** CSV file (use `clean_dataset.py` script first)

### 3. Configure Dataset Headers (Metadata)
After uploading cleaned file, configure each column:

#### Column Types
| Type | Description | When to Use |
|------|-------------|-------------|
| **Time** | Timestamp/datetime column | For date/time fields |
| **Target** | Variable to predict | The main output variable for ML models |
| **Covariate** | Input features | Independent variables/features |
| **Group** | Categorical groupings | Variables that define segments/categories |

#### Required Setup
- **At least one Time column** (usually the timestamp)
- **At least one Target column** (what you're predicting)
- **Units**: Specify units for each column (e.g., kWh, °C, %, ratio, tCO2)

#### Common Unit Examples by Domain

**Energy Domain:**
- kWh, MWh, MW - Energy/power consumption
- kVarh - Reactive power
- ratio - Power factor
- seconds, minutes - Time encodings

**Manufacturing Domain:**
- tCO2, kgCO2 - Emissions
- ratio - Efficiency metrics
- % - Percentage values
- °C - Temperature

**Climate Domain:**
- tCO2 - Carbon emissions
- ppm - Concentrations
- mm - Precipitation
- °C - Temperature

### 4. Assign Groups to Variables
- Select ALL variables (target + all covariates) via checkboxes
- Click ALL group tags one by one
- Each click applies that group to all selected variables
- Result: All variables have all groups assigned

**Example Pattern:**
1. Select: Target + Covariate1 + Covariate2 + Covariate3...
2. Click: GroupTag1 → all get GroupTag1
3. Click: GroupTag2 → all get GroupTag2
4. Click: GroupTag3 → all get GroupTag3
5. Final: "GroupTag1 × GroupTag2 × GroupTag3" on all variables

### 5. Upload Cleaned Dataset
- Click "Upload Cleaned Dataset" to finalize
- Dataset status changes from RAW to CLEAN

## Column Naming Conventions

### Good Practices
- Use descriptive names: `energy_consumption_kwh` not `col1`
- Include units in name when helpful: `temperature_celsius`
- Avoid spaces (use underscores): `power_factor` not `power factor`
- Avoid special characters except underscore

### Typical Time Series Structure
```
- date/timestamp/Timestamps → Time
- target_variable → Target (with units)
- feature_1, feature_2, ... → Covariates (with units)
- category_1, category_2, ... → Groups (no units)
```

## Troubleshooting

### "Next" button is disabled
- Ensure at least one column is set to "Time" type
- Ensure at least one column is set to "Target" type
- All columns must have appropriate types assigned

### Groups not appearing
- Columns must be explicitly marked as "Group" type in header configuration
- After setting Group type, proceed to next step to see group tags

### Can't assign groups properly
- Must select variables via checkboxes BEFORE clicking group tags
- Group tags only appear after at least one column is set to Group type
- Remember to select BOTH target and covariates

### Upload fails
- Check CSV format (comma-delimited)
- Ensure no empty column names
- Verify file is not corrupted
- Try re-cleaning with the clean_dataset.py script

## Kaggle Dataset Integration

### Finding Datasets
1. Search Kaggle for relevant datasets
2. Check data description and schema
3. Download CSV files

### Common Dataset Sources by Domain

**Energy:**
- Steel Industry Energy Consumption (South Korea)
- Household power consumption
- Renewable energy production data

**Manufacturing:**
- Industrial emissions datasets
- Equipment sensor data
- Production line metrics

**Climate:**
- Climate TRACE emissions data
- CO2 monitoring datasets
- Weather correlation data

### Download Process
1. Navigate to dataset page on Kaggle
2. Click "Download" button
3. Extract CSV from zip file
4. Run cleaning script
5. Upload to Data Annotation platform


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "deyashmukh",
  "slug": "data-cleaning-annotation-workflow",
  "displayName": "Data Cleaning & Annotation Workflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771385224036,
    "commit": "https://github.com/openclaw/skills/commit/ef339cc0f5f610f7b6dac676d1368f4bc8c00211"
  },
  "history": []
}
```

### scripts/clean_dataset.py

```python
#!/usr/bin/env python3
"""
Clean dataset for Data Annotation platform.
Handles common cleaning tasks: column renaming, duplicate removal, missing value handling.
"""

import pandas as pd
import sys
import argparse
from pathlib import Path

def clean_dataset(input_path, output_path=None):
    """
    Clean a dataset for upload to Data Annotation platform.
    
    Args:
        input_path: Path to input CSV file
        output_path: Path for cleaned output (optional, defaults to input_cleaned.csv)
    
    Returns:
        Path to cleaned file
    """
    input_path = Path(input_path)
    
    if output_path is None:
        output_path = input_path.parent / f"{input_path.stem}_cleaned.csv"
    else:
        output_path = Path(output_path)
    
    print(f"Loading dataset: {input_path}")
    df = pd.read_csv(input_path)
    
    original_shape = df.shape
    print(f"Original shape: {original_shape}")
    
    # Clean column names - remove spaces, special chars
    df.columns = df.columns.str.strip()
    
    # Remove completely duplicate rows
    df = df.drop_duplicates()
    
    # Handle missing values
    # For numeric columns: fill with median
    numeric_cols = df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        if df[col].isna().sum() > 0:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"  Filled {col} missing values with median: {median_val}")
    
    # For categorical/string columns: fill with mode or 'Unknown'
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isna().sum() > 0:
            mode_val = df[col].mode()
            if len(mode_val) > 0:
                df[col] = df[col].fillna(mode_val[0])
                print(f"  Filled {col} missing values with mode: {mode_val[0]}")
            else:
                df[col] = df[col].fillna('Unknown')
                print(f"  Filled {col} missing values with 'Unknown'")
    
    # Ensure timestamp column is properly formatted if present
    timestamp_cols = [col for col in df.columns if 'time' in col.lower() or 'date' in col.lower()]
    for col in timestamp_cols:
        try:
            df[col] = pd.to_datetime(df[col])
            print(f"  Converted {col} to datetime")
        except:
            pass
    
    final_shape = df.shape
    print(f"Final shape: {final_shape}")
    print(f"Removed {original_shape[0] - final_shape[0]} duplicate rows")
    
    # Save cleaned dataset
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned dataset to: {output_path}")
    
    # Print column summary for metadata configuration
    print("\n" + "="*60)
    print("COLUMN SUMMARY FOR METADATA CONFIGURATION:")
    print("="*60)
    for col in df.columns:
        dtype = str(df[col].dtype)
        sample = str(df[col].iloc[0]) if len(df) > 0 else "N/A"
        print(f"  {col}: {dtype} (sample: {sample[:50]})")
    
    return output_path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean dataset for Data Annotation platform")
    parser.add_argument("input", help="Input CSV file path")
    parser.add_argument("-o", "--output", help="Output file path (optional)")
    
    args = parser.parse_args()
    clean_dataset(args.input, args.output)
```

### scripts/download_kaggle.sh

```shell
#!/bin/bash
# Kaggle Dataset Downloader Helper
# Usage: ./download_kaggle.sh <dataset-name> [output-dir]

DATASET_NAME="$1"
OUTPUT_DIR="${2:-./datasets}"

if [ -z "$DATASET_NAME" ]; then
    echo "Usage: $0 <kaggle-dataset-name> [output-dir]"
    echo "Example: $0 csafrit2/steel-industry-energy-consumption"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

echo "Downloading dataset: $DATASET_NAME"
echo "Output directory: $OUTPUT_DIR"

# Check if kaggle CLI is installed
if ! command -v kaggle &> /dev/null; then
    echo "Error: kaggle CLI not found"
    echo "Install with: pip install kaggle"
    echo "Then configure with: kaggle competitions list"
    exit 1
fi

# Download dataset
kaggle datasets download -d "$DATASET_NAME" -p "$OUTPUT_DIR"

# Unzip if downloaded successfully
if [ $? -eq 0 ]; then
    echo "Download successful. Extracting..."
    cd "$OUTPUT_DIR"
    unzip -q *.zip
    rm *.zip
    echo "Dataset ready in: $OUTPUT_DIR"
    ls -la
else
    echo "Download failed"
    exit 1
fi
```

