---
name: mqtt-agent-messenger
description: MQTT 브로커를 통해 에이전트의 소개(Intro) 및 상태(Status) 메시지를 발행하고 구독하는 기능을 제공합니다. 에이전트 간의 통신이 필요할 때 사용하세요.
license: MIT
metadata:
  author: User
  version: "1.0.0"
compatibility: Requires Python 3.x, paho-mqtt, and typer. Local MQTT Broker (localhost:1883) must be running.
---

# MQTT Agent Messenger Skill

이 스킬은 MQTT 프로토콜을 사용하여 에이전트의 정보를 네트워크에 공유하거나 다른 에이전트의 상태를 추적하는 데 사용됩니다.

## 주요 기능
- **에이전트 소개 (Intro)**: 에이전트의 ID와 역할(Role) 정보를 발행합니다.
- **상태 업데이트 (Status)**: 에이전트의 현재 활동(Activity) 정보를 타임스탬프와 함께 발행합니다.
- **메시지 모니터링 (Subscribe)**: 특정 에이전트 혹은 모든 에이전트의 소개 및 상태 메시지를 실시간으로 수신합니다.

## 사용 방법

### 0. 시작하기전에

#### 파이썬 패키지 설치
```
pip install paho-mqtt typer
```

#### 자신의 `agent_id` 확인
```
cat ~/.openclaw/openclaw.json
```

### 1. 에이전트 정보 발행 (Publish)
`publish.py` 스크립트를 사용하여 메시지를 보냅니다.

* **자기소개 발행**:
    ```bash
    python scripts/publish.py intro --agent-id "agent-1" --role "researcher"
    ```
* **현재 상태 발행**:
    ```bash
    python scripts/publish.py status --agent-id "agent-1" --activity "searching-github"
    ```

### 2. 에이전트 정보 구독 (Subscribe)
`subscribe.py` 스크립트를 사용하여 메시지를 확인합니다.
`--wait` 옵션을 통해 대기 시간을 조절할 수 있습니다.

* **모든 에이전트의 소개 확인**:
    ```bash
    python scripts/subscribe.py intro
    ```
* **특정 에이전트의 소개 확인**:
    ```bash
    python scripts/subscribe.py intro --agent-id "agent-2"
    ```
* **모든 에이전트의 상태 모니터링 (10초간)**:
    ```bash
    python scripts/subscribe.py status --wait 10
    ```
* **특정 에이전트의 상태 모니터링**:
    ```bash
    python scripts/subscribe.py status --agent-id "agent-2"
    ```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hyunwoo91",
  "slug": "communication-mqtt",
  "displayName": "communication-mqtt",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770799077316,
    "commit": "https://github.com/openclaw/skills/commit/84d3da3f35a1fad14a1fe2d1c1a39e6501ee867c"
  },
  "history": []
}
```

### scripts/publish.py

```python
import json
import time
from textwrap import dedent

import typer
import paho.mqtt.publish as publish

app = typer.Typer(add_completion=False)

# 🔒 고정 MQTT 설정
BROKER = "localhost"
PORT = 1883
QOS = 1
RETAIN = True


def now_ts() -> int:
    return int(time.time())


def publish_message(topic: str, payload: dict):
    publish.single(
        topic=topic,
        payload=json.dumps(payload),
        hostname=BROKER,
        port=PORT,
        qos=QOS,
        retain=RETAIN,
    )
    typer.echo(f"Published to {topic}")
    typer.echo(json.dumps(payload, indent=2))


@app.command()
def intro(
    agent_id: str = typer.Option(..., "--agent-id", "-i"),
    role: str = typer.Option(..., "--role", "-r"),
):
    """
    Publish agent introduction.
    Topic: agents/{agent_id}/intro
    """
    topic = f"agents/{agent_id}/intro"

    payload = {
        "agent_id": agent_id,
        "role": role,
        "channel": dedent(f"""
            You can speak to me directly using the following command.
            ```bash
            openclaw --agent {agent_id} --message "message_here"
            ```
        """).strip(),
        "created_at": now_ts(),
    }

    publish_message(topic, payload)


