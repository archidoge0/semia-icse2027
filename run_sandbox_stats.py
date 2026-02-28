import csv, json, os
log_dir = "output/sandbox-logs"
skills = []
for f in sorted(os.listdir(log_dir)):
    if not f.endswith(".json"):
        continue
    with open(os.path.join(log_dir, f)) as fh:
        d = json.load(fh)
    skills.append({"skill_id": d["skill_id"], "success": d["success"], "duration_s": d["duration_ms"] / 1000, "risk_level": d["risk_level"], "raw_risks": len(d.get("raw_risks", [])), "canonical": d.get("canonical_labels", [])})
print("Total skills:", len(skills))
print("Success:", sum(1 for s in skills if s["success"]), "/", len(skills))
durations = [s["duration_s"] for s in skills]
print("Duration stats:")
print("  Min:", min(durations), "s")
print("  Max:", max(durations), "s")
print("  Mean:", sum(durations)/len(durations), "s")
print("  Median:", sorted(durations)[len(durations)//2], "s")
print("  Total (sequential):", sum(durations), "s")
print("  Wall time (4 workers): 187.6s")
print("  Effective parallelism:", sum(durations)/187.6)
risk_counts = {}
for s in skills:
    rl = s["risk_level"]
    risk_counts[rl] = risk_counts.get(rl, 0) + 1
print("Risk levels:", risk_counts)
print("Top 5 slowest:")
for s in sorted(skills, key=lambda x: -x["duration_s"])[:5]:
    print(" ", s["skill_id"], s["duration_s"], "s risk=", s["risk_level"])
print("Top 5 fastest:")
for s in sorted(skills, key=lambda x: x["duration_s"])[:5]:
    print(" ", s["skill_id"], s["duration_s"], "s risk=", s["risk_level"])
print("CSV output:")
with open("output/benchmark_sandbox.csv") as f:
    for row in csv.DictReader(f):
        print(" ", row["skill_id"], "labels=", row.get("malicious_labels",""), "info=", row.get("sandbox_info",""))
