---
name: prometheus
model: fast
version: 1.0.0
description: >
  Prometheus monitoring — scrape configuration, service discovery, recording
  rules, alert rules, and production deployment for infrastructure and
  application metrics.
category: devops
tags: [prometheus, monitoring, metrics, alerting, observability]
author: skills-factory
---

# Prometheus

Production Prometheus setup covering scrape configuration, service discovery,
recording rules, alert rules, and operational best practices for infrastructure
and application monitoring.

## When to Use

| Scenario | Example |
|----------|---------|
| Set up metrics collection | New service needs Prometheus scraping |
| Configure service discovery | K8s pods, file-based, or static targets |
| Create recording rules | Pre-compute expensive PromQL queries |
| Design alert rules | SLO-based alerts for availability and latency |
| Production deployment | HA setup with retention and storage planning |
| Troubleshoot scraping | Targets down, metrics missing, relabeling issues |

## Architecture

```
Applications ──(/metrics)──→ Prometheus Server ──→ AlertManager → Slack/PD
      ↑                           │
  client libraries          ├──→ Grafana (dashboards)
  (prom client)             └──→ Thanos/Cortex (long-term storage)
```

## Installation

### Kubernetes (Helm)

```bash
helm repo add prometheus-community \
  https://prometheus-community.github.io/helm-charts
helm install prometheus prometheus-community/kube-prometheus-stack \
  --namespace monitoring --create-namespace \
  --set prometheus.prometheusSpec.retention=30d \
  --set prometheus.prometheusSpec.storageVolumeSize=50Gi
```

## Core Configuration

### prometheus.yml

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s
  external_labels:
    cluster: production
    region: us-west-2

alerting:
  alertmanagers:
    - static_configs:
        - targets: ["alertmanager:9093"]

