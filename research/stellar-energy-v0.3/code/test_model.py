import unittest, math
from model import *
class TestModel(unittest.TestCase):
    def test_fuel(self):
        self.assertAlmostEqual(mass_fuel(1e9,.5)/365.25,0.001922659,places=8)
        self.assertTrue(3.3e14<DT<3.5e14)
    def test_static(self):
        x=static(ETA*L)
        self.assertAlmostEqual(x["solar_fraction"],1)
        self.assertTrue(math.isclose(x["collector_m2"],4*math.pi*AU**2,rel_tol=1e-12))
        self.assertGreater(x["installed_kg"],MERCURY)
    def test_cap(self):
        for s in SCENARIOS:
            rows,_=run(s)
            for x in rows:
                self.assertLessEqual(x['end_P_W'],ETA*L*(1+1e-10))
                self.assertLessEqual(x['capex_share'],s.share*(1+1e-10))
                self.assertLessEqual(x['cumulative_virgin_kg'],s.resource_kg*(1+1e-10))
                self.assertLessEqual(x['installed_kg'],x['cumulative_virgin_kg']*(1+1e-9)+1e-6)
    def test_milestone(self):
        rows,h=run(SCENARIOS[1])
        for threshold,year in h.items():
            i=year-2026
            self.assertGreaterEqual(rows[i]['end_P_W'],threshold)
            self.assertTrue(all(x['end_P_W']<threshold for x in rows[:i]))
    def test_mass_constraint(self):
        rows,_=run(replace(SCENARIOS[1],resource_kg=0))
        self.assertEqual(max(x['end_P_W'] for x in rows),0)
if __name__=='__main__': unittest.main(verbosity=2)
