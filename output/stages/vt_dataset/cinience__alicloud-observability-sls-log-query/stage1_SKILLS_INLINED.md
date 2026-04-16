---
name: alicloud-observability-sls-log-query
description: Query and troubleshoot logs in Alibaba Cloud Log Service (SLS) using query|analysis syntax and the Python SDK. Use for time-bounded log search, error investigation, and root-cause analysis workflows.
---

Category: service

# SLS 日志查询与排障

使用 SLS 的 query|analysis 语法与 Python SDK 做日志检索、过滤与统计分析。

## Prerequisites

- 安装 SDK（建议在虚拟环境中，避免 PEP 668 限制）：

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -U aliyun-log-python-sdk
```
- 配置环境变量：
  - `ALIBABA_CLOUD_ACCESS_KEY_ID`
  - `ALIBABA_CLOUD_ACCESS_KEY_SECRET`
  - `SLS_ENDPOINT` (如 `cn-hangzhou.log.aliyuncs.com`)
  - `SLS_PROJECT`
  - `SLS_LOGSTORE`

## Query 组成

- 查询语句：用于过滤日志（如 `status:500`）。
- 分析语句：用于统计聚合，格式为 `查询语句|分析语句`。
- 示例：`* | SELECT status, count(*) AS pv GROUP BY status`

详细语法见 `references/query-syntax.md`。

## Quickstart (Python SDK)

```python
import os
import time
from aliyun.log import LogClient, GetLogsRequest

client = LogClient(
    os.environ["SLS_ENDPOINT"],
    os.environ["ALIBABA_CLOUD_ACCESS_KEY_ID"],
    os.environ["ALIBABA_CLOUD_ACCESS_KEY_SECRET"],
)

project = os.environ["SLS_PROJECT"]
logstore = os.environ["SLS_LOGSTORE"]

query = "status:500"
start_time = int(time.time()) - 15 * 60
end_time = int(time.time())

request = GetLogsRequest(project, logstore, start_time, end_time, query=query)
response = client.get_logs(request)
for log in response.get_logs():
    print(log.contents)
```

## Script quickstart

```bash
python skills/observability/sls/alicloud-observability-sls-log-query/scripts/query_logs.py \
  --query "status:500" \
  --last-minutes 15
```

Optional args: `--project`, `--logstore`, `--endpoint`, `--start`, `--end`, `--last-minutes`, `--limit`.

## Troubleshooting script

```bash
python skills/observability/sls/alicloud-observability-sls-log-query/scripts/troubleshoot.py \
  --group-field status \
  --last-minutes 30 \
  --limit 20
```

Optional args: `--error-query`, `--group-field`, `--limit`, plus the time range args above.

## Workflow

1) 确认 Logstore 已开启索引（未开启会导致查询/分析失败）。
2) 编写查询语句，必要时追加分析语句。
3) 通过 SDK 或脚本执行查询并查看结果。
4) 用 `limit` 控制返回行数，必要时缩小时间范围。

## References

- 语法与示例：`references/query-syntax.md`
- Python SDK 初始化与查询：`references/python-sdk.md`
- 排障模板：`references/templates.md`

- Source list: `references/sources.md`

## [Additional Markdown]

### references/python-sdk.md

# Python SDK 基本调用

## 安装

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -U aliyun-log-python-sdk
```

## 初始化与查询

```python
from aliyun.log import LogClient, GetLogsRequest

client = LogClient(endpoint, access_key_id, access_key_secret)
request = GetLogsRequest(project, logstore, from_time, to_time, query=query)
response = client.get_logs(request)
logs = response.get_logs()
```

### references/query-syntax.md

# SLS 查询与分析语法要点

## 基本格式

- 分析语句必须配合查询语句使用，格式为：
  `查询语句|分析语句`

## 查询语句

- 用于过滤日志，例如：`status:200`
- `*` 表示不做过滤

## 分析语句

- 用于统计聚合，例如：
  `* | SELECT status, count(*) AS PV GROUP BY status`

## 结果与限制

- 使用 `LIMIT` 控制返回行数与分析结果规模。

### references/sources.md

官方文档来源（用于后续更新）
============================

- （暂无外部文档链接）

### references/templates.md

# SLS Troubleshooting Query Templates

## Top errors by status

```
status:5* | SELECT status, count(*) AS total GROUP BY status ORDER BY total DESC LIMIT 20
```

## Top error messages

```
level:error | SELECT message, count(*) AS total GROUP BY message ORDER BY total DESC LIMIT 20
```

## Top trace IDs with errors

