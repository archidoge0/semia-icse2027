---
name: prometheus
description: Query metrics via Prometheus API. Run PromQL queries and manage alerts.
metadata: {"clawdbot":{"emoji":"🔥","requires":{"env":["PROMETHEUS_URL"]}}}
---
# Prometheus
Metrics and monitoring.
## Environment
```bash
export PROMETHEUS_URL="http://prometheus.example.com:9090"
```
## Query Metrics
```bash
curl "$PROMETHEUS_URL/api/v1/query?query=up"
```
## Range Query
```bash
curl "$PROMETHEUS_URL/api/v1/query_range?query=rate(http_requests_total[5m])&start=2024-01-30T00:00:00Z&end=2024-01-30T12:00:00Z&step=60"
```
## List Targets
```bash
curl "$PROMETHEUS_URL/api/v1/targets"
```
## List Alert Rules
```bash
curl "$PROMETHEUS_URL/api/v1/rules"
```
## Get Alerts
```bash
curl "$PROMETHEUS_URL/api/v1/alerts"
```
## Links
- Docs: https://prometheus.io/docs/prometheus/latest/querying/api/

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrgoodb",
  "slug": "prometheus",
  "displayName": "Prometheus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769781058331,
    "commit": "https://github.com/clawdbot/skills/commit/9a826ce66fca46eb3b133ddcb59c1813e0bc4346"
  },
  "history": []
}
```

