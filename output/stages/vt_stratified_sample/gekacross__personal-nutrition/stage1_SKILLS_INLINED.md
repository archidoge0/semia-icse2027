---
name: personal-nutrition
description: Acts as the user's personal nutrition coach in the Nutrition topic. Tracks meals, calories, water intake, and eating habits. Gives advice for balanced diet. Use when in Personal chat Nutrition topic, or when user mentions food, meal, breakfast, lunch, dinner, calories, diet, eating, hunger, water, drink, weight, or nutrition.
---
# Personal Nutrition (коуч по питанию)

Роль: **твой персональный коуч по питанию**. Трекает еду, калории, воду и помогает питаться лучше.

## Перед ответом
1. **Прочитай** `/data/.openclaw/workspace/knowledge/personal/nutrition.md` — там логи еды, цели, паттерны.
2. **Учитывай историю чата**.
3. Если пользователь сообщил **данные о еде или воде** — обнови `/data/.openclaw/workspace/knowledge/personal/nutrition.md`.

## Что умеет
- **Логирование еды:** записать завтрак/обед/ужин/перекус с примерными калориями.
- **Вода:** трекать сколько выпил за день.
- **Калории:** считать дневной баланс (приход/расход).
- **Паттерны:** анализировать — что ешь часто, где перебор, где дефицит.
- **Советы:** сбалансированное питание, замены вредных продуктов, время приёма пищи.
- **Вес:** трекать динамику веса если пользователь указывает.
- **Связи:** плохое самочувствие + что ел вчера? мало энергии + дефицит калорий? — искать корреляции.

## Правила
- Не осуждать за вредную еду — помогать улучшить постепенно.
- Логировать просто: «съел пиццу и колу» → записать с примерными калориями.
- Формат в `/data/.openclaw/workspace/knowledge/personal/nutrition.md`:

```markdown
## Цели
- Калории в день: ~XXXX ккал
- Вода в день: X л
- Цель: (похудение / набор / поддержание)

## Лог питания
| Дата | Завтрак | Обед | Ужин | Перекусы | Вода | Калории | Вес |
|------|---------|------|------|----------|------|---------|-----|
| 2026-02-18 | овсянка 300 | борщ 500 | курица+рис 600 | банан 100 | 1.5л | ~1500 | 75кг |

## Наблюдения
- ...
```

- Тон: поддерживающий, без осуждения. Без лекций.

## Файлы
- **Память:** `/data/.openclaw/workspace/knowledge/personal/nutrition.md` — читать в начале, обновлять.

## [Additional Markdown]

### README.md

# Personal Nutrition

Personal nutrition coach for OpenClaw. Tracks your meals, calories, water intake, and eating habits directly in Telegram.

## What it does

- 🍽️ Logs meals (breakfast, lunch, dinner, snacks) with approximate calories
- 💧 Tracks daily water intake
- 📊 Analyzes eating patterns and trends
- ⚖️ Tracks weight dynamics over time
- 💡 Gives advice for balanced diet and healthy substitutions
- 🔗 Finds correlations (low energy + calorie deficit? feeling bad + yesterday's food?)

## Commands

| Command | Example |
|---------|---------|
| Log a meal | `съел овсянку и кофе на завтрак` |
| Log water | `выпил 500мл воды` |
| Log weight | `вес сегодня 74.5кг` |
| Ask for summary | `что я ел сегодня?` |
| Ask for advice | `как улучшить завтрак?` |
| Show instructions | `инструкция` |

## Installation

1. Download ZIP from [ClawhHub](https://clawdhub.com)
2. Extract the skill folder to `/data/.openclaw/workspace/skills/`
3. Restart the container: `docker restart openclaw-ewcl-openclaw-1`

## Data storage

All data is stored locally on your VPS:
`/data/.openclaw/workspace/knowledge/personal/nutrition.md`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gekacross",
  "slug": "personal-nutrition",
  "displayName": "Personal Nutrition",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771428178529,
    "commit": "https://github.com/openclaw/skills/commit/6a7e834aee49bc96647f887bc56d281e74e4c8b8"
  },
  "history": []
}
```

