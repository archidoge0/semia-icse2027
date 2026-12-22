---
name: yandex-tracker-cli
description: CLI for Yandex Tracker (bash + curl). Queues, issues, comments, worklogs, attachments, YQL.
homepage: https://github.com/bkamuz/yandex-tracker-cli
metadata:
  clawdbot:
    emoji: "📋"
    requires:
      env: ["TOKEN", "ORG_ID"]
      bins: ["curl", "jq"]
    primaryEnv: "TOKEN"
    files: ["yandex-tracker.sh"]
  openclaw:
    requires:
      env: ["TOKEN", "ORG_ID"]
      bins: ["curl", "jq"]
    primaryEnv: "TOKEN"
---

# Yandex Tracker CLI Skill

Простой CLI для Yandex Tracker на чистом bash + curl. Работает напрямую через API с правильными заголовками (`X-Org-Id`). Не требует внешних зависимостей кроме `curl` и `jq`.

## Установка

1. Скопируйте скрипт в директорию в PATH:
```bash
mkdir -p ~/bin
cp yandex-tracker.sh ~/bin/yandex-tracker
chmod +x ~/bin/yandex-tracker
```

Или создайте симлинк:
```bash
ln -s /path/to/skill/yandex-tracker.sh ~/bin/yandex-tracker
```

2. **Предоставьте credentials**: нужны TOKEN и ORG_ID — либо через переменные окружения, либо через конфигурационный файл (достаточно одного способа). Скрипт обращается к файлу только если TOKEN/ORG_ID не заданы в окружении.

**Вариант A — через переменные окружения (рекомендуется):**
```bash
export TOKEN='y0__...'      # OAuth токен (Tracker UI → Settings → Applications → OAuth)
export ORG_ID='1234...'     # Org ID (DevTools → Network → X-Org-Id)
```
Эти переменные можно добавить в `~/.bashrc` или `~/.profile`.

**Вариант B — через конфигурационный файл:**
Создайте `~/.yandex-tracker-env` (скрипт использует его только если TOKEN/ORG_ID не заданы в окружении). Формат — строки `KEY=value` (комментарии с `#` игнорируются). Файл **читается как текст** (парсятся только TOKEN и ORG_ID), без выполнения кода:
```bash
TOKEN='y0__...'
ORG_ID='1234...'
```
Предпочтительно задавать учётные данные переменными окружения. Если используете файл — установите права `chmod 600 ~/.yandex-tracker-env`.

3. Убедитесь, что `jq` установлен:
```bash
sudo apt install jq   # Ubuntu/Debian
# или
brew install jq       # macOS
```

## Использование

### Основные команды

| Команда | Описание |
|---------|----------|
| `queues` | Список всех очередей (формат: `key<TAB>name`) |
| `queue-get <key>` | Детали очереди (JSON) |
| `queue-fields <key>` | Все поля очереди (включая локальные) |
| `issue-get <issue-id>` | Получить задачу (формат: `BIMLAB-123`) |
| `issue-create <queue> <summary>` | Создать задачу. Доп. поля через stdin (JSON) |
| `issue-update <issue-id>` | Обновить задачу (JSON через stdin) |
| `issue-delete <issue-id>` | Удалить задачу |
| `issue-comment <issue-id> <text>` | Добавить комментарий |
| `issue-comment-edit <issue-id> <comment-id> <new-text>` | Редактировать комментарий |
| `issue-comment-delete <issue-id> <comment-id>` | Удалить комментарий |
| `issue-transitions <issue-id>` | Список доступных переходов статсусы (GET) |
| `issue-transition <issue-id> <transition-id>` | Выполнить переход статуса (POST, V3 endpoint) |
| `issue-close <issue-id> <resolution>` | Закрыть задачу (устарел, может не работать; лучше использовать `issue-transition` с переходом `close`) |
| `issue-worklog <issue-id> <duration> [comment]` | Добавить worklog (duration: `PT1H30M`) |
| `issue-attachments <issue-id>` | Список вложений задачи (JSON) |
| `attachment-download <issue-id> <fileId> [output]` | Скачать файл. Если output не указано — stdout |
| `attachment-upload <issue-id> <filepath> [comment]` | Загрузить файл в задачу. Опциональный комментарий |
| `issues-search` | Поиск задач через YQL. Запрос JSON через stdin, например: `{"query":"Queue = BIMLAB AND Status = Open","limit":50}` |
| `projects-list` | Список всех проектов (JSON) |
| `project-get <project-id>` | Детали проекта |
| `project-issues <project-id>` | Список задач проекта |
| `sprints-list` | Список спринтов (Agile) |
| `sprint-get <sprint-id>` | Детали спринта |
| `sprint-issues <sprint-id>` | Задачи в спринте |
| `users-list` | Список всех пользователей (справочник) |
| `statuses-list` | Список всех статусов задач |
| `resolutions-list` | Список разрешений для закрытия задач |
| `issue-types-list` | Список типов задач (bug, task, improvement) |
| `issue-checklist <issue-id>` | Список пунктов чеклиста задачи |
| `checklist-add <issue-id> <text>` | Добавить пункт в чеклист |
| `checklist-complete <issue-id> <item-id>` | Отметить пункт как выполненный |
| `checklist-delete <issue-id> <item-id>` | Удалить пункт чеклиста |

