"""Out-of-period Frontier replay and within-segment ordering counterfactuals."""
from __future__ import annotations

import argparse
from datetime import datetime
from itertools import groupby
import json
import math
from pathlib import Path
from random import Random
from statistics import fmean, quantiles

if __package__:
    from .frontier_2023 import SHA
    from .frontier_gaps import SLOTS, START, STEP, load
    from .frontier_thermal_replay import contiguous_runs, independent_envelope, replay
else:
    from frontier_2023 import SHA
    from frontier_gaps import SLOTS, START, STEP, load
    from frontier_thermal_replay import contiguous_runs, independent_envelope, replay

SPLIT = (datetime(2023, 10, 1) - START) // STEP
SEED = 20261216
TRIALS = 999


def p95(values):
    return quantiles(values, n=100, method="inclusive")[94]


def month(i):
    return (START + i * STEP).month


def blocks(runs, month_stratified):
    if not month_stratified:
        return [[run] for run in runs]
    return [[list(group) for _, group in groupby(run, key=lambda x: month(x[0]))]
            for run in runs]


def permute(blocked, rng):
    """Preserve timestamps, gaps and the value multiset of each stratum."""
    for run in blocked:
        out = []
        for block in run:
            values = [q for _, q in block]
            rng.shuffle(values)
            out.extend((i, v) for (i, _), v in zip(block, values, strict=True))
        yield out


def distribution(values, observed):
    lo, hi = quantiles(values, n=20, method="inclusive")[0], p95(values)
    return {
        "min": min(values),
        "p05": lo,
        "median": quantiles(values, n=2, method="inclusive")[0],
        "p95": hi,
        "max": max(values),
        "at_least_observed": sum(x >= observed for x in values),
    }


def evaluate(observed, trials=TRIALS, seed=SEED):
    if type(trials) is not int or trials < 2:
        raise ValueError("at least two permutations per comparison are required")
    train = list(contiguous_runs({i: q for i, (_, q) in observed.items() if i < SPLIT}))
    hold = list(contiguous_runs({i: q for i, (_, q) in observed.items() if i >= SPLIT}))
    train_values = [q for run in train for _, q in run]
    hold_values = [q for run in hold for _, q in run]
    if min(len(train_values), len(hold_values)) < 2:
        raise ValueError("each chronological window needs at least two observations")
    capacity = p95(train_values)
    actual = replay(hold, capacity)
    if not math.isclose(actual["storage_envelope_mwh"], independent_envelope(hold, capacity),
                        rel_tol=1e-8, abs_tol=1e-8):
        raise ValueError("independent envelope check differs")
    metrics = ("storage_envelope_mwh", "longest_overload_minutes")
    scenarios = {}
    for stratified in (False, True):
        name = "segment_month" if stratified else "segment"
        rng = Random(seed + int(stratified))
        grouping = blocks(hold, stratified)
        samples = {k: [] for k in metrics}
        for _ in range(trials):
            row = replay(permute(grouping, rng), capacity)
            if row["instant_overload_slots"] != actual["instant_overload_slots"]:
                raise ValueError("counterfactual changed exceedance count")
            for k in metrics:
                samples[k].append(row[k])
        scenarios[name] = {
            "seed": seed + int(stratified),
            "strata": sum(map(len, grouping)),
            "summary": {k: distribution(v, actual[k]) for k, v in samples.items()},
            "samples": samples,
        }
    return {
        "workbook_sha256": SHA,
        "training": {"period": "[2023-01-01, 2023-10-01)", "observed": len(train_values),
                     "missing": SPLIT - len(train_values), "segments": len(train),
                     "capacity_rule": "inclusive p95 of clipped reconstructed load"},
        "holdout": {"period": "[2023-10-01, 2024-01-01)", "observed": len(hold_values),
                    "missing": SLOTS - SPLIT - len(hold_values), "segments": len(hold),
                    "mean_mw": fmean(hold_values), "p95_mw": p95(hold_values)},
        "actual": actual,
        "permutations_per_scheme": trials,
        "counterfactuals": scenarios,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workbook", type=Path)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    result = evaluate(load(args.workbook))
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
