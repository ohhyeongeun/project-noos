"""End-to-end reproducibility checks against shipped JSON and Lean artifacts."""

import json
import math
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from models import physical_reference_scale

ROOT = Path(__file__).resolve().parents[1]


def _assert_json_equivalent(tc: unittest.TestCase, actual, expected, path: str = "$") -> None:
    tc.assertIs(type(actual), type(expected), f"Type mismatch at {path}")
    if isinstance(expected, dict):
        tc.assertEqual(list(actual.keys()), list(expected.keys()), f"Keys mismatch at {path}")
        for key in expected:
            _assert_json_equivalent(tc, actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, list):
        tc.assertEqual(len(actual), len(expected), f"Length mismatch at {path}")
        for idx, (a_item, e_item) in enumerate(zip(actual, expected)):
            _assert_json_equivalent(tc, a_item, e_item, f"{path}[{idx}]")
    elif isinstance(expected, float):
        tc.assertTrue(
            math.isclose(actual, expected, rel_tol=1e-12, abs_tol=0.0),
            f"Float mismatch at {path}: {actual!r} != {expected!r}",
        )
    else:
        tc.assertEqual(actual, expected, f"Value mismatch at {path}")


def _utf8_env() -> dict[str, str]:
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    return env


class TestReproducibility(unittest.TestCase):
    def test_run_scenarios_cli_matches_shipped_result(self):
        shipped = (ROOT / "results/capacity-v02.json").read_text(encoding="utf-8")
        with TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "capacity-v02.json"
            proc = subprocess.run(
                [sys.executable, "-m", "models.run_scenarios", "--output", str(out_path)],
                cwd=ROOT,
                env=_utf8_env(),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            self.assertEqual(proc.stdout, "")
            actual_text = out_path.read_text(encoding="utf-8")
            if sys.version_info >= (3, 11):
                self.assertEqual(actual_text, shipped)
            else:
                _assert_json_equivalent(self, json.loads(actual_text), json.loads(shipped))

        stdout_proc = subprocess.run(
            [sys.executable, "-m", "models.run_scenarios"],
            cwd=ROOT,
            env=_utf8_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        if sys.version_info >= (3, 11):
            self.assertEqual(stdout_proc.stdout, shipped)
        else:
            _assert_json_equivalent(self, json.loads(stdout_proc.stdout), json.loads(shipped))

    def test_reviewed_capacity_cli_matches_shipped_result(self):
        shipped = (ROOT / "results/reviewed-capacity-v023.json").read_text(encoding="utf-8")
        with TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "reviewed-capacity-v023.json"
            subprocess.run(
                [sys.executable, "-m", "models.reviewed_capacity", "--output", str(out_path)],
                cwd=ROOT,
                env=_utf8_env(),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            self.assertEqual(out_path.read_text(encoding="utf-8"), shipped)

    def test_independent_audit_cli_matches_shipped_result(self):
        shipped = (ROOT / "results/independent-audit-v021.json").read_text(encoding="utf-8")
        with TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "independent-audit-v021.json"
            proc = subprocess.run(
                [sys.executable, "-m", "models.independent_audit", "--output", str(out_path)],
                cwd=ROOT,
                env=_utf8_env(),
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=True,
            )
            self.assertEqual(proc.stdout, "")
            self.assertEqual(out_path.read_text(encoding="utf-8"), shipped)

        stdout_proc = subprocess.run(
            [sys.executable, "-m", "models.independent_audit"],
            cwd=ROOT,
            env=_utf8_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        self.assertEqual(stdout_proc.stdout, shipped)

    def test_physical_reference_scale_module_and_cli(self):
        shipped_text = (ROOT / "results/physical-reference.json").read_text(encoding="utf-8")
        shipped = json.loads(shipped_text)

        ref = physical_reference_scale.reference()
        self.assertEqual(ref, shipped)
        self.assertEqual(ref["reference_eatcs_design_w"], 70000)
        self.assertFalse(ref["substituted_heat_budget_supports_even_fixed_reserve"])
        self.assertGreater(ref["example_to_reference_radiator_ratio"], 1.0)
        self.assertGreater(ref["reserve_to_reference_ratio"], 1.0)
        self.assertGreater(ref["example_maintenance_budget_kg_day"], 0)

        proc = subprocess.run(
            [sys.executable, "-m", "models.physical_reference_scale"],
            cwd=ROOT,
            env=_utf8_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        self.assertEqual(proc.stdout, shipped_text)

    def test_formal_certificate_generators_match_shipped_lean(self):
        for script_name, lean_name in (
            ("generate_certificates.py", "ScenarioCertificates.lean"),
            ("generate_sensitivity.py", "SensitivityCertificates.lean"),
        ):
            with self.subTest(script=script_name):
                shipped = (ROOT / "formal" / lean_name).read_text(encoding="utf-8")
                proc = subprocess.run(
                    [sys.executable, script_name],
                    cwd=ROOT / "formal",
                    env=_utf8_env(),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    check=True,
                )
                self.assertEqual(proc.stdout, shipped)

    def test_frontier_order_experiment_direct_script_invocation(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "benchmarks/frontier_order_experiment.py"), "--help"],
            cwd=ROOT,
            env=_utf8_env(),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        self.assertIn("--output", proc.stdout)


if __name__ == "__main__":
    unittest.main()
