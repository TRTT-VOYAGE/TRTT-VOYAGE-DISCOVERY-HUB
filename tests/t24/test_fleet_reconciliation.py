import unittest
from control_plane.t24.fleet_reconciliation import reconcile_fleet
class FleetReconciliationTests(unittest.TestCase):
 def test_reconciles_89_plus_15(self):
  r=reconcile_fleet(89,15); self.assertEqual(r["status"],"RECONCILED"); self.assertFalse(r["private_identities_loaded"])
 def test_reports_mismatch(self):
  self.assertEqual(reconcile_fleet(88,15)["status"],"MISMATCH")
 def test_rejects_boolean_count(self):
  with self.assertRaises(ValueError): reconcile_fleet(True,15)
