"""Frontier 2023 measured inputs; no interpolation and no source redistribution."""
import argparse
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import statistics as stats

PAPER="https://doi.org/10.1038/s41597-024-03913-w"
DOI="https://doi.org/10.6084/m9.figshare.24391240.v4"
MIRROR="https://github.com/m-iml/ML-Optimization-Data-Centers/blob/main/data/Frontier%20HPC%20%26%20Facility%20Data.xlsx"
SHA="56a48dd66382896890dfc2e4940ec90f894bb85795ee8e85ea2708dda05796bf"
GIT_BLOB="971d4b337459d8ded2a4b191e336e9902d0ce2cb"
FIELDS=("Date/Time","SubLoop1-Coolant Return Temp","SubLoop1-Coolant FLow",
        "SubLoop2-Coolant Return Temp","SubLoop2-Coolant FLow",
        "SubLoop3-Coolant Return Temp","SubLoop3-Coolant FLow",
        "Overall-average Coolant Return Temp","Overall Coolant Supply Temp",
        "Overall Coolant FLow","SubLoop1_WasteHeat","SubLoop2_WasteHeat","SubLoop3_WasteHeat",
        "Overall_WasteHeat","Frontier Compute Power","Frontier Facility accessory Power",
        "Frontier Total Power","Power Usage Effectiveness")
HEAT_FACTOR=1060*3.5*(3.785411784/60000)/1000  # kg/m³, kJ/kg/K, US gpm→m³/s, kW→MW

def calc_heat_mw(a, supply):
    """Signed flow × delta-T; no fitted factor or clipping."""
    return math.fsum(q*(ret-supply)*HEAT_FACTOR for ret,q in a)

def is_number(x):
    return type(x) in (int,float) and math.isfinite(x)

def mae(xs):
    return stats.fmean(map(abs,xs))

def q95(xs):
    return stats.quantiles(xs,n=100,method="inclusive")[94]