### Примеры

```bash
# Список очередей
yandex-tracker queues

# Создать задачу с дополнительными полями
echo '{"priority":"critical","description":"Подробности"}' | yandex-tracker issue-create BIMLAB "Новая задача"

# Добавить комментарий
yandex-tracker issue-comment BIMLAB-266 "Работаю над этим"

# Добавить spent time
yandex-tracker issue-worklog BIMLAB-266 PT2H "Исследование"

# Получить возможные переходы (список)
yandex-tracker issue-transitions BIMLAB-266 | jq .

# Выполнить переход (например, «Решить»)
yandex-tracker issue-transition BIMLAB-266 resolve

# Закрыть задачу (устарел, лучше использовать transition close)
yandex-tracker issue-transition BIMLAB-266 close

# Обновить задачу (очередь, исполнитель, проект — id проекта из projects-list)
echo '{"queue":"RAZRABOTKA"}' | yandex-tracker issue-update BIMLAB-266 # пример
echo '{"assignee":"<uid>","project":123}' | yandex-tracker issue-update BIMLAB-280

# Поиск задач через YQL
echo '{"query":"Queue = BIMLAB AND Status = Open","limit":20}' | yandex-tracker issues-search | jq .

# Список проектов
yandex-tracker projects-list | jq .

# Задачи проекта
yandex-tracker project-issues 104 | jq .

# Вложения (Attachments)
# Список вложений
yandex-tracker issue-attachments BIMLAB-266 | jq .
# Скачать файл (fileId из списка вложений) в указанный путь
yandex-tracker attachment-download BIMLAB-266 abc123 /tmp/downloaded.pdf
# Загрузить файл в задачу (с комментарием)
yandex-tracker attachment-upload BIMLAB-266 /path/to/file.pdf "Служебная записка"

# Чеклист (Checklist) — API v3 (checklistItems)
# Просмотреть чеклист задачи (id пунктов — строки, например "5fde5f0a1aee261d********")
yandex-tracker issue-checklist BIMLAB-279 | jq .
# Добавить пункт
yandex-tracker checklist-add BIMLAB-279 "Подготовить презентацию"
# Отметить пункт как выполненный (item-id из вывода issue-checklist)
yandex-tracker checklist-complete BIMLAB-279 "5fde5f0a1aee261d********"
# Удалить пункт
yandex-tracker checklist-delete BIMLAB-279 "5fde5f0a1aee261d********"

# Спринты (Agile)
yandex-tracker sprints-list | jq .
yandex-tracker sprint-issues 42 | jq .

# Справочники
yandex-tracker users-list | jq .
yandex-tracker statuses-list | jq .
yandex-tracker resolutions-list | jq .
yandex-tracker issue-types-list | jq .

# Редактирование и удаление комментариев
yandex-tracker issue-comment-edit BIMLAB-266 12345 "Обновлённый текст"
yandex-tracker issue-comment-delete BIMLAB-266 12345

# Переходы статусов
# Посмотреть список доступных переходов
yandex-tracker issue-transitions BIMLAB-266 | jq .
# Выполнить переход (например, «Решить» или «Закрыть»)
yandex-tracker issue-transition BIMLAB-266 resolve
yandex-tracker issue-transition BIMLAB-266 close
```

## Примечания

- **Org-ID (Яндекс 360):** Найдите в DevTools Tracker → Network → любой запрос → заголовок `X-Org-ID`. Используется заголовок `X-Org-ID` (обратите внимание на заглавные "ID").
- **Cloud Org-ID (Yandex Cloud):** Используйте заголовок `X-Cloud-Org-ID`. В зависимости от типа организации используйте соответствующий заголовок.
- **Переходы статусов (transitions):**
  - `issue-transitions <issue-id>` — GET-запрос к V2 endpoint `/v2/issues/{id}/transitions` (возвращает список доступных переходов).
  - `issue-transition <issue-id> <transition-id>` — POST-запрос к V3 endpoint `/v3/issues/{id}/transitions/{transition}/_execute` для выполнения перехода. Требует заголовка `X-Org-ID` или `X-Cloud-Org-ID`.
- **Закрытие задач:** Команда `issue-close` устарела и может возвращать 405 в новых конфигурациях. Для закрытия используйте `issue-transition <id> close`.
- Токен можно получить в Tracker UI: Settings → Applications → OAuth → Generate new token.
- Все команды выводят JSON через `jq` для удобной дальнейшей обработки.

## Security (attachments)

