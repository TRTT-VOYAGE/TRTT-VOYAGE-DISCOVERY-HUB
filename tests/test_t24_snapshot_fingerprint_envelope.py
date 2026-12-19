import unittest
from control_plane.t24.snapshot_fingerprint_envelope import fingerprint_graph_snapshot
class T(unittest.TestCase):
 def test_fingerprint_stable(self):
  x={'public_lane_only':True,'nodes':[],'edges':[]}; self.assertEqual(fingerprint_graph_snapshot(x),fingerprint_graph_snapshot(x))
 def test_rejects_nonpublic(self):
  with self.assertRaises(ValueError): fingerprint_graph_snapshot({'public_lane_only':False,'nodes':[],'edges':[]})
