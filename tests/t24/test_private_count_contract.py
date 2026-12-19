import unittest
from control_plane.t24.private_count_contract import validate_private_aggregate
class PrivateAggregateTests(unittest.TestCase):
 def test_accepts_count_only(self):
  self.assertEqual(validate_private_aggregate({"private_count":15,"evidence_basis":"OWNER_ATTESTED_COUNT_ONLY","identities_included":False})["private_count"],15)
 def test_rejects_identity_disclosure_flag(self):
  with self.assertRaises(ValueError): validate_private_aggregate({"private_count":15,"evidence_basis":"OWNER_ATTESTED_COUNT_ONLY","identities_included":True})
