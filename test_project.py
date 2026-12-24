import unittest
from orbit import orbital_state

class OrbitTests(unittest.TestCase):
 def test_earth_low_orbit_reference(self):
  v,t=orbital_state(3.986004418e14,6.771e6)
  self.assertAlmostEqual(v,7672,delta=10); self.assertAlmostEqual(t/60,92.4,delta=.3)
 def test_radius_scaling(self):
  v1,t1=orbital_state(10,4); v2,t2=orbital_state(10,16)
  self.assertAlmostEqual(v2/v1,.5); self.assertAlmostEqual(t2/t1,8)
 def test_invalid_inputs(self):
  for args in [(0,1),(1,-1),(float('nan'),2)]:
   with self.assertRaises(ValueError): orbital_state(*args)
