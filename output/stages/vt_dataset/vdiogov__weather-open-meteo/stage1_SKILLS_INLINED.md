---
name: weather-open-meteo
description: "Obter condições climáticas atuais e previsões via open-meteo.com, usando apenas curl. Caso falhe, recorre ao wttr.in."
homepage: https://open-meteo.com/
metadata: {
  "openclaw": {
    "emoji": "🌤️"
  }
}
cmd: api
---
# Weather Open‑Meteo (cURL único)

Free weather service – solicita via cURL à API do Open‑Meteo e devolve JSON. Se qualquer etapa falhar, usa **wttr.in** como fallback.

> **Requisitos**
> - Bash/SH (GNU)
> - `curl` disponível
> - `grep` e `sed` padrão

## Exemplo de uso

```bash
./bin/weather-open-meteo "São Paulo"
```

Output (JSON de Open‑Meteo ou texto de wttr.in).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vdiogov",
  "slug": "weather-open-meteo",
  "displayName": "Weather Open‑Meteo",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771455601710,
    "commit": "https://github.com/openclaw/skills/commit/f8daf20400ff8f7257dc241096a9f7d9e101e367"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1771454589717,
      "commit": "https://github.com/openclaw/skills/commit/b72dc1b03344a9c48f34721f778fef3cc385ae2b"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771449970579,
      "commit": "https://github.com/openclaw/skills/commit/57414220233b90917c896f40cc52fee444621c15"
    }
  ]
}
```

