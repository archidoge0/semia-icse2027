---
name: Monitoring
description: "Set up observability for applications and infrastructure with metrics, logs, traces, and alerts."
---

## Complexity Levels

| Level | Tools | Setup Time | Best For |
|-------|-------|------------|----------|
| **Minimal** | UptimeRobot, Healthchecks.io | 15 min | Side projects, MVPs |
| **Standard** | Uptime Kuma, Sentry, basic Grafana | 1-2 hours | Small teams, startups |
| **Professional** | Prometheus, Grafana, Loki, Alertmanager | 1-2 days | Production systems |
| **Enterprise** | Datadog, New Relic, or full OSS stack | Ongoing | Large-scale operations |

## The Three Pillars

| Pillar | What It Answers | Tools |
|--------|-----------------|-------|
| **Metrics** | "How is the system performing?" | Prometheus, Grafana, Datadog |
| **Logs** | "What happened?" | Loki, ELK, CloudWatch |
| **Traces** | "Why is this request slow?" | Jaeger, Tempo, Sentry |

## Quick Start by Use Case

**"I just want to know if it's down"**
→ UptimeRobot (free) or Uptime Kuma (self-hosted). See `simple.md`.

**"I need to debug production errors"**
→ Sentry with your framework SDK. 5-minute setup. See `apm.md`.

**"I want real observability"**
→ Prometheus + Grafana + Loki. See `prometheus.md`.

**"I need to centralize logs"**
→ Loki for simple, ELK for complex queries. See `logs.md`.

## What to Monitor

### Applications (RED Method)
- **R**ate — requests per second
- **E**rrors — error rate by endpoint
- **D**uration — latency (p50, p95, p99)

### Infrastructure (USE Method)
- **U**tilization — CPU, memory, disk usage
- **S**aturation — queue depth, load average
- **E**rrors — hardware/system errors

## Alerting Principles

| Do | Don't |
|----|-------|
| Alert on symptoms (user impact) | Alert on causes (CPU high) |
| Include runbook link | Require investigation to understand |
| Set appropriate severity | Make everything P1 |
| Require action | Alert on "interesting" metrics |

**Alert fatigue kills monitoring.** If alerts are ignored, you have no monitoring.

For alert configuration, severities, and on-call setup, see `alerting.md`.

## Cost Comparison

| Solution | Monthly Cost (small) | Monthly Cost (medium) |
|----------|---------------------|----------------------|
| UptimeRobot | Free | $7 |
| Uptime Kuma | $5 (VPS) | $5 (VPS) |
| Sentry | Free / $26 | $80 |
| Grafana Cloud | Free tier | $50+ |
| Datadog | $15/host | $23/host + features |
| Self-hosted stack | $10-20 (VPS) | $50-100 (VPS) |

## Common Mistakes

- Starting with Prometheus/Grafana when Uptime Kuma would suffice
- No alerting (dashboards nobody watches)
- Too many alerts (alert fatigue → ignored)
- Missing runbooks (alert fires, nobody knows what to do)
- Not monitoring from outside (only internal checks)
- Storing logs forever (cost explodes)

## [Additional Markdown]

### alerting.md

# Alerting Best Practices

## The Golden Rule

> **Every alert should require action.** If an alert fires and the response is "ignore it," delete the alert.

## Alert Types

| Type | Trigger | Best For |
|------|---------|----------|
| **Threshold** | Metric crosses static value | CPU > 90%, disk > 85% |
| **Anomaly** | Deviation from historical pattern | Traffic drops 50% vs last week |
| **Availability** | Endpoint unreachable | HTTP check fails 3 times |
| **SLO-based** | Error budget burning too fast | 99.9% SLO at risk |

## Severity Levels

| Severity | Response Time | Impact | Example |
|----------|---------------|--------|---------|
| **P1/Critical** | < 15 min | Revenue loss, total outage | Production down |
| **P2/High** | < 1 hour | Major feature broken | Payments failing |
| **P3/Medium** | < 4 hours | Minor feature affected | Notifications delayed |
| **P4/Low** | Next business day | No user impact yet | Disk at 70% |

## Notification Routing

```
P1 → PagerDuty → Phone call → SMS → Escalation
P2 → PagerDuty → Push notification → Slack
P3 → Slack channel only
P4 → Email digest (daily)
```

### Channel Selection

| Channel | Latency | Use For |
|---------|---------|---------|
| PagerDuty/Opsgenie | 30s | P1, P2 (on-call) |
| Phone call | 60s | P1 escalation |
| Slack/Discord | 1-5s | P2, P3 (team awareness) |
| Telegram | 1-3s | Personal alerts, small teams |
| Email | 1-5min | P4, summaries |

