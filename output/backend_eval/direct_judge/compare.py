"""Reconstruct the 541-skill component comparison without calling a model."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def table(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    data = {r["skill_id"]: r for r in rows}
    assert len(data) == len(rows) == 541
    return data


def compare():
    archived = table(BASE / "baselines/predictions.csv")
    components = table(BASE / "opus_components.csv")
    assert set(archived) == set(components)
    digest = hashlib.sha256((HERE / "system.txt").read_bytes()).hexdigest()
    data = [json.loads(x) for x in (HERE / "supplement.jsonl").read_text().splitlines()]
    missing = {k for k, r in archived.items() if r["historical_direct"] == "NA"}
    assert len(data) == len(missing) == 11 and {r["skill_id"] for r in data} == missing
    extra = {}
    for r in data:
        k = r["skill_id"]
        assert r["document_sha256"] == archived[k]["document_sha256"]
        assert r["system_sha256"] == digest
        call, = r["usage"]
        assert call["response_model"] == "claude-opus-4-6" and call["stop_reason"] == "end_turn"
        extra[k] = int(bool(r["positive_keys"]))
    rows = []
    for k, r in archived.items():
        c = components[k]
        assert int(r["final"]) == (c["final"] != "NONE")
        assert int(r["opus46"]) == (c["full"] != "NONE")
        assert c["initial_valid"] == "1" or c["single_pass"] == "NONE"
        rows.append(dict(skill_id=k, gold=int(r["final"]),
                         direct=extra[k] if k in missing else int(r["historical_direct"]),
                         single_pass=int(c["single_pass"] != "NONE"),
                         full=int(r["opus46"])))
    gold = {r["skill_id"] for r in rows if r["gold"]}
    assert len(gold) == 233
    metrics = []
    for method in ("direct", "single_pass", "full"):
        flags = {r["skill_id"] for r in rows if r[method]}
        tp = len(flags & gold)
        metrics.append(dict(method=method, n=len(rows), tp=tp, fp=len(flags-gold), fn=len(gold-flags),
                            tn=len(rows)-len(flags|gold), precision_pct=f"{100*tp/len(flags):.4f}",
                            recall_pct=f"{100*tp/len(gold):.4f}", f1_pct=f"{200*tp/(len(flags)+len(gold)):.4f}"))
    return rows, metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows, metrics = compare()
    for name, records in (("predictions.csv", rows), ("metrics.csv", metrics)):
        text = io.StringIO()
        writer = csv.DictWriter(text, fieldnames=records[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
        if args.write:
            (HERE / name).write_text(text.getvalue())
        elif (HERE / name).read_bytes() != text.getvalue().encode():
            raise SystemExit(f"Unexpected results in {name}")
    print(text.getvalue(), end="")
