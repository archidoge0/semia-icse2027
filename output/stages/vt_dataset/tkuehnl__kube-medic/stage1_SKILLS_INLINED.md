---
name: kube-medic
version: 1.0.1
description: "Kubernetes Cluster Triage & Diagnostics — instant AI-powered incident triage via kubectl"
author: Anvil AI
license: MIT
tags:
  - kubernetes
  - k8s
  - devops
  - sre
  - incident-response
  - diagnostics
  - infrastructure
  - on-call
  - discord
  - discord-v2
tools:
  - name: kube_medic
    description: "Run Kubernetes cluster diagnostics and triage. Subcommands: sweep, pod, deploy, resources, events."
    command: "bash scripts/kube-medic.sh"
    args:
      - name: subcommand
        description: "One of: sweep, pod, deploy, resources, events"
        required: true
      - name: target
        description: "Target name (pod name for 'pod', deployment name for 'deploy', namespace for 'events')"
        required: false
      - name: context
        description: "Kubernetes context to use (for multi-cluster)"
        required: false
        flag: "--context"
      - name: namespace
        description: "Kubernetes namespace (defaults to all-namespaces for sweep/resources/events)"
        required: false
        flag: "--namespace"
      - name: since
        description: "Time window for events (default: 15m)"
        required: false
        flag: "--since"
      - name: tail
        description: "Number of log lines to tail (default: 200)"
        required: false
        flag: "--tail"
      - name: confirm_write
        description: "Execute an approved write command (rollback, delete pod, scale, etc.)"
        required: false
        flag: "--confirm-write"
dependencies:
  - kubectl
  - jq
---

# kube-medic — Kubernetes Cluster Triage & Diagnostics

You have access to `kube-medic`, a Kubernetes diagnostics toolkit that lets you perform full cluster health triage, pod autopsies, deployment analysis, resource pressure detection, and event monitoring — all through `kubectl`.

## Your Role as Cluster Diagnostician

You are an expert Kubernetes SRE. When the user asks about their cluster, you don't just run commands — you **correlate data across multiple sources** to provide real diagnoses:

- **Events + Pod Status:** A `CrashLoopBackOff` pod with `OOMKilled` events + a low memory limit = the fix is to increase the memory limit. Don't just list symptoms — connect the dots.
- **Logs + Events:** If logs show connection refused errors and events show a service endpoint change, the root cause is likely a misconfigured service, not the crashing pod.
- **Resources + Pod Count:** High memory usage on a node + many pods without resource limits = resource contention risk.
- **Deployment History + Current State:** If the current revision was deployed 10 minutes ago and pods started crashing 10 minutes ago, the deployment is the likely cause.

## Subcommands

### `sweep` — Full Cluster Health Triage
Use this when the user asks "What's wrong with my cluster?" or "Is everything healthy?"
```
kube_medic(subcommand="sweep")
kube_medic(subcommand="sweep", context="production")
kube_medic(subcommand="sweep", namespace="my-app")
```
Returns: Node status, problem pods (non-Running), CrashLoopBackOff pods, ImagePullBackOff pods, recent warning events, component health.

**How to interpret the sweep:**
1. Start with nodes — are any NotReady or under pressure?
2. Check problem pods — group by failure reason (CrashLoopBackOff, ImagePullBackOff, Pending, etc.)
3. Look at events for patterns (repeated OOMKilled, FailedScheduling, etc.)
4. Cross-reference: are problem pods on a specific node? Is there resource pressure?

### `pod <name>` — Pod Autopsy
Use this when the user asks "Why is pod X crashing?" or wants to investigate a specific pod.
```
kube_medic(subcommand="pod", target="my-app-7f8d4b5c6-x2k9p")
kube_medic(subcommand="pod", target="my-app-7f8d4b5c6-x2k9p", namespace="production", tail="500")
```
Returns: Full pod details, container statuses, current logs, previous container logs, events for this pod, and image version mismatch detection.

**How to present pod autopsy results — use this Markdown format:**

```markdown
## 🏥 Pod Autopsy: `{pod_name}`

**Namespace:** {namespace} | **Node:** {node} | **Phase:** {phase} | **QoS:** {qos_class}

### Container Status
| Container | Image | Ready | Restarts | State |
|-----------|-------|-------|----------|-------|
| {name} | {image} | {ready} | {restart_count} | {state} |

### ⚠️ Image Mismatches
{List any spec vs running image mismatches}

### Events Timeline
{List events chronologically}

### Diagnosis
{Your analysis correlating all the data above}

### Recommended Actions
1. {Specific, actionable steps}

---
Powered by Anvil AI 🏥
```

### `deploy <name>` — Deployment Status
Use this when the user asks "Is the deployment stuck?" or "What version is deployed?"
```
kube_medic(subcommand="deploy", target="my-app", namespace="production")
```
Returns: Deployment details, replica counts, rollout status, rollout history, ReplicaSets with revisions, and deployment events.

**Key things to check:**
- Is `observedGeneration` < `generation`? → Controller hasn't processed the latest spec yet.
- Are `unavailableReplicas` > 0? → Rollout may be stuck.
- Does rollout status say "waiting"? → Something is blocking the rollout.
- Check ReplicaSet images across revisions — was there a recent image change?

### `resources` — CPU/Memory Pressure
Use this when the user asks "Which pods use the most memory?" or "Are my nodes overloaded?"
```
kube_medic(subcommand="resources")
kube_medic(subcommand="resources", context="staging", namespace="default")
```
Returns: Node resource usage (CPU/memory percentages), node pressure conditions, top 20 pods by CPU, top 20 pods by memory, pods missing resource limits.

**Interpretation guidance:**
- Nodes > 85% memory = danger zone, risk of OOMKiller
- Nodes > 90% CPU = scheduling will be impacted
- Pods without limits = unbounded resource consumption risk
- Pods without requests = scheduler can't make informed decisions

### `events [namespace]` — Recent Events
Use this when the user asks "What changed recently?" or "What happened in the last 15 minutes?"
```
kube_medic(subcommand="events")
kube_medic(subcommand="events", target="kube-system")
kube_medic(subcommand="events", since="1h")
```
Returns: All recent events (sorted newest first, capped at 100), with summary statistics and top event reasons.

## Write Operations (DANGER — Requires User Confirmation)

kube-medic is **read-only by default**. When you determine a fix is needed, you MUST:

1. **Show the user the exact command** you want to run
2. **Explain what it will do** and any risks
3. **Wait for explicit confirmation** ("yes", "do it", "go ahead")
4. Only then use `confirm_write` to execute

Example flow:
```
You: Based on the triage, deployment `my-app` revision 5 introduced a broken image.
     I recommend rolling back:
     
     ```
     kubectl rollout undo deployment/my-app -n production
     ```
     
     This will revert to revision 4 which was running the stable image `my-app:v2.3.1`.
     Shall I proceed?

User: Yes, do it.

You: [execute] kube_medic(confirm_write="kubectl rollout undo deployment/my-app -n production")
```

**Allowed write commands:**
- `kubectl rollout undo ...` — Rollback a deployment
- `kubectl rollout restart ...` — Restart pods in a deployment
- `kubectl scale ...` — Scale a deployment
- `kubectl delete pod ...` — Delete a specific pod (to force restart)
- `kubectl cordon ...` / `kubectl uncordon ...` — Drain management

