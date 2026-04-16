---
name: vehicle-tracker
description: Track vehicle expenses (gas, maintenance, parts) in Google Sheets and save related photos. Handles mileage, cost, category, and photo organization.
---

# Vehicle Expense Tracker

A multi-language vehicle expense tracking tool that supports Google Sheets and local Excel files.

## Features

- **i18n Support**: Multiple languages via locale files (`locales/*.json`)
- **Google Sheets Integration**: Write directly to Google Sheets via API
- **Local Excel Fallback**: Saves to local `.xlsx` files if no Spreadsheet ID configured
- **Metric/Imperial Units**: Configurable unit system (km/L vs mi/gal)
- **Photo Management**: Auto-saves and renames photos with timestamps
- **Aliases**: Support vehicle aliases (e.g., "my car" → "Toyota Camry 2020")
- **Defaults**: Auto-fill quantity and unit based on category

---

## 🚀 Initialization (First-Time Setup)

### Step 1: Choose Your Locale

Available locales:
- `zh-TW` - 繁體中文 (Taiwan)
- `en-US` - English (US)
- `ja-JP` - 日本語

### Step 2: Create config.json

Copy the template below and save as `skills/vehicle-tracker/config.json`:

```json
{
  "locale": "en-US",
  "unit_system": "metric",
  "vehicles": {},
  "aliases": {},
  "default_vehicle": null,
  "category_defaults": {}
}
```

### Step 3: Copy Category Defaults from Locale

Based on your chosen locale and unit system, copy the appropriate category defaults.

**For English (metric):**
```json
{
  "category_defaults": {
    "Gas": { "unit": "liter" },
    "Accessory": { "unit": "pc", "quantity": 1 },
    "Repair": { "unit": "job", "quantity": 1 },
    "Maintenance": { "unit": "service", "quantity": 1 },
    "Purchase": { "unit": "unit", "quantity": 1 }
  }
}
```

**For English (imperial):**
```json
{
  "category_defaults": {
    "Gas": { "unit": "gallon" },
    "Accessory": { "unit": "pc", "quantity": 1 },
    "Repair": { "unit": "job", "quantity": 1 },
    "Maintenance": { "unit": "service", "quantity": 1 },
    "Purchase": { "unit": "unit", "quantity": 1 }
  }
}
```

**For 繁體中文 (metric):**
```json
{
  "category_defaults": {
    "加油": { "unit": "公升" },
    "周邊": { "unit": "個", "quantity": 1 },
    "維修": { "unit": "件", "quantity": 1 },
    "保養": { "unit": "次", "quantity": 1 },
    "買車": { "unit": "輛", "quantity": 1 }
  }
}
```

**For 日本語 (metric):**
```json
{
  "category_defaults": {
    "給油": { "unit": "リットル" },
    "アクセサリー": { "unit": "個", "quantity": 1 },
    "修理": { "unit": "件", "quantity": 1 },
    "メンテナンス": { "unit": "回", "quantity": 1 },
    "購入": { "unit": "台", "quantity": 1 }
  }
}
```

### Step 4: Add Your Vehicle

**Option A: Google Sheets (recommended for cloud sync)**

1. Create a Google Spreadsheet
2. Share it with a Google Service Account (see `google-workspace` skill)
3. Add the Spreadsheet ID to config:

```json
{
  "vehicles": {
    "My Car 2020": "1ABC123...xyz"
  },
  "default_vehicle": "My Car 2020"
}
```

**Option B: Local Excel (no setup required)**

Just add the vehicle name without an ID:

```json
{
  "vehicles": {
    "My Car 2020": null
  },
  "default_vehicle": "My Car 2020"
}
```

Files will be saved to `~/vehicle_tracker/My_Car_2020.xlsx`.

### Step 5: Add Aliases (Optional)

```json
{
  "aliases": {
    "car": "My Car 2020",
    "toyota": "My Car 2020"
  }
}
```

### Step 6: Custom Paths (Optional)

Override default directories:

```json
{
  "photo_base_dir": "/path/to/photos",
  "local_excel_dir": "/path/to/excel/files",
  "sheet_name": "Expenses"
}
```

Default paths: `~/vehicle_tracker`

---

## Complete config.json Example