Команды `attachment-download` и `attachment-upload` допускают только пути внутри разрешённой директории. Это снижает риск чтения или записи произвольных файлов при использовании CLI (в т.ч. агентом).

- **Первый запуск:** при первом вызове `attachment-download` или `attachment-upload` (если не задано `YANDEX_TRACKER_ATTACHMENTS_DIR`) скрипт в интерактивном режиме спросит: использовать папку по умолчанию `~/Downloads/YandexTrackerCLI` или ввести свой путь. Выбор сохраняется в `~/.yandex-tracker-attachments-dir` и больше не запрашивается.
- **YANDEX_TRACKER_ATTACHMENTS_DIR** — опциональная переменная окружения: базовая директория для вложений. Если задана — используется она (запрос при первом запуске не показывается). Если не задана и нет сохранённого выбора — при первом запуске запрос, иначе используется текущая директория (например, при неинтерактивном запуске).

**Когда навык используется AI-агентом:**

- Не предлагать и не выполнять `attachment-download` с путём вывода вне разрешённой директории; не использовать чувствительные пути (например `~/.ssh`, `~/.env`, `~/.yandex-tracker-env`, `/etc`, другие конфиги и секреты).
- Не предлагать и не выполнять `attachment-upload` с файлом вне разрешённой директории; не загружать файлы из чувствительных расположений (тот же список).
- Если пользователь просит скачать вложение в чувствительный путь или приложить файл из такого пути — отказать и кратко объяснить ограничение.

**Проект по неполному имени (назначить задачу в проект):**

Когда пользователь просит добавить задачу в проект, но указывает не полное имя (например «Common», «проект Common», «Менеджер»):

1. Получить список проектов: `yandex-tracker projects-list` (или `project-get` по известному id).
2. Найти совпадения по словам: отфильтровать проекты, у которых в названии (`name`), ключе (`key`) или отображаемом имени (`display`, если есть) встречаются введённые пользователем слова (желательно без учёта регистра).
3. Если найден ровно один проект — показать пользователю: «Добавить задачу в проект «<название>» (id: <id>)?» и при согласии выполнить обновление с этим проектом.
4. Если найдено несколько — перечислить их (название и id) и уточнить: «Какой из этих проектов имеется в виду?»
5. Если ничего не найдено — сообщить об этом и предложить вызвать `projects-list` и выбрать вручную.
6. Для обновления задачи использовать `issue-update`: в API v2 в теле PATCH передаётся **числовой идентификатор проекта** в поле `project`: `echo '{"project":<id>}' | yandex-tracker issue-update <issue-id>`. Использовать значение `id` из ответа списка/детали проекта (в v2 это shortId/числовой id).

## Структура

```
skills/yandex-tracker-cli/
├── yandex-tracker        # Исполняемый скрипт
├── SKILL.md              # Эта документация
├── ~/.yandex-tracker-env # (опционально, не в репо) Конфиг с TOKEN и ORG_ID
└── ~/.yandex-tracker-attachments-dir # (опционально) Сохранённая папка для вложений после первого запроса
```

## Limitations

- Нет пагинации (т. первые 100 элементов)
- Нет продвинутого поиска (`issues_find` можно добавить)
- Простая валидация аргументов

## License

MIT

## [Additional Markdown]

### README.md

# Yandex Tracker CLI