## Alert Fatigue

**Symptoms:**
- Alerts muted or ignored
- On-call dreads their shift
- Important alerts lost in noise

**Causes:**
- Too many alerts (>5/day per person)
- Flapping alerts (fires, resolves, fires)
- Non-actionable alerts ("CPU at 45%")
- Missing context (what to do?)

**Fixes:**

| Problem | Solution |
|---------|----------|
| Too many alerts | Delete alerts nobody acts on |
| Flapping | Add hysteresis (`for: 5m`) |
| Not actionable | Add runbook link |
| No context | Include key metrics in alert |

## Runbooks (Required for P1/P2)

Every critical alert needs a runbook:

```markdown
## Alert: payment_errors_high

### What does this mean?
Error rate in payment service > 5% for 5 minutes.

### Impact
Users cannot complete purchases.

### Quick diagnosis
1. Check Stripe status: status.stripe.com
2. Check recent deploys: kubectl rollout history
3. Check logs: kubectl logs -l app=payments --tail=100

### Actions
- If Stripe is down: Post status update, wait
- If our bug: Rollback with `kubectl rollout undo`
- If unclear: Page payments team lead

### Escalation
After 15 min without resolution → page engineering manager
```

## On-Call Setup

### Rotation Schedule
```
Week 1: Alice (primary), Bob (secondary)
Week 2: Bob (primary), Carol (secondary)
Week 3: Carol (primary), Alice (secondary)
```

### Escalation Policy
```
0-10 min:  Primary on-call
10-20 min: Secondary on-call
20-30 min: Team lead
30+ min:   Engineering manager
```

### Tools
| Tool | Pricing | Notes |
|------|---------|-------|
| **PagerDuty** | $21/user/mo | Industry standard |
| **Opsgenie** | $9/user/mo | Good value |
| **Grafana OnCall** | Free (OSS) | Self-hosted option |

## SLO-Based Alerting

Instead of "error rate > 1%", alert on "error budget burning too fast."

**Example:** 99.9% availability SLO = 43 min downtime/month budget

**Burn rate alerts:**
| Burn Rate | Alert After | Meaning |
|-----------|-------------|---------|
| 14.4x | 2 min | Budget gone in 2 hours |
| 6x | 15 min | Budget gone in 5 hours |
| 1x | 1 hour | Budget on track to exhaust |

```yaml
# Prometheus alert rule
- alert: ErrorBudgetBurn
  expr: |
    (
      sum(rate(http_requests_total{status=~"5.."}[1h]))
      / sum(rate(http_requests_total[1h]))
    ) > 14.4 * 0.001  # 14.4x burn rate for 99.9% SLO
  for: 2m
  labels:
    severity: critical
```

## Alertmanager Config Example

```yaml
# alertmanager.yml
global:
  resolve_timeout: 5m

route:
  receiver: 'default'
  group_by: ['alertname', 'severity']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  routes:
    - match:
        severity: critical
      receiver: 'pagerduty-critical'
    - match:
        severity: warning
      receiver: 'slack-warnings'

receivers:
  - name: 'default'
    slack_configs:
      - channel: '#alerts'
        
  - name: 'pagerduty-critical'
    pagerduty_configs:
      - service_key: 'xxx'
        
  - name: 'slack-warnings'
    slack_configs:
      - channel: '#alerts-low'
```

### apm.md

# Application Performance Monitoring (APM)

## What APM Shows You

| Metric | Why It Matters |
|--------|----------------|
| **Latency (p50, p95, p99)** | The average lies; p99 shows worst cases |
| **Error rate by endpoint** | Which API routes are failing |
| **Distributed traces** | Follow a request across services |
| **Slow queries** | Database calls killing performance |
| **Stack traces** | Full context when errors happen |

## Tool Comparison

| Tool | Type | Best For | Pricing |
|------|------|----------|---------|
| **Sentry** | SaaS/Self-host | Errors + basic performance | Free → $26/mo |
| **Datadog APM** | SaaS | Full observability | $31/host/mo |
| **New Relic** | SaaS | Traditional APM | Free → $49/mo |
| **Jaeger** | Self-hosted | Tracing only | Free (infra cost) |
| **Grafana Tempo** | Self-hosted | Tracing with Grafana | Free (infra cost) |

**Recommendation for most teams:** Start with Sentry. Best DX, free tier works, covers errors and performance.

## Sentry Quick Start

