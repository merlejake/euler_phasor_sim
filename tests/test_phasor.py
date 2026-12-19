import unittest
from src.phasor_kernal import *

class TestPhasor(unittest.TestCase):
    def test_euler_phasor(self):
        #zero angle
        self.assertEqual(euler_phasor(0.0),1 + 0j)
        #quarter turn
        self.cmath.isclose(euler_phasor(math.pi/2),1 + 0j,abs_tol = 1e-12)
        #half turn


