#!/usr/bin/env python3
"""Run Project NOOS's offline Python reproducibility checks."""

import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SNAPSHOTS = (
    ("models.run_scenarios", "results/capacity-v02.json"),
    ("models.independent_audit", "results/independent-audit-v021.json"),
    ("models.reviewed_capacity", "results/reviewed-capacity-v023.json"),
)


def difference(actual, expected, path="$"):
    """Return the first mismatch, ignoring key order and floating-point noise."""
    if type(actual) is not type(expected):
        return f"{path}: expected {type(expected).__name__}, got {type(actual).__name__}"
    if isinstance(expected, dict):
        missing = sorted(expected.keys() - actual.keys())
        extra = sorted(actual.keys() - expected.keys())
        if missing or extra:
            return f"{path}: missing keys {missing}; unexpected keys {extra}"
        for key in expected:
            mismatch = difference(actual[key], expected[key], f"{path}[{key!r}]")
            if mismatch:
                return mismatch
        return None
    if isinstance(expected, list):
        if len(actual) != len(expected):
            return f"{path}: expected {len(expected)} items, got {len(actual)}"
        for index, (item, reference) in enumerate(zip(actual, expected)):
            mismatch = difference(item, reference, f"{path}[{index}]")
            if mismatch:
                return mismatch
        return None
    if isinstance(expected, float):
        equal = math.isclose(actual, expected, rel_tol=1e-12, abs_tol=0.0)
    else:
        equal = actual == expected
    if not equal:
        return f"{path}: expected {expected!r}, got {actual!r}"
    return None


def run(*args, capture=False):
    return subprocess.run(
        [sys.executable, "-B", "-X", "utf8", *args],
        cwd=ROOT,
        check=True,
        encoding="utf-8",
        stdout=subprocess.PIPE if capture else None,
    )


def main():
    if sys.version_info < (3, 10):
        print("FAIL: Project NOOS requires Python 3.10 or later.", file=sys.stderr)
        return 1

    stage = "unit tests"
    try:
        print("Checking unit tests...", flush=True)
        run("-m", "unittest", "discover", "-s", "tests", "-v")
        for module, snapshot in SNAPSHOTS:
            stage = snapshot
            expected = json.loads((ROOT / snapshot).read_text(encoding="utf-8"))
            actual = json.loads(run("-m", module, capture=True).stdout)
            mismatch = difference(actual, expected)
            if mismatch:
                print(f"FAIL: {snapshot}: {mismatch}", file=sys.stderr)
                return 1
            print(f"OK: {snapshot}", flush=True)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"FAIL: {stage}: {exc}", file=sys.stderr)
        return 1

    print("PASS: unit tests and all 3 offline model snapshots.")
    print("Lean proofs and the external Frontier workbook were not checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