Консольный клиент для [Яндекс Трекер](https://tracker.yandex.ru/) — работа с очередями, задачами, комментариями, спринтами и чек-листами через API.

## Требования

- **bash** (с поддержкой `BASH_REMATCH`)
- **curl**
- **jq**

## Установка

0. Простейший способ:
   попросить openclaw бота установить yandex-tracker-cli скилл
   или дать ссылку https://clawhub.ai/bkamuz/yandex-tracker-cli

или

1. Скачайте скрипт и сделайте его исполняемым:

   ```bash
   chmod +x yandex-tracker.sh
   ```

2. При желании переименуйте или создайте симлинк для удобства:

   ```bash
   ln -s yandex-tracker.sh yandex-tracker
   ```

## Настройка

Нужны **OAuth-токен** и **Org ID** (идентификатор организации).

- **TOKEN** — получить в Трекере: Настройки → Приложения → OAuth.
- **ORG_ID** — можно посмотреть в DevTools браузера (вкладка Network) в заголовке `X-Org-Id`.

Задать можно двумя способами (приоритет у переменных окружения):

1. **Переменные окружения:**

   ```bash
   export TOKEN="y0_..."
   export ORG_ID="1234567"
   ```

2. **Файл конфигурации** `~/.yandex-tracker-env` (используется, если `TOKEN` и `ORG_ID` не заданы в окружении):

   ```
   TOKEN=y0_...
   ORG_ID=1234567
   ```

   Из файла читаются только строки `TOKEN=...` и `ORG_ID=...` (без выполнения кода).

## Использование

```text
./yandex-tracker.sh <команда> [аргументы]
```

### Очереди

| Команда | Описание |
|--------|----------|
| `queues` | Список очередей |
| `queue-get <key>` | Информация об очереди |
| `queue-fields <key>` | Поля очереди |

### Задачи (issues)

| Команда | Описание |
|--------|----------|
| `issue-get <id>` | Получить задачу |
| `issue-create <queue> <summary>` | Создать задачу (доп. JSON через stdin) |
| `issue-update <id>` | Обновить задачу (JSON через stdin) |
| `issue-delete <id>` | Удалить задачу |
| `issue-transitions <id>` | Доступные переходы по статусам |
| `issue-close <id> <resolution>` | Закрыть задачу с резолюцией |
| `issue-worklog <id> <duration> [comment]` | Добавить учёт времени |
| `issues-search` | Поиск по YQL (JSON с `query`, `limit` через stdin) |

### Комментарии

| Команда | Описание |
|--------|----------|
| `issue-comment <id> <text>` | Добавить комментарий |
| `issue-comment-edit <id> <comment-id> <new-text>` | Редактировать комментарий |
| `issue-comment-delete <id> <comment-id>` | Удалить комментарий |

### Вложения

| Команда | Описание |
|--------|----------|
| `issue-attachments <id>` | Список вложений задачи |
| `attachment-download <issue-id> <fileId> [output]` | Скачать вложение |
| `attachment-upload <issue-id> <filepath> [comment]` | Загрузить файл в задачу |

Пути для скачивания и загрузки вложений ограничены текущей директорией (или `YANDEX_TRACKER_ATTACHMENTS_DIR`); подробнее см. SKILL.md (раздел Security) и опцию отключения проверки.

### Проекты и спринты

| Команда | Описание |
|--------|----------|
| `projects-list` | Список проектов |
| `project-get <id>` | Информация о проекте |
| `project-issues <id>` | Задачи проекта |
| `sprints-list` | Список спринтов |
| `sprint-get <id>` | Информация о спринте |
| `sprint-issues <id>` | Задачи спринта |

### Справочники

| Команда | Описание |
|--------|----------|
| `users-list` | Пользователи |
| `statuses-list` | Статусы |
| `resolutions-list` | Резолюции |
| `issue-types-list` | Типы задач |

### Чек-лист (API v3)

| Команда | Описание |
|--------|----------|
| `issue-checklist <id>` | Элементы чек-листа |
| `checklist-add <issue-id> <text>` | Добавить пункт |
| `checklist-complete <issue-id> <item-id>` | Отметить выполненным |
| `checklist-delete <issue-id> <item-id>` | Удалить пункт |

## Примеры

Список очередей:

```bash
./yandex-tracker.sh queues
```

Создать задачу:

```bash
./yandex-tracker.sh issue-create MYQUEUE "Краткое описание"
```

Создать задачу с дополнительными полями (JSON через stdin):

```bash
echo '{"description":"Подробное описание"}' | ./yandex-tracker.sh issue-create MYQUEUE "Заголовок"
```

Поиск задач по YQL:

```bash
echo '{"query":"Queue = MYQUEUE AND Status = Open","limit":10}' | ./yandex-tracker.sh issues-search
```

Добавить комментарий:

```bash
./yandex-tracker.sh issue-comment MYQUEUE-123 "Текст комментария"
```

## Лицензия

См. репозиторий проекта.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bkamuz",
  "slug": "yandex-tracker-cli",
  "displayName": "Yandex Tracker CLI",
  "latest": {
    "version": "1.2.7",
    "publishedAt": 1771609720792,
    "commit": "https://github.com/openclaw/skills/commit/39499d2b0316fe69e3ef1d8fbdcf35a4a1708919"
  },
  "history": [
    {
      "version": "1.2.5",
      "publishedAt": 1771409163775,
      "commit": "https://github.com/openclaw/skills/commit/e54c4f0553d26f5ea910e370869a108ea95d4a95"
    },
    {
      "version": "1.2.4",
      "publishedAt": 1771400458877,
      "commit": "https://github.com/openclaw/skills/commit/b5fc049b20525ab609285e9c3fcb72458bf3e2ae"
    },
    {
      "version": "1.1.6",
      "publishedAt": 1771327901879,
      "commit": "https://github.com/openclaw/skills/commit/9d5779418e05659ad647a17316a7be15584ec9e8"
    },
    {
      "version": "1.1.5",
      "publishedAt": 1771325953464,
      "commit": "https://github.com/openclaw/skills/commit/9faaec7e5307380b5c32dbe439dc7116fcdb4243"
    },
    {
      "version": "1.1.4",
      "publishedAt": 1771325512966,
      "commit": "https://github.com/openclaw/skills/commit/09b9c580bc01489c82b3c017be0753dc83d4402b"
    },
    {
      "version": "1.0.12",
      "publishedAt": 1771323112301,
      "commit": "https://github.com/openclaw/skills/commit/19fd6a72d457e9daf7ae5c18116342b6da534dc5"
    },
    {
      "version": "1.0.8",
      "publishedAt": 1771322205989,
      "commit": "https://github.com/openclaw/skills/commit/d238ba21d3bc825e767c83c865060b7118fdca70"
    },
    {
      "version": "1.0.7",
      "publishedAt": 1771322080120,
      "commit": "https://github.com/openclaw/skills/commit/7ed1146f7795ee47a52e2e42e4bbe5e350c5841b"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771320488173,
      "commit": "https://github.com/openclaw/skills/commit/282ee294b87e8e13603cf0667890f075663645c7"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771318256328,
      "commit": "https://github.com/openclaw/skills/commit/c1c5a91a2128c0938f1e99af5eae5228fd3ed919"
    }
  ]
}
```

### version.txt

```text
1.2.7
```

### yandex-tracker.sh

```shell
#!/usr/bin/env bash
set -e -o pipefail