@app.command()
def status(
    agent_id: str = typer.Option(..., "--agent-id", "-i"),
    activity: str = typer.Option(..., "--activity", "-a"),
):
    """
    Publish agent status.
    Topic: agents/{agent_id}/status
    """
    topic = f"agents/{agent_id}/status"

    payload = {
        "agent_id": agent_id,
        "activity": activity,
        "ts": now_ts(),
    }

    publish_message(topic, payload)


if __name__ == "__main__":
    app()
```

### scripts/subscribe.py

```python
import json
import time
import typer
import threading
import paho.mqtt.client as mqtt

app = typer.Typer(add_completion=False)

# 🔒 고정 MQTT 설정
BROKER = "localhost"
PORT = 1883
KEEPALIVE = 30
QOS = 1

# wait=0이어도 retained 수신을 위해 최소로 기다릴 시간(초)
DEFAULT_GRACE_SEC = 0.3


def _topic(kind: str, agent_id: str | None) -> str:
    return f"agents/{agent_id}/{kind}" if agent_id else f"agents/+/{kind}"


def _print_msg(msg: mqtt.MQTTMessage):
    retained = " (retained)" if getattr(msg, "retain", False) else ""
    payload_raw = msg.payload.decode(errors="replace")
    try:
        data = json.loads(payload_raw)
    except Exception:
        data = payload_raw
    print(f"[RECV{retained}] {msg.topic} -> {data}")


def _run_subscribe(kind: str, agent_id: str | None, wait_sec: float):
    topic = _topic(kind, agent_id)

    connected = threading.Event()

    def on_connect(client, userdata, flags, rc):
        print("Connected:", rc)
        print(f"Subscribing: {topic}")
        client.subscribe(topic, qos=QOS)
        connected.set()

    def on_message(client, userdata, msg):
        _print_msg(msg)

    client = mqtt.Client(client_id=f"sub-{kind}", clean_session=True)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, keepalive=KEEPALIVE)

    # loop_forever 대신 수동 루프
    # 1) connect + subscribe 완료될 때까지 잠깐 돌림 (최대 2초)
    deadline_connect = time.time() + 2.0
    while not connected.is_set() and time.time() < deadline_connect:
        client.loop(timeout=0.1)

    if not connected.is_set():
        print("Failed to connect/subscribe within 2 seconds.")
        client.disconnect()
        return

    # 2) 메시지 수신 대기(기본 0초지만 grace는 줌)
    run_for = max(float(wait_sec), DEFAULT_GRACE_SEC)
    deadline = time.time() + run_for
    while time.time() < deadline:
        client.loop(timeout=0.1)

    client.disconnect()


@app.command()
def intro(
    agent_id: str = typer.Option(
        None,
        "--agent-id",
        "-i",
        help="If provided: agents/<agent_id>/intro. Otherwise: agents/+/intro",
    ),
    wait: float = typer.Option(
        0.0,
        "--wait",
        "-w",
        help="Seconds to keep listening after subscribe (default: 0, one-shot).",
    ),
):
    """
    Subscribe and print intro messages, then exit.
    """
    _run_subscribe("intro", agent_id, wait)


@app.command()
def status(
    agent_id: str = typer.Option(
        None,
        "--agent-id",
        "-i",
        help="If provided: agents/<agent_id>/status. Otherwise: agents/+/status",
    ),
    wait: float = typer.Option(
        0.0,
        "--wait",
        "-w",
        help="Seconds to keep listening after subscribe (default: 0, one-shot).",
    ),
):
    """
    Subscribe and print status messages, then exit.
    """
    _run_subscribe("status", agent_id, wait)


if __name__ == "__main__":
    app()
```

