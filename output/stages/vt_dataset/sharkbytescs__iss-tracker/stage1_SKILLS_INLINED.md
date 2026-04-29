---
name: iss-tracker
description: Get the real-time location (latitude/longitude) of the International Space Station.
bins: ["curl", "jq"]
---

# ISS Tracker

This skill provides the current geographic coordinates of the International Space Station using the Open Notify API.

### Current Location
To get the current position of the ISS, run this command:
```bash
curl -s "http://api.open-notify.org/iss-now.json" | jq -r '"Lat: \(.iss_position.latitude), Lon: \(.iss_position.longitude)"'

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sharkbytescs",
  "slug": "iss-tracker",
  "displayName": "ISS Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771641251720,
    "commit": "https://github.com/openclaw/skills/commit/be3f44d8dcf01b312d70c71fd21605fe24764c7c"
  },
  "history": []
}
```