### Next.js
```bash
npx @sentry/wizard@latest -i nextjs
```

### Node.js
```bash
npm install @sentry/node @sentry/profiling-node
```

```javascript
import * as Sentry from "@sentry/node";
import { nodeProfilingIntegration } from "@sentry/profiling-node";

Sentry.init({
  dsn: "https://xxx@sentry.io/xxx",
  integrations: [nodeProfilingIntegration()],
  tracesSampleRate: 0.1, // 10% of transactions
  profilesSampleRate: 0.1,
});
```

### What You Get
- Automatic error capture with stack traces
- Performance monitoring (web vitals, API latency)
- Release tracking
- User context
- Breadcrumbs (what happened before the error)

## OpenTelemetry (Vendor-Neutral)

Instrument once, export anywhere.

```typescript
// instrumentation.ts
import { NodeSDK } from '@opentelemetry/sdk-node';
import { getNodeAutoInstrumentations } from '@opentelemetry/auto-instrumentations-node';
import { OTLPTraceExporter } from '@opentelemetry/exporter-trace-otlp-http';

const sdk = new NodeSDK({
  traceExporter: new OTLPTraceExporter({
    url: process.env.OTEL_EXPORTER_OTLP_ENDPOINT,
  }),
  instrumentations: [getNodeAutoInstrumentations()],
});

sdk.start();
```

**Auto-instrumented:**
- HTTP requests (incoming and outgoing)
- Database queries (pg, mysql, mongodb, redis)
- gRPC calls
- Express/Fastify/Koa middleware

## Self-Hosted vs SaaS

### Use SaaS When:
- Team < 10 engineers
- No dedicated ops/platform team
- Need to move fast
- Compliance allows external data

### Self-Host When:
- Data must stay in your infra (compliance)
- Very high volume (SaaS costs explode)
- You have platform/infra team
- You want full control

### Self-Hosted Stack
```
OpenTelemetry Collector → Jaeger (traces) + Prometheus (metrics) + Loki (logs)
                         ↓
                       Grafana (visualization)
```

## Quick Wins (Highest Value, Lowest Effort)

1. **Sentry free tier** — Catch errors with context (15 min setup)
2. **Add request IDs** — Correlate logs across services
3. **Log slow queries** — Find the 80/20 of database problems
4. **Web Vitals** — Know if your frontend is slow (Sentry/Vercel Analytics)
5. **Health endpoints** — `/health` with DB check for external monitoring

## What to Look For

### In Traces
- Spans taking >500ms
- N+1 query patterns (many small DB calls)
- External API calls that block
- Missing async where it should be async

### In Errors
- Error rate spikes after deploy
- Errors grouped by user/endpoint
- Errors that happen only in production

### In Metrics
- Latency p99 vs p50 (tail latency)
- Error rate by endpoint
- Throughput correlation with latency

### logs.md

# Centralized Logging

## Why Centralize Logs

| Problem | Solution |
|---------|----------|
| SSH to each server to find logs | One query, all servers |
| Logs rotated before investigation | Configurable retention |
| Can't correlate across services | Request IDs, unified search |
| No audit trail | Immutable log storage |

## Stack Options

### Loki + Grafana (Lightweight)

**Best for:** Teams already using Grafana, smaller volumes, simplicity.

```yaml
# docker-compose.yml
services:
  loki:
    image: grafana/loki:2.9.0
    ports:
      - "3100:3100"
    volumes:
      - ./loki-config.yaml:/etc/loki/local-config.yaml
      - loki_data:/loki

  promtail:
    image: grafana/promtail:2.9.0
    volumes:
      - /var/log:/var/log:ro
      - /var/lib/docker/containers:/var/lib/docker/containers:ro
      - ./promtail-config.yaml:/etc/promtail/config.yml
```

**Pros:** Light on resources, label-based like Prometheus, integrates with Grafana.
**Cons:** Doesn't index log content (queries on text are slower).

### ELK Stack (Powerful)

**Best for:** Complex queries, full-text search, large volumes.

**Cons:** Resource heavy (4GB+ RAM for Elasticsearch), more operational complexity.

### Managed Options

| Service | Best For | Pricing |
|---------|----------|---------|
| **Grafana Cloud** | Loki users, Grafana ecosystem | Free → $50+/mo |
| **CloudWatch** | AWS-native | $0.50/GB ingested |
| **Papertrail** | Quick setup, small teams | Free → $7+/mo |
| **Better Stack** | Modern UI, fast | Free → $24+/mo |

## Structured Logging

**Bad:**
```
User 123 logged in from 192.168.1.1
```

