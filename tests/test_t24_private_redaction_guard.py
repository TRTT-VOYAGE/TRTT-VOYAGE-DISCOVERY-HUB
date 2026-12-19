import unittest
from control_plane.t24.private_redaction_guard import redact_private_lane
class T(unittest.TestCase):
 def test_only_aggregate_is_emitted(self): self.assertEqual(set(redact_private_lane({'private_count':15,'repository':'secret'})),{'private_count','evidence_basis','identities_included','private_lane_status'})
 def test_rejects_bad_count(self):
  with self.assertRaises(ValueError): redact_private_lane({'private_count':True})
