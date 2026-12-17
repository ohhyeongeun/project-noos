"""Explicit gap audit; never replace an observed value or bridge long outages."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timedelta
import hashlib
import json
from itertools import groupby
import math
from pathlib import Path
import random
import statistics

if __package__:
    from .frontier_2023 import FIELDS, SHA, calc_heat_mw, is_number
else:
    from frontier_2023 import FIELDS, SHA, calc_heat_mw, is_number

START=datetime(2023,1,1)
SLOTS=365*144
STEP=timedelta(minutes=10)

def gaps(known,n=SLOTS):
    absent=(i for i in range(n) if i not in known)
    for _,group in groupby(enumerate(absent),lambda a:a[1]-a[0]):
        block=[i for _,i in group]
        yield block[0],len(block)

def stamp(i):
    return (START+i*STEP).isoformat(sep=" ",timespec="minutes")

def interpolate(known, left, right, i):
    f=(i-left)/(right-left)
    return tuple(a+f*(b-a) for a,b in zip(known[left],known[right],strict=True))

def selective(known, runs, max_slots=3):
    for start,size in runs:
        left,right=start-1,start+size
        if size<=max_slots and left in known and right in known:
            for i in range(start,right):
                yield i,size,interpolate(known,left,right,i)

def backtest(known, n=SLOTS):
    rng=random.Random(371449)
    out={}
    for size in (1,2,3,6,12,24,72,144):
        candidates=[i for i in range(1,n-size) if i-1 in known and i+size in known
                    and all(j in known for j in range(i,i+size))]
        rng.shuffle(candidates)
        # Ensure sampled blocks and their endpoints do not overlap within size.
        used=set()
        starts=[]
        for i in candidates:
            block=range(i-1,i+size+1)
            if not any(j in used for j in block):
                used.update(block)
                starts.append(i)
            if len(starts) == 300:
                break
        if not starts:
            continue
        errors={k:[[],[]] for k in ("linear","previous","same_time_previous_week")}
        for i in starts:
            for j in range(i,i+size):
                estimates={"linear":interpolate(known,i-1,i+size,j),"previous":known[i-1]}
                if j-1008 in known and j-1008<i-1:
                    estimates["same_time_previous_week"]=known[j-1008]
                for k,v in estimates.items():
                    for ix in (0,1):
                        errors[k][ix].append(abs(v[ix]-known[j][ix]))
        out[str(size)]={"blocks":len(starts),"missing_minutes_per_block":size*10,
            "methods":{k:{"points":len(v[0]),"facility_MAE_MW":statistics.fmean(v[0]),
                          "heat_MAE_MW":statistics.fmean(v[1]),
                          "facility_p95_AE_MW":statistics.quantiles(v[0],n=100,method="inclusive")[94],
                          "heat_p95_AE_MW":statistics.quantiles(v[1],n=100,method="inclusive")[94]}
                       for k,v in errors.items() if len(v[0])>1}}
    return out

def load(path):
    from openpyxl import load_workbook
    dig=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(2**20), b""):
            dig.update(chunk)
    if dig.hexdigest() != SHA:
        raise ValueError("unexpected workbook SHA-256")
    w = load_workbook(path, read_only=True, data_only=True, keep_links=False)
    try:
        it = w["Frontier2023"].iter_rows(max_col=18, values_only=True)
        if tuple(x.strip() for x in next(it)) != FIELDS:
            raise ValueError("workbook fields differ")
        next(it)
        known = {}
        for a in it:
            if a[0] is None:
                continue
            sec = (a[0] - START).total_seconds()
            i = round(sec / 600)
            if not 0 <= i < SLOTS or abs(sec - 600 * i) > 1 or i in known:
                raise ValueError("invalid or duplicate time grid")
            if not all(is_number(a[j]) for j in (1, 2, 3, 4, 5, 6, 8, 16)):
                raise ValueError("missing fields inside an observed timestamp")
            known[i] = (a[16], calc_heat_mw([(a[j], a[j + 1]) for j in (1, 3, 5)], a[8]))
        return known
    finally:
        w.close()

def summarize(known, runs, imputed):
    counts=Counter(length for start,length in runs)
    missing=sum(length for start,length in runs)
    original=[math.fsum(v[j] for v in known.values())/6 for j in (0,1)]
    added=[math.fsum(v[j] for _,_,v in imputed)/6 for j in (0,1)]
    return {"source_workbook_sha256":SHA,"expected":SLOTS,"observed":len(known),"missing":missing,
            "missing_hours":missing/6,"gap_count":len(runs),"gap_counts_by_missing_slots":dict(sorted(counts.items())),
            "largest_gaps":[{"start":stamp(i),"end_exclusive":stamp(i+n),"missing_slots":n,"hours":n/6}
                            for i,n in sorted(runs,key=lambda pair:-pair[1])[:15]],
            "short_slots_filled":len(imputed),"unfilled_slots":missing-len(imputed),
            "observed_slot_energy_MWh":{"facility":original[0],"signed_heat":original[1]},
            "short_gap_only_imputed_MWh":{"facility":added[0],"signed_heat":added[1]},
            "backtest":backtest(known),
            "caveat":"masking known operations does not validate outage estimates; do not annualize or infer individual gap causes"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("workbook",type=Path)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    known=load(a.workbook)
    runs=list(gaps(known))
    imputed=list(selective(known,runs))
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"frontier-gap-audit.json").write_text(json.dumps(summarize(known,runs,imputed),
            indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    with (a.out/"frontier-gap-ledger.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(["start","end_exclusive","missing_slots","hours","cause_status"])
        writer.writerows((stamp(i),stamp(i+n),n,n/6,"unverified_per_interval") for i,n in runs)
    with (a.out/"frontier-short-gap-estimates.csv").open("w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(["time","gap_slots","facility_mw","signed_heat_mw","status"])
        writer.writerows((stamp(i),n,*v,"linear_estimate_not_observed") for i,n,v in imputed)

if __name__=="__main__":
    main()