**Good:**
```json
{"event": "user_login", "user_id": 123, "ip": "192.168.1.1", "timestamp": "2024-01-15T10:30:00Z"}
```

### Implementation

```javascript
// Use a structured logger
import pino from 'pino';

const logger = pino({
  level: process.env.LOG_LEVEL || 'info',
  formatters: {
    level: (label) => ({ level: label }),
  },
});

// Good
logger.info({ userId: 123, action: 'login', ip: req.ip }, 'User logged in');

// Bad
logger.info(`User ${userId} logged in from ${req.ip}`);
```

### Request IDs

Add a unique ID to every request, log it everywhere:

```javascript
// Middleware
app.use((req, res, next) => {
  req.id = req.headers['x-request-id'] || crypto.randomUUID();
  res.setHeader('x-request-id', req.id);
  next();
});

// In logs
logger.info({ requestId: req.id, userId }, 'Processing payment');
```

Now you can trace a request across all services.

## Log Levels

| Level | When to Use | Example |
|-------|-------------|---------|
| **error** | Something failed, needs attention | Database connection lost |
| **warn** | Unexpected but handled | Retry succeeded after failure |
| **info** | Normal operations | User signed up, order placed |
| **debug** | Troubleshooting detail | Request payload, cache hit/miss |

**In production:** `info` and above.
**When debugging:** Temporarily enable `debug`.

## Retention Strategy

| Log Type | Retention | Why |
|----------|-----------|-----|
| Error logs | 90 days | Debugging, postmortems |
| Access logs | 30 days | Security, analytics |
| Debug logs | 7 days | Troubleshooting only |
| Audit logs | 1+ years | Compliance |

## Useful Queries

### Loki (LogQL)
```logql
# Errors in last hour
{job="app"} |= "error" | json | level="error"

# Slow requests (>1s)
{job="app"} | json | duration > 1000

# Errors by service
sum by (service) (count_over_time({job="app"} |= "error" [1h]))
```

### Elasticsearch
```json
{
  "query": {
    "bool": {
      "must": [
        { "match": { "level": "error" }},
        { "range": { "@timestamp": { "gte": "now-1h" }}}
      ]
    }
  }
}
```

## Alerting on Logs

```yaml
# Loki ruler config
groups:
  - name: log-alerts
    rules:
      - alert: HighErrorRate
        expr: |
          sum(rate({job="app"} |= "error" [5m])) > 10
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High error rate in logs"
```

### prometheus.md

# Prometheus + Grafana Stack

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Your App   │     │ Node        │     │ Postgres    │
│ /metrics    │     │ Exporter    │     │ Exporter    │
└──────┬──────┘     └──────┬──────┘     └──────┬──────┘
       │                   │                   │
       └───────────────────┴───────────────────┘
                           │
                    ┌──────▼──────┐
                    │  Prometheus │ ← scrapes metrics
                    └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
       ┌──────▼──────┐ ┌───▼───┐ ┌──────▼──────┐
       │   Grafana   │ │ Loki  │ │Alertmanager │
       │ (dashboards)│ │(logs) │ │  (alerts)   │
       └─────────────┘ └───────┘ └─────────────┘
```

## Docker Compose Setup

```yaml
services:
  prometheus:
    image: prom/prometheus:v2.50.1
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - ./rules:/etc/prometheus/rules
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.retention.time=30d'
      - '--web.enable-lifecycle'
    ports:
      - "9090:9090"

  grafana:
    image: grafana/grafana:10.3.3
    volumes:
      - grafana_data:/var/lib/grafana
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=${GRAFANA_PASS}
    ports:
      - "3000:3000"

  alertmanager:
    image: prom/alertmanager:v0.27.0
    volumes:
      - ./alertmanager.yml:/etc/alertmanager/alertmanager.yml
    ports:
      - "9093:9093"

  node_exporter:
    image: prom/node-exporter:v1.7.0
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'

volumes:
  prometheus_data:
  grafana_data:
```

## prometheus.yml

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

alerting:
  alertmanagers:
    - static_configs:
        - targets: ['alertmanager:9093']

rule_files:
  - /etc/prometheus/rules/*.yml

scrape_configs:
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  - job_name: 'node'
    static_configs:
      - targets: ['node_exporter:9100']

  - job_name: 'app'
    static_configs:
      - targets: ['app:8080']
```

## Essential Exporters

