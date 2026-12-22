---
name: unit-convert
description: "Comprehensive unit converter for length, weight, temperature, area, volume, speed, time, and data. Use when: (1) converting between measurement units, (2) calculating unit equivalencies, (3) working with different measurement systems, or (4) any unit conversion needs. Supports metric, imperial, and digital units."
---

# Unit Converter

Convert between different measurement units. Supports length, weight, temperature, area, volume, speed, time, and data units.

## When to Use

- Convert between metric and imperial units
- Calculate unit equivalencies
- Work with different measurement systems
- Convert digital storage sizes

## Quick Start

### Basic Conversions
```bash
python3 scripts/unit-convert.py 100 cm m
# Output: 100 cm = 1 m

python3 scripts/unit-convert.py 10 kg lb
# Output: 10 kg = 22.05 lb

python3 scripts/unit-convert.py 25 C F
# Output: 25 C = 77 F
```

### List Units
```bash
python3 scripts/unit-convert.py list length
# Shows all length units
```

### Show Categories
```bash
python3 scripts/unit-convert.py categories
```

## Commands

### `<value> <from_unit> <to_unit>`
Convert between units.

**Examples:**
```bash
# Length
python3 scripts/unit-convert.py 100 cm m
python3 scripts/unit-convert.py 5 ft cm
python3 scripts/unit-convert.py 1 mi km

# Weight
python3 scripts/unit-convert.py 10 kg lb
python3 scripts/unit-convert.py 1000 g kg
python3 scripts/unit-convert.py 16 oz lb

# Temperature
python3 scripts/unit-convert.py 25 C F
python3 scripts/unit-convert.py 98.6 F C
python3 scripts/unit-convert.py 300 K C

# Area
python3 scripts/unit-convert.py 100 m2 ft2
python3 scripts/unit-convert.py 1 acre m2

# Volume
python3 scripts/unit-convert.py 1000 ml l
python3 scripts/unit-convert.py 1 gal l

# Speed
python3 scripts/unit-convert.py 100 km/h mph
python3 scripts/unit-convert.py 10 m/s km/h

# Time
python3 scripts/unit-convert.py 3600 s h
python3 scripts/unit-convert.py 7 day h

# Data
python3 scripts/unit-convert.py 1024 B KB
python3 scripts/unit-convert.py 1 GB MB
```

### `list <category>`
List all units in a category.

**Examples:**
```bash
python3 scripts/unit-convert.py list length
python3 scripts/unit-convert.py list weight
python3 scripts/unit-convert.py list temperature
```

### `categories`
Show all supported categories.

```bash
python3 scripts/unit-convert.py categories
```

### `help <category>`
Show help for a specific category.

```bash
python3 scripts/unit-convert.py help temperature
python3 scripts/unit-convert.py help length
```

## Supported Categories

### Length
- **Metric**: mm, cm, m, km
- **Imperial**: in, ft, yd, mi, inch, foot, yard, mile

### Weight
- **Metric**: mg, g, kg, t (tonne)
- **Imperial**: oz, lb, stone, ounce, pound

### Temperature
- **C** - Celsius
- **F** - Fahrenheit
- **K** - Kelvin

### Area
- **Metric**: mm², cm², m², km²
- **Imperial**: in², ft², yd², acre, mi²

### Volume
- **Metric**: ml, l, kl
- **Imperial**: fl oz, cup, pt, qt, gal

### Speed
- **Metric**: m/s, km/h
- **Imperial**: ft/s, mph
- **Nautical**: knot

### Time
- **Short**: ms, s, min
- **Long**: h, day, week, year

### Data
- **Binary**: B, KB, MB, GB, TB, PB
- (Uses 1024-based conversion)

## Unit Aliases

The converter accepts common aliases:

| Standard | Aliases |
|----------|---------|
| in | inch, inches |
| ft | foot, feet |
| yd | yard, yards |
| mi | mile, miles |
| oz | ounce, ounces |
| lb | pound, pounds |
| pt | pint, pints |
| qt | quart, quarts |
| gal | gallon, gallons |
| ml | milliliter, milliliters |
| l | liter, liters |
| kl | kiloliter, kiloliters |
| h | hour, hours |
| min | minute, minutes |
| s | second, seconds |
| ms | millisecond, milliseconds |