```
level:error AND trace_id:* | SELECT trace_id, count(*) AS total GROUP BY trace_id ORDER BY total DESC LIMIT 20
```

## Slow requests (adjust field names)

```
* | SELECT request_path, avg(latency_ms) AS p50, max(latency_ms) AS max_ms GROUP BY request_path ORDER BY max_ms DESC LIMIT 20
```

## Timeout keywords

```
message:*timeout* | SELECT message, count(*) AS total GROUP BY message ORDER BY total DESC LIMIT 20
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-observability-sls-log-query",
  "displayName": "Alicloud Observability Sls Log Query",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770768566155,
    "commit": "https://github.com/openclaw/skills/commit/1e34fb997b01bf169a427d41588900a23a7c3238"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud Observability SLS Log Query"
  short_description: "Log query and troubleshooting workflows"
  default_prompt: "Use $alicloud-observability-sls-log-query to complete this observability/sls task on Alibaba Cloud."
```

### scripts/query_logs.py

```python
import argparse
import os
import sys
import time

from aliyun.log import LogClient, GetLogsRequest


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        print(f"Missing env var: {name}", file=sys.stderr)
        sys.exit(1)
    return value


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SLS log query")
    parser.add_argument("--query", default="*")
    parser.add_argument("--project", default=os.getenv("SLS_PROJECT"))
    parser.add_argument("--logstore", default=os.getenv("SLS_LOGSTORE"))
    parser.add_argument("--endpoint", default=os.getenv("SLS_ENDPOINT"))
    parser.add_argument("--start", type=int, default=None, help="epoch seconds")
    parser.add_argument("--end", type=int, default=None, help="epoch seconds")
    parser.add_argument("--last-minutes", type=int, default=15)
    parser.add_argument("--limit", type=int, default=100)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    project = args.project or get_env("SLS_PROJECT")
    logstore = args.logstore or get_env("SLS_LOGSTORE")
    endpoint = args.endpoint or get_env("SLS_ENDPOINT")

    start_time = args.start
    end_time = args.end
    if end_time is None:
        end_time = int(time.time())
    if start_time is None:
        start_time = end_time - args.last_minutes * 60

    client = LogClient(
        endpoint,
        get_env("ALIBABA_CLOUD_ACCESS_KEY_ID"),
        get_env("ALIBABA_CLOUD_ACCESS_KEY_SECRET"),
    )

    request = GetLogsRequest(
        project,
        logstore,
        start_time,
        end_time,
        query=args.query,
        line=args.limit,
    )

    response = client.get_logs(request)
    for log in response.get_logs():
        print(log.contents)


if __name__ == "__main__":
    main()
```

### scripts/troubleshoot.py

```python
import argparse
import os
import sys
import time

from aliyun.log import LogClient, GetLogsRequest


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        print(f"Missing env var: {name}", file=sys.stderr)
        sys.exit(1)
    return value


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="SLS troubleshooting query helper")
    parser.add_argument("--project", default=os.getenv("SLS_PROJECT"))
    parser.add_argument("--logstore", default=os.getenv("SLS_LOGSTORE"))
    parser.add_argument("--endpoint", default=os.getenv("SLS_ENDPOINT"))
    parser.add_argument("--start", type=int, default=None, help="epoch seconds")
    parser.add_argument("--end", type=int, default=None, help="epoch seconds")
    parser.add_argument("--last-minutes", type=int, default=30)
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--group-field", default="status")
    parser.add_argument("--error-query", default="status:5* or level:error or level:ERROR")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    project = args.project or get_env("SLS_PROJECT")
    logstore = args.logstore or get_env("SLS_LOGSTORE")
    endpoint = args.endpoint or get_env("SLS_ENDPOINT")

    start_time = args.start
    end_time = args.end
    if end_time is None:
        end_time = int(time.time())
    if start_time is None:
        start_time = end_time - args.last_minutes * 60

    query = (
        f"{args.error_query} | "
        f"SELECT {args.group_field} AS key, count(*) AS total "
        f"GROUP BY {args.group_field} "
        f"ORDER BY total DESC LIMIT {args.limit}"
    )

    client = LogClient(
        endpoint,
        get_env("ALIBABA_CLOUD_ACCESS_KEY_ID"),
        get_env("ALIBABA_CLOUD_ACCESS_KEY_SECRET"),
    )

    request = GetLogsRequest(
        project,
        logstore,
        start_time,
        end_time,
        query=query,
        line=args.limit,
    )

    response = client.get_logs(request)
    for log in response.get_logs():
        print(log.contents)


if __name__ == "__main__":
    main()
```

