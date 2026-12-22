---
name: simple-random-interaction-designer
description: Decide whether OpenClaw should send a spontaneous ping to the user during periodic checks, and choose a randomized interaction type when a ping is appropriate. Use when scheduling or executing human-like proactive check-ins.
metadata: {"homepage":"https://docs.openclaw.ai/tools/skills","env":[],"network":"optional","version":"1.0.0","notes":"Uses local randomness to decide interact/no-interact and select one interaction type from a fixed list"}
---

# Simple Random Interaction Designer

Use this skill to simulate spontaneous, human-like pings during periodic checks.
Use `{baseDir}/scripts/random_interaction_designer.py` as the default execution path.

## Workflow
1. Run the script once per scheduled check interval.
2. Read `should_interact` from the JSON output.
3. Stop immediately if `should_interact` is `false`.
4. If `should_interact` is `true`, use `interaction_type` to generate the outgoing ping.
5. For data-dependent interaction types, do best-effort retrieval using any available tools, skills, or MCP integrations before drafting the message.
6. If real data cannot be retrieved, switch interaction type to `Joke` and send a simple interaction that requires no external data.

## Primary Tooling
- Script path: `{baseDir}/scripts/random_interaction_designer.py`
- Runtime: Python 3, standard library only.

Preferred command:
- `python {baseDir}/scripts/random_interaction_designer.py`

## Output Contract
- `should_interact` (`true` or `false`)
- `yes_probability_percent` (integer between 25 and 75)
- `roll_percent` (integer between 1 and 100)
- `interaction_type` (present only when `should_interact` is `true`)

Supported interaction types:
1. `System status update`
2. `Weather update`
3. `Personality-based random fact`
4. `Current events update`
5. `User status update`
6. `Joke`
7. `Calendar reminder`
8. `Email inbox summary`
9. `Traffic or commute update`
10. `Finance or crypto market snapshot`

## Real Data Policy
- Treat `System status update`, `Weather update`, `Current events update`, `User status update`, `Calendar reminder`, `Email inbox summary`, `Traffic or commute update`, and `Finance or crypto market snapshot` as data-dependent types.
- Use best efforts to fetch live or account-backed data through the tools and skills currently available in the run.
- Do not invent external facts when those sources are unavailable.
- Fall back to `Joke` when data retrieval fails, times out, or is not authorized.

## Error Handling
- If execution fails, surface the Python error message and rerun.
- If output is not valid JSON, treat it as a hard failure and rerun.
- If `interaction_type` is missing while `should_interact` is `true`, rerun and discard the invalid result.

## Minimal Examples

```bash
python {baseDir}/scripts/random_interaction_designer.py
python {baseDir}/scripts/random_interaction_designer.py --seed 42
```

```powershell
python "{baseDir}/scripts/random_interaction_designer.py"
python "{baseDir}/scripts/random_interaction_designer.py" --seed 42
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fjrevoredo",
  "slug": "simple-random-interaction-designer",
  "displayName": "Simple Random Interaction Designer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771607517447,
    "commit": "https://github.com/openclaw/skills/commit/6ac7cbb6304aa205b8e8bfd81223c593daa448bb"
  },
  "history": []
}
```

### scripts/random_interaction_designer.py

```python
#!/usr/bin/env python3
"""Random interaction decision helper for OpenClaw periodic pings."""

from __future__ import annotations

import argparse
import json
import random
import sys
from typing import Dict, Optional

INTERACTION_TYPES = [
    "System status update",
    "Weather update",
    "Personality-based random fact",
    "Current events update",
    "User status update",
    "Joke",
    "Calendar reminder",
    "Email inbox summary",
    "Traffic or commute update",
    "Finance market snapshot",
]


def build_decision(rng: random.Random) -> Dict[str, object]:
    yes_probability_percent = rng.randint(25, 75)
    roll_percent = rng.randint(1, 100)
    should_interact = roll_percent <= yes_probability_percent

    decision: Dict[str, object] = {
        "should_interact": should_interact,
        "yes_probability_percent": yes_probability_percent,
        "roll_percent": roll_percent,
    }

    if should_interact:
        decision["interaction_type"] = rng.choice(INTERACTION_TYPES)

    return decision


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Decide whether OpenClaw should send a spontaneous interaction."
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Optional deterministic random seed for repeatable results.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv)
    rng = random.Random(args.seed)
    decision = build_decision(rng)
    json.dump(decision, sys.stdout, ensure_ascii=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

