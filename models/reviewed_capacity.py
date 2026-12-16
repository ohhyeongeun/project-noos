"""Exact-decimal fixed-mix accounting, retaining v0.2 outputs as legacy fixtures."""
import argparse
from collections.abc import Mapping
from decimal import Decimal, InvalidOperation
from fractions import Fraction
from functools import reduce
import json
from math import lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEYS = ("power_w", "material_kg", "memory_bytes", "compute_ops_s",
        "heat_w", "maintenance_kg_s", "bio_support_slots")
SIGMA = Fraction("5.670374419e-8")

def reject_constant(value):
    raise ValueError(f"non-finite JSON constant: {value}")

def unique_object(pairs):
    out = {}
    for name, value in pairs:
        if name in out:
            raise ValueError(f"duplicate JSON key: {name}")
        out[name] = value
    return out

def bounded_integer(text):
    if len(text.lstrip("-")) > 101:
        raise ValueError("integer input exceeds the 101-digit implementation limit")
    return int(text)

def bounded_decimal(text):
    try:
        d = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError("invalid decimal") from exc
    if len(d.as_tuple().digits) > 101 or abs(d.as_tuple().exponent) > 200 or abs(d.adjusted()) > 100:
        raise ValueError("decimal input exceeds implementation precision or exponent limit")
    return Fraction(d)

def load_config(path):
    return json.loads(path.read_text(encoding="utf-8"),
                      parse_int=bounded_integer, parse_float=bounded_decimal,
                      parse_constant=reject_constant, object_pairs_hook=unique_object)

def quantity(x, label):
    if type(x) not in (int, Fraction, Decimal, float):
        raise ValueError(f"{label}: expected a finite nonnegative number, not {type(x).__name__}")
    try:
        q = x if isinstance(x,Fraction) else Fraction(str(x))
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        raise ValueError(f"{label}: expected a finite nonnegative number") from exc
    if q < 0:
        raise ValueError(f"{label}: expected a finite nonnegative number")
    return q

def mapping(x, label, expected=None):
    if not isinstance(x, Mapping):
        raise ValueError(f"{label}: expected a mapping")
    if expected is not None and set(x) != set(expected):
        raise ValueError(f"{label}: unexpected or missing fields")
    return x

def vector(v, label):
    v = mapping(v,label,KEYS)
    return {k:quantity(v[k],f"{label}.{k}") for k in KEYS}

def radiator(spec):
    keys = ("area_m2","temperature_k","emissivity","background_k")
    spec = mapping(spec,"radiator",keys)
    a,t,e,b = [quantity(spec[k],"radiator."+k) for k in keys]
    if e > 1 or b > t:
        raise ValueError("radiator: expected emissivity ≤1 and background ≤ emitter temperature")
    return a*e*SIGMA*(t**4-b**4)

def integer(x, label):
    if type(x) is not int or x < 0:
        raise ValueError(f"{label}: expected a nonnegative integer")
    return x

