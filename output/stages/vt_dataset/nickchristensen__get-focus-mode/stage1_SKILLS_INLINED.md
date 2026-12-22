---
name: get-focus-mode
description: Get the current macOS Focus mode
---

# Get Focus Mode

Returns the name of the currently active macOS Focus mode.

## Usage

```bash
~/clawd/skills/get-focus-mode/get-focus-mode.sh
```

## Output

Prints the Focus mode name to stdout:
- "No Focus" - Focus mode is off
- "Office" - Office focus is active
- "Sleep" - Sleep focus is active  
- "Do Not Disturb" - DND is active

## Requirements

- macOS
- `jq` installed

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nickchristensen",
  "slug": "get-focus-mode",
  "displayName": "Get Focus Mode",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1768338764637,
    "commit": "https://github.com/clawdbot/skills/commit/dd5bd7584782b6201bdc1dc4a1d2a1174f1f06c2"
  },
  "history": []
}
```

### get-focus-mode.sh

```shell
#!/bin/bash
# Get current macOS Focus mode from Do Not Disturb database

jq -s -r '
  # 1) Grab the latest-mode ID (or null if none)
  (.[0].data[0].storeAssertionRecords? // []
    | max_by(.assertionStartDateTimestamp)?
    | .assertionDetails.assertionDetailsModeIdentifier
  ) as $activeID

  # 2) If we got an ID, look it up; otherwise print "No Focus"
  | if $activeID then
      (.[1].data[0].modeConfigurations? // [])[]
      | select(.mode.modeIdentifier == $activeID)
      | .mode.name
    else
      "No Focus"
    end
' \
  ~/Library/DoNotDisturb/DB/Assertions.json \
  ~/Library/DoNotDisturb/DB/ModeConfigurations.json
```