rule_files:
  - /etc/prometheus/rules/*.yml

scrape_configs:
  # Self-monitoring
  - job_name: prometheus
    static_configs:
      - targets: ["localhost:9090"]

  # Node exporters
  - job_name: node-exporter
    static_configs:
      - targets: ["node1:9100", "node2:9100", "node3:9100"]
    relabel_configs:
      - source_labels: [__address__]
        target_label: instance
        regex: "([^:]+)(:[0-9]+)?"
        replacement: "${1}"

  # Application metrics (TLS)
  - job_name: my-app
    scheme: https
    metrics_path: /metrics
    tls_config:
      ca_file: /etc/prometheus/ca.crt
    static_configs:
      - targets: ["app1:9090", "app2:9090"]
```

## Service Discovery

### Kubernetes Pods (Annotation-Based)

```yaml
scrape_configs:
  - job_name: kubernetes-pods
    kubernetes_sd_configs:
      - role: pod
    relabel_configs:
      - source_labels:
          [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true
      - source_labels:
          [__meta_kubernetes_pod_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)
      - source_labels:
          [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__
      - source_labels: [__meta_kubernetes_namespace]
        target_label: namespace
      - source_labels: [__meta_kubernetes_pod_name]
        target_label: pod
```

**Pod annotations to enable scraping:**

```yaml
metadata:
  annotations:
    prometheus.io/scrape: "true"
    prometheus.io/port: "9090"
    prometheus.io/path: "/metrics"
```

### File-Based Discovery

```yaml
scrape_configs:
  - job_name: file-sd
    file_sd_configs:
      - files: ["/etc/prometheus/targets/*.json"]
        refresh_interval: 5m
```

**targets/production.json:**

```json
[{
  "targets": ["app1:9090", "app2:9090"],
  "labels": { "env": "production", "service": "api" }
}]
```

### Discovery Method Comparison

| Method | Best For | Dynamic |
|--------|----------|---------|
| `static_configs` | Fixed infrastructure, dev | No |
| `file_sd_configs` | CM-managed inventories | Yes (file watch) |
| `kubernetes_sd_configs` | K8s workloads | Yes (API watch) |
| `consul_sd_configs` | Consul service mesh | Yes (Consul watch) |
| `ec2_sd_configs` | AWS EC2 instances | Yes (API poll) |

## Recording Rules

Pre-compute expensive queries for dashboard and alert performance:

```yaml
# /etc/prometheus/rules/recording_rules.yml
groups:
  - name: api_metrics
    interval: 15s
    rules:
      - record: job:http_requests:rate5m
        expr: sum by (job) (rate(http_requests_total[5m]))

      - record: job:http_errors:rate5m
        expr: sum by (job) (rate(http_requests_total{status=~"5.."}[5m]))

      - record: job:http_error_rate:ratio
        expr: job:http_errors:rate5m / job:http_requests:rate5m

      - record: job:http_duration:p95
        expr: >
          histogram_quantile(0.95,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          )

  - name: resource_metrics
    interval: 30s
    rules:
      - record: instance:node_cpu:utilization
        expr: >
          100 - (avg by (instance)
            (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

      - record: instance:node_memory:utilization
        expr: >
          100 - ((node_memory_MemAvailable_bytes
            / node_memory_MemTotal_bytes) * 100)

      - record: instance:node_disk:utilization
        expr: >
          100 - ((node_filesystem_avail_bytes
            / node_filesystem_size_bytes) * 100)
```

### Naming Convention

```
level:metric_name:operations
```

| Part | Example | Meaning |
|------|---------|---------|
| level | `job:`, `instance:` | Aggregation level |
| metric_name | `http_requests` | Base metric |
| operations | `:rate5m`, `:ratio` | Applied functions |

## Alert Rules

```yaml
# /etc/prometheus/rules/alert_rules.yml
groups:
  - name: availability
    rules:
      - alert: ServiceDown
        expr: up{job="my-app"} == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "{{ $labels.instance }} is down"
          description: "{{ $labels.job }} down for >1 minute"

      - alert: HighErrorRate
        expr: job:http_error_rate:ratio > 0.05
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Error rate {{ $value | humanizePercentage }} for {{ $labels.job }}"

      - alert: HighP95Latency
        expr: job:http_duration:p95 > 1
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "P95 latency {{ $value }}s for {{ $labels.job }}"

  - name: resources
    rules:
      - alert: HighCPU
        expr: instance:node_cpu:utilization > 80
        for: 5m
        labels: { severity: warning }
        annotations:
          summary: "CPU {{ $value }}% on {{ $labels.instance }}"

      - alert: HighMemory
        expr: instance:node_memory:utilization > 85
        for: 5m
        labels: { severity: warning }
        annotations:
          summary: "Memory {{ $value }}% on {{ $labels.instance }}"

      - alert: DiskSpaceLow
        expr: instance:node_disk:utilization > 90
        for: 5m
        labels: { severity: critical }
        annotations:
          summary: "Disk {{ $value }}% on {{ $labels.instance }}"
```

### Alert Severity Guide

| Severity | Threshold | Response |
|----------|-----------|----------|
| `critical` | Service down, data loss risk | Page on-call immediately |
| `warning` | Degraded, approaching limit | Investigate within hours |
| `info` | Notable but not urgent | Review in next business day |

## Validation

```bash
# Validate config syntax
promtool check config prometheus.yml

# Validate rule files
promtool check rules /etc/prometheus/rules/*.yml

# Test a query
promtool query instant http://localhost:9090 'up'

# Reload config without restart
curl -X POST http://localhost:9090/-/reload
```

## Best Practices

| Practice | Detail |
|----------|--------|
| Naming: `prefix_name_unit` | Snake_case, `_total` for counters, `_seconds`/`_bytes` for units |
| Scrape intervals 15–60s | Shorter wastes resources and storage |
| Recording rules for dashboards | Pre-compute anything queried repeatedly |
| Monitor Prometheus itself | `prometheus_tsdb_*`, `scrape_duration_seconds` |
| HA deployment | 2+ instances scraping same targets |
| Retention planning | Match `--storage.tsdb.retention.time` to disk capacity |
| Federation for scale | Global Prometheus aggregates from regional instances |
| Long-term storage | Thanos or Cortex for >30d retention |

## Troubleshooting Quick Reference

| Problem | Diagnosis | Fix |
|---------|-----------|-----|
| Target shows `DOWN` | Check `/targets` page for error | Fix firewall, verify endpoint, check TLS |
| Metrics missing | Query `up{job="x"}` | Verify scrape config, check `/metrics` endpoint |
| High cardinality | `prometheus_tsdb_head_series` growing | Drop high-cardinality labels with `metric_relabel_configs` |
| Storage filling up | Check `prometheus_tsdb_storage_*` | Reduce retention, add disk, enable compaction |
| Slow queries | Check `prometheus_engine_query_duration_seconds` | Add recording rules, reduce range, limit series |
| Config not applied | Check `prometheus_config_last_reload_successful` | Fix syntax, POST `/-/reload` |

## NEVER Do

| Anti-Pattern | Why | Do Instead |
|-------------|-----|------------|
| Scrape interval < 5s | Overwhelms targets and storage | Use 15–60s intervals |
| High-cardinality labels (user ID, request ID) | Explodes TSDB series count | Use logs for high-cardinality data |
| Alert without `for` duration | Fires on transient spikes | Always set `for: 1m` minimum |
| Skip recording rules | Dashboards compute expensive queries every load | Pre-compute with recording rules |
| Store secrets in prometheus.yml | Config often in Git | Use file-based secrets or env substitution |
| Ignore `up` metric | Miss targets silently going down | Alert on `up == 0` for all jobs |
| Single Prometheus instance in prod | Single point of failure | Run 2+ replicas with shared targets |
| Unbounded retention | Disk fills, Prometheus crashes | Set explicit `--storage.tsdb.retention.time` |

## Templates

| Template | Description |
|----------|-------------|
| [templates/prometheus.yml](templates/prometheus.yml) | Full config with static, file-based, and K8s discovery |
| [templates/alert-rules.yml](templates/alert-rules.yml) | 25+ alert rules by category |
| [templates/recording-rules.yml](templates/recording-rules.yml) | Pre-computed metrics for HTTP, latency, resources, SLOs |

## [Additional Markdown]

### README.md

# Prometheus

Production Prometheus setup covering scrape configuration, service discovery, recording rules, alert rules, and operational best practices for infrastructure and application monitoring.

## What's Inside

- Core prometheus.yml configuration (scrape intervals, external labels, alertmanager)
- Service discovery methods (static, file-based, Kubernetes pods, Consul, EC2)
- Recording rules for pre-computing expensive queries
- Alert rules by category (availability, resources) with severity guide
- Kubernetes installation via Helm
- Naming conventions for metrics and recording rules
- Validation commands (promtool, config reload)
- Best practices (HA deployment, retention planning, federation, long-term storage)
- Troubleshooting quick reference
- Template files (prometheus.yml, alert-rules.yml, recording-rules.yml)

## When to Use

- Setting up metrics collection for new services
- Configuring service discovery (Kubernetes, file-based, static)
- Creating recording rules for dashboard performance
- Designing SLO-based alert rules
- Production deployment with HA and retention planning
- Troubleshooting scraping issues

## Installation

```bash
npx add https://github.com/wpank/ai/tree/main/skills/devops/prometheus
```

### OpenClaw / Moltbot / Clawbot

```bash
npx clawhub@latest install prometheus
```

### Manual Installation

#### Cursor (per-project)

From your project root:

```bash
mkdir -p .cursor/skills
cp -r ~/.ai-skills/skills/devops/prometheus .cursor/skills/prometheus
```

#### Cursor (global)

```bash
mkdir -p ~/.cursor/skills
cp -r ~/.ai-skills/skills/devops/prometheus ~/.cursor/skills/prometheus
```

#### Claude Code (per-project)

From your project root:

```bash
mkdir -p .claude/skills
cp -r ~/.ai-skills/skills/devops/prometheus .claude/skills/prometheus
```

#### Claude Code (global)

```bash
mkdir -p ~/.claude/skills
cp -r ~/.ai-skills/skills/devops/prometheus ~/.claude/skills/prometheus
```

---

Part of the [DevOps](..) skill category.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wpank",
  "slug": "prometheus-devops",
  "displayName": "Prometheus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770727486856,
    "commit": "https://github.com/openclaw/skills/commit/847640f332e7dc324c4eb047deca32d26db94fb2"
  },
  "history": []
}
```

### templates/alert-rules.yml

```yaml
# =============================================================================
# Prometheus Alert Rules Template
# =============================================================================
#
# Production-ready alert rules organized by severity and category.
# Copy this file to /etc/prometheus/rules/alert_rules.yml and customize
# thresholds for your environment.
#
# Usage:
#   1. Copy to your Prometheus rules directory
#   2. Adjust thresholds (marked with # CUSTOMIZE comments)
#   3. Validate: promtool check rules alert_rules.yml
#   4. Reload Prometheus: curl -X POST http://localhost:9090/-/reload
#
# Severity Levels:
#   critical — Immediate action required, service is down or data loss imminent
#   warning  — Investigate soon, degraded performance or approaching limits
#   info     — Awareness, no immediate action needed
#
# =============================================================================

# ---------- Service Availability ----------
# Monitors whether services are reachable and responding.

groups:
  - name: availability
    interval: 30s
    rules:
      # Service instance is completely unreachable
      - alert: ServiceDown
        expr: up == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Service {{ $labels.job }}/{{ $labels.instance }} is down"
          description: >
            {{ $labels.job }} on {{ $labels.instance }} has been
            unreachable for more than 1 minute.
          runbook_url: "https://wiki.example.com/runbooks/service-down"

      # Multiple instances of a service are down
      - alert: HighInstanceFailureRate
        expr: |
          (count by (job) (up == 0) / count by (job) (up)) > 0.5
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "More than 50% of {{ $labels.job }} instances are down"
          description: >
            {{ $value | humanizePercentage }} of {{ $labels.job }} instances
            are unreachable.

      # Prometheus scrape is failing for a target
      - alert: ScrapeFailing
        expr: |
          up == 0
          and on(job, instance)
          (time() - prometheus_target_last_scrape_timestamp_seconds > 120)
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Scrape failing for {{ $labels.instance }}"
          description: >
            Prometheus cannot scrape {{ $labels.job }}/{{ $labels.instance }}.
            Last successful scrape was over 2 minutes ago.

# ---------- HTTP Error Rates ----------
# Monitors application error rates and SLOs.

  - name: http_errors
    interval: 30s
    rules:
      # High 5xx error rate
      - alert: HighErrorRate
        expr: |
          (
            sum by (job) (rate(http_requests_total{status=~"5.."}[5m]))
            /
            sum by (job) (rate(http_requests_total[5m]))
          ) > 0.05
        for: 5m                                    # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "High error rate for {{ $labels.job }}"
          description: >
            Error rate is {{ $value | humanizePercentage }}
            (threshold: 5%).

      # Very high error rate — likely an outage
      - alert: CriticalErrorRate
        expr: |
          (
            sum by (job) (rate(http_requests_total{status=~"5.."}[5m]))
            /
            sum by (job) (rate(http_requests_total[5m]))
          ) > 0.25
        for: 2m                                    # CUSTOMIZE: duration
        labels:
          severity: critical
        annotations:
          summary: "Critical error rate for {{ $labels.job }}"
          description: >
            Error rate is {{ $value | humanizePercentage }}
            (threshold: 25%). Likely outage.

      # High 4xx rate — possible bad deployment or attack
      - alert: HighClientErrorRate
        expr: |
          (
            sum by (job) (rate(http_requests_total{status=~"4.."}[5m]))
            /
            sum by (job) (rate(http_requests_total[5m]))
          ) > 0.20
        for: 10m                                   # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "High client error rate for {{ $labels.job }}"
          description: >
            Client error (4xx) rate is {{ $value | humanizePercentage }}.
            Check for bad deployments or bot traffic.

# ---------- Latency ----------
# Monitors response time and throughput.

  - name: latency
    interval: 30s
    rules:
      # P95 latency above threshold
      - alert: HighLatencyP95
        expr: |
          histogram_quantile(0.95,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          ) > 1.0
        for: 5m                                    # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "High P95 latency for {{ $labels.job }}"
          description: >
            P95 latency is {{ $value | humanizeDuration }}
            (threshold: 1s).

      # P99 latency very high — tail latency problem
      - alert: HighLatencyP99
        expr: |
          histogram_quantile(0.99,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          ) > 5.0
        for: 5m                                    # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "Very high P99 latency for {{ $labels.job }}"
          description: >
            P99 latency is {{ $value | humanizeDuration }}
            (threshold: 5s). Investigate tail latency.

      # Zero requests — service may be unreachable or misconfigured
      - alert: NoTraffic
        expr: |
          sum by (job) (rate(http_requests_total[5m])) == 0
          and on(job) up == 1
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "No traffic to {{ $labels.job }}"
          description: >
            {{ $labels.job }} is up but receiving zero requests.
            Check load balancer configuration.

# ---------- Resource Utilization ----------
# Monitors CPU, memory, and disk usage.

  - name: resources
    interval: 1m
    rules:
      # CPU utilization high
      - alert: HighCPUUsage
        expr: |
          100 - (avg by (instance) (
            rate(node_cpu_seconds_total{mode="idle"}[5m])
          ) * 100) > 80
        for: 10m                                   # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "High CPU usage on {{ $labels.instance }}"
          description: "CPU usage is {{ $value | humanize }}% (threshold: 80%)."

      # CPU critically high — risk of OOM or process kills
      - alert: CriticalCPUUsage
        expr: |
          100 - (avg by (instance) (
            rate(node_cpu_seconds_total{mode="idle"}[5m])
          ) * 100) > 95
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Critical CPU usage on {{ $labels.instance }}"
          description: "CPU usage is {{ $value | humanize }}% (threshold: 95%)."

      # Memory utilization high
      - alert: HighMemoryUsage
        expr: |
          (1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100 > 85
        for: 10m                                   # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "High memory usage on {{ $labels.instance }}"
          description: "Memory usage is {{ $value | humanize }}% (threshold: 85%)."

      # Memory critically high — OOM kill imminent
      - alert: CriticalMemoryUsage
        expr: |
          (1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100 > 95
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Critical memory usage on {{ $labels.instance }}"
          description: >
            Memory usage is {{ $value | humanize }}%.
            OOM kills likely imminent. Scale up or investigate leaks.

      # Disk space low
      - alert: DiskSpaceLow
        expr: |
          (1 - (node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}
            / node_filesystem_size_bytes{fstype!~"tmpfs|overlay"})) * 100 > 85
        for: 10m                                   # CUSTOMIZE: duration
        labels:
          severity: warning
        annotations:
          summary: "Low disk space on {{ $labels.instance }}:{{ $labels.mountpoint }}"
          description: "Disk usage is {{ $value | humanize }}% (threshold: 85%)."

      # Disk space critical — less than 5% remaining
      - alert: DiskSpaceCritical
        expr: |
          (1 - (node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}
            / node_filesystem_size_bytes{fstype!~"tmpfs|overlay"})) * 100 > 95
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Critical disk space on {{ $labels.instance }}:{{ $labels.mountpoint }}"
          description: >
            Disk usage is {{ $value | humanize }}%. Less than 5% remaining.
            Service may crash from disk exhaustion.

      # Disk will fill up within 4 hours (predictive)
      - alert: DiskFillingUp
        expr: |
          predict_linear(
            node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}[6h], 4 * 3600
          ) < 0
        for: 30m
        labels:
          severity: warning
        annotations:
          summary: "Disk on {{ $labels.instance }} predicted to fill within 4 hours"
          description: >
            Based on current growth rate, {{ $labels.mountpoint }} on
            {{ $labels.instance }} will run out of space within 4 hours.

# ---------- Container / Kubernetes ----------
# Monitors container-level resources (when running on K8s or Docker).

  - name: containers
    interval: 30s
    rules:
      # Container restarting frequently
      - alert: ContainerRestarting
        expr: |
          increase(kube_pod_container_status_restarts_total[1h]) > 5
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Container {{ $labels.container }} restarting frequently"
          description: >
            Container {{ $labels.container }} in pod {{ $labels.pod }}
            has restarted {{ $value | humanize }} times in the last hour.

      # Pod in CrashLoopBackOff
      - alert: PodCrashLooping
        expr: |
          kube_pod_container_status_waiting_reason{reason="CrashLoopBackOff"} == 1
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Pod {{ $labels.pod }} is crash looping"
          description: >
            Container {{ $labels.container }} in pod {{ $labels.pod }}
            (namespace: {{ $labels.namespace }}) is in CrashLoopBackOff.

      # Pod pending for too long (scheduling issue)
      - alert: PodPending
        expr: |
          kube_pod_status_phase{phase="Pending"} == 1
        for: 15m
        labels:
          severity: warning
        annotations:
          summary: "Pod {{ $labels.pod }} stuck in Pending state"
          description: >
            Pod {{ $labels.pod }} in namespace {{ $labels.namespace }}
            has been Pending for more than 15 minutes.
            Check node resources and scheduling constraints.

      # Container near CPU limit
      - alert: ContainerCPUThrottling
        expr: |
          (
            sum by (namespace, pod, container) (
              rate(container_cpu_cfs_throttled_periods_total[5m])
            )
            /
            sum by (namespace, pod, container) (
              rate(container_cpu_cfs_periods_total[5m])
            )
          ) > 0.5
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Container {{ $labels.container }} is CPU throttled"
          description: >
            Container {{ $labels.container }} in pod {{ $labels.pod }}
            is being throttled {{ $value | humanizePercentage }} of the time.
            Consider increasing CPU limits.

      # Container near memory limit
      - alert: ContainerMemoryNearLimit
        expr: |
          (
            container_memory_working_set_bytes
            /
            container_spec_memory_limit_bytes
          ) > 0.9
          and container_spec_memory_limit_bytes > 0
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Container {{ $labels.container }} near memory limit"
          description: >
            Container {{ $labels.container }} in pod {{ $labels.pod }}
            is using {{ $value | humanizePercentage }} of its memory limit.
            OOMKill risk.

# ---------- Prometheus Self-Monitoring ----------
# Monitors Prometheus's own health.

  - name: prometheus
    interval: 1m
    rules:
      # Prometheus is using too much memory
      - alert: PrometheusHighMemory
        expr: |
          process_resident_memory_bytes{job="prometheus"}
            / 1024 / 1024 / 1024 > 8
        for: 10m                                   # CUSTOMIZE: threshold (GB)
        labels:
          severity: warning
        annotations:
          summary: "Prometheus using {{ $value | humanize }}GB memory"
          description: >
            Prometheus memory usage exceeds 8GB. Consider reducing
            cardinality, retention, or scrape targets.

      # Too many time series
      - alert: PrometheusHighCardinality
        expr: |
          prometheus_tsdb_head_series > 2000000
        for: 10m                                   # CUSTOMIZE: threshold
        labels:
          severity: warning
        annotations:
          summary: "Prometheus has {{ $value | humanize }} active time series"
          description: >
            High cardinality may cause performance issues.
            Review metrics labels for unbounded values.

      # Rule evaluation taking too long
      - alert: PrometheusRuleEvaluationSlow
        expr: |
          prometheus_rule_group_last_duration_seconds > 30
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Prometheus rule evaluation slow for {{ $labels.rule_group }}"
          description: >
            Rule group {{ $labels.rule_group }} took {{ $value | humanizeDuration }}
            to evaluate. Review recording rules for expensive queries.

      # Scrape duration too long
      - alert: PrometheusSlowScrape
        expr: |
          prometheus_target_scrape_duration_seconds > 30
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Slow scrape for {{ $labels.job }}/{{ $labels.instance }}"
          description: >
            Scrape duration is {{ $value | humanizeDuration }}.
            Target may be overloaded or returning too many metrics.
```

### templates/prometheus.yml

```yaml
# =============================================================================
# Prometheus Configuration Template
# =============================================================================
#
# Complete prometheus.yml with all major configuration sections.
# Copy this file and customize for your environment.
#
# Usage:
#   1. Copy to /etc/prometheus/prometheus.yml
#   2. Replace placeholder values (marked with CUSTOMIZE)
#   3. Remove scrape_configs sections you don't need
#   4. Validate: promtool check config prometheus.yml
#   5. Start: prometheus --config.file=prometheus.yml
#
# Sections:
#   global          — Default scrape and evaluation intervals
#   alerting        — AlertManager connection
#   rule_files      — Recording and alert rule file paths
#   scrape_configs  — What to scrape and how
#
# =============================================================================

# ---------- Global Configuration ----------

global:
  # How often to scrape targets by default.
  # Individual jobs can override this.
  scrape_interval: 15s                             # CUSTOMIZE: 15s-60s typical

  # How often to evaluate recording and alerting rules.
  evaluation_interval: 15s

  # Timeout for scrape requests. Increase for slow targets.
  scrape_timeout: 10s

  # Labels added to all time series and alerts.
  # Useful for identifying the source in multi-cluster setups.
  external_labels:
    cluster: "production"                          # CUSTOMIZE: cluster name
    region: "us-west-2"                            # CUSTOMIZE: region
    environment: "prod"                            # CUSTOMIZE: environment

# ---------- Alertmanager Connection ----------

alerting:
  alertmanagers:
    - static_configs:
        - targets:
            - "alertmanager:9093"                  # CUSTOMIZE: alertmanager address
      # Timeout for sending alerts
      timeout: 10s

# ---------- Rule Files ----------
# Paths to recording rules and alert rules.
# Supports glob patterns for loading multiple files.

rule_files:
  - /etc/prometheus/rules/recording_rules.yml
  - /etc/prometheus/rules/alert_rules.yml
  # - /etc/prometheus/rules/*.yml                  # Or load all .yml files

# ---------- Scrape Configurations ----------

scrape_configs:

  # --------------------------------------------------
  # Prometheus Self-Monitoring
  # --------------------------------------------------
  # Always monitor Prometheus itself to detect issues.
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  # --------------------------------------------------
  # Node Exporter (Host Metrics)
  # --------------------------------------------------
  # Collects CPU, memory, disk, and network metrics from hosts.
  # Install: https://github.com/prometheus/node_exporter
  - job_name: "node-exporter"
    static_configs:
      - targets:                                   # CUSTOMIZE: your hosts
          - "node1:9100"
          - "node2:9100"
          - "node3:9100"

    # Extract clean instance name from address (remove port)
    relabel_configs:
      - source_labels: [__address__]
        target_label: instance
        regex: "([^:]+)(:[0-9]+)?"
        replacement: "${1}"

  # --------------------------------------------------
  # Application Metrics (Static)
  # --------------------------------------------------
  # Direct scraping of application /metrics endpoints.
  # Use this for non-Kubernetes deployments.
  - job_name: "my-app"                             # CUSTOMIZE: job name
    static_configs:
      - targets:                                   # CUSTOMIZE: your app hosts
          - "app1.example.com:8080"
          - "app2.example.com:8080"
        labels:
          service: "api"                           # CUSTOMIZE: service label

    metrics_path: "/metrics"                       # CUSTOMIZE: if non-standard
    scheme: "http"                                 # CUSTOMIZE: http or https

    # Uncomment for HTTPS with client certificates
    # scheme: "https"
    # tls_config:
    #   ca_file: /etc/prometheus/certs/ca.crt
    #   cert_file: /etc/prometheus/certs/client.crt
    #   key_file: /etc/prometheus/certs/client.key

    # Uncomment for basic auth
    # basic_auth:
    #   username: "prometheus"
    #   password_file: /etc/prometheus/secrets/app_password

  # --------------------------------------------------
  # File-Based Service Discovery
  # --------------------------------------------------
  # Prometheus watches JSON/YAML files for target changes.
  # Good for dynamic environments without Kubernetes.
  # Targets file format:
  #   [{"targets": ["host:port"], "labels": {"key": "value"}}]
  - job_name: "file-sd"
    file_sd_configs:
      - files:
          - /etc/prometheus/targets/*.json
          - /etc/prometheus/targets/*.yml
        refresh_interval: 5m                       # CUSTOMIZE: how often to reload

  # --------------------------------------------------
  # Kubernetes Pod Discovery
  # --------------------------------------------------
  # Auto-discovers pods with prometheus.io annotations:
  #   prometheus.io/scrape: "true"
  #   prometheus.io/port: "8080"
  #   prometheus.io/path: "/metrics"
  - job_name: "kubernetes-pods"
    kubernetes_sd_configs:
      - role: pod

    relabel_configs:
      # Only scrape pods with prometheus.io/scrape=true
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true

      # Use custom metrics path if specified
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)

      # Use custom port if specified
      - source_labels:
          [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__

      # Use custom scheme if specified (http/https)
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scheme]
        action: replace
        target_label: __scheme__
        regex: (https?)

      # Add namespace label
      - source_labels: [__meta_kubernetes_namespace]
        action: replace
        target_label: namespace

      # Add pod name label
      - source_labels: [__meta_kubernetes_pod_name]
        action: replace
        target_label: pod

      # Add node name label
      - source_labels: [__meta_kubernetes_pod_node_name]
        action: replace
        target_label: node

  # --------------------------------------------------
  # Kubernetes Service Discovery
  # --------------------------------------------------
  # Auto-discovers services with prometheus.io annotations.
  - job_name: "kubernetes-services"
    kubernetes_sd_configs:
      - role: service

    relabel_configs:
      - source_labels:
          [__meta_kubernetes_service_annotation_prometheus_io_scrape]
        action: keep
        regex: true

      - source_labels:
          [__meta_kubernetes_service_annotation_prometheus_io_scheme]
        action: replace
        target_label: __scheme__
        regex: (https?)

      - source_labels:
          [__meta_kubernetes_service_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)

      - source_labels:
          [__address__,
           __meta_kubernetes_service_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__

      - source_labels: [__meta_kubernetes_namespace]
        action: replace
        target_label: namespace

      - source_labels: [__meta_kubernetes_service_name]
        action: replace
        target_label: service

  # --------------------------------------------------
  # cAdvisor (Container Metrics)
  # --------------------------------------------------
  # Container CPU, memory, network, and disk I/O metrics.
  # On Kubernetes, kubelet exposes cAdvisor at :10250/metrics/cadvisor.
  # For Docker, run cAdvisor as a container.
  # Uncomment the section that matches your setup.

  # Docker cAdvisor:
  # - job_name: "cadvisor"
  #   static_configs:
  #     - targets: ["cadvisor:8080"]

  # Kubernetes kubelet cAdvisor:
  # - job_name: "kubelet-cadvisor"
  #   kubernetes_sd_configs:
  #     - role: node
  #   scheme: https
  #   tls_config:
  #     ca_file: /var/run/secrets/kubernetes.io/serviceaccount/ca.crt
  #   bearer_token_file: /var/run/secrets/kubernetes.io/serviceaccount/token
  #   metrics_path: /metrics/cadvisor
  #   relabel_configs:
  #     - action: labelmap
  #       regex: __meta_kubernetes_node_label_(.+)

# ---------- Remote Write (Optional) ----------
# Send metrics to long-term storage (Thanos, Cortex, Mimir, Grafana Cloud).
# Uncomment and configure for your storage backend.

# remote_write:
#   - url: "http://thanos-receive:19291/api/v1/receive"   # CUSTOMIZE
#     queue_config:
#       max_shards: 10
#       max_samples_per_send: 5000
#       batch_send_deadline: 5s

# ---------- Storage Configuration ----------
# Configured via CLI flags, not prometheus.yml.
# Common flags:
#   --storage.tsdb.path=/prometheus                  # Data directory
#   --storage.tsdb.retention.time=30d                # CUSTOMIZE: retention period
#   --storage.tsdb.retention.size=50GB               # CUSTOMIZE: max disk usage
#   --storage.tsdb.wal-compression                   # Enable WAL compression
```

### templates/recording-rules.yml

```yaml
# =============================================================================
# Prometheus Recording Rules Template
# =============================================================================
#
# Pre-computed metrics for frequently queried expressions. Recording rules
# reduce query latency and cost for dashboards and alerts.
#
# Usage:
#   1. Copy to /etc/prometheus/rules/recording_rules.yml
#   2. Adjust job names and labels for your environment
#   3. Validate: promtool check rules recording_rules.yml
#   4. Reload Prometheus: curl -X POST http://localhost:9090/-/reload
#
# Naming Convention:
#   level:metric:operations
#   - level: aggregation level (job, instance, namespace, cluster)
#   - metric: base metric name
#   - operations: applied functions (rate5m, ratio, p95, total)
#
#   Examples:
#     job:http_requests:rate5m
#     instance:node_cpu:utilization
#     namespace:container_memory:usage_bytes
#
# =============================================================================

# ---------- HTTP Request Metrics ----------
# Pre-compute common HTTP metrics used by dashboards and alerts.

groups:
  - name: http_request_rules
    interval: 15s
    rules:
      # ---- Request Rate ----

      # Total request rate per job (all status codes)
      - record: job:http_requests:rate5m
        expr: sum by (job) (rate(http_requests_total[5m]))

      # Request rate per job and status code
      - record: job:http_requests_by_status:rate5m
        expr: sum by (job, status) (rate(http_requests_total[5m]))

      # Request rate per job and method
      - record: job:http_requests_by_method:rate5m
        expr: sum by (job, method) (rate(http_requests_total[5m]))

      # ---- Error Rates ----

      # 5xx error rate per job
      - record: job:http_requests_errors:rate5m
        expr: sum by (job) (rate(http_requests_total{status=~"5.."}[5m]))

      # Error rate as a percentage (used by alerts and SLO dashboards)
      - record: job:http_requests_error_rate:ratio5m
        expr: |
          (
            job:http_requests_errors:rate5m
            /
            job:http_requests:rate5m
          )

      # 4xx client error rate per job
      - record: job:http_requests_client_errors:rate5m
        expr: sum by (job) (rate(http_requests_total{status=~"4.."}[5m]))

      # ---- Latency ----

      # P50 latency per job
      - record: job:http_request_duration:p50
        expr: |
          histogram_quantile(0.50,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          )

      # P90 latency per job
      - record: job:http_request_duration:p90
        expr: |
          histogram_quantile(0.90,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          )

      # P95 latency per job
      - record: job:http_request_duration:p95
        expr: |
          histogram_quantile(0.95,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          )

      # P99 latency per job
      - record: job:http_request_duration:p99
        expr: |
          histogram_quantile(0.99,
            sum by (job, le) (rate(http_request_duration_seconds_bucket[5m]))
          )

      # Average request duration per job
      - record: job:http_request_duration:avg5m
        expr: |
          (
            sum by (job) (rate(http_request_duration_seconds_sum[5m]))
            /
            sum by (job) (rate(http_request_duration_seconds_count[5m]))
          )

# ---------- Node / Infrastructure Metrics ----------
# Pre-compute resource utilization metrics for node-exporter data.

  - name: node_resource_rules
    interval: 30s
    rules:
      # ---- CPU ----

      # CPU utilization percentage per instance
      - record: instance:node_cpu:utilization
        expr: |
          100 - (
            avg by (instance) (
              rate(node_cpu_seconds_total{mode="idle"}[5m])
            ) * 100
          )

      # CPU utilization by mode (for breakdown charts)
      - record: instance:node_cpu_by_mode:rate5m
        expr: |
          avg by (instance, mode) (
            rate(node_cpu_seconds_total[5m])
          ) * 100

      # ---- Memory ----

      # Memory utilization percentage per instance
      - record: instance:node_memory:utilization
        expr: |
          (1 - (
            node_memory_MemAvailable_bytes
            /
            node_memory_MemTotal_bytes
          )) * 100

      # Memory used bytes (for absolute dashboards)
      - record: instance:node_memory:used_bytes
        expr: |
          node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes

      # ---- Disk ----

      # Disk utilization percentage per instance and mountpoint
      - record: instance:node_disk:utilization
        expr: |
          (1 - (
            node_filesystem_avail_bytes{fstype!~"tmpfs|overlay"}
            /
            node_filesystem_size_bytes{fstype!~"tmpfs|overlay"}
          )) * 100

      # Disk I/O utilization (busy percentage)
      - record: instance:node_disk_io:utilization
        expr: |
          rate(node_disk_io_time_seconds_total[5m]) * 100

      # Disk read/write throughput
      - record: instance:node_disk:read_bytes_rate5m
        expr: rate(node_disk_read_bytes_total[5m])

      - record: instance:node_disk:write_bytes_rate5m
        expr: rate(node_disk_written_bytes_total[5m])

      # ---- Network ----

      # Network receive throughput per instance
      - record: instance:node_network:receive_bytes_rate5m
        expr: |
          sum by (instance) (
            rate(node_network_receive_bytes_total{device!~"lo|veth.*|docker.*|br-.*"}[5m])
          )

      # Network transmit throughput per instance
      - record: instance:node_network:transmit_bytes_rate5m
        expr: |
          sum by (instance) (
            rate(node_network_transmit_bytes_total{device!~"lo|veth.*|docker.*|br-.*"}[5m])
          )

# ---------- Kubernetes Container Metrics ----------
# Pre-compute container-level metrics from cAdvisor / kubelet.

  - name: kubernetes_container_rules
    interval: 30s
    rules:
      # ---- Container CPU ----

      # CPU usage rate per pod and container
      - record: namespace:container_cpu:usage_rate5m
        expr: |
          sum by (namespace, pod, container) (
            rate(container_cpu_usage_seconds_total[5m])
          )

      # CPU usage as percentage of limit
      - record: namespace:container_cpu:limit_utilization
        expr: |
          (
            sum by (namespace, pod, container) (
              rate(container_cpu_usage_seconds_total[5m])
            )
            /
            sum by (namespace, pod, container) (
              container_spec_cpu_quota / container_spec_cpu_period
            )
          ) * 100

      # CPU throttling percentage
      - record: namespace:container_cpu:throttle_rate
        expr: |
          (
            sum by (namespace, pod, container) (
              rate(container_cpu_cfs_throttled_periods_total[5m])
            )
            /
            sum by (namespace, pod, container) (
              rate(container_cpu_cfs_periods_total[5m])
            )
          )

      # ---- Container Memory ----

      # Memory working set per pod and container
      - record: namespace:container_memory:working_set_bytes
        expr: |
          sum by (namespace, pod, container) (
            container_memory_working_set_bytes
          )

      # Memory usage as percentage of limit
      - record: namespace:container_memory:limit_utilization
        expr: |
          (
            sum by (namespace, pod, container) (
              container_memory_working_set_bytes
            )
            /
            sum by (namespace, pod, container) (
              container_spec_memory_limit_bytes
            )
          ) * 100

      # ---- Namespace Aggregates ----

      # Total CPU usage per namespace
      - record: namespace:cpu:usage_rate5m
        expr: |
          sum by (namespace) (
            rate(container_cpu_usage_seconds_total[5m])
          )

      # Total memory usage per namespace
      - record: namespace:memory:working_set_bytes
        expr: |
          sum by (namespace) (
            container_memory_working_set_bytes
          )

# ---------- SLO / Availability Metrics ----------
# Pre-compute availability and SLO-related metrics.

  - name: slo_rules
    interval: 30s
    rules:
      # Availability over 5-minute window
      - record: job:availability:ratio5m
        expr: |
          1 - job:http_requests_error_rate:ratio5m

      # Availability over 1-hour window (for SLO dashboards)
      - record: job:availability:ratio1h
        expr: |
          1 - (
            sum by (job) (increase(http_requests_total{status=~"5.."}[1h]))
            /
            sum by (job) (increase(http_requests_total[1h]))
          )

      # Availability over 24-hour window
      - record: job:availability:ratio24h
        expr: |
          1 - (
            sum by (job) (increase(http_requests_total{status=~"5.."}[24h]))
            /
            sum by (job) (increase(http_requests_total[24h]))
          )

      # Error budget remaining (for 99.9% SLO target)
      # Positive = budget remaining, negative = budget exhausted
      - record: job:error_budget:remaining_ratio
        expr: |
          1 - (
            (1 - job:availability:ratio24h)
            /
            (1 - 0.999)
          )
```

