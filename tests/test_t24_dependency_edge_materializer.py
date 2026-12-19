import unittest
from control_plane.t24.dependency_edge_materializer import materialize_dependency_edges
class T(unittest.TestCase):
 def test_keeps_edge_asserted(self):
  r=materialize_dependency_edges([{'source':'O/A','target':'O/B','evidence_ref':'source:docs/x.md'}],['O/A','O/B']); self.assertEqual(r[0]['verification_status'],'NOT_TESTED')
 def test_rejects_unknown_endpoint(self):
  with self.assertRaises(ValueError): materialize_dependency_edges([{'source':'O/A','target':'O/C','evidence_ref':'source:docs/x.md'}],['O/A','O/B'])
