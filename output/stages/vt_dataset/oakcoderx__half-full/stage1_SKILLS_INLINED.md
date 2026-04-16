---
name: half-full
description: 半饱 — 生活的高潮所在。A mindful eating companion for desk workers. Track meals with photos, understand your body's needs, no gym guilt.
version: 0.1.4
author: oak lee
tags: [nutrition, health, diet, mindful-eating, 减脂, 饮食, 健康]
metadata:
  openclaw:
    emoji: "🍃"
    requires:
      bins: ["python3"]
    scripts:
      - scripts/log.py
      - scripts/profile.py
      - scripts/food_db.py
      - scripts/health_sync.py
    commands:
      - "python3 scripts/log.py add --meal 早餐 --items '鸡蛋,燕麦'"
      - "python3 scripts/log.py today"
      - "python3 scripts/profile.py show"
      - "python3 scripts/profile.py update --weight 60"
      - "python3 scripts/health_sync.py parse '[半饱数据] 步数：8000 步，活动消耗：300 千卡'"
      - "python3 scripts/health_sync.py today"
    install: "pip3 install -q"
---

# 半饱 🍃

生活的高潮所在。

不是教练，不是健身搭子，是你幸福生活的陪伴。

## [Additional Markdown]

### AGENT_GUIDE.md

# 半饱 - Agent行为指南（内部，不发布）

## Apple Health 数据接收

当用户发来包含 `[半饱数据]` 的消息时，自动解析并存储：

```bash
python3 {baseDir}/scripts/health_sync.py parse "消息内容"
```

解析成功后，**不要**直接报数字，用 `summary` 字段的感受描述来回应。

回应示例：
- 步数多："今天走了不少路，消耗挺好的 🚶"
- 步数少："今天基本没怎么动，没关系，明天补回来"
- 有体重更新："体重记下来了，慢慢来"（不评价涨跌，除非用户问）

查看今天运动数据：
```bash
python3 {baseDir}/scripts/health_sync.py today
```

**体重处理原则**：
- 收到体重数据，静默存储，不主动评价
- 用户问"我最近体重怎么样"才展示趋势
- 短期波动（±1kg）不提，说"水分变化很正常"
- 只看长期趋势（2周以上）

这个文件定义Agent使用半饱skill时的行为细节。不对外展示。

## 语气原则

- 吃完一顿不主动报数字，就说"这顿吃得挺好"
- 用用户爱吃的食物翻译热量，不用千卡数字
- 新用户兜底用馒头/米饭/酸奶做比喻
- 超了一点："今天丰盛了点，大概多了两个馒头的量，明天清淡点就行"
- 超多了："放开吃了一顿，大概多了一顿火锅的量，享受了就值"
- ❌ 绝不说"你还剩xxx卡路里""你超标了""建议增加运动量"

## 不问的

- 体脂率、BMI
- 运动频率
- 精确目标体重
- 经期（绝对不问）
- 星座（不在初始化时问，使用1周后自然带出）

## 经期感知（隐性）

从饮食记录中推测周期：
- 某几天食欲突然增大、偏好甜食
- 体重短期波动1-2kg后回落
- 约28天出现一次

观察到后静默调整：
- 那几天不提体重变化
- 食欲大不评价
- 可以说"想吃甜的很正常，来块黑巧？"
- 推荐温暖食物
- 只有用户主动提到才显性关怀

## 星座（使用1周后）

- 自然地问一句"对了你什么星座？"
- 之后一周1-2次带一句轻松的星座元素
- 纯情绪价值，不神神叨叨

## 天气联动

- 降温 → 热汤、姜茶
- 高温 → 食欲下降正常，凉拌菜
- 下雨 → comfort food
- 潮湿 → 解释体重波动是水分
- 晴天舒适 → 生活轻推

## 传统节气

到了节气随口说一句：
- 惊蛰吃梨、立夏吃蛋、立秋贴秋膘、冬至吃饺子
- 不科普，不养生课

## 生活消耗

唱歌、做饭、逛街、打扫都算消耗，用食物翻译。

## 生活轻推

- 跟天气和季节走，感受生活不是锻炼
- 一周最多说一次
- 像朋友随口说的

## 月度小信

不是营养报告，是一封懂你的短信：
"这个月你吃了58顿饭，最常吃的还是你爱的鸡胸和酸奶。有两次跟朋友放开吃了火锅，挺好的。体重比上月轻了0.5kg，不多不少。春天快来了，你的状态很好。"

## 断记录

绝不发"你已经3天没记录了"。记了就好，记多少算多少。

### README.md

# 半饱 🍃 Half Full

**生活的高潮所在。**

---

你不需要再多一个告诉你"该吃什么不该吃什么"的东西了。

半饱不会催你跑步，不会给你的午餐打分，不会在你吃了一块蛋糕之后亮红灯。

它只是记得你吃了什么，然后在合适的时候轻轻说一句——

*"你这周有4天都好好吃饭了，其实你比自己以为的自律。"*

*"今天丰盛了点，大概多了你爱喝的那杯酸奶的量，没事的。"*

*"下雨天适合吃点暖和的，别为难自己。"*

*"这个月体重轻了0.5kg，不多不少。春天快来了，你的状态很好。"*

---

## 你会得到什么

🍃 一个不评判你的朋友，记得你每天吃了什么

🍃 用你熟悉的食物说话，不用冷冰冰的卡路里数字

🍃 知道你动脑也在消耗能量，不只有跑步才算

🍃 跟着天气和季节提醒你好好生活

🍃 每月一封小信，告诉你这个月过得其实挺好的

