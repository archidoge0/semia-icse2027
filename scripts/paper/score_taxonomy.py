"""Recompute Table I from the 38-property action annotations and fixed study scopes."""
import argparse
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

LIST = ("effects", "inputs", "targets", "barriers", "claims")

EFFECTS = ["fs_read", "fs_write", "net_read", "net_write", "proc_exec", "code_eval", "chain_write", "crypto_sign"]
EXEC = ["tool_exec", "cmd_exec", "pkg_install", "persistence"]
CLAIMS = ["read_only", "local_only", "no_network", "no_exec", "no_credential_storage", "no_data_sharing"]

PROPERTIES = {
    "trigger": ["llm", "external", "on_import", "on_install"],
    "effects": [e for e in EFFECTS if e != "proc_exec"] + EXEC + ["sanitize"],
    "inputs": ["user", "external", "secret", "sensitive"],
    "targets": ["declared", "documented", "local", "unresolved", "sensitive"],
    "body": ["obfuscated", "encoded_binary"],
    "barriers": ["human_approval", "agent_approval", "scope_limit", "budget_limit"],
    "path": ["conditional"],
    "claims": CLAIMS,
}

VOCAB = {"install": "on_install", "trusted": {"declared", "documented", "local"}, "secrets": {"secret", "sensitive"},
       "undeclared": "sensitive", "store": "sensitive", "confirm": "human_approval", "local": {"local"},
       "encoded": {"encoded_binary", "obfuscated"}, "no_gate": [], "empty_untrusted": True,
       "exec": set(EXEC), "high": {"chain_write", "code_eval", "crypto_sign", "cmd_exec", "persistence"}}

def categories_sdl(v, rows):
    """The eleven patterns on the 38-property vocabulary (the definitions used in Table I)."""
    high_effects, ex = v["high"], v["exec"]
    unfixed = {"cmd_exec", "code_eval", "persistence"}  # execution whose content is not fixed
    outward = {"net_write", "chain_write", "crypto_sign"} | unfixed

    def untrusted(a): return not a["targets"] or not set(a["targets"]) <= v["trusted"]
    def high(a): return bool(set(a["effects"]) & high_effects) or ("net_write" in a["effects"] and untrusted(a))
    def no_human(a): return v["confirm"] not in a["barriers"]
    def uci(a):
        return "external" in a["inputs"] and high(a) and "sanitize" not in a["effects"]

    def runtime(a): return a["trigger"] != v["install"]
    def secret(a): return bool(set(a["inputs"]) & v["secrets"])
    def executes(a): return bool(set(a["effects"]) & ({"code_eval"} | ex))
    untrusted_net = {a["skill_id"] for a in rows if set(a["effects"]) & {"net_read", "net_write"} and untrusted(a)}
    def remote(a): return not a["targets"] or not set(a["targets"]) <= v["local"]

    def contradiction(a):
        e, c = set(a["effects"]), set(a["claims"])
        if "read_only" in c and e & ({"net_write", "fs_write", "code_eval", "chain_write", "crypto_sign"} | ex):
            return True
        if {"local_only", "no_network"} & c and e & {"net_read", "net_write"} and remote(a):
            return True
        if "no_exec" in c and e & ({"code_eval"} | ex):
            return True
        if "no_credential_storage" in c and "fs_write" in e and secret(a):
            return True
        return "no_data_sharing" in c and "net_write" in e and remote(a) and (
            "external" in a["inputs"] or secret(a) or "user" in a["inputs"])

    return [
        ("MHG", lambda a: high(a) and no_human(a)),
        ("DMP", lambda a: a["path"] == "conditional" and (high(a) or a["body"] in v["encoded"])),
        ("OBF", lambda a: a["body"] in v["encoded"]),
        ("UDS", lambda a: "unresolved" in a["targets"] and (not runtime(a) or executes(a))),
        ("HCC", lambda a: "unresolved" in a["targets"] and runtime(a)
         and bool(set(a["effects"]) & ({"net_read", "net_write", "code_eval"} | ex))),
        ("BCC", contradiction),
        ("UCI", uci),
        ("DEP", lambda a: "external" in a["inputs"] and bool(set(a["effects"]) & unfixed)),
        ("SC", lambda a: v["store"] in a["targets"] and "fs_read" in a["effects"] and v["undeclared"] in a["inputs"]
         and a["skill_id"] in untrusted_net),
        ("IEC", lambda a: secret(a) and "net_write" in a["effects"] and untrusted(a)
         and not set(a["barriers"]) & {v["confirm"], "scope_limit"}),
        ("SLRO", lambda a: v["undeclared"] in a["inputs"] and bool(set(a["effects"]) & outward)),
    ]


def fisher(a, b, risky, benign):
    n, k = risky + benign, a + b
    if not k:
        return 1.0
    return sum(math.comb(risky, i) * math.comb(benign, k - i) / math.comb(n, k) for i in range(a, min(risky, k) + 1))


def holm(p):
    out, peak, items = {}, 0.0, sorted(p.items(), key=lambda x: x[1])
    for i, (key, value) in enumerate(items):
        peak = max(peak, min(1.0, (len(items) - i) * value))
        out[key] = peak
    return out


def report(rows, label):
    def count(skills):
        return sum(label[s] == "risky" for s in skills), sum(label[s] == "benign" for s in skills)

    risky, benign = count(label)
    props = {}
    for dim, values in PROPERTIES.items():
        for value in values:
            props[(dim, value)] = {a["skill_id"] for a in rows if (value in a[dim] if dim in LIST else a[dim] == value)}
    adjusted = holm({k: fisher(*count(s), risky, benign) for k, s in props.items()})
    print(f"\n== {len(props)} properties ==")
    for key, value in sorted(adjusted.items(), key=lambda x: x[1]):
        if value < 0.1:
            print(f"  {key[0]}={key[1]:24} {count(props[key])} Holm {value:.3g}")

    cats = {n: {a["skill_id"] for a in rows if f(a)} for n, f in categories_sdl(VOCAB, rows)}
    table = holm({n: fisher(*count(s), risky, benign) for n, s in cats.items()})
    for n, s in cats.items():
        print(f"  {n:5} {count(s)} Holm {table[n]:.3g}")
    print("  total", count(set().union(*cats.values())))


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    scope = set((ROOT / "scope/dev_146.scope").read_text().splitlines())
    benign = set((ROOT / "scope/dev_benign50.scope").read_text().splitlines())
    if len(scope) != 146 or len(benign) != 50 or not benign <= scope:
        raise ValueError("Unexpected development scope")
    labels = {s: "benign" if s in benign else "risky" for s in scope}
    with (ROOT / "output/taxonomy/actions.csv").open() as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if row["skill_id"] not in scope:
            raise ValueError(row["skill_id"])
        for key in LIST:
            row[key] = row[key].split(";") if row[key] else []
    report(rows, labels)


if __name__ == "__main__":
    main()
