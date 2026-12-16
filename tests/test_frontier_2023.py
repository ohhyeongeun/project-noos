from datetime import datetime
import unittest
from benchmarks.frontier_2023 import HEAT_FACTOR, analyze, calc_heat_mw

def fixture(t, flow=1000, total=4):
    return (t,25,flow,30,flow,35,flow,30,20,3*flow,0,0,0,3,3.5,.5,total,1)

class TestFrontier(unittest.TestCase):
    def test_heat_units(self):
        q=calc_heat_mw([(30,1000)],20)
        self.assertAlmostEqual(q,2.34064628644,places=9)
        self.assertEqual(calc_heat_mw([(10,0)],20),0)
        self.assertLess(calc_heat_mw([(19,10)],20),0)

    def test_timestamp_qc_and_temporal_split(self):
        r=analyze([fixture(datetime(2023,1,1)),fixture(datetime(2023,6,3,11,59,59,990000)),
                   fixture(datetime(2023,10,1)),fixture(datetime(2023,12,31,23,50))])
        self.assertEqual(r["data"]["paired_valid"],4)
        self.assertEqual(r["data"]["timestamp_snaps_within_one_second"],1)
        self.assertEqual(r["chronological_baseline"]["train_rows"],2)
        self.assertEqual(r["chronological_baseline"]["holdout_rows"],2)

    def test_duplicate_and_off_grid_rejected(self):
        t=datetime(2023,1,1)
        with self.assertRaisesRegex(ValueError,"duplicate"):
            analyze([fixture(t),fixture(t)])
        with self.assertRaisesRegex(ValueError,"too far"):
            analyze([fixture(datetime(2023,1,1,0,1))])
