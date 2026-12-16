"""ISS cooling scale check, not a capacity calibration."""
import json
from .reviewed_capacity import ROOT, load_config, radiator

def reference():
    c=load_config(ROOT/"scenarios/capacity-v02.json")
    modeled=radiator(c["radiator"])
    modeled_reserve=sum(r["heat_w"] for r in c["reserves"].values())
    reference_w=70000
    return {"source":"https://www.nasa.gov/wp-content/uploads/2021/02/473486main_iss_atcs_overview.pdf#page=5",
            "physical_scope":"ISS EATCS published design heat-rejection capability, no comparison to population",
            "reference_eatcs_design_w":reference_w,
            "example_radiator_net_w":float(modeled),
            "example_to_reference_radiator_ratio":float(modeled/reference_w),
            "example_fixed_reserves_w":modeled_reserve,
            "reserve_to_reference_ratio":modeled_reserve/reference_w,
            "substituted_heat_budget_supports_even_fixed_reserve":reference_w>=modeled_reserve,
            "example_maintenance_budget_kg_day":int(c["budget"]["maintenance_kg_s"])*86400,
            "interpretation":"scale contrast only, not measured performance or transferred ISS capacity"}

if __name__ == "__main__":
    print(json.dumps(reference(),indent=2,allow_nan=False))