def analyze(rows):
    observed={}
    skipped=0
    timestamp_snaps=0
    max_snap_seconds=0.0
    lo,hi=dt.datetime(2023,1,1),dt.datetime(2024,1,1)
    for a in rows:
        if a[0] is None:
            continue
        t=a[0]
        if not isinstance(t,dt.datetime):
            raise ValueError(f"invalid timestamp {t!r}")
        original=t
        t=lo+dt.timedelta(seconds=round((t-lo).total_seconds()/600)*600)
        discrepancy=abs((t-original).total_seconds())
        if not lo<=t<hi or discrepancy>1:
            raise ValueError(f"timestamp too far from 10-minute grid: {original!r}")
        if discrepancy:
            timestamp_snaps+=1
            max_snap_seconds=max(max_snap_seconds,discrepancy)
        if t in observed:
            raise ValueError(f"duplicate timestamp {t}")
        observed[t]=None
        needed=[a[i] for i in (1,2,3,4,5,6,8,13,14,15,16)]
        if not all(map(is_number,needed)) or min(a[i] for i in (2,4,6,13,14,15,16))<0:
            skipped+=1
            continue
        loop_heat=[calc_heat_mw([(a[i],a[i+1])],a[8]) for i in (1,3,5)]
        estimate=math.fsum(loop_heat)
        # Empirically recovered spreadsheet convention; not our signed model.
        book_like=math.fsum(max(0,x) for x in loop_heat)*3.785/3.785411784
        observed[t]=(a[14],a[15],a[16],a[13],estimate,book_like,
                     sum(x<0 for x in loop_heat))
    vals=[(t,*a) for t,a in sorted(observed.items()) if a is not None]
    p = [a[3] for a in vals]
    y = [a[4] for a in vals]
    q = [a[5] for a in vals]
    train=[a for a in vals if a[0]<dt.datetime(2023,10,1)]
    test=[a for a in vals if a[0]>=dt.datetime(2023,10,1)]
    coeff=math.fsum(a[5] for a in train)/math.fsum(a[3] for a in train)
    total=int((hi-lo).total_seconds()//600)
    frac=math.fsum(q)/math.fsum(p)
    return {"source":{"paper":PAPER,"data_doi":DOI,"file_mirror":MIRROR,
                      "raw_redistributed":False,"mirror_identity":"Git blob verified; origin bytes not independently verified"},
            "data":{"expected_10min_slots":total,"timestamp_rows":len(observed),
                    "missing_slots":total-len(observed),"invalid_timestamped_numeric_rows":skipped,
                    "paired_valid":len(vals),"missing_percent":100*(total-len(observed))/total,
                    "timestamp_snaps_within_one_second":timestamp_snaps, "max_timestamp_snap_seconds":max_snap_seconds,
                    "time_zone":"as recorded; no timezone inferred"},
            "facility_electric_mw":{"mean":stats.fmean(p),"p95":q95(p),"max":max(p),
                      "it_mean":stats.fmean(a[1] for a in vals),"accessory_mean":stats.fmean(a[2] for a in vals),
                      "max_abs_component_balance_error":max(abs(a[1]+a[2]-a[3]) for a in vals)},
            "secondary_coolant_heat_mw":{"mean":stats.fmean(q),"p95":q95(q),"max":max(q),
                      "published_column_mean":stats.fmean(y),
                      "reconstruction_mae":mae(e-z for e,z in zip(q,y,strict=True)),
                      "reconstruction_p95_abs_error":q95([abs(e-z) for e,z in zip(q,y,strict=True)]),
                      "reconstruction_max_abs_error":max(abs(e-z) for e,z in zip(q,y,strict=True)),
                      "workbook_convention_clipped_subloops_with_3_785_l_per_us_gal_max_abs_error":
                       max(abs(a[6]-a[4]) for a in vals),
                      "rows_with_any_negative_subloop":sum(a[7]>0 for a in vals),
                      "negative_reconstruction_count":sum(e<0 for e in q),
                      "heat_exceeds_electric_count":sum(e>z for e,z in zip(q,p,strict=True)),
                      "observed_slot_heat_to_facility_electric_ratio":frac},
            "chronological_baseline":{"train_before":"2023-10-01","train_rows":len(train),
                       "holdout_rows":len(test),"train_heat_to_power_coefficient":coeff,
                       "holdout_mae_mw_unity_on_facility_power":mae(a[3]-a[5] for a in test),
                       "holdout_mae_mw_fitted_coefficient":mae(coeff*a[3]-a[5] for a in test)},
            "observed_slot_energy_mwh":{"electric":math.fsum(p)/6,"secondary_heat":math.fsum(q)/6,
                       "scope":"observed fixed-width slots only; no gap interpolation or annualization"}}

def main():
    from openpyxl import load_workbook
    p=argparse.ArgumentParser()
    p.add_argument("workbook",type=Path)
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    with a.workbook.open("rb") as handle:
        digest_obj=hashlib.sha256()
        for chunk in iter(lambda:handle.read(1024*1024),b""):
            digest_obj.update(chunk)
    digest=digest_obj.hexdigest()
    if digest != SHA:
        p.error("workbook SHA-256 does not match the pinned reproduction input")
    w = load_workbook(a.workbook, read_only=True, data_only=True, keep_links=False)
    try:
        data = w["Frontier2023"].iter_rows(max_col=18, values_only=True)
        header = next(data)
        if tuple(x.strip() for x in header) != FIELDS:
            p.error("Frontier workbook header differs")
        next(data)
        output = analyze(data)
    finally:
        w.close()
    output["source"].update({"sha256": digest, "git_blob": GIT_BLOB})
    s = json.dumps(output, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if a.output:
        a.output.write_text(s, encoding="utf-8")
    else:
        print(s, end="")

if __name__=="__main__":
    main()
