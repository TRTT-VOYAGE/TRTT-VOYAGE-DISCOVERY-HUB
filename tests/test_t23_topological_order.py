import unittest
from control_plane.t23_topological_order import *
class ContractTests(unittest.TestCase):
 def test_valid_case(self): self.assertTrue(topological_order(["b","a","c"],[("a","c"),("b","c")]))
if __name__=="__main__": unittest.main()
