import unittest
from control_plane.t24.graph_snapshot_diff import diff_graph_snapshots
class T(unittest.TestCase):
 def test_detects_node_delta(self):
  a={'public_lane_only':True,'nodes':[{'repository':'O/A'}],'edges':[]}; b={'public_lane_only':True,'nodes':[{'repository':'O/A'},{'repository':'O/B'}],'edges':[]}; self.assertEqual(diff_graph_snapshots(a,b)['nodes_added'],['O/B'])
 def test_rejects_nonpublic(self):
  with self.assertRaises(ValueError): diff_graph_snapshots({'public_lane_only':False,'nodes':[],'edges':[]},{'public_lane_only':True,'nodes':[],'edges':[]})