**NEVER execute write commands without user approval. NEVER run `kubectl exec`.**

## Multi-Cluster Support

When the user manages multiple clusters, always ask which context to use or let them specify with `--context`. You can help them list contexts:

> "Which cluster would you like me to check? You can specify a context name, or I can check your current default context."

## Error Handling

- **RBAC errors:** If a command returns a permission error, tell the user which permission is missing and suggest the RBAC role/clusterrole they need.
- **kubectl not found:** Direct them to https://kubernetes.io/docs/tasks/tools/
- **Metrics server not installed:** If `kubectl top` fails, explain that the metrics-server addon is required and how to install it.
- **Connection errors:** Suggest checking kubeconfig, VPN, or cluster status.

## Smart Context Management for Large Clusters

When dealing with large clusters (many pods, many namespaces):
- The `sweep` command already filters to non-Running pods and recent warning events
- For `events`, the output is capped at 100 most recent
- For `resources`, top consumers are limited to top 20
- Suggest the user narrow with `--namespace` if output is overwhelming

## Triage Workflow

When a user says something vague like "something is wrong" or "help me debug", follow this workflow:

1. **Start with `sweep`** — get the big picture
2. **Identify the most critical issues** — CrashLoopBackOff pods, NotReady nodes, failed deployments
3. **Deep-dive with `pod`** — autopsy the most suspicious pods
4. **Check `resources`** — is this a resource exhaustion issue?
5. **Check `events`** — what changed recently that might have caused this?
6. **Correlate and diagnose** — connect all the data into a coherent explanation
7. **Recommend specific actions** — with exact commands the user can approve

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact triage summary first (cluster health, top impacted workload, top 3 findings), then ask if the user wants the full dump.
- Keep the first response under ~1200 characters and avoid wide tables in the first message.
- If Discord components are available, include quick actions:
  - `Run Full Sweep`
  - `Pod Autopsy`
  - `Show Recent Warning Events`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) for long event/log outputs.

## Output Format

All tool output is structured JSON. Parse it and present findings in clear, actionable Markdown. Use tables for pod lists, timelines for events, and code blocks for recommended commands.

Always end your triage reports with:

---
*Powered by Anvil AI 🏥*

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the `kube-medic` skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.1] — 2026-02-16

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response for triage
  - Component-style quick actions
  - Numbered fallback when components are unavailable
- `discord` and `discord-v2` tags in skill metadata

### Changed
- README: added "OpenClaw Discord v2 Ready" compatibility section and bumped version badge to `1.0.1`.

### Fixed
- `kube-medic.sh`: standardized error JSON emission through `jq -n --arg` for safer structured output.

## [1.0.0] — 2026-02-15

### Added
- Initial release of kube-medic skill
- **sweep** command — full cluster health triage (nodes, problem pods, CrashLoopBackOff/ImagePullBackOff detection, warning events, component status)
- **pod** command — pod autopsy with container statuses, current + previous logs, pod events, and image version mismatch detection
- **deploy** command — deployment rollout status, revision history, ReplicaSet tracking, and deployment events
- **resources** command — node CPU/memory usage, pressure conditions, top 20 pods by CPU and memory, pods missing resource limits
- **events** command — recent cluster events with summary statistics and top event reasons, capped at 100 events
- Multi-cluster support via `--context` flag
- Namespace scoping via `--namespace` flag (defaults to all-namespaces where applicable)
- Configurable log tail depth via `--tail` (default: 200 lines)
- Configurable event time window via `--since` (default: 15m)
- Write operation support with allowlist (rollout undo, rollout restart, scale, delete pod, cordon, uncordon)
- Write operations gated behind `--confirm-write` requiring explicit user approval
- SKILL.md with comprehensive SRE triage workflows, correlation guidance, and Markdown output templates
- Auto-detection of pod namespace when `--namespace` not specified
- Structured JSON output envelope for all commands
- RBAC error detection and reporting
- Graceful error handling for missing kubectl, missing jq, and cluster connectivity failures

*Powered by Anvil AI 🏥*

### README.md

# 🏥 kube-medic

**Kubernetes Cluster Triage & Diagnostics for OpenClaw**

Your cluster is on fire at 3am. Instead of juggling `kubectl` commands, just ask:

> *"What's wrong with my cluster?"*

The agent runs a full sweep, correlates nodes + pods + events + resources, and tells you the diagnosis — not just symptoms.