# Yandex Tracker CLI
# Используйте: yandex-tracker <command> [args]
# Файл: yandex-tracker.sh (можно скопировать/переименовать в yandex-tracker)

# Приоритет 1: переменные окружения TOKEN и ORG_ID
# Приоритет 2: файл ~/.yandex-tracker-env (читается как key=value, без выполнения кода)

if [[ -z "${TOKEN}" || -z "${ORG_ID}" ]]; then
  CONFIG="${HOME}/.yandex-tracker-env"
  if [[ ! -f "$CONFIG" ]]; then
    echo "Error: Neither TOKEN/ORG_ID env vars nor config file $CONFIG found" >&2
    exit 1
  fi
  # Safe parse: only TOKEN and ORG_ID are read from KEY=value lines (no shell execution)
  while IFS= read -r line || [[ -n "$line" ]]; do
    line="${line%%#*}"
    line="${line#"${line%%[![:space:]]*}"}"
    line="${line%"${line##*[![:space:]]}"}"
    [[ -z "$line" ]] && continue
    if [[ "$line" =~ ^(TOKEN|ORG_ID)=(.+)$ ]]; then
      key="${BASH_REMATCH[1]}"
      value="${BASH_REMATCH[2]}"
      if [[ "$value" =~ ^\'(.*)\'$ ]]; then value="${BASH_REMATCH[1]}"; fi
      if [[ "$value" =~ ^\"(.*)\"$ ]]; then value="${BASH_REMATCH[1]}"; fi
      export "$key=$value"
    fi
  done < "$CONFIG"
fi

# Проверка, что TOKEN и ORG_ID определены
if [[ -z "$TOKEN" || -z "$ORG_ID" ]]; then
  echo "Error: TOKEN and ORG_ID must be set (via env or ~/.yandex-tracker-env)" >&2
  exit 1
fi

BASE="https://api.tracker.yandex.net/v2"
BASE_V3="https://api.tracker.yandex.net/v3"
AUTH="Authorization: OAuth $TOKEN"
ORG="X-Org-Id: $ORG_ID"

# ---- First-run: ask user for attachments directory (only when interactive and not yet set) ----
PREF_FILE="${HOME}/.yandex-tracker-attachments-dir"
DEFAULT_ATTACHMENTS_DIR="${HOME}/Downloads/YandexTrackerCLI"

ensure_attachment_dir_configured() {
  [[ -n "${YANDEX_TRACKER_ATTACHMENTS_DIR}" ]] && return 0
  if [[ -f "$PREF_FILE" && -r "$PREF_FILE" ]]; then
    read -r YANDEX_TRACKER_ATTACHMENTS_DIR < "$PREF_FILE" || true
    [[ -n "$YANDEX_TRACKER_ATTACHMENTS_DIR" ]] && export YANDEX_TRACKER_ATTACHMENTS_DIR
    return 0
  fi
  if [[ ! -t 0 ]]; then
    return 0
  fi
  echo "First run: choose folder for attachments (download/upload)."
  echo "  1) Default: $DEFAULT_ATTACHMENTS_DIR"
  echo "  2) Enter your own path"
  printf "Use default? [Y/n]: "
  read -r reply
  reply="${reply#"${reply%%[![:space:]]*}"}"
  reply="${reply%"${reply##*[![:space:]]}"}"
  if [[ -z "$reply" || "$reply" == [Yy]* ]]; then
    YANDEX_TRACKER_ATTACHMENTS_DIR="$DEFAULT_ATTACHMENTS_DIR"
  else
    printf "Enter path: "
    read -r YANDEX_TRACKER_ATTACHMENTS_DIR
    YANDEX_TRACKER_ATTACHMENTS_DIR="${YANDEX_TRACKER_ATTACHMENTS_DIR#"${YANDEX_TRACKER_ATTACHMENTS_DIR%%[![:space:]]*}"}"
    YANDEX_TRACKER_ATTACHMENTS_DIR="${YANDEX_TRACKER_ATTACHMENTS_DIR%"${YANDEX_TRACKER_ATTACHMENTS_DIR##*[![:space:]]}"}"
    if [[ -z "$YANDEX_TRACKER_ATTACHMENTS_DIR" ]]; then
      YANDEX_TRACKER_ATTACHMENTS_DIR="$DEFAULT_ATTACHMENTS_DIR"
    fi
  fi
  [[ "$YANDEX_TRACKER_ATTACHMENTS_DIR" == ~* ]] && YANDEX_TRACKER_ATTACHMENTS_DIR="${HOME}${YANDEX_TRACKER_ATTACHMENTS_DIR:1}"
  mkdir -p "$YANDEX_TRACKER_ATTACHMENTS_DIR"
  printf '%s\n' "$YANDEX_TRACKER_ATTACHMENTS_DIR" > "$PREF_FILE"
  export YANDEX_TRACKER_ATTACHMENTS_DIR
}

# ---- Attachment path security: resolve to absolute and check under allowed base ----
_resolve_absolute() {
  local path="$1"
  [[ -z "$path" ]] && return 1
  [[ "$path" == ~* ]] && path="${HOME}${path:1}"
  if [[ "$path" != /* ]]; then
    [[ -z "$PWD" ]] && return 1
    path="$PWD/$path"
  fi
  local result="/"
  local part
  while [[ -n "$path" ]]; do
    path="${path#/}"
    part="${path%%/*}"
    path="${path#$part}"
    path="${path#/}"
    [[ -z "$part" || "$part" == . ]] && continue
    if [[ "$part" == .. ]]; then
      result=$(dirname "$result")
      continue
    fi
    result="${result%/}/$part"
  done
  [[ -z "$result" ]] && result="/"
  echo "$result"
}

_get_attachment_base() {
  if [[ -n "${YANDEX_TRACKER_ATTACHMENTS_DIR}" ]]; then
    local expanded="${YANDEX_TRACKER_ATTACHMENTS_DIR}"
    [[ "$expanded" == ~* ]] && expanded="${HOME}${expanded:1}"
    if [[ "$expanded" != /* ]]; then
      expanded="$PWD/$expanded"
    fi
    _resolve_absolute "$expanded"
  else
    _resolve_absolute "$PWD"
  fi
}


_path_under_base() {
  local resolved="$1"
  local base="$2"
  [[ -z "$resolved" || -z "$base" ]] && return 1
  [[ "$resolved" == "$base" ]] && return 0
  [[ "$resolved" == "$base/"* ]] && return 0
  return 1
}

_ensure_attachment_path_allowed() {
  local kind="$1"  # "download" or "upload"
  local path="$2"
  local resolved
  resolved=$(_resolve_absolute "$path") || { echo "Error: invalid path: $path" >&2; return 1; }
  local base
  base=$(_get_attachment_base) || { echo "Error: could not determine allowed attachment directory" >&2; return 1; }
  if ! _path_under_base "$resolved" "$base"; then
    echo "Error: attachment path must be under the allowed directory (current directory or YANDEX_TRACKER_ATTACHMENTS_DIR)." >&2
    return 1
  fi
  return 0
}

urlencode() {
  local s="${1:-}"
  jq -nr --arg s "$s" '$s|@uri'
}

queues() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/queues" \
    | jq -r '.[] | "\(.key)\t\(.name)"'
}

queue_get() {
  local key="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/queues/$(urlencode "$key")"
}

queue_fields() {
  local key="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/queues/$(urlencode "$key")/fields"
}

issue_get() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$id")"
}

issue_create() {
  local queue="$1"
  local summary="$2"
  local extra
  extra=$(cat)
  if [[ -z "$extra" ]]; then
    body="{\"queue\":\"$queue\",\"summary\":\"$summary\"}"
  else
    # Merge extra JSON fields into base object using jq
    base="{\"queue\":\"$queue\",\"summary\":\"$summary\"}"
    body=$(echo "$base" | jq --argjson extra "$extra" '. + $extra')
  fi
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "$body" "$BASE/issues"
}

issue_update() {
  local id="$1"
  local payload
  payload=$(cat)
  curl -sS -X PATCH -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "$payload" "$BASE/issues/$(urlencode "$id")"
}

issue_delete() {
  local id="$1"
  curl -sS -X DELETE -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$id")"
}

issue_comment() {
  local id="$1"
  local text="$2"
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "{\"text\":\"$text\"}" "$BASE/issues/$(urlencode "$id")/comments"
}

issue_transitions() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$id")/transitions"
}

issue_transition() {
  local id="$1"
  local transition="$2"
  # Use V3 endpoint with X-Org-ID header (360) or X-Cloud-Org-ID (Cloud)
  curl -sS -X POST -H "$AUTH" -H "X-Org-ID: $ORG_ID" -H "Content-Type: application/json" \
    -d "{}" "$BASE_V3/issues/$(urlencode "$id")/transitions/$(urlencode "$transition")/_execute"
}

issue_close() {
  local id="$1"
  local resolution="$2"
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "{\"resolution\":\"$resolution\"}" "$BASE/issues/$(urlencode "$id")/_close"
}

issue_worklog() {
  local id="$1"
  local duration="$2"
  local comment="${3:-}"
  local body="{\"duration\":\"$duration\"}"
  if [[ -n "$comment" ]]; then
    body="{\"duration\":\"$duration\",\"comment\":\"$comment\"}"
  fi
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "$body" "$BASE/issues/$(urlencode "$id")/_worklog"
}

# ---- NEW: Attachments ----
issue_attachments() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$id")/attachments"
}

attachment_download() {
  ensure_attachment_dir_configured
  local issue_id="$1"
  local file_id="$2"
  local output="${3:-/dev/stdout}"
  if [[ -n "$output" && "$output" != "/dev/stdout" ]]; then
    _ensure_attachment_path_allowed "download" "$output" || exit 1
  fi
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$issue_id")/attachments/$(urlencode "$file_id")" -o "$output"
}

attachment_upload() {
  ensure_attachment_dir_configured
  local issue_id="$1"
  local filepath="$2"
  local comment="${3:-}"
  _ensure_attachment_path_allowed "upload" "$filepath" || exit 1
  [[ -f "$filepath" ]] || { echo "Error: file does not exist or is not a regular file: $filepath" >&2; exit 1; }
  [[ -r "$filepath" ]] || { echo "Error: file is not readable: $filepath" >&2; exit 1; }
  local file_name
  file_name=$(basename "$filepath")
  local form_data
  if [[ -n "$comment" ]]; then
    form_data="comment=$comment"
  else
    form_data=""
  fi
  curl -sS -X POST -H "$AUTH" -H "$ORG" \
    -F "file=@$filepath;filename=$file_name" \
    ${form_data:+-F "$form_data"} \
    "$BASE/issues/$(urlencode "$issue_id")/attachments"
}

# ---- NEW: Comments edit/delete ----
issue_comment_edit() {
  local issue_id="$1"
  local comment_id="$2"
  local new_text="$3"
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "{\"text\":\"$new_text\"}" "$BASE/issues/$(urlencode "$issue_id")/comments/$(urlencode "$comment_id")"
}

issue_comment_delete() {
  local issue_id="$1"
  local comment_id="$2"
  curl -sS -X DELETE -H "$AUTH" -H "$ORG" "$BASE/issues/$(urlencode "$issue_id")/comments/$(urlencode "$comment_id")"
}

# ---- NEW: Sprints ----
sprints_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/sprints"
}

sprint_get() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/sprints/$(urlencode "$id")"
}

sprint_issues() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/sprints/$(urlencode "$id")/issues"
}

# ---- NEW: Search issues via YQL (V3) ----
# Usage: echo '{"query":"assignee = 1130000064009131","perPage":100}' | yandex-tracker issues-search
# Note: perPage and page are query parameters, not in JSON body.
issues_search() {
  # Read JSON payload from stdin (may contain query, filter, filterId, expand, etc.)
  local payload
  payload=$(cat)
  # We'll pass perPage/page via URL query string if present in payload (pop them)
  local perPage=""
  local page=""
  # Extract perPage and page from payload using jq (if present)
  if command -v jq >/dev/null; then
    local pp=$(echo "$payload" | jq -r '.perPage // empty')
    local pg=$(echo "$payload" | jq -r '.page // empty')
    if [ -n "$pp" ]; then perPage="?perPage=$pp"; elif [ -n "$pg" ]; then perPage="?perPage=50"; fi
    # If both present, build query
    if [ -n "$pp" ] && [ -n "$pg" ]; then
      perPage="?perPage=$pp&page=$pg"
    elif [ -z "$pp" ] && [ -n "$pg" ]; then
      perPage="?perPage=50&page=$pg"
    fi
  fi
  curl -sS -X POST -H "$AUTH" -H "X-Org-ID: $ORG_ID" -H "Content-Type: application/json" \
    -d "$payload" "$BASE_V3/issues/_search${perPage}"
}

# ---- NEW: Export issues report (V3) ----
issues_export() {
  # Create an export report (XLSX/CSV/XML) of issues.
  # Expect report definition as JSON via stdin.
  # Example:
  #   {"fields":{"summary":"My report","parameters":{"type":"issueFilterExport","format":"xlsx","filter":{"query":"assignee = 1130000064009131"},"fields":["key","summary","status","priority","deadline"]}}}
  local payload
  payload=$(cat)
  curl -sS -X POST -H "$AUTH" -H "X-Org-ID: $ORG_ID" -H "Content-Type: application/json" \
    -d "$payload" "$BASE_V3/entities/report/"
}

# ---- NEW: Projects ----
projects_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/projects"
}

project_get() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/projects/$(urlencode "$id")"
}

project_issues() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/projects/$(urlencode "$id")/issues"
}

# ---- NEW: Reference data (optional but useful) ----
users_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/users"
}

statuses_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/statuses"
}

resolutions_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/resolutions"
}

issue_types_list() {
  curl -sS -H "$AUTH" -H "$ORG" "$BASE/issue-types"
}

# ---- Checklist (API v3 only: /v3/issues/<id>/checklistItems) ----
issue_checklist() {
  local id="$1"
  curl -sS -H "$AUTH" -H "$ORG" "$BASE_V3/issues/$(urlencode "$id")/checklistItems"
}

checklist_add() {
  local issue_id="$1"
  local text="$2"
  # API v3: POST body uses "text", not "content"
  curl -sS -X POST -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "$(jq -n --arg t "$text" '{text: $t}')" "$BASE_V3/issues/$(urlencode "$issue_id")/checklistItems"
}

checklist_complete() {
  local issue_id="$1"
  local item_id="$2"
  # API v3: no /complete endpoint; use PATCH with {"text":"...","checked":true}. We need item text — GET first or pass as 3rd arg.
  local text
  text=$(curl -sS -H "$AUTH" -H "$ORG" "$BASE_V3/issues/$(urlencode "$issue_id")/checklistItems" \
    | jq -r --arg id "$item_id" '.[] | select(.id == $id) | .text // empty')
  if [[ -z "$text" ]]; then
    text="(item)"
  fi
  curl -sS -X PATCH -H "$AUTH" -H "$ORG" -H "Content-Type: application/json" \
    -d "$(jq -n --arg t "$text" --argjson ch true '{text: $t, checked: $ch}')" \
    "$BASE_V3/issues/$(urlencode "$issue_id")/checklistItems/$(urlencode "$item_id")"
}

checklist_delete() {
  local issue_id="$1"
  local item_id="$2"
  curl -sS -X DELETE -H "$AUTH" -H "$ORG" "$BASE_V3/issues/$(urlencode "$issue_id")/checklistItems/$(urlencode "$item_id")"
}

case "$1" in
  queues) queues ;;
  queue-get) queue_get "$2" ;;
  queue-fields) queue_fields "$2" ;;
  issue-get) issue_get "$2" ;;
  issue-create) shift; queue="$1"; summary="$2"; issue_create "$queue" "$summary" ;;
  issue-update) issue_update "$2" ;;
  issue-delete) issue_delete "$2" ;;
  issue-comment) shift; issue_comment "$1" "$2" ;;
  issue-comment-edit) shift; issue_comment_edit "$1" "$2" "$3" ;;
  issue-comment-delete) shift; issue_comment_delete "$1" "$2" ;;
  issue-transitions) issue_transitions "$2" ;;
  issue-transition) shift; issue_transition "$1" "$2" ;;
  issue-close) shift; issue_close "$1" "$2" ;;
  issue-worklog) shift; issue_worklog "$1" "$2" "$3" ;;
  issue-attachments) issue_attachments "$2" ;;
  attachment-download) shift; attachment_download "$1" "$2" "$3" ;;
  attachment-upload) shift; attachment_upload "$1" "$2" "$3" ;;
  issues-search) issues_search ;;
  issues-export) issues_export ;;
  projects-list) projects_list ;;
  project-get) project_get "$2" ;;
  project-issues) project_issues "$2" ;;
  sprints-list) sprints_list ;;
  sprint-get) sprint_get "$2" ;;
  sprint-issues) sprint_issues "$2" ;;
  users-list) users_list ;;
  statuses-list) statuses_list ;;
  resolutions-list) resolutions_list ;;
  issue-types-list) issue_types_list ;;
  issue-checklist) issue_checklist "$2" ;;
  checklist-add) shift; checklist_add "$1" "$2" ;;
  checklist-complete) shift; checklist_complete "$1" "$2" ;;
  checklist-delete) shift; checklist_delete "$1" "$2" ;;
  *) echo "Usage: $0 {queues|queue-get <key>|queue-fields <key>|issue-get <id>|issue-create <queue> <summary>|issue-update <id>|issue-delete <id>|issue-comment <id> <text>|issue-comment-edit <id> <comment-id> <new-text>|issue-comment-delete <id> <comment-id>|issue-transitions <id>|issue-transition <id> <transition-id>|issue-close <id> <resolution>|issue-worklog <id> <duration> [comment]|issue-attachments <id>|attachment-download <issue-id> <fileId> [output]|attachment-upload <issue-id> <filepath> [comment]|issues-search|issues-export|projects-list|project-get <id>|project-issues <id>|sprints-list|sprint-get <id>|sprint-issues <id>|users-list|statuses-list|resolutions-list|issue-types-list|issue-checklist <id>|checklist-add <issue-id> <text>|checklist-complete <issue-id> <item-id>|checklist-delete <issue-id> <item-id>}" >&2; exit 1 ;;
esac
```

