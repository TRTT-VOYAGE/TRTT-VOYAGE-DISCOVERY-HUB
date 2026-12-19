import unittest
from control_plane.t24.proof_metrics_builder import build_proof_metrics
class T(unittest.TestCase):
 def test_25_connected_of_89(self):
  r=build_proof_metrics(public_registered=89,public_connected=25,private_attested=15); self.assertEqual(r['public_pending'],64); self.assertEqual(r['not_yet_proven'],79)
 def test_rejects_overconnected(self):
  with self.assertRaises(ValueError): build_proof_metrics(public_registered=89,public_connected=90,private_attested=15)
