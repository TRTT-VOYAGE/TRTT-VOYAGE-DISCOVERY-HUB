import unittest
from control_plane.t23_cycle_detector import *
class ContractTests(unittest.TestCase):
 def test_valid_case(self): self.assertTrue(find_cycle(["a","b"],[("a","b"),("b","a")]))
if __name__=="__main__": unittest.main()
