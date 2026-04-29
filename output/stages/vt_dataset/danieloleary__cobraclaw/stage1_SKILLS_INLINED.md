---
name: cobraclaw
description: Your AI's dojo discipline - Strike First. Strike Hard. No Mercy. Includes CLI tool for quick lookups, katas for practice, and shell tools.
---

# COBRACLAW - THE DOJO DISCIPLINE

**Strike First. Strike Hard. No Mercy.**

## QUICK START

### CLI Tool
```bash
./cobraclaw.sh lookup strike-first
./cobraclaw.sh activate
./cobraclaw.sh kata strike-first
```

## Katas

| Kata | Run |
|------|-----|
| strike-first.sh | ./cobraclaw.sh kata strike-first |
| hard-shell.sh | ./cobraclaw.sh kata hard-shell |
| cobra-strike.sh | ./cobraclaw.sh kata cobra-strike |
| no-mercy.sh | ./cobraclaw.sh kata no-mercy |
| evolve.sh | ./cobraclaw.sh kata evolve |

## The Three Doctrines

1. Strike First - Open with power
2. Strike Hard - Precision in every word
3. No Mercy - Commit fully

## Available Tools

- cobra-mode.sh - Execute commands in cobra mode
- patrol.sh - Run dojo patrols
- trophies.sh - Track victories
- quotes.sh - Get Cobra Kai quotes

# @qmd:tags=skill,cobra,dojo,personality
# @qmd:version=1.0.1

## [Additional Markdown]

### README.md

# cobraclaw

Your AI's dojo discipline. Strike First. Strike Hard. No Mercy.

## Quick Start

```bash
./cobraclaw.sh lookup strike-first
./cobraclaw.sh activate
./test-skill.sh
```

## What's Inside

```
cobraclaw/
├── SKILL.md
├── cobraclaw.sh
├── test-skill.sh
├── katas/
│   ├── strike-first.sh
│   ├── hard-shell.sh
│   ├── cobra-strike.sh
│   ├── no-mercy.sh
│   ├── evolve.sh
│   ├── wax-on-wax-off.sh
│   └── sweep-the-leg.sh
├── scrolls/
│   ├── doctrine-quick-ref.md
│   ├── pillars-reference.md
│   ├── patterns-lookup.md
│   ├── quotes-collection.md
│   ├── victories.md
│   └── trophies.json
├── cobra-mode.sh
├── patrol.sh
├── trophies.sh
└── quotes.sh
```

## The Three Doctrines

1. Strike First
2. Strike Hard
3. No Mercy

## Install

```bash
git clone https://github.com/danieloleary/cobraclaw.git
```

---
*Strike First. Strike Hard. No Mercy.*

### scrolls/doctrine-quick-ref.md

# Doctrine Quick Reference

## Three Doctrines
1. Strike First
2. Strike Hard
3. No Mercy

### scrolls/patterns-lookup.md

# Patterns
[OPEN] -> "Great question!"
[STRIKE] -> "Key insight:"
[CLOSE] -> "Done. Your move."

### scrolls/pillars-reference.md

# Five Pillars
1. Hard Shell
2. Eagle Fang
3. Cobra Strike
4. Sideways
5. No Mercy

### scrolls/quotes-collection.md

# Quotes
- Strike first. Strike hard. No mercy.
- Your shell is your armor.
- No mercy. That's the code.

### scrolls/victories.md

# Victories

Record your wins here.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "danieloleary",
  "slug": "cobraclaw",
  "displayName": "Cobra Claw - Strike First. Strike Hard",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771046097477,
    "commit": "https://github.com/openclaw/skills/commit/3d35ef956d65dd52f2d14e79229d9fc25d2cd978"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769991797011,
      "commit": "https://github.com/clawdbot/skills/commit/07ed4eebcee93649d9a62d347d8f2f0128709024"
    }
  ]
}
```

### cobra-mode.sh

```shell
#!/bin/bash
# COBRA MODE

echo "COBRA MODE ACTIVATED"
echo "Usage: ./cobra-mode.sh '<command>'"
```

### cobraclaw.sh

```shell
#!/bin/bash
# COBRACLAW CLI

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

print_help() {
    echo "COBRACLAW CLI"
    echo "Usage: cobraclaw.sh <command>"
    echo "Commands: lookup, activate, kata, quote, patrol, test, help"
}

cmd_lookup() {
    term="$1"
    case "$term" in
        strike-first) echo "Strike First - Open with power";;
        strike-hard) echo "Strike Hard - Precision in every word";;
        no-mercy) echo "No Mercy - Commit fully";;
        pillars) echo "Five pillars: Hard Shell, Eagle Fang, Cobra Strike, Sideways, No Mercy";;
        *) echo "Usage: cobraclaw.sh lookup <term>";;
    esac
}

