import unittest
from control_plane.t23_node_contract import *
class ContractTests(unittest.TestCase):
 def test_valid_case(self): self.assertTrue(validate_node({"id":"trtt-voyage/a","repository":"TRTT-VOYAGE/A","visibility":"PUBLIC","evidence_status":"DISCOVERED"}))
if __name__=="__main__": unittest.main()
