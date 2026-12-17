"""Replay a bounded heat-removal toy model on the observed Frontier slots."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import statistics

if __package__:
    from .frontier_gaps import load, stamp, SLOTS
else:
    from frontier_gaps import load, stamp, SLOTS

DT_HOURS = 1 / 6

def contiguous_runs(slots):
    run = []
    for i, q in sorted(slots.items()):
        if type(i) is not int or i < 0 or not math.isfinite(q):
            raise ValueError("expected a nonnegative integer slot and finite MW")
        if run and i != run[-1][0] + 1:
            yield run
            run = []
        run.append((i, max(q, 0)))  # useful heat rejection load, not signed network balance
    if run:
        yield run

def replay(runs, removed_mw):
    """Ideal nonnegative backlog of unrejected energy (MWh), per observed segment."""
    if not math.isfinite(removed_mw) or removed_mw < 0:
        raise ValueError("removal capacity must be finite and nonnegative")
    peak = 0.0
    peak_at = None
    longest = 0
    overloaded = 0
    for run in runs:
        pending = 0.0
        streak = 0
        for i, q in run:
            if q > removed_mw:
                streak += 1
                overloaded += 1
                longest = max(longest, streak)
            else:
                streak = 0
            pending = max(0.0, pending + (q - removed_mw) * DT_HOURS)
            if pending > peak:
                peak, peak_at = pending, i
    return {"removal_mw": removed_mw, "storage_envelope_mwh": peak,
            "peak_slot": peak_at, "instant_overload_slots": overloaded,
            "longest_overload_minutes": longest*10}

def independent_envelope(runs, capacity):
    """Prefix-sum maximum interval excess, independent of the queue update."""
    best = 0.0
    for run in runs:
        cumul = minimum = 0.0
        for _, value in run:
            cumul += (value-capacity)*DT_HOURS
            best = max(best, cumul-minimum)
            minimum = min(minimum, cumul)
    return best

def min_removal(runs, storage_mwh, epsilon=0.001):
    if not math.isfinite(storage_mwh) or storage_mwh < 0 or not 0 < epsilon <= 0.1:
        raise ValueError("bad storage limit or tolerance")
    if not any(runs):
        raise ValueError("no observed segments")
    sup = max(q for run in runs for _,q in run)
    if replay(runs,0)["storage_envelope_mwh"] <= storage_mwh:
        return (0.0, 0.0)
    low, high = 0.0, sup
    for _ in range(80):
        if high-low<=epsilon:
            return low, high
        mid=(low+high)/2
        if replay(runs,mid)["storage_envelope_mwh"]<=storage_mwh:
            high=mid
        else:
            low=mid
    raise ValueError("could not bracket within the requested tolerance")

def evaluate(observed):
    signed = {i: q for i, (_,q) in observed.items()}
    runs = list(contiguous_runs(signed))
    if len(signed)<2:
        raise ValueError("need more than one observed timestamp")
    vals=[q for run in runs for _,q in run]
    typical=statistics.fmean(vals)
    p95=statistics.quantiles(vals,n=100,method="inclusive")[94]
    capacities = [("observed_mean",typical),("observed_p95",p95),
                  *((str(c)+"_mw",c) for c in (10,12,15,18,20,22))]
    table={}
    for name,c in capacities:
        row=replay(runs,c)
        if not math.isclose(independent_envelope(runs,c),row["storage_envelope_mwh"],
                            rel_tol=1e-8,abs_tol=1e-8):
            raise ValueError("independent energy-excess check differs")
        row["peak_slot_end"]=stamp(row["peak_slot"]+1) if row["peak_slot"] is not None else None
        table[name]=row
    inverse=[]
    for b in (0,1,5,10,25,50):
        low,high=min_removal(runs,b)
        inverse.append({"storage_mwh":b,"lower_removal_mw":low,"upper_removal_mw":high,
                        "upper_is_feasible":replay(runs,high)["storage_envelope_mwh"]<=b})
    return {"observed_slots":len(signed),"unobserved_slots":SLOTS-len(signed),
            "observed_segments":len(runs),"longest_segment_hours":max(map(len,runs))*DT_HOURS,
            "negative_signed_heat_samples_used_as_zero_load":sum(x<0 for x in signed.values()),
            "capacities":table,"inverse_capacity_bounds":inverse,
            "gap_policy":"Never interpolate or propagate storage through missing slots. Each observed segment starts empty.",
            "limits":"Constant removal, no losses, implementation or availability modeling; lower-bound envelope for this clipped secondary-loop proxy, not hardware sizing or full-year reliability."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("workbook",type=Path)
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    result=evaluate(load(a.workbook))
    s=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n"
    if a.output:
        a.output.write_text(s, encoding="utf-8")
    else:
        print(s, end="")

if __name__=="__main__":
    main()

