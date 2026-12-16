import unittest
from random import Random

from benchmarks.frontier_order_experiment import SPLIT, blocks, evaluate, permute
from benchmarks.frontier_thermal_replay import replay


class OrderingExperimentTests(unittest.TestCase):
    def test_same_marginal_different_peak(self):
        adjacent = [list(enumerate((12, 12, 0, 0)))]
        alternating = [list(enumerate((12, 0, 12, 0)))]
        a, b = replay(adjacent, 6), replay(alternating, 6)
        self.assertEqual(a["instant_overload_slots"], b["instant_overload_slots"])
        self.assertEqual((a["storage_envelope_mwh"], b["storage_envelope_mwh"]), (2, 1))

    def test_permutation_preserves_slots_and_stratum_distributions(self):
        # One run straddles October/November; the second starts after a gap.
        boundary = SPLIT + 31 * 144
        runs = [[(boundary - 2 + i, i) for i in range(4)],
                [(boundary + 3 + i, i + 4) for i in range(3)]]
        for mode in (False, True):
            original = blocks(runs, mode)
            shuffled = blocks(list(permute(original, Random(5))), mode)
            self.assertEqual(len(shuffled), len(original))
            for a, b in zip(original, shuffled, strict=True):
                for x, y in zip(a, b, strict=True):
                    self.assertEqual([i for i, _ in x], [i for i, _ in y])
                    self.assertEqual(sorted(q for _, q in x), sorted(q for _, q in y))

    def test_training_only_and_reproducible(self):
        train = {SPLIT - 3: (0, -8), SPLIT - 2: (0, 10), SPLIT - 1: (0, 10)}
        test = {SPLIT: (0, 100), SPLIT + 1: (0, 100), SPLIT + 5: (0, 0)}
        a = evaluate(train | test, trials=9)
        self.assertEqual(a, evaluate(train | test, trials=9))
        self.assertEqual(a["actual"]["removal_mw"], 10)
        self.assertEqual(a["holdout"]["segments"], 2)
        self.assertAlmostEqual(a["actual"]["storage_envelope_mwh"], 30)

    def test_missing_window_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({0: (0, 1), 1: (0, 2)}, trials=3)


if __name__ == "__main__":
    unittest.main()
