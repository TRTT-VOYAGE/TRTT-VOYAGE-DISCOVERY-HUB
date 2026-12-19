import unittest
from control_plane.t24.dependency_summary import summarize_dependency_evidence
class T(unittest.TestCase):
 def test_counts_only_states(self):
  r=summarize_dependency_evidence([{'evidence_state':'ASSERTION_ONLY'},{'evidence_state':'DIGEST_MATCH_RELATIONSHIP_UNVERIFIED'}]); self.assertEqual(r['total'],2); self.assertEqual(r['verified_relationships'],0)
 def test_rejects_unknown(self):
  with self.assertRaises(ValueError): summarize_dependency_evidence([{'evidence_state':'VERIFIED'}])