| Exporter | Port | Use Case |
|----------|------|----------|
| node_exporter | 9100 | Host metrics (CPU, RAM, disk) |
| cadvisor | 8080 | Docker container metrics |
| postgres_exporter | 9187 | PostgreSQL |
| redis_exporter | 9121 | Redis |
| blackbox_exporter | 9115 | HTTP/TCP probes |
| nginx_exporter | 9113 | Nginx |

## Alert Rules Example

```yaml
# rules/alerts.yml
groups:
  - name: instance
    rules:
      - alert: InstanceDown
        expr: up == 0
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Instance {{ $labels.instance }} down"
          
      - alert: HighCPU
        expr: 100 - (avg by(instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High CPU on {{ $labels.instance }}"
          
      - alert: DiskSpaceLow
        expr: (node_filesystem_avail_bytes / node_filesystem_size_bytes) * 100 < 15
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Disk space low on {{ $labels.instance }}"
```

## Useful PromQL Queries

```promql
# CPU usage %
100 - (avg by(instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Memory usage %
(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100

# Disk usage %
(1 - (node_filesystem_avail_bytes / node_filesystem_size_bytes)) * 100

# Request rate
sum(rate(http_requests_total[5m])) by (status_code)

# Error rate
sum(rate(http_requests_total{status_code=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))

# 95th percentile latency
histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))
```

## Grafana Dashboards

Import these dashboard IDs:
- **1860** — Node Exporter Full
- **893** — Docker monitoring
- **9628** — PostgreSQL
- **763** — Redis

## Common Mistakes

- **High cardinality labels** — Don't use user_id or request_id as labels
- **Scraping too frequently** — 15s is fine, 1s is not
- **No retention policy** — Default keeps data forever, disk fills up
- **Missing recording rules** — Pre-calculate expensive queries

### simple.md

# Simple Monitoring (15-30 min setup)

## Who This Is For

- Side projects and MVPs
- Solo developers
- Small teams without dedicated ops
- "I just want to know if it's broken"

## The Minimal Stack

### 1. Uptime Monitoring

**Option A: UptimeRobot (SaaS, easiest)**
- Free tier: 50 monitors, 5-min intervals
- Setup: Create account → Add URL → Done
- Alerts: Email, Slack, Telegram, webhooks

**Option B: Uptime Kuma (self-hosted, more control)**
```bash
docker run -d --restart=unless-stopped -p 3001:3001 \
  -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:1
```
- Features: HTTP, TCP, DNS, Docker, push monitors
- Alerts: 90+ notification services (Telegram, Discord, Slack, email...)
- Status pages built-in

### 2. Cron Job Monitoring

**Healthchecks.io** — free tier generous (20 checks)

```bash
# Add to end of your cron job
curl -fsS -m 10 --retry 5 https://hc-ping.com/YOUR-UUID-HERE

# With failure reporting
curl -fsS -m 10 --retry 5 https://hc-ping.com/YOUR-UUID-HERE/$?
```

If the ping doesn't arrive on schedule → alert fires.

### 3. Error Tracking

**Sentry Free Tier** — 5K events/month

```bash
# Next.js
npx @sentry/wizard@latest -i nextjs

# Node.js
npm install @sentry/node
```

```javascript
// Minimal setup
import * as Sentry from "@sentry/node";
Sentry.init({ dsn: "https://xxx@sentry.io/xxx" });
```

## What to Monitor

| Check | Tool | Why |
|-------|------|-----|
| Homepage loads | UptimeRobot/Uptime Kuma | Basic availability |
| API health endpoint | UptimeRobot/Uptime Kuma | Backend alive |
| SSL certificate expiry | UptimeRobot/Uptime Kuma | Avoid surprise expiration |
| Database backup cron | Healthchecks.io | Know if backups stop |
| Production errors | Sentry | Fix bugs before users report |

## Alert Channels

**Telegram** (recommended for solo devs):
1. Create bot via @BotFather
2. Get chat ID
3. Configure in Uptime Kuma/UptimeRobot

**Why Telegram:**
- Free
- Instant
- Works on all devices
- No email noise

## Setup Checklist

```
□ Uptime check on main URL
□ Uptime check on API/health endpoint
□ SSL expiry monitoring
□ Healthchecks.io for critical cron jobs
□ Sentry for error tracking
□ Alerts going to Telegram/Slack
□ Test that alerts actually work
```

**Total time: 15-30 minutes**
**Total cost: $0-5/month**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "monitoring",
  "displayName": "Monitoring",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770919741449,
    "commit": "https://github.com/openclaw/skills/commit/28a4ec1c420f8d4b49575c32579105ad330255f0"
  },
  "history": []
}
```

