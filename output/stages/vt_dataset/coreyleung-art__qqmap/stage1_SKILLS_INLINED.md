---
name: tencent-map
description: 腾讯地图Web服务API集成，用于地点搜索、路线规划、逆地理编码等功能
author: OpenClaw Community
version: 1.0.0
homepage: https://lbs.qq.com/dev/console/application/
metadata: {"clawdbot":{"emoji":"🗺️","requires":{"bins":["curl","python3"],"env":["TENCENT_MAP_KEY"]},"primaryEnv":"TENCENT_MAP_KEY"}}
---

# 腾讯地图API技能

集成腾讯地图Web服务API，提供地点搜索、路线规划、逆地理编码等功能。

## 设置

1. 在[腾讯位置服务控制台](https://lbs.qq.com/dev/console/application/)申请密钥
2. 设置环境变量：
   ```bash
   export TENCENT_MAP_KEY="YOUR_TENCENT_MAP_KEY"
   ```

## 功能

### 1. 地点搜索 (search)
搜索指定关键词的地点信息

```bash
# 基础搜索
bash {baseDir}/scripts/tencent_map.sh search "花店" "广州"

# 带分页搜索
bash {baseDir}/scripts/tencent_map.sh search "花店" "广州" 1 20

# 指定区域搜索
bash {baseDir}/scripts/tencent_map.sh search "花店" "广州天河区"
```

### 2. 逆地理编码 (reverse_geocode)
根据经纬度获取详细地址信息

```bash
bash {baseDir}/scripts/tencent_map.sh reverse_geocode 23.129405 113.264287
```

### 3. 地理编码 (geocode)
根据地址获取经纬度坐标

```bash
bash {baseDir}/scripts/tencent_map.sh geocode "广州市天河区珠江新城"
```

### 4. 路线规划 (route)
计算两点间的路线信息

```bash
bash {baseDir}/scripts/tencent_map.sh route "起点地址" "终点地址" "driving|walking|transit"
```

### 5. 周边搜索 (around)
搜索指定坐标周围的POI

```bash
bash {baseDir}/scripts/tencent_map.sh around 23.129405 113.264287 "花店" 3000
```

## 参数

- **search**: `keyword`, `region`, `page_index`, `page_size`
- **reverse_geocode**: `latitude`, `longitude`
- **geocode**: `address`
- **route**: `from`, `to`, `mode`
- **around**: `latitude`, `longitude`, `keyword`, `radius`

## 返回格式

所有命令均返回标准化的JSON格式，包含状态、结果和错误信息。

## 限制

- 每日调用次数限制根据腾讯地图API套餐而定
- 搜索结果最多返回20条/页
- 需要有效的腾讯地图API密钥

## [Additional Markdown]

### README.md

# 腾讯地图API技能

这是一个集成腾讯地图Web服务API的OpenClaw技能，提供地点搜索、逆地理编码、地理编码、路线规划等功能。

## 功能特性

- **地点搜索**: 按关键词搜索地点信息
- **逆地理编码**: 根据经纬度获取地址详情
- **地理编码**: 根据地址获取经纬度坐标
- **周边搜索**: 搜索指定坐标周围的POI
- **标准化输出**: 所有结果统一为结构化JSON格式

## 安装

1. 将此技能文件夹复制到OpenClaw的skills目录
2. 确保系统已安装`curl`和`python3`
3. 从[腾讯位置服务](https://lbs.qq.com/dev/console/application/)获取API密钥

## 配置

设置环境变量：

```bash
export TENCENT_MAP_KEY="YOUR_TENCENT_MAP_KEY"
```

## 使用示例

### 搜索花店
```bash
# 搜索广州地区的花店
bash /path/to/tencent_map.sh search "花店" "广州"

# 搜索天河区的花店，第一页，每页20个结果
bash /path/to/tencent_map.sh search "花店" "广州天河区" 1 20
```

### 逆地理编码
```bash
# 获取指定坐标的地址信息
bash /path/to/tencent_map.sh reverse_geocode 23.129405 113.264287
```

### 地理编码
```bash
# 获取地址的坐标
bash /path/to/tencent_map.sh geocode "广州市天河区珠江新城"
```

### 周边搜索
```bash
# 搜索指定坐标周围3公里内的花店
bash /path/to/tencent_map.sh around 23.129405 113.264287 "花店" 3000
```

## 输出格式

所有命令返回标准化JSON格式：

```json
{
  "status": 0,
  "message": "success",
  "pois": [
    {
      "id": "poi_id",
      "title": "地点名称",
      "address": "详细地址",
      "category": "类别",
      "tel": "电话号码",
      "location": {
        "lat": 23.129405,
        "lng": 113.264287
      },
      "overall_rating": 4.5
    }
  ],
  "count": 10
}
```

## 注意事项

- 需要有效的腾讯地图API密钥
- API调用受腾讯地图服务条款限制
- 请遵守每日调用次数限制

### USAGE_EXAMPLES.md

# 腾讯地图API技能使用示例

## 场景1：获取广州市花店完整列表

假设您需要获取广州市内所有的花店信息，可以使用以下步骤：

### 1. 分区域搜索
```bash
# 搜索天河区的花店
bash /path/to/tencent_map.sh search "花店" "广州市天河区" 1 20

# 搜索越秀区的花店
bash /path/to/tencent_map.sh search "花店" "广州市越秀区" 1 20

# 搜索荔湾区的花店
bash /path/to/tencent_map.sh search "花店" "广州市荔湾区" 1 20
```

### 2. 周边搜索（基于已知大型花卉市场坐标）
```bash
# 假设已知岭南花卉市场的坐标，搜索其周边的花店
bash /path/to/tencent_map.sh around 23.09741 113.27793 "花店" 5000
```

### 3. 综合搜索
```bash
# 搜索广州全市的各类花艺相关场所
bash /path/to/tencent_map.sh search "花店" "广州" 1 20
bash /path/to/tencent_map.sh search "鲜花店" "广州" 1 20
bash /path/to/tencent_map.sh search "花卉市场" "广州" 1 20
bash /path/to/tencent_map.sh search "花艺工作室" "广州" 1 20
```

## 场景2：获取具体地址信息

### 逆地理编码
```bash
# 获取某个坐标的详细地址
bash /path/to/tencent_map.sh reverse_geocode 23.129405 113.264287
```

### 地理编码
```bash
# 获取地址的坐标
bash /path/to/tencent_map.sh geocode "广州市天河区花城大道89号"
```

## 场景3：数据处理脚本示例

以下是一个批量获取数据并保存的示例脚本：

```bash
#!/bin/bash

# 设置API密钥
export TENCENT_MAP_KEY="YOUR_KEY_HERE"

# 定义搜索关键词
KEYWORDS=("花店" "鲜花店" "花卉市场" "花艺" "花坊" "花艺工作室")

# 定义区域
REGIONS=("广州市天河区" "广州市越秀区" "广州市荔湾区" "广州市白云区" "广州市海珠区" "广州市番禺区")

# 创建结果文件
OUTPUT_FILE="tencent_map_results.json"
echo "[" > "$OUTPUT_FILE"

FIRST_ENTRY=true

# 遍历关键词和区域
for keyword in "${KEYWORDS[@]}"; do
    for region in "${REGIONS[@]}"; do
        echo "正在搜索: $keyword in $region"
        
        response=$(bash /path/to/tencent_map.sh search "$keyword" "$region" 1 20)
        
        # 提取POI数据
        pois=$(echo "$response" | python3 -c "
import sys, json
data = json.load(sys.stdin)
if 'pois' in data:
    import json
    for poi in data['pois']:
        sys.stdout.write(json.dumps(poi, ensure_ascii=False) + '\n')
")
        
        # 添加到结果文件
        if [ -n "$pois" ]; then
            while IFS= read -r poi; do
                if [ -n "$poi" ]; then
                    if [ "$FIRST_ENTRY" = true ]; then
                        echo "$poi" >> "$OUTPUT_FILE"
                        FIRST_ENTRY=false
                    else
                        echo ",$poi" >> "$OUTPUT_FILE"
                    fi
                fi
            done <<< "$pois"
        fi
        
        # 延时避免请求过于频繁
        sleep 0.5
    done
done

echo "]" >> "$OUTPUT_FILE"

echo "搜索完成，结果保存到 $OUTPUT_FILE"
```

## 结果处理

搜索结果将以JSON格式返回，您可以使用Python、JavaScript或其他语言进一步处理：

```python
import json

# 读取搜索结果
with open('tencent_map_results.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 去重处理
unique_pois = []
seen_ids = set()

for poi in data:
    poi_id = poi.get('id')
    if poi_id not in seen_ids:
        unique_pois.append(poi)
        seen_ids.add(poi_id)

# 按评分排序
sorted_pois = sorted(unique_pois, key=lambda x: float(x.get('overall_rating', 0)), reverse=True)

# 保存去重后的结果
with open('unique_tencent_map_results.json', 'w', encoding='utf-8') as f:
    json.dump(sorted_pois, f, ensure_ascii=False, indent=2)
```

这个技能可以有效地补充高德地图API的不足，提供更多的数据来源，从而获得更全面的广州市花店信息。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "coreyleung-art",
  "slug": "qqmap",
  "displayName": "腾讯地图api调用技能",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769963583293,
    "commit": "https://github.com/clawdbot/skills/commit/ddd4058aea259729fffff409d3d69e6fefb045f0"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "tencent-map",
  "version": "1.0.0",
  "description": "腾讯地图Web服务API集成，用于地点搜索、路线规划、逆地理编码等功能",
  "author": "OpenClaw Community",
  "dependencies": {
    "system": ["curl", "python3"],
    "env": ["TENCENT_MAP_KEY"]
  },
  "entryPoints": {
    "main": "./scripts/tencent_map.sh"
  },
  "permissions": {
    "network": true,
    "env": ["TENCENT_MAP_KEY"]
  },
  "triggers": [
    "腾讯地图",
    "qq地图",
    "位置搜索",
    "地点查询",
    "地图搜索"
  ]
}
```

### scripts/tencent_map.sh

```shell
#!/bin/bash

# 腾讯地图API脚本
# 支持地点搜索、逆地理编码、地理编码、路线规划等功能

set -e

# 从环境变量获取API密钥
API_KEY="$TENCENT_MAP_KEY"

if [ -z "$API_KEY" ]; then
    echo '{"error": "TENCENT_MAP_KEY环境变量未设置"}'
    exit 1
fi

# 基础URL
BASE_URL="https://apis.map.qq.com/ws"

# 检查参数数量
if [ $# -lt 1 ]; then
    echo '{"error": "请提供操作类型 (search, reverse_geocode, geocode, route, around)"}'
    exit 1
fi

ACTION="$1"
shift

case "$ACTION" in
    "search")
        if [ $# -lt 2 ]; then
            echo '{"error": "search命令需要至少2个参数: keyword region [page_index] [page_size]"}'
            exit 1
        fi
        
        KEYWORD="$1"
        REGION="${2:-广州}"
        PAGE_INDEX="${3:-1}"
        PAGE_SIZE="${4:-20}"
        
        # 构建搜索URL
        URL="${BASE_URL}/place/v1/search?boundary=region(${REGION},0)&keyword=${KEYWORD}&page_index=${PAGE_INDEX}&page_size=${PAGE_SIZE}&key=${API_KEY}&output=json"
        
        # 发送请求
        RESPONSE=$(curl -s "$URL")
        
        # 解析并格式化结果
        echo "$RESPONSE" | python3 -c "
import sys
import json

try:
    data = json.load(sys.stdin)
    result = {'status': data.get('status'), 'message': data.get('message')}
    
    if 'data' in data:
        pois = []
        for item in data['data']:
            poi = {
                'id': item.get('id'),
                'title': item.get('title'),
                'address': item.get('address'),
                'category': item.get('category'),
                'tel': item.get('tel', ''),
                'location': item.get('location'),
                'overall_rating': item.get('overall_rating', 'N/A')
            }
            pois.append(poi)
        result['pois'] = pois
        result['count'] = len(pois)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
except Exception as e:
    print(json.dumps({'error': f'解析响应失败: {str(e)}'}))
"
        ;;
    
    "reverse_geocode")
        if [ $# -lt 2 ]; then
            echo '{"error": "reverse_geocode命令需要2个参数: latitude longitude"}'
            exit 1
        fi
        
        LAT="$1"
        LNG="$2"
        
        URL="${BASE_URL}/geocoder/v1/?location=${LAT},${LNG}&key=${API_KEY}&output=json"
        
        RESPONSE=$(curl -s "$URL")
        
        echo "$RESPONSE" | python3 -c "
import sys
import json

try:
    data = json.load(sys.stdin)
    result = {'status': data.get('status'), 'message': data.get('message')}
    
    if 'result' in data:
        result['formatted_address'] = data['result'].get('address')
        result['location'] = data['result'].get('location')
        result['address_component'] = data['result'].get('address_component')
        result['poi_list'] = data['result'].get('pois', [])
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
except Exception as e:
    print(json.dumps({'error': f'解析响应失败: {str(e)}'}))
"
        ;;
    
    "geocode")
        if [ $# -lt 1 ]; then
            echo '{"error": "geocode命令需要1个参数: address"}'
            exit 1
        fi
        
        ADDRESS="$1"
        
        URL="${BASE_URL}/geocoder/v1/?address=${ADDRESS}&key=${API_KEY}&output=json"
        
        RESPONSE=$(curl -s "$URL")
        
        echo "$RESPONSE" | python3 -c "
import sys
import json

try:
    data = json.load(sys.stdin)
    result = {'status': data.get('status'), 'message': data.get('message')}
    
    if 'result' in data:
        result['location'] = data['result']['location']
        result['address_components'] = data['result'].get('address_components')
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
except Exception as e:
    print(json.dumps({'error': f'解析响应失败: {str(e)}'}))
"
        ;;
    
    "around")
        if [ $# -lt 3 ]; then
            echo '{"error": "around命令需要3个参数: latitude longitude keyword [radius]"}'
            exit 1
        fi
        
        LAT="$1"
        LNG="$2"
        KEYWORD="$3"
        RADIUS="${4:-3000}"  # 默认3公里
        
        URL="${BASE_URL}/place/v1/search?boundary=nearby(${LAT},${LNG},${RADIUS})&keyword=${KEYWORD}&page_size=20&key=${API_KEY}&output=json"
        
        RESPONSE=$(curl -s "$URL")
        
        echo "$RESPONSE" | python3 -c "
import sys
import json

try:
    data = json.load(sys.stdin)
    result = {'status': data.get('status'), 'message': data.get('message')}
    
    if 'data' in data:
        pois = []
        for item in data['data']:
            poi = {
                'id': item.get('id'),
                'title': item.get('title'),
                'address': item.get('address'),
                'category': item.get('category'),
                'tel': item.get('tel', ''),
                'location': item.get('location'),
                'distance': item.get('distance', 'N/A')
            }
            pois.append(poi)
        result['pois'] = pois
        result['count'] = len(pois)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
except Exception as e:
    print(json.dumps({'error': f'解析响应失败: {str(e)}'}))
"
        ;;
    
    *)
        echo '{"error": "不支持的操作类型。支持: search, reverse_geocode, geocode, route, around"}'
        exit 1
        ;;
esac
```

