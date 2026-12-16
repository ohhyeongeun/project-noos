"""Fixed-mix, steady-state resource accounting. Not a forecast."""
from dataclasses import dataclass, fields
from math import floor, inf, isclose, isfinite

SIGMA = 5.670374419e-8

@dataclass(frozen=True)
class Resources:
    power_w: float
    material_kg: float
    memory_bytes: float
    compute_ops_s: float
    heat_w: float
    maintenance_kg_s: float
    bio_support_slots: float

    def __post_init__(self):
        for f in fields(self):
            v = getattr(self, f.name)
            if isinstance(v, bool) or not isfinite(v) or v < 0:
                raise ValueError(f"{f.name}: expected a finite non-negative number")

NAMES = tuple(f.name for f in fields(Resources))

def radiator_capacity(area_m2, temperature_k, *, emissivity=1.0, background_k=3.0):
    """Total emitting area and black/gray-body net heat flux (no direct insolation)."""
    vals = (area_m2, temperature_k, emissivity, background_k)
    if not all(isfinite(v) for v in vals):
        raise ValueError("radiator inputs must be finite")
    if area_m2 < 0 or not 0 <= emissivity <= 1 or not 0 <= background_k <= temperature_k:
        raise ValueError("invalid area, emissivity, or temperatures")
    return area_m2 * emissivity * SIGMA * (temperature_k**4 - background_k**4)

def solve(budget, overhead, active_mix):
    """Mix maps label to (active fraction, per-entity resource vector).
    Fixed overhead is charged once. A zero-demand resource never sets a limit.
    'supported_floor' bounds continuous equivalent scale, not rounded headcounts by type.
    """
    mix = tuple(active_mix.values())
    if not mix or any(not isfinite(s) or s < 0 for s, _ in mix):
        raise ValueError("expected non-negative finite mix")
    if not isclose(sum(s for s, _ in mix), 1.0, abs_tol=1e-12, rel_tol=0):
        raise ValueError("mix fractions must total 1")
    net = {k: getattr(budget, k) - getattr(overhead, k) for k in NAMES}
    unit = {k: sum(s * getattr(v, k) for s, v in mix) for k in NAMES}
    if any(x < 0 for x in net.values()):
        return {"feasible": False, "scale": 0.0, "supported_floor": 0,
                "limiting": [k for k in NAMES if net[k] < 0],
                "residual": net, "ceilings": {k: None for k in NAMES}, "per_entity": unit}
    bounds = {k: net[k] / unit[k] if unit[k] > 0 else inf for k in NAMES}
    scale = min(bounds.values())
    if not isfinite(scale):
        raise ValueError("no finite limiting resource; check per-entity demands")
    return {"feasible": True, "scale": scale, "supported_floor": floor(scale),
            "limiting": [k for k, v in bounds.items() if isfinite(v) and isclose(v, scale, rel_tol=1e-12, abs_tol=0)],
            "residual": net, "ceilings": {k: v if isfinite(v) else None for k, v in bounds.items()},
            "per_entity": unit}

