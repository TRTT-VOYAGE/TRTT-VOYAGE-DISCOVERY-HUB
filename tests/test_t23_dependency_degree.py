import unittest
from control_plane.t23_dependency_degree import dependency_degree
class Tests(unittest.TestCase):
 def test_degree(self): self.assertEqual(dependency_degree(["a","b"],[("a","b")])["a"],{"in":0,"out":1,"total":1})
 def test_unknown(self):
  with self.assertRaises(ValueError): dependency_degree(["a"],[("a","b")])
if __name__=="__main__": unittest.main()
