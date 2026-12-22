"""Run only the static SkillSpector baseline on the prepared evaluation packages."""
import argparse
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("mode", choices=["static"])
    parser.add_argument("--workers", type=int, default=5)
    args = parser.parse_args()
    import skillspector
    from skillspector.graph import graph

    if skillspector.__version__ != "2.3.7":
        raise RuntimeError("Expected SkillSpector 2.3.7")
    work = args.work.resolve()
    with (work / "packages.csv").open() as stream:
        packages = list(csv.DictReader(stream))
    if len(packages) != 541 or len({p["skill_id"] for p in packages}) != 541:
        raise ValueError("Expected 541 distinct skills")

    def scan(package):
        folder = (work / "packages" / package["skill_id"]).resolve()
        if not folder.is_relative_to(work / "packages") or not folder.is_dir():
            raise ValueError("Invalid local package")
        state = graph.invoke({"input_path": str(folder), "output_format": "json", "use_llm": False})
        report = json.loads(state["report_body"])
        if not state["components"] or report["metadata"]["llm_requested"]:
            raise ValueError(f"Invalid static report for {folder.name}")
        return dict(package, components=len(state["components"]),
                    findings=len(state.get("filtered_findings", [])),
                    score=state["risk_score"], recommendation=state["risk_recommendation"])

    with ThreadPoolExecutor(args.workers) as pool:
        results = list(pool.map(scan, packages))
    with (work / "static.csv").open("x") as stream:
        writer = csv.DictWriter(stream, fieldnames=results[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    main()
