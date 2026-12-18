"""Independent auditor. Does not import or execute the production solver."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import reduce
import json
from math import isclose, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEYS = ("power_w", "material_kg", "memory_bytes", "compute_ops_s",
        "heat_w", "maintenance_kg_s", "bio_support_slots")

def read_exact(path):
    return json.loads(path.read_text(encoding="utf-8"), parse_float=Fraction)

def independent_sigma():
    # Exact SI values of k_B, h and c; pi approximated to 50 significant digits.
    with localcontext() as ctx:
        ctx.prec = 50
        p = Decimal("3.1415926535897932384626433832795028841971693993751")
        k, h, c = Decimal("1.380649e-23"), Decimal("6.62607015e-34"), Decimal("299792458")
        return Fraction(2 * p**5 * k**4 / (15 * h**3 * c**2))

def basis(c):
    budgets = {k: Fraction(c["budget"][k]) for k in KEYS}
    r = c["radiator"]
    budgets["heat_w"] = (independent_sigma() * r["emissivity"] * r["area_m2"]
                         * (r["temperature_k"]**4 - r["background_k"]**4))
    reserve = {k: sum(Fraction(v[k]) for v in c["reserves"].values()) for k in KEYS}
    reserve["memory_bytes"] += c["archival"]["records"] * c["archival"]["bytes_per_record"]
    return budgets, reserve

def demand_for(c, weights, scale=1):
    assert set(weights) == set(c["profiles"]) and sum(weights.values()) == 1
    assert all(w >= 0 for w in weights.values())
    return {k: scale * sum(Fraction(c["profiles"][p][k]) * w for p,w in weights.items())
            for k in KEYS}

def max_bundles(budget, reserve, demand):
    def can_fit(n):
        return all(reserve[k] + n*demand[k] <= budget[k] for k in KEYS)
    if not can_fit(0):
        return None
    if not any(demand.values()):
        raise ValueError("no finite limit")
    low, high = 0, 1
    while can_fit(high):
        low, high = high, 2*high
    while high - low > 1:
        mid = (low + high) // 2
        if can_fit(mid):
            low = mid
        else:
            high = mid
    assert can_fit(low) and not can_fit(low+1)
    return low

def ceilings(budget, reserve, demand):
    if any(reserve[k] > budget[k] for k in KEYS):
        return None
    return {k:(budget[k]-reserve[k])/demand[k] for k in KEYS if demand[k] > 0}

def near(a,b):
    return isclose(float(a),float(b),rel_tol=5e-10,abs_tol=1e-14)

def audit(c, baseline):
    if not __debug__:
        raise RuntimeError('independent checks require Python without -O')
    b,r=basis(c)
    assert set(baseline["scenarios"]) == set(c["scenarios"])
    for k in KEYS:
        assert near(b[k],baseline["budget"][k]), ("budget",k)
        assert near(r[k],baseline["fixed_reserves_including_archive"][k]), ("reserve",k)
    checked = {}
    for name,w in c["scenarios"].items():
        d = demand_for(c,w)
        values=ceilings(b,r,d)
        scale=min(values.values())
        limits=[k for k in values if values[k]==scale]
        reported = baseline["scenarios"][name]
        assert reported["limiting"] == limits and near(reported["scale"],scale), name
        assert all(near(d[k],reported["per_entity"][k]) for k in KEYS), name
        assert all(near(r[k]+scale*d[k],reported["used_at_joint_limit"][k]) for k in KEYS), name
        assert all(near(x,reported["ceilings"][k]) for k,x in values.items()), name
        assert all(reported["ceilings"][k] is None for k in KEYS if k not in values), name
        unit = reduce(lcm,(Fraction(x).denominator for x in w.values()),1)
        bundles = max_bundles(b,r,demand_for(c,w,unit))
        total=bundles*unit
        checked[name]={"continuous":float(scale),"binding":limits,"bundle_size":unit,
                       "max_integer_total_with_exact_mix":total,
                       "integer_counts":{p:int(total*x) for p,x in w.items()},
                       "next_bundle_fails":[k for k in KEYS if r[k]+(total+unit)*d[k] > b[k]]}
    w=c["scenarios"]["balanced"]
    d=demand_for(c,w)
    expected={(k,f) for k in c["sensitivity"]["resources"] for f in c["sensitivity"]["factors"]}
    seen=set()
    for row in baseline["sensitivity_balanced"]:
        k,f=row["resource"],row["factor"]
        assert (k,f) in expected and (k,f) not in seen
        seen.add((k,f))
        varied=b|{k:b[k]*f}
        values=ceilings(varied,r,d)
        assert row["feasible"] == (values is not None)
        if values is not None:
            m=min(values.values())
            assert near(row["scale"],m) and row["limiting"] == [k for k in values if values[k]==m]
    assert seen==expected
    pair=[]
    factors=(Fraction(1,2),Fraction(3,4),Fraction(1),Fraction(3,2),Fraction(2))
    for h in factors:
        for m in factors:
            varied=b|{"heat_w":b["heat_w"]*h, "maintenance_kg_s":b["maintenance_kg_s"]*m}
            values=ceilings(varied,r,d)
            lo=min(values.values())
            binding=[k for k in values if values[k]==lo]
            assert all(r[k]+lo*d[k] <= varied[k] for k in KEYS)
            pair.append({"heat_multiplier":float(h),"maintenance_multiplier":float(m),
                         "continuous":float(lo),"binding":binding})
    return {"method":"independent decimal-SI radiator and rational resource audit, integer binary search",
            "scenario_checks":checked, "single_resource_checks":len(seen),
            "joint_grid_balanced":pair,
            "limitations":"Conditional specified inputs only; does not empirically calibrate workload coefficients."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--config",type=Path,default=ROOT/"scenarios/capacity-v02.json")
    p.add_argument("--baseline",type=Path,default=ROOT/"results/capacity-v02.json")
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    result=audit(read_exact(a.config),read_exact(a.baseline))
    s=json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n"
    if a.output:
        a.output.write_text(s, encoding="utf-8")
    else:
        print(s, end="")

if __name__=="__main__":
    main()