## Examples

### Everyday Conversions
```bash
# Height conversions
python3 scripts/unit-convert.py 180 cm ft
python3 scripts/unit-convert.py 6 ft cm

# Weight conversions
python3 scripts/unit-convert.py 70 kg lb
python3 scripts/unit-convert.py 150 lb kg

# Temperature
python3 scripts/unit-convert.py 32 F C
python3 scripts/unit-convert.py 100 C F

# Area (room size)
python3 scripts/unit-convert.py 100 m2 ft2
python3 scripts/unit-convert.py 1000 ft2 m2
```

### Cooking & Recipes
```bash
# Volume conversions
python3 scripts/unit-convert.py 1 cup ml
python3 scripts/unit-convert.py 250 ml cup
python3 scripts/unit-convert.py 1 gal l

# Weight conversions
python3 scripts/unit-convert.py 500 g lb
python3 scripts/unit-convert.py 1 lb g
```

### Travel & Distance
```bash
# Distance
python3 scripts/unit-convert.py 100 km mi
python3 scripts/unit-convert.py 50 mi km

# Speed limits
python3 scripts/unit-convert.py 60 mph km/h
python3 scripts/unit-convert.py 100 km/h mph
```

### Digital Storage
```bash
# File sizes
python3 scripts/unit-convert.py 1 GB MB
python3 scripts/unit-convert.py 1024 KB MB
python3 scripts/unit-convert.py 1 TB GB
```

### Science & Engineering
```bash
# Precise measurements
python3 scripts/unit-convert.py 25.4 mm in
python3 scripts/unit-convert.py 1000 mg g

# Time calculations
python3 scripts/unit-convert.py 365 day h
python3 scripts/unit-convert.py 86400 s day
```

## Tips

- Use the `list` command to see all available units for a category
- Temperature units are case-sensitive (C, F, K)
- For compound units like m/s, use the slash notation
- The converter handles both short and long unit names
- Results are formatted for readability

## Troubleshooting

**"Cannot convert" error:**
- Check unit spelling
- Ensure units are from the same category (e.g., don't convert length to weight)
- Use `list` command to see available units

**Unexpected results:**
- Temperature conversions use standard formulas
- Data conversions use 1024-based (binary) units
- Double-check unit case sensitivity

## Notes

- Temperature conversions use standard formulas
- Data conversions use binary (1024-based) units
- All other conversions use decimal (1000-based) units
- Results are automatically formatted for readability

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ouyangabel",
  "slug": "unit-convert",
  "displayName": "Unit Converter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771937178827,
    "commit": "https://github.com/openclaw/skills/commit/6b745ebb5b42e84422c1ee30a89b32aead1015b5"
  },
  "history": []
}
```

### scripts/unit-convert.py

```python
#!/usr/bin/env python3
"""
Unit Converter
单位转换工具
支持长度、重量、温度、面积、体积等多种单位转换
"""

import sys

def convert_length(value, from_unit, to_unit):
    """长度转换"""
    # 转换为米
    to_meter = {
        "mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
        "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344,
        "inch": 0.0254, "foot": 0.3048, "yard": 0.9144, "mile": 1609.344
    }
    
    if from_unit not in to_meter or to_unit not in to_meter:
        return None
    
    meters = value * to_meter[from_unit]
    result = meters / to_meter[to_unit]
    return result

def convert_weight(value, from_unit, to_unit):
    """重量转换"""
    # 转换为克
    to_gram = {
        "mg": 0.001, "g": 1, "kg": 1000, "t": 1000000,
        "oz": 28.3495, "lb": 453.592, "stone": 6350.29,
        "ounce": 28.3495, "pound": 453.592
    }
    
    if from_unit not in to_gram or to_unit not in to_gram:
        return None
    
    grams = value * to_gram[from_unit]
    result = grams / to_gram[to_unit]
    return result

