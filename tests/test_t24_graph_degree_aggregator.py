import unittest
from control_plane.t24.graph_degree_aggregator import aggregate_graph_degrees
class T(unittest.TestCase):
 def test_counts_directed_degrees(self):
  r=aggregate_graph_degrees(['O/A','O/B'],[{'source':'O/A','target':'O/B'}]); self.assertEqual(r[0]['out_degree'],1); self.assertEqual(r[1]['in_degree'],1)
 def test_rejects_unknown_endpoint(self):
  with self.assertRaises(ValueError): aggregate_graph_degrees(['O/A'],[{'source':'O/A','target':'O/B'}])