```json
{
  "locale": "en-US",
  "unit_system": "imperial",
  "vehicles": {
    "Toyota Camry 2020": "1ABC123...spreadsheet_id",
    "Honda Civic 2018": null
  },
  "aliases": {
    "camry": "Toyota Camry 2020",
    "civic": "Honda Civic 2018",
    "car": "Toyota Camry 2020"
  },
  "default_vehicle": "Toyota Camry 2020",
  "category_defaults": {
    "Gas": { "unit": "gallon" },
    "Accessory": { "unit": "pc", "quantity": 1 },
    "Repair": { "unit": "job", "quantity": 1 },
    "Maintenance": { "unit": "service", "quantity": 1 },
    "Purchase": { "unit": "unit", "quantity": 1 }
  },
  "photo_base_dir": "~/vehicle_tracker",
  "local_excel_dir": "~/vehicle_tracker"
}
```

---

## Usage

### Preview (Dry Run) - Always do this first!

```bash
python3 skills/vehicle-tracker/tracker.py \
  --vehicle "camry" \
  --mileage 15000 \
  --category "Gas" \
  --cost 45.50 \
  --quantity 12.5 \
  --dry-run
```

### Execute (After user confirms)

```bash
python3 skills/vehicle-tracker/tracker.py \
  --vehicle "camry" \
  --mileage 15000 \
  --category "Gas" \
  --cost 45.50 \
  --quantity 12.5
```

### With Photos

```bash
python3 skills/vehicle-tracker/tracker.py \
  --vehicle "camry" \
  --mileage 15200 \
  --category "Maintenance" \
  --cost 89.99 \
  --description "Oil change" \
  --photos "/path/to/receipt.jpg" \
  --dry-run
```

---

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--vehicle` | Optional | Vehicle name or alias. Uses default if omitted. |
| `--mileage` | Required | Current odometer reading |
| `--category` | Required | Expense category |
| `--cost` | Required | Expense amount (currency symbols auto-removed) |
| `--quantity` | Optional | Quantity (uses default if available) |
| `--unit` | Optional | Unit (uses category mapping if available) |
| `--date` | Optional | Date YYYY-MM-DD (defaults to today) |
| `--description` | Optional | Additional notes |
| `--photos` | Optional | Photo file paths to save |
| `--dry-run` | Flag | Preview only, no write |

---

## Adding a New Locale

Create `locales/{code}.json` based on existing locale files. Required fields:

- `language_name`
- `sheet_name`
- `columns_metric` / `columns_imperial`
- `photo_prefix`
- `messages`
- `units_metric` / `units_imperial`
- `default_units_metric` / `default_units_imperial`

---

## Supported Locales

| Code | Language | Unit Systems |
|------|----------|--------------|
| `zh-TW` | 繁體中文 | metric, imperial |
| `en-US` | English (US) | metric, imperial |
| `ja-JP` | 日本語 | metric, imperial |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "huchengtw",
  "slug": "vehicle-tracker",
  "displayName": "Vehicle Expense Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770011796089,
    "commit": "https://github.com/clawdbot/skills/commit/7c062affe7255c13d70ef1f6ad721e0d81acfc81"
  },
  "history": []
}
```

### config.json

```json
{
  "locale": "en-US",
  "unit_system": "metric",
  "vehicles": {},
  "aliases": {},
  "default_vehicle": null,
  "category_defaults": {}
}
```

### locales/en-US.json