def convert_temperature(value, from_unit, to_unit):
    """温度转换"""
    if from_unit == to_unit:
        return value
    
    # 先转换为摄氏度
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5/9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        return None
    
    # 从摄氏度转换为目标单位
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius * 9/5 + 32
    elif to_unit == "K":
        return celsius + 273.15
    else:
        return None

def convert_area(value, from_unit, to_unit):
    """面积转换"""
    # 转换为平方米
    to_sqmeter = {
        "mm2": 1e-6, "cm2": 1e-4, "m2": 1, "km2": 1e6,
        "in2": 0.00064516, "ft2": 0.092903, "yd2": 0.836127, "acre": 4046.86, "mi2": 2.59e6,
        "square mm": 1e-6, "square cm": 1e-4, "square m": 1, "square km": 1e6,
        "square inch": 0.00064516, "square foot": 0.092903, "square yard": 0.836127
    }
    
    if from_unit not in to_sqmeter or to_unit not in to_sqmeter:
        return None
    
    sqmeters = value * to_sqmeter[from_unit]
    result = sqmeters / to_sqmeter[to_unit]
    return result

def convert_volume(value, from_unit, to_unit):
    """体积转换"""
    # 转换为升
    to_liter = {
        "ml": 0.001, "l": 1, "kl": 1000,
        "fl oz": 0.0295735, "cup": 0.236588, "pt": 0.473176, "qt": 0.946353, "gal": 3.78541,
        "milliliter": 0.001, "liter": 1, "kiloliter": 1000,
        "fluid ounce": 0.0295735, "pint": 0.473176, "quart": 0.946353, "gallon": 3.78541
    }
    
    if from_unit not in to_liter or to_unit not in to_liter:
        return None
    
    liters = value * to_liter[from_unit]
    result = liters / to_liter[to_unit]
    return result

def convert_speed(value, from_unit, to_unit):
    """速度转换"""
    # 转换为米/秒
    to_mps = {
        "m/s": 1, "km/h": 0.277778, "ft/s": 0.3048, "mph": 0.44704, "knot": 0.514444,
        "meter per second": 1, "kilometer per hour": 0.277778, "foot per second": 0.3048,
        "mile per hour": 0.44704, "knot": 0.514444
    }
    
    if from_unit not in to_mps or to_unit not in to_mps:
        return None
    
    mps = value * to_mps[from_unit]
    result = mps / to_mps[to_unit]
    return result

def convert_time(value, from_unit, to_unit):
    """时间转换"""
    # 转换为秒
    to_second = {
        "ms": 0.001, "s": 1, "min": 60, "h": 3600, "day": 86400, "week": 604800, "year": 31536000,
        "millisecond": 0.001, "second": 1, "minute": 60, "hour": 3600, "day": 86400,
        "week": 604800, "year": 31536000
    }
    
    if from_unit not in to_second or to_unit not in to_second:
        return None
    
    seconds = value * to_second[from_unit]
    result = seconds / to_second[to_unit]
    return result

def convert_data(value, from_unit, to_unit):
    """数据大小转换"""
    # 转换为字节
    to_byte = {
        "B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4, "PB": 1024**5,
        "byte": 1, "kilobyte": 1024, "megabyte": 1024**2, "gigabyte": 1024**3,
        "terabyte": 1024**4, "petabyte": 1024**5
    }
    
    if from_unit not in to_byte or to_unit not in to_byte:
        return None
    
    bytes_val = value * to_byte[from_unit]
    result = bytes_val / to_byte[to_unit]
    return result

def format_number(num):
    """格式化数字"""
    if num == 0:
        return "0"
    elif abs(num) < 0.001:
        return f"{num:.2e}"
    elif abs(num) < 1:
        return f"{num:.6f}".rstrip('0').rstrip('.')
    elif abs(num) < 1000:
        return f"{num:.3f}".rstrip('0').rstrip('.')
    else:
        return f"{num:,.2f}"

