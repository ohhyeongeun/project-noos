import copy
import json
from pathlib import Path
import unittest
from models.capacity import SOLAR_LUMINOSITY, capacity, radiator_area
from models.multi_capacity import Resources, radiator_capacity, solve
from models.run_scenarios import evaluate

def R(*values):
    return Resources(*values)

ROOT = Path(__file__).resolve().parents[1]

class TestMultiCapacity(unittest.TestCase):
    def test_v01_reproduced(self):
        values = capacity(SOLAR_LUMINOSITY,.01,.30,dict(b=.05,m=.10,v=.35,ai=.30),
                          dict(b=20000,m=1000,v=100,ai=10))
        for label, expected in dict(b=2.871e18,m=1.1484e20,v=4.0194e21,ai=3.4452e22).items():
            self.assertAlmostEqual(values[label]/expected,1)
        self.assertAlmostEqual(radiator_area(SOLAR_LUMINOSITY*.01,300)/8.33441605242466e21,1)

    def test_binding_and_fixed_overhead(self):
        result = solve(R(100,100,100,100,100,100,100), R(0,0,0,0,20,0,0),
                       {"x": (.75,R(1,0,0,0,3,0,0)), "y": (.25,R(1,0,0,0,7,0,0))})
        self.assertEqual(result["scale"],20)
        self.assertEqual(result["limiting"],["heat_w"])
        self.assertIsNone(result["ceilings"]["material_kg"])

    def test_infeasible_reserve(self):
        result = solve(R(1,1,1,1,1,1,1),R(0,0,2,0,0,0,0),{"x":(1,R(1,0,0,0,0,0,0))})
        self.assertFalse(result["feasible"])
        self.assertEqual(result["scale"],0)
        self.assertEqual(result["limiting"],["memory_bytes"])

    def test_invalid_and_unconstrained(self):
        a=R(10,10,10,10,10,10,10)
        z=R(0,0,0,0,0,0,0)
        for mix in ({}, {"x":(.9,a)}, {"x":(1,z)}, {"x":(-1,a)}):
            with self.subTest(mix=mix), self.assertRaises(ValueError):
                solve(a,z,mix)
        with self.assertRaises(ValueError):
            R(float("nan"),0,0,0,0,0,0)

    def test_radiation(self):
        self.assertAlmostEqual(radiator_capacity(5,300,emissivity=.8) /
                               radiator_capacity(10,300,emissivity=.8),.5)
        self.assertEqual(radiator_capacity(5,300,background_k=300),0)
        with self.assertRaises(ValueError):
            radiator_capacity(5,300,emissivity=2)

    def test_zero_and_tie(self):
        b=R(0,1,1,1,0,1,1)
        z=R(0,0,0,0,0,0,0)
        self.assertEqual(solve(b,z,{"x":(1,R(1,0,0,0,1,0,0))})["limiting"],["power_w","heat_w"])

    def test_scenarios_conserve_resources_and_reproduce(self):
        c=json.loads((ROOT/"scenarios/capacity-v02.json").read_text(encoding="utf-8"))
        r=evaluate(c)
        self.assertEqual(r,evaluate(copy.deepcopy(c)))
        self.assertEqual(len(r["sensitivity_balanced"]),42)
        self.assertEqual(len(r["scenarios"]),3)
        for case in r["scenarios"].values():
            self.assertTrue(case["feasible"])
            for k,v in case["used_at_joint_limit"].items():
                self.assertLessEqual(v,r["budget"][k]*(1+1e-12))
            self.assertLess(case["scale"],case["power_only_scale"])
        self.assertGreater(len({tuple(s["limiting"]) for s in r["sensitivity_balanced"]}),1)

    def test_archive_is_not_an_active_class(self):
        c=json.loads((ROOT/"scenarios/capacity-v02.json").read_text(encoding="utf-8"))
        original=evaluate(c)
        c["archival"]["records"]=0
        no_archive=evaluate(c)
        self.assertEqual(original["archive_bytes"], 2e15)
        self.assertEqual(no_archive["archive_bytes"],0)
        self.assertEqual(original["profile_order"],no_archive["profile_order"])
        self.assertAlmostEqual(original["fixed_reserves_including_archive"]["memory_bytes"]
                               - no_archive["fixed_reserves_including_archive"]["memory_bytes"],2e15)

