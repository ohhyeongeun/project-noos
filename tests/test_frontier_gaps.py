import unittest
from benchmarks.frontier_gaps import gaps, selective, backtest

class TestGapAudit(unittest.TestCase):
    def test_only_bounded_short_missing_slots_are_estimated(self):
        known={0:(0,0),2:(2,4),7:(7,14),8:(8,16)}
        gs=list(gaps(known,10))
        self.assertEqual(gs,[(1,1),(3,4),(9,1)])
        self.assertEqual(list(selective(known,gs)),[(1,1,(1,2))])

    def test_linear_function_gives_zero_backtest_error(self):
        known={i:(2*i,3*i) for i in range(150)}
        out=backtest(known,150)
        self.assertEqual(out["1"]["methods"]["linear"]["facility_MAE_MW"],0)
        self.assertEqual(out["2"]["methods"]["linear"]["heat_MAE_MW"],0)
        self.assertGreater(out["2"]["methods"]["previous"]["heat_MAE_MW"],0)
