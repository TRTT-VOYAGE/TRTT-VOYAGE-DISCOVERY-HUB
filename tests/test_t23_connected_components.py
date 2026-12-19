import unittest
from control_plane.t23_connected_components import connected_components
class Tests(unittest.TestCase):
 def test_components(self): self.assertEqual(connected_components(["a","b","c"],[("a","b")]),[["a","b"],["c"]])
 def test_unknown(self):
  with self.assertRaises(ValueError): connected_components(["a"],[("a","b")])
if __name__=="__main__": unittest.main()