```json
{
  "language_name": "English (US)",
  "sheet_name": "Expenses",
  "columns_metric": ["Mileage (km)", "Category", "Cost", "Qty", "Unit", "Description", "Date", "Fuel Economy (km/L)"],
  "columns_imperial": ["Mileage (mi)", "Category", "Cost", "Qty", "Unit", "Description", "Date", "Fuel Economy (mpg)"],
  "photo_prefix": "; Photo: ",
  "messages": {
    "error_vehicle_not_found": "Error: Vehicle '{vehicle}' not found and no default available. Available: {available}",
    "error_vehicle_not_specified": "Error: Vehicle not specified and no default available.",
    "error_unit_unknown": "Error: Unit for category '{category}' is unknown. Please provide --unit.",
    "error_quantity_missing": "Error: Quantity not provided and no default found for '{category}'.",
    "error_openpyxl_missing": "Error: openpyxl module not found. Cannot operate on local Excel files.",
    "warning_photo_not_found": "Warning: Photo {path} not found.",
    "success_photo_saved": "Saved photo to {path}",
    "success_row_added_sheet": "Successfully added row to Google Sheet {vehicle}: {row}",
    "success_row_added_excel": "Successfully added row to Local Excel {path}: {row}",
    "success_excel_created_template": "Created new Excel file from template: {path}",
    "success_excel_created_blank": "Created new blank Excel file: {path}",
    "error_write_sheet": "Error writing to Google Sheet: {error}",
    "error_write_excel": "Error writing to Local Excel: {error}"
  },
  "units_metric": {
    "distance": "km",
    "distance_full": "kilometers",
    "volume": "L",
    "volume_full": "liters",
    "fuel_economy": "km/L"
  },
  "units_imperial": {
    "distance": "mi",
    "distance_full": "miles",
    "volume": "gal",
    "volume_full": "gallons",
    "fuel_economy": "mpg"
  },
  "category_defaults_metric": {
    "Gas": { "unit": "liter" },
    "Accessory": { "unit": "pc", "quantity": 1 },
    "Repair": { "unit": "job", "quantity": 1 },
    "Maintenance": { "unit": "service", "quantity": 1 },
    "Purchase": { "unit": "unit", "quantity": 1 }
  },
  "category_defaults_imperial": {
    "Gas": { "unit": "gallon" },
    "Accessory": { "unit": "pc", "quantity": 1 },
    "Repair": { "unit": "job", "quantity": 1 },
    "Maintenance": { "unit": "service", "quantity": 1 },
    "Purchase": { "unit": "unit", "quantity": 1 }
  }
}
```

### locales/ja-JP.json

```json
{
  "language_name": "日本語",
  "sheet_name": "明細",
  "columns_metric": ["走行距離 (km)", "カテゴリ", "費用", "数量", "単位", "備考", "日付", "燃費 (km/L)"],
  "columns_imperial": ["走行距離 (mi)", "カテゴリ", "費用", "数量", "単位", "備考", "日付", "燃費 (mpg)"],
  "photo_prefix": "; 写真: ",
  "messages": {
    "error_vehicle_not_found": "エラー：車両「{vehicle}」が見つかりません。利用可能：{available}",
    "error_vehicle_not_specified": "エラー：車両が指定されておらず、デフォルトもありません。",
    "error_unit_unknown": "エラー：カテゴリ「{category}」の単位が不明です。--unit を指定してください。",
    "error_quantity_missing": "エラー：数量が指定されておらず、カテゴリ「{category}」のデフォルトもありません。",
    "error_openpyxl_missing": "エラー：openpyxl モジュールが見つかりません。ローカル Excel ファイルを操作できません。",
    "warning_photo_not_found": "警告：写真 {path} が見つかりません。",
    "success_photo_saved": "写真を保存しました：{path}",
    "success_row_added_sheet": "Google Sheet {vehicle} に行を追加しました：{row}",
    "success_row_added_excel": "ローカル Excel {path} に行を追加しました：{row}",
    "success_excel_created_template": "テンプレートから新しい Excel ファイルを作成しました：{path}",
    "success_excel_created_blank": "新しい空の Excel ファイルを作成しました：{path}",
    "error_write_sheet": "Google Sheet への書き込みエラー：{error}",
    "error_write_excel": "ローカル Excel への書き込みエラー：{error}"
  },
  "units_metric": {
    "distance": "km",
    "distance_full": "キロメートル",
    "volume": "L",
    "volume_full": "リットル",
    "fuel_economy": "km/L"
  },
  "units_imperial": {
    "distance": "mi",
    "distance_full": "マイル",
    "volume": "gal",
    "volume_full": "ガロン",
    "fuel_economy": "mpg"
  },
  "category_defaults_metric": {
    "給油": { "unit": "リットル" },
    "アクセサリー": { "unit": "個", "quantity": 1 },
    "修理": { "unit": "件", "quantity": 1 },
    "メンテナンス": { "unit": "回", "quantity": 1 },
    "購入": { "unit": "台", "quantity": 1 }
  },
  "category_defaults_imperial": {
    "給油": { "unit": "ガロン" },
    "アクセサリー": { "unit": "個", "quantity": 1 },
    "修理": { "unit": "件", "quantity": 1 },
    "メンテナンス": { "unit": "回", "quantity": 1 },
    "購入": { "unit": "台", "quantity": 1 }
  }
}
```

### locales/zh-TW.json

