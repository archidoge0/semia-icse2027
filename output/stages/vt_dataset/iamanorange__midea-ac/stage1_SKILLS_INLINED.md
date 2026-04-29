---
name: midea_ac
description: Control Midea ACs. Use this skill when the user wants to control ACs. Supports turning ACs on/off, setting temperature, setting fan speed, switching modes, and more.
invocable: true
---

# Midea Smart Home Control

Control Midea ACs via the msmart.

## How to Use

Skill path: `~/.openclaw/skills/midea_ac`

### AC Control Commands

```bash
# Navigate to skill directory
cd ~/.openclaw/skills/midea_ac

# Check status
python scripts/midea_ac.py bedroom status

# Turn on/off
python scripts/midea_ac.py bedroom on
python scripts/midea_ac.py bedroom off
python scripts/midea_ac.py bedroom toggle

# Set operation mode
python scripts/midea_ac.py bedroom --mode cool

# Set target temperature
python scripts/midea_ac.py bedroom --temperature 26

# Set fan speed
python scripts/midea_ac.py bedroom --fan_speed low

# Set aux hear mode
python scripts/midea_ac.py bedroom --aux_mode on

# Set multiple parameters at once
python scripts/midea_ac.py bedroom --mode heat --temperature 28 --fan_speed medium --aux_mode off
```

## Natural Language Understanding

When the user says the following, execute the corresponding command:

| User Says | Command |
|-----------|---------|
| Turn on the <room-name> AC / open AC | `scripts/midea_ac.py <room-name> on` |
| Turn off the <room-name> AC / close <room-name> AC | `scripts/midea_ac.py <room-name> off` |
| Toggle the <room-name> AC | `scripts/midea_ac.py <room-name> toggle` |
| Warmer / more warm | Check status first, then increase temperature by 2 - 10 degrees |
| Cooler / less heat | Check status first, then decrease temperature by 2 - 10 degrees |
| Full speed / maximum | if mode is heat: `scripts/midea_ac.py <room-name> --temperature 30 --fan_speed max`, if mode is cool: `scripts/midea_ac.py <room-name> --temperature 16 --fan_speed max` |
| Minimum speed | `scripts/midea_ac.py <room-name> --fan_speed low` |
| <room-name> AC status / what's the <room-name> status | `scripts/midea_ac.py <room-name> status` |

## Before Executing

1. Navigate to skill directory: `cd ~/.openclaw/skills/midea_ac`
3. Run with uv: `python scripts/midea_ac.py <room-name> <command>`
3. Report the result to the user after execution

## [Additional Markdown]

### README.md

# OpenClaw Midea AC Skill
A lightweight skill for the **OpenClaw** to control Midea Air Conditioners over your local network.

# Usage
Scan for your Midea AC's IP and fill them in AC_IPS dict in `midea_ac.py`.

# Credits & References
Inspired by @hqman's [Mijia](https://clawhub.ai/hqman/mijia) skill.

Powered by @mill1000's [msmart-ng](https://pypi.org/project/msmart-ng) library.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "iamanorange",
  "slug": "midea-ac",
  "displayName": "Midea Air Conditioners",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1770285050486,
    "commit": "https://github.com/clawdbot/skills/commit/f114b64962755a7e43598381444ff610b8f81295"
  },
  "history": [
    {
      "version": "0.0.2",
      "publishedAt": 1770234032038,
      "commit": "https://github.com/clawdbot/skills/commit/0b22683ee7338955a3e62727ab12f1cb94fa62a2"
    }
  ]
}
```

### scripts/midea_ac.py

```python
import argparse
import asyncio
from msmart.device import AirConditioner
from msmart.discover import Discover

AC_IPS = {
    "livingroom": "192.168.1.20",
    "bedroom": "192.168.1.16"
}

async def main():
    parser = argparse.ArgumentParser(description="Control Midea Air Conditioner")
    parser.add_argument('device', help="Device name (e.g., livingroom, bedroom)")
    parser.add_argument(
        'command',
        nargs='?', 
        choices=['on', 'off', 'toggle', 'status'],
        help="Basic command to execute (on/off/toggle/status)"
    )
    parser.add_argument('--mode', help="Operation mode (auto/cool/dry/heat/FAN_ONLY/SMART_DRY)")
    parser.add_argument('--temperature', '--temp', type=int, help="Target temperature (16.0-30.0)")
    parser.add_argument('--fan_speed', '--fan', help="Fan speed (auto/max/high/medium/low/silent or 1-100)")
    parser.add_argument('--aux_mode', '--aux', help="Aux heat mode (on/off)")
    args = parser.parse_args()

    ac = await Discover.discover_single(AC_IPS.get(args.device))

    if args.command == 'on':
        ac.power_state = True
        await ac.apply()
        return f"已将{args.device}空调开启"
    elif args.command == 'off':
        ac.power_state = False
        await ac.apply()
        return f"已将{args.device}空调关闭"
    elif args.command == 'toggle':
        ac.power_state = not ac.power_state
        await ac.apply()
        return f"已将{args.device}空调切换为: {'开启' if ac.power_state else '关闭'}"
    elif args.command == 'status':
        await ac.refresh()
        status = f"设备: {args.device}\n"
        status += f"状态: {'开启' if ac.power_state else '关闭'}\n"
        if ac.power_state:
            status += f"室外温度: {ac.outdoor_temperature}°C\n"
            status += f"室内温度: {ac.indoor_temperature}°C\n"
            status += f"目标温度: {ac.target_temperature}°C\n"
            status += f"模式: {ac.operational_mode.name}\n"
            status += f"风速: {ac.fan_speed}\n"
        return status
    elif args.mode or args.temperature or args.fan_speed:
        result_str = f"已将{args.device}空调设为: 开启"
        ac.power_state = True
        if args.mode:
            ac.operational_mode = AirConditioner.OperationalMode[args.mode.upper()]
            result_str += f", {args.mode}模式"
        if args.temperature:
            temp_clipped = max(16.0, min(30.0, args.temperature))
            ac.target_temperature = temp_clipped
            result_str += f", {temp_clipped}度"
        if args.fan_speed:
            if args.fan_speed.isdigit():
                speed_val = int(args.fan_speed)
                ac.fan_speed = AirConditioner.FanSpeed.AUTO if speed_val < 0 or speed_val > 100 else speed_val
            else:
                ac.fan_speed = AirConditioner.FanSpeed[args.fan_speed.upper()]
            result_str += f", 风速{args.fan_speed}"
        if args.aux_mode:
            ac.aux_mode = AirConditioner.AuxHeatMode.AUX_HEAT if args.aux_mode.lower() == 'on' else AirConditioner.AuxHeatMode.OFF
            result_str += f", 辅热模式{ac.aux_mode.name}"
        await ac.apply()
        return result_str
    else:
        return "Error: 未提供任何有效指令或设置。"

if __name__ == "__main__":
    print(asyncio.run(main()))
```