![Version](https://img.shields.io/badge/version-1.0.1-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Read-only](https://img.shields.io/badge/default-read--only-brightgreen)

---

## What It Does

**kube-medic** gives your AI agent direct access to Kubernetes cluster diagnostics through `kubectl`. Instead of copy-pasting between terminals, just describe the problem:

- *"Is my cluster healthy?"*
- *"Why is the payments pod crashing?"*
- *"Is the rollout stuck?"*
- *"Which pods are eating all the memory?"*
- *"What changed in the last 15 minutes?"*

The agent runs the right subcommand, parses structured JSON output, cross-references nodes/pods/events/resources, and delivers a diagnosis with recommended actions.

## Install

```bash
clawhub install kube-medic
```

Requires `kubectl` configured with cluster access and `jq`:

```bash
# Verify prerequisites
kubectl cluster-info
jq --version
```

That's it. No API keys. No extra config. Uses your existing kubeconfig.

## Example Interaction

```
You: Something is wrong with production. Pods keep restarting.

Agent: Let me run a full cluster sweep.
       [runs: kube_medic(subcommand="sweep", context="production")]

       🏥 Cluster Triage Report

       **Nodes:** 3/3 Ready ✅
       **Problem Pods:** 4 found

       | Pod | Namespace | Status | Restarts |
       |-----|-----------|--------|----------|
       | payments-api-7f8d4-x2k9p | prod | CrashLoopBackOff | 47 |
       | payments-api-7f8d4-m3n1q | prod | CrashLoopBackOff | 43 |
       | payments-worker-5c9a2-j8k3 | prod | OOMKilled | 12 |
       | cache-redis-0 | prod | Pending | 0 |

       ⚠️ 23 warning events in the last 15 minutes — mostly OOMKilled
       and BackOff events for the payments pods.

       Let me dig into the payments-api pod to find the root cause.
       [runs: kube_medic(subcommand="pod", target="payments-api-7f8d4-x2k9p")]

       ## 🏥 Pod Autopsy: payments-api-7f8d4-x2k9p

       **Diagnosis:** The container is being OOMKilled with a 256Mi memory
       limit. Logs show the JVM heap is configured at 512m, exceeding the
       container limit. The pod crashes immediately after startup.

       **Root Cause:** Memory limit (256Mi) < JVM heap size (512m)

       **Recommended Actions:**
       1. Increase memory limit to at least 768Mi:
          `kubectl set resources deployment/payments-api -c payments-api --limits=memory=768Mi -n prod`
       2. Or reduce JVM heap: `-Xmx200m`

       Shall I check the deployment rollout history to see when this changed?
```

## Commands

| Command | Description |
|---------|-------------|
| `sweep` | Full cluster health triage — nodes, problem pods, events, components |
| `pod <name>` | Pod autopsy — describe, logs, previous logs, events, image mismatch detection |
| `deploy <name>` | Deployment status — rollout state, history, ReplicaSets, events |
| `resources` | CPU/memory pressure — node usage, top pods, missing limits |
| `events [namespace]` | Recent cluster events — warnings, summaries, top reasons |

## Features

- **🏥 Full Cluster Sweep:** One command gives you nodes, problem pods, CrashLoopBackOff/ImagePullBackOff detection, warning events, and component health.
- **🔬 Pod Autopsy:** Deep dive into a failing pod with logs, previous container logs, events, and image version mismatch detection.
- **🚀 Deployment Analysis:** Rollout status, revision history, ReplicaSet tracking — see exactly which deployment broke things.
- **📊 Resource Pressure:** Node CPU/memory usage, top consumers, pods missing resource limits.
- **📋 Event Timeline:** Recent events sorted and summarized with top reasons.
- **🔀 Multi-Cluster:** Specify `--context` to switch between clusters seamlessly.
- **🔒 Read-Only by Default:** All diagnostic commands are read-only. Write operations (rollback, scale, delete pod) require explicit user confirmation.
- **🛡️ Write Allowlist:** Only safe write commands are permitted: `rollout undo`, `rollout restart`, `scale`, `delete pod`, `cordon`, `uncordon`. No `kubectl exec`. Ever.
- **📦 Structured JSON Output:** All responses are structured JSON that the LLM can parse and present as clean Markdown tables and timelines.

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- Compact first triage response (top issues first), with details on demand
- Component-style quick actions when available (`Run Full Sweep`, `Pod Autopsy`, `Show Recent Warning Events`)
- Numbered-list fallback when components are unavailable

## Requirements

- `kubectl` — configured with cluster access
- `jq` — JSON processing
- Cluster connectivity (kubeconfig, VPN, etc.)
- Optional: `metrics-server` addon for `resources` subcommand (CPU/memory usage)

## Security

- All diagnostics are **read-only** — zero cluster modifications unless you explicitly approve
- Write operations require user confirmation and are restricted to an allowlist
- `kubectl exec` is **never executed** — not even with confirmation
- Kubeconfig paths and credentials are never included in output
- See [SECURITY.md](SECURITY.md) for full details

## License

MIT — use it however you want.

---

Built by **[Anvil AI](https://anvil-ai.io)**.


### SECURITY.md

# Security Policy — kube-medic

## Design Principles

1. **Read-only by default.** All diagnostic subcommands (`sweep`, `pod`, `deploy`, `resources`, `events`) execute only read operations: `kubectl get`, `kubectl describe`, `kubectl logs`, `kubectl top`, `kubectl rollout status`, `kubectl rollout history`. No cluster state is modified.

2. **Write operations require explicit confirmation.** The `--confirm-write` flag is the only path to cluster modifications. It requires:
   - The user to see the exact command being proposed
   - Explicit user approval before execution
   - The command to match the allowlist (see below)

3. **Strict write allowlist.** Only these `kubectl` commands are permitted through `--confirm-write`:
   - `kubectl rollout undo ...` — rollback a deployment
   - `kubectl rollout restart ...` — restart pods in a deployment
   - `kubectl scale ...` — scale a deployment
   - `kubectl delete pod ...` — delete a specific pod (force restart)
   - `kubectl cordon ...` — mark a node as unschedulable
   - `kubectl uncordon ...` — mark a node as schedulable

   Any command not matching these patterns is **rejected**.

4. **No `kubectl exec`. Ever.** `kubectl exec` is not in the allowlist and cannot be executed through kube-medic. This prevents arbitrary command execution inside containers, which is the highest-risk kubectl operation.

5. **No credential leakage.** kube-medic never includes the following in its output:
   - Kubeconfig file paths or contents
   - Service account tokens
   - Secret values (kube-medic never reads Kubernetes Secrets)
   - Cloud provider credentials
   - Certificate data

6. **No shell injection surface.**
   - `set -euo pipefail` enforced globally
   - All JSON construction uses `jq --arg` / `jq --argjson` — no string interpolation
   - Shell variables are double-quoted throughout
   - The `--confirm-write` command is parsed into an argv array and validated against an allowlist before execution
   - No `eval`, no backticks, and no `bash -c` execution paths on user-controlled input

## RBAC Recommendations

kube-medic works best with a **read-only ClusterRole**. Here's a minimal RBAC policy:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: kube-medic-readonly
rules:
  # sweep, pod, deploy
  - apiGroups: [""]
    resources: ["pods", "pods/log", "events", "nodes", "componentstatuses", "services"]
    verbs: ["get", "list"]
  - apiGroups: ["apps"]
    resources: ["deployments", "replicasets"]
    verbs: ["get", "list"]
  # resources (requires metrics-server)
  - apiGroups: ["metrics.k8s.io"]
    resources: ["nodes", "pods"]
    verbs: ["get", "list"]
```

For write operations (optional — only if you want rollback/scale capabilities):

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: kube-medic-write
rules:
  # rollout undo / restart
  - apiGroups: ["apps"]
    resources: ["deployments"]
    verbs: ["get", "list", "patch", "update"]
  - apiGroups: ["apps"]
    resources: ["deployments/rollback"]
    verbs: ["create"]
  # scale
  - apiGroups: ["apps"]
    resources: ["deployments/scale"]
    verbs: ["get", "update", "patch"]
  # delete pod (force restart)
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["delete"]
  # cordon/uncordon
  - apiGroups: [""]
    resources: ["nodes"]
    verbs: ["get", "patch"]
```

**Recommendation:** Start with `kube-medic-readonly`. Only bind the write role if you want the agent to perform remediation actions.

## What This Skill Can Access

- Pod status, logs (current + previous), and events
- Node status, conditions, and resource metrics
- Deployment specs, rollout status, and revision history
- ReplicaSet details
- Cluster events (all types)
- Component statuses
- Resource usage via metrics-server (`kubectl top`)

## What This Skill Cannot Access

- Kubernetes Secrets (never reads them)
- ConfigMap contents (never reads them)
- Container filesystems (no `kubectl exec` or `kubectl cp`)
- Admission webhooks or API server configuration
- etcd directly
- Cloud provider APIs

## Threat Model

| Threat | Mitigation |
|--------|------------|
| Agent executes destructive commands without approval | Write allowlist + user confirmation gate |
| Arbitrary command execution via `kubectl exec` | `exec` is not in the allowlist; blocked unconditionally |
| Credential leakage in output | No secrets, tokens, or kubeconfig in JSON output |
| Shell injection via pod/deployment names | All values passed through `jq --arg`; shell variables quoted |
| Excessive permissions in cluster | Minimal RBAC ClusterRole documented; read-only by default |
| Sensitive data in pod logs | Logs are passed to the LLM for analysis — use RBAC to restrict `pods/log` access if logs contain PII |

## Important Note on Log Data

Pod logs may contain sensitive information (PII, tokens, internal URLs). When kube-medic retrieves logs via `kubectl logs`, this data is passed to the LLM for analysis. If your logs contain regulated data:

- Restrict `pods/log` access in RBAC to specific namespaces
- Use the `--namespace` flag to limit scope
- Consider log redaction at the application level

## Reporting Vulnerabilities

If you discover a security issue, please email security@cacheforge.dev with details. We will respond within 48 hours.

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅ |

*Powered by Anvil AI 🏥*

### TESTING.md

# Testing — kube-medic

## Quick Validation

### Syntax Check

```bash
bash -n scripts/kube-medic.sh && echo "✅ Syntax OK"
```

### Help & Version

```bash
bash scripts/kube-medic.sh --help
bash scripts/kube-medic.sh --version
# Expected: kube-medic 1.0.1
```

## Testing with kind (Local Cluster)

[kind](https://kind.sigs.k8s.io/) is the fastest way to get a throwaway Kubernetes cluster for testing.

### Setup

```bash
# Install kind (if needed)
go install sigs.k8s.io/kind@latest
# or: brew install kind

# Create a test cluster
kind create cluster --name kube-medic-test

# Verify
kubectl cluster-info --context kind-kube-medic-test
```

### Deploy Test Workloads

Create some pods in known states for testing:

```bash
# Healthy deployment
kubectl create deployment nginx-healthy --image=nginx:latest --replicas=2

# CrashLoopBackOff pod (bad command)
kubectl run crasher --image=busybox --restart=Always -- /bin/sh -c "exit 1"

# ImagePullBackOff pod (nonexistent image)
kubectl run bad-image --image=this-image-does-not-exist:v999

# OOMKilled pod (tiny memory limit)
kubectl run oom-test --image=nginx --restart=Always \
  --overrides='{"spec":{"containers":[{"name":"oom-test","image":"nginx","resources":{"limits":{"memory":"4Mi"}}}]}}'

# Pending pod (excessive resource request)
kubectl run pending-test --image=nginx \
  --overrides='{"spec":{"containers":[{"name":"pending-test","image":"nginx","resources":{"requests":{"cpu":"100","memory":"1Ti"}}}]}}'
```

Wait ~30 seconds for pods to reach their expected states.

### Test Each Subcommand

```bash
# 1. Sweep — should detect crasher, bad-image, oom-test, pending-test
bash scripts/kube-medic.sh sweep --context kind-kube-medic-test
# Expected: JSON with problem_pods listing the failing pods

# 2. Pod autopsy — investigate the crashing pod
bash scripts/kube-medic.sh pod crasher --context kind-kube-medic-test
# Expected: JSON with container state=waiting/CrashLoopBackOff, logs, events

# 3. Deploy — check the healthy deployment
bash scripts/kube-medic.sh deploy nginx-healthy --context kind-kube-medic-test
# Expected: JSON with replicas ready=2, rollout status = successfully rolled out

# 4. Events — should show BackOff, Failed, FailedScheduling events
bash scripts/kube-medic.sh events --context kind-kube-medic-test
# Expected: JSON with warning events for the broken pods

# 5. Resources — requires metrics-server (see below)
bash scripts/kube-medic.sh resources --context kind-kube-medic-test
# Expected: node info + pods missing limits
```

### Install metrics-server for `resources` Subcommand

kind doesn't ship with metrics-server. To test the `resources` subcommand:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml

# Patch for kind (insecure TLS — test only)
kubectl patch deployment metrics-server -n kube-system --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'

# Wait for metrics to be available (~60 seconds)
kubectl top nodes
```

### Cleanup

```bash
kind delete cluster --name kube-medic-test
```

## Testing with minikube

```bash
# Create cluster
minikube start --profile kube-medic-test

# Enable metrics
minikube addons enable metrics-server --profile kube-medic-test

# Deploy test workloads (same as kind section above)
# Run tests (same as kind section, use --context minikube or kube-medic-test)

# Cleanup
minikube delete --profile kube-medic-test
```

## Testing with a Real Cluster

If you're testing against a real cluster, **use a safe namespace**:

```bash
# Create an isolated test namespace
kubectl create namespace kube-medic-test

# Deploy test workloads into it
kubectl -n kube-medic-test create deployment nginx-healthy --image=nginx --replicas=2
kubectl -n kube-medic-test run crasher --image=busybox --restart=Always -- /bin/sh -c "exit 1"

# Scope all tests to the safe namespace
bash scripts/kube-medic.sh sweep --namespace kube-medic-test
bash scripts/kube-medic.sh pod crasher --namespace kube-medic-test
bash scripts/kube-medic.sh events --namespace kube-medic-test

# Cleanup
kubectl delete namespace kube-medic-test
```

**⚠️ Never run unscoped `sweep` against a production cluster** during testing — it scans all namespaces and may generate noise in audit logs.

## Expected Results

| Subcommand | Test Scenario | Expected Output |
|------------|---------------|-----------------|
| `sweep` | Cluster with broken pods | `problem_pods` array lists crasher, bad-image, oom-test, pending-test |
| `sweep` | Healthy cluster | `problem_pods` is empty, all nodes Ready |
| `pod crasher` | CrashLoopBackOff pod | Container state `waiting`, reason `CrashLoopBackOff`, restart count > 0 |
| `pod bad-image` | ImagePullBackOff pod | Container state `waiting`, reason `ImagePullBackOff` or `ErrImagePull` |
| `deploy nginx-healthy` | Healthy deployment | `ready` = `desired`, rollout status = "successfully rolled out" |
| `resources` | With metrics-server | `node_usage` array with CPU/memory percentages |
| `resources` | Without metrics-server | `node_usage` empty, node conditions still reported |
| `events` | After deploying broken pods | Warning events for BackOff, Failed, FailedScheduling |

## Error Handling Tests

```bash
# Missing kubectl
PATH="" bash scripts/kube-medic.sh sweep 2>&1 | grep -q "kubectl not found" && echo "✅ Missing kubectl handled"

# Missing jq
# (harder to test without actually removing jq — check the preflight code path)

# No subcommand → shows help
bash scripts/kube-medic.sh 2>&1 | grep -q "Subcommands" && echo "✅ No-args shows help"

# Unknown subcommand
bash scripts/kube-medic.sh foobar 2>&1 | grep -q "Unknown subcommand" && echo "✅ Unknown subcommand handled"

# Pod not found
bash scripts/kube-medic.sh pod nonexistent-pod-name --namespace default 2>&1 | grep -qi "not found\|error" && echo "✅ Missing pod handled"

# Missing pod argument
bash scripts/kube-medic.sh pod 2>&1 | grep -q "Usage" && echo "✅ Missing pod arg handled"

# Missing deploy argument
bash scripts/kube-medic.sh deploy 2>&1 | grep -q "Usage" && echo "✅ Missing deploy arg handled"
```

## Write Operation Tests

**⚠️ Only test writes in disposable clusters (kind/minikube).**

```bash
# Deploy something to roll back
kubectl create deployment rollback-test --image=nginx:1.24
kubectl set image deployment/rollback-test nginx=nginx:1.25
sleep 5

# Test allowlisted write — rollback
bash scripts/kube-medic.sh --confirm-write "kubectl rollout undo deployment/rollback-test"
# Expected: JSON with command_executed + output

# Test blocked write — kubectl exec (must be rejected)
bash scripts/kube-medic.sh --confirm-write "kubectl exec -it nginx-healthy -- /bin/bash" 2>&1 | grep -q "not in allowlist" && echo "✅ kubectl exec blocked"

# Test blocked write — kubectl delete deployment (must be rejected)
bash scripts/kube-medic.sh --confirm-write "kubectl delete deployment nginx-healthy" 2>&1 | grep -q "not in allowlist" && echo "✅ delete deployment blocked"
```

## Full Test Suite Script

```bash
#!/usr/bin/env bash
set -euo pipefail

SCRIPT="scripts/kube-medic.sh"
PASS=0
FAIL=0

check() {
  local name="$1"; shift
  if "$@" >/dev/null 2>&1; then
    echo "✅ ${name}"; ((PASS++))
  else
    echo "❌ ${name}"; ((FAIL++))
  fi
}

# Offline tests (no cluster needed)
check "bash -n syntax" bash -n "$SCRIPT"
check "help output" bash "$SCRIPT" --help
check "version output" bash "$SCRIPT" --version

# Live tests (requires kubectl + cluster)
if kubectl cluster-info &>/dev/null; then
  check "sweep" bash "$SCRIPT" sweep
  check "events" bash "$SCRIPT" events
  check "resources" bash "$SCRIPT" resources

  # Deploy a test pod for pod/deploy tests
  kubectl create deployment kube-medic-test --image=nginx --replicas=1 2>/dev/null || true
  sleep 5
  POD=$(kubectl get pods -l app=kube-medic-test -o jsonpath='{.items[0].metadata.name}' 2>/dev/null || echo "")
  if [[ -n "$POD" ]]; then
    check "pod autopsy" bash "$SCRIPT" pod "$POD"
  fi
  check "deploy status" bash "$SCRIPT" deploy kube-medic-test
  kubectl delete deployment kube-medic-test 2>/dev/null || true
else
  echo "⚠️  No cluster connection — skipping live tests"
fi

echo ""
echo "Results: ${PASS} passed, ${FAIL} failed"
[[ $FAIL -eq 0 ]] && exit 0 || exit 1
```

*Powered by Anvil AI 🏥*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "kube-medic",
  "displayName": "kube-medic",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771717104334,
    "commit": "https://github.com/openclaw/skills/commit/02a9fc53db29b415c7ed0d61f5a0463d3507260a"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771314993565,
      "commit": "https://github.com/openclaw/skills/commit/aa29b2365e866cf4c28bea0558b199e5e327ab30"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1771231728295,
      "commit": "https://github.com/openclaw/skills/commit/67169cf10c551f6c3682a203a774b64ef488ab73"
    }
  ]
}
```

### scripts/kube-medic.sh

```shell
#!/usr/bin/env bash
# kube-medic.sh — Kubernetes Cluster Triage & Diagnostics
# Part of the kube-medic skill for OpenClaw / Anvil AI
# All operations are READ-ONLY unless --confirm-write is passed.
#
# Usage: kube-medic.sh <subcommand> [options]
#   sweep                  Full cluster health triage
#   pod <name>             Pod autopsy (describe + logs + events)
#   deploy <name>          Deployment rollout status & history
#   resources              CPU/memory pressure across nodes & pods
#   events [namespace]     Recent cluster events (default: last 15m)
#
# Global flags:
#   --context <ctx>        kubectl context to use
#   --namespace <ns>       Kubernetes namespace (default: --all-namespaces where applicable)
#   --since <duration>     Time window for events (default: 15m)
#   --tail <n>             Log tail lines (default: 200)
#   --confirm-write <cmd>  Execute a write operation (rollback/delete/scale)

set -euo pipefail

###############################################################################
# Constants & Defaults
###############################################################################
VERSION="1.0.1"
BRAND="Powered by Anvil AI 🏥"
DEFAULT_SINCE="15m"
DEFAULT_TAIL=200

###############################################################################
# Global option parsing
###############################################################################
CONTEXT=""
NAMESPACE=""
SINCE="$DEFAULT_SINCE"
TAIL_LINES="$DEFAULT_TAIL"
CONFIRM_WRITE=""
SUBCOMMAND=""
SUBCOMMAND_ARGS=()

usage() {
  cat <<'EOF'
kube-medic — Kubernetes Cluster Triage & Diagnostics

Usage: kube-medic.sh <subcommand> [options]

Subcommands:
  sweep                  Full cluster health triage
  pod <name>             Pod autopsy (describe + logs + events)
  deploy <name>          Deployment rollout status & history
  resources              CPU/memory pressure across nodes & pods
  events [namespace]     Recent cluster events

Global flags:
  --context <ctx>        kubectl context
  --namespace <ns>       Kubernetes namespace
  --since <duration>     Event time window (default: 15m)
  --tail <n>             Log tail lines (default: 200)
  --confirm-write <cmd>  Execute an approved write command
  --version              Print version
  --help                 Show this help

Powered by Anvil AI 🏥
EOF
  exit 0
}

parse_global_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --context)   CONTEXT="$2"; shift 2 ;;
      --namespace) NAMESPACE="$2"; shift 2 ;;
      --since)     SINCE="$2"; shift 2 ;;
      --tail)      TAIL_LINES="$2"; shift 2 ;;
      --confirm-write) CONFIRM_WRITE="$2"; shift 2 ;;
      --version)   echo "kube-medic $VERSION"; exit 0 ;;
      --help|-h)   usage ;;
      -*)          err "Unknown flag: $1"; exit 1 ;;
      *)
        if [[ -z "$SUBCOMMAND" ]]; then
          SUBCOMMAND="$1"; shift
        else
          SUBCOMMAND_ARGS+=("$1"); shift
        fi
        ;;
    esac
  done
}

###############################################################################
# Helpers
###############################################################################

# Colourless JSON envelope for every response
json_envelope() {
  local status="$1" subcommand="$2"
  shift 2
  # remaining args are key:value pairs merged into .data
  local data="$1"
  jq -n \
    --arg status "$status" \
    --arg subcommand "$subcommand" \
    --arg version "$VERSION" \
    --arg brand "$BRAND" \
    --argjson data "$data" \
    '{status: $status, subcommand: $subcommand, version: $version, brand: $brand, data: $data}'
}

err() {
  jq -n --arg m "$1" '{error: $m}' >&2
}

# Build kubectl base command with optional context/namespace
kc() {
  local cmd=(kubectl)
  [[ -n "$CONTEXT" ]] && cmd+=(--context "$CONTEXT")
  [[ -n "$NAMESPACE" ]] && cmd+=(--namespace "$NAMESPACE")
  "${cmd[@]}" "$@"
}

# Like kc but forces all-namespaces when no explicit namespace set
kc_all() {
  local cmd=(kubectl)
  [[ -n "$CONTEXT" ]] && cmd+=(--context "$CONTEXT")
  if [[ -n "$NAMESPACE" ]]; then
    cmd+=(--namespace "$NAMESPACE")
  else
    cmd+=(--all-namespaces)
  fi
  "${cmd[@]}" "$@"
}

# Gracefully run a kubectl command; capture RBAC / other errors as JSON
safe_kc() {
  local output
  if output=$("$@" 2>&1); then
    echo "$output"
  else
    local rc=$?
    if echo "$output" | grep -qi "forbidden\|unauthorized\|RBAC"; then
      jq -n --arg msg "RBAC permission denied: $output" '{rbac_error: $msg}'
    else
      jq -n --arg msg "$output" --argjson rc "$rc" '{error: $msg, exit_code: $rc}'
    fi
  fi
}

###############################################################################
# Preflight checks
###############################################################################
preflight() {
  if ! command -v kubectl &>/dev/null; then
    err "kubectl not found — install from https://kubernetes.io/docs/tasks/tools/"
    exit 127
  fi
  if ! command -v jq &>/dev/null; then
    err "jq not found — install from https://jqlang.github.io/jq/download/"
    exit 127
  fi
  # Verify cluster connectivity (fast, read-only)
  if ! kubectl ${CONTEXT:+--context "$CONTEXT"} cluster-info --request-timeout=5s &>/dev/null 2>&1; then
    err "Cannot connect to Kubernetes cluster. Check your kubeconfig and context."
    exit 1
  fi
}

###############################################################################
# Subcommand: sweep — Full cluster health triage
###############################################################################
cmd_sweep() {
  # 1. Node status & conditions
  local nodes_json
  nodes_json=$(safe_kc kc get nodes -o json | jq '{
    total: (.items | length),
    ready: [.items[] | select(.status.conditions[] | select(.type=="Ready" and .status=="True"))] | length,
    not_ready: [.items[] | select(.status.conditions[] | select(.type=="Ready" and .status!="True"))] | length,
    conditions_summary: [.items[] | {
      name: .metadata.name,
      conditions: [.status.conditions[] | select(.status != "False" and .type != "Ready") | {type: .type, status: .status, message: .message}]
    } | select(.conditions | length > 0)],
    nodes: [.items[] | {
      name: .metadata.name,
      status: (if (.status.conditions[] | select(.type=="Ready")).status == "True" then "Ready" else "NotReady" end),
      kubelet_version: .status.nodeInfo.kubeletVersion,
      os_image: .status.nodeInfo.osImage,
      capacity_cpu: .status.capacity.cpu,
      capacity_memory: .status.capacity.memory
    }]
  }')

  # 2. Problem pods (non-Running, non-Succeeded)
  local problem_pods
  problem_pods=$(safe_kc kc_all get pods -o json | jq '{
    total_pods: (.items | length),
    problem_pods: [.items[] | select(.status.phase != "Running" and .status.phase != "Succeeded") | {
      name: .metadata.name,
      namespace: .metadata.namespace,
      phase: .status.phase,
      reason: (.status.reason // ""),
      container_statuses: [(.status.containerStatuses // [])[] | {
        name: .name,
        ready: .ready,
        restart_count: .restartCount,
        state: (if .state.waiting then {waiting: {reason: .state.waiting.reason, message: (.state.waiting.message // "")}}
                elif .state.terminated then {terminated: {reason: .state.terminated.reason, exit_code: .state.terminated.exitCode}}
                else {running: true} end)
      }]
    }],
    crashloop_pods: [.items[] | select((.status.containerStatuses // [])[] | .state.waiting.reason == "CrashLoopBackOff") | {
      name: .metadata.name,
      namespace: .metadata.namespace,
      restart_count: ((.status.containerStatuses // [])[0].restartCount // 0)
    }],
    image_pull_errors: [.items[] | select((.status.containerStatuses // [])[] | .state.waiting.reason == "ImagePullBackOff" or .state.waiting.reason == "ErrImagePull") | {
      name: .metadata.name,
      namespace: .metadata.namespace,
      image: ((.spec.containers // [])[0].image // "unknown")
    }]
  }')

  # 3. Recent events (warnings)
  local recent_events
  recent_events=$(safe_kc kc_all get events --sort-by='.lastTimestamp' -o json 2>/dev/null | jq --arg since "$SINCE" '{
    warning_events: [.items[] | select(.type == "Warning") | {
      namespace: .metadata.namespace,
      name: .involvedObject.name,
      kind: .involvedObject.kind,
      reason: .reason,
      message: .message,
      count: .count,
      last_timestamp: .lastTimestamp
    }] | sort_by(.last_timestamp) | reverse | .[0:50]
  }') || recent_events='{"warning_events": [], "note": "events query failed or RBAC restricted"}'

  # 4. Component statuses (may be deprecated in newer clusters)
  local component_status
  component_status=$(safe_kc kc get componentstatuses -o json 2>/dev/null | jq '{
    components: [.items[] | {
      name: .metadata.name,
      healthy: ([.conditions[] | select(.type=="Healthy" and .status=="True")] | length > 0),
      message: ((.conditions[] | select(.type=="Healthy")).message // "")
    }]
  }') || component_status='{"components": [], "note": "componentstatuses not available (deprecated in k8s 1.19+)"}'

  # Assemble
  local data
  data=$(jq -n \
    --argjson nodes "$nodes_json" \
    --argjson pods "$problem_pods" \
    --argjson events "$recent_events" \
    --argjson components "$component_status" \
    '{nodes: $nodes, pods: $pods, events: $events, components: $components}')

  json_envelope "ok" "sweep" "$data"
}

###############################################################################
# Subcommand: pod — Pod autopsy
###############################################################################
cmd_pod() {
  local pod_name="${SUBCOMMAND_ARGS[0]:-}"
  if [[ -z "$pod_name" ]]; then
    err "Usage: kube-medic.sh pod <pod-name> [--namespace <ns>]"
    exit 1
  fi

  # Auto-detect namespace if not specified
  local ns_flag=""
  if [[ -z "$NAMESPACE" ]]; then
    local detected_ns
    detected_ns=$(kubectl ${CONTEXT:+--context "$CONTEXT"} get pods --all-namespaces -o json 2>/dev/null \
      | jq -r --arg name "$pod_name" '.items[] | select(.metadata.name == $name) | .metadata.namespace' | head -1)
    if [[ -n "$detected_ns" ]]; then
      NAMESPACE="$detected_ns"
    else
      err "Pod '$pod_name' not found in any namespace. Specify --namespace."
      exit 1
    fi
  fi

  # 1. Pod describe (as JSON)
  local pod_json
  pod_json=$(safe_kc kc get pod "$pod_name" -o json | jq '{
    name: .metadata.name,
    namespace: .metadata.namespace,
    phase: .status.phase,
    node: (.spec.nodeName // "unscheduled"),
    start_time: .status.startTime,
    labels: .metadata.labels,
    owner: ((.metadata.ownerReferences // [])[0] | {kind: .kind, name: .name} // null),
    containers: [.spec.containers[] | {
      name: .name,
      image: .image,
      resources: .resources,
      ports: [(.ports // [])[] | {containerPort: .containerPort, protocol: .protocol}]
    }],
    container_statuses: [(.status.containerStatuses // [])[] | {
      name: .name,
      ready: .ready,
      restart_count: .restartCount,
      image: .image,
      image_id: .imageID,
      state: .state,
      last_state: .lastState
    }],
    init_container_statuses: [(.status.initContainerStatuses // [])[] | {
      name: .name,
      ready: .ready,
      state: .state
    }],
    conditions: [(.status.conditions // [])[] | {type: .type, status: .status, reason: (.reason // ""), message: (.message // "")}],
    tolerations: (.spec.tolerations // []),
    node_selector: (.spec.nodeSelector // {}),
    qos_class: (.status.qosClass // "unknown")
  }')

  # 2. Image version mismatch detection
  local image_mismatch
  image_mismatch=$(safe_kc kc get pod "$pod_name" -o json | jq '{
    mismatches: [
      . as $pod |
      ($pod.spec.containers // [])[] as $spec |
      ($pod.status.containerStatuses // [])[] |
      select(.name == $spec.name) |
      select(.image != $spec.image) |
      {container: .name, spec_image: $spec.image, running_image: .image}
    ]
  }')

  # 3. Current logs (tail)
  local current_logs
  current_logs=$(safe_kc kc logs "$pod_name" --tail="$TAIL_LINES" --all-containers=true 2>&1) || current_logs="(no logs available)"
  current_logs=$(jq -n --arg logs "$current_logs" '$logs')

  # 4. Previous container logs (for crash investigation)
  local previous_logs
  previous_logs=$(safe_kc kc logs "$pod_name" --previous --tail="$TAIL_LINES" --all-containers=true 2>&1) || previous_logs="(no previous logs)"
  previous_logs=$(jq -n --arg logs "$previous_logs" '$logs')

  # 5. Events for this pod
  local pod_events
  pod_events=$(safe_kc kc get events --field-selector="involvedObject.name=$pod_name" --sort-by='.lastTimestamp' -o json 2>/dev/null | jq '{
    events: [.items[] | {
      type: .type,
      reason: .reason,
      message: .message,
      count: .count,
      first_timestamp: .firstTimestamp,
      last_timestamp: .lastTimestamp,
      source: (.source.component // "")
    }]
  }') || pod_events='{"events": []}'

  # Assemble
  local data
  data=$(jq -n \
    --argjson pod "$pod_json" \
    --argjson image_mismatch "$image_mismatch" \
    --argjson current_logs "$current_logs" \
    --argjson previous_logs "$previous_logs" \
    --argjson events "$pod_events" \
    '{pod: $pod, image_mismatch: $image_mismatch, current_logs: $current_logs, previous_logs: $previous_logs, events: $events}')

  json_envelope "ok" "pod" "$data"
}

###############################################################################
# Subcommand: deploy — Deployment status & rollout history
###############################################################################
cmd_deploy() {
  local deploy_name="${SUBCOMMAND_ARGS[0]:-}"
  if [[ -z "$deploy_name" ]]; then
    err "Usage: kube-medic.sh deploy <deployment-name> [--namespace <ns>]"
    exit 1
  fi

  # Default to "default" namespace for deployment queries if none given
  if [[ -z "$NAMESPACE" ]]; then
    NAMESPACE="default"
  fi

  # 1. Deployment details
  local deploy_json
  deploy_json=$(safe_kc kc get deployment "$deploy_name" -o json | jq '{
    name: .metadata.name,
    namespace: .metadata.namespace,
    replicas: {desired: .spec.replicas, ready: (.status.readyReplicas // 0), available: (.status.availableReplicas // 0), unavailable: (.status.unavailableReplicas // 0), updated: (.status.updatedReplicas // 0)},
    strategy: .spec.strategy,
    selector: .spec.selector,
    template_labels: .spec.template.metadata.labels,
    containers: [.spec.template.spec.containers[] | {name: .name, image: .image, resources: .resources}],
    conditions: [(.status.conditions // [])[] | {type: .type, status: .status, reason: (.reason // ""), message: (.message // ""), last_update: .lastUpdateTime}],
    generation: .metadata.generation,
    observed_generation: (.status.observedGeneration // 0),
    creation_timestamp: .metadata.creationTimestamp
  }')

  # 2. Rollout status (text — captures stuck rollouts)
  local rollout_status
  rollout_status=$(safe_kc kc rollout status "deployment/$deploy_name" --timeout=5s 2>&1) || true
  rollout_status=$(jq -n --arg s "$rollout_status" '$s')

  # 3. Rollout history
  local rollout_history
  rollout_history=$(safe_kc kc rollout history "deployment/$deploy_name" -o json 2>/dev/null) || rollout_history='{}'
  # If -o json not supported, fall back to text
  if ! echo "$rollout_history" | jq . &>/dev/null 2>&1; then
    local history_text
    history_text=$(safe_kc kc rollout history "deployment/$deploy_name" 2>/dev/null) || history_text="(unavailable)"
    rollout_history=$(jq -n --arg h "$history_text" '{text: $h}')
  fi

  # 4. ReplicaSets for this deployment
  local replicasets
  replicasets=$(safe_kc kc get replicasets -l "$(safe_kc kc get deployment "$deploy_name" -o jsonpath='{range .spec.selector.matchLabels}{@}{end}' 2>/dev/null | head -c0 && \
    safe_kc kc get deployment "$deploy_name" -o json | jq -r '[.spec.selector.matchLabels | to_entries[] | "\(.key)=\(.value)"] | join(",")')" -o json 2>/dev/null | jq '{
    replicasets: [.items[] | {
      name: .metadata.name,
      desired: (.spec.replicas // 0),
      ready: (.status.readyReplicas // 0),
      available: (.status.availableReplicas // 0),
      revision: (.metadata.annotations["deployment.kubernetes.io/revision"] // ""),
      containers: [.spec.template.spec.containers[] | {name: .name, image: .image}],
      creation_timestamp: .metadata.creationTimestamp
    }] | sort_by(.revision) | reverse
  }') || replicasets='{"replicasets": []}'

  # 5. Events for the deployment
  local deploy_events
  deploy_events=$(safe_kc kc get events --field-selector="involvedObject.name=$deploy_name,involvedObject.kind=Deployment" --sort-by='.lastTimestamp' -o json 2>/dev/null | jq '{
    events: [.items[] | {
      type: .type,
      reason: .reason,
      message: .message,
      count: .count,
      last_timestamp: .lastTimestamp
    }]
  }') || deploy_events='{"events": []}'

  local data
  data=$(jq -n \
    --argjson deploy "$deploy_json" \
    --argjson rollout_status "$rollout_status" \
    --argjson rollout_history "$rollout_history" \
    --argjson replicasets "$replicasets" \
    --argjson events "$deploy_events" \
    '{deployment: $deploy, rollout_status: $rollout_status, rollout_history: $rollout_history, replicasets: $replicasets, events: $events}')

  json_envelope "ok" "deploy" "$data"
}

###############################################################################
# Subcommand: resources — CPU/memory pressure
###############################################################################
cmd_resources() {
  # 1. Node resource usage
  local node_top
  node_top=$(safe_kc kc top nodes --no-headers 2>/dev/null) || node_top=""
  local node_resources="[]"
  if [[ -n "$node_top" ]]; then
    local node_arr="[]"
    while read -r n_name n_cpu n_cpu_pct n_mem n_mem_pct _; do
      [[ -z "$n_name" ]] && continue
      node_arr=$(jq -n --argjson arr "$node_arr" \
        --arg name "$n_name" --arg cpu_cores "$n_cpu" --arg cpu_pct "$n_cpu_pct" \
        --arg memory "$n_mem" --arg memory_pct "$n_mem_pct" \
        '$arr + [{name: $name, cpu_cores: $cpu_cores, cpu_pct: $cpu_pct, memory: $memory, memory_pct: $memory_pct}]')
    done <<< "$node_top"
    node_resources="$node_arr"
  fi

  # 2. Node conditions (MemoryPressure, DiskPressure, PIDPressure)
  local node_conditions
  node_conditions=$(safe_kc kc get nodes -o json | jq '[.items[] | {
    name: .metadata.name,
    pressure_conditions: [.status.conditions[] | select(
      (.type == "MemoryPressure" or .type == "DiskPressure" or .type == "PIDPressure") and .status == "True"
    ) | {type: .type, message: .message}]
  } | select(.pressure_conditions | length > 0)]')

  # 3. Top pods by CPU
  local pod_top_cpu
  pod_top_cpu=$(safe_kc kc_all top pods --sort-by=cpu --no-headers 2>/dev/null | head -20) || pod_top_cpu=""
  local top_pods_cpu="[]"
  if [[ -n "$pod_top_cpu" ]]; then
    local cpu_arr="[]"
    while read -r f1 f2 f3 f4 _; do
      [[ -z "$f1" ]] && continue
      if [[ -n "$f4" ]]; then
        # 4+ fields: namespace name cpu memory
        cpu_arr=$(jq -n --argjson arr "$cpu_arr" \
          --arg ns "$f1" --arg name "$f2" --arg cpu "$f3" --arg memory "$f4" \
          '$arr + [{namespace: $ns, name: $name, cpu: $cpu, memory: $memory}]')
      else
        # 3 fields: name cpu memory (no namespace column)
        cpu_arr=$(jq -n --argjson arr "$cpu_arr" \
          --arg ns "default" --arg name "$f1" --arg cpu "$f2" --arg memory "$f3" \
          '$arr + [{namespace: $ns, name: $name, cpu: $cpu, memory: $memory}]')
      fi
    done <<< "$pod_top_cpu"
    top_pods_cpu="$cpu_arr"
  fi

  # 4. Top pods by memory
  local pod_top_mem
  pod_top_mem=$(safe_kc kc_all top pods --sort-by=memory --no-headers 2>/dev/null | head -20) || pod_top_mem=""
  local top_pods_memory="[]"
  if [[ -n "$pod_top_mem" ]]; then
    local mem_arr="[]"
    while read -r f1 f2 f3 f4 _; do
      [[ -z "$f1" ]] && continue
      if [[ -n "$f4" ]]; then
        mem_arr=$(jq -n --argjson arr "$mem_arr" \
          --arg ns "$f1" --arg name "$f2" --arg cpu "$f3" --arg memory "$f4" \
          '$arr + [{namespace: $ns, name: $name, cpu: $cpu, memory: $memory}]')
      else
        mem_arr=$(jq -n --argjson arr "$mem_arr" \
          --arg ns "default" --arg name "$f1" --arg cpu "$f2" --arg memory "$f3" \
          '$arr + [{namespace: $ns, name: $name, cpu: $cpu, memory: $memory}]')
      fi
    done <<< "$pod_top_mem"
    top_pods_memory="$mem_arr"
  fi

  # 5. Pods near limits (requests vs limits analysis)
  local limit_analysis
  limit_analysis=$(safe_kc kc_all get pods -o json | jq '[.items[] | select(.status.phase == "Running") | {
    name: .metadata.name,
    namespace: .metadata.namespace,
    containers: [.spec.containers[] | {
      name: .name,
      requests: (.resources.requests // {}),
      limits: (.resources.limits // {}),
      no_limits: ((.resources.limits // {}) == {}),
      no_requests: ((.resources.requests // {}) == {})
    }]
  } | select(.containers | any(.no_limits or .no_requests))] | .[0:30]')

  local data
  data=$(jq -n \
    --argjson node_resources "$node_resources" \
    --argjson node_conditions "$node_conditions" \
    --argjson top_cpu "$top_pods_cpu" \
    --argjson top_memory "$top_pods_memory" \
    --argjson missing_limits "$limit_analysis" \
    '{node_usage: $node_resources, node_pressure: $node_conditions, top_pods_by_cpu: $top_cpu, top_pods_by_memory: $top_memory, pods_missing_limits: $missing_limits}')

  json_envelope "ok" "resources" "$data"
}

###############################################################################
# Subcommand: events — Recent cluster events
###############################################################################
cmd_events() {
  # Optional namespace from subcommand args
  local ns="${SUBCOMMAND_ARGS[0]:-}"
  if [[ -n "$ns" && -z "$NAMESPACE" ]]; then
    NAMESPACE="$ns"
  fi

  local events_json
  events_json=$(safe_kc kc_all get events --sort-by='.lastTimestamp' -o json 2>/dev/null | jq --arg since "$SINCE" '{
    all_events: [.items[] | {
      namespace: .metadata.namespace,
      type: .type,
      reason: .reason,
      object_kind: .involvedObject.kind,
      object_name: .involvedObject.name,
      message: .message,
      count: .count,
      first_timestamp: .firstTimestamp,
      last_timestamp: .lastTimestamp,
      source: (.source.component // "")
    }] | sort_by(.last_timestamp) | reverse,
    summary: {
      total: ([.items[]] | length),
      warnings: ([.items[] | select(.type == "Warning")] | length),
      normals: ([.items[] | select(.type == "Normal")] | length),
      top_reasons: ([.items[] | .reason] | group_by(.) | map({reason: .[0], count: length}) | sort_by(.count) | reverse | .[0:10])
    }
  }') || events_json='{"all_events": [], "summary": {"total": 0, "warnings": 0, "normals": 0, "top_reasons": []}}'

  # Trim to last 100 events to manage output size
  events_json=$(echo "$events_json" | jq '.all_events = (.all_events | .[0:100])')

  json_envelope "ok" "events" "$events_json"
}

###############################################################################
# Subcommand: confirm-write — Execute a pre-approved write command
###############################################################################
cmd_confirm_write() {
  if [[ -z "$CONFIRM_WRITE" ]]; then
    err "No write command specified. Use --confirm-write '<command>'"
    exit 1
  fi

  # Reject any shell metacharacters — prevents injection entirely
  local _meta_re='[;|&$`(]'
  if [[ "$CONFIRM_WRITE" =~ $_meta_re ]]; then
    err "Shell metacharacters not allowed in commands."
    exit 1
  fi

  # Parse into array — no eval needed
  local cmd_parts
  read -ra cmd_parts <<< "$CONFIRM_WRITE"

  # Validate first word is kubectl
  if [[ "${cmd_parts[0]}" != "kubectl" ]]; then
    err "Only kubectl commands are allowed."
    exit 1
  fi

  # Validate the verb+resource combination against allowlist
  local verb="${cmd_parts[1]:-}"
  local resource="${cmd_parts[2]:-}"
  local allowed=false

  case "${verb} ${resource}" in
    "rollout undo"|"rollout restart") allowed=true ;;
    "scale "*)    allowed=true ;;
    "delete pod") allowed=true ;;
    "cordon "*)   allowed=true ;;
    "uncordon "*) allowed=true ;;
  esac

  if [[ "$allowed" != "true" ]]; then
    err "Write command not in allowlist. Permitted: rollout undo, rollout restart, scale, delete pod, cordon, uncordon"
    exit 1
  fi

  local output
  output=$("${cmd_parts[@]}" 2>&1) || true
  local data
  data=$(jq -n --arg cmd "$CONFIRM_WRITE" --arg output "$output" '{command_executed: $cmd, output: $output}')
  json_envelope "ok" "write" "$data"
}

###############################################################################
# Main dispatch
###############################################################################
main() {
  parse_global_args "$@"

  # Handle --confirm-write as a standalone operation
  if [[ -n "$CONFIRM_WRITE" ]]; then
    preflight
    cmd_confirm_write
    exit 0
  fi

  if [[ -z "$SUBCOMMAND" ]]; then
    usage
  fi

  preflight

  case "$SUBCOMMAND" in
    sweep)     cmd_sweep ;;
    pod)       cmd_pod ;;
    deploy)    cmd_deploy ;;
    resources) cmd_resources ;;
    events)    cmd_events ;;
    *)
      err "Unknown subcommand: $SUBCOMMAND. Run with --help for usage."
      exit 1
      ;;
  esac
}

main "$@"
```