def solve_exact(budget, reserve, demand, weights):
    """Exact fixed-mix result. Unbounded and reserve-infeasible are distinct."""
    budget,reserve,demand = [vector(x,k) for x,k in
                              ((budget,"budget"),(reserve,"reserve"),(demand,"demand"))]
    if not weights:
        raise ValueError("empty weight set")
    w = {k:quantity(x,f"weight.{k}") for k,x in weights.items()}
    if sum(w.values()) != 1:
        raise ValueError("weights must sum to 1 exactly in decimal arithmetic")
    bundle = reduce(lcm,(x.denominator for x in w.values()),1)
    net={k:budget[k]-reserve[k] for k in KEYS}
    conflicts=[k for k in KEYS if net[k]<0]
    result={"status":None,"binding":[],"reserve_conflicts":conflicts,
            "continuous_exact":None,"continuous_floor":None,"bundle_size":bundle,
            "exact_mix_max":None,"exact_mix_counts":None,"next_bundle_violations":[],
            "power_only_exact":None}
    # If only the power row were enforced, what would it allow? It is never
    # reported as joint capacity. Reserve-over-budget power is not feasible.
    if net["power_w"]>=0 and demand["power_w"]>0:
        result["power_only_exact"]=str(net["power_w"]/demand["power_w"])
    if conflicts:
        return result | {"status":"infeasible_reserve"}
    ceilings={k:net[k]/demand[k] for k in KEYS if demand[k]>0}
    if not ceilings:
        return result | {"status":"unbounded"}
    limit=min(ceilings.values())
    count=int(limit//bundle)*bundle
    return result | {"status":"bounded","continuous_exact":str(limit),
                     "continuous_floor":int(limit//1),
                     "binding":[k for k,v in ceilings.items() if v==limit],
                     "exact_mix_max":count,
                     "exact_mix_counts":{k:int(x*count) for k,x in w.items()},
                     "next_bundle_violations":[k for k in KEYS if (count+bundle)*demand[k]>net[k]]}

def evaluate(c):
    c=mapping(c,"config")
    for k in ("budget","radiator","reserves","archival","profiles","scenarios","sensitivity"):
        if k not in c:
            raise ValueError(f"config: missing {k}")
    b=vector(c["budget"],"budget")
    if b["heat_w"] != 0:
        raise ValueError("budget.heat_w must be the zero placeholder; radiator defines the budget")
    b["heat_w"]=radiator(c["radiator"])
    reserve_vectors=[vector(z,f"reserves.{k}") for k,z in mapping(c["reserves"],"reserves").items()]
    r={k:sum((z[k] for z in reserve_vectors),Fraction(0)) for k in KEYS}
    a=mapping(c["archival"],"archival")
    r["memory_bytes"]+=integer(a.get("records"),"archival.records")*integer(a.get("bytes_per_record"),"archival.bytes_per_record")
    p={k:vector(z,f"profiles.{k}") for k,z in mapping(c["profiles"],"profiles").items()}
    weights=mapping(c["scenarios"],"scenarios")
    if not p or "balanced" not in weights:
        raise ValueError("nonempty profiles and balanced scenario required for standard sweep")
    def run(label, budgets):
        w=mapping(weights[label],f"scenarios.{label}",p)
        w={k:quantity(v,f"scenarios.{label}.{k}") for k,v in w.items()}
        d={k:sum((w[j]*p[j][k] for j in p),Fraction(0)) for k in KEYS}
        return solve_exact(budgets,r,d,w)
    sweep=mapping(c["sensitivity"],"sensitivity")
    axes=sweep.get("resources")
    if not isinstance(axes,list) or not axes or any(type(k) is not str or k not in KEYS for k in axes) or len(set(axes))!=len(axes):
        raise ValueError("sensitivity.resources: expected unique known resource names")
    fac=sweep.get("factors")
    if not isinstance(fac,list) or not fac:
        raise ValueError("sensitivity.factors: expected a nonempty list")
    fac=[quantity(x,"sensitivity.factor") for x in fac]
    if len(set(fac))!=len(fac):
        raise ValueError("sensitivity.factors: duplicate multiplier")
    return {"version":"0.2.3","model_inputs":"original conditional toy scenarios",
            "scenarios":{k:run(k,b) for k in weights},
            "sensitivity":[{"resource":k,"factor":str(f),**run("balanced",b|{k:b[k]*f})}
                           for k in axes for f in fac]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--config",type=Path,default=ROOT/"scenarios/capacity-v02.json")
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    try:
        s=json.dumps(evaluate(load_config(args.config)),ensure_ascii=False,indent=2,allow_nan=False)+"\n"
        if args.output:
            args.output.write_text(s,encoding="utf-8")
        else:
            print(s,end="")
    except (OSError,ValueError,KeyError) as e:
        p.error(str(e))

if __name__=="__main__":
    main()
