"""Convert an SDL file from the earlier syntax to the paper's syntax (Fig. 3).

  skill(s), part_of(a, s)        dropped (the root is the reserved node "main")
  call(c) + part_of(c, a)        call(c, a), written where call(c) was
  ctrl(c1, c2, "T")              ctrl(c1, c2)
  ctrl(c1, c2, cond)             ctrl_condition(c1, c2, cond)
  claim(s, k)                    claim(k)
  effect(c, "sanitize")          gate(a, "sanitization") on c's action

Comments, the #include line, and every other fact are kept in place.

Usage: python3 scripts/sdl/convert_sdl.py OLD.dl NEW.dl
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FACT = re.compile(r'^(\s*)(\w+)\((.*)\)\s*\.\s*$')
ARG = re.compile(r'"((?:[^"\\]|\\.)*)"')


def q(*args: str) -> str:
    return ", ".join(f'"{a}"' for a in args)


def convert(text: str) -> str:
    lines = text.splitlines()
    parsed = []
    for line in lines:
        m = FACT.match(line)
        parsed.append((m.group(1), m.group(2), ARG.findall(m.group(3))) if m else None)
    skills = {args[0] for p in parsed if p and p[1] == "skill" for args in [p[2]]}
    call_action = {p[2][0]: p[2][1] for p in parsed
                   if p and p[1] == "part_of" and len(p[2]) == 2 and p[2][1] not in skills}
    out, gated = [], set()
    for line, p in zip(lines, parsed):
        if not p:
            out.append(line)
            continue
        indent, rel, args = p
        if rel == "skill" or (rel == "part_of" and (args[1] in skills or args[0] in call_action)):
            continue
        if rel == "call":
            out.append(f'{indent}call({q(args[0], call_action.get(args[0], "?"))}).')
        elif rel == "ctrl":
            c1, c2, cond = args
            out.append(f'{indent}ctrl({q(c1, c2)}).' if cond == "T"
                       else f'{indent}ctrl_condition({q(c1, c2, cond)}).')
        elif rel == "claim":
            out.append(f'{indent}claim({q(args[-1])}).')
        elif rel == "effect" and args[1] == "sanitize":
            a = call_action.get(args[0], "?")
            if a not in gated:
                gated.add(a)
                out.append(f'{indent}gate({q(a, "sanitization")}).')
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def main() -> None:
    src, dst = map(Path, sys.argv[1:3])
    dst.write_text(convert(src.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