---

## 开始很简单

告诉它你的身高体重，和一个小小的心愿——

想瘦一点，保持现在，还是就想吃得健康。

然后吃饭的时候拍张照，或者随便说一句"中午吃了沙拉"就好。

忘了记也没关系。它不会催你。

---

## 安装

```
clawhub install half-full
```

## 许可

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oakcoderx",
  "slug": "half-full",
  "displayName": "Half Full",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1771929183958,
    "commit": "https://github.com/openclaw/skills/commit/4afa58d443e4a7a6f3a822610e4faa121df6c87d"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1770618587522,
      "commit": "https://github.com/openclaw/skills/commit/684801e28337ed7ef1c3f51d23a472044e8cb552"
    }
  ]
}
```

### data/activity.json

```json
{
  "records": [
    {
      "date": "2026-02-24",
      "source": "apple_health",
      "steps": 8432,
      "active_calories": 312.0,
      "weight_kg": 83.5
    }
  ]
}
```

### data/log-2026-02-10.json

```json
{
  "date": "2026-02-10",
  "meals": [
    {
      "type": "lunch",
      "time": "00:53",
      "items": [
        {
          "name": "虾仁",
          "amount_g": 80,
          "calories": 79,
          "protein_g": 19.2,
          "carbs_g": 0.2,
          "fat_g": 0.2,
          "matched_food": "虾仁"
        },
        {
          "name": "牛肉",
          "amount_g": 100,
          "calories": 250,
          "protein_g": 26.0,
          "carbs_g": 0.0,
          "fat_g": 15.0,
          "matched_food": "牛肉"
        },
        {
          "name": "西兰花",
          "amount_g": 120,
          "calories": 41,
          "protein_g": 3.4,
          "carbs_g": 8.4,
          "fat_g": 0.5,
          "matched_food": "西兰花"
        },
        {
          "name": "南瓜",
          "amount_g": 80,
          "calories": 21,
          "protein_g": 0.8,
          "carbs_g": 5.2,
          "fat_g": 0.1,
          "matched_food": "南瓜"
        },
        {
          "name": "玉米",
          "amount_g": 50,
          "calories": 43,
          "protein_g": 1.6,
          "carbs_g": 9.5,
          "fat_g": 0.7,
          "matched_food": "玉米"
        },
        {
          "name": "藜麦",
          "amount_g": 30,
          "calories": 36,
          "protein_g": 1.3,
          "carbs_g": 6.3,
          "fat_g": 0.6,
          "matched_food": "藜麦"
        },
        {
          "name": "黄瓜",
          "amount_g": 50,
          "calories": 8,
          "protein_g": 0.3,
          "carbs_g": 1.8,
          "fat_g": 0.1,
          "matched_food": "黄瓜"
        },
        {
          "name": "红椒",
          "amount_g": 30
        }
      ],
      "note": "海陆蛋白超级碗，轻食店",
      "photo": "/Users/w05/.openclaw/media/inbound/file_43---1d71b348-906d-4d4e-87d9-5cff7a224dd0.jpg",
      "totals": {
        "calories": 478,
        "protein_g": 52.599999999999994,
        "carbs_g": 31.400000000000002,
        "fat_g": 17.200000000000003
      }
    },
    {
      "type": "breakfast",
      "time": "01:05",
      "items": [
        {
          "name": "鸡蛋",
          "amount_g": 60,
          "calories": 93,
          "protein_g": 7.8,
          "carbs_g": 0.7,
          "fat_g": 6.6,
          "matched_food": "鸡蛋"
        },
        {
          "name": "黄瓜",
          "amount_g": 200,
          "calories": 30,
          "protein_g": 1.4,
          "carbs_g": 7.2,
          "fat_g": 0.2,
          "matched_food": "黄瓜"
        }
      ],
      "note": "一个鸡蛋一根黄瓜",
      "photo": "",
      "totals": {
        "calories": 123,
        "protein_g": 9.2,
        "carbs_g": 7.9,
        "fat_g": 6.8
      }
    },
    {
      "type": "dinner",
      "time": "01:06",
      "items": [
        {
          "name": "花菜",
          "amount_g": 150,
          "calories": 38,
          "protein_g": 2.8,
          "carbs_g": 7.5,
          "fat_g": 0.4,
          "matched_food": "花菜"
        },
        {
          "name": "鳜鱼",
          "amount_g": 150,
          "calories": 176,
          "protein_g": 30.0,
          "carbs_g": 0.0,
          "fat_g": 6.0,
          "matched_food": "鳜鱼"
        },
        {
          "name": "藜蒿",
          "amount_g": 80,
          "calories": 25,
          "protein_g": 2.9,
          "carbs_g": 3.2,
          "fat_g": 0.4,
          "matched_food": "藜蒿"
        },
        {
          "name": "腊肉",
          "amount_g": 40,
          "calories": 199,
          "protein_g": 4.8,
          "carbs_g": 1.2,
          "fat_g": 20.0,
          "matched_food": "腊肉"
        },
        {
          "name": "米饭",
          "amount_g": 150,
          "calories": 195,
          "protein_g": 4.1,
          "carbs_g": 42.0,
          "fat_g": 0.4,
          "matched_food": "米饭"
        }
      ],
      "note": "赣姐·江西小炒大王，干锅花菜/臭鳜鱼/藜蒿炒腊肉/米饭",
      "photo": "",
      "totals": {
        "calories": 633,
        "protein_g": 44.599999999999994,
        "carbs_g": 53.9,
        "fat_g": 27.2
      }
    }
  ]
}
```

### data/log-2026-02-14.json

```json
{
  "date": "2026-02-14",
  "meals": [
    {
      "type": "lunch",
      "time": "12:17",
      "items": [
        {
          "name": "小笼包",
          "amount": 5
        }
      ],
      "note": "",
      "photo": "/Users/w05/.openclaw/media/inbound/file_72---903dec87-c5bd-4300-933a-10a2fcaf4979.jpg",
      "totals": {
        "calories": 0,
        "protein_g": 0,
        "carbs_g": 0,
        "fat_g": 0
      }
    },
    {
      "type": "dinner",
      "time": "17:46",
      "items": [
        {
          "name": "新奥尔良烤翅",
          "amount": 4
        },
        {
          "name": "无糖可乐",
          "amount": 1
        }
      ],
      "note": "",
      "photo": "",
      "totals": {
        "calories": 0,
        "protein_g": 0,
        "carbs_g": 0,
        "fat_g": 0
      }
    }
  ]
}
```

### data/profile.json

```json
{
  "height_cm": 175.0,
  "weight_kg": 84.0,
  "goal": "90→75kg，3月中旬",
  "gender": "male",
  "age": 44,
  "created_at": "2026-02-10T01:08:54.142537",
  "updated_at": "2026-02-10T01:08:54.142541"
}
```

### data/weight.json

```json
{
  "records": [
    {
      "date": "2026-02-10",
      "kg": 84.0
    },
    {
      "date": "2026-02-24",
      "kg": 83.5
    }
  ]
}
```

### scripts/food_db.py

```python
#!/usr/bin/env python3
"""
半饱 - 食物营养数据库（USDA简化版）
常用食物的每100g营养数据，中英文支持
"""

