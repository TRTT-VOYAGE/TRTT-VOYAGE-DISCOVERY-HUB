import unittest
from control_plane.t24.dependency_evidence_classifier import classify_dependency_evidence
class T(unittest.TestCase):
 def test_digest_match_not_relationship_proof(self): self.assertFalse(classify_dependency_evidence({'evidence_ref':'source:docs/a.md'},digest_state='MATCH')['relationship_verified'])
 def test_mismatch_fails_evidence(self): self.assertEqual(classify_dependency_evidence({'evidence_ref':'source:docs/a.md'},digest_state='MISMATCH')['evidence_state'],'EVIDENCE_BYTES_MISMATCH')
