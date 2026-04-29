# My Weather

Get current weather using wttr.in (no API key required).

## Example

```bash
curl -s "wttr.in/78023?format=3"
# Output: San Antonio: ⛅️ +28°C
```

## Location

Use city name, airport code, or zip code:

```bash
curl -s "wttr.in/London?format=3"
curl -s "wttr.in/JFK?format=3"
curl -s "wttr.in/78023?format=3"
```

## Format options

- `?format=3` - Compact one-liner
- `?format=%l:+%c+%t+%h+%w` - Custom format
- `?T` - Full forecast
- `?0` - Current only
- `?1` - Today only

## Units

- `?m` - Metric
- `?u` - USCS

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryansorr1",
  "slug": "my-weather",
  "displayName": "My Weather",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770837888043,
    "commit": "https://github.com/openclaw/skills/commit/34eab7adc6ed9ae8345d1bd76f718a7f582b1383"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@clawhub/my-weather",
  "version": "1.0.0",
  "description": "Get current weather using wttr.in",
  "main": "SKILL.md"
}
```