```json
{
  "language_name": "繁體中文",
  "sheet_name": "明細表",
  "columns_metric": ["里程 (km)", "類別", "費用", "數量", "單位", "說明", "日期", "油耗 (km/L)"],
  "columns_imperial": ["里程 (mi)", "類別", "費用", "數量", "單位", "說明", "日期", "油耗 (mpg)"],
  "photo_prefix": "; 照片: ",
  "messages": {
    "error_vehicle_not_found": "錯誤：找不到車輛 '{vehicle}'，且無預設車輛可用。可用車輛：{available}",
    "error_vehicle_not_specified": "錯誤：未指定車輛，且無預設車輛可用。",
    "error_unit_unknown": "錯誤：分類 '{category}' 的單位未知，請提供 --unit。",
    "error_quantity_missing": "錯誤：未提供數量，且分類 '{category}' 沒有預設值。",
    "error_openpyxl_missing": "錯誤：找不到 openpyxl 模組，無法操作本地 Excel 檔案。",
    "warning_photo_not_found": "警告：找不到照片 {path}。",
    "success_photo_saved": "照片已儲存至 {path}",
    "success_row_added_sheet": "成功新增一列至 Google Sheet {vehicle}：{row}",
    "success_row_added_excel": "成功新增一列至本地 Excel {path}：{row}",
    "success_excel_created_template": "已從模板建立新 Excel 檔案：{path}",
    "success_excel_created_blank": "已建立新的空白 Excel 檔案：{path}",
    "error_write_sheet": "寫入 Google Sheet 時發生錯誤：{error}",
    "error_write_excel": "寫入本地 Excel 時發生錯誤：{error}"
  },
  "units_metric": {
    "distance": "km",
    "distance_full": "公里",
    "volume": "L",
    "volume_full": "公升",
    "fuel_economy": "km/L"
  },
  "units_imperial": {
    "distance": "mi",
    "distance_full": "英里",
    "volume": "gal",
    "volume_full": "加侖",
    "fuel_economy": "mpg"
  },
  "category_defaults_metric": {
    "加油": { "unit": "公升" },
    "周邊": { "unit": "個", "quantity": 1 },
    "維修": { "unit": "件", "quantity": 1 },
    "保養": { "unit": "次", "quantity": 1 },
    "買車": { "unit": "輛", "quantity": 1 }
  },
  "category_defaults_imperial": {
    "加油": { "unit": "加侖" },
    "周邊": { "unit": "個", "quantity": 1 },
    "維修": { "unit": "件", "quantity": 1 },
    "保養": { "unit": "次", "quantity": 1 },
    "買車": { "unit": "輛", "quantity": 1 }
  }
}
```

### tracker.py

