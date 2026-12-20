"""Generate exact Lean witnesses for the 42 original and 25 joint perturbations."""
from fractions import Fraction as F
from functools import reduce
from math import lcm, isclose
import json
import generate_certificates as base

c, keys, budget, reserve = base.c, base.keys, base.budget, base.reserve
here = base.ROOT
original = json.loads((here/"results/capacity-v02.json").read_text(encoding="utf-8"),parse_float=F)
audit = json.loads((here/"results/independent-audit-v021.json").read_text(encoding="utf-8"),parse_float=F)
weights = c["scenarios"]["balanced"]
d = {k: sum(F(c["profiles"][p][k])*q for p,q in weights.items()) for k in keys}
print("import CapacityCore\n\nnamespace Noos\n")
print("-- Ratios in this file count active equivalents, rather than bundles.")
def write_case(name, changed, expected_scale, expected_binding):
    b=budget|changed
    limits={k:(b[k]-reserve[k])/d[k] for k in keys if d[k]>0}
    binding=min(limits,key=limits.get)
    x=limits[binding]
    assert all(b[k]>=reserve[k] for k in keys)
    assert [k for k in keys if k in limits and limits[k]==x]==expected_binding
    assert isclose(float(x),float(expected_scale),rel_tol=5e-10)
    rows=[]
    for k in keys:
        row=tuple(F(q) for q in (b[k],reserve[k],d[k]))
        s=reduce(lcm,(v.denominator for v in row),1)
        rows.append("⟨"+", ".join(str(int(s*q)) for q in row)+"⟩")
    i=keys.index(binding)
    print(f"-- budget perturbation: {changed}; binding resource: {binding}")
    print(f"def {name}_binding : Row := {rows[i]}")
    rows[i]=f"{name}_binding"
    print(f"def {name} : List Row := ["+", ".join(rows)+"]")
    print(f"theorem {name}_maximum : IsMaximumRatio {name} {x.numerator} {x.denominator} := by")
    print(f"  apply maximum_ratio_of_tight_row (r := {name}_binding)")
    print(f"  · simp [{name}]")
    print("  all_goals decide\n")
    print(f"#print axioms {name}_maximum\n")
for i,a in enumerate(original["sensitivity_balanced"],1):
    key=a["resource"]
    assert a["feasible"]
    write_case(f"single_{i:02}",{key:budget[key]*a["factor"]},a["scale"],a["limiting"])
for i,a in enumerate(audit["joint_grid_balanced"],1):
    write_case(f"joint_{i:02}",{"heat_w":budget["heat_w"]*a["heat_multiplier"],
               "maintenance_kg_s":budget["maintenance_kg_s"]*a["maintenance_multiplier"]},
               a["continuous"],a["binding"])
print("end Noos")
