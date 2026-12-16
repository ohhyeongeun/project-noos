"""Run auditable multi-resource scenarios and deterministic sensitivity."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
from models.multi_capacity import NAMES, Resources, radiator_capacity, solve

ROOT = Path(__file__).resolve().parents[1]

def evaluate(config):
    budget = Resources(**(config["budget"] | {"heat_w": radiator_capacity(**config["radiator"])}))
    totals = [Resources(**v) for v in config["reserves"].values()]
    overhead = {k: sum(getattr(v, k) for v in totals) for k in NAMES}
    records = config["archival"]["records"]
    bytes_per_record = config["archival"]["bytes_per_record"]
    if type(records) is not int or type(bytes_per_record) is not int or min(records, bytes_per_record) < 0:
        raise ValueError("archive record count and bytes per record must be nonnegative integers")
    archive_bytes = records * bytes_per_record
    overhead["memory_bytes"] += archive_bytes
    reserves = Resources(**overhead)
    profiles = {k: Resources(**v) for k, v in config["profiles"].items()}

    def run(weights, available):
        if set(weights) != set(profiles):
            raise ValueError("scenario weights must name each profile exactly once")
        result = solve(available, reserves, {k: (weights[k], v) for k, v in profiles.items()})
        result["weights"] = weights
        result["power_only_scale"] = result["ceilings"]["power_w"]
        if result["feasible"]:
            result["used_at_joint_limit"] = {k: overhead[k] + result["scale"] * result["per_entity"][k]
                                             for k in NAMES}
        return result

    runs = {k: run(w, budget) for k, w in config["scenarios"].items()}
    sweeps = []
    for k in config["sensitivity"]["resources"]:
        for factor in config["sensitivity"]["factors"]:
            varied = asdict(budget)
            varied[k] *= factor
            result = run(config["scenarios"]["balanced"], Resources(**varied))
            sweeps.append({"resource": k, "factor": factor, "scale": result["scale"],
                           "limiting": result["limiting"], "feasible": result["feasible"]})
    return {"version": config["version"], "profile_order": list(profiles), "budget": asdict(budget),
            "fixed_reserves_including_archive": overhead, "archive_bytes": archive_bytes,
            "scenarios": runs, "sensitivity_balanced": sweeps}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=ROOT / "scenarios" / "capacity-v02.json")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = evaluate(json.loads(args.config.read_text(encoding="utf-8")))
    payload = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")

if __name__ == "__main__":
    main()

