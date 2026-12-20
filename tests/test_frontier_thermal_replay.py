import random
import unittest
from benchmarks.frontier_thermal_replay import contiguous_runs, replay, independent_envelope, min_removal

class ThermalReplayTests(unittest.TestCase):
    def test_analytical_pulse_and_recovery(self):
        runs=list(contiguous_runs({0:16,1:16,2:6,3:6}))
        r=replay(runs,10)
        self.assertAlmostEqual(r["storage_envelope_mwh"],2)
        self.assertEqual(r["longest_overload_minutes"],20)
        self.assertEqual(r["instant_overload_slots"],2)
        self.assertEqual(r["peak_slot"],1)

    def test_missing_slots_and_signed_heat(self):
        runs=list(contiguous_runs({0:16,1:-5,12:16}))
        self.assertEqual(runs,[[(0,16),(1,0)],[(12,16)]])
        self.assertAlmostEqual(replay(runs,10)["storage_envelope_mwh"],1)
        self.assertEqual(replay(runs,10)["longest_overload_minutes"],10)

    def test_inverse_brackets_known_answer(self):
        runs=list(contiguous_runs({0:16,1:16,2:0}))
        low,high=min_removal(runs,2)
        self.assertLess(low,10)
        self.assertGreaterEqual(high,10)
        self.assertLessEqual(high-low,.001)

    def test_cross_check_with_all_windows(self):
        rnd=random.Random(62323)
        for _ in range(100):
            h=[rnd.randrange(30) for _ in range(12)]
            c=rnd.randrange(30)
            rs=list(contiguous_runs(dict(enumerate(h))))
            expected=max([0]+[sum(x-c for x in h[i:j])/6 for i in range(12) for j in range(i+1,13)])
            self.assertAlmostEqual(replay(rs,c)["storage_envelope_mwh"],expected)
            self.assertAlmostEqual(independent_envelope(rs,c),expected)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            list(contiguous_runs({0: float("inf")}))
        with self.assertRaises(ValueError):
            replay([], float("nan"))
        with self.assertRaises(ValueError):
            min_removal([], 5)
