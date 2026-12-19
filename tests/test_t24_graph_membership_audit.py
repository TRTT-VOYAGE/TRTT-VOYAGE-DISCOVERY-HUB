import unittest
from control_plane.t24.graph_membership_audit import audit_graph_membership
class T(unittest.TestCase):
 def test_valid_membership(self): self.assertTrue(audit_graph_membership([{'repository':'O/A'},{'repository':'O/B'}],[{'source':'O/A','target':'O/B'}])['valid'])
 def test_missing_node_reported(self): self.assertFalse(audit_graph_membership([{'repository':'O/A'}],[{'source':'O/A','target':'O/B'}])['valid'])