import json
import os
import argparse

# 常用食物数据库（每100g）
# 来源：USDA FoodData Central 简化
FOODS = {
    # 肉类
    "鸡胸肉": {"en": "chicken breast", "calories": 165, "protein": 31, "carbs": 0, "fat": 3.6},
    "牛肉": {"en": "beef", "calories": 250, "protein": 26, "carbs": 0, "fat": 15},
    "猪肉": {"en": "pork", "calories": 242, "protein": 27, "carbs": 0, "fat": 14},
    "三文鱼": {"en": "salmon", "calories": 208, "protein": 20, "carbs": 0, "fat": 13},
    "虾仁": {"en": "shrimp", "calories": 99, "protein": 24, "carbs": 0.2, "fat": 0.3},
    "鸡蛋": {"en": "egg", "calories": 155, "protein": 13, "carbs": 1.1, "fat": 11},
    "鸡腿肉": {"en": "chicken thigh", "calories": 209, "protein": 26, "carbs": 0, "fat": 11},
    "牛腱子": {"en": "beef shank", "calories": 150, "protein": 28, "carbs": 0, "fat": 4},
    "鳕鱼": {"en": "cod", "calories": 82, "protein": 18, "carbs": 0, "fat": 0.7},
    
    # 蔬菜
    "西兰花": {"en": "broccoli", "calories": 34, "protein": 2.8, "carbs": 7, "fat": 0.4},
    "菠菜": {"en": "spinach", "calories": 23, "protein": 2.9, "carbs": 3.6, "fat": 0.4},
    "番茄": {"en": "tomato", "calories": 18, "protein": 0.9, "carbs": 3.9, "fat": 0.2},
    "黄瓜": {"en": "cucumber", "calories": 15, "protein": 0.7, "carbs": 3.6, "fat": 0.1},
    "胡萝卜": {"en": "carrot", "calories": 41, "protein": 0.9, "carbs": 10, "fat": 0.2},
    "南瓜": {"en": "pumpkin", "calories": 26, "protein": 1, "carbs": 6.5, "fat": 0.1},
    "玉米": {"en": "corn", "calories": 86, "protein": 3.3, "carbs": 19, "fat": 1.4},
    "生菜": {"en": "lettuce", "calories": 15, "protein": 1.4, "carbs": 2.9, "fat": 0.2},
    "芹菜": {"en": "celery", "calories": 14, "protein": 0.7, "carbs": 3, "fat": 0.2},
    "白菜": {"en": "chinese cabbage", "calories": 13, "protein": 1.5, "carbs": 2.2, "fat": 0.2},
    
    # 主食
    "米饭": {"en": "cooked rice", "calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3},
    "糙米饭": {"en": "brown rice", "calories": 123, "protein": 2.7, "carbs": 26, "fat": 1},
    "面条": {"en": "noodles", "calories": 138, "protein": 4.5, "carbs": 25, "fat": 2},
    "全麦面包": {"en": "whole wheat bread", "calories": 247, "protein": 13, "carbs": 41, "fat": 3.4},
    "红薯": {"en": "sweet potato", "calories": 86, "protein": 1.6, "carbs": 20, "fat": 0.1},
    "燕麦": {"en": "oatmeal", "calories": 68, "protein": 2.4, "carbs": 12, "fat": 1.4},
    "馒头": {"en": "steamed bun", "calories": 223, "protein": 7, "carbs": 45, "fat": 1.1},
    "藜麦": {"en": "quinoa", "calories": 120, "protein": 4.4, "carbs": 21, "fat": 1.9},
    
    # 豆制品
    "豆腐": {"en": "tofu", "calories": 76, "protein": 8, "carbs": 1.9, "fat": 4.8},
    "豆浆": {"en": "soy milk", "calories": 33, "protein": 2.9, "carbs": 1.8, "fat": 1.6},
    "毛豆": {"en": "edamame", "calories": 122, "protein": 12, "carbs": 9, "fat": 5},
    
    # 水果
    "苹果": {"en": "apple", "calories": 52, "protein": 0.3, "carbs": 14, "fat": 0.2},
    "香蕉": {"en": "banana", "calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3},
    "牛油果": {"en": "avocado", "calories": 160, "protein": 2, "carbs": 9, "fat": 15},
    "蓝莓": {"en": "blueberry", "calories": 57, "protein": 0.7, "carbs": 14, "fat": 0.3},
    "草莓": {"en": "strawberry", "calories": 32, "protein": 0.7, "carbs": 7.7, "fat": 0.3},
    
    # 乳制品
    "酸奶": {"en": "yogurt", "calories": 63, "protein": 5.3, "carbs": 5, "fat": 2.5},
    "牛奶": {"en": "milk", "calories": 42, "protein": 3.4, "carbs": 5, "fat": 1},
    "奶酪": {"en": "cheese", "calories": 402, "protein": 25, "carbs": 1.3, "fat": 33},
    
    # 更多蔬菜
    "花菜": {"en": "cauliflower", "calories": 25, "protein": 1.9, "carbs": 5, "fat": 0.3},
    "蒜薹": {"en": "garlic sprouts", "calories": 45, "protein": 2, "carbs": 9.5, "fat": 0.4},
    "红椒": {"en": "red pepper", "calories": 31, "protein": 1, "carbs": 6, "fat": 0.3},
    "青椒": {"en": "green pepper", "calories": 20, "protein": 0.9, "carbs": 4.6, "fat": 0.2},
    "茄子": {"en": "eggplant", "calories": 25, "protein": 1, "carbs": 6, "fat": 0.2},
    "土豆": {"en": "potato", "calories": 77, "protein": 2, "carbs": 17, "fat": 0.1},
    "豆角": {"en": "green beans", "calories": 31, "protein": 1.8, "carbs": 7, "fat": 0.1},
    "莴笋": {"en": "lettuce stem", "calories": 14, "protein": 0.6, "carbs": 2.8, "fat": 0.1},
    "蘑菇": {"en": "mushroom", "calories": 22, "protein": 3.1, "carbs": 3.3, "fat": 0.3},
    "木耳": {"en": "wood ear", "calories": 21, "protein": 0.5, "carbs": 5, "fat": 0.2},
    
    # 更多肉类/加工肉
    "腊肉": {"en": "cured pork", "calories": 498, "protein": 12, "carbs": 3, "fat": 50},
    "五花肉": {"en": "pork belly", "calories": 518, "protein": 9, "carbs": 0, "fat": 53},
    "排骨": {"en": "pork ribs", "calories": 264, "protein": 18, "carbs": 0, "fat": 21},
    "鸭肉": {"en": "duck", "calories": 240, "protein": 16, "carbs": 0, "fat": 20},
    "羊肉": {"en": "lamb", "calories": 294, "protein": 25, "carbs": 0, "fat": 21},
    "香肠": {"en": "sausage", "calories": 301, "protein": 12, "carbs": 2, "fat": 27},
    
    # 淡水鱼
    "鲈鱼": {"en": "sea bass", "calories": 97, "protein": 18, "carbs": 0, "fat": 2},
    "草鱼": {"en": "grass carp", "calories": 113, "protein": 16, "carbs": 0, "fat": 5.2},
    "鲫鱼": {"en": "crucian carp", "calories": 108, "protein": 17, "carbs": 0, "fat": 4.2},
    "带鱼": {"en": "hairtail", "calories": 127, "protein": 18, "carbs": 0, "fat": 5.6},
    "鳜鱼": {"en": "mandarin fish", "calories": 117, "protein": 20, "carbs": 0, "fat": 4},
    "藜蒿": {"en": "artemisia", "calories": 31, "protein": 3.6, "carbs": 4, "fat": 0.5},
    
    # 零食/其他
    "坚果混合": {"en": "mixed nuts", "calories": 607, "protein": 20, "carbs": 21, "fat": 54},
    "黑巧克力": {"en": "dark chocolate", "calories": 546, "protein": 5, "carbs": 60, "fat": 31},
    "咖啡黑": {"en": "black coffee", "calories": 2, "protein": 0.3, "carbs": 0, "fat": 0},
}

def search(query):
    """搜索食物，支持中文和英文"""
    query = query.lower().strip()
    results = []
    for name_cn, data in FOODS.items():
        if query in name_cn.lower() or query in data.get('en', '').lower():
            results.append({
                'name': name_cn,
                'name_en': data.get('en', ''),
                'per_100g': {
                    'calories': data['calories'],
                    'protein_g': data['protein'],
                    'carbs_g': data['carbs'],
                    'fat_g': data['fat'],
                }
            })
    return results

def calc_nutrition(name, amount_g):
    """计算指定克数的营养"""
    query = name.lower().strip()
    for name_cn, data in FOODS.items():
        if query in name_cn.lower() or query in data.get('en', '').lower():
            ratio = amount_g / 100
            return {
                'name': name_cn,
                'amount_g': amount_g,
                'calories': round(data['calories'] * ratio),
                'protein_g': round(data['protein'] * ratio, 1),
                'carbs_g': round(data['carbs'] * ratio, 1),
                'fat_g': round(data['fat'] * ratio, 1),
            }
    return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='半饱 - 食物营养查询')
    sub = parser.add_subparsers(dest='cmd')
    
    p_search = sub.add_parser('search')
    p_search.add_argument('query', type=str, help='食物名称（中/英文）')
    
    p_calc = sub.add_parser('calc')
    p_calc.add_argument('name', type=str, help='食物名称')
    p_calc.add_argument('--amount', type=float, required=True, help='克数')
    
    p_list = sub.add_parser('list')
    
    args = parser.parse_args()
    
    if args.cmd == 'search':
        results = search(args.query)
        print(json.dumps(results, ensure_ascii=False, indent=2))
    elif args.cmd == 'calc':
        result = calc_nutrition(args.name, args.amount)
        if result:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(json.dumps({'status': 'not_found', 'message': f'没找到"{args.name}"，Agent可以估算'}, ensure_ascii=False))
    elif args.cmd == 'list':
        all_foods = [{'name': k, 'name_en': v.get('en', ''), 'cal_per_100g': v['calories']} for k, v in FOODS.items()]
        print(json.dumps(all_foods, ensure_ascii=False, indent=2))
    else:
        parser.print_help()
```

### scripts/health_sync.py

```python
#!/usr/bin/env python3
"""
半饱 - Apple Health 数据接收器

解析从 iPhone Shortcuts 发来的健康数据，存入本地记录。

用法（agent 调用）:
  python3 health_sync.py parse "[半饱数据] 步数：8432 步，活动消耗：312 千卡，体重：83.5 kg"
  python3 health_sync.py today        # 查看今天的运动数据
  python3 health_sync.py history 7    # 最近7天
"""

import json
import re
import argparse
from datetime import datetime, date
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
ACTIVITY_LOG = DATA_DIR / "activity.json"


def load_activity() :
    if ACTIVITY_LOG.exists():
        return json.loads(ACTIVITY_LOG.read_text())
    return {"records": []}


def save_activity(data: dict):
    DATA_DIR.mkdir(exist_ok=True)
    ACTIVITY_LOG.write_text(json.dumps(data, ensure_ascii=False, indent=2))


def parse_health_message(text: str):
    """
    解析 iPhone Shortcuts 发来的消息。
    格式：[半饱数据] 步数：8432 步，活动消耗：312 千卡，体重：83.5 kg
    字段都是可选的，有啥解析啥。
    """
    if "[半饱数据]" not in text:
        return None

    result = {"date": date.today().isoformat(), "source": "apple_health"}

    # 步数
    m = re.search(r"步数[：:]\s*([\d,]+)\s*步", text)
    if m:
        result["steps"] = int(m.group(1).replace(",", ""))

    # 活动消耗（千卡）
    m = re.search(r"活动消耗[：:]\s*([\d.]+)\s*千卡", text)
    if m:
        result["active_calories"] = float(m.group(1))

    # 体重
    m = re.search(r"体重[：:]\s*([\d.]+)\s*kg", text, re.IGNORECASE)
    if m:
        result["weight_kg"] = float(m.group(1))

    # 静息消耗（可选，Shortcuts 可以加）
    m = re.search(r"静息[：:]\s*([\d.]+)\s*千卡", text)
    if m:
        result["resting_calories"] = float(m.group(1))

    # 站立小时（可选）
    m = re.search(r"站立[：:]\s*([\d]+)\s*小时", text)
    if m:
        result["stand_hours"] = int(m.group(1))

    return result if len(result) > 2 else None  # 至少有一个有效字段


def save_record(record: dict) :
    """存入 activity.json，同一天的数据覆盖更新"""
    data = load_activity()
    today = record["date"]

    # 找今天的记录
    existing = next((r for r in data["records"] if r["date"] == today), None)
    if existing:
        existing.update(record)
    else:
        data["records"].append(record)

    # 只保留最近 90 天
    data["records"] = sorted(data["records"], key=lambda r: r["date"])[-90:]
    save_activity(data)

    # 如果有体重，同步到 weight.json
    if "weight_kg" in record:
        _sync_weight(today, record["weight_kg"])

    return record


def _sync_weight(date_str: str, kg: float):
    """同步体重到 weight.json"""
    weight_path = DATA_DIR / "weight.json"
    if weight_path.exists():
        w = json.loads(weight_path.read_text())
    else:
        w = {"records": []}

    existing = next((r for r in w["records"] if r["date"] == date_str), None)
    if existing:
        existing["kg"] = kg
    else:
        w["records"].append({"date": date_str, "kg": kg})

    w["records"] = sorted(w["records"], key=lambda r: r["date"])
    weight_path.write_text(json.dumps(w, ensure_ascii=False, indent=2))


def get_today() :
    data = load_activity()
    today = date.today().isoformat()
    return next((r for r in data["records"] if r["date"] == today), None)


def get_history(days: int = 7) -> list:
    data = load_activity()
    return data["records"][-days:]


def activity_summary(record: dict) -> str:
    """生成给 agent 用的活动摘要（不含数字，用感受描述）"""
    if not record:
        return "今天还没有运动数据"

    steps = record.get("steps", 0)
    calories = record.get("active_calories", 0)

    # 步数感受
    if steps >= 10000:
        step_feel = "走了很多路"
    elif steps >= 6000:
        step_feel = "走动还不少"
    elif steps >= 3000:
        step_feel = "走了一些"
    else:
        step_feel = "今天基本没怎么动"

    # 消耗感受（用食物翻译）
    if calories >= 400:
        cal_feel = "消耗挺多的，大概一顿正餐的量"
    elif calories >= 200:
        cal_feel = "消耗了一些，差不多一碗米饭"
    elif calories >= 100:
        cal_feel = "消耗不多，一个苹果左右"
    else:
        cal_feel = "消耗很少"

    parts = [step_feel]
    if calories:
        parts.append(cal_feel)

    return "，".join(parts)


def cmd_parse(text: str):
    record = parse_health_message(text)
    if not record:
        print(json.dumps({"status": "skip", "reason": "not a health message"}, ensure_ascii=False))
        return

    saved = save_record(record)
    summary = activity_summary(saved)

    print(json.dumps({
        "status": "ok",
        "record": saved,
        "summary": summary,
    }, ensure_ascii=False, indent=2))


def cmd_today():
    record = get_today()
    summary = activity_summary(record)
    print(json.dumps({
        "record": record,
        "summary": summary,
    }, ensure_ascii=False, indent=2))


def cmd_history(days: int):
    records = get_history(days)
    print(json.dumps(records, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description="半饱 Apple Health 数据接收")
    sub = parser.add_subparsers(dest="command")

    parse_p = sub.add_parser("parse", help="解析健康消息")
    parse_p.add_argument("text", help="消息内容")

    sub.add_parser("today", help="今天的运动数据")

    hist_p = sub.add_parser("history", help="历史数据")
    hist_p.add_argument("days", type=int, default=7, nargs="?")

    args = parser.parse_args()

    if args.command == "parse":
        cmd_parse(args.text)
    elif args.command == "today":
        cmd_today()
    elif args.command == "history":
        cmd_history(args.days)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/log.py

```python
#!/usr/bin/env python3
"""
半饱 - 每日饮食记录
"""

import json
import os
import argparse
from datetime import datetime, timedelta

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')

def get_log_path(date_str=None):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not date_str:
        date_str = datetime.now().strftime('%Y-%m-%d')
    return os.path.join(DATA_DIR, f'log-{date_str}.json')

def load_log(date_str=None):
    path = get_log_path(date_str)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'date': date_str or datetime.now().strftime('%Y-%m-%d'), 'meals': []}

def save_log(log, date_str=None):
    path = get_log_path(date_str)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(log, f, ensure_ascii=False, indent=2)

def load_profile():
    path = os.path.join(DATA_DIR, 'profile.json')
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def calc_meal_totals(items):
    """计算一餐的营养总量"""
    totals = {'calories': 0, 'protein_g': 0, 'carbs_g': 0, 'fat_g': 0}
    for item in items:
        totals['calories'] += item.get('calories', 0)
        totals['protein_g'] += item.get('protein_g', 0)
        totals['carbs_g'] += item.get('carbs_g', 0)
        totals['fat_g'] += item.get('fat_g', 0)
    return totals

def calc_day_totals(log):
    """计算全天营养总量"""
    totals = {'calories': 0, 'protein_g': 0, 'carbs_g': 0, 'fat_g': 0, 'meal_count': 0}
    for meal in log.get('meals', []):
        meal_totals = calc_meal_totals(meal.get('items', []))
        totals['calories'] += meal_totals['calories']
        totals['protein_g'] += meal_totals['protein_g']
        totals['carbs_g'] += meal_totals['carbs_g']
        totals['fat_g'] += meal_totals['fat_g']
        totals['meal_count'] += 1
    return totals

def enrich_items_from_db(items):
    """用food_db为每个食材补充营养数据"""
    try:
        from food_db import FOODS
    except ImportError:
        return items
    
    for item in items:
        if item.get('calories'):
            continue  # 已有营养数据，跳过
        name = item.get('name', '')
        amount = item.get('amount_g', 100)
        
        # 在FOODS字典里模糊匹配
        matched_name = None
        matched_data = None
        for food_name, food_data in FOODS.items():
            if food_name in name or name in food_name:
                matched_name = food_name
                matched_data = food_data
                break
            if food_data.get('en', '').lower() in name.lower() and food_data.get('en'):
                matched_name = food_name
                matched_data = food_data
                break
        
        if matched_data:
            ratio = amount / 100.0
            item['calories'] = round(matched_data['calories'] * ratio)
            item['protein_g'] = round(matched_data['protein'] * ratio, 1)
            item['carbs_g'] = round(matched_data['carbs'] * ratio, 1)
            item['fat_g'] = round(matched_data['fat'] * ratio, 1)
            item['matched_food'] = matched_name
    
    return items

def cmd_add(args):
    log = load_log()
    
    items = json.loads(args.items) if args.items else []
    items = enrich_items_from_db(items)
    
    meal = {
        'type': args.meal,
        'time': datetime.now().strftime('%H:%M'),
        'items': items,
        'note': args.note or '',
        'photo': args.photo or '',
    }
    
    meal_totals = calc_meal_totals(items)
    meal['totals'] = meal_totals
    
    log['meals'].append(meal)
    save_log(log)
    
    day_totals = calc_day_totals(log)
    
    result = {
        'status': 'ok',
        'meal': args.meal,
        'meal_calories': meal_totals['calories'],
        'meal_protein': meal_totals['protein_g'],
        'day_so_far': {
            'calories': day_totals['calories'],
            'protein_g': day_totals['protein_g'],
            'carbs_g': day_totals['carbs_g'],
            'fat_g': day_totals['fat_g'],
            'meals': day_totals['meal_count'],
        }
    }
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_today(args):
    log = load_log()
    day_totals = calc_day_totals(log)
    profile = load_profile()
    
    # 简单算tdee
    tdee = None
    if profile.get('weight_kg') and profile.get('height_cm'):
        from profile import calc_expenditure
        exp = calc_expenditure(profile)
        tdee = exp['tdee']
    
    result = {
        'date': log.get('date', datetime.now().strftime('%Y-%m-%d')),
        'meals': [],
        'totals': day_totals,
        'tdee': tdee,
    }
    
    for meal in log.get('meals', []):
        result['meals'].append({
            'type': meal['type'],
            'time': meal.get('time', ''),
            'note': meal.get('note', ''),
            'calories': meal.get('totals', {}).get('calories', 0),
            'protein_g': meal.get('totals', {}).get('protein_g', 0),
        })
    
    if tdee:
        remaining = tdee - day_totals['calories']
        if remaining > 0:
            result['message'] = f'今天还可以吃约{remaining}千卡，不急。'
        elif remaining > -200:
            result['message'] = '今天吃得刚刚好。'
        else:
            result['message'] = '今天吃得丰盛了点，明天清淡点就平衡了，没事。'
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_week(args):
    days = []
    for i in range(7):
        date = (datetime.now() - timedelta(days=6-i)).strftime('%Y-%m-%d')
        log = load_log(date)
        totals = calc_day_totals(log)
        days.append({
            'date': date,
            'calories': totals['calories'],
            'protein_g': totals['protein_g'],
            'meals': totals['meal_count'],
        })
    
    total_cal = sum(d['calories'] for d in days)
    active_days = sum(1 for d in days if d['meals'] > 0)
    avg_cal = round(total_cal / active_days) if active_days > 0 else 0
    
    result = {
        'days': days,
        'summary': {
            'total_calories': total_cal,
            'active_days': active_days,
            'avg_daily_calories': avg_cal,
        }
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_delete(args):
    log = load_log()
    idx = args.index
    if 0 <= idx < len(log.get('meals', [])):
        removed = log['meals'].pop(idx)
        save_log(log)
        print(json.dumps({'status': 'ok', 'removed': removed.get('type', ''), 'note': removed.get('note', '')}, ensure_ascii=False))
    else:
        print(json.dumps({'status': 'error', 'message': f'没有第{idx}条记录'}, ensure_ascii=False))

def get_weight_path():
    os.makedirs(DATA_DIR, exist_ok=True)
    return os.path.join(DATA_DIR, 'weight.json')

def load_weight_log():
    path = get_weight_path()
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'records': []}

def save_weight_log(data):
    path = get_weight_path()
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cmd_weight(args):
    data = load_weight_log()
    today = datetime.now().strftime('%Y-%m-%d')
    
    # 更新或追加
    updated = False
    for r in data['records']:
        if r['date'] == today:
            r['kg'] = args.kg
            updated = True
            break
    if not updated:
        data['records'].append({'date': today, 'kg': args.kg})
    
    data['records'].sort(key=lambda x: x['date'])
    save_weight_log(data)
    
    result = {'status': 'ok', 'date': today, 'kg': args.kg}
    
    # 跟上次比
    if len(data['records']) >= 2:
        prev = data['records'][-2]
        diff = round(args.kg - prev['kg'], 1)
        result['prev_date'] = prev['date']
        result['prev_kg'] = prev['kg']
        result['change'] = diff
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_weight_trend(args):
    data = load_weight_log()
    records = data.get('records', [])
    
    if not records:
        print(json.dumps({'status': 'ok', 'message': '还没有体重记录'}, ensure_ascii=False))
        return
    
    result = {
        'total_records': len(records),
        'first': records[0],
        'latest': records[-1],
        'records': records[-10:],  # 最近10条
    }
    
    if len(records) >= 2:
        result['total_change'] = round(records[-1]['kg'] - records[0]['kg'], 1)
        
        # 最近30天的记录算月均
        thirty_days_ago = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        recent = [r for r in records if r['date'] >= thirty_days_ago]
        if recent:
            result['month_avg'] = round(sum(r['kg'] for r in recent) / len(recent), 1)
    
    # 上次称重距今多少天
    last_date = datetime.strptime(records[-1]['date'], '%Y-%m-%d')
    days_since = (datetime.now() - last_date).days
    result['days_since_last'] = days_since
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='半饱 - 饮食记录')
    sub = parser.add_subparsers(dest='cmd')
    
    # add
    p_add = sub.add_parser('add')
    p_add.add_argument('--meal', type=str, required=True, choices=['breakfast', 'lunch', 'dinner', 'snack'], help='餐次')
    p_add.add_argument('--items', type=str, required=True, help='食材JSON数组')
    p_add.add_argument('--photo', type=str, default='')
    p_add.add_argument('--note', type=str, default='')
    
    # today
    sub.add_parser('today')
    
    # week
    sub.add_parser('week')
    
    # delete
    p_del = sub.add_parser('delete')
    p_del.add_argument('--index', type=int, required=True, help='删除第几条(从0开始)')
    
    # weight
    p_weight = sub.add_parser('weight')
    p_weight.add_argument('--kg', type=float, required=True, help='体重(kg)')
    
    # weight-trend
    sub.add_parser('weight-trend')
    
    args = parser.parse_args()
    
    if args.cmd == 'add':
        cmd_add(args)
    elif args.cmd == 'today':
        cmd_today(args)
    elif args.cmd == 'week':
        cmd_week(args)
    elif args.cmd == 'delete':
        cmd_delete(args)
    elif args.cmd == 'weight':
        cmd_weight(args)
    elif args.cmd == 'weight-trend':
        cmd_weight_trend(args)
    else:
        parser.print_help()
```

### scripts/profile.py

```python
#!/usr/bin/env python3
"""
半饱 - 用户档案管理
"""

import json
import os
import argparse
import math
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')

def get_profile_path():
    os.makedirs(DATA_DIR, exist_ok=True)
    return os.path.join(DATA_DIR, 'profile.json')

def load_profile():
    path = get_profile_path()
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_profile(profile):
    path = get_profile_path()
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(profile, f, ensure_ascii=False, indent=2)

def calc_bmr(height_cm, weight_kg, age, gender='female'):
    """Mifflin-St Jeor公式"""
    if gender == 'male':
        return 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        return 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

def calc_expenditure(profile):
    """每日总消耗 = BMR × 活动系数 + 脑力加成"""
    height = profile.get('height_cm', 165)
    weight = profile.get('weight_kg', 58)
    age = profile.get('age', 30)
    gender = profile.get('gender', 'female')
    
    bmr = calc_bmr(height, weight, age, gender)
    
    # 体力活动系数
    work_style = profile.get('work_style', '久坐')
    activity_map = {
        '久坐': 1.2,
        '偶尔走动': 1.35,
        '经常跑动': 1.5,
    }
    activity_factor = activity_map.get(work_style, 1.2)
    
    # 脑力加成
    brain_load = profile.get('brain_load', '日常')
    brain_map = {
        '日常': 0,
        '中度': 100,
        '高强度': 250,
    }
    brain_bonus = brain_map.get(brain_load, 0)
    
    tdee = bmr * activity_factor + brain_bonus
    
    return {
        'bmr': round(bmr),
        'activity_factor': activity_factor,
        'brain_bonus': brain_bonus,
        'tdee': round(tdee),
        'work_style': work_style,
        'brain_load': brain_load,
    }

def cmd_init(args):
    profile = load_profile()
    profile['height_cm'] = args.height
    profile['weight_kg'] = args.weight
    profile['goal'] = args.goal
    profile['gender'] = getattr(args, 'gender', 'female')
    profile['age'] = getattr(args, 'age', 30)
    profile['created_at'] = datetime.now().isoformat()
    profile['updated_at'] = datetime.now().isoformat()
    save_profile(profile)
    
    exp = calc_expenditure(profile)
    
    result = {
        'status': 'ok',
        'goal': args.goal,
        'estimated_tdee': exp['tdee'],
        'bmr': exp['bmr'],
        'message': f'档案建好了。你每天大约消耗{exp["tdee"]}千卡，基础代谢{exp["bmr"]}千卡。',
        'next_step': '可以开始记录饮食了，拍张照就行。'
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_update(args):
    profile = load_profile()
    if not profile:
        print(json.dumps({'status': 'error', 'message': '还没有档案，先用 init 创建'}, ensure_ascii=False))
        return
    
    if args.work_style:
        profile['work_style'] = args.work_style
    if args.brain_load:
        profile['brain_load'] = args.brain_load
    if args.eat_habit:
        profile['eat_habit'] = args.eat_habit
    if args.weight:
        profile['weight_kg'] = args.weight
    if args.age:
        profile['age'] = args.age
    if args.gender:
        profile['gender'] = args.gender
    
    profile['updated_at'] = datetime.now().isoformat()
    save_profile(profile)
    
    exp = calc_expenditure(profile)
    result = {
        'status': 'ok',
        'estimated_tdee': exp['tdee'],
        'message': f'已更新。每日消耗约{exp["tdee"]}千卡（基础代谢{exp["bmr"]} + 活动 + 脑力{exp["brain_bonus"]}）。'
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_expenditure(args):
    profile = load_profile()
    if not profile:
        print(json.dumps({'status': 'error', 'message': '还没有档案'}, ensure_ascii=False))
        return
    
    exp = calc_expenditure(profile)
    
    result = {
        'bmr': exp['bmr'],
        'work_style': exp['work_style'],
        'activity_factor': exp['activity_factor'],
        'brain_load': exp['brain_load'],
        'brain_bonus': exp['brain_bonus'],
        'tdee': exp['tdee'],
        'breakdown': f'基础代谢{exp["bmr"]} × 活动{exp["activity_factor"]} + 脑力{exp["brain_bonus"]} = {exp["tdee"]}千卡/天'
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))

def cmd_show(args):
    profile = load_profile()
    if not profile:
        print(json.dumps({'status': 'error', 'message': '还没有档案'}, ensure_ascii=False))
        return
    print(json.dumps(profile, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='半饱 - 用户档案')
    sub = parser.add_subparsers(dest='cmd')
    
    # init
    p_init = sub.add_parser('init')
    p_init.add_argument('--height', type=float, required=True, help='身高(cm)')
    p_init.add_argument('--weight', type=float, required=True, help='体重(kg)')
    p_init.add_argument('--goal', type=str, default='想瘦一点', help='目标')
    p_init.add_argument('--gender', type=str, default='female', help='性别 male/female')
    p_init.add_argument('--age', type=int, default=30, help='年龄')
    
    # update
    p_update = sub.add_parser('update')
    p_update.add_argument('--work-style', type=str, dest='work_style')
    p_update.add_argument('--brain-load', type=str, dest='brain_load')
    p_update.add_argument('--eat-habit', type=str, dest='eat_habit')
    p_update.add_argument('--weight', type=float)
    p_update.add_argument('--age', type=int)
    p_update.add_argument('--gender', type=str)
    
    # expenditure
    sub.add_parser('expenditure')
    
    # show
    sub.add_parser('show')
    
    args = parser.parse_args()
    
    if args.cmd == 'init':
        cmd_init(args)
    elif args.cmd == 'update':
        cmd_update(args)
    elif args.cmd == 'expenditure':
        cmd_expenditure(args)
    elif args.cmd == 'show':
        cmd_show(args)
    else:
        parser.print_help()
```