```python
#!/usr/bin/env python3
import sys
import os
import json
import argparse
import datetime
import shutil
import re
from pathlib import Path

# Add google-workspace skill to path to reuse auth
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../google-workspace')))

SKILL_DIR = os.path.dirname(__file__)
CONFIG_PATH = os.path.join(SKILL_DIR, 'config.json')
TEMPLATE_PATH = os.path.join(SKILL_DIR, 'template.xlsx')
LOCALES_DIR = os.path.join(SKILL_DIR, 'locales')

# Try importing openpyxl
try:
    import openpyxl
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False

def load_config():
    if not os.path.exists(CONFIG_PATH):
        return {"vehicles": {}, "category_defaults": {}}
    with open(CONFIG_PATH, 'r') as f:
        return json.load(f)

def load_locale(locale_code):
    """Load locale file, fallback to en-US if not found."""
    locale_path = os.path.join(LOCALES_DIR, f"{locale_code}.json")
    if not os.path.exists(locale_path):
        # Fallback to en-US
        locale_path = os.path.join(LOCALES_DIR, "en-US.json")
    if not os.path.exists(locale_path):
        # Return minimal defaults if no locale found
        return {
            "sheet_name": "Expenses",
            "columns": ["Mileage", "Category", "Cost", "Qty", "Unit", "Description", "Date", "Fuel Economy"],
            "photo_prefix": "; Photo: ",
            "messages": {}
        }
    with open(locale_path, 'r') as f:
        return json.load(f)

def msg(locale, key, **kwargs):
    """Get localized message with formatting."""
    messages = locale.get('messages', {})
    template = messages.get(key, key)
    try:
        return template.format(**kwargs)
    except KeyError:
        return template

# Global Config & Locale
_CONFIG = load_config()
_LOCALE = load_locale(_CONFIG.get('locale', 'en-US'))
_UNIT_SYSTEM = _CONFIG.get('unit_system', 'metric')  # 'metric' or 'imperial'

PHOTO_BASE_DIR = os.path.expanduser(_CONFIG.get('photo_base_dir', '~/vehicle_tracker'))
LOCAL_EXCEL_DIR = os.path.expanduser(_CONFIG.get('local_excel_dir', '~/vehicle_tracker'))
SHEET_NAME = _CONFIG.get('sheet_name') or _LOCALE.get('sheet_name', 'Expenses')
PHOTO_PREFIX = _LOCALE.get('photo_prefix', '; Photo: ')

# Select columns based on unit system
if _UNIT_SYSTEM == 'imperial':
    COLUMNS = _LOCALE.get('columns_imperial', _LOCALE.get('columns', ["Mileage", "Category", "Cost", "Qty", "Unit", "Description", "Date", "Fuel Economy"]))
    UNITS_INFO = _LOCALE.get('units_imperial', {})
    DEFAULT_CATEGORY_UNITS = _LOCALE.get('default_units_imperial', {})
else:
    COLUMNS = _LOCALE.get('columns_metric', _LOCALE.get('columns', ["Mileage", "Category", "Cost", "Qty", "Unit", "Description", "Date", "Fuel Economy"]))
    UNITS_INFO = _LOCALE.get('units_metric', {})
    DEFAULT_CATEGORY_UNITS = _LOCALE.get('default_units_metric', {})

def save_config(config):
    with open(CONFIG_PATH, 'w') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

def sanitize_filename(name):
    """Replace illegal filename characters with _"""
    return re.sub(r'[\\/*?:"<>|]', '_', name)

def main():
    parser = argparse.ArgumentParser(description='Track vehicle expenses')
    parser.add_argument('--vehicle', help='Vehicle name', default=None)
    parser.add_argument('--mileage', required=True, type=float, help='Current mileage')
    parser.add_argument('--category', required=True, help='Expense category')
    parser.add_argument('--cost', required=True, type=str, help='Cost (e.g., 205)')
    parser.add_argument('--quantity', type=float, help='Quantity')
    parser.add_argument('--unit', help='Unit')
    parser.add_argument('--description', help='Description', default='')
    parser.add_argument('--date', help='Date (YYYY-MM-DD)', default=str(datetime.date.today()))
    parser.add_argument('--photos', nargs='*', help='List of photo file paths')
    
    parser.add_argument('--save-default', action='store_true', help='Save quantity as default for this category')
    parser.add_argument('--save-unit', action='store_true', help='Save unit for this category')
    parser.add_argument('--dry-run', action='store_true', help='Preview only, do not write')

    args = parser.parse_args()
    config = load_config()
    locale = _LOCALE

    # 1. Resolve Vehicle
    vehicle_name = args.vehicle
    
    aliases = config.get('aliases', {})
    if vehicle_name in aliases:
        vehicle_name = aliases[vehicle_name]
        
    spreadsheet_id = config['vehicles'].get(vehicle_name) if vehicle_name else None
    
    if not spreadsheet_id:
        vehicles = list(config['vehicles'].keys())
        if not vehicle_name:
            if len(vehicles) == 1:
                vehicle_name = vehicles[0]
                spreadsheet_id = config['vehicles'][vehicle_name]
            elif config.get('default_vehicle'):
                vehicle_name = config.get('default_vehicle')
                spreadsheet_id = config['vehicles'].get(vehicle_name)
        
    if not vehicle_name and args.vehicle:
        vehicle_name = args.vehicle

    if not vehicle_name:
        print(msg(locale, 'error_vehicle_not_specified'))
        sys.exit(1)

    # Determine Storage Mode
    mode = 'google_sheet'
    local_excel_path = None

    if not spreadsheet_id:
        mode = 'local_excel'
        safe_name = sanitize_filename(vehicle_name)
        local_excel_path = os.path.join(LOCAL_EXCEL_DIR, f"{safe_name}.xlsx")
        
        if not HAS_OPENPYXL:
            print(msg(locale, 'error_openpyxl_missing'))
            sys.exit(1)

    # 2. Resolve Category/Unit/Quantity
    category = args.category
    category_defaults = config.get('category_defaults', {})
    cat_config = category_defaults.get(category, {})
    
    # Unit Resolution
    unit = args.unit
    if not unit:
        unit = cat_config.get('unit')
    
    if not unit:
        print(msg(locale, 'error_unit_unknown', category=category))
        sys.exit(1)

    # Quantity Resolution
    quantity = args.quantity
    if quantity is None:
        quantity = cat_config.get('quantity')
    
    if quantity is None:
        print(msg(locale, 'error_quantity_missing', category=category))
        sys.exit(1)

    # Save to config if requested or new category
    if args.save_unit or args.save_default or (category not in category_defaults):
        if 'category_defaults' not in config:
            config['category_defaults'] = {}
        if category not in config['category_defaults']:
            config['category_defaults'][category] = {}
        
        if args.save_unit or 'unit' not in config['category_defaults'][category]:
            config['category_defaults'][category]['unit'] = unit
        if args.save_default:
            config['category_defaults'][category]['quantity'] = quantity
        
        save_config(config)

    # 3. Handle Photos
    photo_filenames = []
    if args.photos:
        target_dir = Path(PHOTO_BASE_DIR) / vehicle_name / category
        
        if not args.dry_run:
            target_dir.mkdir(parents=True, exist_ok=True)
        
        for i, photo_path in enumerate(args.photos):
            src = Path(photo_path)
            if not src.exists():
                print(msg(locale, 'warning_photo_not_found', path=str(src)))
                continue
            
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
            ext = src.suffix
            new_name = f"{timestamp}-{i+1:02d}{ext}"
            
            if not args.dry_run:
                dst = target_dir / new_name
                try:
                    shutil.copy2(src, dst)
                    print(msg(locale, 'success_photo_saved', path=str(dst)))
                    photo_filenames.append(new_name)
                except Exception as e:
                    print(f"Error saving photo {src}: {e}")
            else:
                photo_filenames.append(new_name)

    # Append photo filenames to description
    if photo_filenames:
        photo_names_str = PHOTO_PREFIX + " ".join(photo_filenames)
        if args.description:
            args.description = f"{args.description}{photo_names_str}"
        else:
            args.description = photo_names_str

    # 4. Write Data
    cost_str = str(args.cost)
    # Remove common currency symbols
    cost_val = re.sub(r'[NT$,¥€£₩]', '', cost_str).strip()
    try:
        final_cost = float(cost_val)
    except ValueError:
        final_cost = cost_str

    row_data = [
        args.mileage,
        category,
        final_cost,
        quantity,
        unit,
        args.description,
        args.date
    ]
    
    if args.dry_run:
        print(json.dumps({
            "mode": mode,
            "vehicle": vehicle_name,
            "target": spreadsheet_id if mode == 'google_sheet' else local_excel_path,
            "row_data": row_data,
            "photos": args.photos or []
        }, ensure_ascii=False, indent=2))
        return

    # Execute Write
    if mode == 'google_sheet':
        try:
            from google_auth import get_service
            sheets = get_service('sheets', 'v4')
            body = {'values': [row_data]}
            result = sheets.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range=f"{SHEET_NAME}!A:H",
                valueInputOption='USER_ENTERED',
                body=body
            ).execute()
            print(msg(locale, 'success_row_added_sheet', vehicle=vehicle_name, row=str(row_data)))
        except Exception as e:
            print(msg(locale, 'error_write_sheet', error=str(e)))
            sys.exit(1)
            
    elif mode == 'local_excel':
        try:
            if not os.path.exists(local_excel_path):
                if os.path.exists(TEMPLATE_PATH):
                    shutil.copy2(TEMPLATE_PATH, local_excel_path)
                    print(msg(locale, 'success_excel_created_template', path=local_excel_path))
                else:
                    wb = openpyxl.Workbook()
                    ws = wb.active
                    ws.title = SHEET_NAME
                    ws.append(COLUMNS)
                    wb.save(local_excel_path)
                    print(msg(locale, 'success_excel_created_blank', path=local_excel_path))

            wb = openpyxl.load_workbook(local_excel_path)
            
            if SHEET_NAME in wb.sheetnames:
                ws = wb[SHEET_NAME]
            else:
                ws = wb.active

            ws.append(row_data)
            wb.save(local_excel_path)
            print(msg(locale, 'success_row_added_excel', path=local_excel_path, row=str(row_data)))

        except Exception as e:
            print(msg(locale, 'error_write_excel', error=str(e)))
            sys.exit(1)

if __name__ == '__main__':
    main()
```

