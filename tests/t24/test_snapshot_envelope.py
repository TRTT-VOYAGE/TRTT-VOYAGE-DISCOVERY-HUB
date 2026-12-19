import unittest
from control_plane.t24.snapshot_envelope import build_snapshot_envelope
class SnapshotEnvelopeTests(unittest.TestCase):
 def test_composes_and_fingerprints_public_sections(self):
  x={"public_lane_only":True}
  r=build_snapshot_envelope(graph=x,readiness=x,connection=x,observed_at="2026-12-19T00:00:00Z")
  self.assertEqual(len(r["fingerprint"]["digest"]),64); self.assertFalse(r["fingerprint"]["authenticity_proof"])
 def test_rejects_non_public_component(self):
  with self.assertRaises(ValueError): build_snapshot_envelope(graph={"public_lane_only":False},readiness={"public_lane_only":True},connection={"public_lane_only":True},observed_at="2026-12-19T00:00:00Z")
