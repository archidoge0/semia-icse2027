---
name: apple-calendar-manager
description: Manage Apple Calendar events via AppleScript. Create, edit, delete, and search calendar events.
---

# Apple Calendar Manager

This skill allows OpenClaw to manage events in Apple Calendar using AppleScript.

## Capabilities

-   Add new events to a specified calendar with smart date parsing (e.g., "today", "tomorrow", "next Monday").
-   (Future) Edit existing events.
-   (Future) Delete events.
-   (Future) Search for events.

## Requirements

-   macOS
-   Apple Calendar application must be accessible and authorized for automation.
-   The calendar name must exist in the user's Calendar app.

## Usage

### Add an Event (Smart Date Parsing)

Use the `add_event_smart.sh` script to add events with relative dates or explicit dates.

**Arguments:**
1.  `calendar_name`: The name of the calendar (e.g., "Рабочий", "Домашний").
2.  `event_summary`: The title of the event.
3.  `event_description`: (Optional) Description for the event.
4.  `relative_start_date`: Relative date for start (e.g., "today", "tomorrow", "day after tomorrow", "понедельник", "next monday") or absolute date (e.g., "2026-02-23").
5.  `start_time`: Start time (format HH:MM, e.g., "12:00").
6.  `relative_end_date`: Relative date for end (same as `relative_start_date`).
7.  `end_time`: End time (format HH:MM, e.g., "15:00").

**Example:**
`skills/apple-calendar-manager/add_event_smart.sh "Рабочий" "Чай с Настей" "Чай с Настей с 12 до 15" "tomorrow" "12:00" "tomorrow" "15:00"`

### Add an Event (Absolute Date Parsing)

Use the `add_event.scpt` script directly if you prefer to provide absolute dates in `YYYYMMDDHHMMSS` format.

**Arguments:**
1.  `calendar_name`: The name of the calendar.
2.  `event_summary`: The title of the event.
3.  `event_description`: Description for the event.
4.  `start_datetime_formatted`: Start date and time in `YYYYMMDDHHMMSS` format.
5.  `end_datetime_formatted`: End date and time in `YYYYMMDDHHMMSS` format.

**Example:**
`osascript skills/apple-calendar-manager/add_event.scpt "Рабочий" "Тест скилла Календарь" "Тестовое событие" "20260225140000" "20260225150000"`

## Implementation Details

-   Uses `osascript` for direct Apple Calendar application control.
-   `parse_relative_date.sh` script handles conversion of relative date strings to absolute date/time formats required by AppleScript.
-   Requires Apple Calendar.app to be running and accessible.
-   macOS-only.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cryptol0rd",
  "slug": "apple-calendar-manager",
  "displayName": "Apple Calendar Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771974541668,
    "commit": "https://github.com/openclaw/skills/commit/c17d577ba4dd1d3b0c167f60d471555d9b1c1f78"
  },
  "history": []
}
```

### add_event_smart.sh

```shell
#!/bin/bash

CALENDAR_NAME="$1"
EVENT_SUMMARY="$2"
EVENT_DESCRIPTION="$3"
RELATIVE_START_DATE="$4"
START_TIME="$5"
RELATIVE_END_DATE="$6"
END_TIME="$7"

# Парсим относительную дату начала
START_DATETIME_FORMATTED=$(skills/apple-calendar-manager/parse_relative_date.sh "$RELATIVE_START_DATE" "$START_TIME")
if [ $? -ne 0 ]; then
    echo "Error parsing start date." >&2
    exit 1
fi

# Парсим относительную дату окончания
END_DATETIME_FORMATTED=$(skills/apple-calendar-manager/parse_relative_date.sh "$RELATIVE_END_DATE" "$END_TIME")
if [ $? -ne 0 ]; then
    echo "Error parsing end date." >&2
    exit 1
fi

# Вызываем основной скрипт AppleScript для добавления события
osascript skills/apple-calendar-manager/add_event.scpt \
    "$CALENDAR_NAME" \
    "$EVENT_SUMMARY" \
    "$EVENT_DESCRIPTION" \
    "$START_DATETIME_FORMATTED" \
    "$END_DATETIME_FORMATTED"
```

### parse_relative_date.sh

```shell
#!/bin/bash

RELATIVE_DATE="$1"
TIME_HHMM="$2"  # Format HH:MM

# Извлекаем часы и минуты из TIME_HHMM
HOUR=${TIME_HHMM%:*}
MINUTE=${TIME_HHMM#*:}

# Получаем текущую дату
CURRENT_DATE_UNIX=$(date +%s)

# Определяем целевую дату
if [ "$RELATIVE_DATE" == "today" ]; then
    TARGET_DATE_UNIX=$CURRENT_DATE_UNIX
elif [ "$RELATIVE_DATE" == "tomorrow" ]; then
    TARGET_DATE_UNIX=$(date -v+1d +%s)
elif [ "$RELATIVE_DATE" == "day after tomorrow" ]; then
    TARGET_DATE_UNIX=$(date -v+2d +%s)
else
    # Если RELATIVE_DATE - это конкретный день недели, например "понедельник"
    # Для MacOS `date` поддерживает -v (adjust date by amount) и `next weekday`
    if [[ "$RELATIVE_DATE" =~ ^(monday|tuesday|wednesday|thursday|friday|saturday|sunday)$ ]]; then
        # Переводим на английский, чтобы date понимал
        RELATIVE_DATE_EN=$(echo "$RELATIVE_DATE" | sed 's/понедельник/monday/' | \
                                                     sed 's/вторник/tuesday/' | \
                                                     sed 's/среда/wednesday/' | \
                                                     sed 's/четверг/thursday/' | \
                                                     sed 's/пятница/friday/' | \
                                                     sed 's/суббота/saturday/' | \
                                                     sed 's/воскресенье/sunday/')
        TARGET_DATE_UNIX=$(date -v"next $RELATIVE_DATE_EN" +%s)
    else
        echo "Error: Unknown relative date or invalid format: $RELATIVE_DATE" >&2
        exit 1
    fi
fi

# Формируем дату с учетом времени
# `date` умеет комбинировать, но удобнее это делать в несколько этапов
# Сначала получаем целевую дату в YYYY-MM-DD
TARGET_DATE_YYYYMMDD=$(date -r "$TARGET_DATE_UNIX" "+%Y%m%d")

# Собираем полную строку YYYYMMDDHHMMSS
echo "${TARGET_DATE_YYYYMMDD}${HOUR}${MINUTE}00"
```

