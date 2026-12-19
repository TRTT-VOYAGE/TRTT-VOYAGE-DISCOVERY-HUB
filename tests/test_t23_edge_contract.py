import unittest
from control_plane.t23_edge_contract import *
class ContractTests(unittest.TestCase):
 def test_valid_case(self): self.assertTrue(validate_edge({"source":"a","target":"b","kind":"IMPORT","evidence_ref":"src/x.py"},{"a","b"}))
if __name__=="__main__": unittest.main()
