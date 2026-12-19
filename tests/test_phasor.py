import unittest
from src.phasor_kernal import *

class TestPhasor(unittest.TestCase):
    def test_euler_phasor(self):
        #zero angle
        self.assertAlmostEqual(euler_phasor(0.0),1 + 0j,delta = 1e-12)
        #quarter turn
        self.assertAlmostEqual(euler_phasor(math.pi/2),0 + 1j,delta = 1e-12)
        #half turn
        self.assertAlmostEqual(euler_phasor(math.pi),-1 + 0j,delta = 1e-12)
        #Three quarter turn
        self.assertAlmostEqual(euler_phasor(3*math.pi/2),0 - 1j,delta = 1e-12)
        #full turn
        self.assertAlmostEqual(euler_phasor(math.pi),1 + 0j,delta = 1e-12)
        # negative angle
        self.assertAlmostEqual(euler_phasor(-math.pi/2),0-1j,delta = 1e-12)

        #radius scaling
        self.assertAlmostEqual(euler_phasor(math.pi /3 , r=2.0),1 + sqrt(3)j, delta = 1e-12)
        #zero radius
        self.assertAlmostEqual(euler_phasor(1.23, r=0.0), 0 + 0j)
        #unit-modulas invariant
        self.assertAlmostEqual(math.isclose(abs(euler_phasor(math.pi))),1.0,delta = 1e-12)


