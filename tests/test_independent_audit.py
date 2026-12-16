import unittest
from copy import deepcopy
from pathlib import Path
from models.independent_audit import audit, read_exact, independent_sigma, max_bundles, KEYS

ROOT = Path(__file__).resolve().parents[1]

class IndependentAuditTest(unittest.TestCase):
    def setUp(self):
        self.cfg = read_exact(ROOT / "scenarios/capacity-v02.json")
        self.result = read_exact(ROOT / "results/capacity-v02.json")

    def test_known_constants_and_integer_bracketing(self):
        self.assertAlmostEqual(float(independent_sigma()) / 5.670374419e-8, 1.0, places=9)
        b = {k: 20 for k in KEYS}
        r = {k: 1 for k in KEYS}
        d = {k: 4 for k in KEYS}
        self.assertEqual(max_bundles(b, r, d), 4)
        self.assertIsNone(max_bundles(b, dict(r, power_w=21), d))

    def test_claims_and_grid(self):
        r = audit(self.cfg,self.result)
        self.assertEqual(r["single_resource_checks"],42)
        self.assertEqual(len(r["joint_grid_balanced"]),25)
        self.assertEqual({tuple(x["binding"]) for x in r["joint_grid_balanced"]},
                         {("heat_w",),("maintenance_kg_s",)})
        for s in r["scenario_checks"].values():
            self.assertEqual(sum(s["integer_counts"].values()),s["max_integer_total_with_exact_mix"])
            self.assertTrue(s["next_bundle_fails"])

    def test_detects_tampered_output(self):
        t = deepcopy(self.result)
        t["scenarios"]["balanced"]["scale"] += 1
        with self.assertRaises(AssertionError):
            audit(self.cfg,t)

    def test_detects_missing_sensitivity_case(self):
        t = deepcopy(self.result)
        t["sensitivity_balanced"].pop()
        with self.assertRaises(AssertionError):
            audit(self.cfg,t)
