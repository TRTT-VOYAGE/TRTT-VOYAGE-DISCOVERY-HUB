import unittest
from control_plane.t24.connection_coverage import calculate_connection_coverage
class T(unittest.TestCase):
 def test_89_public_25_connected(self):
  r=calculate_connection_coverage(89,['O/%02d'%i for i in range(25)]); self.assertEqual(r['remaining'],64); self.assertAlmostEqual(r['coverage_percent'],28.09,places=2)
 def test_deduplicates_case(self): self.assertEqual(calculate_connection_coverage(89,['O/A','o/a'])['connected_count'],1)
