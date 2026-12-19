import unittest
from control_plane.t24.graph_component_reconciler import connected_components
class T(unittest.TestCase):
 def test_builds_components(self): self.assertEqual(len(connected_components(['O/A','O/B','O/C'],[{'source':'O/A','target':'O/B'}])),2)
 def test_rejects_missing_endpoint(self):
  with self.assertRaises(ValueError): connected_components(['O/A'],[{'source':'O/A','target':'O/B'}])