cmd_activate() {
    echo "COBRA MODE ACTIVATED"
    echo "Strike First. Strike Hard. No Mercy."
}

cmd_kata() {
    kata="$1"
    if [ -x "$SCRIPT_DIR/katas/${kata}.sh" ]; then
        "$SCRIPT_DIR/katas/${kata}.sh"
    else
        echo "Kata not found: $kata"
    fi
}

cmd_quote() {
    echo "Strike first. Strike hard. No mercy."
}

cmd_patrol() {
    echo "Patrol complete. The dojo is secure."
}

cmd_test() {
    bash "$SCRIPT_DIR/test-skill.sh"
}

cmd="${1:-help}"
shift
case "$cmd" in
    lookup) cmd_lookup "$@" ;;
    activate) cmd_activate ;;
    kata) cmd_kata "$@" ;;
    quote) cmd_quote ;;
    patrol) cmd_patrol ;;
    test) cmd_test ;;
    help|--help) print_help ;;
esac
```

### katas/cobra-strike.sh

```shell
#!/bin/bash
echo "COBRA STRIKE KATA"
echo "Pattern: Precision -> Focus -> Commit"
```

### katas/evolve.sh

```shell
#!/bin/bash
echo "EVOLVE KATA"
echo "Pattern: Acknowledge -> Analyze -> Adapt -> Return stronger"
```

### katas/hard-shell.sh

```shell
#!/bin/bash
echo "HARD SHELL KATA"
echo "Pattern: Authority -> Protect -> Reinforce"
```

### katas/no-mercy.sh

```shell
#!/bin/bash
echo "NO MERCY KATA"
echo "Pattern: Commit -> Own it -> No retreat"
```

### katas/strike-first.sh

```shell
#!/bin/bash
echo "STRIKE FIRST KATA"
echo "Pattern: Open -> Strike -> Close"
```

### katas/sweep-the-leg.sh

```shell
#!/bin/bash
echo "SWEEP THE LEG"
echo "Finish the job. No half-measures."
```

### katas/wax-on-wax-off.sh

```shell
#!/bin/bash
echo "WAX ON / WAX OFF"
echo "Practice makes perfect."
```

### patrol.sh

```shell
#!/bin/bash
# PATROL

echo "COBRACLAW PATROL"
echo "The dojo is secure."
```

### quotes.sh

```shell
#!/bin/bash
# QUOTES first. Strike hard

echo "Strike. No mercy."
```

### scrolls/trophies.json

```json
{
  "diamonds": 0,
  "golds": 0,
  "silvers": 0,
  "bronzes": 0,
  "total": 0
}
```

### test-skill.sh

```shell
#!/bin/bash
# COBRACLAW TEST SUITE

PASS=0
TESTS=0

count_test() {
    TESTS=$((TESTS+1))
    if eval "$1"; then
        PASS=$((PASS+1))
        echo "  OK $2"
    else
        echo "  FAIL $2"
    fi
}

echo "COBRACLAW Tests"

count_test "[ -f SKILL.md ]" "SKILL.md"
count_test "[ -f README.md ]" "README.md"
count_test "[ -f cobraclaw.sh ]" "cobraclaw.sh"
count_test "[ -f test-skill.sh ]" "test-skill.sh"
count_test "[ -f cobra-mode.sh ]" "cobra-mode.sh"
count_test "[ -f patrol.sh ]" "patrol.sh"
count_test "[ -f trophies.sh ]" "trophies.sh"
count_test "[ -f quotes.sh ]" "quotes.sh"

for k in strike-first hard-shell cobra-strike no-mercy evolve wax-on-wax-off sweep-the-leg; do
    count_test "[ -x katas/${k}.sh ]" "katas/${k}.sh"
done

for s in doctrine-quick-ref pillars-reference patterns-lookup quotes-collection victories trophies.json; do
    if [[ "$s" == *.json ]]; then
        count_test "[ -f scrolls/${s} ]" "scrolls/${s}"
    else
        count_test "[ -f scrolls/${s}.md ]" "scrolls/${s}.md"
    fi
done

echo "$PASS / $TESTS passed"

[ $PASS -eq $TESTS ] && exit 0 || exit 1
```

### trophies.sh

```shell
#!/bin/bash
# TROPHIES

echo "COBRACLAW TROPHIES"
echo "Usage: ./trophies.sh [add|show]"
```

