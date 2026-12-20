import unittest
from models.capacity import capacity, radiator_area
class TestCapacity(unittest.TestCase):
    def test_budget(self):
        self.assertEqual(capacity(100, .5, .5, {'a':.4}, {'a':2}), {'a':5})
    def test_overallocation(self):
        with self.assertRaises(ValueError):
            capacity(100,1,1,{'a':1.1},{'a':1})
    def test_heat(self):
        self.assertGreater(radiator_area(100,100),radiator_area(100,300))
    def test_zero(self):
        self.assertEqual(capacity(100,0,1,{'a':1},{'a':1}),{'a':0})