def get_unit_list(category):
    """获取单位列表"""
    units = {
        "length": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi", "inch", "foot", "yard", "mile"],
        "weight": ["mg", "g", "kg", "t", "oz", "lb", "stone", "ounce", "pound"],
        "temperature": ["C", "F", "K", "Celsius", "Fahrenheit", "Kelvin"],
        "area": ["mm2", "cm2", "m2", "km2", "in2", "ft2", "yd2", "acre", "mi2"],
        "volume": ["ml", "l", "kl", "fl oz", "cup", "pt", "qt", "gal"],
        "speed": ["m/s", "km/h", "ft/s", "mph", "knot"],
        "time": ["ms", "s", "min", "h", "day", "week", "year"],
        "data": ["B", "KB", "MB", "GB", "TB", "PB"]
    }
    return units.get(category, [])

def main():
    if len(sys.argv) < 2:
        print("用法: unit-convert <command> [args]")
        print("")
        print("命令:")
        print("  unit-convert <数值> <原单位> <目标单位>  单位转换")
        print("  unit-convert list <类别>                   列出单位")
        print("  unit-convert categories                   列出类别")
        print("  unit-convert help <类别>                   显示帮助")
        print("")
        print("类别:")
        print("  length, weight, temperature, area, volume")
        print("  speed, time, data")
        print("")
        print("示例:")
        print("  unit-convert 100 cm m")
        print("  unit-convert 10 kg lb")
        print("  unit-convert 25 C F")
        print("  unit-convert 1000 B KB")
        print("  unit-convert list length")
        print("  unit-convert help temperature")
        return 1

    command = sys.argv[1]

    if command == "list":
        if len(sys.argv) < 3:
            print("错误: 请提供类别")
            print("使用: unit-convert list <类别>")
            return 1
        
        category = sys.argv[2]
        units = get_unit_list(category)
        
        if not units:
            print(f"错误: 未知类别 '{category}'")
            return 1
        
        print(f"\n📏 {category.upper()} 单位:\n")
        for i, unit in enumerate(units, 1):
            print(f"{i:2}. {unit}")
        print()

    elif command == "categories":
        print("\n📊 支持的类别:\n")
        categories = {
            "length": "长度 (mm, cm, m, km, in, ft, yd, mi)",
            "weight": "重量 (mg, g, kg, t, oz, lb, stone)",
            "temperature": "温度 (C, F, K)",
            "area": "面积 (mm², cm², m², km², in², ft², yd², acre)",
            "volume": "体积 (ml, l, kl, fl oz, cup, pt, qt, gal)",
            "speed": "速度 (m/s, km/h, ft/s, mph, knot)",
            "time": "时间 (ms, s, min, h, day, week, year)",
            "data": "数据 (B, KB, MB, GB, TB, PB)"
        }
        
        for i, (cat, desc) in enumerate(categories.items(), 1):
            print(f"{i}. {cat:<12} - {desc}")
        print()

    elif command == "help":
        if len(sys.argv) < 3:
            print("错误: 请提供类别")
            return 1
        
        category = sys.argv[2]
        
        help_text = {
            "length": "长度单位转换\n示例: unit-convert 100 cm m\n      unit-convert 5 ft cm",
            "weight": "重量单位转换\n示例: unit-convert 10 kg lb\n      unit-convert 1000 g kg",
            "temperature": "温度单位转换\n示例: unit-convert 25 C F\n      unit-convert 98.6 F C\n      unit-convert 300 K C",
            "area": "面积单位转换\n示例: unit-convert 100 m2 ft2\n      unit-convert 1 acre m2",
            "volume": "体积单位转换\n示例: unit-convert 1000 ml l\n      unit-convert 1 gal l",
            "speed": "速度单位转换\n示例: unit-convert 100 km/h mph\n      unit-convert 10 m/s km/h",
            "time": "时间单位转换\n示例: unit-convert 3600 s h\n      unit-convert 7 day h",
            "data": "数据大小转换\n示例: unit-convert 1024 B KB\n      unit-convert 1 GB MB"
        }
        
        if category in help_text:
            print(f"\n{help_text[category]}\n")
        else:
            print(f"错误: 未知类别 '{category}'")
            return 1

    else:
        # 转换命令
        if len(sys.argv) < 4:
            print("错误: 请提供数值、原单位和目标单位")
            print("用法: unit-convert <数值> <原单位> <目标单位>")
            return 1
        
        try:
            value = float(command)
            from_unit = sys.argv[2].lower()
            to_unit = sys.argv[3].lower()
        except ValueError:
            print("错误: 数值必须是数字")
            return 1
        
        # 标准化单位名称
        unit_map = {
            "celsius": "C", "fahrenheit": "F", "kelvin": "K",
            "inch": "in", "inches": "in",
            "foot": "ft", "feet": "ft",
            "yard": "yd", "yards": "yd",
            "mile": "mi", "miles": "mi",
            "ounce": "oz", "ounces": "oz",
            "pound": "lb", "pounds": "lb",
            "square mm": "mm2", "square cm": "cm2", "square m": "m2", "square km": "km2",
            "square inch": "in2", "square inches": "in2",
            "square foot": "ft2", "square feet": "ft2",
            "square yard": "yd2", "square yards": "yd2",
            "fluid ounce": "fl oz", "fluid ounces": "fl fl oz",
            "pint": "pt", "pints": "pt",
            "quart": "qt", "quarts": "qt",
            "gallon": "gal", "gallons": "gal",
            "milliliter": "ml", "milliliters": "ml",
            "liter": "l", "liters": "l",
            "kiloliter": "kl", "kiloliters": "kl",
            "meter per second": "m/s", "meters per second": "m/s",
            "kilometer per hour": "km/h", "kilometers per hour": "km/h",
            "foot per second": "ft/s", "feet per second": "ft/s",
            "mile per hour": "mph", "miles per hour": "mph",
            "byte": "B", "bytes": "B",
            "kilobyte": "KB", "kilobytes": "KB",
            "megabyte": "MB", "megabytes": "MB",
            "gigabyte": "GB", "gigabytes": "GB",
            "terabyte": "TB", "terabytes": "TB",
            "petabyte": "PB", "petabytes": "PB",
            "hour": "h", "hours": "h",
            "minute": "min", "minutes": "min",
            "second": "s", "seconds": "s",
            "millisecond": "ms", "milliseconds": "ms"
        }
        
        from_unit = unit_map.get(from_unit, from_unit)
        to_unit = unit_map.get(to_unit, to_unit)
        
        # 尝试各种转换
        result = None
        category = None
        
        # 长度
        result = convert_length(value, from_unit, to_unit)
        if result is not None:
            category = "长度"
        
        # 重量
        if result is None:
            result = convert_weight(value, from_unit, to_unit)
            if result is not None:
                category = "重量"
        
        # 温度
        if result is None:
            result = convert_temperature(value, from_unit.upper(), to_unit.upper())
            if result is not None:
                category = "温度"
        
        # 面积
        if result is None:
            result = convert_area(value, from_unit, to_unit)
            if result is not None:
                category = "面积"
        
        # 体积
        if result is None:
            result = convert_volume(value, from_unit, to_unit)
            if result is not None:
                category = "体积"
        
        # 速度
        if result is None:
            result = convert_speed(value, from_unit, to_unit)
            if result is not None:
                category = "速度"
        
        # 时间
        if result is None:
            result = convert_time(value, from_unit, to_unit)
            if result is not None:
                category = "时间"
        
        # 数据
        if result is None:
            result = convert_data(value, from_unit, to_unit)
            if result is not None:
                category = "数据"
        
        if result is None:
            print(f"错误: 无法转换 '{from_unit}' 到 '{to_unit}'")
            print("使用 'unit-convert categories' 查看支持的类别")
            return 1
        
        # 显示结果
        print(f"\n🔄 {category} 转换")
        print(f"{format_number(value)} {from_unit} = {format_number(result)} {to_unit}")
        print()

    return 0

if __name__ == "__main__":
    sys.exit(main())
```

