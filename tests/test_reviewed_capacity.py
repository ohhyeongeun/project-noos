from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from models.reviewed_capacity import KEYS, evaluate, load_config, solve_exact

ROOT=Path(__file__).resolve().parents[1]
CONFIG=ROOT/"scenarios/capacity-v02.json"

def V(**kw):
    return {k:kw.get(k,0) for k in KEYS}

class TestReviewedCapacity(unittest.TestCase):
    def test_exact_integer_boundary(self):
        out=solve_exact(V(power_w=.3),V(),V(power_w=.1),{"one":1})
        self.assertEqual(out["continuous_exact"],"3")
        self.assertEqual(out["exact_mix_max"],3)
        self.assertEqual(out["next_bundle_violations"],["power_w"])

    def test_fractional_composition_is_not_continuous_floor(self):
        out=solve_exact(V(power_w=7),V(),V(power_w=1),{"a":.5,"b":.5})
        self.assertEqual((out["continuous_floor"],out["exact_mix_max"]),(7,6))
        self.assertEqual(out["exact_mix_counts"],{"a":3,"b":3})

    def test_unbounded_reserve_infeasible_and_valid_zero(self):
        self.assertEqual(solve_exact(V(),V(),V(),{"one":1})["status"],"unbounded")
        out=solve_exact(V(power_w=8),V(heat_w=1),V(power_w=2),{"one":1})
        self.assertEqual(out["status"],"infeasible_reserve")
        self.assertIsNone(out["exact_mix_max"])
        self.assertEqual(out["power_only_exact"],"4")
        out=solve_exact(V(),V(),V(power_w=1),{"one":1})
        self.assertEqual((out["status"],out["exact_mix_max"]),("bounded",0))

    def test_tied_constraints_are_exact(self):
        out=solve_exact(V(power_w=3,heat_w=3),V(),V(power_w=.1,heat_w=.1),{"one":1})
        self.assertEqual(out["binding"],["power_w","heat_w"])

    def test_bad_types_weights_and_heat_override(self):
        c=load_config(CONFIG)
        for field,val in (("bad string","4"),("boolean",True),("nonfinite",float("inf")),("negative",-1)):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError,"nonnegative"):
                solve_exact(V(power_w=val),V(),V(power_w=1),{"one":1})
        with self.assertRaisesRegex(ValueError,"sum to 1"):
            solve_exact(V(power_w=4),V(),V(power_w=1),{"one":.9999999999999})
        c["budget"]["heat_w"]=100
        with self.assertRaisesRegex(ValueError,"zero placeholder"):
            evaluate(c)

    def test_strict_json_and_cli(self):
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"config.json"
            result=Path(tmp)/"result.json"
            for raw,msg in (('{"budget":{},"budget":{}}',"duplicate"),('{"x":NaN}',"non-finite"),
                            ('{"x":1e9999}',"limit")):
                with self.subTest(msg=msg):
                    path.write_text(raw, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, msg):
                        load_config(path)
                    cmd=subprocess.run([sys.executable,"-m","models.reviewed_capacity","--config",str(path),
                            "--output",str(result)],cwd=ROOT,capture_output=True,text=True)
                    self.assertEqual(cmd.returncode,2)
                    self.assertIn(msg,cmd.stderr)
                    self.assertNotIn("Traceback",cmd.stderr)
                    self.assertFalse(result.exists())

    def test_reproduces_lean_counts_and_sweep_with_original_inputs(self):
        out=evaluate(load_config(CONFIG))
        old=json.loads((ROOT/"results/independent-audit-v021.json").read_text(encoding="utf-8"))
        for k,r in out["scenarios"].items():
            self.assertEqual(r["exact_mix_max"],old["scenario_checks"][k]["max_integer_total_with_exact_mix"])
            self.assertEqual(r["exact_mix_counts"],old["scenario_checks"][k]["integer_counts"])
            self.assertEqual(r["binding"],old["scenario_checks"][k]["binding"])
        ref=json.loads((ROOT/"results/capacity-v02.json").read_text(encoding="utf-8"))
        self.assertEqual(len(out["sensitivity"]),42)
        for a,b in zip(out["sensitivity"],ref["sensitivity_balanced"],strict=True):
            self.assertEqual((a["resource"],a["binding"]),(b["resource"],b["limiting"]))
            self.assertAlmostEqual(float(Fraction(a["continuous_exact"])),b["scale"],places=7)

    def test_joint_25_cases_match_formal_baseline(self):
        ref=json.loads((ROOT/"results/independent-audit-v021.json").read_text(encoding="utf-8"))
        self.assertEqual(len(ref["joint_grid_balanced"]),25)
        for row in ref["joint_grid_balanced"]:
            c=load_config(CONFIG)
            c["radiator"]["area_m2"]*=Fraction(str(row["heat_multiplier"]))
            c["budget"]["maintenance_kg_s"]*=Fraction(str(row["maintenance_multiplier"]))
            c["sensitivity"]={"resources":["heat_w"],"factors":[1]}
            x=evaluate(c)["scenarios"]["balanced"]
            self.assertEqual(x["binding"],row["binding"])
            self.assertAlmostEqual(float(Fraction(x["continuous_exact"])),row["continuous"],places=5)

    def test_seeded_integer_bruteforce_150_cases(self):
        rng=random.Random(238119)
        for _ in range(150):
            b={k:rng.randint(0,40) for k in KEYS}
            r={k:rng.randint(0,3) for k in KEYS}
            d={k:rng.randint(1,6) for k in KEYS}
            o=solve_exact(b,r,d,{"a":.5,"b":.5})
            allowed=[z for z in range(0,42,2) if all(r[k]+z*d[k]<=b[k] for k in KEYS)]
            self.assertEqual(o["exact_mix_max"],max(allowed) if allowed else None)

if __name__ == "__main__":
    unittest.main()
